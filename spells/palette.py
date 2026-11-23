#!/usr/bin/env python3
"""palette: colour is data. registry/palette/rabble.palette.json decides every value; this carries it everywhere.

Usage:
  python3 spells/palette.py apply [--dry-run]   carry a changed value into every surface, then regenerate what is generated
  python3 spells/palette.py check               exit 1 if any surface disagrees with the data
  python3 spells/palette.py report              where each colour lives, per repo

How a surface gets its colours:
  inherits   the format can refer to a name: Aether var(--rabble-x), NeBuLA and sCoRE read the registry, GTK, Waybar, Kitty, Mako
             and Fuzzel import a generated file. Prefer this; emitters are in aether_native.py.
  generated  the format takes only values and is nothing but colour (Qt, KDE, Claude Code, the muted theme): written whole.
  synced     the format only takes literals (VSCode JSON, Kvantum SVG, Firefox, niri, firmware headers). `apply` rewrites the
             old value to the new one in place, as #hex, 0xhex, bare hex with or without alpha, r,g,b and r;g;b.
Every tracked text file in `repos` is a surface unless `skip` names it, so a new file is covered without being listed
(`include` names living files inside a skipped folder).
Archives (Chrysalis, BaBbLE, Xperimental) and the log are history and are never rewritten.
"""
import colorsys
import fnmatch
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from aether_native import emitters, hexof, rgb   # noqa: E402

GRIM = Path(__file__).resolve().parents[1]
ROOT = GRIM.parent
DATA = json.loads((GRIM / "registry/palette/rabble.palette.json").read_text())
LOCK = GRIM / "registry/palette/applied.json"
COLORS = {k: v["hex"].lower() for k, v in DATA["colors"].items()}


def hex_re(h):
    # not inside a longer hex run, except a trailing alpha pair, or the Linux console form \e]P1rrggbb
    return re.compile(r"(?:(?<![0-9a-fA-F])|(?<=\]P[0-9a-fA-F]))" + h[1:] + r"(?=(?:[0-9a-fA-F]{2})?(?![0-9a-fA-F]))", re.I)


def rgb_re(h):
    r, g, b = rgb(h)
    return re.compile(rf"(?<![\d.]){r}(\s*[,;]\s*|\s+){g}(\s*[,;]\s*|\s+){b}(?![\d.])")


def swap(text, old, new):
    n = 0

    def hx(m):
        nonlocal n
        n += 1
        s = m.group(0)
        return new[1:].upper() if any(c.isupper() for c in s) else new[1:]

    def tr(m):
        nonlocal n
        n += 1
        r, g, b = rgb(new)
        return f"{r}{m.group(1)}{g}{m.group(2)}{b}"
    return rgb_re(old).sub(tr, hex_re(old).sub(hx, text)), n


def surfaces():
    for repo in DATA["repos"]:
        base = ROOT / repo
        out = subprocess.run(["git", "-C", str(base), "ls-files", "-z"], capture_output=True, text=True, check=True).stdout
        skip = DATA["skip"].get(repo, [])
        for rel in filter(None, out.split("\0")):
            path = base / rel
            if (any(fnmatch.fnmatch(rel, s) for s in skip) and f"{repo}/{rel}" not in DATA["include"]) or path.is_symlink() or not path.is_file() or path.stat().st_size > 4_000_000:
                continue
            try:
                yield repo, rel, path, path.read_bytes().decode("utf-8")
            except UnicodeDecodeError:
                continue


def legacy(repo, rel):
    leg = DATA["legacy"]
    return leg["map"].items() if any(fnmatch.fnmatch(f"{repo}/{rel}", p) for p in leg["paths"]) else ()


ANY = re.compile(r"(?:#|0x)([0-9a-fA-F]{6})(?:[0-9a-fA-F]{2})?(?![0-9a-fA-F])|rgba?\(\s*(\d+)[\s,]+(\d+)[\s,]+(\d+)|rgba\(\s*([01]?\.\d+)\s*,\s*([01]?\.\d+)\s*,\s*([01]?\.\d+)|hsla?\(\s*(\d+)", re.I)


def near(text):
    """Saturated colours whose hue is the old magenta's: the shades made from it that a search for its hex cannot find."""
    lo, hi = DATA["near"]["hue"]
    for m in ANY.finditer(text):
        if m.group(8):
            if lo <= int(m.group(8)) <= hi:
                yield m.group(0)
            continue
        c = rgb("#" + m.group(1)) if m.group(1) else [int(v) for v in m.group(2, 3, 4)] if m.group(2) else [float(v) * 255 for v in m.group(5, 6, 7)]
        h, l, s = colorsys.rgb_to_hls(*(min(255, v) / 255 for v in c))
        if lo <= h * 360 <= hi and s > .45 and .18 < l < .85 and hexof(c) not in COLORS.values():
            yield m.group(0)


# ── files written whole: aether_native.py ───────────────────────────────────
MUTED = {**DATA["muted"]["set"], **{k: hexof(v * s for v in rgb(COLORS[k])) for k, s in DATA["muted"]["scale"].items()}}
EMIT = emitters(COLORS, MUTED)
GENERATORS = [["registry/entity/gen/js.py"], ["registry/entity/gen/crew.py"], ["spells/design-ref.py"]]

# ── places that define a colour by name: each must equal the data ───────────
NAMED = [
    ("RaBbLE-Aether/assets/palette/rabble-palette.css", r"--rabble-{n}:\s*(#[0-9a-f]{{6}})", None),
    ("RaBbLE-Aether/assets/palette/rabble-palette.scss", r"\$rabble-{n}:\s*(#[0-9a-f]{{6}})", None),
    ("RaBbLE-Grimoire/RaBbLE-Agent/RaBbLE-Palette.md", r"`rabble_color_{n}` \| `(#[0-9a-f]{{6}})`", None),
    ("RaBbLE-Grimoire/RaBbLE-Agent/RaBbLE-Palette.md", r"(?m)^  {n}:\s+\"(#[0-9a-f]{{6}})\"", {"dimmer"}),
    ("RaBbLE-Pocket/firmware/core/rabble_core/include/rabble_palette.h", r"RABBLE_HEX_{N}\s+0x([0-9a-f]{{6}})", {"dimmer"}),
    ("RaBbLE-OS/ansible/inventory/group_vars/all.yml", r"(?m)^  {n}:\s+\"(#[0-9a-f]{{6}})\"", None),
    ("RaBbLE-NeBuLA/src/registry/entity.generated.js", r"\"{n}\": \"(#[0-9a-f]{{6}})\"", None),
]


def apply(dry):
    was = json.loads(LOCK.read_text())
    changed = {k: (was[k], COLORS[k]) for k in COLORS if k in was and was[k] != COLORS[k]}
    dup = {h for h in (o for o, _ in changed.values()) if h in COLORS.values()}
    if dup:
        sys.exit(f"a retired value is still another colour, cannot tell them apart: {dup}")
    total = {}
    for repo, rel, path, text in surfaces():
        keep = DATA["keep"].get(f"{repo}/{rel}", [])
        new, n = text, 0
        for k, (o, w) in changed.items():
            if k not in keep:
                new, c = swap(new, o, w)
                n += c
        for o, k in legacy(repo, rel):
            new, c = swap(new, o, COLORS[k])
            n += c
        if n:
            total.setdefault(repo, []).append((rel, n))
            if not dry:
                path.write_bytes(new.encode("utf-8"))
    for repo, files in total.items():
        print(f"{repo:18} {sum(n for _, n in files):5} values in {len(files)} files")
    if dry:
        return
    for rel, fn in EMIT.items():
        (ROOT / rel).parent.mkdir(parents=True, exist_ok=True)
        (ROOT / rel).write_text(fn())
    face = ROOT / "RaBbLE-OS/spells/fastfetch-face.sh"   # blended art: regenerated, not swapped
    if subprocess.run(["bash", str(face)]).returncode:
        print("WARNING: fastfetch art not regenerated (needs cargo): run", face)
    LOCK.write_text(json.dumps(COLORS, indent=0) + "\n")
    for g in GENERATORS:
        subprocess.run([sys.executable, str(GRIM / g[0]), *g[1:]], check=True)   # needs jsonschema: plain python3 here


def check():
    bad = []
    old = list(DATA["retired"])
    for repo, rel, _, text in surfaces():
        for o in old:
            why = DATA["retired"][o].split()[0]
            if why in DATA["keep"].get(f"{repo}/{rel}", []):
                continue
            live = "\n".join(l for l in text.split("\n") if "(candidates)" not in l)   # a trial page shows old values on purpose
            n = len(hex_re(o).findall(live)) + len(rgb_re(o).findall(live))
            if n:
                bad.append(f"{repo}/{rel}: {n} x {o} ({DATA['retired'][o]})")
    for repo, rel, _, text in surfaces():
        for o, k in legacy(repo, rel):
            if hex_re(o).search(text) or rgb_re(o).search(text):
                bad.append(f"{repo}/{rel}: {o}, the old palette's {k}")
    for repo, rel, _, text in surfaces():
        if f"{repo}/{rel}" not in EMIT and not rel.endswith(".md") and not any(fnmatch.fnmatch(f"{repo}/{rel}", p) for p in DATA["near"]["ok"]):
            live = [l for l in text.split("\n") if "(candidates)" not in l]
            hits = sorted(set(near("\n".join(live))))
            if hits:
                bad.append(f"{repo}/{rel}: made from the old magenta: {', '.join(hits[:6])}")
    for repo, rel, _, text in surfaces():
        if repo == "RaBbLE-OS" and re.search(r"[34]8;5;\d|%[FK]\{\d+\}", text) and not rel.endswith((".md", ".jsonc")):
            bad.append(f"{repo}/{rel}: a 256-colour code; use 38;2;r;g;b")
    for rel, pat, missing in NAMED:
        text = (ROOT / rel).read_text()
        for n, h in COLORS.items():
            if missing and n in missing:
                continue
            m = re.search(pat.format(n=n, N=n.upper()), text, re.I)
            if not m:
                bad.append(f"{rel}: no definition of {n}")
            elif m.group(1).lower().lstrip("#") != h[1:]:
                bad.append(f"{rel}: {n} is {m.group(1)}, data says {h}")
    for rel, fn in EMIT.items():
        p = ROOT / rel
        if not p.exists() or p.read_text() != fn():
            bad.append(f"{rel}: not what palette.py generates")
    if json.loads(LOCK.read_text()) != COLORS:
        bad.append("data changed but not applied: run palette.py apply")
    print("\n".join(bad) or f"palette: {len(COLORS)} colours, every surface agrees")
    sys.exit(bool(bad))


def report():
    for repo in DATA["repos"]:
        counts = {}
        for r, _, _, text in surfaces():
            if r == repo:
                for k, h in COLORS.items():
                    n = len(hex_re(h).findall(text)) + len(rgb_re(h).findall(text))
                    if n:
                        counts[k] = counts.get(k, 0) + n
        print(f"{repo:18}", "  ".join(f"{k} {n}" for k, n in counts.items()))


cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
{"apply": lambda: apply("--dry-run" in sys.argv), "check": check, "report": report}.get(cmd, lambda: sys.exit(__doc__))()
