#!/usr/bin/env python3
"""design-lint: is every surface a thin shell over Aether (CSS) and NeBuLA (drawing)?

Usage:
  python3 spells/design-lint.py                 summary per member
  python3 spells/design-lint.py --list [Member]  every finding, file:line
  python3 spells/design-lint.py --strict         exit 1 if a checked member has an error

Rules (error unless noted):
  hex        a colour typed in as #rrggbb outside the sanctioned sources
  token      var(--rabble-x) or var(--aether-x) that Aether does not define (a token with a fallback is optional)
  class      a .rabble-* class used in markup that Aether does not define
  legacy     --rc-*, .rc-*, .rd2-* names
  retired    <rabble-floor>, <rabble-doors>, backend="threejs", createGrimoireRing, backend="alive" (warning)
  keyframes  a page declares its own @keyframes (warning: belongs in Aether)
  canvas     a page draws its own canvas or three.js (warning: belongs in NeBuLA)
Sanctioned hex: the Aether palette, theme and base fallbacks, NeBuLA effects/_palette.js, generated files, NeBuLA high-entropy,
themes for other programs (GTK, Firefox, VSCodium, Kvantum), and lines that carry `design-lint: ok`.
"""
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
AETHER, NEBULA = ROOT / "RaBbLE-Aether", ROOT / "RaBbLE-NeBuLA"
MEMBERS = ["RaBbLE-Aether", "RaBbLE-NeBuLA", "RaBbLE-World", "RaBbLE-Pocket", "RaBbLE-ScRiBbLE", "RaBbLE-OS", "RaBbLE-sCoRE"]
EXT = {".html", ".css", ".js", ".mjs"}
SKIP = re.compile(r"(^|/)(node_modules|dist|vendor|test|tests|sim|firmware|planning|hardware|specs|examples|templates)/|\.generated\.js$"
                  r"|high-entropy/|effects/_palette\.js$|assets/palette/|assets/theme/|themes/|three-fatlines|config/(themes|gtk|waybar|swayosd|vscodium|firefox)|roles/|/plymouth/|sddm")
HEX = re.compile(r"#[0-9a-fA-F]{6}\b")
OK = "design-lint: ok"


def files(member):
    out = subprocess.run(["git", "-C", str(ROOT / member), "ls-files"], capture_output=True, text=True, check=True).stdout.split("\n")
    return [f for f in out if Path(f).suffix in EXT and not SKIP.search(f) and (ROOT / member / f).exists()]


def strip(text, suffix):
    """Blank comments, keeping line numbers."""
    blank = lambda m: re.sub(r"[^\n]", " ", m.group(0))
    text = re.sub(r"/\*.*?\*/", blank, text, flags=re.S)
    if suffix == ".html":
        text = re.sub(r"<!--.*?-->", blank, text, flags=re.S)
    if suffix in (".js", ".mjs"):
        text = re.sub(r"(?m)(^|\s)//[^\n]*", blank, text)
    return text


def aether_names():
    css = "\n".join(p.read_text() for p in sorted((AETHER / "assets").rglob("*.css")))
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    return set(re.findall(r"(--(?:rabble|aether)-[a-z0-9-]+)\s*:", css)), set(re.findall(r"\.(rabble-[a-z0-9-]+)", css))


def lint(member, tokens, classes):
    found = []
    if member == "RaBbLE-NeBuLA":   # classes NeBuLA puts on its own elements
        classes = classes | {"rabble-entity-canvas", "rabble-entity-canvas--field", "rabble-entity-canvas--glow", "rabble-entity-canvas--entity"}
    for rel in files(member):
        path = ROOT / member / rel
        raw = path.read_text(errors="replace").split("\n")
        body = strip("\n".join(raw), path.suffix).split("\n")
        local = set(re.findall(r"(--(?:rabble|aether)-[a-z0-9-]+)\s*:", "\n".join(body)))
        own_cls = set(re.findall(r"\.(rabble-[a-z0-9-]+)", "\n".join(body))) if path.suffix in (".css", ".html") else set()
        page = path.suffix in (".html", ".css") or member not in ("RaBbLE-NeBuLA",)
        for n, line in enumerate(body, 1):
            if OK in raw[n - 1]:
                continue
            add = lambda rule, what, warn=False: found.append((rule, warn, f"{member}/{rel}", n, what))
            for h in HEX.findall(line):
                add("hex", h)
            for t in re.findall(r"var\((--(?:rabble|aether)-[a-z0-9-]+)", line):
                if t not in tokens and t not in local and not t.endswith("-") and f"var({t}," not in line:
                    add("token", t)
            if path.suffix == ".html" or ("class" in line and path.suffix in (".js", ".mjs")):
                for attr in re.findall(r"class(?:Name)?\s*=\s*[\"'`]([^\"'`]+)", line):
                    for c in re.findall(r"(?<![\w-])rabble-[a-z0-9-]+", attr):
                        if c not in classes and c not in own_cls and not c.endswith("-"):
                            add("class", "." + c)
            if member != "RaBbLE-Aether" and re.search(r"--rc-|\.rc-|[\"' ]rc-[a-z]|rd2-", line):
                add("legacy", line.strip()[:60])
            if re.search(r"rabble-floor>|<rabble-doors|backend=\"threejs\"|createGrimoireRing", line):
                add("retired", line.strip()[:60])
            if 'backend="alive"' in line:
                add("retired", 'backend="alive" (now nimbus)', True)
            if member not in ("RaBbLE-Aether", "RaBbLE-NeBuLA"):
                if "@keyframes" in line:
                    add("keyframes", line.strip()[:60], True)
                if re.search(r"getContext\(|new THREE\.", line):
                    add("canvas", line.strip()[:60], True)
    return found


def main():
    args = sys.argv[1:]
    only = next((a for a in args if not a.startswith("-")), None)
    tokens, classes = aether_names()
    bad = 0
    for m in MEMBERS:
        if only and only not in m:
            continue
        found = lint(m, tokens, classes)
        err = [f for f in found if not f[1]]
        bad += len(err)
        count = Counter(f[0] for f in found)
        print(f"{m:18} errors {len(err):4}  warnings {len(found) - len(err):3}   " + "  ".join(f"{k} {v}" for k, v in sorted(count.items())))
        if "--list" in args:
            for rule, warn, f, n, what in found:
                print(f"   {'warn ' if warn else 'ERROR'} {rule:9} {f}:{n}  {what}")
    if "--strict" in args and bad:
        sys.exit(1)


main()
