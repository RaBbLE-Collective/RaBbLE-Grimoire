#!/usr/bin/env python3
"""version-check: every place that states a member's version must agree with its source.

Rule (RaBbLE-Versioning.md section 3): each member has one source for its
version, and every other place that states it mirrors that source. This spell
reads the sources and reports every mirror that disagrees. It only reads; it
never edits anything.

Usage:
  python3 spells/version-check.py            check everything; exit 1 if any mirror disagrees
  python3 spells/version-check.py --quiet    print only problems

Exit codes: 0 all mirrors agree (warnings allowed), 1 at least one mirror disagrees.

Layout assumed (same as spells/readmes.sh): the Grimoire sits beside the
members, inside the Collective root.
"""
import json
import re
import sys
from pathlib import Path

GRIMOIRE = Path(__file__).resolve().parent.parent
ROOT = GRIMOIRE.parent

# Members that carry a released version. Collective means the root repo itself.
MEMBERS = ["Collective", "Grimoire", "Aether", "NeBuLA", "World", "sCoRE", "OS", "Pocket", "ScRiBbLE"]

# A semver number as written in docs, with an optional leading v.
SEMVER = r"v?(\d+\.\d+\.\d+)"


def member_dir(member):
    """The repo folder for a member; the Collective root repo is its own folder."""
    return ROOT / ("RaBbLE-Collective" if member == "Collective" else f"RaBbLE-{member}")


def read_text(path):
    """File text, or None when the file does not exist."""
    return path.read_text(encoding="utf-8") if path.is_file() else None


def source_version(member):
    """The version a member releases: its root VERSION file, else package.json.

    Returns (version, where) or (None, None) when the member is not cloned.
    """
    folder = member_dir(member)
    text = read_text(folder / "VERSION")
    if text:
        return text.strip(), "VERSION"
    text = read_text(folder / "package.json")
    if text:
        return json.loads(text)["version"], "package.json"
    return None, None


def other_native_versions(member):
    """Version statements in a member's native manifests that must equal its source.

    Returns a list of (where, version). These are warnings, not failures: some
    members keep a second number on purpose and need a ruling from Mark.
    """
    folder = member_dir(member)
    found = []
    pocket = read_text(folder / "firmware" / "version.txt")
    if member == "Pocket" and pocket:
        found.append(("firmware/version.txt", pocket.strip()))
    cargo = read_text(folder / "tui" / "Cargo.toml")
    if member == "sCoRE" and cargo:
        hit = re.search(r'^version\s*=\s*"([^"]+)"', cargo, re.M)
        if hit:
            found.append(("tui/Cargo.toml", hit.group(1)))
    group_vars = read_text(folder / "ansible" / "inventory" / "group_vars" / "all.yml")
    if member == "OS" and group_vars:
        hit = re.search(r'^rabble_os_version:\s*"([^"]+)"', group_vars, re.M)
        if hit:
            found.append(("ansible rabble_os_version", hit.group(1)))
    return found


def mirrors(member, version):
    """Every doc place that states this member's released version.

    Returns a list of (where, stated_version_or_None, is_present). A mirror
    that is not found is skipped, not failed: not every member has every one.
    """
    out = []

    # The manifest mirrors the released version (registry/manifests).
    manifest = read_text(GRIMOIRE / "registry" / "manifests" / f"RaBbLE-{member}.manifest.yml")
    if manifest:
        hit = re.search(r'^version:\s*"([^"]+)"', manifest, re.M)
        if hit:
            out.append((f"registry/manifests/RaBbLE-{member}.manifest.yml", hit.group(1)))

    # The README source carries a version badge as alt text: alt="Version v0.1.1".
    readme_path = GRIMOIRE / "README.md" if member == "Grimoire" else GRIMOIRE / f"RaBbLE-{member}" / "README.md"
    readme = read_text(readme_path)
    if readme:
        hit = re.search(r'alt="Version ' + SEMVER + '"', readme)
        if hit:
            out.append((str(readme_path.relative_to(GRIMOIRE)) + " (badge alt)", hit.group(1)))
        # The badge image file named in the same tag must say the same number.
        img = re.search(r'src="[^"]*version-' + SEMVER[2:] + r'\.svg"', readme)
        if img:
            out.append((str(readme_path.relative_to(GRIMOIRE)) + " (badge file)", img.group(1)))

    # The Grimoire's CONTEXT header states its version.
    if member == "Grimoire":
        context = read_text(GRIMOIRE / "CONTEXT.md")
        hit = re.search(r"^version:\s*" + SEMVER, context or "", re.M)
        if hit:
            out.append(("CONTEXT.md (version line)", hit.group(1)))

    # sCoRE states its version in the CONTEXT header of its own repo.
    if member == "sCoRE":
        context = read_text(member_dir(member) / "CONTEXT.md")
        hit = re.search(r"\|\s*version:\s*" + SEMVER, context or "")
        if hit:
            out.append(("RaBbLE-sCoRE/CONTEXT.md (header)", hit.group(1)))
    return out


def collective_readme_claims(versions):
    """The Collective README states one version per member row, and its badge file.

    The badge alt text is already checked as a README mirror in mirrors().

    Returns (where, member, stated) triples read from the README source.
    """
    path = GRIMOIRE / "RaBbLE-Collective" / "README.md"
    text = read_text(path) or ""
    claims = []
    # A table row: | [Member](url) | what it is | `v0.1.1` |
    for row in re.finditer(r"^\|\s*\[(\w+)\]\([^)]*RaBbLE-\1\)[^|]*\|[^|]*\|\s*`" + SEMVER + r"`\s*\|", text, re.M):
        claims.append((f"RaBbLE-Collective/README.md (table, {row.group(1)})", row.group(1), row.group(2)))
    # The Collective badge file must hold the same number as its alt text.
    svg = read_text(GRIMOIRE / "RaBbLE-Collective" / "assets" / "badges" / "version.svg")
    if svg:
        label = re.search(r'aria-label="version: ' + SEMVER + '"', svg)
        if label:
            claims.append(("RaBbLE-Collective/assets/badges/version.svg", "Collective", label.group(1)))
    return claims


def main():
    quiet = "--quiet" in sys.argv
    problems = 0
    warnings = 0
    versions = {}

    def say(line):
        if not quiet:
            print(line)

    for member in MEMBERS:
        version, where = source_version(member)
        if version is None:
            say(f"  .    {member}: not cloned, skipped")
            continue
        versions[member] = version
        say(f"  ok   {member} {version} (source: {where})")

        for place, stated in mirrors(member, version):
            if stated != version:
                print(f"FAIL {member}: {place} says {stated}, source says {version}")
                problems += 1

        for place, stated in other_native_versions(member):
            if stated != version:
                print(f"warn {member}: {place} says {stated}, root says {version}: a second source, needs a ruling")
                warnings += 1

    # Claims in the Collective README are checked against the sources read above.
    for place, member, stated in collective_readme_claims(versions):
        if member in versions and stated != versions[member]:
            print(f"FAIL {member}: {place} says {stated}, source says {versions[member]}")
            problems += 1

    print(f"version-check: {problems} disagree, {warnings} warnings")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
