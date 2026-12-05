#!/usr/bin/env python3
"""sync-rules: one rules block, in every AGENT.md.

Usage:
  python3 spells/sync-rules.py apply [--dry-run]   write the block into every door
  python3 spells/sync-rules.py check               exit 1 if a door lacks it or its copy differs

Why a copy and not a link: an agent started inside a member loads that member's AGENT.md and, depending on the harness, nothing
above its git root. Codex and Gemini stop there. A linked rule is read when someone thinks to; a loaded one is read every time.
The source is RaBbLE-Agent/RaBbLE-Rules.md, between <!-- rules:begin --> and <!-- rules:end -->.
A door with no markers gets the block before its first '## ' heading: near the top, where it is read. Chrysalis is a read-only archive and
is left alone.
"""
import re
import sys
from pathlib import Path

GRIM = Path(__file__).resolve().parents[1]
ROOT = GRIM.parent
SOURCE = GRIM / "RaBbLE-Agent/RaBbLE-Rules.md"
ARCHIVES = {"RaBbLE-Reliquary", "RaBbLE-Chrysalis"}   # the archive was renamed from Chrysalis; both names are skipped
BLOCK = re.compile(r"<!-- rules:begin -->.*?<!-- rules:end -->", re.S)


def doors():
    """The Collective's AGENT.md and each cloned member's. CLAUDE.md and the others are links to these."""
    for d in [ROOT, *sorted(p for p in ROOT.glob("RaBbLE-*") if (p / ".git").exists())]:
        if (d / "AGENT.md").is_file() and d.name not in ARCHIVES:
            yield d / "AGENT.md"


def with_block(text, block):
    if BLOCK.search(text):
        return BLOCK.sub(lambda _: block, text, count=1)
    first = re.search(r"(?m)^## ", text)
    at = first.start() if first else len(text)
    return f"{text[:at].rstrip()}\n\n{block}\n\n{text[at:]}"


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd not in ("apply", "check"):
        print(__doc__)
        return 2
    block = BLOCK.search(SOURCE.read_text()).group(0)
    stale = 0
    for door in doors():
        text = door.read_text()
        new = with_block(text, block)
        if new == text:
            continue
        stale += 1
        name = door.parent.name
        if cmd == "check":
            print(f"{name}/AGENT.md: rules block {'differs from the source' if BLOCK.search(text) else 'missing'}")
        elif "--dry-run" in sys.argv:
            print(f"would write {name}/AGENT.md")
        else:
            door.write_text(new)
            print(f"wrote {name}/AGENT.md")
    if cmd == "check":
        print("rules: every door carries the block" if not stale else "fix: python3 spells/sync-rules.py apply")
        return 1 if stale else 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
