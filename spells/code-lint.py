#!/usr/bin/env python3
"""code-lint: can someone else read it? And: did a refactor for reading change anything?

Usage:
  python3 spells/code-lint.py [Member...]            counts per member, language and rule
  python3 spells/code-lint.py --list [Member...]     every finding, file:line
  python3 spells/code-lint.py check [Member...]      exit 1 if a count rose above registry/code-lint.json (a ratchet)
  python3 spells/code-lint.py ratchet [Member...]    store today's counts; refuses to store a higher one
  python3 spells/code-lint.py same [file... | Member...]
                                                     is the code the same as HEAD once comments and layout are removed?
                                                     No arguments: every changed file of every member.
  python3 spells/code-lint.py same --base <rev> [--head <rev>] <Member>
                                                     the same between two commits (--base <sha>^ --head <sha>)
  python3 spells/code-lint.py same --object [file...]
                                                     Pocket C: the same machine code? Compiles HEAD and the working tree
                                                     with the firmware's flags (firmware/build*/compile_commands.json)
                                                     and compares every section and relocation. No files: all changed.

Measured: the shipping code of each member in C, Python, JavaScript, TypeScript, Rust and bash. Not measured: tests,
simulators, vendored and generated code, the Grimoire's log/, Chrysalis and BaBbLE.

Rules (spec RaBbLE-Agent/RaBbLE-Code-Style.md; details in spells/lib/code_rules.py):
  header    a file that does not say what it is for (a licence line alone does not count)
  function  a function of 8 lines or more with no comment above it or at its start (a Python docstring counts)
  packed    C: a line with three statements or more
  long      C: a line over 120 columns
`code-lint: ok, <reason>` on a line exempts it.

`same` passes only what it can prove (spells/lib/code_same.py): an added or deleted file, a changed file mode and a
changed file in a language it cannot read all fail. Markdown, the Grimoire's log/ and the ratchet store are not code.
"""
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "lib"))
from code_rules import LINT                      # noqa: E402  (the path above must come first)
from code_same import prove, same_object         # noqa: E402

GRIM = Path(__file__).resolve().parents[1]
ROOT = GRIM.parent
STORE = GRIM / "registry/code-lint.json"
FW = ROOT / "RaBbLE-Pocket/firmware"
# The releasing repos and Xperimental. Chrysalis (the genesis archive) and BaBbLE (raw intake) are left out on purpose.
MEMBERS = ["RaBbLE-Grimoire", "RaBbLE-Collective", "RaBbLE-Aether", "RaBbLE-NeBuLA", "RaBbLE-World", "RaBbLE-sCoRE",
           "RaBbLE-OS", "RaBbLE-Pocket", "RaBbLE-ScRiBbLE", "RaBbLE-Xperimental"]

EXTENSIONS = {".c": "c", ".h": "c", ".py": "python", ".js": "js", ".mjs": "js", ".cjs": "js", ".ts": "ts",
              ".mts": "ts", ".rs": "rust", ".sh": "bash", ".bash": "bash"}
PROOF_ONLY = {".cpp": "cpp", ".hpp": "cpp", ".cc": "cpp"}       # `same` reads these; no member ships any to measure
# Not shipping code. The C pattern is the S364 one, unchanged: the stored Pocket counts depend on it.
SKIP_C = re.compile(r"(^|/)(managed_components|build[^/]*|third_party|lv_hook|test|sim|planning)/|font|_glyphs|\.inc\.")
SKIP = re.compile(r"(^|/)(node_modules|dist|build[^/]*|vendor[^/]*|third_party|managed_components|\.venv|lv_hook|"
                  r"tests?|sim|planning)/|(^|/)(test_[^/]*\.py|conftest\.py|[^/]*_test\.(py|rs|sh)|"
                  r"[^/]*[.-](test|spec)\.([mc]?[jt]s|sh))$|\.min\.js$")
SKIP_MEMBER = {"RaBbLE-Grimoire": re.compile(r"^log/")}          # history and one-off plan scripts
# Changed files that `same` lists but does not hold against a batch: prose and records, never run.
NOT_CODE = re.compile(r"\.md$")
NOT_CODE_MEMBER = {"RaBbLE-Grimoire": re.compile(r"^(log/|registry/code-lint\.json$)")}


def repo(member):
    """The member's checkout. The Collective is the root that holds the others."""
    return ROOT if member == "RaBbLE-Collective" else ROOT / member


def git(base, *args):
    """stdout of a git command in `base`; raises if git fails."""
    return subprocess.run(["git", "-C", str(base), *args], capture_output=True, text=True, check=True,
                          errors="replace").stdout


def language(path, first_line=""):
    """The language of a file from its name, or from its `#!` line when it has no extension. None: not one we read."""
    suffix = Path(path).suffix
    if suffix:
        return EXTENSIONS.get(suffix) or PROOF_ONLY.get(suffix)
    if first_line.startswith("#!"):
        if re.search(r"\bpython[\d.]*\b", first_line):
            return "python"
        if re.search(r"\b(bash|sh)\b", first_line):
            return "bash"
        if re.search(r"\bnode\b", first_line):
            return "js"
    return None


def scan(member):
    """(language, path, [(rule, line)]) for every measured file of a member, clean files included."""
    base = repo(member)
    for rel in git(base, "ls-files", "-z").split("\0"):
        path = base / rel
        if not rel or path.is_symlink() or not path.is_file():
            continue
        first = ""
        if not path.suffix:
            with path.open(errors="replace") as f:
                first = f.readline(200)
        lang = language(rel, first)
        if lang not in LINT:
            continue
        skip = SKIP_C if lang == "c" else SKIP
        if skip.search(rel) or (member in SKIP_MEMBER and SKIP_MEMBER[member].search(rel)):
            continue
        yield lang, rel, LINT[lang](path.read_text(errors="replace"))


def counts(member):
    """{language: {rule: findings}}. A language with files and no findings is present and empty."""
    total = {}
    for lang, _, found in scan(member):
        total.setdefault(lang, Counter()).update(rule for rule, _ in found)
    return {lang: dict(sorted(c.items())) for lang, c in sorted(total.items())}


# ── counting and the ratchet ─────────────────────────────────────────────────
def report(command, names):
    """Print the counts; for `check` and `ratchet`, compare with the store. Returns the exit status."""
    stored = json.loads(STORE.read_text()) if STORE.exists() else {}
    worse = False
    for member in names:
        if not (repo(member) / ".git").exists():
            print(f"{member:20} not cloned, skipped")
            continue
        now = counts(member)
        for lang, rules in now.items():
            was = stored.get(member, {}).get(lang)
            if was is None:
                # no baseline yet: `ratchet` stores the first one, `check` accepts only a clean language
                up = [r for r, n in rules.items() if n] if command == "check" else []
                note = "   NO BASELINE" if up else ("   first baseline" if command == "ratchet" else "")
            else:
                up = [r for r, n in rules.items() if n > was.get(r, 0)]
                note = "   ROSE: " + ", ".join(up) if up else ""
            worse |= bool(up)
            shown = "  ".join(f"{r} {n}" + (f" (was {was[r]})" if was and was.get(r, n) != n else "")
                              for r, n in rules.items())
            print(f"{member:20} {lang:7} {shown or 'clean'}{note}")
        stored[member] = now
    if command == "ratchet" and not worse:
        STORE.write_text(json.dumps(stored, indent=2) + "\n")
    elif command == "ratchet":
        print("nothing stored: a count rose")
    return 1 if worse and command else 0


def listing(names):
    """Every finding as Member/path:line: rule."""
    for member in names:
        if (repo(member) / ".git").exists():
            for _, rel, found in scan(member):
                for rule, line in sorted(found, key=lambda f: f[1]):
                    print(f"{member}/{rel}:{line}: {rule}")
    return 0


# ── did it change anything ───────────────────────────────────────────────────
def changes(base_dir, base, head):
    """[(status, old mode, new mode, path)] between `base` and `head` (None: the working tree, untracked included)."""
    revisions = [base, head] if head else [base]
    fields = git(base_dir, "diff", "--raw", "-z", "--no-renames", *revisions, "--").split("\0")
    out = []
    for meta, path in zip(fields[::2], fields[1::2]):
        old_mode, new_mode, _, _, status = meta.lstrip(":").split()
        out.append((status, old_mode, new_mode, path))
    if not head:
        untracked = git(base_dir, "ls-files", "-z", "--others", "--exclude-standard").split("\0")
        out += [("A", "000000", "100644", path) for path in untracked if path]
    return out


def judge(member, change, base, head):
    """(True proven / False not / None not code, message) for one changed file of a member."""
    status, old_mode, new_mode, rel = change
    base_dir = repo(member)
    not_code = NOT_CODE.search(rel) or (member in NOT_CODE_MEMBER and NOT_CODE_MEMBER[member].search(rel))
    if not_code:
        return None, "not code, not part of the proof"
    if status == "A":
        return False, "added: a new file is not a comment"
    if status == "D":
        return False, "deleted"
    if status not in ("M", "T"):
        return False, f"git status {status}: cannot prove"
    if old_mode != new_mode and new_mode != "000000":
        return False, f"file mode changed {old_mode} -> {new_mode}"
    try:
        old = git(base_dir, "show", f"{base}:{rel}")
        new = git(base_dir, "show", f"{head}:{rel}") if head else (base_dir / rel).read_text(errors="replace")
    except (subprocess.CalledProcessError, OSError):
        return False, "no such file in one of the two versions"
    lang = language(rel, old.split("\n", 1)[0])
    if not lang:
        return False, "cannot prove: not a language this spell reads"
    why = prove(lang, old, new, root=ROOT)
    if why:
        return False, why
    return True, "same code, comments and layout only" if old != new else "unchanged"


def locate(argument):
    """(member, path inside it) for a file named from here, from the Collective root, or from the Pocket firmware."""
    candidates = [Path(argument), ROOT / argument, FW / argument]
    # a deleted file is still a question worth answering: take it as named from the Collective root
    found = next((c for c in candidates if c.is_file()), ROOT / argument)
    if found.is_dir() or not found.parent.is_dir():
        sys.exit(f"code-lint same: name files or a member, not {argument}")
    top = Path(git(found.resolve().parent, "rev-parse", "--show-toplevel").strip())
    member = "RaBbLE-Collective" if top == ROOT else top.name
    return member, str(found.resolve().relative_to(top))


def take_option(args, name, default):
    """Remove `name <value>` from args and return the value."""
    if name not in args:
        return default
    i = args.index(name)
    if i + 1 >= len(args):
        sys.exit(f"code-lint same: {name} needs a revision")
    value = args[i + 1]
    del args[i:i + 2]
    return value


def same(args):
    """The `same` command. Exit 0 only if every file in question is proven (or is not code)."""
    base = take_option(args, "--base", "HEAD")
    head = take_option(args, "--head", None)
    if "--object" in args:
        files = [locate(a)[1] for a in args if a != "--object"]
        files = [str((ROOT / "RaBbLE-Pocket" / f).relative_to(FW)) for f in files]
        if not files:
            out = git(FW, "diff", "--name-only", "--relative", "HEAD", "--", "*.c", "*.h").split()
            files = [f for f in out if (FW / f).exists()]
        return same_object(FW, files)

    members = [a for a in args if a in MEMBERS]
    wanted = [locate(a) for a in args if a not in MEMBERS]
    if (base != "HEAD" or head) and not members and not wanted:
        sys.exit("code-lint same: --base and --head are one repository's revisions: name the member")
    if not members:
        members = sorted({m for m, _ in wanted}) or [m for m in MEMBERS if (repo(m) / ".git").exists()]

    proven = failed = other = 0
    for member in members:
        found = changes(repo(member), base, head)
        paths = [p for m, p in wanted if m == member]
        if paths:
            by_path = {c[3]: c for c in found}
            found = [by_path.get(p, ("M", "100644", "100644", p)) for p in paths]
        for change in found:
            ok, message = judge(member, change, base, head)
            # a file named on the command line must be proven: "not code" is no answer to a direct question
            if ok is None and paths:
                ok, message = False, "cannot prove: not code"
            proven += ok is True
            failed += ok is False
            other += ok is None
            if ok is not None:
                print(f"  {member}/{change[3]}: {message}")
    print(f"{proven} proven, {failed} NOT proven, {other} not code")
    return 1 if failed else 0


def main():
    """Read the command line and run one command. Returns the exit status."""
    args = sys.argv[1:]
    if args[:1] == ["same"]:
        return same(args[1:])
    if args and args[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    unknown = [a for a in args if a not in MEMBERS and a not in ("check", "ratchet", "--list")]
    if unknown:
        sys.exit(f"code-lint: unknown argument {unknown[0]}. Members: {', '.join(MEMBERS)}")
    names = [a for a in args if a in MEMBERS] or MEMBERS
    if "--list" in args:
        return listing(names)
    return report(next((a for a in args if a in ("check", "ratchet")), ""), names)


if __name__ == "__main__":
    sys.exit(main())
