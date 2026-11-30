# RaBbLE-Aether-Roadmap.md

```
transcribe ~ grimoire >> design system and visual identity mapped // %AETHER_ROADMAP_LOCKED%
```

> **Collective Context:** RaBbLE-Aether is the canonical design system and visual identity layer. See `RaBbLE-Agent/RaBbLE-Grimoire-Navigator.md` for how this fits the whole picture. See `log/EP1-AIR-CHECKLIST.md` for Episode 1 scope across all members.
> **Related:** [Collective Roadmap](../RaBbLE-Agent/RaBbLE-Roadmap.md) · [Aether Architecture](RaBbLE-Aether-Architecture.md) · [Build & CDN](RaBbLE-Aether-Build-CDN.md) · [Palette](../RaBbLE-Agent/RaBbLE-Palette.md)

---

## Now / Next (S376)

- **Milestone (`current.version.yml`):** CDN `v0.1.1` live at `aether.joinrabble.world`, then World pins it.
- **Where it stands:** `v0.1.1` released on `main` (S373); CDN serves `v0.1.0` and `v0.1.1-rc.1` (S367, `d77ce27`); World pins `v0.1.1-rc.1`.
- **Open blockers naming Aether:** B-49, Aether and NeBuLA `v0.1.1` not on the CDN (tags do not deploy; `publish-cdn.sh` wants Five-Es versions).

---

## Shipped since 2026-11-11

- Hard-edge set is the default: key, plate, fields, tabs, table; old variants mapped, glow and lifts cut (S356, `39ce606`, `f9fdfeb`).
- Palette values are data: magenta `ff2d9b`, red `ff2d6a`, colour grammar from the VSCode theme (S358, `a525bde`, `6848a81`, `3d9b74b`).
- Windows: round outside at 10px, hard inside, flowing ring on the one in focus (S358, `8a2c4fc`).
- Derived tokens defined once per theme scope; dead keyframes and alias classes removed; renders byte-identical (S358, `dcc8336`).
- Every native theme in `themes/` behind one installer, `install.sh` (S359, `f3da3e9`).
- One source for GRUB (as the Deck), Plymouth, login and lock, drawn by NeBuLA (S360, `d75fccd`); `rabble-static` Plymouth fallback (S367, `223f8aa`).
- Firefox theme rebuilt on Firefox's own tokens, checked in a throwaway Firefox (S364, `911a81e`).
- App frame: `rabble-frame.css` is the one source for Firefox and VSCodium, `themes/frame/build.py --check` (S371, `763e962`, `9119375`).
- `v0.1.1-rc.1` deployed to `/v0.1.1-rc.1/` on both CDN Workers, older paths unchanged (S367, `d77ce27`).
- `v0.1.1` squashed onto `main` and tagged (S373, `b706a18`).
- README in the Grimoire voice, quickstart for humans and agents, art takes Aether tokens; README is a copy of its Grimoire source (S373 `f73e3d9`, S374 `431a981`, `3edfd41`, `4b00fac`, S376 `8d004c1`).
- `package.json` holds the released `0.1.1`, not the rc (S376, `ea721d0`).

---

## Episode 1 Commitment (This Member)

**Genesis (Episode 1) deliverable:** CSS design system bundle, versioned and CDN-ready

**Status (S376, 2026-11-29):** Collective 0.1.1 (`registry/current.version.yml`). Aether `v0.1.1` is released on `main` (tag `v0.1.1`, S373, `b706a18`). The CDN serves `v0.1.0` and `v0.1.1-rc.1` (S367); World prod loads the rc.
**Milestone:** CDN `v0.1.1` live at `aether.joinrabble.world`, then World pins it. Open blocker: B-49.
Superseded (S376): the S248 status (`v0.0.0.1-rc.2` live); the old version scheme retired with the Echo.Episode.Iteration rulings (S370, S376).

**What ships:**
- [x] Component library defined (cards, buttons, grids, typography, utilities)
- [x] Build pipeline configured (esbuild, versioning, minification)
- [x] Repository is a git repo with remote
- [x] CSS bundle published to CDN (Cloudflare Worker, S153; rc.2 S235 adds askbox/statusbar). Superseded (S376): rc.2 is no longer served; the CDN serves `v0.1.1-rc.1` (S367, `d77ce27`) and `v0.1.0`.
- [x] Palette integrated as CSS variables
- [x] Imported by World pages
- [x] Desktop/app themes consumed by RaBbLE-OS (Firefox userChrome, VSCodium). Superseded (S376): the Kvantum source moved to OS (S201) has since come back: every native theme, Kvantum included, lives in `themes/` (S359, `f3da3e9`)
- [x] Released as `v0.1.1` on `main` (Genesis, Episode 1), DONE (S373, `b706a18`); CDN deploy of `v0.1.1` still pending (B-49)
- [x] `package.json` version and README current with the released `v0.1.1`: DONE (S376, `ea721d0`, `8d004c1`)

**Blocker:** B-49, the CDN deploy of `v0.1.1`. Superseded (S376): "None" (the Episode 1 blocker is now B-49)

**Dependencies:**
- None — Aether ships independently
- All other members import Aether CSS for consistent styling

**Deferred to Episode 2+:**
- Advanced component variants
- Animation library
- Theme switching system
- Custom property deep-dive

---

## Architecture (Episode 1)

**Single source:** superseded (S376): palette values are data in `registry/palette` in Grimoire, carried by `spells/palette.py` (rule 2, S358); `RaBbLE-Agent/RaBbLE-Palette.md` is the prose reference  
**Native themes:** `themes/` (S359, `f3da3e9`), installed by `themes/install.sh`  
**CSS output:** `dist/aether.min.css` (production), `dist/aether.css` (unminified)  
**Build tool:** esbuild  
**Versioning:** semver; Episode 1 is `0.1.x`, Aether `v0.1.1` current (`RaBbLE-Versioning.md`). Superseded (S376): Genesis as `0.1.0` alone  
**Distribution:** Cloudflare Worker at `aether.joinrabble.world` (per-member subdomain; unified CDN cancelled S196)  
**Usage:** `<link rel="stylesheet" href="https://aether.joinrabble.world/v0.1.0/aether.min.css">` (still served; `/v0.1.1-rc.1/` is the newest path served, S367; `/v0.1.1/` waits on B-49)

---

## Revision History

| Date | Change |
|---|---|
| 2026-05-15 | Episode 1 roadmap created |
| 2026-11-29 | S376 reconciliation: status dated, Now / Next and Shipped since 2026-11-11 added, superseded items marked |

---

```
transcribe ~ aether >> design system crystallized // %AETHER_ROADMAP_LOCKED%
```
