#!/usr/bin/env python3
"""door-check: does every door still lead somewhere, and does it say what is true today?

Usage:
  python3 spells/door-check.py [Member]     findings per door; exit 1 if any
  python3 spells/door-check.py --docs       also every Grimoire hub doc (a report, exit 0), skipping historical/ and Context-History records

A door is what an agent reads before it works: AGENT.md, CONTEXT.md, README.md of each repo, the Collective's REFERENCES.md, the gists.
  path     a path in backticks or a link that exists nowhere it could mean (member, Grimoire, Collective root)
  retired  a word that stopped being true, with what replaced it (RETIRED below; add to it when you retire something)
`door-check: ok` on a line exempts it: history that says it is history.
"""
import re
import sys
from pathlib import Path

GRIM = Path(__file__).resolve().parents[1]
ROOT = GRIM.parent
# The archive is read-only history. Both names work until the old clone folder is gone.
ARCHIVES = {"RaBbLE-Reliquary", "RaBbLE-Chrysalis"}
RETIRED = [
    # Episodes came back in S370 as version lines (Episode 1 Genesis = 0.1.x), so
    # "Episode N" is true again; only the old EP1 shorthand and air-date talk stay retired.
    (r"\bEP1\b|\bEp1\b|Episode [IVX]+\b|air date|air checklist", "EP1/air dates retired: say Episode 1 Genesis (0.1.x)"),
    # Versioning vocabulary retired by S370 and S376 (Echo.Episode.Iteration).
    (r"\bEcho [0-9]+:|Echo 0: Establishing|Evolution 0|Epoch\.Evolution\.Echo|version_collective|\barc_next\b|\barc_crossed\b|five-slot|Five-Es|five Es",
     "retired versioning words (S376): the version is Echo.Episode.Iteration"),
    (r"registry/epochs/|current\.epoch\.yml", "moved S376: registry/current.version.yml"),
    (r"CDN rc\.\d|v0\.0\.0\.1-rc", "CDN is at v0.1.0"),
    (r"version: v0\.0\.0\.0|v0\.0\.0\.0/", "pre-semver version"),
    (r"RaBbLE-Grimoire/common/|RaBbLE-Agent/common", "common/ is RaBbLE-Agent/"),
    (r"RaBbLE-Catalog\.html|\bAtlas\)", "the gallery: RaBbLE-NeBuLA/gallery"),
    (r"backend=\"threejs\"|threejs-backend", "the Three.js backend is gone (S356)"),
    (r"--rc-|\.rc-\*", "rc- names are gone (S356)"),
]
BUILT = {"aether.css", "aether.min.css", "nebula.iife.js", "nebula.esm.js"}   # build output: named in doors, never tracked
REF = re.compile(r"`([~\w./@-]+\.(?:md|py|sh|yml|yaml|mjs|js|css|html|c|h|json|txt))`|\]\(([^)#\s]+?\.md)[^)]*\)")


def doors(only=None):
    for d in [ROOT, *sorted(p for p in ROOT.glob("RaBbLE-*") if (p / ".git").exists())]:
        if d.name in ARCHIVES or (only and d.name != only):
            continue
        names = ["AGENT.md", "CONTEXT.md", "README.md"] + (["REFERENCES.md"] if d == ROOT else [])
        yield from (d / n for n in names if (d / n).is_file())
        if d == GRIM:
            yield from sorted((GRIM / "gist").glob("*.md"))


def basenames():
    """Every file name in the Collective, for references by bare name."""
    skip = {"node_modules", ".git", ".venv", "build", "dist", "managed_components", "third_party", "target"}
    out, stack = set(), [ROOT]
    while stack:
        for p in stack.pop().iterdir():
            if p.is_dir() and not p.is_symlink():
                if p.name not in skip and not p.name.startswith("build-"):
                    stack.append(p)
            else:
                out.add(p.name)
    return out


def exists(ref, door, names):
    if ref.startswith("~"):
        return not ref.startswith("~/RaBbLE-Collective") or Path(ref).expanduser().exists()
    if "/" not in ref:
        return ref in names or ref in BUILT
    if ref.startswith("/"):
        return True   # an absolute path or a URL path on a server: not ours to judge
    if re.match(r"[\w-]+\.joinrabble\.world/|(config|\.config)/", ref):
        return True
    if ref.split("/")[-1] in BUILT:
        return True   # build output (dist/...): gitignored, named on purpose
    member = door.relative_to(ROOT).parts[0] if door.parent != ROOT else ""
    # a Grimoire hub doc (RaBbLE-Grimoire/RaBbLE-NeBuLA/...) describes the member repo of the same name (S367)
    if member == GRIM.name and door.parent != GRIM:
        member = door.relative_to(GRIM).parts[0]
    bases = [door.parent, ROOT, GRIM, GRIM / "RaBbLE-Agent", ROOT / member, GRIM / member]
    return any((b / ref).exists() for b in bases) or any(p.exists() for b in (ROOT / member,) if member for p in b.glob("*/" + ref))


def check(door, names):
    text = door.read_text(errors="replace")
    for i, line in enumerate(text.split("\n"), 1):
        if "door-check: ok" in line:
            continue
        for m in REF.finditer(line):
            ref = m.group(1) or m.group(2)
            if ref.startswith("http") or "YYYY" in ref or "template" in ref:
                continue
            if not exists(ref, door, names):
                yield i, "path", ref
        for pat, why in RETIRED:
            m = re.search(pat, line)
            if m and not re.search(r"retired|formerly|old |older|history|pre-semver|kept|immutable", line, re.I):
                yield i, "retired", f"{m.group(0)}: {why}"


def main():
    names = basenames()
    only = next((a for a in sys.argv[1:] if a.startswith("RaBbLE")), None)
    bad = 0
    for door in doors(only):
        for line, rule, what in check(door, names):
            bad += 1
            print(f"{door.relative_to(ROOT)}:{line}: {rule}: {what}")
    print(f"doors: {bad} findings" if bad else "doors: every path resolves, nothing retired")
    if "--docs" in sys.argv:
        for doc in sorted(GRIM.glob("RaBbLE-*/**/*.md")):
            # historical/ and Context-History are records of what was true: old paths in them are expected (S367)
            if "historical" in doc.parts or "Context-History" in doc.name:
                continue
            n = sum(1 for _, rule, _ in check(doc, names) if rule == "path")
            if n:
                print(f"  {n:3} dead paths  {doc.relative_to(GRIM)}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
