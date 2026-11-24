# Drift-Audit-S364.md: why the rules were not being followed, and what is left before v0.1.1

```
status: slice 1 done (S364, 2026-11-24). Queue below. Asked by Mark.
```

## Why the rules were not found

| # | Cause | Evidence | Now |
|---|---|---|---|
| 1 | The UI rule sat in the root `AGENT.md`'s state block, rewritten each session under a word limit. `Rules` itself had no UI rule | `AGENT.md` at 3721e67 | In the rules block, which state edits do not touch |
| 2 | No rule about comments or readable code existed anywhere | grep of every `AGENT.md` and `RaBbLE-Agent/` | `RaBbLE-Rules.md` 3 and 4, `RaBbLE-Code-Style.md` |
| 3 | Codex reads `AGENTS.md` by default and stops at the git root; we made `CODEX.md`. Its config names no fallback | `~/.codex/config.toml` | `AGENTS.md` linked in 12 repos; the block is in 11 doors (not Chrysalis, an archive) |
| 4 | Five of ten working members named the design system in their door; none said how code is written | rule matrix | Same block everywhere, `sync-rules.py check` |
| 5 | Pocket and ScRiBbLE had no git hooks; no hook ran any rule check | `.git/hooks` | Hooks in every repo; `rules-check.py --staged` warns |
| 6 | Doors were wrong: Pocket said Wi-Fi and voice were not started; World listed deleted pages; 59 findings | `door-check.py` | 0 findings. Displaced text is in `RaBbLE-*-Context-History.md`, verbatim |
| 7 | `distill-gists.sh` told its model the Collective is at "Episode 1 pilot (v0.0.0.0)", so each regeneration put retired words back | the prompt | Prompt fixed |
| 8 | `design-lint` skipped sCoRE | `MEMBERS` | Added, 0 errors |

Not changed: the Collective's `.claude/settings.json` memory hook still names `RaBbLE-Grimoire/common/`, a folder that is gone (harness config, gitignored: Mark's to change).

## Done in S364

- **Firefox** rebuilt: Aether roles mapped onto Firefox's own tokens, colours inherited, no rings inside the window. 33 of 96 old selectors matched nothing in Firefox 159 in the states the check reaches, the address bar ring among them; now 11 of about 55, all transient states. `themes/firefox/check.py`: 15 assertions pass. Not installed on Mark's profile.
- **Pocket firmware**: 57 sources laid out one statement a line (function bodies; tables left by hand); the renderer (`raster`, `compose`, `scene`, `luts`, `orbit`, `nl_list.h`, haze, store), motion and ADPCM commented. Every object that this tree can compile is byte-identical to before (68 compared, 0 differ; the 1.75C board file does not compile here, at HEAD either, and was not changed). Host suite 39 of 39.

## Queue, in order

1. **Comment the rest of the firmware.** `code-lint.py` counts: function 466, header 27, long 65, packed 16 in shipping code. Biggest: `rabble_orbit_logic.c` (79), `rabble_beam_score.c` (49), `rabble_input.c` (22), `rabble_wifi.c` (21). The count may only fall (`registry/code-lint.json`).
2. **A race in the turned-sprite cache** (`raster.c`, `rc_get`): both cores can remake one slot in the same frame; at worst a sprite is misplaced in one band for a frame. Found while commenting, by reading; not reproduced. Fix: make the copies in `nl_simulate`. A behaviour change, so its own commit.
3. **Old Grimoire docs:** `door-check.py --docs` finds about 1,000 dead paths in 142 docs. Most are plans that name files as they were. Needs a ruling: move finished plans to `historical/`, or stamp them. Live ones to fix first: `RaBbLE-NeBuLA-API.md`, `RaBbLE-NeBuLA-Roadmap.md`, `RaBbLE-World-MAINTAINING.md`, `RaBbLE-Pocket-Entity-Format.md`.
4. **Pages that draw:** `companion-app/web/public/portal.js` (3 canvas warnings) and ScRiBbLE's ink (2). Rule 1 says NeBuLA; ScRiBbLE's canvas is its ink, so maybe an exemption. Mark's call.
5. **World still says `backend="alive"`** until NeBuLA after 0.1.0 is released and pinned.
6. **Code-lint for JS and Python.** C only today.
7. **Gists** CommitStyle, Entity, Identity, Roadmap are older than their sources: read and sync.
8. **Leftovers from S360 to S362, uncommitted and not this session's:** Aether `themes/boot`, `plymouth-static`, `grub`, `qml`; NeBuLA `nimbus-backend.js`; OS plymouth `config.yml` and niri `config.kdl`; BaBbLE `captures/`. Someone should claim or drop them before a release is cut.
9. **Exo 2 is not installed on the OS** (Colour-Roles, open 7): the desktop, Firefox included, shows Noto Sans.
