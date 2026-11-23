# RaBbLE-Colour-Roles.md: what each colour means and when to use it

```
status: applied in Aether S358 on Mark's steer (magenta is active; the VSCode Aether theme is the most on brand). Open points at the end.
```

Live: gallery, **How colour is used**. Source of the grammar: `RaBbLE-Aether/themes/vscodium/` (479 interface colours and 68 syntax rules, counted S358).

## The grammar

| Colour | Says | Interface | In code |
|---|---|---|---|
| **magenta** | active | focus, cursor, selected, pressed, progress, the one primary action | keywords, tags |
| **cyan** | names and points | links, section titles, info, links onward | functions, properties, keys |
| **violet** | kinds | type labels, selected text, icons | types, classes, storage |
| **green** | added, passed, running | success, live process | strings |
| **yellow** | changed, caution | warnings, modified | numbers |
| **red** | removed, failed | errors, destructive | deleted, invalid |
| **pink** | magenta, touched | hover of a filled magenta; horizon scenery | parameters |
| text, muted, border | nothing to say | everything at rest | punctuation, comments |

### The ladder

Activity is **how much** magenta, not which hue. This is the energy idea in a form a stylesheet can apply.

| Rung | Amount | Token |
|---|---|---|
| rest | none | neutral |
| hover | 7% | `--rabble-rung-hover` |
| selected | 16% | `--rabble-rung-selected` |
| focus | 38% edge | `--rabble-rung-focus` |
| active | 100% | `--rabble-accent` |

Always `color-mix(in srgb, var(--rabble-accent) var(--rabble-rung-X), ...)`. An accent class changes the hue of the ladder for something that *is* that kind, never the rungs.

### Rules

1. At rest, nothing is coloured. A resting marker uses `--rabble-mark`, which is neutral until an accent class says what the thing is.
2. One filled magenta per view: `.rabble-btn-primary`.
3. Cyan never means active. `.rabble-btn-cyan` is a key that goes somewhere or connects.
4. Labels (`.rabble-tag`, pills) are neutral until a tone class gives them a meaning. Status is a coloured dot on a neutral pill.
5. Both poles together (the conic ring, the wordmark, the entity) mean RaBbLE, or the one region in focus. Not decoration.
6. Colour is never the only cue: pair verdicts with a word or shape.

Counted in the theme: magenta is the largest colour by use (24%), but almost all of it is tints of 4 to 38 percent. Solid magenta is rare. That is why it reads as on brand and not loud.

## What changed in Aether (S358)

Focus ring and caret magenta everywhere (were split cyan and magenta). Hover, selected and focus use the ladder. Cards, nav and tags neutral at rest (were magenta). Status dot green for running (was cyan), pills neutral. Statusbar values text (were cyan and magenta at random). Inline code green. Text selection violet. RaBbLE's log tag magenta. New `.rabble-btn-primary`, `.rabble-tag-magenta`.

## RaBbLE and the Crew

RaBbLE holds both poles on purpose: opposed colours in an equilibrium of flow; cyan low energy, magenta high (Mark). That is the entity's own body language, not an interface rule: it works in theory and is hard to apply to UI (Mark), so the interface uses the ladder.

The Crew are ink families (Mark: yes, for now). RaBbLE is cyan and magenta ink; each pair is a mix, each member its family plus the ink it leans to. A face is a set of two colours with no side, because portals and poles flip.

| Pair | Family | Members |
|---|---|---|
| critic | orange (magenta + yellow) | QuiBbLE yellow, orange / NiBbLE magenta, orange |
| making | green (yellow + cyan) | CoBbLE yellow, green / CrumBbLE cyan, green |
| entropy | violet (magenta + cyan) | BaBbLE magenta, violet / DaBbLE cyan, violet |
| knowing | paper and black | GoBbLE white, becoming an oil spill / the Archivist greys |

## Withdrawn (S358)

Cyan is the user; mirrored partners (identical once sides flip); cyan stable and magenta unstable as interface signals (conflicts with magenta as active).

## Shape: round outside, hard inside (Mark, S358: rounded panels and windows with the flowing ring)

| | Corner | Why |
|---|---|---|
| Window: the outermost box | 10px, the cap | niri draws 12 at the outer edge (config says 10: that is inside its 2px border; measured S358); the VSCode theme uses 6 to 10; a panel stays under the window that holds it |
| Inside a window: keys, fields, chips, nested boxes | 2px | an inner corner is the outer radius minus the padding; padding (16) exceeds radius (10), so it is square |
| Circles: radio, status dot, `-circle` key | round | they are dots, not boxes |

What reads as generated is one radius on everything, rounded boxes inside rounded boxes, and a gradient border on boxes at rest (Identity-Audit T7, T17). So the radius appears once per nesting and the ring only on the window under the pointer or holding keyboard focus (so at most two). Others get a faint violet edge, like Hyprland's inactive border. `.is-focused` pins the ring. Above 10 a corner looks like a phone app; the gallery's Windows page shows 4 to 16.

Cost, 6x CPU throttle, DPR 2: no ring 1 to 3% of the main thread, one ring 19%, six 34%; 60 fps in all three. The ring steps 15 times a second, down from 27% for one when it moved every frame. Panels lost their backdrop blur: the ring needs an opaque fill.

## Waybar (S358)

`RaBbLE-OS/config/waybar/style.css` follows this page: neutral modules, magenta active workspace, square modules, 10px tooltip. Agent pills are neutral at rest and keep their own signals (busy, ready, needs you). Busy is still cyan, against rule 3. Rendered in a headless sway; not deployed.

## Open

1. **Magenta leans red** (Mark). Measured in OKLCH and OKLab x100:

| Magenta | Hue | From `#f00000` | From pink | Opposite cyan (180 is exact) |
|---|---|---|---|---|
| `#ff2d78` today | 6 | 11.1 | 13.5 | 166 |
| `#ff2d8a` | 0 | 13.5 | 12.3 | 160 |
| `#ff2d9b` | 355 | 16.0 | 11.5 | 155 |
| `#ff2dac` | 350 | 18.5 | 11.1 | 149 |
| `#ff2db9` | 346 | 20.4 | 11.2 | 146 |

   Mark likes "2db9": to confirm whether that is `#ff2d9b` or `#ff2db9`.

   Red sits at hue 29, so today's magenta is 23 degrees from it. Today's red `#e05c6f` is only 8.1 from today's magenta. Moving magenta away from red moves it toward pink and away from cyan's opposite. Candidates only; live in the gallery under Colours on trial.
2. **Red:** Mark leans `#d60000`. It is 22.4 from `#ff2db9` and 18.3 from `#ff2d9b`. Light text on it is 4.4:1 (3.6 on `#f00000`), so it is the better fill. As small text it is 3.1 on a card and 3.8 on void, under 4.5: use it as a fill or edge, with the words in text colour.
3. Deck and Pocket hardware cap colours are separate for now (Mark).
4. Print: naive CMYK of cyan `#00f5ff` is 100, 4, 0, 0; magenta `#ff2d78` is 0, 82, 53, 0. Two-ink RaBbLE is possible; no proofs made. A bluer magenta needs less yellow ink.
