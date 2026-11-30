"""code_rules: does a file say what it is for, and does each long function say what it does?

Called by spells/code-lint.py. One function per language, each returning [(rule, line)].

Rules, the same in every language (spec RaBbLE-Agent/RaBbLE-Code-Style.md):
  header    a file that does not say what it is for (a licence line alone does not count)
  function  a function of MIN_BODY lines or more with no comment above it or at its start
C has two more:
  packed    a line with three statements or more
  long      a line over 120 columns
`code-lint: ok, <reason>` on the line of a finding exempts it.

How a function's size is counted: from the line that opens its body (`{`, or the `:` of a Python def) to the last line
of the body, both included. "Above it" means a comment on its own line directly above the declaration, its decorators or
its attributes. "At its start" means a comment (in Python also a docstring) before the first statement of the body.

Not counted as a function: anonymous callbacks, and JavaScript arrows whose body is an expression without braces.

The C rules are the S364 ones, unchanged: the stored Pocket counts depend on them.

spark ~ grimoire >> one rule set for five languages // %S378_RULES%
"""
import ast
import io
import re
import tokenize
import warnings

from code_lexers import Lines, ShellScan, lex_js, lex_rust

MIN_BODY = 8            # lines: a shorter function is read whole at a glance (S364, chosen by eye)
MAX_COLS = 120          # columns: the Code Style's hard limit (C only)
MAX_STATEMENTS = 3      # statements on one line that make it "packed" (C only)
HEADER_LINES = 14       # C only: the header comment must start within this many lines
HEADER_WORDS = 4        # fewer words than this cannot say what a file is for
OK = "code-lint: ok"

LICENCE = re.compile(r"Copyright[^\n*]*|RaBbLE Sovereign Accord\.?|SPDX[^\n*]*|Apache[^\n*]*")
# Comments addressed to a tool, not to a reader. They do not document anything.
DIRECTIVE = re.compile(r"^(shellcheck\b|noqa\b|type:|pylint:|pragma\b|fmt:|isort:|mypy:|ruff:|pyright:|eslint\b|"
                       r"eslint-|@ts-|prettier-|istanbul\b|c8\b|-\*-)")
# A file that declares itself generated, in a comment line of its own: not hand-written, so not measured.
# C keeps the older, looser pattern below, which also matches prose that merely mentions the word.
GENERATED_MARK = re.compile(r"^[ \t]*(?://|#|/\*+|\*)[ \t]*generated (?:file|by)\b", re.I | re.M)
GENERATED_C = re.compile(r"generated|do not edit", re.I)


def says_something(comment):
    """Is this comment text for a reader? Takes the raw comment, markers included."""
    body = re.sub(r"^(?://[/!]?|/\*[*!]?|#+)", "", comment.strip()).strip(" \t*/")
    return bool(re.search(r"[A-Za-z]{2,}", body)) and not DIRECTIVE.match(body)


def header_found(comment_texts):
    """Do these comments, licence lines removed, hold enough words to say what the file is for?"""
    useful = [t for t in comment_texts if says_something(t)]
    words = re.findall(r"[A-Za-z]{2,}", LICENCE.sub("", "\n".join(useful)))
    return len(words) >= HEADER_WORDS


def generated(text):
    """Does the first part of a non-C file declare it generated? 400 characters, as the C rule reads."""
    return bool(GENERATED_MARK.search(text[:400]))


def exempt(found, lines):
    """Drop the findings whose line carries the exemption mark."""
    return [(rule, n) for rule, n in found if n > len(lines) or OK not in lines[n - 1]]


# ── C ────────────────────────────────────────────────────────────────────────
C_FUNC = re.compile(r"^(?!typedef|struct|enum|union|#|\s)[A-Za-z_][\w \t\*]*?\b(\w+)\s*\([^;{}]*\)\s*"
                    r"(?:__attribute__[^{;]*)?\{", re.M)


def blank(text, strings=True):
    """C comments (and strings) replaced by spaces, so positions and line numbers hold."""
    def sub(m):
        """One match: blanked if it is a comment (or a string, when strings go too), else kept."""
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


def lint_c(text):
    """(rule, line) for one C file."""
    if GENERATED_C.search(text[:400]):
        return []
    found, lines, code = [], text.split("\n"), blank(text)
    head = LICENCE.sub("", "\n".join(lines[:HEADER_LINES]))
    comment = " ".join(a or b for a, b in re.findall(r"/\*(.*?)(?:\*/|$)|//([^\n]*)", head, flags=re.S))
    if len(re.findall(r"[A-Za-z]{2,}", comment)) < HEADER_WORDS:
        found.append(("header", 1))
    for m in C_FUNC.finditer(code):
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
    return exempt(found, lines)


# ── Python ───────────────────────────────────────────────────────────────────
def parse_python(text):
    """ast.parse without the warnings that old escape sequences print."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return ast.parse(text)


def python_colon_line(tokens, def_line):
    """The line of the `:` that ends the signature of the def or class starting on `def_line`."""
    depth = 0
    started = False
    for tok in tokens:
        if not started:
            started = tok.type == tokenize.NAME and tok.string == "def" and tok.start[0] >= def_line
            continue
        if tok.type == tokenize.OP:
            depth += {"(": 1, "[": 1, "{": 1, ")": -1, "]": -1, "}": -1}.get(tok.string, 0)
            if tok.string == ":" and depth == 0:
                return tok.start[0]
    return def_line


def lint_python(text):
    """(rule, line) for one Python file. A file that does not parse is itself a finding."""
    if generated(text) or not text.strip():
        return []
    lines = text.split("\n")
    try:
        tree = parse_python(text)
        tokens = list(tokenize.generate_tokens(io.StringIO(text).readline))
    except (SyntaxError, tokenize.TokenError):
        return [("parse", 1)]
    comments = {t.start[0]: t for t in tokens if t.type == tokenize.COMMENT}
    own_line = {n for n, t in comments.items() if not t.line[:t.start[1]].strip()}
    found = []

    # header: the module docstring, or comments above the first line of code
    first_code = tree.body[0].lineno if tree.body else len(lines) + 1
    leading = [t.string for n, t in sorted(comments.items()) if n < first_code and not t.string.startswith("#!")]
    docstring = ast.get_docstring(tree)
    if docstring:
        leading.append("# " + docstring.replace("\n", " "))
    if not header_found(leading):
        found.append(("header", 1))

    for node in ast.walk(tree):
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        colon = python_colon_line(tokens, node.lineno)
        if node.end_lineno - colon + 1 < MIN_BODY or ast.get_docstring(node):
            continue
        top = min([d.lineno for d in node.decorator_list] + [node.lineno])
        body_line = node.body[0].lineno
        # one line above the declaration, between decorators and `def`, or between the `:` and the first statement
        spots = [top - 1] if top - 1 in own_line else []
        spots += [n for n in own_line if top <= n < node.lineno]
        spots += [n for n in comments if colon <= n < body_line]
        if not any(says_something(comments[n].string) for n in spots):
            found.append(("function", top))
    return exempt(found, lines)


# ── braces: JavaScript, TypeScript, Rust ─────────────────────────────────────
def pairs(tokens):
    """{index of each opening bracket: index of its closer}, and the reverse map."""
    closes, opens, stack = {}, {}, []
    for i, t in enumerate(tokens):
        if t.kind != "punct":
            continue
        if t.text in ("(", "[", "{"):
            stack.append(i)
        elif t.text in (")", "]", "}") and stack:
            j = stack.pop()
            closes[j] = i
            opens[i] = j
    return closes, opens


def commented(tokens, comments, lines, first, declared, open_brace):
    """Is there a comment above the declaration, or at the start of its body?

    `first` is the declaration's first token (an attribute or decorator, if it has one), `declared` the name or `fn`
    that declares it: a comment after that, among the parameters, does not count.
    """
    decl_line = lines.of(tokens[first].start)
    previous_end = tokens[first - 1].end if first else 0
    previous_line = lines.of(previous_end - 1) if first else 0
    for c in comments:
        if previous_end <= c.start < tokens[declared].start:
            own_line = lines.of(c.start) > previous_line
            touches = lines.of(c.end - 1) >= decl_line - 1
            if own_line and touches and says_something(c.text):
                return True
    body_start = tokens[open_brace + 1].start if open_brace + 1 < len(tokens) else float("inf")
    return any(tokens[open_brace].end <= c.start < body_start and says_something(c.text) for c in comments)


def long_and_bare(tokens, comments, lines, closes, first, declared, open_brace):
    """The finding line if the body at `open_brace` is long and nothing comments it, else None."""
    close = closes.get(open_brace, len(tokens) - 1)
    size = lines.of(tokens[close].start) - lines.of(tokens[open_brace].start) + 1
    if size < MIN_BODY or commented(tokens, comments, lines, first, declared, open_brace):
        return None
    return lines.of(tokens[first].start)


def leading_header(tokens, comments, first_code):
    """Header rule for a lexed file: the comments before token number `first_code`."""
    limit = tokens[first_code].start if first_code < len(tokens) else float("inf")
    return header_found([c.text for c in comments if c.start < limit and not c.text.startswith("#!")])


# ── JavaScript and TypeScript ────────────────────────────────────────────────
JS_NOT_A_METHOD = {"if", "for", "while", "switch", "catch", "with", "function", "await"}
JS_BEFORE_METHOD = {"{", "}", ",", ";", "*", "static", "async", "get", "set", "public", "private", "protected",
                    "readonly", "override", "abstract"}
TYPE_LOOKBACK = 60      # tokens: how far back a TypeScript return type is searched for its `)`
# A `{` after one of these is part of a type (`): { a: number }`), not a function body.
TS_TYPE_GOES_ON = {":", "|", "&", "<", ",", "(", "[", "="}
# Words that start a statement or declaration: none can stand inside a return type.
TS_NOT_IN_A_TYPE = {"class", "interface", "export", "import", "enum", "namespace", "type", "const", "let", "var",
                    "implements", "else", "try", "do", "finally", "return", "declare", "module"}


def js_return_type_start(tokens, opens, i):
    """TypeScript: from token `i` (the last of a signature) back to the `)` before `: Type`, or None.

    A return type holds names, `<...>`, `[...]`, `{...}` and function types (`() => number`). Meeting an unmatched
    opening bracket, a block or a statement word means `i` was not inside one.
    """
    j = i
    for _ in range(TYPE_LOOKBACK):
        if j <= 0:
            return None
        t = tokens[j].text
        if t == ":" and tokens[j - 1].text == ")":
            return j - 1
        if t in (";", "=", "{", "(", "[") or t in TS_NOT_IN_A_TYPE:
            return None
        if t == "=>" and tokens[j - 1].text != ")":
            return None
        if t == "}" and j in opens and tokens[opens[j] - 1].text not in TS_TYPE_GOES_ON:
            return None
        j = opens[j] - 1 if j in opens else j - 1
    return None


def js_function_name(tokens, opens, brace, typescript):
    """If the `{` at index `brace` opens the body of a named function, the index of its name, else None."""
    if brace < 1:
        return None
    before = brace - 1

    def named_by_assignment(i):
        """The index of the name when token `i` is the `=` or `:` that gives a function one, else None."""
        # `name = <function>` or `key: <function>`, with `async` allowed between
        if i >= 0 and tokens[i].text == "async":
            i -= 1
        if i >= 1 and tokens[i].text in ("=", ":"):
            return i - 1
        return None

    if tokens[before].text == "=>":
        params_end = before - 1
        if typescript and tokens[params_end].text != ")":
            params_end = js_return_type_start(tokens, opens, params_end) or params_end
        start = opens.get(params_end, params_end) if tokens[params_end].text == ")" else params_end
        return named_by_assignment(start - 1)

    if tokens[before].text != ")" and typescript:
        if tokens[before].text in TS_TYPE_GOES_ON:
            return None
        before = js_return_type_start(tokens, opens, before)
    if before is None or tokens[before].text != ")" or before not in opens:
        return None
    name = opens[before] - 1
    if name < 0:
        return None
    if typescript and tokens[name].text in (">", ">>"):       # a generic: skip back over `<...>`
        while name > 0 and tokens[name].text != "<":
            name -= 1
        name -= 1
    word = tokens[name]
    if word.text == "function" or (word.text == "*" and tokens[name - 1].text == "function"):
        keyword = name if word.text == "function" else name - 1
        i = keyword - 1
        if i >= 0 and tokens[i].text == "async":
            i -= 1
        if i >= 0 and tokens[i].text == "default":
            return keyword
        return named_by_assignment(keyword - 1)
    previous = tokens[name - 1].text if name else ""
    if previous == "function" or (previous == "*" and name > 1 and tokens[name - 2].text == "function"):
        return name
    if word.kind not in ("name", "string", "number") and word.text != "]":
        return None
    if word.text in JS_NOT_A_METHOD or previous in (".", "?.", "new"):
        return None
    if previous in JS_BEFORE_METHOD or word.newline_before:
        return name
    return None


def lint_js(text, typescript=False):
    """(rule, line) for one JavaScript or TypeScript file."""
    if generated(text) or not text.strip():
        return []
    tokens, comments = lex_js(text)
    lines = Lines(text)
    closes, opens = pairs(tokens)
    found = []
    first_code = 0
    while first_code < len(tokens) and tokens[first_code].text in ("'use strict'", '"use strict"', ";"):
        first_code += 1
    if not leading_header(tokens, comments, first_code):
        found.append(("header", 1))
    for brace, t in enumerate(tokens):
        if t.text != "{" or t.kind != "punct":
            continue
        name = js_function_name(tokens, opens, brace, typescript)
        if name is None:
            continue
        first = name
        while first > 0 and not tokens[first].newline_before:      # back to the first token of the name's line
            first -= 1
        while first > 0:                                           # and up over decorator lines
            above = first - 1
            while above > 0 and not tokens[above].newline_before:
                above -= 1
            if tokens[above].text != "@":
                break
            first = above
        line = long_and_bare(tokens, comments, lines, closes, first, name, brace)
        if line:
            found.append(("function", line))
    return exempt(found, text.split("\n"))


# ── Rust ─────────────────────────────────────────────────────────────────────
RUST_MODIFIERS = {"pub", "async", "unsafe", "const", "extern", "default", "crate"}
# `#[cfg(test)]`, `#[test]`, `#[tokio::test]` and `#[tokio::test(...)]`, as attribute text with the spaces removed
RUST_TEST_ATTRIBUTE = re.compile(r"cfg\(test\)|^#\[(?:\w+::)*test[\](]")


def rust_item_start(tokens, opens, keyword):
    """From the `fn` or `mod` at `keyword` back over modifiers and attributes: (first index, attribute texts)."""
    i = keyword
    attributes = []
    while i > 0:
        t = tokens[i - 1]
        if t.text in RUST_MODIFIERS or (t.kind == "string" and i > 1 and tokens[i - 2].text == "extern"):
            i -= 1
        elif t.text == ")" and i - 1 in opens and tokens[opens[i - 1] - 1].text == "pub":   # pub(crate)
            i = opens[i - 1]
        elif t.text == "]" and i - 1 in opens and tokens[opens[i - 1] - 1].text == "#":     # #[...]
            start = opens[i - 1] - 1
            attributes.append("".join(x.text for x in tokens[start:i]))
            i = start
        else:
            break
    return i, attributes


def rust_body(tokens, closes, after):
    """The `{` that opens the body of the item whose name is before index `after`, or None for a declaration."""
    i = after
    while i < len(tokens):
        t = tokens[i].text
        if t == "{":
            return i
        if t == ";":
            return None
        i = closes[i] + 1 if t in ("(", "[") and i in closes else i + 1
    return None


def lint_rust(text):
    """(rule, line) for one Rust file. `#[cfg(test)]` modules and `#[test]` functions are tests: not measured."""
    if generated(text) or not text.strip():
        return []
    tokens, comments = lex_rust(text)
    lines = Lines(text)
    closes, opens = pairs(tokens)
    found = []
    first_code = 0
    while (first_code + 2 < len(tokens) and tokens[first_code].text == "#" and tokens[first_code + 1].text == "!"
           and first_code + 2 in closes):
        first_code = closes[first_code + 2] + 1             # skip inner attributes `#![...]`
    if not leading_header(tokens, comments, first_code):
        found.append(("header", 1))
    skip_until = -1
    for i, t in enumerate(tokens[:-1]):
        if i <= skip_until or t.text not in ("fn", "mod") or tokens[i + 1].kind != "name":
            continue
        first, attributes = rust_item_start(tokens, opens, i)
        brace = rust_body(tokens, closes, i + 2)
        if brace is None:
            continue
        is_test = any(RUST_TEST_ATTRIBUTE.search(a) for a in attributes)
        if is_test:
            skip_until = closes.get(brace, len(tokens))
        elif t.text == "fn":
            line = long_and_bare(tokens, comments, lines, closes, first, i, brace)
            if line:
                found.append(("function", line))
    return exempt(found, text.split("\n"))


# ── shell ────────────────────────────────────────────────────────────────────
# `name() {` or `function name {`, at the start of a line or after `;`, `&&`, `||` or `{`.
SHELL_FUNC = re.compile(r"(?:^|(?<=[;&|{]))[ \t]*(?:function[ \t]+([^\s(){};&|<>]+)(?:[ \t]*\([ \t]*\))?|"
                        r"([^\s(){};&|<>=$'\"`#]+)[ \t]*\([ \t]*\))\s*\{(?=\s)", re.M)


SHELL_CLOSER = re.compile(r"(?:\b(?:fi|done|esac)|\]\]|\)\))$")      # a `}` may follow these with no `;`


def shell_body_end(code, open_brace):
    """Index of the `}` that closes the group at `open_brace`.

    A brace is a reserved word only when it stands alone: `{` followed by a space, `}` where a command may start
    (after a newline, `;`, `&`, another `}`, or a word that ends a compound command: `fi }`, `done }`).
    That keeps `echo }` and `{a,b}` out of the count.
    """
    depth = 0
    for m in re.finditer(r"[{}]", code[open_brace:]):
        i = open_brace + m.start()
        before = code[i - 1] if i else "\n"
        after = code[i + 1] if i + 1 < len(code) else "\n"
        if m.group(0) == "{":
            if before in " \t\n;&|()" and after in " \t\n;":
                depth += 1
        else:
            previous = code[:i].rstrip(" \t")
            at_command = not previous or previous[-1] in "\n;&}" or SHELL_CLOSER.search(previous[-6:])
            if at_command and after in " \t\n;&|)<>":
                depth -= 1
                if depth == 0:
                    return i
    return len(code) - 1


def shell_functions(scan):
    """[(name, offset of its header, offset of `{`, offset of `}`)] for a scanned script."""
    out = []
    for m in SHELL_FUNC.finditer(scan.code):
        name_at = m.start(1) if m.group(1) else m.start(2)
        open_brace = m.end() - 1
        out.append((m.group(1) or m.group(2), name_at, open_brace, shell_body_end(scan.code, open_brace)))
    return out


def lint_shell(text):
    """(rule, line) for one bash or sh script."""
    if generated(text) or not text.strip():
        return []
    scan = ShellScan(text)
    lines = Lines(text)
    rows = text.split("\n")
    own_line = {}               # line number: comment text, for comments alone on their line
    for c in scan.comments:
        n = lines.of(c.start)
        if not text[lines.starts[n - 1]:c.start].strip():
            own_line[n] = c.text
    found = []

    # header: the comment lines above the first line of code; blank lines between them are allowed
    leading = []
    for n, row in enumerate(rows, 1):
        if n in own_line:
            if not own_line[n].startswith("#!"):
                leading.append(own_line[n])
        elif row.strip():
            break
    if not header_found(leading):
        found.append(("header", 1))

    for _, name_at, open_brace, close in shell_functions(scan):
        line = lines.of(name_at)
        if lines.of(close) - lines.of(open_brace) + 1 < MIN_BODY:
            continue
        above = line - 1 in own_line and not own_line[line - 1].startswith("#!") and says_something(own_line[line - 1])
        inner = re.compile(r"\S").search(scan.code, open_brace + 1)
        first_statement = inner.start() if inner else len(text)
        at_start = any(open_brace < c.start < first_statement and says_something(c.text) for c in scan.comments)
        if not (above or at_start):
            found.append(("function", line))
    return exempt(found, rows)


LINT = {
    "c": lint_c,
    "python": lint_python,
    "js": lint_js,
    "ts": lambda text: lint_js(text, typescript=True),
    "rust": lint_rust,
    "bash": lint_shell,
}
