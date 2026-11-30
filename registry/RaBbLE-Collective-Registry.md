# RaBbLE-Collective-Registry.md

```
transcribe ~ grimoire >> registry structure documented // %REGISTRY_LOCKED%
```

> **One-line overview:** The registry lives in `RaBbLE-Grimoire/registry/` — one manifest per member, epoch definitions, and the docs propagation reference.

---

## Where Things Live

```
RaBbLE-Grimoire/           ← the Grimoire IS the registry home
├── registry/
│   ├── CONTEXT.md                      ← this workspace guide
│   ├── RaBbLE-Collective-Registry.md   ← this document
│   ├── current.version.yml             ← active position (Echo, Episode, focus)
│   └── manifests/
│       ├── _template.manifest.yml      ← copy to register a new member
│       ├── RaBbLE-sCoRE.manifest.yml
│       ├── RaBbLE-OS.manifest.yml
│       ├── RaBbLE-Frontend.manifest.yml
│       └── RaBbLE-WEB.manifest.yml
├── spells/
│   ├── status.sh          ← health dashboard + episode alignment
│   ├── setup.sh           ← clone + wire all registered members
│   └── init-project.sh    ← scaffold a new member
└── RaBbLE-Agent/                ← canonical docs consumed by all members
```

---

## Manifest Format

Each member is declared in `manifests/RaBbLE-{Name}.manifest.yml`:

```yaml
name: RaBbLE-[Name]
slug: RaBbLE-[Name]
description: "One-line project description"
role: substrate | server | frontend | tooling | experimental

repo: https://github.com/RaBbLE-Collective/RaBbLE-[Name].git
branch: main
worktree_root: ~/RaBbLE-Collective/RaBbLE-[Name]

phase: 0
epoch: 0
status: active | scaffold | dormant | experimental | deprecated
release_track: lockstep | independent   # lockstep = works on the active_branch in current.version.yml; independent = sandbox/archive
palette_version: "1.0"
entity_embedded: true
pulse_protocol: true
```

---

## Registering a New Member

```bash
bash spells/init-project.sh --slug RaBbLE-[Name] --role [type]
```

This scaffolds the repo with AGENT.md, CONTEXT.md, and workspace structure, then adds a manifest entry. Manual step: add the member to `AGENT.md` Member Registry table and push the new repo to GitHub.

---

## Position file

`current.version.yml` holds the active position: the Echo, the Episode (version line), the active branch, the exit condition, and each member's milestone under `focus:`. Releases are cut with `spells/release.sh` and recorded in `registry/releases/`; there is no separate epochs directory or archive. When an Episode opens, update `current.version.yml` in the same commit as the change that opens it.

---

## Propagation — decided: reference, don't duplicate (S105)

There is **no doc-push mechanism**. The Grimoire holds all knowledge and members
reference it **directly** — they never carry a copied or linked grimoire. A member's
`AGENT.md` / `CONTEXT.md` point at Grimoire entries (e.g.
`~/RaBbLE-Collective/RaBbLE-Grimoire/RaBbLE-Agent/RaBbLE-Palette.md`) to establish working
state, and member-specific documentation lives **in** the Grimoire under `RaBbLE-<Member>/`.

The former `sync-grimoire.sh` and the `grimoire_sync` / `grimoire_path` manifest fields
are retired. (Submodule / published-package options were considered and rejected: a single
referenced source of truth keeps entropy lowest.)

---

```
transcribe ~ grimoire >> registry crystallized // %REGISTRY_LOCKED%
```
