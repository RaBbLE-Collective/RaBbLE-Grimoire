# RaBbLE-NeBuLA reference

> Moved verbatim from the RaBbLE-NeBuLA README in S372, when READMEs were cut to overview, quickstart and doc map. Content below was **not re-audited** during the move: check a command or version against the code before relying on it.

## What else is here

| Path | What |
|---|---|
| `src/element.js`, `src/elements/` | `<rabble-entity>`, `<rabble-floor>`, `<rabble-doors>`, `<rabble-graph>` |
| `src/backends/` | Canvas2D, Three.js and alive backends |
| `src/core/`, `src/patterns/` | Flat-Chaos runtime, streams, pattern generators |
| `studio/` | NeBuLA Studio: drag-and-drop page builder for composing pages from Aether and NeBuLA components |
| `examples/` | Proof pages, such as the 2D/3D parity page |

## Development

```bash
npm install
npm run build            # dist/nebula.iife.js + dist/nebula.esm.js (minified)
npm run build:dev        # IIFE with sourcemaps
npm run build:versioned  # both, copied to dist/v<package version>/
```

Inside the Collective, use the Grimoire's `spells/dev-serve.sh` to serve NeBuLA to World locally.

`npm run typecheck` runs a strict JSDoc check that does not pass yet (known, not a release gate).

## Deployment

Deploys run from a local checkout. They do not run on push:

```bash
# from the Collective root
bash RaBbLE-Grimoire/spells/cloudflare-ctl.sh deploy nebula v0.1.0
```

The `rabble-nebula` Worker serves the whole `dist/` folder, including every earlier version path, so the GitHub workflow can only be started by hand (see the note in `.github/workflows/deploy.yml`).

## More

The Flat-Chaos spec, architecture and roadmap are in the [Grimoire, NeBuLA section](https://github.com/RaBbLE-Collective/RaBbLE-Grimoire/tree/main/RaBbLE-NeBuLA).

## ES module and version reporting

The same build is available as an ES module at `/v0.1.0/nebula.esm.js`:

```js
import { Runtime, PatternGenerator } from 'https://nebula.joinrabble.world/v0.1.0/nebula.esm.js';

const runtime = new Runtime('#canvas');
const stream = runtime.createStream('scene');
PatternGenerator.organic(200, 'sphere').forEach(e => stream.add(e));
runtime.start();
```

`window.NeBuLA.version` (IIFE) or the `version` export reports the running version, and each bundle's first line names version and commit (`/*! NeBuLA 0.1.0+bac31e0 */`).

`backend="alive"` is the full entity (2D and 3D, boot sequence, moods). Change its `state`, `mood` or `emotion` attribute and the entity follows. `backend="canvas2d"` (the default) is the plain renderer. From the next release the full entity is also called `nimbus`.
