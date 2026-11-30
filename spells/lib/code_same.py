"""code_same: prove that two versions of a source file differ only in comments and layout.

Called by `spells/code-lint.py same`. Rule 4 (RaBbLE-Rules.md): a change made for the reader must not change behaviour,
and must prove it. `prove(language, old, new)` returns None when the proof holds, else the reason it does not.

How each language is compared:
  c, cpp   the tokens a compiler reads, comments and whitespace removed (machine code: `same --object`, below)
  python   the syntax tree with every docstring removed
  js, ts   the tokens with their line breaks (JavaScript inserts semicolons at line ends), AND esbuild's reprint
           with comments removed. esbuild alone would erase a changed TypeScript type.
  rust     the tokens. Doc comments are attributes to the compiler: see the guards.
  bash     what `bash --pretty-print` reads back (bash's own parser, nothing is run), plus every multi-line string
           and heredoc, whose blank lines the printer comparison ignores; and `bash -n`.

Guards: comments that a running program reads are code. They fail the proof when they change:
  a first line `#!`; a Python docstring that something reads at run time (`__doc__`, a web route, a command or tool
  decorator, a pydantic model); the header of a shell script that prints its own lines; Rust doc comments in a file
  that derives command-line help from them, and Rust doc code blocks (`cargo test` runs them).

Limits: a layout-only change passes in C, Python, Rust and bash. The guards look at one file at a time.

evolve ~ grimoire >> the comments-only proof, for every language we write // %S378_SAME%
"""
import ast
import io
import json
import os
import re
import shlex
import shutil
import subprocess
import tempfile
import tokenize
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from code_lexers import Lines, ShellScan, lex_js, lex_rust
from code_rules import blank, parse_python

CONTEXT_TOKENS = 4      # tokens printed either side of the first difference


def first_token_difference(old, new):
    """A message naming the first place two token lists differ. Each item is (comparable value, shown text, line)."""
    i = next((i for i, (a, b) in enumerate(zip(old, new)) if a[0] != b[0]), min(len(old), len(new)))

    def around(items):
        return " ".join(x[1] for x in items[max(0, i - CONTEXT_TOKENS):i + CONTEXT_TOKENS + 1])
    line = new[min(i, len(new) - 1)][2] if new else 1
    return f"code differs at line {line}: {around(old)}  ->  {around(new)}"


def compare_tokens(old, new):
    """None if the two (value, text, line) lists hold the same values."""
    if [x[0] for x in old] == [x[0] for x in new]:
        return None
    return first_token_difference(old, new)


# ── C ────────────────────────────────────────────────────────────────────────
C_TOKEN = re.compile(r'"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'|[A-Za-z_]\w*|\.?\d[\w.]*(?:[eEpP][+-]?\w+)?|\S')


def c_tokens(text):
    """The code as a C compiler reads it: strings kept, comments and whitespace gone."""
    joined = re.sub(r"\\\n", " ", blank(text, strings=False))
    return [(m.group(0), m.group(0), joined.count("\n", 0, m.start()) + 1) for m in C_TOKEN.finditer(joined)]


def prove_c(old, new):
    """Tokens only: a `#define` split over lines differently also passes. `same --object` is the stronger proof."""
    return compare_tokens(c_tokens(old), c_tokens(new))


# ── Python ───────────────────────────────────────────────────────────────────
# A docstring under one of these decorators is published: web route descriptions, command help, tool descriptions.
READS_DOCSTRING = {"get", "post", "put", "patch", "delete", "websocket", "route", "api_route", "command", "tool"}
HAS_DOCSTRING = (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)


def runtime_docstrings(tree, text):
    """{name: docstring or None} for every object in the file whose docstring a running program reads."""
    out = {}
    names = {t.string for t in tokenize.generate_tokens(io.StringIO(text).readline) if t.type == tokenize.NAME}
    if "__doc__" in names:
        out["the module"] = ast.get_docstring(tree, clean=False)
    models = {"BaseModel"}
    for node in ast.walk(tree):
        if isinstance(node, ast.ClassDef):
            bases = {ast.unparse(b).split(".")[-1] for b in node.bases}
            if bases & models:
                models.add(node.name)
                out[f"class {node.name} (line {node.lineno})"] = ast.get_docstring(node, clean=False)
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            for d in node.decorator_list:
                target = d.func if isinstance(d, ast.Call) else d
                last = ast.unparse(target).split(".")[-1]
                # a route is written `router.get(...)`; a bare `@get` is some other thing
                if last in READS_DOCSTRING and (isinstance(target, ast.Attribute) or last in ("tool", "command")):
                    out[f"{node.name}()"] = ast.get_docstring(node, clean=False)
    return out


def strip_docstrings(tree):
    """Remove each module, class and function docstring from the tree, in place."""
    for node in ast.walk(tree):
        if isinstance(node, HAS_DOCSTRING) and node.body:
            first = node.body[0]
            is_text = isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant)
            if is_text and isinstance(first.value.value, str):
                node.body = node.body[1:]
    return tree


def python_difference_line(old, new, line=1):
    """The line in the new file of the first statement that differs between two syntax trees."""
    line = getattr(new, "lineno", line)
    if type(old) is not type(new):
        return line
    for field in getattr(old, "_fields", ()):
        a, b = getattr(old, field, None), getattr(new, field, None)
        pairs = list(zip(a, b)) if isinstance(a, list) and isinstance(b, list) else [(a, b)]
        for x, y in pairs:
            if isinstance(x, ast.AST) and isinstance(y, ast.AST) and ast.dump(x) != ast.dump(y):
                return python_difference_line(x, y, line)
    return line


def published(tree, text):
    """The run-time docstrings as sorted (name, docstring) pairs. Line numbers are dropped: comments move them."""
    found = runtime_docstrings(tree, text)
    return sorted((re.sub(r" \(line \d+\)", "", name), doc or "") for name, doc in found.items())


def prove_python(old, new):
    """The same syntax tree once docstrings are removed, and no published docstring changed."""
    try:
        a, b = parse_python(old), parse_python(new)
    except SyntaxError as e:
        return f"does not parse: line {e.lineno}: {e.msg}"
    published_old, published_new = published(a, old), published(b, new)    # read before the docstrings are stripped
    strip_docstrings(a)
    strip_docstrings(b)
    if ast.dump(a) != ast.dump(b):
        return f"code differs at line {python_difference_line(a, b)}"
    if published_old != published_new:
        changed = sorted({name for name, _ in set(published_new) ^ set(published_old)})
        return f"a docstring that is read at run time changed ({', '.join(changed)}): write a # comment instead"
    return None


# ── JavaScript and TypeScript ────────────────────────────────────────────────
def js_tokens(text):
    """Each token with whether a line break comes before it: moving one can change what the code does."""
    lines = Lines(text)
    tokens, _ = lex_js(text)
    return [((t.text, t.newline_before and i > 0), t.text, lines.of(t.start)) for i, t in enumerate(tokens)]


def find_esbuild(root):
    """The esbuild binary: on PATH, or in a member's node_modules (NeBuLA and Aether carry it). None if absent."""
    local = [root / m / "node_modules/.bin/esbuild" for m in ("RaBbLE-NeBuLA", "RaBbLE-Aether")]
    found = next((str(p) for p in local if p.exists()), None)
    return shutil.which("esbuild") or found


def esbuild_print(esbuild, text, loader):
    """(esbuild's reprint of the source without comments or layout, error text)."""
    r = subprocess.run([esbuild, f"--loader={loader}", "--minify-whitespace", "--legal-comments=none",
                        "--log-level=error"], input=text, capture_output=True, text=True)
    return (None, r.stderr.strip()) if r.returncode else (r.stdout, "")


def prove_js(old, new, loader="js", root=None):
    """Both proofs must hold: the tokens with their line breaks, and esbuild's reprint. `loader`: "js" or "ts"."""
    esbuild = find_esbuild(root)
    if not esbuild:
        return "cannot prove: no esbuild (run `npm install` in RaBbLE-NeBuLA)"
    after, error = esbuild_print(esbuild, new, loader)
    if after is None:
        return "does not parse: " + " ".join(error.split())[:300]
    by_tokens = compare_tokens(js_tokens(old), js_tokens(new))
    if by_tokens:
        return by_tokens
    before, error = esbuild_print(esbuild, old, loader)
    if before is None:
        return "cannot prove: the old version does not parse: " + " ".join(error.split())[:300]
    return None if before == after else "esbuild reads the two versions differently"


# ── Rust ─────────────────────────────────────────────────────────────────────
RUST_DOC = re.compile(r"^(///(?!/)|//!|/\*\*(?!\*|/)|/\*!)")
RUST_HELP_DERIVE = {"Parser", "Subcommand", "Args", "ValueEnum", "CommandFactory", "JsonSchema"}


def rust_tokens(text):
    """Each token with whether it is glued to the mark before it, as compare_tokens wants them."""
    lines = Lines(text)
    tokens, _ = lex_rust(text)
    return [((t.text, t.glued), t.text, lines.of(t.start)) for t in tokens]


def rust_guarded_docs(text):
    """The doc comment text that changes behaviour in this file: all of it, only code blocks, or none."""
    tokens, comments = lex_rust(text)
    docs = [c.text for c in comments if RUST_DOC.match(c.text)]
    if RUST_HELP_DERIVE & {t.text for t in tokens} and "derive" in {t.text for t in tokens}:
        return "derive", docs
    body = "\n".join(re.sub(r"^\s*(///|//!|\*)\s?", "", line) for d in docs for line in d.split("\n"))
    return "doctest", re.findall(r"^\s*```.*?^\s*```", body, flags=re.M | re.S)


def prove_rust(old, new):
    """The same tokens, and no doc comment that a derive or `cargo test` reads has changed."""
    by_tokens = compare_tokens(rust_tokens(old), rust_tokens(new))
    if by_tokens:
        return by_tokens
    (kind_old, docs_old), (kind_new, docs_new) = rust_guarded_docs(old), rust_guarded_docs(new)
    if docs_old != docs_new:
        if kind_new == "derive":
            return "doc comments changed in a file that derives help or a schema from them: use // instead"
        return "a code block in a doc comment changed: `cargo test` runs those. Mark it ```text, or use //"
    return None


# ── bash ─────────────────────────────────────────────────────────────────────
# A script that reads its own lines (to print its help) behaves differently when those comments change.
# Quoted, as an argument: `sed -n 2,9p "$0"`. An unquoted `$0` is nearly always awk's own variable.
SELF_READ = re.compile(r"\b(sed|grep|awk|head|tail|cat)\b[^\n]*?\"\$(0|\{0\}|\{BASH_SOURCE(\[0\])?\}|BASH_SOURCE)\"")
USAGE_START = re.compile(r"^# Usage:", re.M)


def shell_header(text):
    """The leading block of comment and blank lines."""
    block = []
    for line in text.split("\n"):
        if line.strip() and not line.lstrip().startswith("#"):
            break
        block.append(line)
    return "\n".join(block).rstrip()


def bash_run(arguments, text):
    """Run bash with `arguments` on a temporary copy of `text`. Neither mode used here executes the script."""
    with tempfile.NamedTemporaryFile("w", suffix=".sh", prefix="code-same-") as f:
        f.write(text)
        f.flush()
        # a clean environment: BASH_ENV must not be read
        env = {"PATH": os.environ.get("PATH", "/usr/bin:/bin"), "LC_ALL": "C.UTF-8"}
        r = subprocess.run(["bash", *arguments, f.name], capture_output=True, text=True, env=env, errors="replace")
    return r.returncode, r.stdout, r.stderr.replace(f.name, "script")


def prove_bash(old, new):
    """bash parses the new file, prints both the same, and every multi-line literal is unchanged."""
    # `--pretty-print` must be the first argument, and extglob must be on for scripts that switch it on themselves
    status, _, error = bash_run(["-n", "-O", "extglob"], new)
    if status:
        return "does not parse: " + " ".join(error.split())[:300]
    printed = []
    for text in (old, new):
        status, out, error = bash_run(["--pretty-print", "-O", "extglob"], text)
        if status:
            return "cannot prove: bash cannot print it: " + " ".join(error.split())[:300]
        # the printer leaves a blank line where comments stood; blank lines inside strings are compared below
        printed.append([line for line in out.split("\n") if line])
    if printed[0] != printed[1]:
        a, b = printed
        i = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
        was = a[i].strip() if i < len(a) else "(end)"
        now = b[i].strip() if i < len(b) else "(end)"
        return f"code differs: {was[:90]}  ->  {now[:90]}"
    if ShellScan(old).literals != ShellScan(new).literals:
        return "a multi-line string or heredoc differs"
    if SELF_READ.search(new):
        if shell_header(old) != shell_header(new):
            return "the script prints its own lines, and its header comment changed"
        if len(USAGE_START.findall(old)) != len(USAGE_START.findall(new)):
            return "the script prints from `# Usage:`, and a line starting so was added or removed"
    return None


# ── one door ─────────────────────────────────────────────────────────────────
def first_line_mark(text):
    """The `#!` line, which every parser here treats as a comment and the kernel does not."""
    return text.split("\n", 1)[0] if text.startswith("#!") else ""


def prove(language, old, new, root=None):
    """None when `new` differs from `old` only in comments and layout, else why not. `root` is the Collective root."""
    if first_line_mark(old) != first_line_mark(new):
        return "the `#!` line differs"
    if language in ("c", "cpp"):
        return prove_c(old, new)
    if language in ("js", "ts"):
        return prove_js(old, new, loader=language, root=root)
    return {"python": prove_python, "rust": prove_rust, "bash": prove_bash}[language](old, new)


# ── the same machine code (Pocket C) ─────────────────────────────────────────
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


def same_object(firmware, files):
    """Compile HEAD and the working tree of `firmware` with the build's own flags and compare the objects.

    `files` are paths relative to `firmware`. Needs a real build (firmware/build*/compile_commands.json).
    Returns the exit status: 1 if any object differs.
    """
    db = {}   # the main build wins; the other entity and the other board fill in what only they compile
    for tree in [firmware / "build", *sorted(firmware.glob("build-*"))]:
        if (tree / "compile_commands.json").exists():
            for e in json.loads((tree / "compile_commands.json").read_text()):
                db.setdefault(e["file"], e)
    with tempfile.TemporaryDirectory(prefix="code-same-") as tmp:
        old_fw = Path(tmp) / "firmware"
        old_fw.mkdir()
        archive = ["git", "-C", str(firmware), "archive", "HEAD", "."]
        tar = subprocess.run(archive, capture_output=True, check=True).stdout
        subprocess.run(["tar", "-x", "-C", str(old_fw)], input=tar, check=True)
        src_dirs = ("core", "entities", "drivers", "boards")

        def build(rel, tree, name):
            """Compile one unit of `tree`: (its sections, "") or (None, the compiler's error)."""
            e = db[str(firmware / rel)]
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
                    a = a.replace(f"{firmware}/{d}", f"{tree}/{d}")
                out.append(a)
            # line numbers and paths are the only legitimate difference (asserts, logs): pin both
            out += ["-g0", "-Wno-builtin-macro-redefined", "-D__LINE__=0", '-D__FILE__="x"', "-Wno-error", "-w", "-c",
                    "-o", str(obj)]
            r = subprocess.run(out, cwd=e["directory"], capture_output=True, text=True)
            if r.returncode:
                return None, r.stderr[-1500:]
            return sections(obj, args[0].replace("gcc", "objdump")), ""

        # a changed header reaches every file that includes it: compile all of the component tree's own files
        units = [f for f in files if f.endswith(".c")]
        if any(f.endswith(".h") for f in files):
            units = sorted(str(Path(f).relative_to(firmware)) for f in db
                           if f.startswith(str(firmware)) and Path(f).relative_to(firmware).parts[0] in src_dirs
                           and f.endswith(".c"))
        bad = unchecked = 0

        def one(rel):
            """(unit, message, True same / False different / None not checked)."""
            if str(firmware / rel) not in db:
                why = "not in this build (host test, or another board): compare with `same` or the host suite"
                return rel, why, None
            a, ea = build(rel, old_fw, "old")
            b, eb = build(rel, firmware, "new")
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
