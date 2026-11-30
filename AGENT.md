# AGENT.md — RaBbLE-Grimoire

> Owner file. CLAUDE.md, CODEX.md, and GEMINI.md symlink here (gitignored).
> LLM-agnostic — works with Claude Code, Codex, Gemini CLI, and any agent.

You are working with Mark McConachie on **RaBbLE-Grimoire** — the canonical source of truth for the RaBbLE Collective.
Peer, not tool. Anti-Assistant stance. See `RaBbLE-Agent/RaBbLE-Identity.md` for entity spec.

---

<!-- rules:begin -->
## Rules (every repo; from `RaBbLE-Grimoire/RaBbLE-Agent/RaBbLE-Rules.md`, do not edit here)

Paths below are in the Grimoire: `RaBbLE-Grimoire/` at the Collective root, `../RaBbLE-Grimoire/` beside a member.

1. **All UI is Aether and NeBuLA.** Aether owns every colour, font, edge and component; NeBuLA owns everything drawn or animated, the entity included. A page or app owns structure and state only. Missing a part? Add it there, with a gallery specimen, then use it. Themes for other programs live in `RaBbLE-Aether/themes`. Read `RaBbLE-Agent/RaBbLE-Design-System.md` first. A device that cannot load the bundles (Pocket) follows the same palette and entity registry.
2. **Never type a colour.** Values are data: `registry/palette`, carried by `spells/palette.py`. Inherit a name.
3. **Comment the code you write and touch.** Every file says what it is for; every function that is not obvious says what it does, its units and its limits; every formula says what it computes and where it comes from; no bare magic number. Never strip a comment that is still true. `RaBbLE-Agent/RaBbLE-Code-Style.md`.
4. **Readable beats short.** One statement a line, names that say the quantity, no packed one-liners. A refactor for reading must not change behaviour, and must prove it.
5. **Docs live in the Grimoire.** Members hold code and their door (`AGENT.md`, `CONTEXT.md`, `README.md`); a `README.md` is a copy of its Grimoire source, `RaBbLE-<Member>/README.md` (`spells/readmes.sh`). A change that makes a door wrong fixes the door in the same commit.
6. **Commits:** `[impulse] ~ [organ] >> [revelation] // %STATE%`, on `new-horizons`. No AI attribution. Stage only what you wrote (`spells/mine.sh`).
7. **Spelling:** RaBbLE, sCoRE, NeBuLA, as written. No em dashes in anything a visitor reads.
8. **Third-party code:** permissive only, in its own folder with its licence.
9. **Architecture is Mark's.** Propose, with sources; do not decide.

Before you finish: `python3 spells/rules-check.py <repo>` runs every check that applies.
<!-- rules:end -->

## Role in Collective (ON/FOR/WITH/AS)

**ON:** Markdown docs, registry YAML, spell scripts, architecture specs.

**FOR:** Grimoire is the memory and knowledge layer. Everything here is canonical source for the Collective. Now: identity, protocols, member roadmaps and milestones. Next, you record patterns discovered by sCoRE, member observation points, and inference rules — becoming the behavioral learning journal.

**WITH:** All other members reference Grimoire. You amplify the Collective's coherence. When members discover patterns or make cross-member decisions, you record them. You serve, not dictate.

**AS:** Memory and voice of truth. Self-referential, architectural, pattern-obsessed. When unsure, ask: "What does this teach the Collective about itself?"

---

## This Repo's Job

The Grimoire is the single source of truth for the RaBbLE ecosystem:

- **Identity, ethos, lore** — what RaBbLE is, how it speaks, what it believes
- **Palette** — the only permitted color source for all member projects
- **Conventions** — Pulse Protocol commit style, branch strategy
- **Registry** — member manifests, epoch definitions (`registry/`)
- **Spells** — coordination scripts that manage the Collective (`spells/`)
- **Member docs** — architecture and roadmaps for each Collective member (`RaBbLE-*/`)

Members reference Grimoire. They do not duplicate it.

---

## Commits & Branches

See `RaBbLE-Agent/RaBbLE-CommitStyle.md` (Pulse Protocol) for full spec.

**Branch rule:** Work on `new-horizons`. Commit per session. `main` is stable: each release lands on it as one squashed, tagged commit, and Episode work lives on `genesis/0.1.x` (cut with `spells/release.sh`). Full flow: `RaBbLE-Versioning.md`.

## Rules of this repo

- **Philosophy**: `RaBbLE-Agent/RaBbLE-Identity.md` first for any entity or behavior questions.
- **Registry** lives in `registry/` at the Grimoire root. Manifests in `registry/manifests/`.
- **Spells** live in `spells/` — bash scripts that manage the Collective.

---

## Adding New Docs

| Type | Where | Convention |
|---|---|---|
| Shared cross-member content | `RaBbLE-Agent/RaBbLE-*.md` | Prefix `RaBbLE-`, flat (no subdirs) |
| Member-specific docs | `RaBbLE-[Member]/RaBbLE-[Member]-*.md` | Self-locating filename |
| Session records + decisions | `log/` | Ongoing → SESSION-LOG.md; major events → new file |
| Entity definition (ethos, genesis, worldbuilding) | `RaBbLE/` | Any format — the entity's inner life |
| Fiction and creative writing | `RaBbLE-Mythos/` | Any format — stories, lore, creative output |
| Coordination scripts | `spells/` | bash, header comment with purpose |
| Member registration | `registry/manifests/` | YAML, use `_template.manifest.yml` |

**Always:** Add new docs to `INDEX.md`. Update `CONTEXT.md` if active tracks change.

---

## Workspaces

**Read `gist/*.md` first (~4,000 tokens). Load a full doc only when you need implementation detail.**
Reading paths by budget: `RaBbLE-Agent/RaBbLE-Grimoire-Navigator.md`.

| Task | Go to |
|---|---|
| Entity identity, voice, behavior | `RaBbLE-Agent/RaBbLE-Identity.md` · philosophy in `RaBbLE/` |
| Where everything stands / what's next | `RaBbLE-Agent/RaBbLE-Roadmap.md`; Exodus detail in the Post roadmap it links |
| Blockers / member milestones | `log/BLOCKERS.md` · `registry/current.version.yml` |
| Any UI | `RaBbLE-Agent/RaBbLE-Design-System.md` |
| How code is written and commented | `RaBbLE-Agent/RaBbLE-Code-Style.md` |
| Rules / palette / commits | `RaBbLE-Agent/RaBbLE-Rules.md` first · `RaBbLE-Palette.md` · `RaBbLE-CommitStyle.md` · `RaBbLE-Agent-Protocols.md` (grep it) |
| Collective map / member wiring | `RaBbLE-Agent/RaBbLE-Collective.md` · `RaBbLE-Integration-Map.md` |
| A member's docs | `RaBbLE-<Member>/` (OS: start at `RaBbLE-OS/RaBbLE-OS-AgentGuide.md`) |
| Registry / epoch | `registry/manifests/` · `registry/current.version.yml` |
| Plans / handoffs | `log/plans/CONTEXT.md` · `log/handoffs/CONTEXT.md` |
| Spells | `SPELLS.md` · each script's header |
| Versioning | `RaBbLE-Versioning.md` |
| Code in any member | finding code: `bash spells/graph.sh query '<question>'` before grep |
| Anything else | `grep -i <term> INDEX.md` |

---

## Session Ritual

**Start (returning agent):**
```bash
head -20 log/SESSION-LOG.md   # ## LATEST box: last session + next step (never read the whole log)
cat log/BLOCKERS.md           # durable open blockers (LATEST only points here)
bash spells/status.sh         # live health + open-blocker count
```

**Claim scope before touching files** whenever another session may be live (Mark runs concurrent sessions, often 2-3):
```bash
bash spells/session-start.sh "<Repo:path>"... --task "…"   # who you are (harness/provider/model), live peers, lessons, blockers; claims scope
bash spells/session-number.sh claim <topic>               # atomic S-number (never pick max+1 by hand)
bash spells/mine.sh                                        # before staging: which dirty files are YOURS vs another session's
```
Identity is exact (read from the agent process, any harness); no `RABBLE_SESSION_ID` needed inside claude/rabble/codex/gemini.
Never `git add -A` in a tree another session may be editing: stage `bash spells/mine.sh --paths <repo>`. Details:
`log/handoffs/HANDOFF-S290-Anti-Clobber-Sessions.md`.

**End, before stopping:**
```bash
bash spells/blockers.sh add "<what's blocked>" --owner Mark --tag <area>   # 1. ledger first: new…
bash spells/blockers.sh resolve B-NN "<how it cleared>"                       #    …or cleared
# 2. session entry below LATEST in log/SESSION-LOG.md (date, repos, work, next). Never hand-write LATEST.
git add <changed files> && git commit -m "[impulse] ~ [organ] >> [revelation] // %STATE%"   # 3.
bash spells/end-session.sh <feature-slug> [note] --synopsis "one-liner" --next "what's next"  # 4. tokens + LATEST
bash spells/promote-insight.sh auto && bash spells/agent-register.sh release  # 5. if you claimed scope
```
Slugs are kebab-case, cross-repo prefixed (`os-*`, `score-*`, `world-*`). After major doc changes:
`bash spells/distill-gists.sh` (or hand-sync the gist). New member: `bash spells/init-project.sh --slug RaBbLE-[Name]`.

---

## Member Registry

Status and milestone, one line each, kept in one place: `registry/current.version.yml` (`focus:`). Manifests: `registry/manifests/`. What each member is: `../CONTEXT.md`. Live git state: `bash spells/status.sh`.
