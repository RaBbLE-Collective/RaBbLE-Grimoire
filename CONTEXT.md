# CONTEXT.md — RaBbLE-Grimoire

```
transcribe ~ grimoire >> context established // %CONTEXT_LOCKED%
```

```
echo: 0 | episode: 1 (Genesis) | status: active
version: v0.1.1 · Episode 1 Genesis (0.1.x, invite-only gated preview); members carry semver and plan by milestone (the air date is retired)
```

---

## What we are building

The RaBbLE-Grimoire is the canonical source for the RaBbLE ecosystem — a single source of truth for identity, ethos, lore, technical patterns, protocol contracts, versioning, and conventions across all member projects. Grimoire also includes spells (scripts) that generate LLM context files, manage the member registry, and synchronize conventions across repos.

Every design decision, character trait, protocol schema, and technical pattern lives here first; member repos reference it, never duplicate it.

## What good looks like

- Each `RaBbLE-*/` section has complete, accurate docs for its member project
- `RaBbLE-Agent/` is flat — all files named `RaBbLE-*.md`, no subdirectories
- All docs prefixed with their section (`RaBbLE-OS-`, `RaBbLE-sCoRE-`, etc.) so they are self-locating without folder context
- `INDEX.md` is always current — every document is reachable from it
- Visual assets live in `RaBbLE-Aether/assets/`, not scattered across member sections
- A new contributor can orient fully by reading this file → `INDEX.md` → `RaBbLE-Versioning.md` → `RaBbLE-Agent/RaBbLE-Identity.md`

## What to avoid

- Project-specific content in `RaBbLE-Agent/` — move it to the correct `RaBbLE-*` section
- Duplicate docs across the Grimoire and member repos — the Grimoire publishes, members reference
- Stale paths in `INDEX.md` or `CONTEXT.md` after any rename or restructure
- Owning visual assets here — SVG, logos, and icons belong in `RaBbLE-Aether/assets/`
- Committing without reading `RaBbLE-Agent/RaBbLE-CommitStyle.md` first
- Adding subdirectories to `RaBbLE-Agent/` — use the `RaBbLE-` prefix to provide context instead

---

## Structure

| Path | What it holds |
|---|---|
| `RaBbLE-Agent/` | Agent-facing shared docs: identity, palette, commit style, protocols, roadmap, templates |
| `RaBbLE/` | Entity definition layer — Ethos/, Genesis/, Worldbuilding/ — philosophy, creation mythology, visual world |
| `RaBbLE-Mythos/` | Short stories and creative writing — fiction set in RaBbLE's world |
| `registry/` | Member manifests, epoch definitions — ecosystem infrastructure |
| `registry/manifests/` | One YAML file per member repo |
| `registry/current.version.yml` | Active epoch definition and exit conditions |
| `spells/` | Bash scripts: setup, status, sync, init-project, install-theme |
| `RaBbLE-Versioning.md` | Semver per member, the release flow (`new-horizons` → `genesis/0.1.x` → `main`), Genesis, release records |
| `INDEX.md` | Full index of all grimoire documents |

## Active Tracks

Not kept here. Members and milestones: `registry/current.version.yml`. Last session and next: `head -20 log/SESSION-LOG.md`. Blockers: `log/BLOCKERS.md`. Plans: `log/plans/CONTEXT.md`. A table of those on this page went stale four months running (`RaBbLE-Collective/RaBbLE-Grimoire-Context-History.md`).

## Reading Order for a New Session

1. `head -20 log/SESSION-LOG.md` — ## LATEST box only (current state + blockers, ~75 words)
2. This file — active tracks and structure
3. `INDEX.md` — what's in the Grimoire
4. `RaBbLE-Versioning.md` — the versioning model before writing anything
5. `RaBbLE-Agent/RaBbLE-Identity.md` — who RaBbLE is
6. `RaBbLE-Agent/RaBbLE-Palette.md` — what RaBbLE looks like
7. `SPELLS.md` — how Grimoire distributes its authority to member repos
8. `RaBbLE-Agent/RaBbLE-Roadmap.md` — what's being built (Collective-level scope)
