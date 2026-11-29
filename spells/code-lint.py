#!/usr/bin/env python3
"""code-lint: can someone else read it? And: did a refactor for reading change anything?

Usage:
  python3 spells/code-lint.py [Member]             counts per member and rule
  python3 spells/code-lint.py --list [Member]      every finding, file:line
  python3 spells/code-lint.py check                exit 1 if a count rose above registry/code-lint.json (a ratchet)
  python3 spells/code-lint.py ratchet              store today's counts; refuses to store a higher one
  python3 spells/code-lint.py same [file...]       Pocket: is the code the same as HEAD once comments and whitespace are removed?
  python3 spells/code-lint.py same --object [file...]   the same machine code? Compiles HEAD and the working tree with the
                                                   firmware's own flags (firmware/build*/compile_commands.json) and compares
                                                   every section and relocation. No files: every changed one.

Rules (C, own shipping code: not tests, the simulator or vendored code; spec RaBbLE-Agent/RaBbLE-Code-Style.md):
  header    a file that does not say what it is for (a licence line alone does not count)
  function  a function of 8 lines or more with no comment above it or at its start
  packed    a line with three statements or more
  long      a line over 120 columns
`code-lint: ok, <reason>` on a line exempts it.
"""
import json
import re
import shlex
import subprocess
import sys
import tempfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

GRIM = Path(__file__).resolve().parents[1]
ROOT = GRIM.parent
STORE = GRIM / "registry/code-lint.json"
FW = ROOT / "RaBbLE-Pocket/firmware"
MEMBERS = ["RaBbLE-Pocket"]                       # the members with C of their own
SKIP = re.compile(r"(^|/)(managed_components|build[^/]*|third_party|lv_hook|test|sim|planning)/|font|_glyphs|\.inc\.")
MIN_BODY, MAX_COLS, MAX_STATEMENTS = 8, 120, 3
OK = "code-lint: ok"
FUNC = re.compile(r"^(?!typedef|struct|enum|union|#|\s)[A-Za-z_][\w \t\*]*?\b(\w+)\s*\([^;{}]*\)\s*(?:__attribute__[^{;]*)?\{", re.M)
GENERATED = re.compile(r"generated|do not edit", re.I)


def blank(text, strings=True):
    """Comments (and strings) replaced by spaces, so positions and line numbers hold."""
    def sub(m):
        s = m.group(0)
        return re.sub(r"[^\n]", " ", s) if s[0] == "/" or strings else s
    return re.sub(r'/\*.*?\*/|//[^\n]*|"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'', sub, text, flags=re.S)


def body_end(code, start):
    """Index just past the brace that closes the one at `start`."""
    depth = 0
    for i in range(start, len(code)):
        depth += {"{": 1, "}": -1}.get(code[i], 0)
        if depth == 0:
            return i + 1
    return len(code)


def lint(text):
    """(rule, line) for one C file."""
    if GENERATED.search(text[:400]):
        return []
    found, lines, code = [], text.split("\n"), blank(text)
    head = re.sub(r"Copyright[^\n*]*|RaBbLE Sovereign Accord\.?|SPDX[^\n*]*|Apache[^\n*]*", "", "\n".join(lines[:14]))
    comment = " ".join(a or b for a, b in re.findall(r"/\*(.*?)(?:\*/|$)|//([^\n]*)", head, flags=re.S))
    if len(re.findall(r"[A-Za-z]{2,}", comment)) < 4:
        found.append(("header", 1))
    for m in FUNC.finditer(code):
        open_brace = m.end() - 1
        end = body_end(code, open_brace)
        first, last = code.count("\n", 0, m.start()), code.count("\n", 0, end)
        if last - code.count("\n", 0, open_brace) + 1 < MIN_BODY:
            continue
        above = lines[first - 1].strip() if first else ""
        inside = text[open_brace + 1:open_brace + 200].lstrip()
        if not (above.endswith("*/") or above.startswith("//") or inside.startswith(("/*", "//"))):
            found.append(("function", first + 1))
    for i, (raw, c) in enumerate(zip(lines, code.split("\n")), 1):
        if len(raw) > MAX_COLS:
            found.append(("long", i))
        if re.sub(r"\bfor\s*\([^)]*\)", "", c).count(";") >= MAX_STATEMENTS:
            found.append(("packed", i))
    return [(r, n) for r, n in found if OK not in lines[n - 1]]


def scan(member):
    base = ROOT / member
    out = subprocess.run(["git", "-C", str(base), "ls-files", "*.c", "*.h"], capture_output=True, text=True, check=True).stdout.split()
    for rel in out:
        if not SKIP.search(rel) and (base / rel).exists():
            for rule, line in lint((base / rel).read_text(errors="replace")):
                yield rel, rule, line


def counts(member):
    return dict(sorted(Counter(r for _, r, _ in scan(member)).items()))


# ── did it change anything ───────────────────────────────────────────────────
def tokens(text):
    """The code as a C compiler reads it: strings kept, comments and whitespace gone."""
    return re.findall(r'"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'|[A-Za-z_]\w*|\.?\d[\w.]*(?:[eEpP][+-]?\w+)?|\S', re.sub(r"\\\n", " ", blank(text, strings=False)))


def changed():
    out = subprocess.run(["git", "-C", str(FW), "diff", "--name-only", "--relative", "HEAD", "--", "*.c", "*.h"], capture_output=True, text=True, check=True).stdout.split()
    return [f for f in out if (FW / f).exists()]


def head(rel):
    return subprocess.run(["git", "-C", str(FW), "show", f"HEAD:./{rel}"], capture_output=True, text=True, check=True).stdout


def sections(obj, objdump):
    """Everything in an object that ends up on the device: each section's bytes, and what each relocation points at."""
    raw = subprocess.run([objdump, "-s", "-r", "-w", str(obj)], capture_output=True, text=True, check=True).stdout
    keep = []
    for part in re.split(r"\n(?=Contents of section|RELOCATION RECORDS)", raw):
        name = re.search(r"\[?(\.[\w.$]+)\]?", part)
        if name and not re.match(r"\.(comment|debug|xt\.|xtensa|symtab|strtab|shstrtab|note)", name.group(1)):
            if part.startswith(("Contents", "RELOC")):
                keep.append(part.strip())
    return sorted(keep)


def same_object(files):
    db = {}   # the main build wins; the other entity and the other board fill in what only they compile
    for tree in [FW / "build", *sorted(FW.glob("build-*"))]:
        if (tree / "compile_commands.json").exists():
            for e in json.loads((tree / "compile_commands.json").read_text()):
                db.setdefault(e["file"], e)
    with tempfile.TemporaryDirectory(prefix="code-same-") as tmp:
        old_fw = Path(tmp) / "firmware"
        old_fw.mkdir()
        tar = subprocess.run(["git", "-C", str(FW), "archive", "HEAD", "."], capture_output=True, check=True).stdout
        subprocess.run(["tar", "-x", "-C", str(old_fw)], input=tar, check=True)
        src_dirs = ("core", "entities", "drivers", "boards")

        def build(rel, tree, name):
            e = db[str(FW / rel)]
            args = shlex.split(e["command"])
            obj = Path(tmp) / f"{name}-{rel.replace('/', '_')}.o"
            out = []
            skip = False
            for a in args:
                if skip or a in ("-c",):
                    skip = False
                    continue
                if a == "-o":
                    skip = True
                    continue
                for d in src_dirs:   # this tree's own sources and headers; build/config and the SDK are shared
                    a = a.replace(f"{FW}/{d}", f"{tree}/{d}")
                out.append(a)
            # line numbers and paths are the only legitimate difference (asserts, logs): pin both
            out += ["-g0", "-Wno-builtin-macro-redefined", "-D__LINE__=0", '-D__FILE__="x"', "-Wno-error", "-w", "-c", "-o", str(obj)]
            r = subprocess.run(out, cwd=e["directory"], capture_output=True, text=True)
            if r.returncode:
                return None, r.stderr[-1500:]
            return sections(obj, args[0].replace("gcc", "objdump")), ""

        # a changed header reaches every file that includes it: compile all of the component tree's own files
        units = [f for f in files if f.endswith(".c")]
        if any(f.endswith(".h") for f in files):
            units = sorted(str(Path(f).relative_to(FW)) for f in db if f.startswith(str(FW)) and Path(f).relative_to(FW).parts[0] in src_dirs and f.endswith(".c"))
        bad = unchecked = 0

        def one(rel):
            if str(FW / rel) not in db:
                return rel, "not in this build (host test, or another board): compare with `same` or the host suite", None
            a, ea = build(rel, old_fw, "old")
            b, eb = build(rel, FW, "new")
            if a is None and b is None:   # not this change's doing: a component this tree has not fetched
                return rel, "NOT CHECKED, HEAD does not compile here either: " + ea.strip().split("\n")[0][-110:], None
            if a is None or b is None:
                return rel, "does not compile: " + (ea or eb), False
            return rel, "same machine code" if a == b else "DIFFERENT machine code", a == b
        with ThreadPoolExecutor(8) as pool:
            for rel, msg, ok in pool.map(one, units):
                bad += ok is False
                unchecked += ok is None
                if ok is not True or rel in files:
                    print(f"  {rel}: {msg}")
        print(f"{len(units) - unchecked} compared, {bad} differ, {unchecked} not checked")
        return 1 if bad else 0


def same(files):
    bad = 0
    for rel in files:
        a, b = tokens(head(rel)), tokens((FW / rel).read_text())
        if a != b:
            bad += 1
            i = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
            print(f"  {rel}: code differs, first at: {' '.join(a[max(0, i - 4):i + 5])}  ->  {' '.join(b[max(0, i - 4):i + 5])}")
        else:
            print(f"  {rel}: same code, comments and layout only")
    return 1 if bad else 0


def main():
    args = sys.argv[1:]
    if args[:1] == ["same"]:
        rest = [a for a in args[1:] if a != "--object"]
        files = [str(Path(f).resolve().relative_to(FW)) if Path(f).exists() else f for f in rest] or changed()
        return same_object(files) if "--object" in args else same(files)
    if args and args[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    listing = "--list" in args
    cmd = next((a for a in args if a in ("check", "ratchet")), "")
    names = [a for a in args if a.startswith("RaBbLE")] or MEMBERS
    stored = json.loads(STORE.read_text()) if STORE.exists() else {}
    worse = False
    for m in names:
        if listing:
            for rel, rule, line in scan(m):
                print(f"{m}/{rel}:{line}: {rule}")
            continue
        now, was = counts(m), stored.get(m, {})
        up = {r: n for r, n in now.items() if m in stored and n > was.get(r, 0)}
        worse |= bool(up)
        print(f"{m:15}", "  ".join(f"{r} {n}" + (f" (was {was[r]})" if was.get(r, n) != n else "") for r, n in now.items()) or "clean",
              ("   ROSE: " + ", ".join(up)) if up else "")
        if cmd == "ratchet" and not up:
            stored[m] = now
    if cmd == "ratchet" and not worse:
        STORE.write_text(json.dumps(stored, indent=2) + "\n")
    return 1 if worse and cmd else 0


if __name__ == "__main__":
    sys.exit(main())
