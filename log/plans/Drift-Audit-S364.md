# Drift-Audit-S364.md: why the rules were not being followed, and what is left before v0.1.1

```
status: slice 1 done (S364, 2026-11-24); S364's last request finished by S367 (2026-11-27, below). Queue below. Asked by Mark.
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

The Collective's `.claude/settings.json` memory hook named `RaBbLE-Grimoire/common/`, a folder that is gone: fixed S367 at Mark's word (points at `RaBbLE-Rules.md` and `RaBbLE-Agent-Protocols.md`; gitignored, so no commit).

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

## S367: S364's last request, finished

S364 ran out of session at Mark's last message (2026-11-24): fix the hook, archive dead paths and old plans, log the firmware, commit everything but sCoRE, answer three questions. S367 did it:

- **Hook:** fixed (above).
- **Old plans:** seven plans to `log/plans/done/` (the three EP1 plans, the two pre-S360 boot plans, the S193/S196 architecture audit pair), rows moved to Completed with a reason each. Fifteen hub docs to `<hub>/historical/` (World RC1, EP1 unification, MAINTAINING, the May regression and debug notes, Grimoire browser plan, Integration-Ethos plan, the NeBuLA Episode plan, perf handoff and rearchitecture, both 0.1.0 identity audits, sCoRE local tickets, Pocket V1 firmware plan and Muse bring-up). Every reference repointed; archived logs, session logs and Context-History files left verbatim.
- **Dead paths:** `door-check.py --docs` now skips `historical/` and Context-History (records) and resolves a hub doc's paths against the member repo it describes (it used to resolve them against the Grimoire, so `src/index.js` in the NeBuLA API doc counted as dead). Count: about 1,010 in 142 docs, now 391 in 93. `RaBbLE-NeBuLA-API.md` 0, `RaBbLE-Agent-Protocols.md` 0 (its NeBuLA build rule still said to copy the bundle into World, and its Plymouth rule described the retired frame player: both rewritten). World's README and Architecture carry a stale banner; rewrite queued below.
- **Leftovers (item 8):** committed and pushed S367: Aether boot (`plymouth-static`, cheaper animated theme, QML cooperative canvas), OS plymouth selector and niri note, NeBuLA nimbus grid colour, sCoRE MCP. BaBbLE `captures/` was capture spells writing to a path the repo stopped ignoring; spells repointed to `intake/captures/_inbox`, files moved there.
- **World `alive` (item 5):** done. NeBuLA and Aether v0.1.1-rc.1 released to the CDN; World pins it (dev.joinrabble.world) with `backend="nimbus"`; ScRiBbLE pins it (live); Pocket companion pins it (deploy is manual, not done).
- **Rulings recorded:** dead docs are archived, not stamped (Mark: "archive"). ScRiBbLE ink: rendered by NeBuLA, the drawing is the user's artifact (Thin-Shells-Plan row). Firefox theme applied by Mark.

### Firmware: done and left

- Done (S364): 57 sources one statement a line; renderer (`raster`, `compose`, `scene`, `luts`, `orbit`, `nl_list.h`, haze, store), motion and ADPCM commented; 68 objects byte-identical; host suite 39 of 39. Nothing flashed.
- Left: queue items 1 and 2 above (466 functions without a comment, biggest `rabble_orbit_logic.c`; the `rc_get` race). Not touched S367.

### Queue after S367 (replaces items 3, 5 and 8 above)

1. Firmware comments (item 1), the `rc_get` race (item 2): unchanged.
2. Rewrite `RaBbLE-World-README.md` and `RaBbLE-World-Architecture.md` from World's `CONTEXT.md` (both describe the pre-face boot and chat pages).
3. The next dead paths: `RaBbLE-Pocket-Entity-Format.md` (26: firmware paths from before the core/apps reorg), `RaBbLE-Pocket-Capture-Plan.md` (19), `RaBbLE-OS-DevHistory.md` (16), `RaBbLE-DistilledNonZense.md` (16), `RaBbLE-OS-Fix-BootChain.md` (12), `RaBbLE-NeBuLA-Roadmap.md` (12). `python3 spells/door-check.py --docs` lists them all.
4. Pocket `portal.js` drawing into `<nebula-pocket>`/`<nebula-deck>` (item 4), and ScRiBbLE's ink into NeBuLA (new, from the ruling).
5. NeBuLA tests that are stale, not broken: `unified.playwright` (expects the 0.4 s swap; D7 made it 0.6 s; `backdrop()` energy) and `effects.playwright` (stars never enable); unchanged since S356. Update them to the rulings.
6. Items 6, 7, 9 unchanged.
7. Prune the Claude memory index (`MEMORY.md`, about 4.3k tokens loaded every session, three times the root door): many lines repeat Grimoire rulings. Durable content into the Grimoire first, then cut.
