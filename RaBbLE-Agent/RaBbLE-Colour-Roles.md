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

## Open

1. **Shape.** The VSCode theme that feels most on brand has 8px rounded corners and an animated cyan, violet, magenta ring on the region in focus. Aether since S356 has 2px corners and no ring. They disagree.
2. **Deep red for truly broken** (Mark wants it): candidates in `RaBbLE-Palette-Candidates.md`. Today red is still `#e05c6f`.
3. Pocket and Deck hardware still colour caps by decoration (violet d-pad, pink Y, cyan start). Not changed: they are a drawn device.
4. World account and Pocket companion now follow rules 1 to 3 (primary actions filled, ordinary keys plain, card marks gone; two cyan keys remain because they go somewhere). Nothing else in the Collective has been walked page by page.
5. Print: naive CMYK of cyan `#00f5ff` is 100, 4, 0, 0; magenta `#ff2d78` is 0, 82, 53, 0. Two-ink RaBbLE is possible; no proofs made.
