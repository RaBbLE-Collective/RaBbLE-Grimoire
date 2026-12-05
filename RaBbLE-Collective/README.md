<p align="center">
  <img src="https://raw.githubusercontent.com/RaBbLE-Collective/RaBbLE-Grimoire/main/RaBbLE-Collective/assets/logo.svg" width="128" alt="RaBbLE-Collective">
</p>

<h1 align="center">RaBbLE-Collective</h1>

<p align="center">The folder that holds all of RaBbLE</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/RaBbLE-Collective/RaBbLE-Grimoire/main/RaBbLE-Collective/assets/badges/epoch.svg" alt="Epoch 0: Genesis">
  <img src="https://raw.githubusercontent.com/RaBbLE-Collective/RaBbLE-Grimoire/main/RaBbLE-Collective/assets/badges/version.svg" alt="Version v0.1.1">
  <img src="https://raw.githubusercontent.com/RaBbLE-Collective/RaBbLE-Grimoire/main/assets/badges/license.svg" alt="License: Sovereign Accord">
</p>

<p align="center">
  <b><a href="https://joinrabble.world">Site</a></b> ·
  <b><a href="https://github.com/RaBbLE-Collective/RaBbLE-Grimoire/blob/main/gist/RaBbLE-Gist-Overview.md">Gist</a></b> ·
  <b><a href="https://github.com/RaBbLE-Collective/RaBbLE-Grimoire">Grimoire</a></b>
</p>

---

## Overview

I am the front door.

RaBbLE is an AI companion being built to learn how you work and help with it. I hold the setup script and the short orientation files for people and coding agents. Each member below is its own independent repo that does one job, cloned inside me, never bundled. The [Grimoire](https://github.com/RaBbLE-Collective/RaBbLE-Grimoire/blob/main/README.md) holds all the documentation.

<p align="center">
  <img src="https://raw.githubusercontent.com/RaBbLE-Collective/RaBbLE-Grimoire/main/RaBbLE-Collective/assets/architecture.svg" width="760" alt="RaBbLE Collective topology">
</p>

> [!NOTE]
> Early: expect rough edges. Live at [joinrabble.world](https://joinrabble.world).

## Quickstart

One command sets up the whole folder in `~/RaBbLE-Collective/`, then one more reads the whole picture (about 4,000 tokens):

```bash
curl -fsSL https://joinrabble.world/setup.sh | bash
cat ~/RaBbLE-Collective/RaBbLE-Grimoire/gist/*.md
```

Setup clones this repo, the Grimoire, and every member, checks out each member's working branch, and prints a status table. Then read `AGENT.md`, and the `AGENT.md` of the member you open. Explore from there.

## The members

| Member | What it is | Version |
|---|---|---|
| [Grimoire](https://github.com/RaBbLE-Collective/RaBbLE-Grimoire) | All documentation, the member registry, and the helper scripts | `v0.1.2` |
| [World](https://github.com/RaBbLE-Collective/RaBbLE-World) | The portal and homepage: face, chat, and member sign-in | `v0.1.1` |
| [sCoRE](https://github.com/RaBbLE-Collective/RaBbLE-sCoRE) | The agent router, and `rabble`, the terminal coding agent | `v0.1.1` |
| [NeBuLA](https://github.com/RaBbLE-Collective/RaBbLE-NeBuLA) | The animation engine: the `<rabble-entity>` face | `v0.1.1` |
| [Aether](https://github.com/RaBbLE-Collective/RaBbLE-Aether) | The stylesheet: palette, fonts, and components | `v0.1.1` |
| [OS](https://github.com/RaBbLE-Collective/RaBbLE-OS) | A Fedora 44 + Hyprland desktop setup, built with Ansible | `v0.1.0` |
| [Pocket](https://github.com/RaBbLE-Collective/RaBbLE-Pocket) (private) | ESP32-S3 pendant firmware; voice goes to sCoRE | `v0.1.0` |
| [ScRiBbLE](https://github.com/RaBbLE-Collective/RaBbLE-ScRiBbLE) | Handwriting and notes web app | `v0.1.0` |
| BaBbLE · Xperimental · Reliquary | Intake workspace, sandbox, archive of the earliest builds and sealed branches | - |

## Docs

[Gist](https://github.com/RaBbLE-Collective/RaBbLE-Grimoire/blob/main/gist/RaBbLE-Gist-Overview.md) · [Roadmap](https://github.com/RaBbLE-Collective/RaBbLE-Grimoire/blob/main/RaBbLE-Agent/RaBbLE-Roadmap.md) · [Versioning and branches](https://github.com/RaBbLE-Collective/RaBbLE-Grimoire/blob/main/RaBbLE-Versioning.md) · [Commit style](https://github.com/RaBbLE-Collective/RaBbLE-Grimoire/blob/main/RaBbLE-Agent/RaBbLE-CommitStyle.md) · [Reference](https://github.com/RaBbLE-Collective/RaBbLE-Grimoire/blob/main/RaBbLE-Collective/RaBbLE-Collective-Reference.md)

## License

Source-available under the RaBbLE Sovereign Accord: free for personal use, commercial use by agreement. See [LICENSE](LICENSE).
