# RaBbLE-World-Roadmap.md

```
transcribe ~ grimoire >> web presence and entity interaction surface mapped // %WORLD_ROADMAP_LOCKED%
```

> **Collective Context:** RaBbLE-World is the public face and orchestration layer. See `RaBbLE-Agent/RaBbLE-Grimoire-Navigator.md` for how this fits the whole picture. See `log/EP1-AIR-CHECKLIST.md` for Episode 1 scope across all members.
> **Related:** [Collective Roadmap](../RaBbLE-Agent/RaBbLE-Roadmap.md) · [World Architecture](RaBbLE-World-Architecture.md) · [Aether Architecture](../RaBbLE-Aether/RaBbLE-Aether-Architecture.md) · [NeBuLA API](../RaBbLE-NeBuLA/RaBbLE-NeBuLA-API.md) · [sCoRE Architecture](../RaBbLE-sCoRE/RaBbLE-sCoRE-Architecture.md)

---

## Episode 1 Commitment (This Member)

**Genesis (Episode 1) deliverable:** the entity-forward face at `joinrabble.world`: a visitor meets RaBbLE and talks to it.

**Status (S248):** built and live on **dev.joinrabble.world**; prod updates at the air merge (prod deploys
only from `main`). Gate G10 awaits Mark's sign-off. Plan of record: `log/plans/done/EP1-Entity-Face-Plan.md` (W0–W2 done).

**Status (S376, 2026-11-29):** released `0.1.1` on `main` (`ad0d962`, squashed from `genesis/0.1.x`; Genesis `0.1.0` is `c28e529`). Production loads Aether and NeBuLA `v0.1.1-rc.1` (`7ead823`, S367), not the `v0.1.1` CDN paths. Milestone (`registry/current.version.yml`): sign-in door on joinrabble.world, wired to sCoRE accounts. `world/account.html` (sign-in, account, captures, admin) exists in this repo; whether it is live on prod is not verified here.

**Shipped since 2026-11-20:**
- Genesis `0.1.0` on `main` and the `v0.1.1` squash, `main` = initial commit plus one Genesis commit (`c28e529`, `ad0d962`, `1f296db`, S372 and S376).
- Entity on the nimbus backend; `alive` is now an alias. Aether and NeBuLA `v0.1.1-rc.1` pinned in `RaBbLE-config.js` (`7ead823`, S367).
- Dead RC1 render code and the Catalog moved to Chrysalis; old URL redirects (`1a4f111`, S358).
- Palette from `registry/palette`; red and magenta from the palette data (`c8b7c55`, `dab0085`, `cb8a078`, S358).
- Account page and OS page moved onto Aether tokens; legacy layer removed (`07229ef`, `bc1de48`, S358).
- README cut to overview, quickstart and doc map; README art loads from the Grimoire, not held here (`c5da2fe`, `4793de9`, `4e9ba87`, S372 to S376).
- Door reconciled and rule 5 applied to the README (`16e202f`, `089c203`, S364 and S376).

**Now / Next (S376):** the sign-in door on joinrabble.world, wired to sCoRE accounts. Open blockers that name World: B-20 (EP1 prod launch: Render env `DEMO_MODE` and `DEMO_MODE_PUBLIC`, a live guest chat reply, and `e56808a` not yet deployed, all still unverified) and B-49 (World is pinned to `v0.1.1-rc.1`; the `v0.1.1` CDN deploy is pending). Source: `log/BLOCKERS.md`.

**What ships:**
- [x] Five-beat face: Arrive → Boot → Meet → Summon → Enter around `<rabble-entity backend="alive">` (S235); superseded (S376): the entity is now `backend="nimbus"` (S367, `7ead823`), `alive` is an alias. Arrive is the **"wake RaBbLE"** button, the entity answers "awake. hello." (Mark confirmed live on dev with the sCoRE connection, S248)
- [x] Boot holds on real steps (Aether applied, NeBuLA upgraded, sCoRE health) so a cold Render start reads as boot
- [x] Chat to sCoRE (guest SSE path, S153); typing/awaiting/streaming drive entity moods
- [x] Summon = portal-colour preview, nothing persisted ("claim it in Exodus")
- [x] iPhone pass: scrollable voice stack, 16px input, keyboard-aware dock (S241; keyboard/landscape still being tested)
- [x] `world/os.html` OS Developer Preview install guide; `/setup.sh` + `/RaBbLE-OS.ks` redirects (S234)
- [x] Aether rc.2 + NeBuLA rc.1 from CDN; deployed via Cloudflare Workers (dev auto-deploys from `new-horizons`). superseded (S376): now `v0.1.1-rc.1` for both (`7ead823`, S367)
- [ ] Mark sign-off on dev (G10): not yet, the face is the most polished version but needs more work (S249)
- [x] `/chrysalis/` removed (S249): dev router 301s to `chrysalis.joinrabble.world`; prod's stale folder goes at the air merge
- [ ] At air: repoint `_redirects` (`RaBbLE-OS.ks`, `/roadmap`) to `main` (not verified in this pass); pin bundles to `v0.1.1` (released; CDN deploy pending, B-49; World is on `v0.1.1-rc.1` until then)

**Retired:** the "grimoire browser" deliverable (May plan) and the S190 liminal passage (frozen in Chrysalis).

**Deferred to Episode 2+:**
- User accounts (EP2 Accounts spec) — Summon becomes real
- `<rabble-entity-mini>` on every page; NeBuLA state machine driven by sCoRE streaming
- Grimoire graph view (see vision below)

---

## Architecture (Genesis)

**Static hosting:** Cloudflare Workers  
**CDN assets:** Aether CSS, NeBuLA JS  
**Backend API:** sCoRE LLM endpoint (Groq/OpenRouter)  

---

## Vision — Grimoire Graph & Liminal Space `[EPISODE 2+]`

An Obsidian-style force-directed graph view of the Grimoire: docs as nodes,
`[[links]]` and references as edges, explorable and zoomable.

**Data layer already exists.** `spells/graph-grimoire.sh` emits
`log/grimoire-graph.json` (nodes with `dir` + `outgoing`/`incoming` link counts,
and edges) alongside a Mermaid render. World can consume that JSON directly — the
graph is a rendering problem, not a data problem. Regenerate on doc changes.
(S377: `graph-grimoire.sh` is retired to a pointer, its output stale since 2026-06; `git show 9504ae7:spells/graph-grimoire.sh` restores it when this view is built.)

**The landing page is a liminal space.** It opens large, empty, and quiet — a
space that does not yet exist. The Grimoire graph materializes *as spells are cast
and the entity is summoned*: nodes fade into being, edges draw themselves, the void
fills as the Collective comes online. This is the doc-graph and the entity's arrival
fused into one gesture — exploration that doubles as summoning.

**Connections:**
- **NeBuLA** renders the entity / summoning visual — the graph's "coming into
  existence" should share NeBuLA's visual language, not a separate effect system.
- **Summoning lore** — sCoRE summons the entity; the liminal-space fill is that act
  made visible. Keep the lore intact (see Grimoire `RaBbLE/` and the summoning canon).
- **Aether** owns the palette and any CSS; effects render through NeBuLA.

> Scope note: this is a vision, not a committed Ep2 plot. Episode 1 ships the
> read-only grimoire browser; the graph + liminal space are the natural Ep2+
> evolution of it. (Surfaced 2026-06-02.)

---

## Revision History

| Date | Change |
|---|---|
| 2026-11-29 | S376 reconciliation: status, shipped-since list, Now/Next and blockers checked against git, `registry/current.version.yml` and `log/BLOCKERS.md`; nimbus and rc pin noted. |
| 2026-06-02 | Added Ep2+ vision: Grimoire graph view (Obsidian-style) + liminal landing space that fills as spells are cast / entity is summoned. Cites existing `graph-grimoire.sh` data layer. |
| 2026-05-15 | Episode 1 roadmap created |

---

```
transcribe ~ world >> landing page and orchestration layer mapped // %WORLD_ROADMAP_LOCKED%
```
