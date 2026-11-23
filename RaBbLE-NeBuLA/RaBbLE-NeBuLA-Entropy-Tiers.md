# RaBbLE-NeBuLA-Entropy-Tiers.md

```
transcribe ~ nebula >> what is safe to build on, what is in progress, what is High Entropy // %S358_STATE%
```

Mark (S358): label what is not performant or not finished. Canvas2D and the angle-aware body are the current best; everything else is in progress.

| Tier | Meaning | Rule |
|---|---|---|
| stable | build on it | Mark names it, and JS per frame is under 2 ms (p95) |
| in progress | works, still changing | everything else |
| high entropy | heavy or experimental | JS per frame over 4 ms (p95), or it came from Xperimental and has not graduated. Own bundle unless production already depends on it |

## Measured (S358, headless Chromium on the Radeon 890M, 1440x900, DPR 1; JS on the main thread only, GPU time not included)

| Renderer | p50 ms | p95 ms | Tier |
|---|---|---|---|
| `createEntityBody` (angle, infinity) | 0.4 | 0.6 | stable |
| `<rabble-entity>` canvas2d | 0.6 | 0.9 | stable |
| Crew minis, still | no loop | no loop | stable |
| `<rabble-graph>` | 0.3 | 0.5 | in progress |
| `<nebula-pocket>` / `<nebula-deck>` | 1.4 / 1.3 | 2.0 / 1.8 | in progress |
| `<nebula-body-rig>` | 2.0 | 2.5 | high entropy (Xperimental) |
| `<nebula-fourier>` | 3.3 | 4.8 | high entropy |
| `<nebula-ball>` | 4.1 | 5.5 | high entropy |
| `<nebula-rave>` (before the show starts) | 6.0 | 9.3 | high entropy |
| `nimbus` (was `alive`) | 7.6 | 8.7 | high entropy |
| `<nebula-matrix>` | no loop | no loop | high entropy (Xperimental) |

Every one held 60 fps on this machine. The tier is headroom: a 120 Hz screen has 8.3 ms in total. Single runs vary with what the entity is doing.

**nimbus stays in the stable bundle** because World's front page is built on it (`backend="alive"` still works). Where its time goes: the stroke pass in `nimbus-gl.js` and the warped grid (`well3`, `drawGrid`). S358 removed the stroke pass's per-segment allocations: 9.3 to 8.4 ms in a controlled A/B, pixel-identical. Next candidate: the grid.

## High Entropy

Source `RaBbLE-NeBuLA/src/high-entropy/`, bundle `dist/nebula.high-entropy.js` (610 kB, of which 388 kB is Fourier's drawing data). Elements: `<nebula-ball>`, `<nebula-rave>`, `<nebula-body-rig>` (the robot: arms, IK hands, moods), `<nebula-fourier>`, `<nebula-matrix>`. Code moved unchanged from Xperimental, so it is exempt from the token-only colour rule until it graduates. Not moved: `pocket-entity` (superseded by `<nebula-pocket>`), RaBbLE-Voice (speech, not rendering). The drop pages keep their URLs.

To graduate: meet the stable rule, use Aether tokens and the registry, and Mark names it.
