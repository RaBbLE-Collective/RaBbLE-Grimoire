# RaBbLE-World reference

> Moved verbatim from the RaBbLE-World README in S372, when READMEs were cut to overview, quickstart and doc map. Content below was **not re-audited** during the move: check a command or version against the code before relying on it.

## Pages

| Path | What |
|---|---|
| `index.html` | The face and the chat |
| `world/account.html` | Member portal: sign up with an invite, sign in, profile and chat with RaBbLE |
| `world/os.html` | RaBbLE-OS developer preview |

## Which versions it loads

`world/js/RaBbLE-config.js` decides. On `joinrabble.world` it loads the pinned releases, `aether.joinrabble.world/v0.1.0/aether.min.css` and `nebula.joinrabble.world/v0.1.0/nebula.iife.js`. On `localhost` it loads the local builds. Change a pin only after that version is live on its CDN.

## Deploying

A push to `new-horizons` deploys the preview at `dev.joinrabble.world`. A merge into `main`, or a `v*` tag, deploys `joinrabble.world`. `main` only receives release pull requests.
