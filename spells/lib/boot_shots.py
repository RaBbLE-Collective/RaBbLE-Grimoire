#!/usr/bin/env python3
"""boot_shots.py: pictures of the boot chain as it really renders. Called by boot-art.sh shots.

GRUB      grub2-mkrescue ISO in QEMU (BIOS), 1920x1200: the menu, the entry editor
Plymouth  host kernel, plymouthd and the theme in a hand-made initramfs in QEMU at 3840x2400: rims, voids, eyes, idle, passphrase
login     sddm-greeter-qt6 in test mode, headless sway, 3840x2400 at scale 2
lock      Quickshell with the repo's lock and a PAM that refuses, same compositor
"""
import json, os, shutil, socket, subprocess, sys, tempfile, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
THEMES = ROOT / "RaBbLE-Aether/themes"
args = sys.argv[1:]
out = ROOT / "RaBbLE-BaBbLE/intake/captures/_inbox"
if "--out" in args:
    i = args.index("--out"); out = Path(args[i + 1]); del args[i:i + 2]
want = args or ["grub", "plymouth", "login", "lock"]
out.mkdir(parents=True, exist_ok=True)
stamp = time.strftime("%Y%m%d-%H%M%S")
work = Path(tempfile.mkdtemp(prefix="rbs."))   # short: unix sockets have 108 bytes
run = lambda *a, **k: subprocess.run(a, check=True, **k)
quiet = dict(stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def need(*tools):
    miss = [t for t in tools if not shutil.which(t)]
    if miss: print(f"  skipped: needs {', '.join(miss)}")
    return not miss


def name(what): return out / f"boot-{what}-{stamp}.png"


class VM:
    def __init__(self, *qemu):
        self.sock = str(work / "q"); Path(self.sock).unlink(missing_ok=True)
        self.p = subprocess.Popen(["qemu-system-x86_64", "-enable-kvm", "-display", "none", "-qmp", f"unix:{self.sock},server,nowait", *qemu], **quiet)
        for _ in range(100):
            try:
                self.c = socket.socket(socket.AF_UNIX); self.c.connect(self.sock); break
            except OSError: time.sleep(.05)
        self.f = self.c.makefile("rw"); self.f.readline(); self.cmd("qmp_capabilities")

    def cmd(self, execute, **arguments):
        self.f.write(json.dumps({"execute": execute, "arguments": arguments}) + "\n"); self.f.flush()
        while True:
            r = json.loads(self.f.readline())
            if "return" in r or "error" in r: return r

    def key(self, k): self.cmd("send-key", keys=[{"type": "qcode", "data": k}]); time.sleep(.6)
    def shot(self, path): self.cmd("screendump", filename=str(path), format="png"); print(" ", path)
    def end(self): self.p.kill(); self.p.wait()


def grub():
    if not need("qemu-system-x86_64", "grub2-mkrescue", "xorriso", "grub2-mkfont"): return
    try: import jinja2
    except ImportError: return print("  skipped: needs python3-jinja2")
    iso = work / "iso"; th = iso / "boot/grub/themes/rabble"; th.mkdir(parents=True)
    (th / "theme.txt").write_text(jinja2.Template((THEMES / "grub/theme.j2").read_text(), trim_blocks=True).render() + "\n")
    for p in (THEMES / "grub").glob("*.png"): shutil.copy(p, th)
    fonts = [("RaBbLE Mono", 28, THEMES / "fonts/ShareTechMono-Regular.ttf"), ("RaBbLE Mono", 22, THEMES / "fonts/ShareTechMono-Regular.ttf"), ("RaBbLE Term", 12, "/usr/share/fonts/jetbrains-mono-fonts/JetBrainsMono-Regular.otf")]
    load = ""
    for i, (n, z, f) in enumerate(fonts):
        run("grub2-mkfont", f"--size={z}", f"--name={n}", "-o", str(th / f"f{i}.pf2"), str(f), **quiet); load += f"loadfont /boot/grub/themes/rabble/f{i}.pf2\n"
    entries = "".join(f'menuentry "{t}" {{ true }}\n' for t in ("RaBbLE-OS - Genesis (7.2.15-200)", "RaBbLE-OS - Genesis (7.2.7-200)", "RaBbLE-OS - Genesis (0-rescue)", "UEFI Firmware Settings"))
    (iso / "boot/grub/grub.cfg").write_text(f"insmod all_video\ninsmod gfxterm\ninsmod png\ninsmod gfxmenu\ninsmod serial\nserial --unit=0\n{load}set gfxmode=1920x1200\nterminal_output gfxterm serial\nset theme=/boot/grub/themes/rabble/theme.txt\nset timeout=30\n{entries}")
    run("grub2-mkrescue", "-d", "/usr/lib/grub/i386-pc", "-o", str(work / "g.iso"), str(iso), **quiet)
    vm = VM("-m", "1024", "-cdrom", str(work / "g.iso"), "-device", "VGA,vgamem_mb=64", "-serial", f"file:{work}/grub.log")
    time.sleep(6); vm.shot(name("grub-menu")); vm.key("e"); vm.shot(name("grub-edit")); time.sleep(.5); vm.end()
    err = [l for l in (work / "grub.log").read_text(errors="ignore").splitlines() if "error" in l]
    if err: print("  GRUB said:", *err, sep="\n    "); sys.exit(1)


def plymouth():
    if not need("qemu-system-x86_64", "plymouthd", "cpio", "zstd"): return
    k = os.uname().release
    if not os.access(f"/boot/vmlinuz-{k}", os.R_OK): return print(f"  skipped: /boot/vmlinuz-{k} is not readable")
    r = work / "ird"
    for d in "proc sys dev run tmp etc/plymouth usr/bin usr/sbin usr/lib64 usr/share/plymouth/themes usr/share/fonts var/lib/plymouth var/log mods".split(): (r / d).mkdir(parents=True)
    for l, t in (("bin", "usr/bin"), ("sbin", "usr/sbin"), ("lib64", "usr/lib64")): (r / l).symlink_to(t)

    def add(f):
        f = Path(f)
        if not f.exists(): return
        d = r / str(f).lstrip("/"); d.parent.mkdir(parents=True, exist_ok=True); shutil.copy(f, d); d.chmod(0o755)   # not setuid: the files are ours, not root's
        for w in subprocess.run(["ldd", str(f)], capture_output=True, text=True).stdout.split():
            if w.startswith("/") and Path(w).exists() and not (r / "usr/lib64" / Path(w).name).exists(): shutil.copy(w, r / "usr/lib64")
    for b in "bash mount sleep mkdir plymouth kmod fc-match udevadm".split(): add(shutil.which(b) or "")
    add(shutil.which("plymouthd")); add("/usr/lib/systemd/systemd-udevd")
    for p in Path("/usr/lib64/plymouth").rglob("*.so"): add(p)
    (r / "usr/bin/sh").symlink_to("bash"); (r / "usr/bin/insmod").symlink_to("kmod")
    shutil.copytree("/usr/share/fonts/jetbrains-mono-fonts", r / "usr/share/fonts/jetbrains-mono-fonts"); shutil.copytree("/etc/fonts", r / "etc/fonts", symlinks=False, ignore_dangling_symlinks=True)
    shutil.copytree(THEMES / "plymouth", r / "usr/share/plymouth/themes/rabble-aether")
    conf = "[Daemon]\nTheme=rabble-aether\nShowDelay=0\nDeviceTimeout=8\n"; (r / "etc/plymouth/plymouthd.conf").write_text(conf); (r / "usr/share/plymouth/plymouthd.defaults").write_text(conf)
    order = []
    for m in ("virtio_gpu",):
        for line in subprocess.run(["modprobe", "-S", k, "--show-depends", m], capture_output=True, text=True).stdout.splitlines():
            if not line.startswith("insmod"): continue
            f = Path(line.split()[1]); base = f.name
            if base in order: continue
            shutil.copy(f, r / "mods" / base)
            if base.endswith(".xz"): run("xz", "-d", str(r / "mods" / base)); base = base[:-3]
            elif base.endswith(".zst"): run("zstd", "-dq", "--rm", str(r / "mods" / base)); base = base[:-4]
            order.append(base)
    (r / "init").write_text("#!/bin/bash\nexport PATH=/usr/bin:/usr/sbin\nmount -t proc p /proc; mount -t sysfs s /sys; mount -t devtmpfs d /dev; mkdir -p /dev/pts; mount -t devpts x /dev/pts; mount -t tmpfs t /run; mkdir -p /run/udev\n"
        + "".join(f"insmod /mods/{m}\n" for m in order)
        + "/usr/lib/systemd/systemd-udevd --daemon; udevadm trigger --action=add; udevadm settle -t 5\nplymouthd --mode=boot --attach-to-session --pid-file=/run/ply.pid --tty=/dev/tty1\nplymouth show-splash; echo SPLASH > /dev/ttyS0\nsleep 9; plymouth message --text='Checking disk 1 of 2'; sleep 2; plymouth message --text=''; plymouth ask-for-password --prompt='Unlock disk' >/dev/null &\nsleep 60\n")
    (r / "init").chmod(0o755)
    run("sh", "-c", f"cd {r} && find . | cpio -o -H newc -R 0:0 --quiet | zstd -1 -q > {work}/ird.img")
    log = work / "ply.log"
    vm = VM("-cpu", "host", "-smp", "4", "-m", "4096", "-kernel", f"/boot/vmlinuz-{k}", "-initrd", f"{work}/ird.img", "-append", "rdinit=/init quiet splash plymouth.enable=1 vt.global_cursor_default=0",
            "-vga", "none", "-device", "virtio-vga,xres=3840,yres=2400,max_hostmem=512M", "-serial", f"file:{log}")
    end = time.time() + 30
    while "SPLASH" not in (log.read_text(errors="ignore") if log.exists() else ""):
        if time.time() > end: vm.end(); sys.exit("  Plymouth did not start")
        time.sleep(.05)
    t0 = time.time()
    for t, what in ((1.2, "1-rims"), (2.1, "2-voids"), (2.9, "3-eyes"), (6, "4-idle"), (10, "5-message"), (13, "6-passphrase")):
        time.sleep(max(0, t0 + t - time.time())); vm.shot(name(f"plymouth-{what}"))
    time.sleep(1); vm.end()


def headless(cmd, steps, env=None):
    """cmd in a headless sway of its own; steps: [(seconds, what)] with what = 'shot:NAME', 'type:TEXT'"""
    rd = work / "x"; rd.mkdir(mode=0o700, exist_ok=True)
    e = {k: v for k, v in os.environ.items() if k not in ("WAYLAND_DISPLAY", "DISPLAY", "HYPRLAND_INSTANCE_SIGNATURE", "NIRI_SOCKET", "SWAYSOCK")}
    e.update(XDG_RUNTIME_DIR=str(rd), WLR_BACKENDS="headless", WLR_LIBINPUT_NO_DEVICES="1", WLR_RENDERER_ALLOW_SOFTWARE="1", LIBGL_ALWAYS_SOFTWARE="1", QML_DISABLE_DISK_CACHE="1", **(env or {}))
    (work / "sway").write_text("output HEADLESS-1 resolution 3840x2400 scale 2\nxwayland disable\ndefault_border none\n")
    sway = subprocess.Popen(["sway", "-c", str(work / "sway")], env=e, **quiet)
    for _ in range(80):
        s = [p.name for p in rd.glob("wayland-*") if not p.name.endswith(".lock")]
        if s: break
        time.sleep(.1)
    e.update(WAYLAND_DISPLAY=s[0], QT_QPA_PLATFORM="wayland")
    app = subprocess.Popen(cmd, env=e, **quiet)
    typing = None
    for wait, what in steps:
        time.sleep(wait); kind, _, arg = what.partition(":")
        if kind == "shot": run("grim", str(name(arg)), env=e); print(" ", name(arg))
        elif kind == "type": typing = subprocess.Popen(["wtype", "-s", "400", *arg.split(" "), "-s", "2600"], env=e, **quiet)
    for p in (app, typing, sway):
        if p: p.kill(); p.wait()
    shutil.rmtree(rd, ignore_errors=True)


def login():
    if need("sway", "grim", "wtype", "sddm-greeter-qt6"):
        headless(["sddm-greeter-qt6", "--test-mode", "--theme", str(THEMES / "sddm")], [(6, "shot:login-1-rest"), (0, "type:secret"), (2, "shot:login-2-typing")])


def lock():
    if not need("sway", "grim", "wtype", "quickshell"): return
    d = work / "lock"; shutil.copytree(THEMES / "lock", d); (d / "pam").mkdir(); (d / "pam/no").write_text("auth required pam_deny.so\n")   # never your real password stack
    q = (d / "shell.qml").read_text(); assert 'config: "login"' in q
    (d / "shell.qml").write_text(q.replace('config: "login"', 'config: "no"; configDirectory: Quickshell.shellDir + "/pam"'))
    headless(["quickshell", "-p", str(d)], [(6, "shot:lock-1-rest"), (0, "type:secret -s 200 -k Return"), (2.2, "shot:lock-2-refused")])


try:
    for w in want:
        if w not in ("grub", "plymouth", "login", "lock"): sys.exit(f"no such picture: {w}")
        print(f"── {w}"); globals()[w]()
finally:
    shutil.rmtree(work, ignore_errors=True)
