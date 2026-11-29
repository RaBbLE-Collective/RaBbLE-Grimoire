# RaBbLE-OS: boot art

GRUB, Plymouth, login and lock, one look, drawn by NeBuLA and Aether. Since S360. Supersedes the picture parts of `RaBbLE-OS-Plymouth-Tweaking.md`, `RaBbLE-OS-Layer-Boot-Plymouth-EP1.md` and `fix/RaBbLE-OS-Fix-BootChain.md` (kept for the kernel and GPU evidence).

| Stage | What draws it | Source |
|---|---|---|
| GRUB | a picture of `<nebula-deck>` with the menu, countdown, console and editor inside its screen | `RaBbLE-Aether/themes/grub` (generated) |
| Plymouth | frames of the entity, pictures of every word, three layers of light | `themes/plymouth` (generated) |
| Login (SDDM) | live: NeBuLA's face in a QML Canvas | `themes/sddm` + `themes/qml` |
| Lock (Quickshell) | the same picture | `themes/lock` + `themes/qml` |

## Change something

| To change | Edit |
|---|---|
| sizes, places, speeds, GRUB hints, tagline | `RaBbLE-Aether/themes/boot/boot.json` |
| the boot log | `themes/boot/bootlog.json`: each line has a moment of the entity's boot, so it says what is happening |
| how the entity boots or looks | `RaBbLE-NeBuLA/src/ui/entity-face.js`: `FACE_BOOT` is rims, then voids, then eyes |
| splash behaviour, GRUB layout | `themes/boot/rabble-aether.script.in`, `themes/boot/grub-theme.j2.in` |
| login and lock layout | `themes/qml/AuthScreen.qml`, `AuthPanel.qml` |

Then `boot-art.sh build`, `boot-art.sh shots`, commit, and `RaBbLE-OS/apply-aether.sh --boot`. A colour change needs only `palette.py apply` and the build. Building NeBuLA or Aether (`npm run build`) says so when the pictures have fallen behind; `apply-aether.sh --boot` refuses to install old ones.

## Things that bit

- GRUB reads whole percents plus pixels (`12%+4`); a decimal percent fails the theme and GRUB falls back to text. Its terminal needs room for 80x24 or it ignores `terminal-*`.
- `grub2-mkfont --name` adds the style and size itself. Naming it "... Regular" made "Regular Regular", and no theme font matched (until S360).
- Plymouth at 4K cannot repaint at 50 Hz. Its clock is the boot progress callback's duration, frames are skipped, and light changes only with a frame.
- Frames carry no glow: glow in a PNG is ten times the size. Light is separate pictures, faded by the script.
- QML Canvas is not the web's: `ellipse` takes a box, dashes are in line widths and outlive `restore()`, `clip()` is odd-even, wide strokes are very slow. `adaptQmlContext` in `entity-face.js` covers it. `Object.fromEntries` is missing.
- The lock: `rabble-lock` runs Quickshell and hands over to hyprlock if it is missing, does not lock in 5 s, or dies while locked. Only a right password ends it. It rests after 2 min untouched.
