# Prior Art: LifeOS ideas for the Collective (behaviour spec, S354, 2026-11-27)

```
transcribe ~ grimoire >> prior-art ideas from LifeOS, spec only, implementation kept clean // %PRIOR_ART_SPEC%
```

> **Status:** 🔵 spec reviewed by Mark (S354: "reads relatively well"), names ruled, nothing built. P1 is next, in a fresh session: `log/handoffs/HANDOFF-S354-P1-Wards.md`.
> **"Prior art"** is the patent and licensing term for existing work that already shows an idea. Naming LifeOS as prior art records where the ideas were first seen, which is what keeps a later RaBbLE design honest about its lineage.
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

### I-1. Horizons: the stated ideal against the observed now — strong

**Behaviour.** The Pair keeps a short, living statement of what the human is reaching for: purpose, a few goals, the problems in the way, the bets they are making. For each area of life the entity holds two things: where the human says they want to be, and where the evidence says they are. The gap between them is the thing RaBbLE works on, between conversations as well as during them.

**Why it fits.** RaBbLE is a behavioural learning engine: observe, find patterns, infer intent, act. Intent inference has nothing to aim at without a stated ideal. This gives sCoRE a target, and makes "infer intent" mean "infer which part of the horizon this moment serves."

**Lands in.** The Personal Cosmos, which holds everything that is one human's: their Grimoire, Horizons, EnGrAm, ScRiBbLEs, BaBbLE, Xperimental and rablets. Horizons are the Pair's own space there, linked both ways to Grimoire pages and EnGrAm traces, so a habit entry or a note can point at the horizon it serves. Grimoire roadmap and goal items link to the horizon they serve (section 5, decision 3). sCoRE reads it when routing intent. The human writes and approves it; the entity proposes edits and never writes it alone (matches the Personal Grimoire rule: "the human approves what enters").

### I-2. Freshness and the check-in — strong

**Behaviour.** Every claim in a Horizon carries when it was last confirmed. When a claim is old, or when observed evidence disagrees with it (activity, captures, Pocket conversations), the entity drafts a correction and asks the human to ratify it. It never silently rewrites what the human said about themselves.

**Why it fits.** This is the learning loop made visible and consensual. It is also the Anti-Assistant stance: a peer who notices "you said X in August, you have been doing Y since" and says so.

**Lands in.** sCoRE (detects drift), Pocket and World (where the check-in is asked), EnGrAm (stores the evidence). The Grimoire's self-healing doc already does this for docs; this is the personal version.

### I-3. Quick state capture — good

**Behaviour.** The human can log how they are in a few characters or a few words: mood, energy, sleep, movement and similar, each on a small scale. A quick check-in costs seconds and builds a time series the entity can learn from.

**Why it fits.** EnGrAm already has a `habit_entry` item type. Pocket's voice is the natural surface ("energy three, walked today").

**Lands in.** Pocket and ScRiBbLE capture, EnGrAm storage. RaBbLE picks its own dimensions and shorthand.

### I-4. Wards: done-criteria before the work, each with its own disproof — strong

**Behaviour.** Before non-trivial work starts, write down what done looks like as short statements that can each be checked on their own, and for each, the check that would show it is *not* true. The direction is confirmed with Mark before building. The work is judged against those statements, not against how it feels.

**Why it fits.** The Collective already has epoch gates with exit evidence. This pushes the same habit down into every plan and handoff, where most drift happens (S353 found three idle models and three proportion sets coexisting).

**Name (Mark, S354):** **Wards.** Each ward guards one thing "done" means and names the check that would break it.

**Lands in.** P1 (section 4).

### I-5. One front door for every judgment — good

**Behaviour.** Every test, eval and model-as-judge in the system runs through one place. Cheap literal checks run first and gate the expensive judged ones. A check that could not run is reported as not run, never as passed. Nothing visual or written is delivered on the maker's own say-so.

**Why it fits.** The Collective has scattered checks: spell tests, Playwright captures, golden frames, the registry validator, capability benchmarks. One front door makes "is it done?" answerable the same way everywhere.

**Lands in.** A Grimoire spell plus a short protocol section in `RaBbLE-Agent-Protocols.md`. sCoRE's capability benchmarks would report through it later.

### I-6. Misses sharpen the wards — strong

**Behaviour.** When Mark rejects something that passed every check, that is the most useful signal the system gets. In the same session, name the check that would have caught it and add it. The system improves by adding checks, not by growing its prompts.

**Why it fits.** Cheap, cultural and immediate. It also stops AGENT.md and the gists from bloating, which the S322 context diet worked to undo.

**Lands in.** P1 (section 4).

### I-7. One append-only record of what happened — later

**Behaviour.** Every meaningful action across the system lands once in one append-only record. Other views (logs, status pages, summaries) are computed from it. A past failure can then be rebuilt and replayed with a fix in place, so the fix is proven against the real miss. Anything missing from the record is treated as unknown, not as "did not happen."

**Why it fits.** RaBbLE today has SESSION-LOG, DECISIONS, BLOCKERS, crew logs, token ledgers and git, each kept by hand. TaskViSoR (visual state observer) is named and not built; this would be its substrate.

**Lands in.** A TaskViSoR or EnGrAm design question. Not before Echo 1.

### I-8. Severity routing for what the entity notices — later

**Behaviour.** Everything that runs in the background reports events in one shape. A regular tick sorts them by severity: interrupt the human now, hold for a digest, or show quietly on a status surface. Only a few kinds of event are ever allowed to interrupt.

**Why it fits.** Expression is meant to be "ambient and ongoing, not transactional." This is the rule for when ambient becomes a tap on the shoulder. Pocket is the obvious interrupt surface.

**Lands in.** TaskViSoR and Pocket. Pairs with I-7.

### I-9. The feedback ledger: murmurs, ripples and wishes — good

**Behaviour.** A complaint, bug, wish or bit of praise can be filed in one line during any session, with its context captured automatically, and triaged later. Filing costs nothing, so it actually happens.

**Names (Mark, S354).** Signals sort by how deep they run and which way they point:

| | Negative | Positive |
|---|---|---|
| **Murmur**: a quick gut reaction | **GruMbLE** | **ChuCkLE** |
| **Ripple**: a felt frustration or elation that spreads | **TreMbLE** | **SpaRkLE** |

Ripples are triaged before murmurs. A TreMbLE usually earns a ward (I-6); a SpaRkLE marks something to protect and build on.

**WhimPuLsEs (Mark, S354)** are the third signal: wishes, a whim with a push toward change. Murmurs and ripples look back at something that happened; a WhimPuLsE pushes toward something that does not exist yet. Each WhimPuLsE is typed with the Pulse Protocol impulse it would become, and links to what it came from:

| Typed | Usually born from |
|---|---|
| `mend` | frustration, often repeated TreMbLEs: "I wish it would just…" |
| `spark` | elation, a SpaRkLE: "more of this, and could it also…" |
| `harmonize` | "this should be tidier" |
| any other | a Horizon, with no reaction behind it |

**Pending versus done.** A WhimPuLsE is a change someone wants; a commit's impulse is a change that was made. The separate name keeps the two from being confused. When a WhimPuLsE is granted, its commit carries the same impulse and names the log entry, so a TreMbLE traces to a `mend` WhimPuLsE to a `mend` commit. Typing carries weight the name does not: a `mend` WhimPuLsE with repeated TreMbLEs behind it is serious, whatever "whim" suggests. An accepted WhimPuLsE bigger than one change graduates into a Horizon, a roadmap item or a slice.

**The whole ledger (Mark, S354): the Pulse log.** Entries feed Pulse Protocol commits: a `mend` that resolves a TreMbLE names it, a `spark` that builds on a SpaRkLE names it. LifeOS also has a "Pulse" (a dashboard); the meanings differ and RaBbLE's Pulse Protocol is its own, so the overlap is accepted.

"Misfire" was dropped because it only names failure, and murmurs also carry wishes and praise.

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

### I-14. Skills worth rebuilding — good

LifeOS ships about a hundred skills. These are the ones whose *job* is general and worth having in RaBbLE. Each line is the whole brief: what the skill is for. Rebuild each from its line in RaBbLE's voice. Where a line names a method (Five Whys, Iceberg model), that method is public and decades older than LifeOS; learn it from its own sources, not from LifeOS. I read the skills' one-paragraph summaries only, not their bodies.

**Thinking (Crew modes, see I-10)**

| Job | Brief |
|---|---|
| Debate | Several agents with different briefs argue a question over a few rounds, disagree for real, and the transcript is shown. Ends with the best path and where they still disagree. |
| Attack | Agents break a plan into its claims, attack each, steelman the plan, then rank the weaknesses by severity with a fix for each. |
| First principles | Break a problem down to what is physically or logically fixed, label everything else as a soft limit or an assumption, and rebuild the answer from the fixed parts. |
| Systems view | Explain a recurring problem by its structure: feedback loops, known system patterns, and the points where a small push changes the most. |
| Root cause | Investigate a failure without blame using standard methods (Five Whys, fishbone, fault tree) until the cause is a system, not a person. |
| Scientific method | Fix the goal before looking at evidence, hold several hypotheses that could each be wrong, and gather the cheapest evidence that tells them apart. Scales from a ten-minute debug to a real investigation. |
| Many angles | Look at the same problem several times, each time through a different lens, to find requirements and edge cases no single pass shows. |
| Zoom | Hold one question fixed and look at it close up, then from far out, then reconcile the two; surfaces scope mistakes. |
| Smarter solver | Ask how a far more capable mind with none of our habits would approach a large problem, and turn each difference into a change we can make. |
| Diverge | Produce several genuinely different candidate ideas in one pass and pick the strongest, instead of one safe idea. |
| Harmony check | Read a set of rules, plans or members, find where they reinforce, duplicate or fight each other, and recommend changes. Read-only. |

**Reading and research**

| Job | Brief |
|---|---|
| Research | Search the web with several agents at a chosen depth. Every claim carries a working link and a confidence mark. |
| Extract | Pull the ideas that are actually new out of a long source (video, podcast, article), ranked, with at least one contrarian take. |
| Bias check | Check a source and the studies it cites for skewed data, conflicts of interest and misleading framing. |
| Frontier map | For a topic, say what the old consensus was, what most people think now, and where the leading thinkers are heading, with links. |
| Papers | Search and summarise recent academic papers by topic or id. |

**Making and keeping the Collective healthy**

| Job | Brief |
|---|---|
| Simplify | For a file, tool or subsystem, map everything that depends on it, label each part as needed, duplicated, dead or over-built, and cut only what no dependent needs, proven by a before-and-after check. |
| Over-instruction audit | Read an instruction file (AGENT.md, a prompt) and ask of each rule whether a more capable model would make it unnecessary; mark each to cut or keep. Natural partner to the context diet. |
| Context trim | Shrink an always-loaded file with the human approving each cut: drop what is stale, merge what repeats, move what belongs elsewhere, never lose a directive. |
| Threat model | Map where the sensitive data is, where the trust boundaries are and what happens if each piece is compromised, kept as a scored risk register. Defensive, own systems only. |
| Property tests | Strengthen tests by stating rules that must hold for all inputs and letting a tool hunt for counterexamples. |
| Taste calibration | Show the human a batch of real outputs, collect a score for each, and tune the judge in I-5 until it agrees with the human. |
| Skill gaps | Read recent work and frustration signals and suggest which new skill or spell would help most. |
| Teach me | Explain the fundamentals of what is going on in a project, check understanding with questions, and remember what was missed. |
| Diagram | Sketch an idea as a hand-drawn diagram on a live canvas. |
| Voice check | Find the patterns that make writing read as machine-made and rewrite them out, keeping the author's voice. |

**Proving a rebuilt skill (Mark, S354).** Once a RaBbLE skill exists, A/B it against the original LifeOS skill on the same tasks. If the original wins clearly and at once, Mark decides between integrating it directly or porting it more closely. The test is set up so it does not taint the rebuild:

1. A separate evaluating agent installs and runs the original skill as a black box. It is the only agent that touches LifeOS for the test.
2. Both skills get the same inputs. Outputs are judged blind (the judge does not know which is which), against wards written before the run, plus Mark's own scores.
3. The implementing agent sees scores and its own skill's failures only, never the original's outputs or text. Improvements come from its own misses, not from imitation.
4. **Integrate directly:** allowed, because LifeOS is MIT (Dependency Policy, Tier 1). The skill goes into its own third-party directory, keeps its MIT notice and gets a NOTICES entry. It stays recognisably the original and is never mixed into RaBbLE-written files.
5. **Port more closely:** that is no longer clean-room. Mark rules on it per skill, and the ported files carry the MIT notice too.

**Not carried:** skills tied to one person's life or services (local health data, restaurants, finances, specific shops and feeds), macOS-only skills, and LifeOS's own upkeep skills. **Fabric** (the author's separate prompt library, also MIT) is out of scope here; if wanted, it gets its own spec under the same rules.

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
| P1 | I-4, I-6 | Grimoire docs (list below) | small, docs only | Mark approves wording |
| P2 | I-9 | Pulse log spell in the Grimoire, plus one line in `RaBbLE-CommitStyle.md`: a commit may name the Pulse log entry it answers | small | P1 |
| P3 | I-1, I-2 | Horizons as a Cosmos space + EnGrAm links; bring `RaBbLE-Personal-Cosmos.md` up to Mark's S354 definition (the Cosmos is everything that is one human's); add horizon links to the roadmap and goal templates | design doc | P1 |
| P4 | I-10 | sCoRE Crew | medium | P1 (each mode ships with its proof lines) |
| P5 | I-3 | Pocket, ScRiBbLE, EnGrAm | medium | P3 |
| P6 | I-5 | Grimoire spell | medium | P1 |
| P7 | I-11, I-12 | Protocols, RaBbLE-OS installer | small | none |
| P8 | I-14 | sCoRE Crew (thinking) and Grimoire spells (upkeep), one skill per slice, each A/B tested against its original | medium each | P1 |
| later | I-7, I-8, I-13 | TaskViSoR, Pocket, Grimoire | large | Echo 1 |

**P1 covers these docs** (all in the Grimoire; nothing in member repos):

1. `RaBbLE-Agent/RaBbLE-Development-Methodology.md`: a new "Wards (Adopted)" section beside Drift Prevention: what a ward is, when work needs them (anything past a one-line fix), and that direction is confirmed with Mark before building.
2. `RaBbLE-Agent/RaBbLE-DocTemplates.md`: it has AGENT.md and CONTEXT.md templates but **no plan or handoff template**. Add both, each with a `## Wards` section (one line per ward, the check that breaks it, and its state: holds, broken, not checked).
3. `RaBbLE-Agent/RaBbLE-Agent-Protocols.md`: two rules. A ward that could not be checked is reported as not checked, never as holding. When Mark rejects work that held every ward, name and add the ward that would have caught it, in the same session (I-6).
4. `log/plans/CONTEXT.md` and `log/handoffs/CONTEXT.md`: one line each saying new plans and handoffs carry Wards.
5. Regenerate gists (`spells/distill-gists.sh`) so every agent sees the rule.

Existing plans are not retrofitted; they gain wards when next touched.

---

## 5. Decisions for Mark

| # | Decision | Ruling |
|---|---|---|
| 1 | Is this spec the only bridge? | ✅ S354: yes, it "reads relatively well". Port the best skills (added as I-14), then A/B them against the originals (I-14, "Proving a rebuilt skill"). |
| 2 | Names | ✅ S354: **Horizons**, **Wards**; signals **Murmur** (GruMbLE, ChuCkLE) and **Ripple** (TreMbLE, SpaRkLE). |
| 6 | Wishes: concept and name | ✅ S354: **WhimPuLsE**, typed with the commit impulses (`mend`, `spark`, `harmonize`, ...) |
| 7 | Name of the whole ledger | ✅ S354: **Pulse log** |
| 3 | Where Horizons live | ✅ S354: their own Cosmos space; Grimoire roadmap and goal items link to them. |
| 4 | First slice | ✅ S354: P1, docs first, in a fresh session clean of LifeOS context. |
| 5 | Drop or add ideas | ✅ S354: add the best skills (I-14). |

**Decision 3, ruled (Mark, S354): Horizons get their own space in the Cosmos.** The Personal Grimoire is a manual: what the human knows, has learned and has built, mostly settled. Horizons are aims: what the human wants, checked against evidence, going stale and re-confirmed, read by sCoRE on nearly every turn. The Cosmos then has three tenses: **EnGrAm** is what happened, the **Grimoire** is what is known, **Horizons** are what is wanted.

**Links run from the Grimoire to Horizons.** A roadmap or goal item in a Grimoire names the horizon it serves, so project-shaped aims stay with their docs while life-shaped aims (health, relationships, money) need no page to hang from. In the Collective Grimoire the same pattern applies: a member's roadmap and goal items link to their horizons.
