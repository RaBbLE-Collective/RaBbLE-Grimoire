# RaBbLE-Collective reference

> Moved verbatim from the RaBbLE-Collective and Grimoire README in S372, when READMEs were cut to overview, quickstart and doc map. Content below was **not re-audited** during the move: check a command or version against the code before relying on it.

## Branch Convention

| Branch | Purpose |
|---|---|
| `new-horizons` | The working branch in every member: all daily work goes here. |
| `genesis/0.1.x` | The Episode line. Release candidates (`v0.1.z-rc.N`) and version tags (`v0.1.z`). Fixes only, cherry-picked from `new-horizons`. |
| `main` | Stable. One squashed commit per release, its tree equal to its `vX.Y.Z` tag. In RaBbLE-World a push to `main` deploys production. |
| `feature/*` | Optional short-lived branches, rebased onto `new-horizons` before merge. |

RaBbLE-Chrysalis (the archive) works on `main`. Full release flow: `RaBbLE-Grimoire/RaBbLE-Versioning.md`.

## Architecture

```
~/RaBbLE-Collective/                        ← this repo (Collective root)
├── setup.sh                       ← entry spell
├── AGENT.md                       ← canonical agent entry point for this root
├── CLAUDE.md → AGENT.md           ← gitignored symlink (auto-created)
├── CODEX.md  → AGENT.md           ← gitignored symlink (auto-created)
├── GEMINI.md → AGENT.md           ← gitignored symlink (auto-created)
├── RaBbLE-Grimoire/               ← knowledge layer (independent git)
│   ├── spells/setup.sh            ← wires all members + symlinks
│   ├── spells/sync-symlinks.sh    ← regenerates CLAUDE/CODEX/GEMINI symlinks
│   ├── spells/publish-cdn.sh      ← builds + deploys Aether/NeBuLA to subdomains
│   ├── registry/manifests/        ← member manifest YAMLs
│   └── gist/                      ← distilled orientation (~4,000 tokens)
├── RaBbLE-sCoRE/                  ← independent git
├── RaBbLE-OS/                     ← independent git
├── RaBbLE-World/                  ← independent git
└── RaBbLE-*/                      ← all gitignored by this repo
```

Member repos are independent git trees. This repo tracks only the root layer, and the Grimoire's setup script clones the rest.

## CDN Delivery

Aether and NeBuLA are served as versioned static bundles from their own subdomains (Cloudflare Workers):

| Asset | URL pattern | Live now |
|---|---|---|
| Aether CSS | `https://aether.joinrabble.world/<version>/aether.min.css` | `v0.1.1` (Genesis) |
| NeBuLA IIFE | `https://nebula.joinrabble.world/<version>/nebula.iife.js` | `v0.1.1` (Genesis) |

Version paths are immutable. Publishing runs from a local checkout, never from CI (each Worker serves the whole local `dist/`, every version path included): `bash RaBbLE-Grimoire/spells/cloudflare-ctl.sh deploy <aether|nebula> v<version>`. Background: `RaBbLE-Grimoire/RaBbLE-Aether/RaBbLE-Aether-Build-CDN.md`.

## Commit messages

Commits across the Collective use the Pulse format:
```
[impulse] ~ [organ] >> [revelation] // %SYSTEM_STATE%
```

Impulses: `spark` (new) · `harmonize` (cleanup) · `mend` (fix) · `transcribe` (docs) · `ingest` (deps) · `evolve` (epoch)

Full spec: `RaBbLE-Grimoire/RaBbLE-Agent/RaBbLE-CommitStyle.md`

## Grimoire: Structure

```
RaBbLE-Grimoire/
├── gist/                # Distilled orientation (also served at grimoire.joinrabble.world)
├── RaBbLE-Agent/        # Cross-member canon: identity, palette, commit style, roadmap, protocols
├── RaBbLE/              # The entity's inner life: ethos, genesis, worldbuilding, PRD
├── RaBbLE-Mythos/       # Fiction and creative writing
├── RaBbLE-Collective/   # Ecosystem-level plans: deployment, Cloudflare, membership, secrets
├── RaBbLE-<Member>/     # Per-member architecture + roadmap (OS, sCoRE, World, NeBuLA, Aether, ...)
├── registry/            # Member manifests + current epoch (machine-readable state)
├── spells/              # Coordination scripts (see SPELLS.md)
├── log/                 # Session log, air checklist, blockers, plans/, handoffs/, decisions
├── CONTEXT.md           # Current state and active tracks
├── INDEX.md             # Full document index
└── RaBbLE-Versioning.md # Semver per member, release flow, the Genesis release
```

## Grimoire: Contributing

- [`RaBbLE-Agent/RaBbLE-CommitStyle.md`](RaBbLE-Agent/RaBbLE-CommitStyle.md): the Pulse Protocol
- [`RaBbLE-Agent/RaBbLE-BranchStrategy.md`](RaBbLE-Agent/RaBbLE-BranchStrategy.md): branch topology
- New docs go where `AGENT.md` § Adding New Docs says, and get a line in `INDEX.md`.

The Grimoire evolves through `transcribe` and `spark` impulses. One logical change per commit.

Source-available under the RaBbLE Sovereign Accord: free for personal use, commercial use by agreement. See [`LICENSE`](LICENSE).
