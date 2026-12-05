# RaBbLE-NeBuLA-Gallery.md

```
transcribe ~ nebula >> one gallery for Aether, NeBuLA and the apps, with a look panel // %S358_STATE%
```

> Built S358. Lives in `RaBbLE-NeBuLA/gallery/`, (NeBuLA may depend on Aether; Aether knows no members).
> Run `bash RaBbLE-Grimoire/spells/dev-serve.sh`, open `http://localhost:8080/gallery/`. Local dev tool, not deployed.
> Replaces `RaBbLE-Aether/examples/gallery.html` and `RaBbLE-NeBuLA/examples/gallery.html`.

## What it does

- **Specimens:** every Aether component group, every live NeBuLA element, UI factory and effect, two composed screens.
- **Apps:** real pages in the same frame: World, account, OS, the Pocket companion (local Aether and NeBuLA), and High Entropy experiments.
- **Look panel:** token controls applied live to whatever is framed. The shell itself stays on the source look.
- **Knobs:** live specimens expose their own (entity state, mood, emotion, poles; starfield activity; floor zoom).
- **Markup** shows the code of the specimen on screen.
- **Source** toggles the original for comparison. Looks can be saved by name, exported, imported; **Copy CSS** gives the changed tokens to paste into `assets/palette/rabble-palette.css`. Nothing writes to source by itself.

A control is offered only if it has a plain-language entry in `look.js` (META) and a measured effect in `effects.js`, which `test/gallery-effects.mjs` generates. Changing one outlines what it touched, says how many parts changed, or names the specimen where it shows. **Compare** puts source and your look side by side. Colour roles choose among palette tokens; there is no colour picker, because the Palette is locked.

## Files

| File | What |
|---|---|
| `specimens.js` | The one list. Add a specimen here and nowhere else |
| `look.js` | Token discovery, store, apply, CSS export. Imported looks pass a value whitelist |
| `stage.html`, `stage.css` | One specimen per load: `stage.html?c=<id>`, `&plain` for the source look. Sets `window.__ready`. Use this for screenshots and audits |
| `index.html`, `gallery.css`, `gallery.js` | The shell. Deep link `/gallery/#<id>` |

Dev routes in `spells/dev-cdn.js`: `/gallery/`, `/apps/pocket/`.
Test: `PLAYWRIGHT=<playwright-core dir> node test/gallery.playwright.mjs [shots dir]` (`BASE=` for another port).

## Limits

- ScRiBbLE is not framed: it registers a service worker, which would take over the shared dev origin.
- NeBuLA reads palette tokens when it mounts. Theme changes remount a live specimen; on app pages press Reload.
- Pages that set their own px values do not follow the tokens. That is a finding about the page.
- World's Catalog (the Atlas) and NeBuLA Studio are retired and frozen in the Reliquary; this is their replacement.
