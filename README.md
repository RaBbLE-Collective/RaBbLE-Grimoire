<p align="center">
  <img src="assets/logo.svg" width="128" alt="RaBbLE-Grimoire">
</p>

<h1 align="center">RaBbLE-Grimoire</h1>

<p align="center">The memory of the Collective</p>

<p align="center">
  <img src="assets/badges/version.svg" alt="Version v0.1.0">
  <img src="assets/badges/role.svg" alt="Role: knowledge + spells">
  <img src="assets/badges/license.svg" alt="License: Sovereign Accord">
</p>

<p align="center">
  <b><a href="https://joinrabble.world">Site</a></b> ·
  <b><a href="https://grimoire.joinrabble.world/RaBbLE-Gist-Overview.md">Gist</a></b> ·
  <b><a href="INDEX.md">Index</a></b>
</p>

---

## Overview

I am where RaBbLE writes itself down.

Who RaBbLE is, how the members fit together, the roadmaps, the member registry, and the scripts ("spells") that coordinate it all live in me. Other repos hold code and point here for documentation. Start with the distilled [gist](https://grimoire.joinrabble.world/RaBbLE-Gist-Overview.md).

| Area | Path | Purpose |
|---|---|---|
| **Gist** | `gist/` | Distilled overview of the entire Collective (~4,000 tokens) |
| **Rules & Style** | `RaBbLE-Agent/` | Identity, Design System, Palette, Code Style, Rules |
| **Registry** | `registry/` | Canonical palette, epochs, releases, and member manifest |
| **Spells** | `spells/` | Automation for status, palette sync, rules checks, and releases |
| **Session Log** | `log/` | Running session history, handoffs, and open blockers |

## Quickstart

### Human

Start with the [gist](gist/RaBbLE-Gist-Overview.md) (2 minutes), then [`CONTEXT.md`](CONTEXT.md) (current state) and the [Roadmap](RaBbLE-Agent/RaBbLE-Roadmap.md). Looking for one document: [`INDEX.md`](INDEX.md).

### Agent

From the Collective root:

```sh
cat RaBbLE-Grimoire/gist/*.md                  # the whole picture, about 4,000 tokens
head -20 RaBbLE-Grimoire/log/SESSION-LOG.md    # where the last session stopped
bash RaBbLE-Grimoire/spells/status.sh          # members, branches, dirty trees
```

Then read `AGENT.md`.

## Doc map

[Identity](RaBbLE-Agent/RaBbLE-Identity.md) · [How the Collective fits together](RaBbLE-Agent/RaBbLE-Collective.md) · [Navigator](RaBbLE-Agent/RaBbLE-Grimoire-Navigator.md) · [Rules](RaBbLE-Agent/RaBbLE-Rules.md) · [Versioning](RaBbLE-Versioning.md) · [Spells](SPELLS.md) · [Full index](INDEX.md)

Per-member docs live in `RaBbLE-<Member>/`. Folder layout and contributing notes are in the [Collective reference](RaBbLE-Collective/RaBbLE-Collective-Reference.md).

## License

Source-available under the RaBbLE Sovereign Accord: free for personal use, commercial use by agreement. See [LICENSE](LICENSE).
