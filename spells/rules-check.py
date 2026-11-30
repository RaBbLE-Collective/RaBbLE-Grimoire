#!/usr/bin/env python3
"""rules-check: every check that enforces RaBbLE-Rules.md, in one command.

Usage:
  python3 spells/rules-check.py [Member]     all checks, or one member's
  python3 spells/rules-check.py --staged     only what the staged files call for (the pre-commit hook; always exits 0)
"""
import runpy
import subprocess
import sys
from pathlib import Path

SPELLS = Path(__file__).resolve().parent
UI = (".html", ".css", ".js", ".mjs", ".qml")
CODE = (".c", ".h", ".py", ".js", ".mjs", ".cjs", ".ts", ".mts", ".rs", ".sh", ".bash")   # what code-lint measures


def run(label, *cmd):
    r = subprocess.run([sys.executable, *(str(c) for c in cmd)], capture_output=True, text=True)
    print(f"{'ok  ' if r.returncode == 0 else 'FAIL'} {label}")
    if r.returncode:
        print("\n".join("     " + x for x in (r.stdout + r.stderr).strip().split("\n")[-12:]))
    return r.returncode


def main():
    """Run the checks the arguments or the staged files call for. Exit 1 if one failed, 0 when staged."""
    staged = "--staged" in sys.argv
    member = next((a for a in sys.argv[1:] if a.startswith("RaBbLE")), None)
    files = []
    if staged:
        out = subprocess.run(["git", "diff", "--cached", "--name-only"], capture_output=True, text=True).stdout
        files = out.split()
        top = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip()
        member = Path(top).name
    wants = lambda *ends: not staged or any(f.endswith(ends) for f in files)
    bad = 0
    if wants("AGENT.md", "RaBbLE-Rules.md"):
        bad += run("rules block in every door", SPELLS / "sync-rules.py", "check")
    if wants("AGENT.md", "CONTEXT.md", "README.md"):
        one = [member] if member and member != "RaBbLE-Collective" else []
        bad += run("doors lead somewhere", SPELLS / "door-check.py", *one)
    if wants(*UI):
        bad += run("pages are thin shells over Aether and NeBuLA", SPELLS / "design-lint.py", "--strict")
    if wants(*UI, ".json", ".qml", ".conf", ".h", ".kdl"):
        bad += run("colour is data", SPELLS / "palette.py", "check")
    # a script without an extension (a git hook, a `bin/` tool) is code too
    bare = any("." not in Path(f).name for f in files)
    measured = runpy.run_path(str(SPELLS / "code-lint.py"))["MEMBERS"]
    if (wants(*CODE) or bare) and member in (None, *measured):
        bad += run("code is commented (ratchet)", SPELLS / "code-lint.py", "check", *([member] if member else []))
    if staged and bad:
        print("     rules: RaBbLE-Grimoire/RaBbLE-Agent/RaBbLE-Rules.md. The commit goes ahead.")
    return 0 if staged else min(bad, 1)


if __name__ == "__main__":
    sys.exit(main())
