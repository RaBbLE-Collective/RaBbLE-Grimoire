# RaBbLE-Colour-Roles.md: what each colour means and when to use it

```
status: ruled and applied S358. Open points at the end.
```

Live: gallery, **How colour is used**. Source of the grammar: `RaBbLE-Aether/themes/vscodium/` (479 interface colours and 68 syntax rules, counted S358).

## The grounds (S371)

The grammar above is colour as meaning. This is colour as ground, taken from the VSCodium theme, which is the reference for every app:

| Role | Token | Is | Used by |
|---|---|---|---|
| pane | `--rabble-pane` | the void (`bg`) | every panel, bar, tab, sidebar, card inside an app |
| field | `--rabble-field` | `raised` | what you act on or what floats: input, dropdown, menu, palette, find bar, secondary button |
| edge | `--rabble-border` | `border` | the edge of a field; the address bar's edge in a window not in use |
| address edge | `--rabble-address-edge` | magenta 25% | the address bar in a window in use |

`surface` is not an app ground: it is a card on a web page. An app theme that paints it (Firefox did until S371) does not match VSCodium. `themes/firefox/check.py` asserts the map.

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

Always `color-mix(in srgb, var(--rabble-accent) var(--rabble-rung-X), var(--rabble-raised))`: over the raised surface, never over transparent. Straight on the void a magenta tint turns maroon (16% is `#310726`) and reads as red (S359). An accent class changes the hue of the ladder for something that *is* that kind, never the rungs.

### Rules

1. At rest, nothing is coloured. A resting marker uses `--rabble-mark`, which is neutral until an accent class says what the thing is.
2. One filled magenta per view: `.rabble-btn-primary`.
3. Cyan never means active. `.rabble-btn-cyan` is a key that goes somewhere or connects.
4. Labels (`.rabble-tag`, pills) are neutral until a tone class gives them a meaning. Status is a coloured dot on a neutral pill.
5. Both poles together (the conic ring, the wordmark, the entity, the `-magenta-cyan` and `-cyan-magenta` keys) mean RaBbLE, or the one region in focus. Not decoration. The keys flow on the bottom edge at rest, all round when active, and fill with `-primary`. Blend with `--rabble-flow-*` (OKLab; OKLCH bands on a fill).
6. Red is a verdict, never an active state: a key that is on is magenta (or its accent), a key that failed is red.
7. Colour is never the only cue: pair verdicts with a word or shape.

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

The exception to neutral at rest: neutral read as too plain on a bar (Mark), so each module keeps its own colour at 82%, and a real state is full colour on an 18% tint. Active workspace magenta, modules square, tooltip 10px. Agent pills keep their own signals (busy is cyan, against rule 3).

## Colour is data (Mark, S358)

`registry/palette/rabble.palette.json` decides every value; `spells/palette.py` carries it. Surfaces **inherit** where the format can refer to a name, and are **synced** (rewritten in place) where it only takes literals. New code inherits; never type a hex.

| Surface | How |
|---|---|
| Aether, World, Pocket companion, ScRiBbLE pages | inherit `var(--rabble-x)` |
| NeBuLA | inherits: page tokens, and the generated registry as fallback |
| sCoRE, Crew launcher | inherit: read `RaBbLE-Palette.md` |
| Pocket firmware | one header, synced; the console ring now refers to it |
| GTK3, GTK4, Waybar, Kitty, Mako, Fuzzel, Firefox (S364), shells | inherit: import a generated file of names |
| Qt, KDE, Claude Code, Plan app, the muted theme | generated whole (`spells/aether_native.py`) |
| VSCodium, Kvantum, SwayOSD, Yazi, SDDM, GRUB, Plymouth, niri, Hyprland, fastfetch | synced literals |

Found by the check: Kvantum (every Qt app), `gtk-3.0/gtk.css`, Hyprland and the Ansible variables held an older palette (text `#f8f4ff`, muted `#8860aa`, surface `#120025`). Migrated. The Ansible variables were unused.

**S358 values:** magenta `#ff2d9b` (was `#ff2d78`), red `#ff2d6a` (was `#e05c6f`; tried and left: `#d60000` too hard on the eyes, `#ff2d4d`). Mark picked it by eye beside the magenta. It reads as text: 5.7:1 on void, 4.7 on a card. It is only 7.1 from magenta in OKLab (6.6 with red-green colour blindness), so red and magenta are close cousins: an error must always carry a word or a shape, never colour alone. On a red fill the label is dark. Chips stay outlines, never solid (Mark). Destructive and urgent are red, not magenta (GTK4, niri).

## Shades of the old magenta (S359)

Searching for a retired hex cannot find a shade made from it. `palette.py check` now also refuses any saturated colour with a hue of 331 to 341 (the old magenta is 339; today's magenta is 328 and red 343), in hex, rgb, float or hsl. It found the muted theme, Kvantum, the portal logo, SDDM, the Plan app and the High Entropy pages. Exceptions are listed in the data (`near.ok`).

## Open

2. **Pictures keep the old magenta** until rebuilt: Plymouth frames, GRUB background, wallpapers, icons, and the Pocket until its next flash. Mark: later.
4. NiBbLE's name colour is still the old red `#e05c6f` (its face is magenta and orange). Mark leans orange, unsure (S358); QuiBbLE's is orange too.
6. Agent "busy" pill in Waybar is cyan, against rule 3. Deck and Pocket cap colours are separate for now (Mark).
7. **Fonts:** Exo 2 is not installed on the OS (it falls back to Noto Sans), so the desktop's UI font is not the web's.
