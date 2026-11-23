# RaBbLE-NeBuLA-Gallery.md

```
transcribe ~ nebula >> one gallery for Aether, NeBuLA and the apps, with a look panel // %S358_STATE%
```

> Built S358. Lives in `RaBbLE-NeBuLA/gallery/`, next to Studio (NeBuLA may depend on Aether; Aether knows no members).
> Run `bash RaBbLE-Grimoire/spells/dev-serve.sh`, open `http://localhost:8080/gallery/`. Local dev tool, not deployed.
> Replaces `RaBbLE-Aether/examples/gallery.html` and `RaBbLE-NeBuLA/examples/gallery.html`.

## What it does

- **Specimens:** every Aether component group, every live NeBuLA element, UI factory and effect, two composed screens.
- **Apps:** real pages in the same frame: World, account, OS, catalog, the Pocket companion (local Aether and NeBuLA), Studio.
- **Look panel:** token controls applied live to whatever is framed. The shell itself stays on the source look.
- **Knobs:** live specimens expose their own (entity state, mood, emotion, poles; starfield activity; floor zoom).
- **Source** toggles the original for comparison. Looks can be saved by name, exported, imported; **Copy CSS** gives the changed tokens to paste into `assets/palette/rabble-palette.css`. Nothing writes to source by itself.

Controls are read from the loaded stylesheet, so a new token in a known family appears by itself. Colour roles choose among palette tokens; there is no colour picker, because the Palette is locked. A struck-out label means no Aether rule reads that token (a page still might).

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
- `RaBbLE-World/world/RaBbLE-Catalog.html` is still a separate hand-kept catalog, and Studio's palette is parsed from it. Feeding both from `specimens.js` is the obvious next merge; not done.
