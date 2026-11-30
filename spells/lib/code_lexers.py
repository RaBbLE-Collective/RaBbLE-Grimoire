"""code_lexers: split JavaScript/TypeScript, Rust and shell source into code and comments.

Used by code_rules.py (is this function commented?) and code_same.py (did anything but comments change?).

The one idea: a comment cannot be found with a regular expression alone, because `//`, `/*` and `#` also appear inside
strings, regular expressions, template literals and heredocs. So each lexer walks the text from the start and knows what
it is inside. Python needs none of this: its own `ast` and `tokenize` modules do the job.

All offsets are character positions in the source text, `end` is one past the last character, lines count from 1.
These are not full parsers. Where a language is ambiguous without a parser, the choice made is written at the spot.

spark ~ grimoire >> lexers for the code lint and the comments-only proof // %S378_LEXERS%
"""
import re
from bisect import bisect_right
from typing import NamedTuple


class Token(NamedTuple):
    """One piece of code. `newline_before` matters in JavaScript only (automatic semicolons); `glued` is Rust only."""
    kind: str             # "name", "number", "string", "regex", "template", "lifetime" or "punct"
    text: str
    start: int
    end: int
    newline_before: bool = False
    glued: bool = False   # a Rust punctuation mark with nothing between it and the mark before it: `>>` is not `> >`


class Comment(NamedTuple):
    """One comment, with its markers (`//`, `/* */`, `#`) still in `text`."""
    start: int
    end: int
    text: str


class Lines:
    """Turns a character offset into a line number, in logarithmic time."""

    def __init__(self, text):
        self.starts = [0] + [m.end() for m in re.finditer("\n", text)]

    def of(self, offset):
        """The line (from 1) that holds character `offset`."""
        return bisect_right(self.starts, offset)


# ── JavaScript and TypeScript ────────────────────────────────────────────────
JS_NEWLINES = "\n\r  "      # the four line terminators of ECMAScript
JS_NAME = re.compile(r"#?(?:[^\W\d]|\$)(?:\w|\$|‌|‍)*")
JS_NUMBER = re.compile(r"\.?\d(?:[eE][+-]\d|[\w.])*")
# Longest first, so that `>>>=` is one mark and not four.
JS_PUNCT = sorted("""{ } ( ) [ ] ; , < > <= >= == != === !== + - * / % ** ++ -- << >> >>> & | ^ ! ~ && || ?? ?. ? : =
                     += -= *= /= %= **= <<= >>= >>>= &= |= ^= &&= ||= ??= => . ... @""".split(), key=len, reverse=True)
# After one of these words a `/` starts a regular expression. After any other name it divides.
JS_BEFORE_REGEX = {"return", "typeof", "instanceof", "in", "of", "new", "delete", "void", "throw", "case", "do",
                   "else", "yield", "await"}


def js_regex_end(text, start):
    """Offset past the regular expression literal that opens at `start`, or None if there is none on this line."""
    in_class = False
    i = start + 1
    while i < len(text) and text[i] not in JS_NEWLINES:
        c = text[i]
        if c == "\\":
            i += 2
            continue
        if c == "[":
            in_class = True
        elif c == "]":
            in_class = False
        elif c == "/" and not in_class:
            flags = re.compile(r"[a-z]*").match(text, i + 1)
            return flags.end()
        i += 1
    return None


def js_template_end(text, start):
    """From `start` (just past a backtick, or past the `}` of a substitution): (offset past this chunk, opens `${`)."""
    i = start
    while i < len(text):
        if text[i] == "\\":
            i += 2
            continue
        if text[i] == "`":
            return i + 1, False
        if text.startswith("${", i):
            return i + 2, True
        i += 1
    return len(text), False


def js_slash_is_regex(tokens):
    """Does a `/` after these tokens open a regular expression? Without a parser, judged by the token before it.

    After `)` or `]` it divides. After `}` it is taken as a regex (a block ended); if no closing `/` follows on the
    same line, js_regex_end says so and it is read as division after all.
    """
    if not tokens:
        return True
    last = tokens[-1]
    if last.kind == "punct":
        return last.text not in (")", "]", "++", "--")
    if last.kind == "name":
        is_property = len(tokens) > 1 and tokens[-2].text in (".", "?.")
        return last.text in JS_BEFORE_REGEX and not is_property
    return last.kind == "template" and last.text.endswith("${")


def lex_js(text):
    """(tokens, comments) of JavaScript or TypeScript. JSX is not handled: no measured member has any."""
    tokens, comments = [], []
    braces = []            # one entry per open brace: True when it is a template's `${`
    newline = False
    i = 0
    if text.startswith("#!"):
        i = text.find("\n") if "\n" in text else len(text)
        comments.append(Comment(0, i, text[:i]))

    def add(kind, end):
        """Take text[i:end] as the next token and move past it."""
        nonlocal i, newline
        tokens.append(Token(kind, text[i:end], i, end, newline))
        newline = False
        i = end

    while i < len(text):
        c = text[i]
        if c.isspace() or c == "﻿":
            newline |= c in JS_NEWLINES
            i += 1
        elif text.startswith("//", i):
            m = re.compile(r"[^\n\r  ]*").match(text, i)
            comments.append(Comment(i, m.end(), m.group(0)))
            i = m.end()
        elif text.startswith("/*", i):
            close = text.find("*/", i + 2)
            end = len(text) if close < 0 else close + 2
            comments.append(Comment(i, end, text[i:end]))
            # ECMAScript counts a block comment that spans lines as a line break
            newline |= any(ch in JS_NEWLINES for ch in text[i:end])
            i = end
        elif c in "\"'":
            m = re.compile(rf"{c}(?:\\.|\\\n|[^{c}\\\n])*{c}?", re.S).match(text, i)
            add("string", m.end())
        elif c == "`":
            end, opens = js_template_end(text, i + 1)
            if opens:
                braces.append(True)
            add("template", end)
        elif c == "}" and braces and braces[-1]:
            braces.pop()
            end, opens = js_template_end(text, i + 1)
            if opens:
                braces.append(True)
            add("template", end)
        elif c == "/" and js_slash_is_regex(tokens) and js_regex_end(text, i):
            add("regex", js_regex_end(text, i))
        elif JS_NUMBER.match(text, i):
            add("number", JS_NUMBER.match(text, i).end())
        elif JS_NAME.match(text, i):
            add("name", JS_NAME.match(text, i).end())
        else:
            mark = next((p for p in JS_PUNCT if text.startswith(p, i)), c)
            if mark == "{":
                braces.append(False)
            elif mark == "}" and braces:
                braces.pop()
            add("punct", i + len(mark))
    return tokens, comments


# ── Rust ─────────────────────────────────────────────────────────────────────
RUST_RAW_STRING = re.compile(r'[bc]?r(#*)"')
RUST_STRING = re.compile(r'[bc]?"(?:\\.|[^"\\])*"?', re.S)
# A quote opens a character literal only when one character or one escape and then a quote follow. Else: a lifetime.
RUST_CHAR = re.compile(r"b?'(?:\\(?:x[0-9a-fA-F]{2}|u\{[0-9a-fA-F_]+\}|.)|[^\\'\n])'")
RUST_LIFETIME = re.compile(r"'(?:[^\W\d])\w*")
RUST_NAME = re.compile(r"(?:r#)?[^\W\d]\w*")
RUST_NUMBER = re.compile(r"0[xob][0-9a-fA-F_]+\w*|\d[\d_]*(?:\.\d[\d_]*)?(?:[eE][+-]?\d+)?\w*")


def rust_block_comment_end(text, start):
    """Offset past the block comment opening at `start`. Rust's block comments nest."""
    depth = 0
    for m in re.compile(r"/\*|\*/").finditer(text, start):
        depth += 1 if m.group(0) == "/*" else -1
        if depth == 0:
            return m.end()
    return len(text)


def lex_rust(text):
    """(tokens, comments) of Rust. Doc comments (`///`, `//!`, `/** */`) are returned as comments."""
    tokens, comments = [], []
    i = 0
    punct_end = -1        # where the last punctuation mark ended, to tell `>>` from `> >`

    def add(kind, end, glued=False):
        """Take text[i:end] as the next token and move past it."""
        nonlocal i
        tokens.append(Token(kind, text[i:end], i, end, glued=glued))
        i = end

    while i < len(text):
        c = text[i]
        if c.isspace():
            i += 1
        elif text.startswith("//", i):
            m = re.compile(r"[^\n]*").match(text, i)
            comments.append(Comment(i, m.end(), m.group(0)))
            i = m.end()
        elif text.startswith("/*", i):
            end = rust_block_comment_end(text, i)
            comments.append(Comment(i, end, text[i:end]))
            i = end
        elif RUST_RAW_STRING.match(text, i):
            opening = RUST_RAW_STRING.match(text, i)
            closing = '"' + opening.group(1)
            close = text.find(closing, opening.end())
            add("string", len(text) if close < 0 else close + len(closing))
        elif RUST_STRING.match(text, i):
            add("string", RUST_STRING.match(text, i).end())
        elif RUST_CHAR.match(text, i):
            add("string", RUST_CHAR.match(text, i).end())
        elif RUST_LIFETIME.match(text, i):
            add("lifetime", RUST_LIFETIME.match(text, i).end())
        elif RUST_NUMBER.match(text, i):
            add("number", RUST_NUMBER.match(text, i).end())
        elif RUST_NAME.match(text, i):
            add("name", RUST_NAME.match(text, i).end())
        else:
            add("punct", i + 1, glued=punct_end == i)
            punct_end = i
    return tokens, comments


# ── shell ────────────────────────────────────────────────────────────────────
SHELL_BEFORE_COMMENT = " \t\n;&|()<>"       # a `#` after one of these (or at the start) opens a comment
SHELL_WORD_END = " \t\n;&|()<>"
HEREDOC_WORD = re.compile(r"""-?[ \t]*((?:'[^'\n]*'|"[^"\n]*"|\\.|[^\s;&|()<>'"\\])+)""")


class ShellScan:
    """One pass over a shell script (bash or sh).

    After construction:
      code      the script with comments turned to spaces and the inside of strings, expansions and heredocs turned to
                `_`, so that braces and function headers can be found by position. Same length, same lines.
      comments  every comment.
      literals  the text of every string or heredoc that spans lines, in order. Blank lines inside these are data.
    """

    def __init__(self, text):
        """Scan `text` at once: the results are the attributes the class docstring lists."""
        self.text = text
        self.out = list(text)
        self.comments = []
        self.literals = []
        self.heredocs = []          # (delimiter, strip leading tabs) still waiting for their bodies
        self.scan(0, closer=None)
        self.code = "".join(self.out)

    def hide(self, start, end, fill="_"):
        """Overwrite code[start:end] with `fill`, keeping newlines so line numbers hold."""
        for i in range(start, min(end, len(self.text))):
            if self.text[i] != "\n":
                self.out[i] = fill

    def literal(self, start, end):
        """Record and hide a stretch that is data, not code."""
        if "\n" in self.text[start:end]:
            self.literals.append(self.text[start:end])
        self.hide(start, end)

    def quoted(self, i, quote, escapes):
        """Offset past the string whose opening quote is just before `i`."""
        while i < len(self.text):
            if escapes and self.text[i] == "\\":
                i += 2
                continue
            if self.text[i] == quote:
                return i + 1
            i += 1
        return i

    def double_quoted(self, i):
        """Offset past a double-quoted string, whose `$(...)` and `${...}` may hold quotes of their own."""
        while i < len(self.text):
            if self.text[i] == "\\":
                i += 2
            elif self.text[i] == '"':
                return i + 1
            elif self.text.startswith("$((", i):
                i = self.arithmetic(i + 3)
            elif self.text.startswith("$(", i):
                i = self.scan(i + 2, closer=")")
            elif self.text.startswith("${", i):
                i = self.expansion(i + 2)
            elif self.text[i] == "`":
                i = self.quoted(i + 1, "`", escapes=True)
            else:
                i += 1
        return i

    def expansion(self, i):
        """Offset past the `}` that closes a `${` opened just before `i`. A `#` in here is never a comment."""
        depth = 1
        while i < len(self.text) and depth:
            c = self.text[i]
            if c == "\\":
                i += 2
                continue
            if c == "'":
                i = self.quoted(i + 1, "'", escapes=False)
                continue
            if c == '"':
                i = self.double_quoted(i + 1)
                continue
            if self.text.startswith("$(", i) and not self.text.startswith("$((", i):
                i = self.scan(i + 2, closer=")")
                continue
            depth += {"{": 1, "}": -1}.get(c, 0)
            i += 1
        return i

    def arithmetic(self, i):
        """Offset past the `))` that closes an arithmetic expression opened just before `i`. `<<` shifts in here."""
        depth = 0
        while i < len(self.text):
            if self.text[i] == "(":
                depth += 1
            elif self.text[i] == ")":
                if depth == 0:
                    return i + 2 if self.text.startswith("))", i) else i + 1
                depth -= 1
            i += 1
        return i

    def heredoc_bodies(self, i):
        """At the start of a line, consume the bodies of every heredoc opened on the line before."""
        while self.heredocs and i < len(self.text):
            delimiter, strip_tabs = self.heredocs.pop(0)
            start = i
            while i < len(self.text):
                newline = self.text.find("\n", i)
                end = len(self.text) if newline < 0 else newline
                line = self.text[i:end]
                i = end + 1
                if (line.lstrip("\t") if strip_tabs else line) == delimiter:
                    break
            self.literals.append(self.text[start:i])
            self.hide(start, i)
        return i

    def scan(self, i, closer):
        """Walk code from `i`. With closer ")", return past the parenthesis that ends a `$(...)`."""
        text = self.text
        parens = 0
        cases = 0           # inside `case`, a `)` ends a pattern and does not close anything
        while i < len(text):
            c = text[i]
            at_word_start = i == 0 or text[i - 1] in SHELL_BEFORE_COMMENT
            if c == "\n":
                i = self.heredoc_bodies(i + 1)
            elif c == "\\":
                if text[i + 1:i + 2] != "\n":       # an escaped character is not syntax; a continued line is
                    self.hide(i, i + 2)
                i += 2
            elif c == "#" and at_word_start:
                newline = text.find("\n", i)
                end = len(text) if newline < 0 else newline
                self.comments.append(Comment(i, end, text[i:end]))
                self.hide(i, end, fill=" ")
                i = end
            elif c == "'":
                end = self.quoted(i + 1, "'", escapes=False)
                self.literal(i, end)
                i = end
            elif text.startswith("$'", i):
                end = self.quoted(i + 2, "'", escapes=True)
                self.literal(i, end)
                i = end
            elif c == '"':
                end = self.double_quoted(i + 1)
                self.literal(i, end)
                i = end
            elif c == "`":
                end = self.quoted(i + 1, "`", escapes=True)
                self.literal(i, end)
                i = end
            elif text.startswith("$((", i):
                end = self.arithmetic(i + 3)
                self.hide(i, end)
                i = end
            elif text.startswith("((", i) and at_word_start:
                end = self.arithmetic(i + 2)
                self.hide(i, end)
                i = end
            elif text.startswith("$(", i):
                i = self.scan(i + 2, closer=")")
            elif text.startswith("${", i):
                end = self.expansion(i + 2)
                self.hide(i, end)
                i = end
            elif text.startswith("<<<", i):
                i += 3
            elif text.startswith("<<", i):
                m = HEREDOC_WORD.match(text, i + 2)
                if m:
                    delimiter = re.sub(r"""['"\\]""", "", m.group(1))
                    self.heredocs.append((delimiter, text[i + 2:i + 3] == "-"))
                    i = m.end()
                else:
                    i += 2
            elif c == "(":
                parens += 1
                i += 1
            elif c == ")":
                if closer == ")" and parens == 0 and cases == 0:
                    return i + 1
                parens = max(parens - 1, 0)
                i += 1
            else:
                word = re.compile(r"[A-Za-z_]+").match(text, i)
                if word and at_word_start and (word.end() == len(text) or text[word.end()] in SHELL_WORD_END):
                    cases += {"case": 1, "esac": -1}.get(word.group(0), 0)
                    cases = max(cases, 0)
                i = word.end() if word else i + 1
        return i
