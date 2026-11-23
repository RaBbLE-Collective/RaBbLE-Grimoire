# RaBbLE-Colour-Roles.md: what each colour means and when to use it

```
status: PROPOSAL S358, not yet ruled by Mark. The Palette (which hexes exist) stays locked in RaBbLE-Palette.md; this says when to use them.
```

See it live: gallery, **Colour roles (proposal)** and **Crew colour options (proposal)**.

## Why the palette feels random

It is. The Palette names colours ("secondary neon", "decorative") but never says what they mean, so each component chose. Counted in Aether, S358:

| Where | Today | Problem |
|---|---|---|
| Focus ring | magenta on keys, radios and tabs; cyan on fields and everything else | one idea, two colours |
| "Online" | cyan dot in status pills, green dot in `.pill` | one idea, two colours |
| Log tag for RaBbLE (`rbl`) | violet, while RaBbLE's own log lines and bubbles are magenta | RaBbLE has two colours |
| Statusbar values | pulse cyan, uptime magenta | no reason for either |
| Link hover | cyan turns magenta | a link you touch becomes RaBbLE's colour |
| Error log tag | was magenta | fixed S358: red, as the Palette already says |
| Magenta and red | OKLab distance 8.1 | too close to mean two things side by side: never use both in one component |

## The idea

RaBbLE is two poles. So the interface has two voices: **magenta is RaBbLE, cyan is you**. Everything else is what happens between them, or the place it happens in. This already half exists (your chat line is cyan, the entity's is magenta) and it matches the entity: cyan left, magenta right, violet where they meet.

| Colour | Means | Use it for | Never for |
|---|---|---|---|
| magenta | RaBbLE: it speaks, acts, or is on | the active key, RaBbLE's words, the live indicator | errors, focus |
| cyan | you, and the link between | links, focus, your words, connected, input carets | RaBbLE's own words |
| violet | in between | thinking, memory and the Grimoire, transitions | a resting accent |
| pink | the horizon | grid, horizon, ambient scenery | any state, any text |
| green | proven | a check that passed | merely online |
| yellow | unfinished | caution, staged, preview | decoration |
| red | broken | failures, destructive actions | emphasis |
| orange (candidate) | contested | an open objection | anything else until promoted |
| text / muted / dimmer | read / may skip / ornament | text by importance | dimmer for anything that must be read |
| bg / surface / raised / border | the void and three steps up | background, panel, control, edge | meaning |

Rules that follow: one meaning colour per component; colour marks an edge, a chip or a word, not a fill; glow only on the thing that is active; if nothing is meant, use text and border.

## The Crew

Their base colours already follow this if read as jobs: GoBbLE (open, light) takes things in; the Archivist (void) holds them; QuiBbLE (orange) contests; NiBbLE (red) finds what is broken; CoBbLE (yellow) builds what is unfinished; CrumBbLE (green) proves it; BaBbLE (pink) lives in the entropy at the horizon; DaBbLE (violet) tries what is in between. RaBbLE is magenta and cyan: it is both voices.

So the base stays. The question is what the **second** colour means:

| Option | Second colour | For | Against |
|---|---|---|---|
| **A. Partner (recommended)** | the partner's base: GoBbLE and the Archivist, QuiBbLE and NiBbLE, CoBbLE and CrumBbLE, BaBbLE and DaBbLE | says something true (the Crew table already pairs them); partners are mirror images | QuiBbLE and NiBbLE (orange, red) and BaBbLE and DaBbLE (pink, violet) are close in hue, so less opposed |
| B. Thread | cyan on every organ | says "strand of RaBbLE"; simplest; the Crew Thread idea | only one colour differs; red and orange beside cyan resemble RaBbLE |
| C. Opposite (today) | most opposed hue | most distinct | means nothing, which is why it feels odd |

## For Mark to rule

1. The two voices: magenta RaBbLE, cyan you?
2. Focus ring cyan everywhere?
3. "Online" cyan (a link) and green only for proven?
4. Violet for thinking and memory; pink for scenery only?
5. Crew: A, B or C?

When ruled: change the status line, apply in Aether in one commit, regenerate the Crew, and add the rules to `design-lint.py`.
