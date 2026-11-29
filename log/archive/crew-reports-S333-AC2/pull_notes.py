#!/usr/bin/env python3
"""Read-only pull of notes from a Pocket over its USB console: >notes, then >notes.get=<id> per note.
Never sends notes.done / notes.rm, so the device keeps its copies."""
import re, base64, fcntl, hashlib, json, os, sys, termios, time

PORT = sys.argv[1]
OUT = sys.argv[2]
TIOCM_DTR, TIOCM_RTS, TIOCMBIC = 0x002, 0x004, 0x5417

fd = os.open(PORT, os.O_RDWR | os.O_NOCTTY | os.O_NONBLOCK)
a = termios.tcgetattr(fd)
a[0] = a[1] = a[3] = 0
a[2] = termios.CS8 | termios.CREAD | termios.CLOCAL
a[4] = a[5] = termios.B115200
termios.tcsetattr(fd, termios.TCSANOW, a)
fcntl.ioctl(fd, TIOCMBIC, TIOCM_DTR.to_bytes(4, "little") if False else __import__("struct").pack("I", TIOCM_DTR | TIOCM_RTS))

buf = b""
def lines(timeout):
    global buf
    end = time.time() + timeout
    while time.time() < end:
        try:
            d = os.read(fd, 4096)
        except BlockingIOError:
            d = b""
        if d:
            buf += d
            while b"\n" in buf:
                l, buf = buf.split(b"\n", 1)
                t = l.decode("utf-8", "replace").rstrip("\r")
                m = re.search(r"@(?:status|notes?(?:\.[a-z]+)?) ", t)   # log lines can share the row
                yield t[m.start():] if m else t
            end = max(end, time.time() + 0.3)
        else:
            time.sleep(0.02)

def send(s):
    os.write(fd, f">{s}\n".encode())

def ask(cmd, tag, timeout, stop=None):
    send(cmd)
    got = []
    for l in lines(timeout):
        if l.startswith("@"):
            got.append(l)
            if l.startswith(stop or f"@{tag} "):
                break
    return got

os.makedirs(OUT, exist_ok=True)
log = open(os.path.join(OUT, "pull.log"), "a")
def L(s):
    print(s); log.write(s + "\n"); log.flush()

L(f"--- pull {time.strftime('%Y-%m-%dT%H:%M:%S%z')} {PORT}")
st = ask("status", "status", 8)
L("status: " + (st[-1][:300] if st else "NO ANSWER"))
if not st:
    sys.exit(1)
send("notes")
items, summary = [], None
for l in lines(15):
    if l.startswith("@notes "):
        o = json.loads(l.split(" ", 1)[1])
        if o.get("end"):
            summary = o; break
        items.append(o)
if summary is None:
    L("no end marker from @notes"); sys.exit(1)
L("store: " + json.dumps(summary))
for n in items:
    L(f"listed: {n['id']} | {n.get('created')} | {n.get('bytes')} B | offloaded={n.get('offloaded')} | {n.get('title')}")
for n in items:
    nid = n["id"]
    send(f"notes.get={nid}")
    parts, end = {}, None
    for l in lines(30):
        if l.startswith("@note.part "):
            p = json.loads(l.split(" ", 1)[1]); parts[p["seq"]] = p["b64"]
        elif l.startswith("@note.end "):
            end = json.loads(l.split(" ", 1)[1]); break
    data = b"".join(base64.b64decode(parts[k]) for k in sorted(parts))
    ok = end and end.get("sha256") == hashlib.sha256(data).hexdigest() and not end.get("error")
    path = os.path.join(OUT, f"{nid}.md")
    if ok:
        open(path, "wb").write(data)
    L(f"{nid}: {len(data)} bytes sha {'OK' if ok else 'MISMATCH/ERR ' + json.dumps(end)}")
L(f"done: {len(items)} notes listed")
