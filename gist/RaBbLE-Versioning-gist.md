# RaBbLE-Versioning — gist

> Source: `RaBbLE-Versioning.md` | ~2000 → ~350 tokens
> Hand-synced S376 (Echo.Episode.Iteration). Regenerate: `bash spells/distill-gists.sh versioning`

**The version is Echo.Episode.Iteration** (`MAJOR.MINOR.PATCH`, plain semver; `-rc.N` and `+sha` allowed).

| Slot | Name | Moves when | Now |
|---|---|---|---|
| MAJOR | Echo (synonym: Epoch) | the next big step; Echo 0 ends at the first closed loop | 0 · Foundation |
| MINOR | Episode, the release unit | Mark opens one at a gate he names | 1 · Genesis |
| PATCH | Iteration | each release inside an Episode | `v0.1.1` |

- **Episode 1 Genesis** (`0.1.x`) is an invite-only, gated preview. **Episode 2 Exodus** (`0.2.x`) is the first public beta; its gate is Mark comfortable with public sign-ups. Releases have no fixed date; members plan by milestone.
- **A bare `vX.Y.Z` is the Collective release**, recorded in `registry/releases/` (one YAML per release). Aether and NeBuLA carry that number exactly; every other member keeps its own semver (`Pocket 0.1.4`), listed in the record.
- **Three lines per repo:** `main` (one squashed commit per release; the mains work together), `genesis/0.1.x` (rc and version tags; the Genesis lines are coherent), `new-horizons` (dev; no guarantee, tries to stay coherent). `spells/release.sh rc | seal | check`.
- **READMEs are sourced in the Grimoire** (`RaBbLE-<Member>/README.md`), copied into members by `spells/readmes.sh`.
- Contracts (sCoRE API, pinned bundles, entity, palette) break only at an Episode boundary.

**Position:** `registry/current.version.yml` · Echo 0 · Episode 1 Genesis · `v0.1.1`.

→ Full doc for: release steps, the record format, how fixes reach an old line
