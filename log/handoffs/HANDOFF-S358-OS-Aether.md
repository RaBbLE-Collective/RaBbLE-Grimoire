# HANDOFF-S358: Aether on the rest of the OS

Mark (S358): one theme across VSCodium, web and OS. Qt/KDE and login/boot are for another session.

## How it works now
- Values: `registry/palette/rabble.palette.json`. Carry: `python3 spells/palette.py apply`; `check` must pass. Never type a hex.
- Files: `RaBbLE-Aether/themes` (all of them, S359).
- Deploy: `RaBbLE-OS/apply-aether.sh` (dotctl, then Ansible `vscode,theming,palette`, then reload). `--no-ansible` needs no sudo.
- Rules: `RaBbLE-Agent/RaBbLE-Colour-Roles.md`. Magenta `#ff2d9b`, red `#ff2d6a`.

## Session A: Qt and KDE (done S359)
The Qt palette, KDE scheme and `kdeglobals` are generated and selected; Catppuccin is retired. Rendered headless (Dolphin, GTK3, GTK4, Mako, Fuzzel, SDDM), **not yet deployed on Mark's desktop**: run `apply-aether.sh`, then log out and in (KDE caches its scheme). Left: Exo 2 is not installed (falls back to Noto Sans); `bat` is set to Dracula.

## Session B: login and boot (done S360)
GRUB, Plymouth, login and lock are drawn by NeBuLA: `RaBbLE-OS/layers/RaBbLE-OS-Boot-Art.md`. **Not yet deployed:** `apply-aether.sh --boot`, then reboot. App icons (World, ScRiBbLE) and the wallpaper were not examined.

## Open with Mark
NiBbLE's name colour (leaning orange). Waybar busy pill is cyan.
