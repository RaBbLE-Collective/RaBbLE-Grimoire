#!/usr/bin/env python3
"""Tests spells/code-lint.py on a throwaway Collective: the rules, the ratchet and the comments-only proof.

Usage: python3 spells/tests/code-lint.test.py
Copies the spell and its libraries into a temporary Grimoire beside a temporary member, so nothing real is touched.
JavaScript and TypeScript need esbuild: RaBbLE-NeBuLA/node_modules is linked into the sandbox.

For each language the proof must pass a comment-only edit and fail a one-character code edit. Exit 1 on any failure.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REAL = Path(__file__).resolve().parents[2]          # the real Grimoire
MEMBER = "RaBbLE-sCoRE"                             # any measured member name; the sandbox's copy is empty
failures = []


def check(name, condition, detail=""):
    """Record and print one result."""
    print(f"  {'ok  ' if condition else 'FAIL'} {name}")
    if not condition:
        failures.append(name)
        if detail:
            print("       " + detail.strip().replace("\n", "\n       ")[-600:])


# ── the fixtures ─────────────────────────────────────────────────────────────
# Per language: a file, then edits as (old text, new text). Each edit is applied alone to the original file.
FIXTURES = {
    "a.py": {
        "text": '''#!/usr/bin/env python3
LIMIT = 3


def total(values):
    result = 0
    for v in values:
        result += v
    if result > LIMIT:
        result = LIMIT
    print("# not a comment")
    return result
''',
        "pass": [("def total(values):\n", 'def total(values):\n    """The sum of `values`, at most LIMIT."""\n'),
                 ("LIMIT = 3\n", "# the largest total\nLIMIT = 3  # items\n"),
                 ("#!/usr/bin/env python3\n", '#!/usr/bin/env python3\n"""Adds numbers up."""\n')],
        "fail": [("LIMIT = 3", "LIMIT = 4"), ("result += v", "result -= v"), ("# not a", "# nop a"),
                 ("    return result", "        return result"), ("env python3", "env python2")],
    },
    "a.js": {
        "text": '''const LIMIT = 3;

export function total(values) {
  let result = 0;
  for (const v of values) {
    result += v;
  }
  const link = 'http://x/*y*/';
  const pattern = /[/*]+/g;
  const text = `a ${result} // not a comment`;
  return Math.min(result, LIMIT);
}
''',
        "pass": [("export function", "/**\n * The sum of `values`.\n * @param {number[]} values\n */\nexport function"),
                 ("result += v;", "result += v;   // running sum"),
                 ("const LIMIT = 3;", "const LIMIT = /* items */ 3;")],
        "fail": [("LIMIT = 3", "LIMIT = 4"), ("result += v", "result -= v"), ("/[/*]+/g", "/[/*]*/g"),
                 ("// not a", "// nop a"), ("x/*y*/", "x/*z*/"), ("return Math", "return\nMath"),
                 ("return Math", "return /*\n*/ Math")],
    },
    "a.ts": {
        "text": '''export function total(values: number[], limit: number = 3): number {
  let result: number = 0;
  for (const v of values) {
    result += v;
  }
  return Math.min(result, limit);
}
''',
        "pass": [("export function", "/** The sum of `values`. */\nexport function"),
                 ("let result: number = 0;", "let result: number = 0; // sum")],
        # a changed type is invisible to esbuild, which erases types: the token comparison must see it
        "fail": [("limit: number = 3", "limit: numbex = 3"), ("= 3)", "= 4)"), ("result += v", "result -= v")],
    },
    "a.rs": {
        "text": '''const LIMIT: u32 = 3;

pub fn total<'a>(values: &'a [u32]) -> u32 {
    let mut result = 0;
    for v in values {
        result += v;
    }
    let _text = r#"// not a comment"#;
    let _quote = '"';
    result.min(LIMIT)
}
''',
        "pass": [("pub fn", "/// The sum of `values`, at most LIMIT.\npub fn"),
                 ("result += v;", "result += v; /* running /* nested */ sum */"),
                 ("const LIMIT", "//! Adds numbers up.\n// items\nconst LIMIT")],
        "fail": [("u32 = 3", "u32 = 4"), ("result += v", "result -= v"), ("// not a", "// nop a"), ("'\"'", "'x'"),
                 ("pub fn", "/// ```\n/// total(&[]);\n/// ```\npub fn")],
    },
    "a.sh": {
        "text": '''#!/usr/bin/env bash
LIMIT=3
total() {
    local result=0 v
    for v in "$@"; do
        result=$(( result + v ))
    done
    echo "# not a comment ${#result}"
    cat <<EOF
# heredoc text

more
EOF
    echo "$result"
}
''',
        "pass": [("total() {\n", "# total <numbers...>: their sum\ntotal() {\n"),
                 ("    local result=0 v\n", "    # the running sum\n\n    local result=0 v   # counter\n"),
                 ("LIMIT=3\n", "LIMIT=3     # items\n")],
        "fail": [("LIMIT=3", "LIMIT=4"), ("result + v", "result - v"), ("# not a", "# nop a"),
                 ("# heredoc text", "# heredoc test"), ("text\n\nmore", "text\n\n\nmore"), ("env bash", "env sash")],
    },
    "a.c": {
        "text": '''static const int LIMIT = 3;
int total(const int *values, int count)
{
    int result = 0;
    for (int i = 0; i < count; i++) {
        result += values[i];
    }
    const char *text = "/* not a comment */";
    return result < LIMIT ? result : LIMIT;
}
''',
        "pass": [("int total", "/* the sum of `count` values */\nint total")],
        "fail": [("LIMIT = 3", "LIMIT = 4"), ("result += values", "result -= values"), ("not a", "nop a")],
    },
}

# Comments that a running program reads: (file name, original, old text, new text)
GUARDS = [
    ("route.py", '@router.get("/x")\ndef x():\n    return 1\n',
     "def x():\n", 'def x():\n    """Now published in the API description."""\n'),
    ("model.py", "class Body(BaseModel):\n    name: str\n",
     "class Body(BaseModel):\n", 'class Body(BaseModel):\n    """Now in the schema."""\n'),
    ("usage.py", '"""Usage: run it."""\nprint(__doc__)\n', "Usage: run it.", "Usage: run them."),
    ("help.sh", '#!/bin/bash\n# Usage: help.sh\nset -u\nsed -n 2,2p "$0"\n',
     "# Usage: help.sh", "# Usage: help.sh [-x]"),
    ("cli.rs", "#[derive(Parser)]\nstruct Cli {\n    name: String,\n}\n",
     "    name", "    /// Shown in --help.\n    name"),
]

# Lint: (file name, text, expected findings as a sorted list of rules). A comment on the line directly above a function
# counts as its comment, so a header meant only as a header is followed by a blank line.
LONG_BODY = "".join(f"    x{i} = {i}\n" for i in range(8))
JS_BODY = "".join(f"  const x{i} = {i};\n" for i in range(8))
SH_BODY = "".join(f"    echo {i}\n" for i in range(8))
RS_BODY = "".join(f"    let _x{i} = {i};\n" for i in range(8))
HEAD = "what this file is for"
LINTS = [
    ("bare.py", f"def f():\n{LONG_BODY}", ["function", "header"]),
    ("doc.py", f'"""{HEAD}."""\ndef f():\n    """Does."""\n{LONG_BODY}', []),
    ("above.py", f"# {HEAD}\n\n# does\n@cache\ndef f():\n{LONG_BODY}", []),
    ("short.py", f"# {HEAD}\ndef f():\n    return 1\n", []),
    ("noqa.py", f"# {HEAD}\n# noqa\ndef f():\n{LONG_BODY}", ["function"]),
    ("exempt.py", f"# {HEAD}\ndef f():  # code-lint: ok, generated table\n{LONG_BODY}", []),
    ("bare.js", f"function f() {{\n{JS_BODY}}}\nclass A {{\n  g(a, b) {{\n{JS_BODY}  }}\n}}\n"
                f"const h = async (a) => {{\n{JS_BODY}}};\n", ["function", "function", "function", "header"]),
    ("doc.js", f"// {HEAD}\n\n/** does */\nfunction f() {{\n{JS_BODY}}}\nfunction g() {{\n  // does\n{JS_BODY}}}\n"
               f"list.forEach((v) => {{\n{JS_BODY}}});\n", []),
    ("param.js", f"// {HEAD}\n\nfunction f(\n  // the first\n  a,\n) {{\n{JS_BODY}}}\n", ["function"]),
    ("bare.ts", f"// {HEAD}\n\nfunction f(): {{ a: number }} {{\n{JS_BODY}}}\n", ["function"]),
    ("bare.rs", f"fn f() {{\n{RS_BODY}}}\n", ["function", "header"]),
    ("doc.rs", f"//! {HEAD}\n/// does\n#[inline]\nfn f() {{\n{RS_BODY}}}\n#[cfg(test)]\nmod tests {{\n"
               f"    fn helper() {{\n{RS_BODY}    }}\n}}\n", []),
    ("bare.sh", f"#!/bin/bash\nf() {{\n{SH_BODY}}}\n", ["function", "header"]),
    ("doc.sh", f"#!/bin/bash\n# {HEAD}\n\n# does\nf() {{\n{SH_BODY}}}\nfunction g {{ # does\n{SH_BODY}}}\n", []),
    ("tricky.sh", f"#!/bin/bash\n# {HEAD}\nf() {{ [[ -n $1 ]] && echo \"}}\" ${{#1}}; }}\n", []),
    ("made.js", "// generated by a spell. Do not edit\nfunction f() {\n" + JS_BODY + "}\n", []),
    ("maker.py", f'"""Writes the generated table."""\ndef f():\n{LONG_BODY}', ["function"]),
]


def build_sandbox(root):
    """A Grimoire holding a copy of the spell, and one empty member repository."""
    spells = root / "RaBbLE-Grimoire/spells"
    shutil.copytree(REAL / "spells/lib", spells / "lib", ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copy(REAL / "spells/code-lint.py", spells)
    (root / "RaBbLE-Grimoire/registry").mkdir()
    modules = REAL.parent / "RaBbLE-NeBuLA/node_modules"
    (root / "RaBbLE-NeBuLA").mkdir()
    if modules.exists():
        os.symlink(modules, root / "RaBbLE-NeBuLA/node_modules")
    member = root / MEMBER
    member.mkdir()
    return spells / "code-lint.py", member


def git(member, *args):
    """A git command in the sandbox member, with a test identity and no hooks."""
    identity = ["-c", "user.name=t", "-c", "user.email=t@t", "-c", "core.hooksPath=/dev/null"]
    subprocess.run(["git", "-C", str(member), *identity, *args], check=True, capture_output=True)


def run(spell, *args):
    """(exit status, output) of the sandbox spell."""
    r = subprocess.run([sys.executable, str(spell), *args], capture_output=True, text=True, cwd=spell.parents[2])
    return r.returncode, r.stdout + r.stderr


def commit(member, files, message):
    """Write {name: text} into the member and commit everything."""
    for name, text in files.items():
        (member / name).write_text(text)
    git(member, "add", "-A")
    git(member, "commit", "-qm", message)


def edited(member, spell, name, original, old, new):
    """Apply one edit, run `same` on that file, restore. Returns (status, output)."""
    assert original.count(old) >= 1, f"fixture {name} lacks {old!r}"
    (member / name).write_text(original.replace(old, new, 1))
    result = run(spell, "same", f"{MEMBER}/{name}")
    (member / name).write_text(original)
    return result


def test_proof(spell, member):
    """T1: per language, each comment edit passes and each code edit fails, alone and as a batch."""
    print("T1 same: comment-only edits pass, one-character code edits fail")
    for name, fixture in FIXTURES.items():
        for old, new in fixture["pass"]:
            status, out = edited(member, spell, name, fixture["text"], old, new)
            check(f"{name} comment edit passes: {new.strip()[:40]!r}", status == 0 and "same code" in out, out)
        for old, new in fixture["fail"]:
            status, out = edited(member, spell, name, fixture["text"], old, new)
            check(f"{name} code edit fails: {old!r} -> {new[:30]!r}", status == 1 and "NOT proven" in out, out)
        # all the comment edits together, as a documentation batch makes them
        text = fixture["text"]
        for old, new in fixture["pass"]:
            text = text.replace(old, new, 1)
        (member / name).write_text(text)
    status, out = run(spell, "same", MEMBER)
    every_one = status == 0 and f"{len(FIXTURES)} proven" in out
    check("a whole batch of comments passes, all languages together", every_one, out)
    (member / "a.py").write_text((member / "a.py").read_text().replace("LIMIT = 3", "LIMIT = 5"))
    status, out = run(spell, "same")
    check("one changed number fails the whole batch", status == 1 and "1 NOT proven" in out, out)
    git(member, "checkout", "-q", ".")


def test_guards(spell, member):
    """T2: each comment a program reads must fail the proof when it changes."""
    print("T2 same: comments that a program reads are code")
    commit(member, {g[0]: g[1] for g in GUARDS}, "guards")
    for name, original, old, new in GUARDS:
        status, out = edited(member, spell, name, original, old, new)
        check(f"{name}: a published comment changed, fails", status == 1, out)


def test_files(spell, member):
    """T3: added, deleted, mode and data changes fail; markdown does not; commits compare too."""
    print("T3 same: what is not a comment")
    commit(member, {"notes.md": "x\n", "data.json": "{}\n"}, "files")

    def expect(name, status_wanted, make):
        """Make one change, check the exit status of `same`, and put the tree back."""
        make()
        status, out = run(spell, "same", MEMBER)
        check(name, status == status_wanted, out)
        git(member, "reset", "-q", "--hard")
        git(member, "clean", "-qfd")
    expect("a new file fails", 1, lambda: (member / "new.py").write_text("x = 1\n"))
    expect("a deleted file fails", 1, lambda: (member / "a.py").unlink())
    expect("a changed file mode fails", 1, lambda: (member / "a.sh").chmod(0o755))
    expect("a changed data file fails", 1, lambda: (member / "data.json").write_text('{"a": 1}\n'))
    expect("markdown is not code", 0, lambda: (member / "notes.md").write_text("y\n"))
    (member / "a.py").write_text("# documented\n" + FIXTURES["a.py"]["text"])
    git(member, "commit", "-qam", "comment")
    status, out = run(spell, "same", "--base", "HEAD^", "--head", "HEAD", MEMBER)
    # the comment went above the `#!` line, which then is no longer the first line
    check("between two commits: a comment above `#!` fails", status == 1, out)
    commit(member, {"a.py": FIXTURES["a.py"]["text"]}, "back")
    commit(member, {"a.py": FIXTURES["a.py"]["text"] + "# the end\n"}, "comment")
    status, out = run(spell, "same", "--base", "HEAD^", "--head", "HEAD", MEMBER)
    check("between two commits: a comment passes", status == 0 and "1 proven" in out, out)
    status, out = run(spell, "same", f"{MEMBER}/missing.py")
    check("a file that never existed fails", status != 0, out)


def test_rules(spell, member):
    """T4: the findings --list reports for each lint fixture."""
    print("T4 lint: each rule, each language")
    git(member, "rm", "-qr", ".")
    commit(member, {name: text for name, text, _ in LINTS}, "lint")
    status, out = run(spell, "--list", MEMBER)
    for name, _, expected in LINTS:
        found = sorted(line.rsplit(": ", 1)[1] for line in out.splitlines() if line.startswith(f"{MEMBER}/{name}:"))
        check(f"{name}: {expected or 'clean'}", found == expected, f"found {found}\n{out if status else ''}")


def test_ratchet(spell, member, store):
    """T5: first baseline, pass, rise, refusal and lowering. `store` is the sandbox's JSON."""
    print("T5 the ratchet")
    status, out = run(spell, "check", MEMBER)
    check("check fails with no baseline", status == 1 and "NO BASELINE" in out, out)
    status, out = run(spell, "ratchet", MEMBER)
    stored = json.loads(store.read_text())[MEMBER]
    languages = {"bash", "js", "python", "rust", "ts"}
    check("ratchet stores the first baseline, by language", status == 0 and set(stored) == languages, out)
    status, out = run(spell, "check", MEMBER)
    check("check passes on the same tree", status == 0, out)
    commit(member, {"more.py": f"# {HEAD}\n\ndef g():\n{LONG_BODY}"}, "worse")
    status, out = run(spell, "check", MEMBER)
    check("check fails when a count rises", status == 1 and "ROSE" in out, out)
    status, out = run(spell, "ratchet", MEMBER)
    check("ratchet refuses a higher count", status == 1 and json.loads(store.read_text())[MEMBER] == stored, out)
    git(member, "rm", "-q", "more.py", "bare.py")
    status, out = run(spell, "ratchet", MEMBER)
    lower = json.loads(store.read_text())[MEMBER]["python"].get("function", 0)
    check("ratchet lowers a count", status == 0 and lower == stored["python"]["function"] - 1, out)


def main():
    """Build the sandbox, run every test in order (each leaves the member for the next)."""
    with tempfile.TemporaryDirectory(prefix="code-lint-test-") as tmp:
        root = Path(tmp).resolve()
        spell, member = build_sandbox(root)
        git(member, "init", "-q")
        commit(member, {name: f["text"] for name, f in FIXTURES.items()}, "fixtures")
        test_proof(spell, member)
        test_guards(spell, member)
        test_files(spell, member)
        test_rules(spell, member)
        test_ratchet(spell, member, root / "RaBbLE-Grimoire/registry/code-lint.json")
    print(f"{len(failures)} failed" if failures else "all passed")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
