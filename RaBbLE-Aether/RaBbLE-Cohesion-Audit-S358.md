# RaBbLE-Cohesion-Audit-S358.md: Aether and NeBuLA as one system

```
transcribe ~ aether >> every consumer checked by tool, what was incoherent, what is left // %S358_STATE%
```

Method: `spells/design-lint.py` over Aether, NeBuLA, World, Pocket web, ScRiBbLE and the OS web UI; measured control effects; rendered before and after. Not covered: OS native themes (GTK, Waybar, SDDM), sCoRE TUI, Pocket firmware, BaBbLE, Chrysalis, the RaBbLE-Voice demo.

| Member | Errors before | After | What it was |
|---|---|---|---|
| World | 223 | 0 | 190 legacy `rc-` names (one page), 32 hexes, one card class that never existed |
| ScRiBbLE | 15 | 0 | fallback tokens that could override Aether's theme (now zero specificity), hex swatches |
| NeBuLA | 12 | 0 | false positives after tightening the rules; one real: retired names |
| Aether | 1 | 0 | optional token |
| Pocket web, OS displays | 0 | 0 | already thin. OS displays styles its own buttons and panels with tokens instead of using the classes: worth converting |

Warnings left: World still says `backend="alive"` (correct until NeBuLA is released and repinned); Pocket `portal.js` uses canvas to show device screenshots (data, not drawing); ScRiBbLE draws ink (the app itself).

## Coherent now
One place per thing: tokens once per theme scope, no aliases, no second entry point; one graph; one body renderer for the entity, Crew and graph; one gallery, one specimen list.

## Still incoherent
1. **Colour meaning**: no rule. See `RaBbLE-Colour-Roles.md`.
2. **Two entity code paths** on the web: `canvas2d/` has its own geometry and eye code; `rig-face.js` draws the body, Pocket and nimbus. Mark calls both current best. Moving canvas2d onto `rig-face.js` would leave one.
3. **Renderers**: Canvas2D, a WebGL stand-in (`nimbus-gl.js`), Three.js. See `RaBbLE-NeBuLA-Renderer-Decision.md`.
4. **Tokens nothing reads**: `--rabble-radius-hard`, `--rabble-tracking-body`, `--rabble-lh-heading`, `--rabble-gradient-*`, `--aether-grad-mid`, `--aether-grad-hold` `--rabble-radius-xl` and `--rabble-space-8` changed no Aether specimen when pushed to their extremes (measured on the gallery's specimens only; a page may still use them). The last two gradient controls were added in S358 and turned out to affect only the unused gradient tokens: drop them with the gradients, or give the gradients a use.
5. **Wordmark class** assumes the element is as wide as the word. In a wide block the gradient spreads past it.
6. **`.rabble-hard-edge.css`** is the default control layer but is named after an experiment.
7. **Docs**: 8,300 lines across Aether and NeBuLA. Several NeBuLA docs describe dead designs (`-Plan`, `-Perf-Handoff`, `-Rearchitecture`, `-RBCNS`). Proposed: move those to `log/` as history.
