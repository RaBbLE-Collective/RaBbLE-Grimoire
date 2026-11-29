# RaBbLE-OS reference

> Moved verbatim from the RaBbLE-OS README in S372, when READMEs were cut to overview, quickstart and doc map. Content below was **not re-audited** during the move: check a command or version against the code before relying on it.

## Day to day

| Command | What it does |
|---|---|
| `./RaBbLE-OS-layerctl.sh status` | Show which layers (base, desktop, apps, hardware, ...) are applied |
| `./RaBbLE-OS-layerctl.sh apply <layer>` | Install and configure a layer |
| `./RaBbLE-OS-layerctl.sh upgrade` | Update packages and firmware, then re-apply everything |
| `./RaBbLE-OS-dotctl.sh apply all` | Copy the configs in `config/` to `~/.config/` |
| `./RaBbLE-OS-dotctl.sh status` | Show which deployed configs have drifted from the repo |
| `./RaBbLE-OS-vmctl.sh` | Create and manage test VMs |

Change a setting by editing the file under `config/` and running `dotctl apply`, not by editing `~/.config/` directly. Add a package in `ansible/packages/manifest.yml`.

## Layout

| Path | What |
|---|---|
| `ansible/` | Roles, package manifest and the playbook (`site.yml`) |
| `config/` | Dotfiles and themes: Hyprland, niri, kitty, fuzzel, Qt and GTK, and others |
| `display-manager/` | `rdisplay`, a monitor layout tool |
| `RaBbLE-OS.ks` | The Kickstart template for ISO and VM installs |
| `spells/` | Helper scripts |

## Install from a Fedora netinstall ISO

`RaBbLE-OS.ks` is a Kickstart template. Bake it into the ISO with `spells/build-iso.sh <Fedora-Everything-netinst ISO>` and boot the result (bare metal or VM). For a VM, `./RaBbLE-OS-vmctl.sh cast-ks <ISO>` does it unattended. The header of `RaBbLE-OS.ks` explains the options.
