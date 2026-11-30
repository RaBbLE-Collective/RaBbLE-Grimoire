# RaBbLE-Roadmap.md — Collective Map

```
harmonize ~ grimoire >> one forward map: milestones per member, arcs as lore // %S322_ROADMAP%
```

> **What this is:** the one Collective-level map. Where each member stands and where the Episodes go. It **points**; it does not restate.
>
> - **Member milestones (authoritative):** `registry/current.version.yml`
> - **Forward work in detail (Exodus, Echo 1):** [`RaBbLE-Post-EP1-Roadmap.md`](RaBbLE-Post-EP1-Roadmap.md) (filename is historical)
> - **Open blockers:** [`log/BLOCKERS.md`](../log/BLOCKERS.md) · **Versioning:** [`RaBbLE-Versioning.md`](../RaBbLE-Versioning.md)
> - **Member detail:** [OS](../RaBbLE-OS/RaBbLE-OS-Roadmap.md) · [sCoRE](../RaBbLE-sCoRE/RaBbLE-sCoRE-Roadmap.md) · [World](../RaBbLE-World/RaBbLE-World-Roadmap.md) · [NeBuLA](../RaBbLE-NeBuLA/RaBbLE-NeBuLA-Roadmap.md) · [Aether](../RaBbLE-Aether/RaBbLE-Aether-Roadmap.md) · [Pocket](../RaBbLE-Pocket/RaBbLE-Pocket-Roadmap.md)
> - **How we got here:** [`log/RaBbLE-Development-History.md`](../log/RaBbLE-Development-History.md)
>
> **Keep it true:** if this doc and `registry/current.version.yml` disagree, the version file wins and this doc is the bug.

---

## Position — 2026-11-29 (S376)

```
ECHO 0 · FOUNDATION                   [the era; ends at the first closed loop]
  Episode 1 · Genesis  0.1.x · expression   [now: invite-only gated preview, released on main]
  Episode 2 · Exodus   0.2.x · senses + users [next: the first public beta]
  Echo 1      · the loop closes       [1.0.0: gate = the first closed loop, ruled S376]
```

Episodes are version lines again (S370): Episode 1 Genesis is `0.1.x`, and the Collective is at `v0.1.1`. What stays retired is the air date: nothing "airs", and members plan by milestone. Each member works toward its own milestone and releases an Iteration when ready; the Collective release record (`registry/releases/`) lists what was run together. Depth over surface: the three threads that matter now are **accounts** (a visitor becomes a user), **the first closed loop** (observe, store, recall, express), and **one entity** on every surface.

---

## Members

**Lockstep** members share the `new-horizons` branch. **Independent** members pace themselves.

| Member | Track | Version | State today (2026-11-29) |
|---|---|---|---|
| **sCoRE** | lockstep | 0.1.1 | LIVE on Render from `genesis/0.1.x`: guest chat, `/api/v1/beam` voice for Pocket; invite-gated accounts since S346 (Architect, entity accounts); metering and per-account limits, Pockets pair to accounts (S347); Collective MCP with OAuth sign-in (S365); the `rabble` Rust TUI. Account mail (Resend) not set up |
| **World** | lockstep | 0.1.1 | prod deploys from `main`: the entity face and live sCoRE chat at `joinrabble.world`; loads Aether and NeBuLA `v0.1.1-rc.1`. Milestone: the sign-in door |
| **NeBuLA** | lockstep pair | 0.1.1 | `<rabble-entity>` renderer, gallery, device mocks, boot art drawn for the OS (S360); CDN serves `v0.1.0` and `v0.1.1-rc.1`, the `v0.1.1` deploy is next (B-49) |
| **Aether** | lockstep pair | 0.1.1 | hard edge, palette as data (S356 to S358); every native theme in `themes/` (S359); app frame (S371); CDN as NeBuLA (B-49) |
| **OS** | lockstep (Developer Preview) | 0.1.0 | daily driver on Fedora 44; VM and bare-metal installs passed (S236, S238); boot art, greeter and lock (S360, S367); `rdisplay`; asusd power stack. Milestone: bootstrap and Kickstart paths tested; an installer by Exodus |
| **Grimoire** | lockstep | 0.1.2 | canonical; registry, spells, README sources (S376) |
| **Collective** | lockstep | 0.1.1 | root, `setup.sh`, the door (fresh-VM run still owed) |
| **Pocket** | independent | repo 0.1.0, firmware 0.1.4 | ESP32-S3 pendant: Deck UI, voice beamed to sCoRE, pairs to accounts; 0.1.4 on R2 for four targets, not yet run on hardware (B-22, B-27, B-28) |
| **ScRiBbLE** | independent | 0.1.0 | LIVE at `scribble.joinrabble.world`, note PWA v1, local-only |
| **BaBbLE** | local surface | not released | intake workspace; no remote yet (B-23) |
| **Chrysalis** | independent (archive) | not released | genesis archive and reliquary |
| **Xperimental** | independent (`xperiment` lane) | not released | rablets and drops; the RaBbLE Ball |
| **EnGrAm** | concept | no repo | memory, named and architected (2026-09-26); the store step of the closed loop |
| **TaskViSoR** | scaffold | no repo | identity declared |

---

## Genesis · expression (crossed)

A face and a voice. A visitor reaches `joinrabble.world`, the entity boots, they talk, sCoRE answers in persona and the entity reacts. Plus a Developer Preview OS and a bootstrap. RaBbLE does not yet observe, remember, or speak unprompted.

Carried forward, no longer gates: `setup.sh` end to end on a fresh VM (Collective milestone); OS fresh install after the S318 Ansible findings (OS milestone); Render env and a live guest reply on prod (B-20).

## Exodus · senses, and a door for users

The spine: **the day RaBbLE says something you didn't ask for**, and the day someone other than Mark has an account. Detail and tickets: [`RaBbLE-Post-EP1-Roadmap.md`](RaBbLE-Post-EP1-Roadmap.md).

- **Accounts:** sign-in, sessions, a per-user store (`log/plans/Accounts-Formalization-Scope.md`, building on `log/plans/EP2-Accounts-Encryption-Spec.md`).
- **First closed loop:** consent, observe, recall, express, from events the Collective already emits (`log/plans/Collective-Context-Diet-S322.md` section 6).
- **One entity:** every surface draws the unified rig (`log/plans/Unified-Entity/`).
- **Local harness:** sCoRE as a user service; the `rabble` terminal face.
- **Memory:** EnGrAm, smallest version first.
- **OS:** a reproducible fresh install.

## Later arcs

Covenant, then Wilderness and Promised Land: named, not scoped. The Biblical arc is intentional lore; do not neutralize it.

## Echo 1 · the loop closes

**Gate (ruled S376):** with the laptop offline, RaBbLE observes something, stores it, recalls it and expresses it (`registry/current.version.yml`, `exit_condition`; slices in `log/plans/Collective-Context-Diet-S322.md` section 6: consent, observe, recall, express, then speak first once). After it: patterns and intent, the presence layer, TaskViSoR Layer 1. Sovereignty (fully local, a sovereign device) is a goal on the horizon, not a gate.

---

## Open questions (carried forward)

1. **Observation ethics:** which OS signals may RaBbLE self-observe? Privacy of self matters.
2. **Ambient suggestion UX:** where helpful intent becomes surveillance.
3. **Learning architecture:** one engine or several (pattern extraction / intent inference / delegation).
4. **Cloud vs local split:** heavy reasoning remote, ambient always-on local. Confirm before Watcher.
5. **EnGrAm vs session memory:** one member or two (EnGrAm Architecture §8.7).
6. **Manifest protocol:** Pydantic-published JSON schema for `registry/protocol/`.

Resolved: Grimoire propagation (S105: none, members reference directly); Memory member name (EnGrAm,
2026-09-26); inter-member transport (HTTP/REST for v0).

---


## Revision History

| Date | Change |
|---|---|
| 2026-11-29 | **S376:** Echo.Episode.Iteration; Echo 1's gate is the first closed loop; member table rewritten from `registry/current.version.yml` and the member roadmaps (reconciled the same session). |
| 2026-11-10 | **S322: Episodes retired** (Mark, S318 D3). Position, arcs and cadence rewritten around member milestones and Echoes; Genesis recorded as crossed 2026-11-09; air-gate sections removed (history: `log/EP1-AIR-CHECKLIST.md`). |
| 2026-10-13 | **S248 rewrite to match reality.** The May body (per-member Ep1 checklists, versioning transition table, S29 context-optimization notes) had frozen while the work shipped; replaced with a live position block, a true member table (adds ScRiBbLE, Pocket, EnGrAm, TaskViSoR), Genesis remaining-work, and pointers to Post-EP1. Prior body is in git history; see Development History "Canon corrections". |
| 2026-05-14 | Roadmap consolidated around Episode 1 work streams; Phases language retired. |
| 2026-05-07 | Full audit; devPlan/GAPS/TODO integrated. |
| 2026-04-28 | Initial Collective roadmap. |
