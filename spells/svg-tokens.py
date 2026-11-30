#!/usr/bin/env python3
"""svg-tokens: make an SVG's colours Aether tokens, so the art is RaBbLE native.

Usage:
  python3 spells/svg-tokens.py <file.svg | directory>...   rewrite in place (directories are searched for *.svg)
  python3 spells/svg-tokens.py --check <path>...           exit 1 if any palette hex is still a bare attribute

What it does: every colour attribute (fill, stroke, stop-color, flood-color) whose value is a palette hex
becomes a style property that names the Aether token and keeps the hex as the fallback:

    fill="#00f5ff"   ->   style="fill:var(--rabble-cyan,#00f5ff)"

Why: a README can only show an SVG through <img>, where no stylesheet loads, so the fallback paints and the
file looks exactly as before. The same file inlined into a page that carries Aether takes the page's theme.
The names are the palette names in registry/palette/rabble.palette.json, which are the `--rabble-*` variables
Aether publishes. The hex is the palette's own value, so `spells/palette.py apply` keeps it in step.

Limits: only whole-value `#rrggbb` attributes on a tag are rewritten. A colour that is not in the palette
(the Crew candidates in RaBbLE-Palette-Candidates.md) is left as a bare attribute and is reported, because
promoting a colour into the palette is Mark's decision. Hex inside comments or <style> text is not touched.
Running it twice changes nothing.
"""
import json
import re
import sys
from pathlib import Path

GRIM = Path(__file__).resolve().parents[1]
PALETTE_FILE = GRIM / "registry" / "palette" / "rabble.palette.json"

# The SVG presentation attributes that carry a colour. Each has a CSS property of the same name.
COLOUR_ATTRIBUTES = ("fill", "stroke", "stop-color", "flood-color")

# Colours an earlier pass typed that are not in the palette, mapped to the palette name that replaces them.
# #f8faff was a near-white for the entity's eye cores; the palette's off-white is `text`.
REMAP_TO_NAME = {"#f8faff": "text"}

# One opening tag: its name, its attribute text, and whether it self-closes.
TAG = re.compile(r"<([A-Za-z][\w:-]*)((?:\s+[^<>]*?)?)(\s*/?)>", re.DOTALL)
# One colour attribute written as name="#rrggbb".
COLOUR_ATTRIBUTE = re.compile(r'\s(' + "|".join(COLOUR_ATTRIBUTES) + r')="(#[0-9A-Fa-f]{6})"')
# An existing style attribute on the tag.
STYLE_ATTRIBUTE = re.compile(r'\sstyle="([^"]*)"')


def palette_names_by_hex():
    """Return {'#00f5ff': 'cyan', ...} from the palette data."""
    data = json.loads(PALETTE_FILE.read_text())
    return {entry["hex"].lower(): name for name, entry in data["colors"].items()}


NAME_BY_HEX = palette_names_by_hex()
HEX_BY_NAME = {name: hexval for hexval, name in NAME_BY_HEX.items()}


def tokenise_tag(match, unknown):
    """Rewrite one opening tag; `unknown` collects colours that are not in the palette."""
    name, attributes, closing = match.group(1), match.group(2), match.group(3)
    declarations = []

    def take(colour_match):
        prop, hexval = colour_match.group(1), colour_match.group(2).lower()
        if hexval in REMAP_TO_NAME:
            hexval = HEX_BY_NAME[REMAP_TO_NAME[hexval]]
        token = NAME_BY_HEX.get(hexval)
        if token is None:
            unknown.add(hexval)
            return colour_match.group(0)
        declarations.append(f"{prop}:var(--rabble-{token},{hexval})")
        return ""

    attributes = COLOUR_ATTRIBUTE.sub(take, attributes)
    if not declarations:
        return match.group(0)

    existing = STYLE_ATTRIBUTE.search(attributes)
    if existing:
        merged = existing.group(1).rstrip("; ")
        merged = (merged + ";" if merged else "") + ";".join(declarations)
        attributes = STYLE_ATTRIBUTE.sub(lambda _: f' style="{merged}"', attributes, count=1)
    else:
        attributes += f' style="{";".join(declarations)}"'
    return f"<{name}{attributes}{closing}>"


def tokenise(text):
    """Return (new_text, set_of_colours_not_in_the_palette). Comments are passed through untouched."""
    unknown = set()
    pieces = re.split(r"(<!--.*?-->)", text, flags=re.DOTALL)
    for index, piece in enumerate(pieces):
        if piece.startswith("<!--"):
            continue
        pieces[index] = TAG.sub(lambda m: tokenise_tag(m, unknown), piece)
    return "".join(pieces), unknown


def svg_files(paths):
    for path in map(Path, paths):
        yield from sorted(path.rglob("*.svg")) if path.is_dir() else [path]


def main(argv):
    check = "--check" in argv
    paths = [a for a in argv if a != "--check"]
    if not paths:
        print(__doc__)
        return 2
    pending = 0
    for svg in svg_files(paths):
        before = svg.read_text()
        after, unknown = tokenise(before)
        if after != before:
            pending += 1
            if not check:
                svg.write_text(after)
            print(f"{'needs tokens' if check else 'tokenised'}  {svg}")
        if unknown:
            print(f"not in the palette  {svg}: {' '.join(sorted(unknown))}")
    return 1 if check and pending else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
