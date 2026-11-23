# HANDOFF-S358: Aether on the rest of the OS

Mark (S358): one theme across VSCodium, web and OS. Qt/KDE and login/boot are for another session.

## How it works now
- Values: `registry/palette/rabble.palette.json`. Carry: `python3 spells/palette.py apply`; `check` must pass. Never type a hex.
- Deploy: `RaBbLE-OS/apply-aether.sh` (dotctl, then Ansible `vscode,theming,palette`, then reload). `--no-ansible` needs no sudo.
- Rules: `RaBbLE-Agent/RaBbLE-Colour-Roles.md`. Magenta `#ff2d9b`, red `#ff2d6a`.

## Session A: Qt and KDE
1. `config/qt5ct/qt5ct.conf`, `config/qt6ct/qt6ct.conf` and `config/kdeglobals/kdeglobals` select Catppuccin Mocha Mauve. `config/color-schemes/RaBbLE-Aether.colors` exists and is on the palette.
2. Make the Qt palette an emitter in `palette.py`, then select it. Read the notes in `kdeglobals` first: KF6 `KColorSchemeManager` owns app palettes by the `[UiSettings]` key, and Dolphin's grey text (S201) came from here. `custom_palette` was turned on in commit f3708c1 to fix it.
3. Check Dolphin text, selection and disabled states before and after.
4. Exo 2 is not installed (falls back to Noto Sans). yazi's theme has no deploy. `bat` is set to Dracula.

## Session B: login and boot (VM first)
1. SDDM: `roles/boot/session_manager/files/sddm-theme` is on the palette; the installed copy is old. Tags `sddm`.
2. Plymouth: `build-assets.sh` is on the palette; frames are old. GRUB: `build-grub-bg.py` likewise. Wallpaper: `assets/generate_wallpaper.py`.
3. App icons (World, ScRiBbLE) were not examined.

## Open with Mark
NiBbLE's name colour (leaning orange). Waybar busy pill is cyan. Muted Aether variant has a dim magenta from the old one.
