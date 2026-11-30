# SESSION-LOG.md — RaBbLE Collective

Running log of significant sessions. Most recent at top.
Format: date, what was done, where things were left, what's next.

> Older months live in `log/archive/sessions/YYYY-MM.md` (rotated by `spells/rotate-session-log.sh`).
> Find a session: `grep -l "Session S142" log/archive/sessions/*.md`

---

## LATEST — 2026-11-29 · S376 (docs-drift-genesis)

**Phase:** Echo 0 · Episode 1 Genesis (v0.1.1).
**This session:** Echo.Episode.Iteration across the live docs, READMEs sourced in the Grimoire, Grimoire v0.1.2 and Collective v0.1.1 sealed
**Blockers:** → `log/BLOCKERS.md`. B-09/B-11/B-13/B-15/B-16/B-18/B-20/B-21/B-22/B-23/B-24/B-25/B-26/B-27/B-28/B-29/B-32/B-33/B-38/B-43/B-44/B-46/B-47/B-49/B-50/B-51 open.
**Next:** Mark rules the code-docs and graphify plan (G1 to G3, D-a, D-b); CDN v0.1.1 with member README releases; B-47

---



## 2026-11-29 · Session S376 (docs-drift-genesis)

- **Repos:** Grimoire, Collective, Aether, NeBuLA, World, sCoRE, OS, Pocket, ScRiBbLE, BaBbLE, Xperimental.
- **Asked (Mark):** a docs fix-up, clean-up and drift rectification of the Collective and the Grimoire for the Genesis `v0.1.x` line; the version is Echo.Episode.Iteration (five Es retired), the Episode is the release unit, Genesis is an invite-only gated preview and Exodus the first public beta; READMEs tracked in the Grimoire; the three lines (main, genesis/0.1.x, new-horizons) kept coherent; the Grimoire released to main. Sub-agents on Haiku allowed. Mid-session: make sure the code is documented well, and look at graphify.
- **Ruled (Mark):** Echo and Epoch are synonyms; the position file is `registry/current.version.yml`; READMEs sourced in the Grimoire, copied at release; the fix ships as the Grimoire's next Iteration; a member's Iteration joins the open release record; Grimoire and Collective now, member READMEs onto main with the CDN session. `log/DECISIONS.md`, S376.
- **Built:** `RaBbLE-Versioning.md` and its gist rewritten; `registry/epochs/current.epoch.yml` moved to `registry/current.version.yml` with echo/episode fields, read by status.sh, end-session.sh, init-project.sh, build-kb.py; door-check knows the retired words; five Haiku agents swept about 95 live docs (reviewed: local `v0.0.0.0` dev paths restored, Vision-Arc tiers restructured, a superseded doc reverted, "CDN serves" corrected); rule 5 says a README is a copy of its Grimoire source, synced to every door; `spells/readmes.sh` (check, sync, adopt) and all 11 READMEs adopted into `RaBbLE-<Member>/README.md`; release.sh gained a README ward, record lookup by member and version, and a fix for the stamp that never committed; `VERSION` files now on new-horizons in seven repos and package.json at 0.1.1 in Aether and NeBuLA, because the `merge -s ours` join made the next rc merge delete them; manifests mirror released versions.
- **Released:** Grimoire `v0.1.2` and Collective `v0.1.1` on main (rc.1 on genesis/0.1.x, record `registry/releases/v0.1.1.yml`, `release.sh check` green for both). new-horizons pushed everywhere (BaBbLE has no remote, B-23).
- **Left:** member mains still show the S373 READMEs; they ride along with the CDN `v0.1.1` session (B-49: `publish-cdn.sh` still wants four-slot versions). Older plans still say "Echo 1/Echo 2" for horizons; `RaBbLE-Versioning.md` section 1 says how to read them. The Pocket wire format's `u16[5]` version fields are a contract, left for Mark. Proposed, not built: `log/plans/Code-Docs-and-Graph-Plan-S376.md` (graphify trial on sCoRE: 9 s offline, about 2k tokens a query).
- **Roadmaps (Mark: "quite stale"):** six member roadmaps reconciled by Haiku agents against git, the session log, `current.version.yml` and BLOCKERS (Shipped-since and Now/Next sections; 158 cited shas, all verified to exist); the Collective roadmap's member table and its gist rewritten; `current.version.yml` sCoRE status corrected (accounts live since S346). **Ruled:** Echo 1's gate is the first closed loop; Sovereignty is a goal on the horizon, not a gate.
- **Resolved with Mark:** Pocket 0.1.4 runs on both Waveshare boards (1.75-B, 1.75-C): registry and Pocket roadmap updated, milestone now Deck UI usability. No lawyer review: B-27 annotated, a ruling note atop the five live plans that name one. **Render origin hostname redacted** from every tracked file in the public Grimoire (26 files, `<render-origin>`), `chat-bridge.py` and `chat-local.sh` default to `score.joinrabble.world`; B-47 stays open for the git history (scrub or locked origin), the sCoRE TASK-0003 machine ID, wrangler configs and `neon.ts`. Private Pocket firmware keeps the URL as its working default.
- **Branches:** new-horizons merged into `genesis/0.1.x` in every releasing repo so the Genesis lines carry the latest content and docs (no tags; sCoRE's Render redeploys from it).
- **Next:** Mark rules G1 to G3 and D-a, D-b; then CDN `v0.1.1` with the member README releases; B-47.

## 2026-11-29 · Session S375 (readmes-art-home)

- **Repos:** Collective, Grimoire, Aether, NeBuLA, OS, Pocket, sCoRE, ScRiBbLE, World, BaBbLE, Xperimental.
- **Asked (Mark):** clean up Gemini's S374 READMEs, one Quickstart with no human/agent split, art that is Aether-native, a real TUI screenshot, READMEs on `genesis/0.1.x`, and all README art in the Grimoire loaded by URL.
- **Built:** `spells/svg-tokens.py` turns SVG palette colours into `var(--rabble-NAME, hex)` (48 files, pixel-identical in Chromium before and after); the Human/Agent split merged in seven READMEs; the sCoRE TUI screenshot rendered headless (`tui/rabble-tui/examples/shot.rs`, `tui/shots/render.py`); README art moved to `RaBbLE-Grimoire/assets/` (shared badges) and `RaBbLE-<Member>/assets/`, READMEs load it from `main` by raw URL; the convention is in `RaBbLE-Design-System.md`. Genesis commits built with git plumbing (no checkout), eight members plus the Grimoire.
- **Released:** everything pushed (new-horizons everywhere, genesis in nine repos). Grimoire sealed `v0.1.1` with `release.sh` in a clean clone (the live tree is always dirty with logs): VERSION stamped, record names the Grimoire, `main` equals the tag, all 44 README image URLs return 200. Local Grimoire `genesis/0.1.x` was 267 commits behind origin and was reset to it.
- **Left:** OS keeps its wallpaper and generators (the installer reads them); Aether keeps its design library. New blockers: screenshots in Grimoire git versus SiGiL's bytes-stay-home rule; two unpromoted Crew colours in the sCoRE logo.
- **Next:** the Grimoire docs rectify (may seal `v0.1.2`); a spell that builds the READMEs at release (placeholders for art, local paths for preview, tag-pinned URLs when sealed); then the CI/CD session (`HANDOFF-S373`): CDN `v0.1.1`, RaBbLE-Dev sealing, B-47.

## 2026-11-29 · Session S374 (readmes-aether-nebula)

- **Repos:** Collective, sCoRE, OS, Aether, NeBuLA, World, Pocket, Grimoire, ScRiBbLE, BaBbLE, Xperimental (all on `new-horizons`).
- **Asked (Mark):** spice up the `new-horizons` READMEs using `sCoRE`, the `sCoRE`/`OS` sketches, `Octopus-SI-OS`, and `LifeOS`; replace generic badges/ASCII diagrams with Aether-styled pills and Aether/NeBuLA SVGs, use a Crew-coloured Matrix Builder icon for `sCoRE`, add OS/ScRiBbLE screenshots from `BaBbLE`, and render `<nebula-pocket>` live for `Pocket`.
- **Built:** Aether SVG pill badges (`assets/badges/*.svg`) across all 11 repos; canonical white-cored portal-eye SVG logos (`assets/logo.svg`) including the 9-cell Crew Matrix Builder icon for `sCoRE` and the laptop device logo for `OS`; Aether/NeBuLA SVG architecture diagrams (`assets/architecture.svg`) for `Collective`, `sCoRE`, and `Pocket`; live Playwright `<nebula-pocket>` render (`RaBbLE-Pocket/assets/logo.png`); `OS` Plymouth/login/shell captures and `ScRiBbLE` canvas capture copied from `RaBbLE-BaBbLE` into `assets/shots/`.
- **Next:** CI/CD session (`HANDOFF-S373`): CDN `v0.1.1`, RaBbLE-Dev sealing, quieter tooling traces; B-47.

## 2026-11-29 · Session S373 (genesis-releases-readmes)

- **Repos:** all nine releasing repos, Grimoire.
- **Asked (Mark):** sCoRE v0.1.1 to main as a squash; then the Genesis releases and new READMEs across the Collective, commit to the Grimoire, push, every doc link resolving.
- **Ruled (Mark):** hosting (B-47): private deploy repo plus a secret origin header from the Worker (not built); release number depends on whether the repo already had a `v0.1.0` tag (Aether, NeBuLA, World get `v0.1.1`; Collective, Grimoire, OS, Pocket, ScRiBbLE get `v0.1.0`; sCoRE `v0.1.1`); OS and Pocket get a one-line `VERSION` file.
- **Built:** `spells/release.sh` (rc, seal, check; dry run until `--go`; fast-forward only), `publish-rc.sh` retired to a pointer. Every repo: `new-horizons` merged into `genesis/0.1.x`, version stamped, tag on the line, one squash commit on `main` with tree equal to the tag, `main` joined back with `merge -s ours`. Records: `registry/releases/v0.1.0.yml` and `v0.1.1.yml`. Eight READMEs restyled to the sCoRE pilot voice. Link check over every README: relative links and Grimoire doc targets resolve; the root README no longer links BaBbLE, Xperimental, Chrysalis (no GitHub repo) and marks Pocket private.
- **Found:** Pocket and ScRiBbLE `main` shared no history with `genesis`, so `merge -s ours` needed `--allow-unrelated-histories` (fixed in `release.sh`). The Aether and NeBuLA CDN has no `v0.1.1` path: tags do not deploy it (`publish-cdn.sh` still wants Five-Es versions and a laptop wrangler deploy). World stays pinned to `v0.1.1-rc.1`. Root README fix sits one commit past its `v0.1.0` on `main`.
- **Next:** a proper CI/CD session (`HANDOFF-S373-CICD-Sealing-Identity-Session.md`): CDN `v0.1.1`, sealing as RaBbLE-Dev, quieter Claude traces; B-47.

## 2026-11-29 · Session S372 (versioning-w1-readmes)

- **Repos:** all nine releasing repos, Grimoire, sCoRE (Worker), BaBbLE (README).
- **Asked (Mark):** put `genesis/0.1.x` on origin, switch Render, prune `release/0.1.0`, clean World's 160-commit `main`, make the READMEs sparse (overview, human and agent quickstart, doc map), then restyle sCoRE's after LifeOS and Octopus-SI-OS.
- **Built:** W1 (branches pushed, `release/0.1.0` pruned with 0 commits lost, Render on `genesis/0.1.x` and deployed); W4 (claim at session start, `Session: SNNN` commit hook in 12 repos, `log/sessions.jsonl`, `end-session.sh` no longer guesses); World `main` is two commits with `v0.1.0` and a backup tag (Mark's call, prod redeployed, 200); nine READMEs cut, shed sections kept as `RaBbLE-<Member>-Reference.md`; sCoRE README in RaBbLE's voice with a Worker-drawn live and version badge (cyan up, magenta down, violet version), colours from a generated module; "License" spelled American everywhere.
- **Ruled (Mark):** World `main` = initial commit plus one Genesis commit; keep the badge colours as specified; sCoRE README is okay for v0.1.0, docs are links to the Grimoire, stay vague about deployment; wants deployment and hosting detail closer to the chest than public git.
- **Found:** live sCoRE reports `0.1.1-dev` (committed `-dev`); the Render origin hostname is in about 35 public Grimoire lines; no secrets or Cloudflare IDs in any wrangler config. Logged as B-47 and B-48.
- **Next:** `HANDOFF-S372-Versioning-W2-Release-Spell.md`: Mark picks the hosting option, then W2 `release.sh`, W3 records and the other mains.

## 2026-11-29 · Session S370 (versioning-episode-lineage)

- **Repos:** Grimoire (plans only). Nothing built, no branches cut.
- **Asked (Mark):** run the S369 versioning and roadmap audit, propose options, then rule.
- **Found:** Genesis `v0.1.0` is on `main` in Aether and NeBuLA only; six repos left `release/0.1.0` unmerged since 11-11; sCoRE uses it as Render's deploy branch. "Echo 1" has three live meanings, "Genesis" five. `registry/releases/` never existed. `v0.1.1-rc.1` is tagged on `new-horizons`. sCoRE `VERSION` (`0.1.1-dev`) exists only on `release/0.1.0`. The 14 session gaps confirmed; 28 numbers have 2 to 8 headings; cause is `end-session.sh:168-175` inferring the number. "Arc" was coined in the S322 sweep (`3df92f1`), never ruled.
- **Ruled (Mark):** Episodes return as lineage lines (Genesis = Episode 1 = Collective `v0.1.x`, Exodus = `0.2.x`); three numbers, MAJOR reserved; members keep their own semver (lockstep pair carries the Collective number); `genesis/0.1.x` in every repo holds rc and version tags, `main` gets the squashed stable point; land `v0.1.0` on `main` across the Collective; upstream first once Exodus opens; Exodus gate = Mark comfortable with public sign-ups; Evolution retired to Xperimental lore; Echo kept, unassigned; prototypes in Xperimental; sCoRE deploys from `genesis/0.1.x`; session number claimed at start, commit hook auto-claims as backstop; Pocket firmware builds private in GitHub Actions, published to R2 only; deploys off the laptop.
- **Written:** `log/plans/Versioning-Episode-Lineage-Plan.md` (fully ruled, W1 to W8, wards), `log/plans/Session-Isolation-PROPOSAL.md` (not ruled). A concurrent S371 commit swept the staged plans once; S371 reset and re-committed without them, then the plans landed in `84ff6dc`.
- **Next:** W1, cut `genesis/0.1.x` in every repo and land `v0.1.0` on `main`; then W2 `release.sh`, W4 claim at start.

---

## 2026-11-29 · Session S371 (app-frame)

- **Repos:** Aether, OS (`config/firefox/user.js`), Grimoire (Design System rule 5, Colour Roles, Design Reference).
- **Asked (Mark):** the Firefox theme did not look like the VSCodium one; make the apps one system: sizes, borders, fonts, grounds, corners, input boxes.
- **Built:** `RaBbLE-Aether/assets/theme/rabble-frame.css` (tokens, panel ring, tab ring, flowing field) is the one source; `themes/frame/build.py` writes `firefox/rabble-frame.css` and `vscodium/assets/custom.css` with each program's selectors (`--check` fails if stale). VSCodium's own rules moved to `vscodium/assets/vscodium-parts.css`; no colour typed there.
- **Ruled by Mark:** option 3 (rings where they survive updates); the VSCodium look is the app feel; Firefox at 1.2x like VSCodium zoom 1 (`layout.css.devPixelsPerPx` 2.4, in `user.js`); one radius ladder (xs 2, sm 4, md 6, lg 8, xl 12, max 12) from VSCodium's cornerRadius scale; flow only on fields that talk to something live.
- **Grounds:** the VSCodium theme json is the reference: every ground is the void (`--rabble-pane`), only inputs, menus and the palette are raised (`--rabble-field`); `surface` is not an app ground. Firefox mapped to it; the address bar has VSCodium's two command-centre states.
- **Docs changed:** Design System rule 5 (the radius ladder replaces "hard inside, never above 10"); Colour Roles "grounds" table; `themes/README.md`; Design Reference regenerated.
- **Mistakes:** `themes/vscodium/inject.sh` duplicated the Ansible `vscode` task and skipped the `product.json` checksum repair (corrupt banner); removed. Early work was labelled S368, which belongs to another session; relabelled S371.
- **Method:** Firefox checked in a throwaway headless profile (`themes/firefox/check.py`, 31 assertions); VSCodium in an isolated headless instance over CDP (`--ozone-platform=headless`), never the live session.
- **Left:** deploy with `bash RaBbLE-OS/apply-aether.sh` (sudo; VSCodium CSS and checksum); GTK, Qt, waybar not on the ladder or the grounds; no gallery specimen for `.rabble-frame` or `.rabble-field-flow`; gallery look sliders (`radius-sm`, `radius-lg` defaults) not rerun after the ladder; `build.py` not hooked into `palette.py apply`.
- **Then (Mark's notes):** measured both live: every ground samples (10,0,16) in both apps; UI text 15.0 to 15.25 logical in both (13px at 1.2x); ring 5 physical px in both. Real deltas fixed: Firefox address bar text was 1.05em and the box 30 px against the command centre's 27 (now pinned to the shared 13px and `--rabble-field-height`); VSCodium settings now outline each setting as a card like Firefox's sections. Not seen live yet: the pinned address-bar height after a Firefox restart.

## 2026-11-29 · Session S369 (log-audit-versioning)

- **Repos:** Grimoire only (this entry). Read-only audit; no spell, rule or door changed.
- **Asked (Mark):** is the Collective missing sessions; then a programmatic log that ties sessions to versions; then a prompt for Opus to audit versioning and the roadmap.
- **Found:** 354 distinct sessions have a heading in `SESSION-LOG.md` plus `log/archive/sessions/*.md` (S1 to S368). 14 numbers have none: S28, S47, S133 to S137, S202, S282, S293, S305, S342, S344, S349 (S282, S293, S305 appear in handoffs, plans or ledger; S342, S344, S349 nowhere searched). Entries are summaries (median about 1,970 characters); `log/sessions/` holds 77 transcripts, all from 2026-10-29 on; the local Claude transcripts start 2026-11-13. Not checked: whether the 14 were real sessions, skipped, or collisions.
- **Cause of clobbered numbers:** `session-number.sh claim` is atomic but optional; without it `end-session.sh` infers the number from the newest log heading. Three stores (log, ledger, `~/.claude/sessions`) are written separately and none records the version.
- **Proposed, not built:** append-only `log/sessions.jsonl` as the source of truth; claim in the sCoRE or `rabble` launcher; commit-msg hook adds the session trailer; release spells stamp `version_released_in`; door shrinks to a pointer. Mark to rule: launcher vs spell, generated vs hand-written log, backfill of the 14 gaps as `gap` records, timing against the RC.
- **Rulings pending (Mark):** Exodus is defined two ways (`current.epoch.yml`: observation, memory, first closed loop; Mark: Resend, portal UI/UX, E2E encryption). v0.1.1 is not released across the Collective; the root door's "toward v0.1.1" is stale. Rules to be tiered into contracts and ratcheted practices, with a marked prototype lane in World.
- **Delivered:** a self-contained Opus prompt to audit the versioning and roadmap system, fold past logs into a tagged `Genesis / v0.1.xx` archive, and tie it to the Grimoire MCP (kept in the chat; not saved to a file).
- **Next:** Mark rules on the Exodus definition and the four launcher questions; run the Opus audit; then a plan in `log/plans/` and the claim-and-trailer slice.

## 2026-11-27 · Session S367 (rescue-rc-clean)

- **Repos:** all. Pushed everywhere except BaBbLE (no remote).
- **Asked (Mark):** pull and push so everything is on GitHub (his PC died on battery); rescue dead sessions; relabel the cloud session; finish S364's last request; NeBuLA and Aether as v0.1.1-rc.1 on the CDN for every page; dev.joinrabble.world; boot applied by Mark and working (polish later, not urgent); R2 encryption still in progress; deploy the MCP if ready, else keep building OAuth and login.
- **Rescued:** S364 cut off by the session limit at Mark's last message (done now, see `log/plans/Drift-Audit-S364.md` § S367); S365 (MCP) and the 11-23 boot-stall session (`6a08275e`, unnumbered) died uncommitted and unlogged: committed, pushed, logged (S365 entry below; boot work = Aether `plymouth-static` and the cheaper animated theme, OS `rabble_plymouth_theme`). The 11-23 morning limit was already rescued by S357.
- **Relabel:** the 11-27 cloud session (LifeOS spec) reused S354; now S366 (Wards handoff renamed).
- **Release:** NeBuLA and Aether `0.1.1-rc.1` (tags `v0.1.1-rc.1`), deployed to `/v0.1.1-rc.1/` on both CDN Workers; every older pinned path byte-identical before and after. World (dev.joinrabble.world, `backend="nimbus"`), ScRiBbLE (scribble.joinrabble.world, live) and the Pocket companion (not deployed: manual) pin it. Checked in a browser: World wakes to the full face and chat, ScRiBbLE renders, no page errors. Gallery, nimbus and deck suites pass; `unified` (4) and `effects` (8) fail exactly as since S356 (stale expectations).
- **MCP:** not deployed. Render tracks `release/0.1.0`, not `new-horizons` (doc corrected). Server tests pass on 3.12. Three deploy gates in `Collective-MCP-Plan.md`: the sign-in page must show where the code goes (open client registration lets a forged link phish a real sign-in), the page must be Aether (typed hex today), and a second review plus one real connector run.
- **Docs:** 7 plans to `log/plans/done/`, 15 hub docs to `historical/`; `door-check.py --docs` resolves hub docs against their member and skips records: about 1,010 dead paths to 391. Agent Protocols' NeBuLA build rule (copy into World) and Plymouth rule (frame player) were wrong: rewritten. Capture spells wrote to an unignored BaBbLE path: fixed.
- **Not verified:** the Pocket companion on the RC in a browser (its deck suite passes on the same NeBuLA); real-hardware boot of `rabble-static`.
- **Next:** MCP gates; Mark rules on ScRiBbLE's mark (RaBbLE now) and BaBbLE's remote; Drift-Audit-S364 § Queue after S367; boot polish session.
- **Onboarding cost (S364's question):** a Claude session loads the root door (about 1.4k tokens) and the memory index `MEMORY.md` (about 4.3k); a member door adds 2k to 3.5k. The memory index is the largest fixed cost and many lines repeat Grimoire rulings: it could be pruned (move anything durable into the Grimoire first, then cut the line).

## 2026-11-27 · Session S368 (p1-wards)

- **Repos:** Grimoire only (docs). Cloud session, branch `claude/p1-wards-documentation-hquqnq`, merged into `new-horizons`. Worked from `HANDOFF-S366-P1-Wards.md` and the spec sections it names; the outside project was not opened.
- **Done:** P1. `RaBbLE-Development-Methodology.md` gains Wards (Adopted); `RaBbLE-DocTemplates.md` gains plan and handoff templates, each with `## Wards`; `RaBbLE-Agent-Protocols.md` gains two rules (an unchecked ward is not holding; a miss adds a ward the same session); one line each in `log/plans/CONTEXT.md` and `log/handoffs/CONTEXT.md`. Mark approved the wording.
- **Not done:** `distill-gists.sh` not run: no gist covers these docs, and running it would only rewrite the seven it maps. B-45 opened, then narrowed to B-46 when upstream fixed the stale Episode prompt.
- **Wards:** four hold, one not checked (a cold reader learns wards from the Methodology section and template alone). States recorded in the handoff.
- **Found:** `session-number.sh` offered S367, already Mark's (named in the S366 entry, not as a heading); this session took S368 by hand.
- **Next:** P2 from `HANDOFF-S368-P2-Pulse-Log.md` in a fresh session: its step 0 is the cold reader for P1's open ward, then five questions for Mark before building. B-46 (which docs get gists) waits on Mark.

---

## 2026-11-27 · Session S366 (lifeos-prior-art)

- **Number:** relabelled from S354 (S367, 2026-11-27): S354 is the 2026-11-21 Pocket Deck session. Its commits still say S354.
- **Repos:** Grimoire only (docs). Branch `claude/fervent-darwin-24bo93` (cloud session). LifeOS read from a scratch clone outside every repo; no other member touched.
- **Asked:** look into cloning or porting danielmiessler/LifeOS (MIT) into RaBbLE-OS and the Collective. Mark chose route B: ideas into the Collective, implementation kept clean.
- **Done:** `log/plans/Prior-Art-LifeOS-Ideas-Spec.md`, a behaviour spec under the Dependency Policy's Behaviour-Spec Isolation: 14 ideas (I-1 to I-14, including about 30 skills described by job only), slices P1 to P8, rulings table. Cold-start `log/handoffs/HANDOFF-S354-P1-Wards.md`.
- **Rulings (Mark):** spec is the only bridge; names **Horizons**, **Wards** (was "proof lines"), signals: murmurs (gut: GruMbLE, ChuCkLE) and ripples (felt: TreMbLE, SpaRkLE); Horizons are their own Cosmos space, linked from Grimoire roadmap and goal items; rebuilt skills get A/B tested against the LifeOS originals, which may then be integrated directly or ported more closely; port the best skills; P1 first, docs only, in a fresh session clean of LifeOS context. The Personal Cosmos is everything that is one human's (Grimoire, Horizons, EnGrAm, ScRiBbLEs, BaBbLE, Xperimental, rablets); `RaBbLE-Personal-Cosmos.md` lags that and is in P3.
- **Signals, final:** the Pulse log holds murmurs (GruMbLE, ChuCkLE), ripples (TreMbLE, SpaRkLE) and WhimPuLsEs (wishes, typed with the commit impulse they would become: mend, spark, harmonize and so on; a granted WhimPuLsE's commit names its entry). Nothing open.
- **Next:** P1 from HANDOFF-S366 in a fresh session; the S353 thread (W2-5/6) is unchanged.

---

## 2026-11-24 · Session S365 (collective-mcp), logged by S367

- **Repos:** sCoRE, Grimoire. The session died (PC battery) before committing or logging; S367 committed (`8233c89`) and pushed it. Not deployed.
- **Asked (Mark):** an MCP so Claude Code and Claude web get the Collective's context without the monorepo; the login decides the Grimoire.
- **Done:** `server/grimoire_mcp.py` (`/mcp`, read tools, Collective source from a local checkout or a GitHub snapshot), `server/mcp_oauth.py` (OAuth 2.1, PKCE, open client registration, rotating refresh), migration `0011`, `/login`'s check shared as `authenticate()`; 36 new tests. Plan: `log/plans/Collective-MCP-Plan.md`.
- **Found:** R2 holds plaintext (DB snapshot, transcripts, personal Grimoires); only BYO keys are encrypted. Three options put to Mark; he answered S367: encryption in progress.

---

## 2026-11-24 · Session S364 (onboarding-coherence)

- **Repos:** all doors; code in Aether, Pocket, OS, Grimoire. Committed locally, nothing pushed, nothing installed or flashed.
- **Asked (Mark):** rules ignored or not findable; audit onboarding, docs pass, more comments and readable code (C first), all UI is Aether and NeBuLA, Firefox rebuilt, drift down towards v0.1.1.
- **Work:** `RaBbLE-Rules.md` synced into 11 doors, `RaBbLE-Code-Style.md`, `rules-check.py` (sync-rules, door-check, code-lint, design-lint, palette) in the pre-commit hook of every repo, `AGENTS.md` for Codex; doors 59 findings to 0; Firefox on its own tokens; Pocket renderer, motion and ADPCM commented and 57 sources laid out, machine code identical (68 compared, 0 differ), host suite 39/39.
- **Found, not fixed:** race in `raster.c` `rc_get` (both cores, one slot). Queue: `log/plans/Drift-Audit-S364.md`.
- **Mark to run:** `bash RaBbLE-Aether/themes/install.sh apply firefox`, `dotctl apply firefox` (blank-page colour), restart Firefox.

## 2026-11-24 · Session S363 (pocket-deck-portal-park)

**Repos:** Pocket, NeBuLA, Grimoire. **Work:** Orbit back chip says RaBbLE and takes the side colour (cyan Applets, magenta Settings), flashed keep mode; mock glass battery bolt and Wi-Fi size, mirror feeds battery; real docked parity capture and findings (mean diff about 11.5, mesh nodes and ring weight left); Portal plan written (new portal.html in World, guest demo, Collective/Grimoire right column). Palette already in 0.1.4. **Left:** Deck UI usability (Home, Settings, FW manager) and the portal are not started in code; Mark picks both up in a new session. **Handoff:** `log/handoffs/HANDOFF-S363-Deck-Parity-Portal.md`, plan `log/plans/Portal-Plan.md`. Dev servers :8799 and :8080 left running.

## 2026-11-23 · Session S362 (boot-login-tty-pocket-0.1.4)

- **Repos:** OS, Pocket, Grimoire. OS and Pocket committed locally, nothing pushed.
- **Asked (Mark):** GRUB never shows, black screen boot to login, login crashed, themed pre-login TTY, TTY glyphs wrong, bigger TTY text, publish latest Pocket firmware to R2.
- **Login crash, root cause:** greeter sway lost the Plymouth DRM-master race (journal: libseat "Device or resource busy", session closed 11 ms later). `rabble-sddm-compositor-wait` never retried: Fedora `start-sway` runs sway under `systemd-cat`, so sway's output goes to the journal and the wrapper's EBUSY grep read an empty file. Wrapper now retries on a non-zero exit within 5 s (20 tries, 0.5 s). Not deployed, not tested on a real greeter start.
- **GRUB:** installed grub.cfg is `timeout_style=hidden timeout=3` (any key in that window shows the menu; Esc or Shift). Mark ruled: keep hidden. Deck theme and fonts are installed. A Windows entry exists.
- **TTY:** `rabble-console-font.service` now also paints the Aether palette on tty1-6 before getty (RABBLE_TTY=1 mode of `rabble-tty-palette.sh`); new themed `/etc/issue` template; zsh prompt uses `┌ └ >` on `TERM=linux`. A logoless fastfetch on TTY was tried and reverted at Mark's call. Font size is at the kernel ceiling (ter-v32b, 16x32, 240x75); the sextant logo glyphs need kmscon (Fedora 44 has 10.1.1) or a custom font: proposed, not started.
- **Pocket 0.1.4:** rebuilt all four images (175b and 175c, RaBbLE and Foundling), staged, uploaded with `release-firmware.py 0.1.4 --upload remote`; manifest and all 16 parts verified by size and sha256. Builds not run on hardware (includes S357 serial-touch commit, unflashed, and S358 palette commits). 0.1.3 stays in the manifest.
- **Answered, not built:** cage is wlroots too, same race, no gain; niri can run the greeter via CompositorCommand (architecture call, kept sway for now).
- **Left uncommitted, not mine:** `ansible/roles/boot/plymouth/tasks/config.yml`, `config/niri/config.kdl`.
- **Mark to run:** `layerctl apply boot` (check `grep -c min_live_s /usr/libexec/rabble-sddm-compositor-wait` is 1), `dotctl apply zsh`, reboot; then `journalctl -b -t sway` for busy-then-retry.

## 2026-11-23 · Session S361 (tmp-rescue-niri-resize)

- **Repos:** Grimoire, OS. Nothing pushed, nothing committed in OS.
- **Asked (Mark):** triage `/tmp` before a reboot and keep what is worth keeping; then make niri windows resizable by dragging an edge.
- **/tmp rescue:** Crew reports S333 to AC2 (NiBbLE reviews 1 to 5, AC1/AC2 reviews, CoBbLE/CrumBbLE notes, crosstalk, Hermes survey) and five one-shot scripts copied to `log/archive/crew-reports-S333-AC2/` with a README index. gitleaks clean (one test-secret false positive allowlisted in `crumble-smoke.sh`). AC2 findings (refresh race `accounts.py:276-289`, silent console mailer) were not re-checked against current code. Left in `/tmp`: `pocket-deploy` (stale copy of `RaBbLE-Pocket/companion-app/web`), screenshots, logs, venvs, probe scratch, `claude-1000/`.
- **Niri resize:** built in already: Mod+right-drag resizes, Mod+left-drag moves, double-click an edge for full width or auto height. Plain edge-drag is not possible with `prefer-no-csd` (niri FAQ: no resize handles then, and niri draws none). Options were drop `prefer-no-csd` (loses niri border and uniform corners on CSD apps) or write a niri patch or upstream PR (few hundred lines of Rust, recurring rebase). **Mark ruled: accept the quirk. No change.**
- **Touched:** a three-line comment above the resize binds in `RaBbLE-OS/config/niri/config.kdl` documenting the mouse gestures. Uncommitted: the OS tree already carries S359's uncommitted edits, including that file.
- **Not verified:** the Mod+right-drag behaviour on Mark's desktop (no live-desktop testing).

---

## 2026-11-23 · Session S360 (boot-chain-render)

- **Repos:** NeBuLA, Aether, OS, Grimoire, Collective. Committed, not pushed. Not deployed: `apply-aether.sh --boot` is Mark's to run.
- **Asked (Mark):** lock screen like the login; login with a new entity (rendered, or live NeBuLA in Quickshell); Plymouth redrawn (brandmark, entity with portal outlines first and then the eyes, new log); a process to redraw all this when NeBuLA or Aether change; GRUB reworked, perhaps as the Deck; can the Claude crab have several colours.
- **NeBuLA:** `ui/entity-face.js`, the face on any 2D context (no DOM): `FACE_BOOT` (rims, voids, eyes), a loop that closes, live poses; runs inside QML's Canvas (`adaptQmlContext`). `rig-face` got a `reveal` hook; 19 of 19 web renders pixel-identical.
- **Process:** `RaBbLE-Aether/themes/boot` (`boot.json`, `bootlog.json`, `build.mjs` with a stamp of every input) and the spell `boot-art.sh check | build | shots`. NeBuLA and Aether builds say when pictures are behind; `apply-aether.sh --boot` refuses old ones. Guide: `RaBbLE-OS/layers/RaBbLE-OS-Boot-Art.md`.
- **GRUB:** the Deck, menu, countdown, console and editor in its screen. Found: theme fonts were named "Regular Regular" and never matched; console text was black on black.
- **Plymouth:** runs on the system's clock, frames skipped when slow; found its magenta was still the old one (a float `palette.py` cannot see; now generated).
- **Login and lock:** one QML picture (`themes/qml`), entity live. Lock is Quickshell (Fedora's); `rabble-lock` hands over to hyprlock on any failure.
- **Verified:** GRUB and plymouthd in QEMU (4K), greeter and lock in headless sway, lock with PAM allow and deny, killed, missing, broken, never-locking, called twice; installer in a throwaway root; `ansible-playbook --syntax-check`; design-lint 0; palette check.
- **Not verified:** real hardware boot, real PAM stack, niri and Hyprland taking over a dead locker (sway does), CPU of the lock on the real GPU (software GL: 45% of a core in use, 20% quiet, then still).
- **Crab:** two colours is all its theme has: body, and eyes (`clawd_background`). Now magenta with cyan eyes.

## 2026-11-23 · Session S359 (aether-native-themes)

- **Repos:** Aether, NeBuLA, OS, Grimoire, Chrysalis, Collective. Not pushed.
- **Asked (Mark):** gallery keys showed a red accent on active and no magenta; old magenta and red still about; one cohesive theme; Aether holds native and web themes and installs cleanly on the OS; magenta to cyan and cyan to magenta keys.
- **Keys:** the gallery's active row never listed magenta (cyan, violet, green, red). Now every accent, red only as a verdict. New `.rabble-btn-magenta-cyan`, `.rabble-btn-cyan-magenta` (edge, active, filled with `-primary`), `--rabble-flow-*` in OKLab (OKLCH bands on a fill). A lit or disabled primary had a dark label on a dark key: fixed.
- **Why things read red:** (1) shades made from the old magenta, invisible to a hex search: muted `#c42060`, Kvantum `#cc2060`, logo `#bf0050`, SDDM, the Plan app, High Entropy pages. `palette.py check` now refuses the hue band 331 to 341. (2) magenta tints laid over transparent turn maroon on the void: the ladder is over `--rabble-raised` now.
- **Native themes moved to `RaBbLE-Aether/themes`:** GTK3, GTK4, Qt, KDE, Kvantum, Waybar style, Kitty, Mako, Fuzzel, swayOSD, yazi, Claude, Plan app, SDDM, Plymouth, GRUB (Firefox and VSCodium were there). One list (`manifest`), one installer (`install.sh`: apply, status, diff, remove with restore, `--system`). dotctl bundle `aether` and the Ansible roles run it. Qt, KDE, Claude, Plan, muted theme are generated (`spells/aether_native.py`). Catppuccin and the cyan GTK layer retired to Chrysalis.
- **Claude Code greys (Mark asked):** not from S358; its theme set 10 keys and the greys were Claude Code's own (same in four versions on disk). Could not confirm they were once darker. Theme now covers them, darker and violet-tinted.
- **Verified:** gallery tests pass; design-lint 0 errors; palette check; installer in a throwaway home and root; GTK3, GTK4, Dolphin, SDDM, Mako, Fuzzel rendered in a headless compositor; `ansible-playbook --syntax-check`.
- **Not verified:** nothing deployed on Mark's desktop; Ansible roles not run (sudo); Plymouth and GRUB only re-pathed, not booted; KS install path not run.
- **Still drawn outside Aether and NeBuLA:** ScRiBbLE's ink (is the app), Pocket portal.js image blits (3, device captures), niri, Hyprland and hyprlock colour lines (synced), fastfetch art (nebula_glyph). World front page still `backend="alive"` until a NeBuLA release.

---

## 2026-11-23 · Session S358 (aether-nebula-dedupe-gallery)

- **Repos:** NeBuLA, Aether, Grimoire, Collective. `new-horizons`, not pushed.
- **Done:** NeBuLA: floor and graph share `_graph-scene.js` (1,250 lines to 746), scalar helpers once in `utils/math.js`, label-style id bug fixed. Aether: derived tokens defined once per theme scope, muted theme not repeated, 17 unread keyframes, the unreleased alias classes, `rabble.css` and `npm run cast` removed; `.rabble-brand-flow` reads the poles. New design gallery (`RaBbLE-NeBuLA/gallery/`, doc `RaBbLE-NeBuLA-Gallery.md`) replaces both `examples/gallery.html`.
- **Verified:** Aether specimens pixel-identical old vs new CSS except the wordmark under a violet pole (intended). Floor and graph API output same in old and new builds except the fixed label. `alive`, `deck`, `gallery` tests pass. `unified`, `effects`, `orbit` fail exactly as before this session.
- **Found, not fixed:** `orbit.playwright.mjs` throws `FACE is not defined` (since the S357 rescue). `cast-aether.sh` targets a World folder that no longer exists; palette `.json`/`.scss` have no readers; `dev-serve.sh` embeds an old copy of `dev-cdn.js`; `--rabble-gradient-*` has no readers outside one Xperimental demo.
- **Second half (Mark's review):** Atlas merged into the gallery (markup view; Studio reads the same list). Rounded keys (`-soft`, `-round`, `-circle`). Gradient contrast: primary stops were 1.07:1, now 3.15:1 and 8.3:1 through `--aether-grad-mid`, plus `--aether-grad-hold`. Doors, floor, Three.js backend, Grimoire ring, old minis retired to Chrysalis; `<rabble-graph>` rewritten in Canvas2D; Crew minis and `createEntityBody` (infinity, any angle) on `rig-face.js`; `elevation` attribute on the alive entity; World's 13 dead files removed. NeBuLA bundle 365 to 311 kB. Plan for the rest: `log/plans/Thin-Shells-Plan.md`.
- **Third part (Mark's rulings):** `alive` renamed **nimbus** (alias kept); tiers stable / in progress / High Entropy with measured cost; `nebula.high-entropy` bundle with Ball, Rave, Body rig, Fourier, Matrix; Studio to Chrysalis; Crew faces have opposed poles (`color_pole`, proposed); nimbus stroke pass about 10 percent faster, pixel-identical. Correction: the S353 U8 row calling drop `entity-rig` older than `specs/rig/entity-rig-demo.html` is wrong, they are different programs.
- **Wordmark:** `.rabble-brand-flow` blends pole to pole in OKLCH through violet; the pole hold added earlier this session had left a flat magenta block (Mark caught it).
- **Fourth part:** Pocket mirror no longer zooms in on load. Gallery: 41 controls to 26, each with a measured effect, plain labels, changed parts outlined, Compare. `design-lint.py` (251 errors to 0 across six members), World's OS page and legacy layer, ScRiBbLE fallback bug. Docs: Design-System, generated Design-Reference, Colour-Roles proposal, Cohesion audit, Renderer decision.
- **Fifth part (Mark's rulings):** cyan low energy, magenta high, RaBbLE in equilibrium (Colour-Roles rewritten around it; "cyan is you" withdrawn). Crew second colour = partner, on trial. Deck display blank when nothing is slotted, `screen="off"` blanks it.
- **Sixth part:** Crew faces as ink families (`color_face`, a set of two, flip-safe), GoBbLE oil slick (`setSlick`), print specimen, polarity trial theme (gallery only), deep-red candidates. Colour-Roles rewritten with Mark's directions; mirrored partners withdrawn.
- **Seventh part:** colour grammar extracted from the VSCode Aether theme (Mark: most on brand, magenta is active) and applied in Aether: ladder tokens, neutral at rest, cyan names, `.rabble-btn-primary`. Polarity trial and energy specimen withdrawn. Crew ink families kept for now.
- **Eighth part:** round outside, hard inside: windows 10px (cap) with the flowing cyan and magenta ring on the one in focus, everything inside square. Waybar moved to the colour grammar (headless render only, not deployed). Magenta and red candidates measured and put on trial in the gallery.
- **Ninth part:** colour became data (Mark): `registry/palette` + `spells/palette.py` (apply, check, report). Magenta `#ff2d9b`, red `#d60000` carried through eight repos. Waybar, Kitty, NeBuLA and the console ring now inherit. An older palette found and removed from Kvantum, GTK3, Hyprland and Ansible. Entity goldens and the sCoRE face fixture re-recorded (colour only). Red is an edge, not a fill (Mark).
- **Tenth part:** RaBbLE-OS's stale GTK themes and Waybar `.ref` retired to Chrysalis (local, not pushed); dotctl `gtk4` and `themes` bundles removed, so `apply all` is safe; Waybar reload keeps its config; `RaBbLE-OS/apply-aether.sh` deploys the look in one command.
- **Eleventh part:** Mark's first run of it applied the dotfiles, VSCodium and GTK files, then stopped at `papirus-folders` (it calls sudo itself). Fixed: that task runs as root, gsettings uses the user's own bus (facts gave uid 0), Bibata is only selected if installed, and an Ansible failure no longer skips the reload. Not rerun yet. Boot art and wallpaper: later (Mark). NiBbLE: leaning orange, unruled.
- **Twelfth part:** Mark reran it: desktop good. fastfetch had kept the old magenta (own Ansible tag, blended art, 256-colour codes). Art regenerated by `palette.py apply`, generators read the data, shells use true colour from a generated `rabble-palette.sh`, `check` refuses 256-colour codes in RaBbLE-OS, `apply-aether.sh` runs the fastfetch tag. `ls` archives are yellow, not red.
- **Thirteenth part:** red `#d60000` was too hard on the eyes (Mark: the old magenta, a bit redder). Red is now `#ff2d4d`, one data change. zsh command line: cyan when found, magenta while not (Mark).
- **Fourteenth part:** Waybar was too plain (Mark): per-module colours back at 82%, states on a tint.
- **Fifteenth part:** fastfetch is a dotctl bundle (no sudo); the text console palette is reachable (`--tags palette`) and in `apply-aether.sh`; terminal files deployed by the agent at Mark's request (kitty, fastfetch, zsh, bash; files only). Qt/KDE and login/boot: another session, `log/handoffs/HANDOFF-S358-OS-Aether.md`.
- **Sixteenth part:** the zsh prompt still used 256-colour `%F{160}` red (the harsh one): now by name, and `check` looks for that form. VSCodium's old lower-case theme file is removed by Ansible; its main process was from 13 November and needs a full quit.
- **Seventeenth part:** Mark's bar had not reloaded (likely the script was edited while it ran); reloaded at his request, `apply-aether.sh` now reads whole before it starts and reloads before Ansible. VSCodium's 10 stored hashes match the files: the corrupt notice is the old process.
- **Eighteenth part:** gallery page Red on trial (swatches); unknown commands no longer bold. Public sites are still on Aether 0.1.0 (old colours) until a release.
- **Nineteenth part:** red is `#ff2d6a` (Mark, by eye beside the magenta). Trial page removed.
- **Close:** dev server checked in a browser: gallery, World and the Pocket page with `?nebula=local&aether=local` use `#ff2d6a` and `#ff2d9b`; the Pocket page opened directly loads released Aether 0.1.0 (old colours). Mark's dotfiles match the repo. Not done: `apply-aether.sh` with sudo after the last red (VSCodium, GTK, text console), then quit VSCodium fully. Nothing pushed. Open: NiBbLE (leaning orange), Qt/KDE, login/boot, Exo 2, yazi, bat.
- **Next:** Mark reviews in a headed browser (restart dev-serve first); rule on the items above and on merging World's Catalog into `specimens.js`.

---

## 2026-11-23 · Session S357 (s356-rescue)

- **Repos:** NeBuLA, Pocket, Grimoire. `new-horizons`.
- **Done:** Rescue after the S356 usage limit. Committed the unfinished serial-touch work: NeBuLA `pocket-touch`/`pocket-button` events and intent-driven Orbit slide; Pocket firmware `>orbit=touch:down|move|up:X:Y` (orbit_stouch_*). Swept stray session event logs.
- **Unverified:** JS syntax-checked only; firmware not built (no IDF here), not flashed; `orbit.playwright.mjs` additions not run.
- **Next:** build firmware, run the Orbit playwright test, flash in keep mode; then HANDOFF-S356 items.

---

## 2026-11-22 · Session S356 (pocket-flasher)

- **Repos:** NeBuLA, Pocket (companion-app/web + firmware), Aether, Grimoire. `new-horizons` everywhere.
- **Asked:** Mark's sketch: Deck shell hardware (shoulders, power, volume wheel, Start/Select, D-pad left), six flasher screens, Orbit control over serial and a mock Orbit that matches the device; then audits of NeBuLA and Aether against RaBbLE feel vs AI tells, and a Settings Orbit rework.
- **Done:** Deck shell; flasher tabs + serial Orbit + status strip; `>orbit=view` firmware and mock Orbit renderer (device parity 5 to 7 mean diff on Home/Volume/Applets); firmware 0.1.4 flashed in keep mode; NeBuLA and Aether identity audits with renders; Aether hard-edge look made the default on dev; Settings Orbit regrouped (Sound, Sleep & wake, System; Level becomes Calibrate).
- **Also done:** Settings additions built and flashed (Clock, Battery, Shake to wake, Wi-Fi power; 3fc5aaa), parity on all new pages 4.3 to 4.5; NeBuLA identity pass (re-graded); Aether default promotion checked on World, Pocket, ScRiBbLE, BaBbLE.
- **Not done:** glyph set not picked (proposal page built), mid-slide mesh mirror, Text page device capture, battery in the strip, release/publish (nothing published).
- **Next:** HANDOFF-S356-Pocket-Flasher.md.
---

## 2026-11-22 · Session S355 (pocket-deck-parity)

- **Repos:** Pocket (companion-app/web), NeBuLA (backends, elements, registry output), Grimoire (registry, golden baselines, plan). `new-horizons` everywhere.
- **Asked:** pick up the parked Pocket work: D7 swap retune, finish the Deck mirror, then Parity (mock must match the real Pocket), Deck/flasher cleanup.
- **Done:** Deck mirror finished and committed (state poll, no dock on connect, Parity docks only for the capture, `portal_test.py` green). D7: swap 0.6 s, `arc_fu` 75 to 30 (bow about 15 px; min well gap 27.8 px, no touch), swap baselines re-recorded, Pocket flashed twice in keep mode (wifi connected, key present after). Deck: one display (status + screen share a frame), outlines no longer fold at the cradle corner, wider spacing on face buttons and D-pad, D-pad up/down walk controls and left/right change tab, magenta palette, tall layout status strip fixed. Mock Pocket: two small side buttons + USB-C slot, no IMU rotation, glass (clock, mode icon, Wi-Fi/sCoRE row, ring, two badges), device look on `pocket_web` (flat backdrop, no soft glows, thin mesh, no scanline overlays). Parity run headless against a real frame (verified sha256): mean pixel diff in the circle 24 to 14.
- **Fixed:** the unified backend fast-forwarded the sim on the host's `t: Date.now()` (eyes vanished, `thinking` flashed the screen); NeBuLA styles never reached the mock's shadow root, so at DPR 2 the entity was double size and off-centre.
- **Not done:** web lag unmeasured; Parity score on Mark's GPU not seen; mesh node look, eye and portal size/crispness, ring colour split and Wi-Fi icon size still differ from the real frame; battery not fed to the glass; NeBuLA Playwright tests not run (no Node playwright here); swap depth fade ruling, hands-on checks, listening fps, W2-7 effects port, W2-10/11 untouched.
- **Next:** Mark runs Parity (Y) and reads the fps line; then HANDOFF-S355 (mesh/eye match, lag profile), W2-7.
---

## 2026-11-21 · Session S354 (pocket-deck-unified-entity)

- **Repos:** Pocket (companion-app/web, firmware, sim), NeBuLA (backends, elements, effects), Grimoire (registry, golden, spells, plan, evidence). `new-horizons`.
- **Asked:** redesign the Pocket page from Mark's sketch as a NeBuLA-drawn handheld "Pocket Deck" whose mock Pocket mirrors the real one, and fold in the NeBuLA/entity wave 2, with a Sonnet fan-out; agents may flash and shoot (keep mode, never Wi-Fi or key).
- **Done:** plan + rulings D1-D7 in `log/plans/Pocket-Deck/`. Web: unified 2D backend with profiles (W2-5), `<nebula-deck>` and `<nebula-pocket>`, the Deck page (panels, drawer, Captures, Entity, Parity, Debug as a panel), effect host + yield ladder and 13 registry keys (W2-6), old pocket-entity.js deleted. Device: generated header, Canon swap and turn, `>entity.*` console with a 5 s dock lease and full state (W2-3/W2-12), cached rotated glass sprites (the 30 fps cause), tilt + reduced infinity in NeBuLA lite (W2-14), golden head-on retune (W2-4b). Pocket flashed in keep mode (Wi-Fi, key, Linked kept; NVS backed up). `flash-pocket.sh` token check fixed for the nested status. Dev path: `:8799/?nebula=local` proxies the NeBuLA watcher.
- **Rulings (Mark):** Deck as the Pocket manager; state mirror + shot parity; device gate cleared; agents may flash (keep); the Pocket runs undocked (dock only for a capture); swap 1.45 → 0.7 → 0.4 s built, then 0.6 s with less eye separation (D7, not built).
- **Not done:** D7; the Deck mirror page work is uncommitted and untested (tree + `wip/*.patch`); W2-7 effects, W2-10, W2-11; listening still 30-34 fps on the device; Mark's hand checks (tilt, roll, voice turn).
- **Next:** HANDOFF-S354: D7 swap retune, finish the mirror, depth-fade ruling, W2-7.
---

## 2026-11-18 · Session S353 (unified-entity-orchestration)

- **Repos:** Grimoire (docs, schema, evidence). Read every entity-render member; ran the Pocket host harness from a scratch copy (no Pocket files changed). `new-horizons`.
- **Asked:** run HANDOFF-S352-Opus: unify NeBuLA across the Collective, with one entity defined once and drawn on every surface.
- **Done:** wave 1 (14 read-only agents, sonnet/haiku pinned): census in `log/plans/Unified-Entity/census-S353/`. **U1 closed on draw order** (`u1/`: Pocket vs rig at 17 degrees, deterministic Playwright capture plus `FLIP=` harness copy). **U8 inventory merged** into the plan (26 rows, proposed statuses, Chrysalis landing, link safety). **Registry schema drafted:** `registry/entity/RaBbLE-Entity-Registry-Schema.md` + `rabble.entity.schema.json` (vocabulary, base + profiles, layers with drives and priorities, the U11 60 fps method, validator V1-V12); Canon 9.3 and spec 10.1 retired to it. Wave-2 briefs: `log/handoffs/HANDOFF-S353-Unified-Entity-Wave2.md`. DECISIONS S353. Sign-off page as an Artifact (https://claude.ai/artifact/D93HKLcGFKi745dAhPth4k).
- **Rulings (Mark):** 11 registry base = rig numbers, Pocket = profile; 12 device floor 60 fps, effects yield, web targets 60 with the governor as fallback; 13 device carries everything within budget, bokeh and haze not required, every layer drivable for expression (eyes define the entity, the mesh and Orbit are the second key expression); 14 alive decided from the inventory.
- **Found:** the Portal mounts the **alive** backend, not Canvas2D; no NeBuLA or Pocket file draws the infinity flow; World `RaBbLE-floor.js` is an unimported hand-rolled entity; NeBuLA `src/effects/` modules are drawn by no backend; the rig's eye fill `#f8faff` is off-Palette; the device swap is 0.7 s and planar, so its portals touch mid-swap; the device already runs at 31 to 41 fps while listening and speaking (S252), so it misses ruling 7; three idle models and three proportion sets coexist.
- **Not done:** no registry JSON, no code, no files moved (wave 2 is gated); encryption track untouched.
- **Next:** Mark signs off the seven decisions (U8, alive as the 2D backend, schema and vocabulary, cut mode U1-a, eye fill C5, device turn, orphan effects), then launch wave 2 from the S353 handoff.
- **Continued (same session):** Mark ruled 15-27 (plan): one unified NeBuLA web backend (alive + rig + Pocket web); Pocket occlusion dynamics with rest portal Y 1.00 (lower rim never covers the eye at idle); white eyes, pole outline, rim fade; every effect a NeBuLA effect; thinking = state with ponder/process moods; turn and swap on every surface; U8 signed (canonical stands, rest is reference or history); boot as a NeBuLA effect; wave 2 retires dead and duplicated code; mid-swap fix with z-order fixed through every move; backends NeBuLA lite (device) and NeBuLA glyph (terminal); Pocket head-on (elevation 0), no infinity on Pocket until tilt reaches NeBuLA lite (W2-14).
- **Wave 2 landed:** W2-1 registry v0.1.0 + validator V1-V12/V6b + 17 tests (Grimoire 81a0388, fixes 9157806, 5b076b8, 43e7902); W2-9 support table (affe394, regen 0d50dc9); W2-4 golden frames, green, all cross-surface diffs expected failures (2203d08); W2-8 host cost proxies + profiling build spec; W2-13 NeBuLA glyph (sCoRE af290b2, Grimoire 404e680, OS 77c6dc0 fastfetch spell). Device baseline on Mark's v0.1.3 by passive serial (43e7902): idle 60 fps at 14 ms busy core; after the first voice turn it stays at 30 fps (sprite 3.4 ms + ring 2.7 ms stuck); listening 27.4 ms. Wi-Fi never connected (no speaking data).
- **Still running at stop:** W2-2 web generator (writes `registry/entity/gen/js.py` + NeBuLA `src/registry/`); check its commit or rerun it.
- **Next (updated):** check W2-2, then W2-5/W2-6 unified web backend, W2-4b golden retune at elevation 0, W2-7 effects port, W2-10 retire; device fix for the stuck 30 fps after a voice turn (first device task, for Mark to flash); W2-3/W2-12/W2-14 after the Pocket reorg. Rerun two load-sensitive rabble-tui timing tests on a quiet machine.

## 2026-11-18 · Session S352 (unified-entity-and-encryption)

- **Repos:** Grimoire (docs only); read and ran the Pocket host harness; read NeBuLA. `new-horizons`.
- **Asked:** file the ZNP badge note; plan encrypt-everything on sCoRE, Neon and R2 with device-side decryption only; unify the entity across Portal, Pocket web and nebula_lite on NeBuLA with effect portability, 60 fps on Pocket, tweakable layers, and classify drifters into Chrysalis.
- **Done:** `RaBbLE-Pocket/RaBbLE-Pocket-ZNP-Badge-Research.md`; EP2 spec section 0a (keys as X25519, sealed metadata, capture flow, client-side search, threat table, slices E1 to E7); `Unified-Entity-NeBuLA-Unification-Plan.md` (rulings 1 to 10, first-pass inventory, effect-support table, slices U1 to U12); Opus fan-out handoff; DECISIONS S352 entry. Slice U1 half done: Pocket frame and rig frames rendered, camera mismatch found (compare at about 17 degrees, never 0).
- **Rulings:** trust line (never stored in plaintext, seen in flight); Pocket write-only with optional read key; registry JSON plus native renderers; Pocket web on NeBuLA Canvas2D/Three; nebula_lite on the same spec; all Pocket effects ported, tweakable as layers; Pocket 60 fps; one NeBuLA vocabulary; classify and retire drifters.
- **Found:** the rig page keeps `prop` internal (no UI for proportions); `gitleaks detect` over the whole Grimoire tree reports 709 pre-existing hits, so scan only the changed files.
- **Not done:** no code, no files moved; U1 comparison unfinished; encryption proposals (X25519, sealed metadata, client search) unruled; inventory statuses unsigned; no Artifact plan page (Mark's usual preference).
- **Next:** `log/handoffs/HANDOFF-S352-Opus-Unified-Entity-Orchestration.md` (Opus designs the registry, fans out Sonnet and Haiku).

## 2026-11-18 · Session S351 (portal-chat)

- **Repos:** sCoRE, World, Grimoire. `new-horizons`; deployed: sCoRE (Render, from `release/0.1.0`, migration 0010 confirmed in Neon read-only), World dev (CI, run green).
- **Asked:** HANDOFF-S350 B (portal chat and Pockets tab); admin invites as links.
- **Done:** sCoRE conversations carry a surface (`origin` on conversations, `surface` per turn, `blended` derived); one open conversation per member, so a Pocket picks up a web chat and the reverse; routes start/append/resume; `/api/v1/chat` takes `conversation_id` and keeps both sides. World portal Home: entity banner, saved chat, pickup of the open conversation, New chat, Continue here from Conversations (origin shown); Pockets tab keeps list and revoke and gains "Set up or manage my Pockets" (token handoff to the workbench, `RABBLE_POCKET_URL`); the add-a-Pocket and USB-key flow and `RaBbLE-pocket-serial.js` removed; admin invites minted and listed as `?invite=` links. Grimoire `dev-cdn.js` proxies `/api/*` and `/health` to sCoRE (`DEV_API_UPSTREAM` to change). New `tests/test_account_chat.py` (20 checks); face test fixed to route any origin.
- **Found:** `test_existing_auth_paths_unchanged` fails when suites run together on 3.12 with or without these changes (order-dependent, pre-existing); the face and portal tests hard-coded `localhost:8000`.
- **Rulings:** none new. Public face keeps guest chat; "all pages sign in" was read as the portal.
- **Not done:** no live click-through on dev (handoff to workbench, entity banner, Pocket pickup); access-token lifetime vs the workbench's 1 hour cookie unchecked; World `main` (prod) unchanged until Genesis; mapper and unified render (HANDOFF-S350 A) untouched; one shared sign-in cookie still undecided.
- **Next:** `log/handoffs/HANDOFF-S350-Mapper-and-Unified-Render.md`; click-through of the dev portal.

## 2026-11-18 · Session S350 (pocket-workbench)

- **Repos:** Pocket, sCoRE, World, Grimoire (Collective: state block only). `new-horizons`; deployed: sCoRE (Render, from `release/0.1.0`), the Pocket Worker (`pocket.joinrabble.world`), firmware 0.1.2 to the live R2 bucket.
- **Asked:** rescue the S347 deploy; the Pocket page as a workbench; the settings drawn like the hardware Orbit; the link checked with no Wi-Fi; naming, re-pairing that replaces the old record, revoke prompting a re-pair; lighter rendering; handoffs for the mapper and the portal chat.
- **Done:** the companion became a workbench (squircle housing with Connect and Menu keys and a status screen, round Pocket display with the Pocket's own entity, console as a wired device); Orbit on the display with tangent name pills that orbit the ring; one Connect key that connects, flashes, registers and pairs; key fingerprint `key_fp` in `status` (firmware 0.1.3) matched against sCoRE's per-device `fp`, plus a presence report from the computer; Wi-Fi: Orbit join now turns Wi-Fi on, `wifi.scan`, failure reason in `status`; sCoRE: revoke deletes the row, firmware per device, rename, report (migrations 0008, 0009 confirmed in Neon); lite 60 fps renderer with a governor (about 5 times less browser work), eyes follow the pointer, mic-driven bars (opt-in). Root `wrangler.jsonc` and the stray `a-b----ollective` worker removed.
- **Found:** a browser cannot read the laptop's Wi-Fi name or password (the page scans via the Pocket instead); hotspot failure was not 5 GHz (Maximum Compatibility was on): likely a wrong or stale password; sCoRE returns 403, not 401, for unauthenticated calls; the TUI tests fail to collect on Python 3.12 on both branches.
- **Rulings (Mark):** the page must not ask which board (a RAM-run mapper decides); Foundling install removed for now; revoke deletes records; the Orbit shows more text than the hardware because the display is bigger.
- **Not done:** firmware 0.1.3 is built and staged locally only (not on hardware, not published); the board mapper; the portal chat and Pockets tab (own session); the mesh transition into Settings, the boot animation and the console device rework (follow-ups Mark deferred); `test/portal_test.py` is stale; Pocket, World and Grimoire `new-horizons` pushed at the end of the session.
- **Next:** `log/handoffs/HANDOFF-S350-Mapper-and-Unified-Render.md` and `HANDOFF-S350-Portal-Chat-and-Pockets-Tab.md`.

## 2026-11-17 · Session S348 (chat-export-personal-grimoire)

- **Repos:** Grimoire, Personal-Grimoire (first major build-out), Incenergy, GCS, Jobotron3000 (+ Seeker). `new-horizons` in the Grimoire; the others on their own branches, no remotes pushed.
- **Asked:** work with the claude.ai account export and integrate it into the RaBbLE Grimoire and the Personal Grimoire; raw archive stays in the Personal Grimoire; OG RaBbLE-OS work kept as history; Incenergy and career material to their own homes; mine the raw transcripts for insights and decisions.
- **Done:** the manifest was only links, so Mark downloaded six zips; 218 chats, 4,738 messages, 34 Frames artifacts, 7 design chats, Claude's memory of Mark. Raw archive gitignored at `~/Personal-Grimoire/archive/claude-export-2026-11-17/` (with the generator scripts under `tools/`). Grimoire: `log/archive/chat-export-2026-11-17/` (68 RaBbLE chat digests, artifact inventory, 5 design docs, uncataloged-threads list, transcript-mining note); `RaBbLE-OS/historical/` Origins doc plus 17 project docs; six recovered docs placed in NeBuLA, Pocket (2), Mythos, Collective, EnGrAm; 16 recovered decisions in `log/DECISIONS.md`. Personal Grimoire: 5 new folios (pokedex, pokeball-build, bobs-burgers, consultancy, school and summer camp), runes on `job-search` and `incenergy`, intake in `babble/claude-export-2026-11/` (memory profile, chat digest, usage insights). Incenergy to `~/Incenergy/docs/` plus 2 artifacts and recovered STaT spec; career chats to Jobotron `Sessions/` plus 4 interview-prep docs in Seeker; PhysioAI spec to `~/GCS/docs/`.
- **Found:** 69 of 218 chats have empty bodies in the export (unrecoverable); 31 long chats have no summary; 35 of 95 Claude-authored docs were already in the Grimoire at 90-100% (the chats were the authoring surface); 8 RaBbLE threads had no Grimoire trace. gitleaks: 9 real hits (pasted credentials) in `conversations.json`, kept out of every repo; one false positive (blank `JWT_SECRET=`). Keyword matches mislead: "CoRPuS" matched "corpus", "Unix socket" matched unrelated plumbing.
- **Rulings (Mark):** framework stance is an intent (mainly agnostic, React not used yet, adoption deliberate), not a ban; PhysioAI is GCS prototype-level work; everything stored must be encrypted, and whether decryption is client or server side needs more work (S333 stands meanwhile); history folder names do not mention the tool.
- **Not done:** `[REVIEW]` flags in the new folios; `RaBbLE-World-Architecture.md` line 382 still says "No React, no frameworks" (Mark to say if it should be reworded); the multi-display and compositor rows need checking against S328; the 8 uncataloged threads are listed, not promoted; the personal `archive/`, `babble/` and Incenergy folders still say "claude-export"; the 69 empty chats cannot be mined.
- **Next:** `log/handoffs/HANDOFF-S348-Chat-Export-Integration.md`.

## 2026-11-17 · Session S347 (pocket-accounts-metering)

- **Repos:** sCoRE, World, Pocket, Grimoire (Collective pushed only). `new-horizons`; no deploys.
- **Asked:** push everything; v0.1.0 includes accounts; flasher gated behind login and pairs on flash; captures and conversations in the portal; a new-conversation gesture on the Pocket; fix dev and prod pages; account login top right and a guest prompt after 2 turns; per-account logging, metering and limits; guest Pockets removed; a flash spell with modes.
- **Done:** sCoRE keeps notes and conversations per member (`aa9215b`) and meters usage with per-account limits and a durable event log (`6a731fa`: migrations 0006, 0007; the beam accepts only device keys, entity keys and member/admin JWTs; `BEAM_ALLOW_GUEST_POCKETS` default off). World: Captures and Conversations tabs, account control, guest prompt, CDN pins to Aether/NeBuLA v0.1.0 (rc.1 NeBuLA left the face clipped off dev). Pocket: flasher behind member sign-in with mint-on-flash, Worker guest routes removed, long-press new conversation with a NEW CONVERSATION prompt and one ring lap. Grimoire: `flash-pocket.sh` modes keep (default), account (any member), guest, none. Flashed Mark's 1.75b twice (keep mode, hash verified). Deployed: sCoRE via `release/0.1.0` (`739ec37`), the Pocket Worker (version 766232c3), and published Pocket firmware v0.1.1 to the private R2 bucket (four builds).
- **Found:** live `pocket.joinrabble.world` still needs only the early-access code (Worker not deployed). Mark's 1.75b reported no key after the keep flash (Wi-Fi kept); re-mint is the expected path. The device sees HTTP 403 for a refused key, so the close reason is not readable by firmware.
- **Rulings (Mark):** Pockets belong to real accounts; guest Pockets are disposable test fixtures he makes; the Architect key is unlimited but metered; v0.1.0 includes accounts.
- **Not done:** World prod deploy (Genesis PR), re-minting the 1.75b and `revoke_guests.py` (Mark's terminal), a Neon check of migrations 0006/0007 (the agent was denied direct database access), Genesis merge prep, real-service verification of everything that was mocked, hardware check of the animation, dad's invite, flash and pair via the site.
- **Next:** `log/handoffs/HANDOFF-S347-Pocket-Accounts-Metering.md`.

## 2026-11-17 · Session S346 (score-accounts-live)

- **Repos:** sCoRE, World, Pocket, Grimoire, Collective, OS (READMEs). `new-horizons`; sCoRE `release/0.1.0` deployed.
- **Asked:** where the account build and v0.1.0 stand; plain READMEs; get Mark's accounts working live; email providers; the Architect and non-human accounts; a secrets plan off Proton; one portal with one login; Pocket pairing.
- **Done:** AC2 fixed and reviewed twice (NiBbLE, then /code-review), 579 tests / py3.12 383 / Neon clean. Invite-gated signup; `RaBbLE-Architect` (local tool, hidden password, reserved names, no email reset for admins); non-human `entity` accounts; `revoke_guests.py`; ResendMailer; device keys (`/api/v1/devices`, beam and API-key auth); Pocket `pair()` module and plan. World: ONE portal at `/world/account` (Home, Pockets, admin-only Invites tab; the Architect page retired). Plain READMEs on all 7 release branches. Deployed: `release/0.1.0` 7f6dbbe, Neon migrations 0001-0005, World 271d93c on dev.joinrabble.world; the Architect exists on prod. Sub-agents (sonnet) built Resend, the portal, devices API, Pocket plan, My Pockets and the tab merge, each verified by hand.
- **Found:** sCoRE migrates on the first real request, not at boot. `RABBLE_ADMIN_KEY` is set on Render. `RABBLE_ROOT` in Mark's shell points at ~/RaBbLE-OS. Release and new-horizons carried the same sCoRE work under different commits (merged `-X theirs`). Render env changes are blocked for the session by the permission classifier: Mark runs them via `spells/score-cutover.sh`.
- **Kept on purpose (Mark):** `BEAM_DEVICE_TOKEN` (the shared master Pocket key) and guest minting stay until every Pocket is paired.
- **Not done:** Resend account/DNS/env (Mark); flasher sign-in tab (needs the uncommitted `portal.js`); firmware "key not accepted" state; device-code pairing; `revoke_guests.py` run (Mark); remove `RABBLE_ADMIN_KEY`; Genesis merge prep (`genesis.yml`, VERSION files, PR checks, tags); R1-R7 roadmap (second factor, secrets map/vault, scoped permissions).
- **Next:** `log/handoffs/HANDOFF-S346-Accounts-Live.md`.

## 2026-11-16 · Session S345 (score-ac2-fixes-pending)

- **Repos:** sCoRE, Grimoire. `new-horizons`, nothing pushed, AC2 uncommitted in sCoRE. (S344 was claimed by a concurrent session.)
- **Asked:** start AC2 and the Neon cleanup; what Argon2id is; AC2 without Resend first.
- **Done:** Neon production schema cleaned with Mark's approval (2 users, 0 invites, guest counters reset, verified, no leftover test schemas). AC2 email + username + password built by CoBbLE (Argon2id, hashed single-use tokens, refresh rotation, cap, console mailer): suite 493 passed / 39 skipped, py3.12 and Neon Postgres pass, SQLite smoke passes. Stale migration-count test fixed.
- **Found:** NiBbLE review: no auth bypass, deploy held on 6 mediums (refresh race, JWT not revoked on reuse/logout, restore-merge orphans, sync DB call in async path, console mailer as silent default leaking reset links, signup email enumeration). CoBbLE hit a session rate limit before applying fixes.
- **Not done:** the fixes, re-review, AC2 commit, AC1+AC2 release and cutover, Resend, Google OAuth, Pocket pairing ruling. Mark's Pocket token predates the DB and will be rejected until he has a real account.
- **Next:** `log/handoffs/HANDOFF-S345-AC2-Built-Fixes-Pending.md`.

## 2026-11-16 · Session S343 (neon-ac1-accounts)

- **Repos:** sCoRE, Grimoire. `new-horizons`, nothing pushed. (S342 was claimed by a concurrent session.)
- **Asked:** set up Neon for accounts (email + username + password, Google sign-in, recovery), what services beyond Postgres, which email service, native vs Google for Mark's own account, authorize the Neon CLI and MCP, a native `/mcp` in the RaBbLE UI, read the R2 snapshot.
- **Done:** Neon project live under the RaBbLE-Dev GitHub (AWS Ohio, same region as Render, found via the Render API); only Postgres enabled; CLI authorized, Neon MCP connected; `neon init` + `neon deploy` in sCoRE. **AC1 store built** (CoBbLE), reviewed twice (NiBbLE found 2 high bugs: R2 usage upsert ambiguous on Postgres, reads left transactions open; plus retried writes, first-boot race, URL leak; all fixed) and run on real Neon incl. pooled URL and 3-process first boot (CrumBbLE); committed sCoRE `a670e6d`. `DATABASE_URL` staged on Render, not live. R2 snapshot read: 2 Pocket guests, no real accounts; Mark ruled Neon is a fresh DB and real sign-ups open. The 2 guests + counters imported into Neon. Email options researched (Resend recommended). `/mcp` wrap and device-pairing flow scoped.
- **Found:** agent test runs wrote junk into the Neon production schema (21 users instead of 2); cleanup denied by the permission classifier, logged as a blocker. The earlier `neon.com` skill fetch confirmed the plugin already bundles skills + MCP. RaBbLE UI cannot run Claude Code's `/mcp` auth.
- **Not done:** Neon junk cleanup, AC1 release/deploy, Resend account + DNS, AC2 sign-in, Google OAuth client, device-to-account pairing, encrypted R2 sandboxes, the `/mcp` build.
- **Next:** `log/handoffs/HANDOFF-S343-Neon-AC1-Accounts-Next.md`; `/mcp` scope in `log/plans/RaBbLE-TUI-MCP-Scope.md` (parallel session).

## 2026-11-15 · Session S341 (pocket-guest-tapwake-about)

- **Repos:** Pocket, sCoRE, Grimoire. `new-horizons`, nothing pushed.
- **Asked:** why dad's guest key hit a limit, the handoff (About page), double tap to wake plus a toggle, automatic guest key on flash, translate, R2 transcripts, wrangler deploy.
- **Done:** guest cause found in Render logs (per-minute Groq token window, 64% vs 50% cutoff) and fixed with `GUEST_GROQ_MINUTE_CUTOFF` 0.9 (not deployed); Double tap to wake setting + Orbit toggle; About page (CoBbLE, both boards build, no screenshot); flasher auto-issues a guest key after flash, Worker and page deployed. Crew: CoBbLE x1.
- **Found:** double tap cannot wake on battery (touch chip deep sleep, B-32); beam turns never recorded as transcripts (B-33); R2 snapshots healthy (B-31 ready to clear); Translate is its own mode, language only by serial.
- **Not done:** sCoRE deploy (B-34), tap-wake on battery, language picker, new firmware build to the flasher.
- **Next:** `log/handoffs/HANDOFF-S341-Pocket-Guest-TapWake-About.md`.

## 2026-11-15 · Session S340 (rabble-tui-parity)

- **Repos:** sCoRE (`55fe358`, TUI only), Grimoire. `new-horizons`, nothing pushed.
- **Asked:** `/open`, RaBbLE thinking words and thought display, animated pondering, Claude Code parity audit, Hermes investigation, crew QoL.
- **Done:** `/open` + `/close`; thinking words/spinner/shimmer; `∴ thinking` blocks; TodoWrite checklist; message queue; `!cmd`; unfocused notifications; `/crew` roster + stop. 206 lib tests (2 pre-existing flaky). Gap list and Hermes summary in `log/plans/RaBbLE-TUI-Harness-Parity-Plan.md`. Crew: GoBbLE x1 (Hermes scout, MIT).
- **Not done:** `/rewind` (engine work), remote control beyond ssh forwarding, team-management design (needs brainstorm), Hermes feature adoption, the rest of the CC gap list.
- **Next:** `log/handoffs/HANDOFF-S340-RaBbLE-TUI-Parity.md`.

## 2026-11-15 · Session S339 (pocket-v011-score-persistence)

- **Repos:** sCoRE (`new-horizons` `92f7031`, `release/0.1.0` `06e0294` + `63a2811`), Pocket (`8d50099`, `6f02dfc`, `90e07c5`), Grimoire (`f2157e8` + close-out). All pushed. Crew: CoBbLE x5 builders, NiBbLE x4 reviews, CrumBbLE x4 runs, Archivist x1.
- **Asked:** finish sCoRE persistence (fix pass 3), document it for agents, durable transcripts in R2 with few requests, deploy sCoRE and the Pocket page, firmware flashable with a guest key and no manual token, layout without blank space.
- **Done:** snapshot fencing + fallback hold + tiered retention; `updated_at` newer-wins merge (migration 0003); durable batched R2 transcripts (<= 60 PUTs/h); shutdown always snapshots; real-R2 smoke test (create-only + If-Match fences proven); sCoRE live on Render as `0.1.1-dev` (first deploy crashed on Python 3.12 annotations, fixed, memory saved); Pocket firmware `0.1.1-dev` built, staged, uploaded (version.txt is the source); Worker + page deployed with new layout and sCoRE invite/key fields hidden; persistence doc `RaBbLE-sCoRE-Persistence.md`; relocation verified (37/37 host tests). Suite 452 passed, 15 skipped.
- **Not done:** flash test on the board (Mark), email routing (Worker deployed without `send_email`), first R2 snapshot not yet seen, `R2_ALLOW_FRESH_START` still set on Render (B-31), TTS ruling, About page on the device, persistence doc refresh. Mark pasted the R2 keys into chat: rolled, local transcript scrubbed (cannot unsend).
- **Next:** `log/handoffs/HANDOFF-S339-Pocket-Settings-About-Page.md` (About item in More, plus Mark's open actions).

## 2026-11-15 · Session S338 (os-slow-pc-power)

- **Repos:** RaBbLE-OS (`new-horizons`, committed, not applied). No organs used.
- **Asked:** PC running slowly, investigate.
- **Found:** CPU pinned ~600 MHz on AC (asusd platform_profile `quiet`, EPP `power`) while load was 12; RAM, swap, IO, thermals all fine. Unplug/replug restored Balanced (~2 GHz avg). Trigger not established: no AC udev event logged, so likely a Fn/waybar switch to Quiet · Low Power, which is a legal AC mode (`power-profile.sh`). Dropped the idea of a watchdog, it would fight that choice. Balanced AC PL1 was 18 W, a throttle for builds.
- **Done:** mako was crash-looping (1.11 rejects `icon-theme`), now `icon-path=/usr/share/icons/Papirus-Dark`, deployed via dotctl. AC PL1/PL2/PL3 raised 18/35/35 to 28/40/40 W in `asus_proart_p16.yml`.
- **Not done:** `layerctl apply hardware` (sudo, Mark runs it), then verify `ppt_pl1_spl` reads 28 and watch fan noise and temps. Optional: waybar warning when on AC in Low Power. Mako icon rendering unverified.
- **Next:** as above. LATEST left to S339 (concurrent session), end-session.sh not run.

## 2026-11-13 · Session S337 (claude-history-harvest)

- **Repos:** Grimoire (this entry + 3 spells), Jobotron3000 (`5770348` on `new-horizons`, unpushed), `~/.claude/settings.json`. Sonnet 5.5, solo, no organs.
- **Asked:** what happens to old Claude transcripts, what was lost, how to keep dev history and make it Mark's own.
- **Found:** Claude Code deletes transcripts older than `cleanupPeriodDays` (unset, default believed 30 days; not verified against docs). Oldest surviving transcript was 2026-10-14; 11 project folders already held only `memory/`. Memory is not wiped. No btrfs/snapper/borg copy exists, so earlier transcripts are unrecoverable (sudo `btrfs subvolume list` not run). Pricing history: `token-viz.json` covers 2026-06-02 to 06-30 only, builder never scheduled; Jul 1 to Oct 13 is a gap. The sCoRE waybar popup is a 5h/7d quota view by design (`score-usage-detail.py`).
- **Changed:** `cleanupPeriodDays` = 36500 (backup `settings.json.bak-s336`). New spells `harvest-claude.sh` (rsync archive to `~/claude-archive`, no delete, daily user timer enabled), `digest-claude.py` (508 sessions, tokens de-duplicated by message id, subagents folded in, June seeded from token-viz), `sync-insights.sh` (project memory + sessions into `<project>/insights/`). Jobotron3000 `insights/` committed (37 memory, 48 sessions); GCS and Incenergy `insights/` written, uncommitted (dirty trees, no remote). gitleaks clean on all three.
- **Not fixed:** `score-pricing.json` lacks opus-5-5, sonnet-5, sonnet-5-5, haiku-5-5, fable-5-2, so recent dollar figures use the Sonnet default and are unreliable (digest keeps raw tokens to reprice). Popup not repointed at the digest. EnGrAm has no store yet; the archive and digest are its interim raw layer, its schema is Mark's call.
- **Also:** leak check clean (no Jobotron or other-project content in Collective memory, repo, Grimoire; only plumbing/log name references). Old RaBbLE-project memories reviewed: 4 promoted to Collective memory (no Co-Authored-By, uv venv, coach mode, World canvas perf), rest superseded. Pano_Workshop `insights/` synced (unversioned).
- **Left open:** Mark ingests claude.ai export himself; GCS and Incenergy `insights/` stay on disk for their own trees. Optional: add `sync-insights.sh` to the timer, point project `AGENT.md` files at `insights/`, refresh Jobotron's stale `user_profile` (edit in `~/.claude`, sync overwrites the mirror), park/archive the job-search side of Jobotron, commit GCS/Incenergy `insights/`. Dropbox memory (3 files) and 6 folders with no project dir remain only in `~/claude-archive`.

## 2026-11-13 · Session S336 (os-layerctl-rework)

- **Repos:** RaBbLE-OS (`ab9bdd7` on `new-horizons`, unpushed), Grimoire (this entry). Sonnet 5.5, solo, no organs.
- **Asked:** S335's `apply vscode` handoff failed (command was invented); make layerctl flexible, obvious, run from any dir, detect system and version.
- **Found:** `layerctl` was already symlinked in `~/.local/bin`; the typed `RaBbLE-OS-layerctl.sh` is not on PATH, and `vscode` is an Ansible tag inside `apps`, not a layer. Help text referenced a nonexistent `layer-ctl.sh`. `--packages/--config` built `--tags layer,packages`, which Ansible ORs (ran every packages task in the playbook).
- **Changed (RaBbLE-OS):** layers moved to `ansible/layers.conf` (add a section, no script edit); targets resolve layer, alias, or any Ansible tag (`layerctl vscode` = `--tags vscode`); bare-name apply, multi-target, verb synonyms, did-you-mean; `ANSIBLE_CONFIG` + cd so it runs from any directory; `info`/`list`/`link`/`completion` commands, DMI hardware + os-release + repo detection with preflight warnings; `--packages/--config` now `--skip-tags` the opposite kind (narrowing, not strict AND: untagged-kind tasks still run).
- **Verified:** from `/tmp` with a stub ansible-playbook (flags, cwd, cfg), `--list-tasks` for `--tags vscode` and base packages/config. No real apply (needs sudo).
- **Left open:** Mark runs `layerctl vscode` (sudo) and restarts VSCodium. Strict packages/config split would need `<layer>-packages`/`-config` tags (his call). Tab completion: `source <(layerctl completion zsh)` in `.zshrc`.

## 2026-11-13 · Session S335 (os-portal-vscodium-niri-focus)

- **Repos:** RaBbLE-OS (`a80a068` on `new-horizons`, unpushed), Grimoire (this entry). Sonnet 5.5 (started Opus 5.5), solo, no organs.
- **Asked:** VSCodium Open Folder dialog never appears under niri; VSCodium "corrupt"; niri refocus/window movement from waybar events.
- **Found:** `xdg-desktop-portal-gnome` starts settings-only under niri ("Non-compatible display server"), so niri's default portal map has no FileChooser; journal shows `No such interface ...FileChooser`. VSCodium corrupt banner: `codium` rpm is 1.143 but `product.json` is the stale 1.135 file, upgrade left the real one as `product.json.rpmnew`, 8 checksums mismatch. The `apps` role (`vscode.yml`) already adopts the `.rpmnew` and recomputes checksums.
- **Changed (RaBbLE-OS):** new `config/xdg-desktop-portal/niri-portals.conf` (FileChooser/AppChooser/Print to gtk) as a dotctl bundle, deployed, portal restarted; niri `focus-follows-mouse max-scroll-amount="0%"`; float rules for `rabble-popup` and `org.pulseaudio.pavucontrol`. Config validated, deployed.
- **Not verified:** dialog in VSCodium; whether the popup/hover changes stop the window movement (Mark's trigger unknown).
- **Left open:** Mark runs `RaBbLE-OS-layerctl.sh apply vscode` (sudo; argument unchecked) and restarts VSCodium; report the focus trigger if movement persists.

## 2026-11-13 · Session S334 (score-cf-pocket-flasher-live)

- **Repos:** Pocket (12c47fa, bc97532, e1fa7f4, 8bd5e3c + FIRMWARE-binding note), sCoRE (`release/0.1.0` c41f1b4), Chrysalis (472d4d9 on main), Grimoire (this entry, DECISIONS S334, S333 handoff status). All seven S333 repos pushed. RaBbLE-OS `rabble-eyes` built by one sub-agent (separate commits). Opus 5.5 lead.
- **Asked:** pick up HANDOFF-S333; flasher page without page scroll; access codes; WAF; desktop capture for agents.
- **Live now:** dev cutover (static `rabble-world-dev`, `rabble-dev` deleted, proxy cron */14); Pocket flasher at `pocket.joinrabble.world` (private R2 bucket, 17 objects, gate verified 401/200, v0.1.0 both boards); sCoRE guest isolation on Render (`/docs` 404); security headers on all seven sites; WAF `block-scanners` + `api-firmware-rate` (Mark, verified 403 / 429).
- **Rulings (Mark):** one shared early-access code (format `RaBbLE-Pocket_Early_Access_XXXXX`); RaBbLE gets desktop eyes, refusing password managers, private browsing and banking. DECISIONS.md S334.
- **Changed:** companion desktop layout is a one-screen grid (board+entity | install over log | setup; portrait two columns), Playwright-verified live at 1440x820 and 1920x960; Chrysalis `.assetsignore` (it served `wrangler.jsonc`).
- **Found:** wrangler prompts in scripts (bucket create offered to edit `wrangler.jsonc`); classifier blocked the scripted deploys but allowed direct `wrangler deploy` once Mark asked; wrangler's OAuth token cannot touch rulesets; niri `screenshot-window --id` captures off-screen windows but always writes the clipboard; niri lacks ext-image-copy-capture (so `grim -T` fails), Hyprland 0.57 has it.
- **Flashed:** Mark flashed his 1.75-B through the live `pocket.joinrabble.world` page with the access code: first real end-to-end use of the flasher.
- **Eyes:** `rabble-eyes` (CoBbLE, RaBbLE-OS 12867d8) then lead fixes: niri column visibility inferred, `--fresh` re-applies maximized-to-edges (first live run dropped it on Dolphin, restored); live-verified on off-screen windows, focus and clipboard untouched. Hyprland backend unverified.
- **Eyes map:** `rabble-eyes map` gives outputs -> workspaces -> columns/rows with sizes and on-screen state, so agents reason about placement (RaBbLE-OS 09bb279). Clipboard net-unchanged for text. Untested items tabled in `RaBbLE-OS/RaBbLE-OS-Eyes.md` "Still to test" (Hyprland backend and toplevel ids, live denied window, rich clipboard, multi-monitor, dotctl deploy).
- **Next (Mark):** Neon project, then scope accounts and data uploads through sCoRE (HANDOFF-S333 step 5 on). Then share tokens + mark.mcconachie.world, Pocket public prep.

## 2026-11-13 · Session S333 (score-accounts-r2-hardening)

- **Repos:** sCoRE (5c00efa, 65855ad), World (1c50f20, 803aeba), ScRiBbLE (51b6955), Pocket (233183b), Xperimental (c892f14), Chrysalis (d651d23 on main), Grimoire (a998d82..ef081ca, c6eaf82, this entry). All unpushed, nothing deployed. Opus 5.5, solo.
- **Asked:** R2 setup, accounts wired + Mark's account, Pocket flasher v0.1.0, Pocket public prep, mark.mcconachie.world as a sCoRE client.
- **Rulings (Mark):** Neon Postgres for accounts; all user data in R2, encrypted, account scoped; client-sealed transcripts, recovery key + passkey, share = published copy, per-user + per-item keys; S3 API or plain SQL only (portability); firmware via sCoRE on S3 (Worker binding temporary); never a bill, deny service when hammered; dev = static like World; cron */14; harden the public surface. Recorded in DECISIONS.md, Storage-Gate plan (N1-N10), EP2 encryption spec §0.
- **Changed:** sCoRE guests 403 on sessions/workflows (shared "guest" id leaked sessions), API map off, session id validated; security `_headers` on six static sites, CSP verified in Playwright (inline scripts moved to files); dev router retired in config (`wrangler.dev.jsonc`), cutover script for Mark.
- **Found:** about half of traffic is vulnerability scanners; Chrysalis serves its `wrangler.jsonc`; R2 has no spend cap and spend limits cannot select R2 (protection is private bucket + gate + Workers Free + WAF).
- **Left open:** see `log/handoffs/HANDOFF-S333-Accounts-R2-Flasher.md` (cutover, flasher deploy, push + release cherry-pick, WAF, Neon store, share tokens, Pocket licence/README prep).

## 2026-11-13 · Session S332 (os-waybar-gpu-idle-bench)

- **Repos:** RaBbLE-OS (5 commits on `new-horizons`, unpushed), Collective (state block), Grimoire (this entry). Sonnet 5.5, solo, no organs.
- **Asked:** pick up S331; waybar GPU glyphs; idle power benchmark; compositor questions.
- **Verified:** after Mark's re-login the dGPU sits `suspended`/D3cold, no `/dev/nvidia*` holder, `machine.kdl` carries the AMD pin + ignore of the NVIDIA node. The brief "on" blips were my own `lspci`, a config-space read wakes a D3cold card; sysfs reads do not. Greeter failure and bar-height recenter still uninvestigated.
- **Changed (RaBbLE-OS):** Hyprland `aq-devices` skips an idle non-panel GPU; polkit agent drop-in keeps Qt off the NVIDIA node; waybar GPU module coloured by power state (green active, yellow suspended, grey D3cold) on glyph and text, iGPU glyph restored, dGPU card 240% with `line_height=0.6` (bigger font alone stretched the bar); poll 5 s. New `bench/idle.py` (battery/APU W, wakeups, RSS, dGPU state, A/B compare), `bench/dgpu-watch.sh` (logs wakes + holders), niri vs Hyprland A/B procedure in `bench/README.md`.
- **Found:** waybar ~15% of one core: infinite CSS pulses/blinks and three 5 Hz glyph streams (part of it was this very session busy). Not yet changed. SwayFX is not in the Fedora repos (sway 1.11 MIT is).
- **Rulings (Mark):** copyleft is fine as stock Fedora packages run separately (niri, labwc, some contained GNOME); niri may replace Hyprland after benchmarks; Quickshell makes the WM matter less. Memory saved.
- **Left open:** run the A/B (`niri-a`/`hypr-a`, then swapped); waybar animation/interval trims measured with `idle.py`; `dgpu-watch.sh` to catch the waker (root daemons need sudo); choice of familiar-floating WM (Wayfire MIT / labwc GPL-2, untested); greeter failure; bar-height recenter; TTY polish; `rabble-offload` slice unbuilt.

## 2026-11-13 · Session S331 (os-niri-dgpu-glyphs-idle)

- **Repos:** RaBbLE-OS (1 commit `f88fd02` on `new-horizons`, unpushed), Collective (state block), Grimoire (this entry). Sonnet 5.5, solo, no organs. Mark authorised the live bar restart.
- **Asked:** niri back after a failed greeter launch (started from TTY); waybar icons broken; dGPU should be off when idle; park/relog idea.
- **Found:** AMD pin works (desktop "night and day"); dGPU still `active` at 3 W. Greeter niri (session 16, VT4) stayed paused and held `/dev/nvidia0`; its hypridle suspended the machine at 15 min (09:19:45, exactly 15 min after the VT switch) and its lock hit the wrong session. Waybar icons were Nerd Font MDI codepoints with no Nerd Font installed.
- **Changed (RaBbLE-OS):** `rabble-gpu` writes `ignore-drm-device` for an idle non-panel GPU (skipped if it has a connected output); `idle.conf` suspend only from the Active session; waybar GPU/power icons on Font Awesome, iGPU = monitor + chip Pango overlay; `cascadia-code-nf-fonts` added to `desktop/fonts` (installed by Mark, MDI card glyph confirmed present).
- **Mistakes:** told Mark to kill the live Waybar (989957) before checking which session it belonged to; corrected before he acted. First font edit hit the manifest only; fonts install from `roles/desktop/fonts/vars`, layer is `desktop`, not `fonts`. Added an unrequested co-author trailer, amended out.
- **Left open:** after re-login verify dGPU `runtime_status` reaches `suspended` and `fuser -v /dev/nvidia*` is empty (if not, ignore the card node too); `bench/bench.py after-amd-render 12`; why the greeter launch failed (no evidence captured); waybar bar-height change recenters windows (option: pin height / strut); TTY polish (kmscon, console font) discussed, not built. Park-and-resume only if the dGPU cannot suspend under niri/Hyprland (Mark's ruling).

## 2026-11-13 · Session S330 (os-niri-fluid-gpu)

- **Repos:** RaBbLE-OS (3 commits on `new-horizons`, unpushed), Grimoire (this entry, DECISIONS S330). Sonnet 5.5, solo, no organs. Mark authorised live measurement.
- **Asked:** niri lock setup? workspace switching laggy, gestures stutter; wanted instant, 1:1, fast on minimal battery, silent.
- **Found:** niri had no idle lock (only `Mod+Escape` hyprlock). Animations were Hyprland's 500 ms curves ported as-is; fixed-duration curves ignore gesture release velocity. Trackpad differed because Hyprland's top-level `sensitivity 0.2` + adaptive also applies to touchpads; niri's touchpad block ran at speed 0. **Root cause of the stutter/heat:** niri's render node was `renderD129` = the NVIDIA RTX 4060, not the AMD iGPU driving the panel. dGPU awake ~13 W, battery ~30 W, niri RSS 2.4 GB, ~10 dropped frames per overview animation, iGPU only ~5% busy. Hyprland avoided it via `AQ_DRM_DEVICES` in hypr-machine.lua; niri had no equivalent. My earlier GPU-clock-ramp theory was wrong.
- **Changed (RaBbLE-OS):** new `config/rabble-shell/` bundle: `rabble-lock`, `rabble-dpms`, `rabble-idle` + `idle.conf` (shared hypridle chain, no hyprctl), `rabble-gpu` (render on the GPU driving the panel; no-op on single GPU). `config/systemd-user/niri.service.d` runs `rabble-gpu write-niri` before niri (generates `machine.kdl`, included optionally). Hyprland rewired to the same lock/idle/gpu scripts. niri: spring animations, shorter open/close, touchpad matched to Hyprland, blur and shadows off, VRR dropped on eDP-1. Ansible: niri layer installs hypridle/hyprlock, remove keeps them; stale hypridle.conf entry gone. `bench/` (frametap + bench.py). waybar `custom/gpu` (iGPU %, dGPU %/W, never wakes the dGPU).
- **Rulings (Mark):** GPU choice and power/capability gating belong to the OS, not a WM. Desktop renders on the iGPU; dGPU is a per-app offload target, gated by power and capability. eGPU is hot-pluggable compute, dGPU is not. Shell pieces live in `config/rabble-shell/`. Brightness stays high; measure it in a battery bench later.
- **Baseline saved:** `/tmp/rabble-bench/before-nvidia-render.json` (overview 9.9 dropped frames/trial, max gap 53 ms; workspace switch 3.5 / 39 ms). Not yet re-run after the pin.
- **Mistake:** my first niri animation edit left a broken block (caught by `niri validate`). First frametap logger forced constant repaints and hid the effect; fixed with signal start/stop.
- **Left open:** Mark re-logs in to niri to activate the pin, then `python3 bench/bench.py after-amd-render 12`; confirm dGPU goes `suspended`. `layerctl apply niri` (sudo) installs hypridle/hyprlock for niri; `layerctl apply hardware` refreshes the deployed Hyprland machine.lua (optional, same AMD-first result). `rabble-offload` slice (per-app dGPU) unbuilt. Quickshell not installed, so unmeasured. Old `~/.config/hypr/hypridle.conf` still deployed, unused. Hyprland rewire untested (not running).

## 2026-11-12 · Session S329 (os-niri-usability)

- **Repos:** RaBbLE-OS (niri + waybar configs, deployed via dotctl), Grimoire (plan + index + this entry). Sonnet 5.5, solo, no organs. Mark authorised live poking mid-session.
- **Asked:** how to use niri (no waybar, no outlines, windows maximised, no wallpaper, cursor wrong, J/K dead, desktops odd).
- **Found:** `spawn-at-startup` does not expand `~`: swaybg and waybar got literal `~/.config/...` paths (blank wallpaper, waybar exited). Bibata cursor not installed on this machine, niri fell back to a built-in bitmap. `Mod+J/K` are column-stack moves, so they do nothing with one window per column. `Mod+F` was fullscreen (Hyprland habit). My own `always-center-single-column` made kitty open centred (removed). Docs moved to `niri-wm.github.io`. Live reload ordered named workspaces in reverse; fixed live with `move-workspace-to-index`.
- **Changed (RaBbLE-OS):** niri config: `$HOME` via `sh -c` for swaybg/waybar, Adwaita cursor 24, `Mod+F` maximize-column / `Mod+M` maximize-to-edges / `Mod+Shift+F` fullscreen, `Mod+J/K` focus-window-or-workspace, tab-indicator, hotkey-overlay titles, default workspaces `RaBbLE`/`personal`/`work`/`scratch`. Waybar niri variant: workspace module `{index} {name}`, empty workspaces collapsed.
- **Rulings (Mark):** Mark's defaults live in the repo (git, dotctl from Collective root); settings are edited locally, changes journaled, a reminder days later asks whether to promote into RaBbLE-OS + Grimoire; reminder + logging first; shipped workspace groups RaBbLE/Personal/Work/Scratch (+Comms), personal names (Incenergy) are user config; groups to be inferred by sCoRE long-term; this loop is the first bLE slice; "RaBbLE" is always full case.
- **Wrote:** `log/plans/OS-Desktop-Settings-Journal-Plan.md` (indexed). Memory `feedback_rabbleos_dotctl_flow` extended with the settings model.
- **Mistake:** launched waybar by hand on Mark's live session before he lifted the rule (he later said poke freely).
- **Left open:** fresh-login check of autostart (swaybg/waybar/swayosd), named-workspace order at login, rdisplay vs Settings App pane stack (plan Q1), prefer-no-csd (titlebars) still Mark's call, Bibata install (manual per manifest), niri window-rule routing to workspaces untested.

## 2026-11-12 · Session S328 (os-hypr-stabilise-niri)

- **Repos:** RaBbLE-OS (5 commits on `new-horizons`), Grimoire (this entry, DECISIONS S328). Sonnet/Opus 5.5 lead; NiBbLE audit, three CoBbLE builders (waybar, niri, sddm). Unpushed.
- **Asked:** Hyprland update broke the wallpaper and the rotating borders; audit the Lua configs; multi-display still buggy.
- **Found:** wallpaper = package skew: the 2026-11-07 `dnf update` took hyprpaper 0.8.5 but skipped hyprgraphics 0.6.0 / hyprtoolkit 0.6.0-2 (libheif dep not yet resolvable), so hyprpaper corrupts the heap at launch. Borders = hyprconf2lua (S223) dropped every curve and animation. NiBbLE audit: 8 layer rules dead (`match:namespace X` written as the regex), SUPER+O used `hyprctl keyword` (dead under Lua), CTRL+Print pipe mangled; full table was `/tmp/rabble-crew/hypr-lua-audit.md`. Battery: dGPU sleeps fine; waybar glyph streams printed identical lines 5×/s, each a repaint (~30% → ~18% iGPU idle after dedupe). `dnf update` failures were a Securly network filter blocking `mirror.csclub.uwaterloo.ca`, not the system.
- **Built:** hypr fixes (deployed live), Hyprland pin (26 pkgs, 0.57.2, written to `/etc/dnf/versionlock.toml` by the desktop/hyprland role), glyph dedupe, niri trial (config validates on 26.04; dotctl bundle; opt-in `layerctl apply niri`), SDDM session picker (`SessionPicker.qml`, tested in greeter test mode with a fake model only).
- **Rulings:** see `log/DECISIONS.md` S328 (niri trial, pin, Quickshell lock, border optional, agent hooks compositor-agnostic).
- **Lesson:** builders must not measure on Mark's live desktop: waybar reloads and simulated keypresses made his bar die mid-session. Use a VM or nested session.
- **Left open:** Mark applies on an unfiltered network (`dnf clean metadata`, `layerctl apply desktop --packages`, `apply niri`, `apply boot --config`, dotctl `niri` + `waybar`), then CrumBbLE/NiBbLE verify the real greeter + niri session. Not yet: hypr leftovers (stale `conf.d/`, SUPER+L double bind, mako config line 33, `HYPRLAND_NO_HARDWARE_CURSORS` dead in 0.57, legacy dispatch in `upstudio3-launch.sh`/`audio-popup.sh`); multi-display static findings (ws 12-20 not re-homed on replug, drift intent keyed by port, daemon logs to nowhere) need a live repro with the external plugged in; Quickshell lock; agent-hooks plan doc.

## 2026-11-11 · Session S327 (score-storage-gate-plan)

- **Repos:** Grimoire only (plan doc). Opus 5.5, no organs. Nothing built, no pushes.
- **Asked:** what R2 is, the free tier, the latest pricing, how hard leaving R2 would be, and whether RaBbLE can refuse service before anything is billable.
- **Found:** R2 pricing is unchanged (page updated 2026-10-30): 10 GB, 1M Class A, 10M Class B, egress free, failed-auth requests not billed. R2 has no hard cap (budget alerts are email only). WAF Free gives 1 rate-limit rule (per IP, 10 s). The CDN is actually on Cloudflare **Pages** (`publish-cdn.sh`), not R2. sCoRE `transcripts.py` already writes to R2 over the Cloudflare REST API. The Pocket companion reads firmware through a Workers binding. Memory `project_deployment_architecture` (R2 CDN bucket) is stale.
- **Rulings (Mark):** sCoRE is the main R2 user and proxies it properly; CDN covered mainly by cache, whole bundles, query strings ignored; rate limits so no one endpoint can hammer us.
- **Wrote:** `log/plans/sCoRE-Storage-Gate-Plan.md` (S3-API storage module, op ledger with 80% refusal, disk cache, per-principal + global token buckets, `r2-guard.sh` analytics backstop, $0.01 budget alert), indexed in `log/plans/CONTEXT.md`.
- **Next:** Mark answers Q1 (Pocket firmware behind sCoRE or its own Worker), Q2 (durable disk for the ledger, tied to Accounts A1 hosting), Q3 (refusal UX); then slice G1.

## 2026-11-11 · Session S326 (genesis-readmes-versioning-rulings)

- **Repos:** NeBuLA, World, sCoRE, ScRiBbLE, Pocket, Grimoire. Sonnet 5.5, no organs. Two other sessions were live; staged by explicit path.
- **Asked:** continue the Genesis release PRs; "Fable audit" (no such audit in progress found; Mark did not name which one). Checked tags: only Aether and NeBuLA are released and tagged on `main` (`v0.1.0` + `genesis`); World #3, sCoRE, ScRiBbLE, Pocket, Grimoire have open PRs, OS is a draft. No merges or pushes this session.
- **READMEs:** Mark read the Aether sample (served from `/tmp/readme-preview`; the first server was started from the wrong folder, fixed) and approved it. The other six rewritten in that shape (pitch, quickstart, links): NeBuLA, World, sCoRE, ScRiBbLE, Pocket (provenance kept verbatim), Grimoire. sCoRE quickstart run for real (`DEMO_MODE=true`, `messages` body). OS untouched. Committed on `new-horizons`, not pushed, not yet merged into `release/0.1.0`.
- **Rulings (Mark):** versions move at gates only; events are commits, no patch releases; Genesis is Echo 1 = `0.1.0`, Echo N = `0.N.0`, MAJOR 0 through Epoch 0; the release branch sets the number; builds tracking `new-horizons` stamp `-dev+sha` at build or run time (not built; next release or a commit on `new-horizons`). Written into `RaBbLE-Versioning.md` and its gist.
- **Next:** merge the README commits into each `release/0.1.0` and push; renumber "Echo 1" in Roadmap, Post-EP1-Roadmap, `current.epoch.yml:59` and the TaskViSoR manifest (Mark's call); World #3 squash (deploys prod, needs Mark's go), then sCoRE, ScRiBbLE, Pocket, Grimoire, Collective; implement the `-dev` stamp.

## 2026-11-11 · Session S325 (pocket-1-75c-web-companion)

- **Repos:** Pocket, Grimoire. Opus 5.5. A `rabble`/Sonnet session was live from 19:14 (README edits in several members, untouched here).
- **Asked:** Mark's dad has a Waveshare 1.75C on Windows; flash RaBbLE or a Foundling plug and play, with versions, device setup and his own sCoRE key. Mark ruled: web flasher first (Tauri later), both entities, Dad's own account key, companion in `companion-app/` with `web/` + `mobile/`, Aether + NeBuLA, simple and clean, early-access code. Firmware blobs in a private R2 bucket behind the companion Worker, not GitHub (public, ungated, no CORS); GitHub Releases may mirror public builds after B-27.
- **1.75C board** `firmware/boards/rabble_waveshare_175c/` (built blind): board table without RTC, the 1.75-B display engine compiled against Waveshare's `esp32_s3_touch_amoled_1_75c` 3.0.0 (Apache-2.0). Pins read off the 1.75C schematic (LCD reset 1, touch reset 2, MCLK 16). Product page says 32 MB, schematic shows a 16 MB part: image laid out for 16 MB. Root CMake keys sdkconfig/lock by board + entity; `ops/build-flash.sh -b`. Both entities build; 1.75-B unchanged, host suite 36/36, layer gate clean.
- **Web companion** `companion-app/web/` (pocket.joinrabble.world, not deployed): Worker gate (signed cookie, `/firmware/*` from R2, `/api/summon` invite proxy) + page (esptool-js 0.7.0 vendored). Install mode **Automatic** reads the board first: same partition table = firmware-only update (Wi-Fi, key, notes kept), no Pocket layout = fresh, other Pocket layout = stop and ask. Setup writes Wi-Fi + key over the console, dials once, shows Wi-Fi/sCoRE pills; "Copy report for Mark". `ops/release-firmware.py` stages 4 builds + sha256 manifest (`companion-app/web/firmware-manifest.json`) and uploads to local or remote R2.
- **Tested locally:** gate, firmware serving + checksums, summon proxy against live sCoRE, image-info on every image, desktop/phone renders, 12/12 setup-flow checks against a fake board, board detection against a real backup of Mark's 1.75-B (`~/RaBbLE-Cleanroom/pocket-backups/175b-before-S325-20261111-1955.bin`). **Not tested:** a real browser flash (Mark's step) and anything on a 1.75C.
- **Hardware + release:** Mark flashed his 1.75-B from the local page (RaBbLE, Foundling, RaBbLE; Automatic kept settings) and ruled the release is **v0.1.0**: Pocket `release/0.1.0` now includes this work (local merge, unpushed), images report `0.1.0`.
- **Next:** Mark deploys (R2 bucket, two secrets, `wrangler deploy`, `companion-app/web/CONTEXT.md`); creates Dad's sCoRE invite; Dad flashes Foundling first. Durable accounts still wait on Accounts A1. Plan: `log/plans/Pocket-Web-Flasher-Plan.md` §0. B-28 amended (board runs standard RaBbLE fw).

## 2026-11-11 · Session S324 (genesis-review-and-first-releases)

- **Repos:** Aether, NeBuLA (released), World, sCoRE, ScRiBbLE, Pocket, Collective, Grimoire. Opus 5.5. No other session live.
- **Work:** Genesis review and docs pass on all release branches. **Found and fixed a release blocker:** Aether and NeBuLA CI ran `wrangler deploy` on push to `main` and on `v*` tags from a clean checkout, which would have replaced each Worker's `dist/` and deleted every versioned CDN path (incl. the `rc` paths prod loaded); both workflows are now manual only. sCoRE `/health` reads `VERSION`. World loads NeBuLA from the CDN through `world/js/RaBbLE-nebula-loader.js` (vendored copy retired, failure banner); all pins `v0.1.0` (World, ScRiBbLE, Grimoire guides). World release checked locally against the CDN (face boots, NeBuLA `0.1.0`). Render switched to `release/0.1.0` (`render-ctl.sh branch` added); prod had been stuck on 2026-10-22 because the S-hardening startup guard refused DEMO_MODE on 0.0.0.0; `DEMO_MODE_PUBLIC=true` (Mark) + deploy: `score.joinrabble.world/health` = `0.1.0`, guest chat streams.
- **Released:** Aether and NeBuLA `0.1.0`, tagged `v0.1.0` + `genesis`. Mark ruled releases squash onto `main`: both mains rebuilt as stub history + one Genesis commit (Aether `4170cd1`, NeBuLA `9cd930c`, trees identical), force-pushed with lease, tags moved, `new-horizons` joined with `merge -s ours`; flow written into `RaBbLE-Versioning.md` section 3.
- **Docs voice:** Mark found the docs-pass READMEs AI-written and nonsensical. Ruled shape: pitch + runnable quickstart + links. Sample: Aether README (`1959b84`, on `new-horizons`, not pushed), awaiting his read.
- **Next:** Mark reads the Aether sample; then rewrite the other READMEs in that shape. Merge World PR #3 (squash; deploys prod; agent merge blocked by the classifier), then sCoRE (Render to `main`), ScRiBbLE, Pocket, Grimoire, Collective. Delete merged release branches (blocked for agents). Unpushed `new-horizons` commits remain in World, sCoRE, ScRiBbLE, Pocket, Collective, Grimoire, Aether. Detail: `log/handoffs/HANDOFF-S323-Genesis-Release.md`, S324 sections.

## 2026-11-11 · Session S323 (rulings-versioning-branches-entity)

- **Repos:** Grimoire (Versioning, gists, entity spec and Canon, accounts scope, DECISIONS, manifests, epoch file, AGENT), Collective (README, AGENT), OS (`ISSUES.md`). `new-horizons`, committed, not pushed. Fable 5.2. No other session live.
- **Work:** Mark asked what was left of the audit and context diet, for suggestions, and then ruled on them. Rulings recorded in `log/DECISIONS.md` (S323 table): semver for every member; `new-horizons` working, `main` stable with release tags, `release/X.Y.Z` branches between; the Genesis release (all current state to `main` under the Genesis tag); Pocket's occlusion is canonical (entity ruling 37, supersedes 23); emotion states are to exist and expression may be learned curves (ruling 38); accounts v1 sign-in is Google + username and/or email + username + password (A2); Pocket port waits for the reorg; OS compositor decision deferred with the Hyprland gripe logged.
- **Docs changed:** `RaBbLE-Versioning.md` rewritten (ladder smallest step first, semver rules, release flow, Genesis, release record; proposals marked PROPOSED); Versioning and Entity gists hand-synced; Canon sections 2, 6, 7, 8, 9 updated; `episode:` leftovers removed from the sCoRE and NeBuLA manifests; branch wording aligned in Grimoire `AGENT.md`, Collective `README.md` and the epoch file.
- **Found, not fixed:** member manifests still say `version: "v0.0.0.0"`; Aether and NeBuLA `package.json` say `0.0.0.0` while their CDN paths say `v0.0.0.1-rc.*`; OS `group_vars/all.yml` still has `rabble_epoch_name: "Episode 1 Preview"` and a five-slot version comment; `spells/seal-episode.sh` is a draft for the retired model; `origin/main` for World shows 2026-05-05 at last fetch, which does not match "prod deploys from main" (fetch and check). The rig's draw order has not been compared with Pocket's (Canon section 9, item 7).
- **Genesis (ruled at the end of the session):** start at `0.1.0`; Genesis is the origin, Echo 1 the first stable Echo. `log/handoffs/HANDOFF-S323-Genesis-Release.md` splits the release into phase 1 (local: release branches, version, build and test; handed to a Sonnet agent) and phase 2 (push, pull requests, tags, CDN, World last; needs Mark).
- **Genesis phase 1 and the start of phase 2 (same session):** a Sonnet agent cut `release/0.1.0` in all nine releasing members (stub `main`s joined with `-s ours` on Mark's ruling; version in the native manifest or a root `VERSION` file; Pocket built on ESP-IDF v6.0.1, host suite 36/36). OS boot name set to "Genesis". `log/plans/OS-Installer-Scope-Genesis-to-Echo1.md` written (Genesis = both install paths documented and tested, G1 to G5; Echo 1 = an actual installer, I1 to I8). NeBuLA and Aether builds now stamp version and commit, and NeBuLA reads its version from `package.json`. **Aether and NeBuLA `v0.1.0` deployed to the CDN and verified (200; older paths and the live site unaffected).** Release branches pushed; **pull requests into `main` opened in all nine members** (OS as draft) for the review and docs pass. Nothing merged or tagged.
- **Known failures left (not easy wins):** NeBuLA typecheck (about 1,680 strict errors, never passed); sCoRE Python header twin behind the Rust compact header; two Rust TUI gaze and timing tests. All predate the release work.
- **Next:** `log/handoffs/HANDOFF-S323-Genesis-Release.md`, "Next steps": review and docs pass per pull request; check World locally against the `v0.1.0` bundles; merge in order with Mark's go, tagging `v0.1.0` and `genesis`; fill `registry/releases/genesis.yml`; OS G1 to G5; then Echo 1.

## 2026-11-10 · Session S322 (collective-audit-context-diet)

- **Repos:** Grimoire (spells, INDEX, gists, plans, log), Collective (CONTEXT, README, REFERENCES, AGENT), sCoRE (one comment path in `orchestra/events.py`). `new-horizons`, not pushed. Fable 5.2. Two other sessions were open and idle; staged by explicit path.
- **Work:** Mark asked for a whole-Collective audit and fix aimed at drift, cohesion, token cost, the unified entity spec and the ambient companion. Built on S318 instead of repeating it. Plan and findings: `log/plans/Collective-Context-Diet-S322.md` (decisions M1-M7 at the top).
- **Context cost:** new `spells/rotate-session-log.sh` moved May to October out of this file into `log/archive/sessions/YYYY-MM.md` (824 KB to 53 KB; 361 entries before and after). `agent-register.sh status` now counts dead claims instead of listing them (session-start output 166 KB to 12.6 KB; `status --all`, `prune` added). `session-number.sh` reads the archive for its floor. `INDEX.md` 51.2 to 45.8 KB.
- **Drift:** doctor C4 was comparing against the first "Session N" in the log (S215); it now reads LATEST. Doctor C2 accepts folder hubs, so plans, handoffs, Crew and clean-room specs are indexed once (93 warnings to 15, all `HANDOFF-parked-*`). Three superseded plans moved to `log/plans/done/` with banners (Aether-Theming-Convergence, Pocket-Open-SDK-App-Separation, sCoRE-RaBbLE-UI); `log/plans/CONTEXT.md` rebuilt. Collective `CONTEXT.md` rewritten (was dated May), README branch/member/CDN tables and REFERENCES corrected.
- **Entity:** `log/plans/Unified-Entity/Unified-Entity-Canon.md`, a one-page digest of the rules in force in draft 10b with the superseded rulings and six open contradictions listed; `gist/RaBbLE-Entity-gist.md`. The spec itself was not edited.
- **Second half, on Mark's rulings (same session):** (1) **Episodes replaced.** `RaBbLE-Versioning.md` rewritten: tiers are Event, Release (per member), Echo, Evolution, Epoch; the planning unit is one **milestone** per member; coherence comes from contracts, breakable only at an Echo. `registry/epochs/current.epoch.yml` rewritten (141 to 66 lines): arc Genesis recorded as crossed 2026-11-09, `exit_evidence`, one milestone and status per member. `status.sh` and `end-session.sh` no longer read `episode_pending`; manifests use `release_track: lockstep` (was `episode`). `log/EP1-AIR-CHECKLIST.md` retired in place with a banner; `gist/RaBbLE-Episode1-gist.md` removed; Roadmap rewritten around milestones; "Pre-Episode-1" lines removed from six member `AGENT.md` and the `episode:` header from member `CONTEXT.md` files. sCoRE's chat persona now loads the Entity gist instead of the Episode gist. (2) **Gists** 20.1 to 16.1 KB (about 4,000 tokens) with the entity included. (3) **Agent memory index** 21.4 to 13 KB: 40 older memories moved to `archive/`, none deleted. (4) **Root path:** `setup.sh` and `RaBbLE-OS.ks` default to `~/RaBbLE-Collective` (audit H2, half). Not VM-tested. (5) **Entity rulings (Mark):** curious is a descriptor, not a state; calm is idle with no emotion layered on; four legal calm rests by portal flips and eye rotations, so rulings 4 and 22 agree. Canon page and gist corrected. (6) **New scope:** `log/plans/Accounts-Formalization-Scope.md` (what sCoRE already has, gaps G1-G8, slices AC1-AC7, decisions A1-A7). (7) **Depth over surface:** section 8 of the Context-Diet plan: stance per member, an OS Ansible repair order, and a proposal to close the Pocket clean room and defer the public split.
- **Later rulings (Mark, same session):** accounts are open sign-up capped at 100; store direction is SQLite locally and Postgres when hosted, kept movable (Render now, likely AWS later), design in `log/plans/Accounts-Formalization-Scope.md` section 5.1; sign-in direction is Google, Apple or user + password (recommended: Google and email + password first, no phone); ship bar: only ship working MVPs that feel semi-ready and polished (the per-member freeze table is not ruled); the 15 parked placeholders archived to `log/archive/handoffs-parked/` (doctor: no drift).
- **Not done / watch:** member CONTEXT rewrites, the Protocols split, the short blockers listing (plan section 5) and the ambient slice (section 6) are not implemented. `agent-register.sh prune` not run. `mine.sh` cannot see files written from inside a Python heredoc (it listed this session's `git mv` targets as another session's).
- **Next:** Mark rules A1-A3 (accounts) and M8 (depth stance); then AC1, the entity spec split (E2-E3), the first ambient slice (A6, A1, A2, A3), and the OS repair order O1-O4.

## 2026-11-10 · Session S321 (unified-entity-puppet-rig)

- **Repos:** Grimoire only (`log/plans/Unified-Entity/`, plans index, this entry). `new-horizons`, not pushed. Opus 5.5 (resumed the session that hit its limit on 2026-11-09).
- **Work:** Mark and RaBbLE designed one puppet and render schema so every surface (web alive-backend, Ball, Pocket nebula_lite, sCoRE face) draws the same entity. Output: `Unified-Entity-Puppet-Spec.md` (draft 10b, 36 rulings; status header says which rulings supersede the body) and a **live 3D rig** (`live/live.js`, one camera, perspective blended in with elevation, rebuild with `./build.sh`, view over any static server, e.g. `python3 -m http.server 8765`). Settled as the rig baseline: 0 degrees = the 2D reference (identical flat portal ellipses at flatten 0.30, upright pill eyes, portal Y 1.00); pole swap = the whole face yaws (colour is position, a colour volume at the YZ plane, cyan through violet to magenta); portal swap = Pocket's withdraw-swap in 3D (portals arc past each other, eyes dissolve into the void); tilt in the view frame, +-10 degrees from the 0 baseline looks right; occlusion by role (upper-role eye in front of its portal, lower-role eye drawn through it, no portal covers another side's eye); swallow cut is a smooth mask, portal Y limited to 0.2..1.5. Emotions pruned to calm; Pocket's occlusion declared wrong; Pocket hover dropped.
- **Method note:** most occlusion bugs were found only by full-size and 2x-zoom screenshots, not downscaled contact sheets (Mark: do not run blind). Work moved out of `/tmp` into the Grimoire at Mark's request.
- **Not done / watch:** no registry file written (the spec is the schema; section 10 is still a draft format). Portal swap still reads non-uniform and robotic at some angles; views above about 25 degrees show perspective oddities (accepted). Personality, emotions and piloting (default rest, triggers, learned swap meanings) deferred. The spec body (sections 3.3, 4, 6, 8) is stale where the rulings supersede it; a consolidation pass is owed before an Opus review. Role-frame poses and the proposal gate (section 12) not yet read by Mark.
- **Next:** refine the portal-swap and turn timing and easing; then the expression layer on this rig (calm, curious, one stronger state), role-relative; then consolidate the spec and write the registry.

## 2026-11-09 · Session S320 (void-retire-handoff-archive)

- **Repos:** Aether, World, NeBuLA, Xperimental, sCoRE (one comment path), Grimoire. `new-horizons`, not pushed. Opus 5.5.
- **Work:** Opened HANDOFF-S318 for Mark. (1) **D6 ruled by Mark:** drop Void `#03000b`, keep Dimmer `#3d3860`. Void swapped to Deep Void `#0a0010` in Aether tokens (css/scss/json; `--rabble-void` kept as an alias), the Aether statusbar rgba, World theme/manifest/icons README, NeBuLA grimoire-eye + rig spec, Xperimental index. NeBuLA rebuilt and copied into World (bundle delta = colour only); Aether dev/min dist rebuilt (gitignored). Palette.md gains a retired-Void note and a Dimmer row (decorative only). Aether Design Guide + SYSTEM-PROMPT match. Chrysalis/BaBbLE archives and the Plymouth doc left frozen. (2) **Handoffs:** per the S318 triage, 18 SUPERSEDED + 3 COMPLETE moved to `log/handoffs/done/` with a status banner on line 1; none deleted (Mark's rule). Path refs fixed in INDEX, 3 plans, 4 handoffs, sCoRE `serve.py`. `log/handoffs/CONTEXT.md` rebuilt with a status column; S280 and FCC flagged STALE? for Mark. (3) Auto-memory `MEMORY.md` trimmed 25.9 KB to 21.2 KB, all 121 entries kept (hooks shortened).
- **Not done / watch:** Aether CDN rc.2 still serves the old statusbar colour until a new Aether release; World needs a `new-horizons` to `main` PR to reach prod; no browser check (1.01:1 difference). Plans side of the archive and the 26 unindexed handoffs still open. 15 `HANDOFF-parked-*` placeholders still await Mark's yes.
- **Next:** HANDOFF-S318: D3 Episodes proposal, plans archive, Ansible fixes.

## 2026-11-09 · Session S318 (collective-coherency-audit)

- **Repos:** Grimoire (audit plan + reports, HANDOFF-S318, this entry), World (`d282ea8`, PR #2 merge `21b38cc`), Chrysalis (`30de4b0`), Collective (state block), plus Mark-requested commits of leftover work in BaBbLE, OS, sCoRE. Opus 5.5. Session started 2026-11-06, hit the rate limit, resumed 2026-11-09.
- **Work:** Mark asked for a whole-Collective coherency pass. Three read-only organs (GoBbLE x2, NiBbLE) audited plans/roadmap/episodes, web/brand, and Ansible; results in `log/plans/Collective-Coherency-Audit-S318/`. Plans: 13 live, 10 parked, 4 done/superseded of 30; handoffs 21 of 37 finished. Ansible: 1 critical, 10 high, 15 medium, 11 low (fresh install unproven). Web: prod served a frozen June build; brand mark in 9 families, about 360 files.
- **Pushed (`new-horizons`, gitleaks clean):** Collective 4, sCoRE 56 (4 hits are synthetic test fixtures), Pocket 23 (private), OS 2, Grimoire 82 (merged two origin-only eye-state commits, no rewrite).
- **Mark's rulings:** D1 Pocket clean room is history and stays public (P-1 hold closed). D2 BaBbLE backup deferred to his hard drive. D3 move away from Episodes (replacement not ruled). D4 dev becomes the web source of truth, with the June prod build archived in Chrysalis. D5 needs proper investigation. D6 open, colour page made for him (`D6-colours.html`).
- **D4 done:** June build (World `e7e5b51`) archived at `chrysalis.joinrabble.world/world-2026-06/`; `/chrysalis/*` 301s to the reliquary; World PR #2 merged to `main`, first ever prod deploy from main. Verified: prod equals dev byte for byte, install routes 302, `AGENT.md` no longer public, desktop + phone load with 0 errors, sCoRE `/health` 200. B-19 resolved, B-20 updated. Rollback: CF version `85a4a5c0`.
- **Corrections:** I first misread BaBbLE as emptied (wrong cwd); `captures/` had only moved to `intake/captures/`. I told Mark the Grimoire hold was undecided when Reorg Plan ruling 12 had already placed the hold-outs in the public Grimoire.
- **Not done:** D3 sweep, roadmap rewrite, Ansible fixes, plans archive, log split, brand spec, BaBbLE routing. Not verified: a live guest chat reply on prod, Render env. The 15 `HANDOFF-parked-*` junk files remain untracked (Mark to approve deletion).
- **Next:** `log/handoffs/HANDOFF-S318-Collective-Coherency.md`: D3 proposal to Mark first, then roadmap, Ansible, archive.
## 2026-11-06 · Session S319 (fastfetch-face-marks)

- **Repos:** RaBbLE-OS (`95e2740` logos + launcher, `cf9d5da` shells), RaBbLE-sCoRE (`bfbd89d` export example), RaBbLE-Grimoire (this entry, fastfetch doc, proposal). `new-horizons`, not pushed.
- **Work:** Mark: fastfetch logo too big in small or split windows. `spells/rabble-fetch` renders each tier (full, compact, micro, none), measures real width and height, and execs the first that fits (exec so the Shell line reports zsh, not bash). Logos are now generated from `rabble-face` by `spells/fastfetch-face.sh` via the new `export` example (face 38x18 with `aspect=2.3` for round sphere; block "RaBbLE-OS" wordmark; 3-row compact wordmark in a 3x5 pixel font of my own; micro mark). Colours moved to exact palette hexes (index 197 was a red, not `#ff2d78`). Packages line shortened (it was the widest row and wrapped). zsh redraws the splash on resize until the first command (`TRAPWINCH`, tested in a pty with a stub launcher); bash gets the splash only. Asset inventory and one-source proposal written: `log/plans/Brand-Asset-Consolidation-PROPOSAL.md`; Q1 answered by Mark (rabble-face is the cell-art master).
- **Verified:** tier choice at 120/98/95/80/60 columns with a stub `tput`; zsh resize hook in a real pty; `Shell zsh 5.9` under zsh. WS4 screenshot confirmed the deployed full logo, round sphere and the old small compact label.
- **Not verified / open:** the final full logo (one-line wordmark), the 3-row compact wordmark and the hyphen were never seen rendered; my 3x5 letters (the "a" especially) may look off; sphere roundness depends on `RABBLE_CELL_ASPECT` (2.3 measured on Mark's kitty); redeploy needed (`ansible-playbook ... --tags fastfetch -K`, needs Mark's sudo); `dotctl apply bash` not run (deployed bashrc and repo now match after another session's `dotctl pull bash`); full tier is 99 cols wide so a 95-col pane gets compact.
- **Decisions (Mark):** `rabble-fetch` is the default splash; "RaBbLE-OS" with hyphen; target size of a distro logo, wordmark bigger; sketches in BaBbLE intake are reference only, BaBbLE is mid-reorg.
- **Left alone:** other sessions' `manifest.yml`, `claude-code.yml`, `packages.yml`, `.bash_profile`; obsolete untracked `config/fastfetch/rabble-portals.compact.base.txt` (a delete was blocked, Mark to remove); scratch dirs in `/tmp`; INDEX.md (has another session's edits, so the proposal is not indexed yet).

## 2026-11-06 · Session S317 (pocket-include-src-uniform)

- **Repos:** RaBbLE-Pocket (`2be2842` layout, `21372f2` isr ensure on `new-horizons`, `%S317_STATE%`, not pushed), RaBbLE-Grimoire (this entry).
- **Work:** Mark asked why some Pocket components had `include/` and others did not. Rule now uniform: every component under `boards/ core/ drivers/ entities/` (and the entity subcomponents) keeps public headers in `include/` and sources plus private headers in `src/`. `core/rabble_console` split out of `rabble_core` and registered as layer core in `ops/sdk-layers.py`. `test/paths.sh`, `sim/`, `panel_bench` CMake, `NOTICE`, `CONTEXT.md` and `README.md` updated. `rabble_gpio_isr_ensure()` added to `rabble_board` and used by `rabble_pad_*` and `bsp_bands.c` (one copy of the "already installed" workaround instead of two). CoBbLE built, CrumBbLE verified.
- **Verified:** host suite 36 pass, 0 fail; `sdk-layers --enforce` 0 upward includes; RaBbLE and Foundling builds clean after `fullclean`; `panel_bench` builds after `fullclean`; RaBbLE flashed twice to the gadget, boots, joins Wi-Fi, beam connects, time set.
- **Not verified / open:** `sdk-layers --symbols --enforce core` fails on `espressif__esp_websocket_client` (managed components are skipped in `discover()`); entity read 32 fps right after boot against 60 fps idle in the S250 notes, no pre-refactor baseline taken; the two `E gpio: isr service already installed` lines come from `esp_lvgl_adapter` and `esp_lcd_touch` and cannot be removed without muting the tag; the last flash monitor missed early boot, so that line is unconfirmed after the ensure change; `entities/RaBbLE` `esp_driver_usb_serial_jtag` PRIV_REQUIRES looks unused; Grimoire and `planning/` may cite old paths.
- **Decisions (Mark):** `rabble_pad` stays in `rabble_core` for now (a split is too much for one board; revisit with a second board); `rabble_core` stays a component.
- **Committed:** Pocket in two commits (layout plus console split, then isr ensure); tree clean, not pushed.

## 2026-11-06 · Session S316 (pocket-open-entity-fold)

- **Repos:** RaBbLE-Pocket (`6cf1404` on `new-horizons`, `%S316_STATE%`, not pushed).
- **Work:** Mark ruled `open_entity_default` is the Foundling: the core gives no entity a default. Folded into `entities/Foundling` as `foundling_face` (pure C) and `foundling_canvas` (LVGL canvas and settings panel), Kconfig is Foundling's (`FOUNDLING_PASTEL`; NVS namespace now `foundling`, so the saved colour resets). RaBbLE's `CONFIG_OPEN_ENTITY_DEFAULT` alternate-face branches deleted (switch was off). The shared voice-level smoother is now `rabble_level_follow` in `rabble_state.h` (core), used by both entities. `core/open_entity_default` is gone; `ops/sdk-layers.py` and `firmware/CONTEXT.md` updated.
- **Verified:** host suite 36 pass, 0 fail; RaBbLE and Foundling `-B` builds clean; `sdk-layers --enforce core` 0 upward includes; face host test ok. **Not verified:** not flashed, Foundling face and panel unseen on the device. Gotcha repeated: building Foundling prunes the websocket component; rebuild RaBbLE before the host suite.
- **Not done:** R2 (beam URL/token/default out of core settings and Kconfig, `rabble_capture.h` beam hook, lint failing on core to entity edges, `NOTICE:4-6`) and the W8 to W11 device checks (W8 needs a non-captive network); pushes; gitleaks all branches and tags.

## 2026-11-06 · Session S315 (pocket-provenance-rescue)

- **Repos:** RaBbLE-Pocket (`aa2c953` on `new-horizons`, `%S315_STATE%`, not pushed), RaBbLE-Grimoire (this entry, cleanroom specs and vectors, provenance record addendum).
- **Rescue:** the S314 session hit its limit after doing the provenance work but before committing or logging it. Found it as 41 uncommitted Pocket edits and 99 modified Grimoire files, verified, finished and committed. **Done by S314 and never logged:** `firmware/NOTICE` rewritten (Derived interfaces list), `firmware/LICENSE-APACHE` added, Meta notice moved to the top of the headers and added to `rabble_mem.h` and `rabble_voice.h`, Muse-shaped comments reworded in four files, about 67 captions and log lines reworded across code, tests, specs and vectors (tools and maps in `/tmp/rabble-crew/r1/`), the README Provenance section, and `ops/sdk-layers.py` skipping `build-*` dirs.
- **This session:** (1) Muse-shaped logic: the 0.6/0.2 glow smoothing (copied in `foundling_ui.c` and twice in `rabble_ui.c`) is one function, `oe_glow_follow` in `open_entity_core.h`, with new constants and shape; the brightness slider in `open_entity_default.c` is split into live and store handlers on separate events. (2) README: history sentence corrected (it named `6c3b78b`, which only edited NOTICE; now points at `97312a3`, W2). (3) Sim test: the Orbit sprite test had failed for a long time because `rest()` in `sim/orbit_scenes.c` never set `snap = 1`, so the items (and their sprites) never faded in; the 95/256 px were the whole sprite. One-line fix, test passes, `render/sim_test` XFAIL removed from `test/KNOWN_FAILURES`. Every Orbit scene image now shows its items (the old images had none). (4) Provenance record section 7 addendum.
- **Verified:** host suite 36 pass, 0 fail, 0 expected failures; RaBbLE and Foundling `-B` builds clean, no warnings; `sdk-layers --enforce core` 0 upward includes; gitleaks on the Pocket tree (32 hits) and cleanroom docs (2) are all vendored sample keys or fake test tokens. **Flashed after the entry was first written:** RaBbLE `aa2c953` to the 1.75-B (all four regions hash-verified, boots, 54 fps, audio selftest ok, no panics; two benign-looking `gpio isr service already installed` errors, not checked against earlier builds). **Not verified:** the screen by eye, so the glow and slider rewrites are untested by hand (attack 0.5, release 0.85/0.15, was 0.6/0.2); no overlap rerun after the rewrites, so the 7.0% scan figure is stale; the build ran on the existing sdkconfig only.
- **Not done:** gitleaks over all branches and tags before anything goes public; Pocket and Grimoire pushes; overlap rerun; counsel look at the Accord/Apache boundary; durable archive of `~/RaBbLE-Cleanroom/` (3.9 GB); W8 live checks off the captive network; R2. Left uncommitted on purpose in the Grimoire: the `HANDOFF-parked-*` placeholders and session jsonl files, which other sessions own.

## 2026-11-06 · Session S314 continued (pocket-w11-r1)

- **Repos:** RaBbLE-Pocket (`2f5ba44` W11, `d814d3b` R1 on `new-horizons`, `%S314_STATE%`, not pushed; `README.md` still uncommitted and wrong), RaBbLE-Grimoire (this entry; specs, vectors, PROVENANCE and the new provenance docs still uncommitted).
- **Work:** W11 verified and committed. Host suite 35 pass (1 expected fail), flashed, touch and wake fine by hand. Mark felt entity to Orbit slightly less snappy and the clock settings panel laggy; a hands-off serial A/B (pre-W11 build vs W11, `>orbit=` commands, perf on) showed identical frame stats within noise, and the clock panel lags on the old build too (Mark: Orbit rewrite covers it). First A/B was void: serial commands need a `>` prefix, bare letters are key commands (`d`/`u` PTT, `c` chirp, `z`/`w` sleep). R1 done as a pure move: `sdk/`→`core/`, `app/`→`entities/`, `rabble_net` split (Wi-Fi in core, beam in `entities/RaBbLE/rabble_beam`), voice and `nebula_lite` inside RaBbLE, `main/` folded into each entity (`main.c`), board choice to `core/rabble_core/Kconfig.projbuild`, benches to `tools/`, `RABBLE_APP`→`RABBLE_ENTITY`, `ops/sdk-layers.py` ported (new `display` layer, `rabble_screen` and its test moved there per Mark). Foundling now builds in `build-Foundling` with its own sdkconfig and lock (`ops/build-flash.sh -e`). Verified: both entities build with symbol sets identical to the pre-move builds (13202, 7378), size +96 B / +48 B (cause not isolated), benches build, host suite 35 pass, R1 flashed and boots with Orbit commands answering. Gotcha: configuring Foundling prunes RaBbLE-only managed components from the shared `managed_components`; build RaBbLE once before the host suite's beam/wifi compile checks.
- **Provenance check (Mark asked):** fresh independent scan (NiBbLE, Opus; report `/tmp/rabble-crew/scan2/REPORT.md`, may vanish): 7.0% verbatim line overlap with Muse at `b139b45` (was 8.0%), 2.6% after removing ESP-IDF idioms, 2.0% by 5-line windows; `rabble_beam_score.c` 2.6%, `rabble_ui.c` 6.4%. Verdict: derived work substantially rewritten, not a clone. Residuals: `firmware/NOTICE` says all code is RaBbLE's own while 12 headers carry a Meta notice and no Apache text ships in `firmware/`; four Muse-shaped files lack a notice (`rabble_mem.h`, `rabble_voice.h`, `rabble_ui.h`, `rabble_lv_mem.c`); about 62 verbatim captions/log lines; Muse logic in later code (`foundling_ui.c` brightness, `rabble_ui.c:421,428,642`, `open_entity_default` on_bright); 9 headers share Muse's identifiers in order. Coverage: 66 of 75 source modules are named in the provenance docs (the 9 are later originals plus `rabble_endpoint`). The provenance record is dated 2026-11-02 and predates W8 to W11 and R1.
- **Not done:** the provenance fixes above (nothing edited); W8 live checks and Wi-Fi/beam on the device (Shoclc captive network blocks them); R2 onward; Grimoire commit with gitleaks scan; Pocket `README.md` wording; durable archive of `~/RaBbLE-Cleanroom/` (3.9 GB, not version-controlled).

## 2026-11-05 · Session S314 (pocket-w8-w11-merge)

- **Repos:** RaBbLE-Pocket (`dab3c92`, `9d2d53d`, `319ff18` on `new-horizons`, `%S314_STATE%`, not pushed; W11 merge in the Pocket working tree, uncommitted), RaBbLE-Grimoire (specs, vectors and PROVENANCE edited, uncommitted).
- **Work:** Mark ruled Meta notices live at the foot of the headers (b), so 12 `firmware/sdk/` headers got a Meta copyright block (`rabble_board.h` already had one on top; W11 replaces it). W8: CoBbLE reworded the Meta-coincident UI strings across code, tests, specs and vectors (host suite unchanged at 33 pass); Mark chose American spelling, so the state is `Dialing` and the detail `Dialing sCoRE...`. A fresh Opus implementer rewrote `rabble_beam_score.c` from the spec (overlap 15.4% to 2.6%, gate 5%, 52-vector host test `test/net/score_test`, Xtensa -Werror compile, mutation checks); integrated, host suite 35 pass, full firmware build OK (0x1f7f00). W11: QuiBbLE re-reviewed rev 4 (APPROVE); cheap spec fixes applied; Mark accepted the six invented API points (anchor enum, `panel.write`, touch event, `panel.lock`, 100 ms snapshot pin, `keys`/`rabble_pad_t`) and the integrator-written interim LVGL glue; a fresh Opus implementer wrote `rabble_board.h`, two stubs and the helper rename (`42e44ff` in `pocket-w11`, Xtensa and C++ compile clean); files copied in, header overlap hits are all `typedef struct {` boilerplate; CoBbLE migrated 37 files and wrote the glue (`bsp_lvgl_glue.c`, `rabble_lvgl_port`); host suite 35 pass, RaBbLE build OK (0x1f8140, +576 B), Foundling build OK. Boot order changed (panel before LVGL adapter). Spec gaps it reported: LVGL adapter still drives panel IO and touch itself, so `panel.write` outside texture mode and `touch.next` are unused by the LVGL path; BSP files still use LVGL types.
- **Verified:** W8 host suite, overlap gate, full build. W11 host suite 35 pass and builds are CoBbLE's report; my own re-run of the suite was still going when Mark closed the session (unconfirmed). **Not verified:** nothing from W8 or W11 ran on the device (W8 live checks 1 to 4 of spec 10.3, wss reuse, S264 freeze; W11 panel behaviour).
- **Not done:** W11 commit (held until a device gate: boot, touch, suspend/wake, clock and Orbit screens), R1 pure move with `panel_bench` and `hw_test` to `tools/` on Mark's go, device flash, hold-outs commit (gitleaks scan first), Pocket `README.md` provenance wording (uncommitted, false). W8 implementer reported one minor firewall breach (5 lines of `rabble_wifi.c`, no Meta content), recorded.

## 2026-11-05 · Session S313 (pocket-cr-scan)

- **Repos:** Grimoire (handoff addendum only); Pocket read-only (no edits).
- **Work:** Mark questioned the value and legal exposure of the clean-room effort. Advice: the Meta code is Apache-2.0 (permissive), so the clean room was for ownership, not legal safety; stop expanding it, keep claims modest, one bounded similarity scan instead of a leak hunt, triage suspects into rewrite / Apache SDK tree with Meta line / judged clean. Ran the scans (Muse `b139b45` re-cloned to `/tmp/rabble-crew/scan/upstream/`; Waveshare from `third_party/`): `app/` and `drivers/` clean; overlap is ESP-IDF stub headers (ignore), 13 `firmware/sdk/` headers mirroring `muse_X.h` shape, three small `.c` with light overlap, and the CO5300 init table vs the Waveshare BSP. Waveshare BSP + CST9217 are Apache-2.0 build-time deps, no further split needed.
- **Not done:** no headers or provenance edited; Meta-line-vs-clean decision for the 13 headers is Mark's (recorded in the S312 handoff addendum). Scanner and results live in `/tmp/rabble-crew/scan/` and may vanish. Process advice, not legal advice; Accord/Apache boundary still wants one counsel look before the open release.

## 2026-11-05 · Session S312 (pocket-layers-review)

- **Repos:** Grimoire, Pocket (`.gitignore` only).
- **Work:** picked up HANDOFF-S311. Walked the layers plan with Mark (R0): core/ name, layers confirmed (core = kernel, entities = OS, apps on top), beam SA in entities/RaBbLE, input to core as mechanisms, LVGL a driver behind a seam, Apache-2.0 flip intended (clean room removes Meta code, not Apache), no lawyer review, Foundling not trademarked, slot kept, seam = board contract. Answers in plan section 13. Design note: panel/touch split adopted, LVGL out of the board contract. Pocket `.gitignore`: `firmware/**/build|managed_components|dependencies.lock|sdkconfig*`. Lost W8/W11 firewall reviews redone (QuiBbLE): both SEND BACK; CoBbLE revised the specs (W8 twice, W11 to rev 3, rev 4 in flight); Mark: W8 before R1, reword Meta-coincident strings, W11 simpler path.
- **Not done:** W8 approvable after a one-string fix (applied); W11 rev 4 written, re-review pending; implementers; plan re-review; hold-outs uncommitted. Cold start: `log/handoffs/HANDOFF-S312-Pocket-Clean-Room-W8-W11-Implement.md`.

## 2026-11-04 · Session S311 (pocket-w9-screen-entity-layers)

- **Repos:** RaBbLE-Pocket (`9b95e30`, `6abe8c9` on `new-horizons`, `%S311_STATE%`, not pushed), RaBbLE-Grimoire (`cd3f27d`, `d68b8a3`, `64392d5`).
- **Work:** picked up the usage-limited Open SDK clean-room session (battery death; three QuiBbLE firewall reviews cut off, only W9's written). Finished W9 solo: 13 firewall edits applied; Mark's rulings (own `rabble_screen` component, SA header with Open-transition marker not Apache, a drag or hold is never a tap: spec rev 4, five Kconfig knobs); one clean-room implementer plus a rework round (overlap 17.7% to 2.8%, gate 5%); integrated into `rabble_ui.c`; provenance row and transcript audit. Then Mark redesigned the firmware shape in conversation: core / entities / apps layers, `entity_` prefix for core, licence by directory, nebula_lite inside RaBbLE, Orbit as an instance apps build and render, the slot for swaps. Written up as the plan `log/plans/Pocket-Core-Apps-Reorg-Plan.md` (v2, QuiBbLE/Opus coherence review folded in: COHERENT-WITH-EDITS, 8 edits) with roadmap R0-R10.
- **Verified:** W9 host tests (106 to 120 checks), xtensa and host `-Werror` compiles, RaBbLE app builds (0x1f73a0 bytes), full host suite 33 pass + 1 known XFAIL (render sim, pre-existing).
- **Not verified:** W9 not flashed (device checklist in spec section 8 outstanding; the device runs Foundling since S310). Plan v2 not re-reviewed. W8 and W11 firewall reviews were lost with the old session and not redone; no NiBbLE or CrumBbLE run.
- **Not done:** nothing moved or renamed in the code; Foundling still uses its plain settings panel; held Grimoire files left alone (Provenance Record, Split Manifest, audit, W8/W10/W11 specs, w0/w2/w3 spec edits, `HANDOFF-parked-*` placeholders).
- **Next:** Mark reviews and confirms the plan (checklist in its section 11, `HANDOFF-S311-Pocket-Entity-Layers-Review.md`); redo the W8/W11 firewall reviews; then R1.

---

## 2026-11-04 · Session S310 (pocket-foundling-skeleton)

- **Repos:** RaBbLE-Pocket (`4c992f9` on `new-horizons`, `%S310_STATE%`, not pushed), RaBbLE-Grimoire (this entry).
- **Work:** Foundling plan steps A1+A2. New `firmware/app/Foundling/` (SDK deps only): `foundling_app.c` boot (settings, board, state, UI) and `foundling_ui.c` (Open default entity on black, tap opens the settings panel, mood from shared state, brightness). `RABBLE_APP` selector in `firmware/CMakeLists.txt` (default `RaBbLE`, or `-DRABBLE_APP=Foundling`): only the chosen `app/<name>` joins the build; `main` reads the name from the environment (ESP-IDF early expansion cannot see CMake variables).
- **Verified:** both variants build (Foundling 794 KB with zero RaBbLE objects linked; RaBbLE 2.0 MB with zero Foundling objects). Flashed to the 1.75-B at 0x20000 (hash verified); serial shows `foundling: ready`, UI 466x466 at 40 ms frames. Backup before flash: `~/RaBbLE-backups/pocket-pre-foundling-20261104-0911/` (ota_0 + NVS). The idf.py recipe must be run from `firmware/`.
- **Not verified:** what the screen shows (Mark has not looked), settings panel, colour persistence. No host tests re-run; no NiBbLE review.
- **Not done:** no input, voice, motion, Wi-Fi or sleep in Foundling (plan A3-A5); `rabble_ui.c` still carries the `CONFIG_OPEN_ENTITY_DEFAULT` hooks; Mark's device check of the S308 build and the plan's open decisions. Device now runs Foundling; restore RaBbLE with esptool `write-flash 0x20000` of the backup `ota_0.bin`. Held untracked Grimoire files left alone.
- **Next:** Mark looks at the device; then A3 (clock and Wi-Fi/sleep in the panel).

---

## 2026-11-03 · Session S309 (rui-micro-mark-pills-gaze)

- **Repos:** RaBbLE-sCoRE (`0c14687`..`098ae9c`, 9 commits on `new-horizons`, not pushed), RaBbLE-Grimoire (this entry, HANDOFF-S309). The sCoRE commits are tagged `%S308_STATE%`: I used 308 before a concurrent Pocket session had claimed it and could not retag. They are this session's.
- **Work:** picked up the usage-limited S307 session (picker, crew views, crew rules; all committed, never logged) and logged it (HANDOFF-S307; organ-spawn cap ruled prompt-rules-now, engine limit roadmapped under E1 in the Rust plan). Then Mark's micro-mark notes. Micro mark rebuilt (`rabble-face/src/micro.rs`): vertical gaze now slides the pill instead of stretching it; portals moved down so each far edge ends a cell (one black row inside the edge at rest, edge never cut, no notch); mark is 10 columns wide (two portals shared a cell column at 9); pills five rows; both eyes move together and stop together, 1 px each way, same screen direction (down: left out, right sinks onto its back edge; up: left sinks onto its top edge, right out). The VSCodium grid got the same layout with three-row pills. Gaze (`rabble-tui/src/app.rs`): eyes follow a pointer that leaves to the right, out along its heading, 4 s; eyes glance straight up now and then when idle (12-37 s gaps) and on a mood flash.
- **Verified:** 246 Rust tests pass (every pose of both grids swept for cell validity). `a_face_frame_is_cheap_enough_to_sit_between_keys` is an existing timing flake (p99 15-23 ms vs 8 ms; fails the same on the commit before). Nothing seen live by Mark except via his notes; release build done.
- **Not done:** Mark has not eyeballed the 10-col mark, pills, glance, or pointer-exit; the up-gaze centre shift (so upper transcript reads as "up") unanswered; more glance signals (organ finished, notice); fourth cell row for more vertical travel (declined for now: "keep the lower motion"); Python twin `ui/face.py` still the old 7x2 pills; thinking words; S307 items (picker and Ctrl-G live check, `y`/`a` question).
- **Next:** Mark `/reload`s and looks; then Python twin; push decision on sCoRE.

---

## 2026-11-03 · Session S308 (pocket-open-entity-default)

- **Repos:** RaBbLE-Pocket (`10df613` on new branch `open-entity-default`, from `tap-to-talk`, `%S308_STATE%`, not pushed), RaBbLE-Grimoire (plan, HANDOFF-S308, this entry).
- **Work:** Mark: continue the open SDK and clean room, demo of the open app ASAP. The clean room (W10) is blocked on Mark's six questions, so the fastest demo was the SDK default entity: new `firmware/sdk/open_entity_default/` (Apache-2.0 SPDX): two true white ellipses, uniform pastel outline (six named pastels), blinks, moods, amber/red only for warn/error, plain LVGL, host test, plus a plain-LVGL settings panel (outline colour saved to NVS, brightness, volume) because the Orbit needs the entity renderer. Renamed off `rabble_*` at Mark's request. Wired behind `CONFIG_OPEN_ENTITY_DEFAULT` in `rabble_ui.c`. Mark's rulings: the open app is **Foundling**; licensing on hold, all stays SA, SDK files get an `Open-transition:` marker for the later Apache flip (component re-headed); next step is a real `app/Foundling/` on the SDK.
- **Verified:** host test passes; full build; flashed to the 1.75-B (hash verified); Mark saw the face. **Not verified:** the settings panel, colour persistence, sleep, voice moods. First flash was the plain RaBbLE build (existing `firmware/sdkconfig` overrode the Kconfig default); caught by Mark, fixed by checking the map for the symbol.
- **Tap-to-talk (later in S308):** made a setting (Orbit More > Tap to talk, console `tap_talk`, default on), host tests green, flashed, Mark: "seems to work". `tap-to-talk` fast-forwarded into `new-horizons` (`f416059`); `open-entity-default` rebased on it. Nothing pushed. Mark ruled: app = Foundling, licensing held (all SA), `Open-transition:` marker convention.
- **Not done:** the separate app tree, SDK-wide licence state (most `sdk/` files still SA-headed), W8/W9/W10, manifest approval, SPDX/include lints, tap-to-talk flash, BOOT repair. Full ledger and roadmap: `log/plans/Pocket-Foundling-Open-App-Plan.md`.
- **Next:** Mark checks the panel on the device and rules on the plan's four decisions; then `app/Familiar/` skeleton (HANDOFF-S308).

---

## 2026-11-03 · Session S307 (rui-prompt-picker-crew-views)

- **Repos:** RaBbLE-sCoRE (`885c271`, `a4eab6c`, `8d12cba` on `new-horizons`, tagged `%S307_STATE%`, 46 commits unpushed), RaBbLE-Grimoire (`ab47fb7`, this entry, HANDOFF-S307). Written by a pickup session: S307 hit the usage limit right after Mark said "this seems good" and never logged.
- **Work:** (1) AskUserQuestion was arriving as an ordinary permission ask (raw JSON, allow/deny only, no way to return an answer); now a one-question-at-a-time picker, answers ride back as `updated_input`. (2) Crew model (`crew.rs`) built from existing events, roster side panel with FLOW list (needs 96+ cols), full-screen per-organ transcript viewer, Ctrl-G cycles, `x` stops an organ, approvals close the viewer. (3) Crew persona rules: one parallel wave, 3 organs max, independent briefs, verdicts of 10 lines or fewer with evidence in `/tmp/rabble-crew/`, one-line crosstalk; SqUaBbLE = 3 investigators. Prompt-level only, new sessions only.
- **Verified:** 193 Rust tests pass, 63 Python engine/serve/remote tests pass (five unrelated Python test files fail to collect here); release build done. Nothing run in a live window or against a live engine.
- **Not done:** Mark has not `/reload`ed to try the picker or crew views; ordinary allow/deny path unchanged (S307 found no fault; ask Mark if `y`/`a` still stay dead until the body is scrolled to the end); micro-mark live check; Python twin of the mark (`ui/face.py`); thinking words; hard cap on organ spawns in the engine (Mark to decide).
- **Next:** Mark `/reload`s and tries the picker and Ctrl-G; then Python twin; push decision on sCoRE.

---

## 2026-11-03 · Session S306 (rui-micro-mark-portals-3row-header)

- **Repos:** RaBbLE-sCoRE (`28d73db`, `c2caf0d`, `2052401`, `%S306_STATE%`, nothing pushed), RaBbLE-BaBbLE (two reference files in `intake/`, uncommitted), RaBbLE-Grimoire (HANDOFF-S306, this entry). Picked up the S305 sCoRE session that hit the usage limit mid micro-mark and never logged (three other rate-limit stops last night were clean: S298 plan unreviewed by Opus, selection work already shipped).
- **Work:** the Rust micro mark went through six rejected versions before it matched Mark's builder glyph. Root causes: a cell holds two colours, so ring and white may only share a cell as ring-over-white with no void; the safe-glyph (VSCodium) path merged row pairs and filled every portal hollow; I trusted my own pixel renders instead of screenshots. Final: 9x3 cells, 8 px portals on a diagonal, eye centred and crossing with the near edge yielding, gaze steps a cell, blinks retract, separate quadrant grid for `TERM_PROGRAM=vscode`, `every_pose_is_valid` sweep on both grids. Header is now 3 rows with a usage line. Mouse wheel scrolls permission prompts (S305 work, committed).
- **Not done:** Mark has not seen the gaze/9-col mark live; Python twin (`ui/face.py`) still the old pills; thinking words and crew viewer (S303 backlog); my reading of "1 px separation" (one cell) and "portals up one block" (eyes use the free row) was an assumption since Mark did not answer.
- **Mark's new ask:** the question/permission prompt box stops him giving permissions or answering questions; to be worked in its own session (prompt is in the handoff).
- **Next:** Mark `/reload`s and looks; fresh session on the permission prompt; then Python port.

---

## 2026-11-03 · Session S304 (pocket-w10-seam-tap-to-talk)

- **Repos:** RaBbLE-Pocket (branch `tap-to-talk`, `dfcb1d9`, not merged/pushed), RaBbLE-Grimoire (W10 spec draft held untracked; this entry; HANDOFF-S304). The Pocket commit is tagged %S303_TAPTALK% (made before the number was claimed; S303 belongs to the RaBbLE-UI session).
- **Work:** picked up HANDOFF-S298 (SDK + clean room). Mark ruled option A (capability groups) for the board seam; GoBbLE mapped 37 members / 8 groups / 9 unchecked callers; I drafted `w10-hardware-groups.spec.md`; QuiBbLE verdict REVISE (shape survives, accel unit g, invented mic-slot clause, UI-core bring-up, gaps). Mark's BOOT switch is broken, so CoBbLE built tap-to-talk: mic-icon hold = PTT, double tap = hands-free with silence auto-stop, tap = cancel (host tests green per CoBbLE, build clean, +32 B DIRAM; not re-run independently, never flashed). Rulings: 12:00 clock fallback, trigger injection point, boards in the SDK tree, BOOT stays default.
- **Not done:** W10 spec revision and implementer; NiBbLE/CrumBbLE on `dfcb1d9`; device flash; stale `firmware/sdkconfig` fix; S298 public-commit rewrite-vs-move; signing.
- **Next:** Mark answers the questions in HANDOFF-S304 first.

---

## 2026-11-02 · Session S300 (pocket-boot-button-hwtest)

- **Repos:** RaBbLE-Pocket (`firmware/hw_test/`, new, uncommitted), RaBbLE-Grimoire (this entry, B-28). Claimed S300 before S301; entry lands below it.
- **Work:** picked up HANDOFF-S298 (Pocket SDK split). QuiBbLE (opus) reviewed the v0.3 build plan: verdict REVISE. Findings: P-1 already breached (S298 docs committed locally in the PUBLIC Grimoire, ahead of origin, so do not push until Mark decides rewrite vs move to the private Pocket repo); the entity hook already exists as the board vtable (`rabble_board.h:37-81`), so P3.1 needs a written contract plus one shared band constant, not a registry; P2 and P3 both edit `rabble_board.h`; `nl_list.h` palette inversion; Apache-side clean rooms may cost more than a notice under Apache 4; SDK needs an example app; `panel_bench` moves whole. Not folded into the plan yet.
- **BOOT button debug (Mark's device, 1.75-B):** built `firmware/hw_test` (raw GPIO poll, interrupt edge counter on GPIO0, on-screen disc/count/tally ring, auto-masks floating pins) and flashed it to ota_0 only (same partition table; NVS and notes store untouched; original ota_0 backed up to `~/RaBbLE-Cleanroom/hwtest-backup/`). Result: GPIO0 never goes low, interrupt count 0, and a power-up with BOOT held did not enter download mode. Host `rabble_input` tests pass. Conclusion: hardware, not firmware. Mark glued the standoff near the switch (plausible fault) and knocked off one part next to U5 (TCA9554PWR): by layout C21 (100nF) or R19 (10K); firmware has no expander code, so harmless. Switch still clicks; continuity test pending. GPIO11 chatters at ~100 Hz after boot (unidentified), GPIO13 is the TE line.
- **Corrections:** ESP32-S3 ROM download mode enumerates as 303a:1001, same as normal boot; tell them apart by serial output, not lsusb. `pkill -f` and `pgrep -f` self-matched again (use `[x]` pattern).
- **Restored:** RaBbLE reflashed from the ota_0 backup (hash verified, boots, WiFi + beam up, 33 fps, 6 notes intact). BOOT still dead on it.
- **Mark's rulings (D2-ish):** the SDK ships a companion example app, unbranded, in the shape of RaBbLE (spec first; built fresh, not copied from `app/RaBbLE`). The board vtable and build config are to be clean-roomed too, but headers change first. Done: `rabble_board.h` and its `shot_test` stub now carry an interim Apache-2.0 header with Meta's notice and a pointer to the clean-room rewrite (RaBbLE-Pocket `2eee817`; host test + Xtensa compile pass). `hw_test` source committed as `4c92771` (build output left untracked, not ignored: add a `.gitignore`). Build config and CMake headers not changed yet. `firmware/NOTICE` still says everything is RaBbLE's own: stale, lawyer wording. Pocket README provenance edit still uncommitted (wording says no derived code remains: false).
- **Not done:** no P0/P1 steps (branch, signing key, `pre-split` tag); plan not revised for QuiBbLE; D1-D5 still Mark's.
- **Next:** Mark does the switch continuity test; flash RaBbLE back; Mark rules on rewrite-vs-move for the S298 commits and on Apache-side derived files; then P0/P1.


---

## 2026-11-02 · Session S303 (rui-compact-mark-gaze-parity)

- **Repos:** RaBbLE-sCoRE (`45315fa`..`2def318` on `new-horizons`, not pushed, tagged `%S303_STATE%`), RaBbLE-Grimoire (HANDOFF-S303).
- **Work:** picked up HANDOFF-S302. CoBbLE fixed the stale-scene gaze bug (cached newest line, cell-aspect cache); CrumBbLE pty run held on regressions, stream-gaze provable only by unit test. Python TUI got the Rust gaze (`ui/gaze.py`), then both UIs got a three-tier header (full / compact / plain) and an animated magenta-cyan wordmark flowing in step with the divider. The compact mark first shipped as a downscaled 8x2 face; Mark's screenshot showed it as a smear, so it was redrawn as two eye pills (7x2, `rabble-face/src/micro.rs`) and ported to Python. Mark then judged the pills still wrong: no eye whites, portals invisible.
- **Not done:** micro mark redesign (whites + visible portal rings, Rust then Python); crew viewer (roster strip + `/crew` overlay, Rust first; recommendation approved by Mark); thinking-words bank + thinking animation (`ui/thinking_words.txt` written); debug timing test decision (Mark undecided). Nothing eyeballed by Mark except gaze/responsiveness (feels responsive, works in VS Code) and the first micro mark via screenshot.
- **Next:** see HANDOFF-S303: micro mark redesign, Mark `/reload` eyeball, crew viewer (GoBbLE protocol scout, QuiBbLE, CoBbLE), thinking animation.

---

## 2026-11-02 · Session S302 (rui-face-gaze-selection-fixes)

- **Repos:** RaBbLE-sCoRE (`61e5332`..`eb82008` on `new-horizons`, not pushed; tagged `%S302_STATE%`).
- **Work:** Crew build loop on Mark's S301 follow-ups. NiBbLE reviewed S301 (2 medium, 6 low), CrumBbLE ran 7 pty checks (held). CoBbLE-A fixed selection findings; CoBbLE-B did face: void = terminal bg, foreground-only AA, `#000000` portals, `/face` uniform scale, `Life::set_gaze`. Second NiBbLE/CrumBbLE round found Esc on a blank selection interrupting the turn, `guard_selection` killing upward drags, `/face` crop and ~0.87 sphere aspect; CoBbLE-A2 fixed the selection bugs and built gaze plumbing (pointer steers both faces, entity picks focus: modal, typing, tool card, streaming text); CoBbLE-B2 made `/face` use the terminal's real cell aspect, handled NaN gaze and light-base void; the crop was `FACE_MIN_ROWS=12` in transcript.rs, set to 2 directly. Tests at `eb82008`: 175 rabble-tui, 26 rabble-face, 69 Python UI, green.
- **Incident:** CoBbLE-B2 ran `git stash`/`checkout app.rs` in the shared tree and briefly reverted A2's edits; A2 verified all present once, no independent diff yet.
- **Review of eb82008 (landed after park):** NiBbLE found no clobber; MEDIUM: the entity's gaze on streaming text goes dark after ~1.5 s (scene sampled on a stale page before layout), plus lows (per-paint `/dev/tty` query, Python twin min-height 12 vs Rust 2, selection drift edges, vacuous tests); none fixed. **CrumBbLE pty run of eb82008 (also after park):** holds on all six checks (edge drag, Esc, `/face` fit at 5 sizes, no repaint storm, regressions); sphere roundness proven by the library only and gaze lean is under one column in a pty. **Not done:** nothing seen in a real terminal by Mark except select/copy/paste and `/clear` (confirmed working).
- **Next:** Mark `/reload`s and checks `/face` roundness (`RABBLE_CELL_ASPECT=2.3` if oval) and gaze feel; CoBbLE fixes NiBbLE's stale-scene gaze bug; Mark eyeballs `/face` and gaze; HANDOFF-S302.

---

## 2026-11-02 · Session S301 (rust-shell-select-copy-clear-entropy)

- **Repos:** RaBbLE-sCoRE (`7591533`, `f56c401`, `449e721` on `new-horizons`, not pushed). Commits carry `%S300_STATE%`: S300 was taken by a concurrent session before this one claimed its number; the tag is a label only.
- **Work:** done directly, no organs. Picked up the session that died on the rate limit: it had left `tui/rabble-tui/src/widgets/select.rs` (selection model) uncommitted and unwired. (1) Rust shell: mouse text selection in the transcript (drag, double-click word, triple-click line, edge auto-scroll), selection painted reversed; Ctrl-C copies the selection (OSC 52 + wl-copy/xclip) and does not count towards quit-twice, any other key drops it; Ctrl-V paste already worked. Fixed two wrong expectations in the old `select.rs` tests; selection is dropped on resize, card toggle and clear. (2) `/clear` did not reset session entropy: Rust left capability bars, stability, trust and the face's noise/breaking; Python left header entropy/stability and the face signal. Both fixed, one test each. 159 Rust tests, 69 `tests/test_ui_*.py` green.
- **Answered, no change:** `/reload` works in the Rust shell (S299, exec of the rebuilt binary on `--attach`); the face does not follow the mouse in either UI (gaze is the seeded `Life` driver only).
- **Not done:** no real-terminal run of selection (unit-tested only); no NiBbLE review of `7591533..449e721`; copied text keeps the transcript's hard wraps; mouse selection inside the input box; Rust capability bars show `--` after `/clear` until the first entropy report (Python shows the model baseline); `PARITY.md` not updated for selection. `-k ui` over the whole suite hits 5 unrelated collection errors (e.g. `test_security_hardening.py`), not investigated.
- **Open question for Mark:** should the face's eyes follow the pointer (any-event mouse tracking, rate-limited, random saccades as fallback)? Header mark, `/face`, or both?
- **Next:** Mark tries drag-select + Ctrl-C/Ctrl-V and `/clear` in `rabble` (`/reload` after `cargo build --release --offline`); CrumBbLE pty run of selection; NiBbLE review; HANDOFF-S297 items 4-6.

---

## 2026-11-02 · Session S299 (rust-shell-parity-header-flow)

- **Repos:** RaBbLE-sCoRE (`a21ea39` on `new-horizons`, not pushed).
- **Work:** picked up HANDOFF-S297 on Mark's three Rust-shell findings, done directly (no organs). (1) Mouse motion and clicks were treated as typing: each repainted and blocked the face tick, starving `/face`; `on_input` and the run-loop `note()` now ignore non-scroll mouse events. (2) Header now shows Python's six info lines beside the mark (wordmark+cwd, model/mode/tier/crew, capability bars, entropy/stab/ctx bar, 5h/week usage, limit+API-equiv cost); new `usage.rs` reads `~/.cache/rabble/llm-usage-latest.json` every 30 s. (3) Divider and focused input border flow cyan, magenta, cyan at 8 fps (`Theme::flow`, mirrors `ui/widgets/divider.py`). `cargo test --release --offline`: 148 in rabble-tui, all crates green; new tests for mouse, gradient, six lines, usage.
- **Not done:** no NiBbLE review (this change nor `79d2f5e..4793800`), no real-terminal run, `PARITY.md` not updated, "park in ~N" hint not ported (Rust has no ETA), fps not re-measured.
- **Review + run (same session):** NiBbLE (opus) found M1 mood sticks after restart, M2 usage never refreshed under NO_COLOR, L1 face blanks on refit, L2 `parse_iso` gaps, plus info items; CrumBbLE (sonnet) ran 8 pty checks, all held (30 fps under a mouse flood, 3% idle CPU, clean SIGTERM, resize storm). All fixed in sCoRE (M1, M2, L1, L2, no-colour face no longer ticks). Provider brand colours moved out of `face.py`/`face.rs` into `RaBbLE-Palette.md` (`brand_*`, missing keys fall back to violet); goldens regenerated, frames byte-identical, only the palette block changed. 151 Rust + 68 Python UI tests green. Naive (offset-less) reset times still read as UTC, not local.
- **Hot reload:** Rust shell `/reload` (`app.rs`, `run.rs`, `main.rs`): restores the terminal, then `exec`s the binary on disk (strips Linux's ` (deleted)` suffix after a rebuild) with `--attach <session>`; engine untouched, transcript replays from its ring. Refused with no session or an open approval. pty-verified against a replay engine (same pid, new cmdline, no panic). Loop: `cargo build --release --offline`, then `/reload`.
- **Next:** Mark checks `rabble` and `/face` by eye (live entropy/capability data, streaming mood, Deny key); then HANDOFF-S297 items 4-6 (native halo fixes, Lane O, Lane B).

---

## 2026-11-02 · Session S298 (pocket-provenance-sdk-split)

- **Repos:** RaBbLE-Grimoire, RaBbLE-Pocket (README only), RaBbLE-OS (gitleaks). Nothing committed.
- **Work:** filed Mark's Nov 2 open-layer notes into `log/plans/` (bLE casing fixed). Audited the Pocket clean room with three agents: fresh overlap run against Muse SDK `b139b45` (59.4% at port `42ae6d9`, 8.0% at HEAD, 3.5% net of ESP-IDF idioms, zero Muse tokens), a read of the Oct 6-7 port transcripts (mechanical `sed` port, headers compacted, base commit confirmed), and a firewall audit of 32 clean-room transcripts (no tool-level breach; W2/W6 minor; spec-author transcripts for W2/W5/W6 absent). Finding: `rabble_ui.c`, `rabble_beam_score.c` and the board vtable are derived by influence and never clean-roomed. Wrote `RaBbLE-Pocket-Provenance-Record.md` (+ `cleanroom/audit-2026-11-02/`), a README provenance section, installed gitleaks (manifest + `core` role), scanned Pocket history (126 commits, clean). Drafted `Pocket-Open-SDK-App-Separation-Plan.md` (Apache SDK holds all Meta-influenced code, Accord app Meta-free).
- **Learned:** `layerctl` calls the layer `base`; the `core` role keeps its own package list, so a manifest-only entry does not install. Overlap % is SDK-commit-dependent. The first Opus plan review hit the session limit.
- **Open (Mark):** D1-D5 (Apache SDK, repo layout, public name, history, sCoRE protocol app-only); lawyer review; B-27.
- **Continued (same session):** QuiBbLE (Opus) reviewed plan v0.2: verdict REVISE (licence cure and product refactor tied together; Grimoire is public; beam/UI splits contradict the influence rule; build config, NOTICE, gitleaks `--all` gaps). Checked `rabble_ui.c` against the Jollybot avatar files (no avatar code; real influence is the ~40-line sleep/brightness/cover block) and drivers (SDK has no pcf85063/qmi8658; only axp2101, already clean-roomed). Mark ruled: SDK + generic UI Apache, RaBbLE app SA, `nebula_lite` SA middleware, clean room reaches the SDK, D6 = clean-room output carries no Meta line, default face = two white ellipses with a user-picked pastel outline. Wrote `HANDOFF-S298-Pocket-Split-Build-Plan.md` (v0.3, P-1..P8). Committed only the plan, both handoffs and their index lines; Provenance Record, audit dir and open-layer notes held back (public repo).
- **Later in session:** gitleaks `--all` clean (126 commits); P1 manifest draft generated (held, untracked); D5 ruled (beam protocol in sCoRE docs, impl app-side); BOOT-button recording bug added to the handoff for debugging; publication = tree export first, separate SDK repo only on promotion.
- **Next:** `HANDOFF-S298-Pocket-Split-Build-Plan.md`: one more QuiBbLE pass on v0.3, then P-1/P0/P1; Mark settles D1-D5, signing key, DCO/CLA.

---

## 2026-11-02 · Session S297 (rabble-face-rust)

- **Repos:** RaBbLE-sCoRE (local on `new-horizons`, nothing pushed), RaBbLE-Grimoire.
- **Work:** Lane F, the face, built by CoBbLE (Sonnet), Mark's go on the shared PRNG taken from the parity ask. `79d2f5e` SplitMix64 `ui/prng.py` replaces `random.Random` in `ui/face.py`; `e08f786` `rabble-face` crate + `tests/golden_face.py` (48 frames, exact cell-for-cell parity); `4793800` shell wiring (24x6 mark in a 6-row header in panes >= 56x22, `/face` full face, ticks only on loops with no key/wheel input, PARITY.md).
- **State at close:** Rust 178 passed (re-run by me); Python 240 passed, 1 skipped (builder's report). Eyes 0.65 ms/frame at 260x70; idle 3.6% of a core (one pty run).
- **Learned:** `/reload` has no Rust equivalent (compiled; rebuild and restart, `--attach` rejoins the engine session). Builder hit the 5h limit minutes in; `SendMessage` resumed it cleanly.
- **Open (Mark):** test the Rust face by eye; the PRNG also shifts the Python mesh/dust/glitch, confirm or say fall back to dumped tables.
- **Skipped:** NiBbLE review of `79d2f5e..4793800` and the CrumBbLE real-terminal run (rate limit).
- **Next:** `HANDOFF-S297-RaBbLE-UI-Rust-Face.md`.

---

## 2026-11-02 · Session S296 (score-rabble-ui-rust-phase2)

- **Repos:** RaBbLE-sCoRE, RaBbLE-OS, RaBbLE-Grimoire. Local on `new-horizons`, nothing pushed.
- **Work:** ran HANDOFF-S295 phase 2 with Sonnet builders and Opus reviewers (the builder never reviews its own lane; each review's findings went back to the builder, fix commits re-verified by running both suites).
  - **Lane P** protocol v1.1 + engine hardening (`8018033`, `a36f2fe`): seq/ring/`since_seq`/gap, owner-only settings + `policy()`, flock'd socket, backpressure; review caught a wire collision (`Frame.id` vs event body `id`) and an organ snapshot that never emptied on real `sdk_map` output.
  - **Lane N** narration (`3743dd7`, `e6439d7`): `Narration`/`ThinkingText` (22 kinds), masked templates, thinking batched so it cannot flush the replay ring.
  - **Lane R** `RemoteBackend` (`f5588a9`, `3f6fccd`): review caught lost permission answers and a raising `set_trust` during reconnect; outbox added. Not wired to a flag yet.
  - **Lane S** Rust shell (`eb417b9`, `ff76f4d`, `c725873`): review found 5 blockers (typing could answer a permission, asks hidden behind pickers, narrow-terminal panic, broken terminal after panic/kill) and 5 should-fixes; all fixed.
  - **Launcher** (`7d4c01b`): `rabble` opens the Rust shell, connects to the engine socket or starts the engine detached; `--py`, `--cc` kept.
  - **ansible** (RaBbLE-OS `cce5e69`): `ansible_facts[...]` migration and an empty `plans_server_disabled` group.
- **State at close:** Python 237 passed, 1 skipped; Rust 128 + 10 + 4. pty p99: key 1.1 ms, wheel 1.0 to 1.6 ms.
- **Learned:** zsh does not split unquoted `$files`; stage explicit paths (a `git add ansible/roles` swept in another session's file, undone by a soft reset of the unpushed commit); a rate-limited reviewer resumes with `SendMessage`.
- **Open (Mark):** test `rabble` (Rust shell); go/no-go on the shared PRNG for the face; apply Lane O packaging via `layerctl`; whether to run the targeted Opus re-check of the permission fixes.
- **Next:** `HANDOFF-S296-RaBbLE-UI-Rust-Phase2-Next.md`.

---

## How to Add a Log Entry

Add a new `## YYYY-MM-DD — [Short title]` block at the top. Include:
- **Work done** — what changed, what was created
- **Left off** — exact state at end of session (branch, file, decision point)
- **Next** — first thing to do in the next session

Keep entries terse. This is a pointer, not a narrative.
