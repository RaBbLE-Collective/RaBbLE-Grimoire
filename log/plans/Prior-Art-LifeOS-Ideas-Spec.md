# Prior Art: LifeOS ideas for the Collective (behaviour spec, 2026-11-27)

```
transcribe ~ grimoire >> prior-art ideas from LifeOS, spec only, implementation kept clean // %PRIOR_ART_SPEC%
```

> **Status:** 🔵 spec only, nothing built. Awaits Mark's review (Dependency Policy, Behaviour-Spec Isolation step 2).
> **Asked by Mark (2026-11-27):** "add ideas to the collective but keep implementation untainted."
> **Prior art:** [danielmiessler/LifeOS](https://github.com/danielmiessler/LifeOS), MIT, read at commit `94bd8f2` (2026-11-18). Credit for the ideas below goes to its author. Ideas are not owned by anyone; the wording, structure and code of LifeOS are, and none of them are carried here.
> **Related:** [Personal Cosmos](../../RaBbLE-Collective/RaBbLE-Personal-Cosmos.md) · [EnGrAm Architecture](../../RaBbLE-EnGrAm/RaBbLE-EnGrAm-Architecture.md) · [sCoRE Architecture](../../RaBbLE-sCoRE/RaBbLE-sCoRE-Architecture.md) · [Dependency Policy](../../RaBbLE-Agent/RaBbLE-Dependency-Policy.md) · [Novel Ideas](../../RaBbLE-Agent/RaBbLE-NovelIdeas.md)

---

## 0. Isolation rules (read first)

LifeOS is MIT (Tier 1), so the Dependency Policy would allow copying with a notice. Mark chose stricter: **ideas only**. The Behaviour-Spec Isolation process applies, by choice:

1. **This file is the only bridge.** The agent that wrote it read LifeOS. Any agent that implements a slice below works from this file and the Grimoire only. Do not give it the LifeOS repo, its docs, its website or its prompts, and do not fetch them while implementing.
2. **No carried artefacts.** No LifeOS code, prompt text, file layout, schema, hook names, skill names, command names or section headings in any member repo. RaBbLE names everything in its own vocabulary (section 3 proposes names; Mark rules).
3. **Behaviour, not mechanism.** Each idea below says what the Pair experiences and why it matters. How RaBbLE does it is designed fresh, inside the member that owns it.
4. **If a slice needs more detail than this spec gives,** come back here and ask Mark. Do not go and look at LifeOS.
5. **Credit stays.** This file keeps the prior-art line in its header. Member docs that grow from it link here, not to LifeOS.

This does not replace review. Courts look at outputs, and a fresh design that ends up mirroring the original's structure can still be too close (Dependency Policy, Tier 2 note). Keep the designs RaBbLE-shaped.

---

## 1. What LifeOS is, in one paragraph

A personal AI harness for one person, built on top of a coding agent. Its whole premise is a single loop: write down where the person wants to be, see where they are, and move them toward it, measuring every step. Small tasks and life goals are treated as the same climb at different depths. Around that loop it adds a goals record, written done-criteria for each piece of work, one evaluation system, an append-only activity record, an always-on monitor, a feedback ledger, and around a hundred task skills.

RaBbLE already has its own answer to most of the scaffolding (Grimoire, sCoRE Crew, spells, EnGrAm, TaskViSoR). The value is in a handful of ideas, below.

---

## 2. The ideas

Each idea: the behaviour, why it fits RaBbLE, and where it would land. Fit is rated **strong**, **good** or **later**.

### I-1. Horizon: the stated ideal against the observed now — strong

**Behaviour.** The Pair keeps a short, living statement of what the human is reaching for: purpose, a few goals, the problems in the way, the bets they are making. For each area of life the entity holds two things: where the human says they want to be, and where the evidence says they are. The gap between them is the thing RaBbLE works on, between conversations as well as during them.

**Why it fits.** RaBbLE is a behavioural learning engine: observe, find patterns, infer intent, act. Intent inference has nothing to aim at without a stated ideal. This gives sCoRE a target, and makes "infer intent" mean "infer which part of the horizon this moment serves."

**Lands in.** Personal Cosmos (as a fifth space or a part of the Personal Grimoire) and EnGrAm (as linked items, so a habit entry or a note can point at the goal it serves). sCoRE reads it when routing intent. The human writes and approves it; the entity proposes edits and never writes it alone (matches the Personal Grimoire rule: "the human approves what enters").

### I-2. Freshness and the check-in — strong

**Behaviour.** Every claim in the Horizon carries when it was last confirmed. When a claim is old, or when observed evidence disagrees with it (activity, captures, Pocket conversations), the entity drafts a correction and asks the human to ratify it. It never silently rewrites what the human said about themselves.

**Why it fits.** This is the learning loop made visible and consensual. It is also the Anti-Assistant stance: a peer who notices "you said X in August, you have been doing Y since" and says so.

**Lands in.** sCoRE (detects drift), Pocket and World (where the check-in is asked), EnGrAm (stores the evidence). The Grimoire's self-healing doc already does this for docs; this is the personal version.

### I-3. Quick state capture — good

**Behaviour.** The human can log how they are in a few characters or a few words: mood, energy, sleep, movement and similar, each on a small scale. A quick check-in costs seconds and builds a time series the entity can learn from.

**Why it fits.** EnGrAm already has a `habit_entry` item type. Pocket's voice is the natural surface ("energy three, walked today").

**Lands in.** Pocket and ScRiBbLE capture, EnGrAm storage. RaBbLE picks its own dimensions and shorthand.

### I-4. Done-criteria before the work, each with its own disproof — strong

**Behaviour.** Before non-trivial work starts, write down what done looks like as short statements that can each be checked on their own, and for each, the check that would show it is *not* true. The direction is confirmed with Mark before building. The work is judged against those statements, not against how it feels.

**Why it fits.** The Collective already has epoch gates with exit evidence. This pushes the same habit down into every plan and handoff, where most drift happens (S353 found three idle models and three proportion sets coexisting).

**Lands in.** `RaBbLE-Development-Methodology.md` and the plan template in `RaBbLE-DocTemplates.md`: a "Proof" section with one line per criterion and its check.

### I-5. One front door for every judgment — good

**Behaviour.** Every test, eval and model-as-judge in the system runs through one place. Cheap literal checks run first and gate the expensive judged ones. A check that could not run is reported as not run, never as passed. Nothing visual or written is delivered on the maker's own say-so.

**Why it fits.** The Collective has scattered checks: spell tests, Playwright captures, golden frames, the registry validator, capability benchmarks. One front door makes "is it done?" answerable the same way everywhere.

**Lands in.** A Grimoire spell plus a short protocol section in `RaBbLE-Agent-Protocols.md`. sCoRE's capability benchmarks would report through it later.

### I-6. Misses sharpen the checks — strong

**Behaviour.** When Mark rejects something that passed every check, that is the most useful signal the system gets. In the same session, name the check that would have caught it and add it. The system improves by adding checks, not by growing its prompts.

**Why it fits.** Cheap, cultural and immediate. It also stops AGENT.md and the gists from bloating, which the S322 context diet worked to undo.

**Lands in.** One rule in `RaBbLE-Agent-Protocols.md`, linked to I-5.

### I-7. One append-only record of what happened — later

**Behaviour.** Every meaningful action across the system lands once in one append-only record. Other views (logs, status pages, summaries) are computed from it. A past failure can then be rebuilt and replayed with a fix in place, so the fix is proven against the real miss. Anything missing from the record is treated as unknown, not as "did not happen."

**Why it fits.** RaBbLE today has SESSION-LOG, DECISIONS, BLOCKERS, crew logs, token ledgers and git, each kept by hand. TaskViSoR (visual state observer) is named and not built; this would be its substrate.

**Lands in.** A TaskViSoR or EnGrAm design question. Not before Echo 1.

### I-8. Severity routing for what the entity notices — later

**Behaviour.** Everything that runs in the background reports events in one shape. A regular tick sorts them by severity: interrupt the human now, hold for a digest, or show quietly on a status surface. Only a few kinds of event are ever allowed to interrupt.

**Why it fits.** Expression is meant to be "ambient and ongoing, not transactional." This is the rule for when ambient becomes a tap on the shoulder. Pocket is the obvious interrupt surface.

**Lands in.** TaskViSoR and Pocket. Pairs with I-7.

### I-9. A feedback ledger — good

**Behaviour.** A complaint, bug, wish or bit of praise can be filed in one line during any session, with its context captured automatically, and triaged later. Filing costs nothing, so it actually happens.

**Why it fits.** BLOCKERS covers what stops work; nothing captures the smaller "that was wrong" moments that feed I-6.

**Lands in.** A Grimoire spell and a file next to `log/BLOCKERS.md`.

### I-10. Reasoning modes as Crew moves — good

**Behaviour.** On request, the Crew can take a fixed stance on a problem: several agents debate in rounds with real disagreement; agents attack a plan's claims and rank the weaknesses; a problem is broken down to its hard constraints and rebuilt; the new ideas are pulled out of a long source and ranked.

**Why it fits.** sCoRE already exposes workflows (`brainstorm`, `reflect`, `create`, `solve`, `learn`, `thrive`). These are more of the same shape, and they suit the entity's voice: clinical directness, unbounded curiosity.

**Lands in.** sCoRE Crew. Each mode is written from scratch in RaBbLE's voice. These are common reasoning techniques with long histories outside LifeOS; take only the list of stances from here.

### I-11. Effort matches the task — good

**Behaviour.** A small ask gets a small, fast answer. Large work is allowed to pull in agents and hours, but it gives an estimate up front, delivers a usable slice first, and never goes quiet while it runs. Speed counts as part of quality.

**Lands in.** `RaBbLE-Agent-Protocols.md` and sCoRE's quota router (which already picks the model tier).

### I-12. Show before change, move instead of delete — good

**Behaviour.** Anything that changes the human's machine is shown first and waits for a yes. Settings are backed up before they are edited. Removing the system moves it aside into one dated folder rather than deleting it, and the human's own data is only touched on an explicit extra request.

**Lands in.** RaBbLE-OS: the installer scope (`OS-Installer-Scope-Genesis-to-Echo1.md`, Echo 1 items) and `layerctl remove`. Snapper already covers the system side.

### I-13. Scouting upstream — later

**Behaviour.** On a schedule, the entity reads what the harnesses and tools it depends on have shipped, filters that against what the Collective already does or has already rejected, and proposes only what is new. A rejected idea is remembered and not proposed again.

**Lands in.** A Grimoire spell feeding `RaBbLE-Agent/RaBbLE-References.md`; pairs with `ingest-capabilities.sh`.

---

## 3. Not carried

- **Its identity and rules.** RaBbLE's identity is its own (`RaBbLE-Identity.md`). Nothing about LifeOS's assistant persona, its constitution, its fixed response format or its spoken closer comes across.
- **Its dashboard, statusline and terminal styling.** World, NeBuLA and Aether own RaBbLE's faces.
- **Its macOS integrations** (presentation software, desktop automation, menu-bar apps).
- **Its task skills.** Most are personal to their author (local data sources, specific services). Any skill RaBbLE wants is written new from a one-line description of the job.
- **Its install-into-the-harness model.** RaBbLE runs in its own members, not inside one coding agent's config folder.

---

## 4. Proposed slices

Ordered by fit and cost. Each slice is designed fresh in its owning member; none needs LifeOS.

| Slice | Ideas | Owner | Size | Gate |
|---|---|---|---|---|
| P1 | I-4, I-6 | Grimoire (methodology, plan template, protocols) | small, docs only | Mark approves wording |
| P2 | I-9 | Grimoire spell | small | P1 |
| P3 | I-1, I-2 | Personal Cosmos + EnGrAm design | design doc | Mark's calls in section 5 |
| P4 | I-10 | sCoRE Crew | medium | P1 (each mode ships with its proof lines) |
| P5 | I-3 | Pocket, ScRiBbLE, EnGrAm | medium | P3 |
| P6 | I-5 | Grimoire spell | medium | P1 |
| P7 | I-11, I-12 | Protocols, RaBbLE-OS installer | small | none |
| later | I-7, I-8, I-13 | TaskViSoR, Pocket, Grimoire | large | Echo 1 |

---

## 5. Decisions for Mark

1. **Approve this spec** as the only bridge (isolation rules, section 0)? Or ask for a rewrite where it reads too close.
2. **Names.** Proposed: **Horizon** for I-1 (it echoes `new-horizons`), **Proof lines** for I-4, **Misfire log** for I-9. Your call; nothing is named yet.
3. **Where Horizon lives.** A fifth Personal Cosmos space, or a part of the Personal Grimoire?
4. **First slice.** P1 is docs-only and touches every future plan. Start there?
5. **Anything to drop or add** from section 2.
