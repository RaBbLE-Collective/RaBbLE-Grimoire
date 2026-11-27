# RaBbLE Theme System — API Reference

> **Strategic decision (canonical):** Aether (CSS) and NeBuLA (JS) are THE theme and effects system for all RaBbLE front-end applications. Any RaBbLE app — World, a rablet, a standalone page — gets the full system by linking one CSS bundle and one JS bundle. World is the first/reference consumer, not the owner. See them all in the gallery. Start at `RaBbLE-Design-System.md`.

Inventories are generated; this page covers loading, theming and effects.

---

## CDN Consumption

### Production bundles

| Bundle | URL |
|---|---|
| Aether CSS | `https://aether.joinrabble.world/v0.1.0/aether.min.css` |
| NeBuLA JS | `https://nebula.joinrabble.world/v0.1.0/nebula.iife.js` |

### Local dev (flip-point)

`RaBbLE-World/world/js/RaBbLE-config.js` auto-detects `localhost` and sets:

```
RABBLE_AETHER_URL → /aether/v0.0.0.0/aether.css
RABBLE_NEBULA_URL → /nebula/v0.0.0.0/nebula.iife.js
```

These paths are served by `spells/dev-serve.sh` (the CDN mock). Start with `bash ../RaBbLE-Grimoire/spells/dev-serve.sh`, never run `esbuild` or `dev-cdn.js` directly.

### Loaders

World uses two loader scripts that inject the bundles and monitor for failures:

| File | Role |
|---|---|
| `world/js/RaBbLE-aether.js` | Injects Aether `<link>`, marks `<html data-aether="failed">` on error |
| `world/js/RaBbLE-nebula-loader.js` | Injects NeBuLA `<script>`, exposes failure banner |

In production `RABBLE_NEBULA_URL` is read at runtime. In the IIFE build the global is `window.NeBuLA` (capital N, capital B, capital U, capital L, capital A — always exact).

### Gallery

`RaBbLE-NeBuLA/gallery/` shows every live component, element and effect. If it is not there it is not a framework part.

---

## Aether Design Tokens

All tokens are CSS custom properties set on `:root`. Never use raw hex — always reference a `var(--rabble-*)` token.

### Color palette

| Token | Role |
|---|---|
| `--rabble-magenta` | Hot Magenta — primary signature |
| `--rabble-cyan` | Electric Cyan — secondary neon |
| `--rabble-violet` | Soft Violet — tertiary accent |
| `--rabble-pink` | Outrun Pink — grid/horizon |
| `--rabble-void` | Deepest void — boot, full-bleed |
| `--rabble-bg` | Primary background |
| `--rabble-surface` | Elevated surface — panels, sidebars |
| `--rabble-raised` | Cards, inputs, popups |
| `--rabble-border` | Inactive borders, dividers |
| `--rabble-text` | Primary readable text |
| `--rabble-muted` | Secondary, dimmed |
| `--rabble-dimmer` | Tertiary — barely visible |
| `--rabble-red` | Error / urgent |
| `--rabble-green` | Success / clean |
| `--rabble-yellow` | Warning / staged |

### Component accent

`--rabble-accent` is the per-element accent var (default: `--rabble-magenta`). Override inline or via `.rabble-accent-*` modifier class. Used by cards, badges, panels, overlays.

### Neon system (Modular Neon)

| Token | Role |
|---|---|
| `--aether-neon` | Intensity dial 0.0–1.0. Scale all glow blur/opacity. Registered `@property`. |
| `--aether-grad-a` | Primary gradient pole (default: magenta). Change to re-skin all signature gradients. |
| `--aether-grad-b` | Secondary gradient pole (default: cyan). |

Switch to low-glow mode: `document.documentElement.dataset.aether = 'muted'` (sets `--aether-neon: 0.2`, defined in `assets/theme/rabble-theme.css`).

### Pre-computed glow shadows

Scale automatically with `--aether-neon`:

| Token family | Sizes |
|---|---|
| `--rabble-glow-magenta-sm/md/lg` | 6 / 14 / 28 px blur |
| `--rabble-glow-cyan-sm/md/lg` | 6 / 14 / 28 px blur |
| `--rabble-glow-violet-sm/md` | 6 / 14 px blur |

### Typography

| Token | Value |
|---|---|
| `--rabble-font-mono` | 'Share Tech Mono', 'Space Mono', monospace |
| `--rabble-font-ui` | 'Exo 2', 'Rajdhani', sans-serif |
| `--rabble-font-hero` | 'Orbitron', 'Exo 2', sans-serif — OS lockups, wordmark, brand crawls |
| `--rabble-fs-hero..nano` | Fluid type scale: hero clamp(48px,7vw,96px) … nano 10px |
| `--rabble-tracking-display/eyebrow/ui/body/mono` | Letter spacing tokens |
| `--rabble-lh-display/heading/body` | Line height tokens |

### Spacing, radius, motion

| Family | Tokens |
|---|---|
| Spacing | `--rabble-space-1..8` → 4 / 8 / 12 / 16 / 24 / 32 / 48 / 64 px |
| Radius | `--rabble-radius-sm/md/lg/xl/pill` → 4 / 8 / 12 / 20 / 9999 px |
| Transitions | `--rabble-t-fast/med/slow` → 120 / 220 / 420 ms; `--rabble-ease-snap`, `--rabble-ease-glow` |

### Glass and gradient shortcuts

| Token | Description |
|---|---|
| `--rabble-glass-78` | `color-mix(in srgb, --rabble-surface 78%, transparent)` |
| `--rabble-glass-80` | `color-mix(in srgb, --rabble-raised 80%, transparent)` |
| `--rabble-gradient-primary` | 135deg grad-a → violet |
| `--rabble-gradient-scan` | 90deg grad-a → grad-b |
| `--rabble-gradient-holo` | 90deg 4-stop grad-a → grad-b → violet → grad-a |

### Harmony / motion tokens

| Token | Role |
|---|---|
| `--harmony-angle` | Registered `@property <angle>` — drives `harmony-spin` conic gradient |
| `@keyframes harmony-spin` | Animates `--harmony-angle` 0→360deg (uses by `.rabble-border-harmony`) |
| `@keyframes harmony-scroll` | Scrolls gradient left-right (used by `.rabble-harmony-line`) |
| `@keyframes harmony-glow` | Cycles box-shadow through cyan→violet→magenta (used by `.rabble-border-harmony`) |

---

## Aether Classes

Generated list: `RaBbLE-Design-Reference.md` (S358: the hand-written tables here described the pre-S356 gradient buttons and lifted cards).

---

## NeBuLA Custom Elements

See `../RaBbLE-NeBuLA/RaBbLE-NeBuLA-API.md`.

---

## NeBuLA UI Factories (`window.NeBuLA.ui.*`)

DOM/SVG factory functions; no custom elements required.

| Factory | Returns | Description |
|---|---|---|
| `createEntityMini(entityId, { size })` | `{ el, destroy() }` | Scaled SVG mini-entity: particle haze + twin orb-eyes. `entityId` one of `e-rabble / e-aether / e-nebula / e-score / e-scribble / e-os`. |
| `createGrimoireEye(opts)` | `{ el, setColor(c), setSummoning(b), triggerBlink(), startBlinkLoop():()=>void, destroy() }` | SVG Watching Entity eye: random blink schedule, pupil contraction + color shift during summoning. `opts.color` default `#bf5fff`. |
| `createAmbientEye(opts)` | `{ el, …controls, destroy() }` | Slow ambient resting eye: pupil pulse + iris drift, no interaction. |
| `createEntityBody(opts)` | `{ el, setColor(c), setCenter(el), setSummoning(b), destroy() }` | Animated SVG rune ring: 3 concentric layers at different spin speeds, 12 unicode runes. Color via `--ring-color`. |

---

## NeBuLA Effects (`window.NeBuLA.effects.*`)

### Factory effects — `effect(target, opts) → { start(), stop(), setParams(opts) }`

**`target` MUST be a sized container element with `position:relative` (or `absolute`/`fixed`). The effect injects its own `<canvas style="position:absolute;inset:0;pointer-events:none">` into the target. Passing a `<canvas>` element produces a silent blank — no error.**

```html
<div class="fx" style="position:relative;width:360px;height:240px"></div>
<script>
  NeBuLA.effects.starfield(document.querySelector('.fx'), { count: 180 }).start();
</script>
```

| Name | Key opts | Description |
|---|---|---|
| `starfield` | `count` (180), `drift` (1.0), `depthLayers` (3), `palette` | Depth-layered Canvas2D star field: parallax, cursor-reactive, subtle constellation lines, twinkle. Mobile auto-caps at 100 stars. Palette resolved from Aether CSS vars at runtime. |
| `streaks` | `spawnProb` (0.0022), `decay` (0.016), `palette`, `glitch` | Rare passing signal transmissions — velocity + decay line segments. `glitch: true` raises spawn rate ×9. |
| `constellation` | `palette` | Lines drawn from star positions to cursor (reach radius ~130px, per-line alpha fades with distance). **Must be layered with `starfield` on the same target** — reads star positions from the shared render loop; mounting without `starfield` produces no output. |
| `haze` | `palette` | 3 drifting radial blob hazes rendered at 1/8 resolution; CSS upscales for free GPU blur. Violet / magenta / cyan blobs, repaint every 4th frame. |

### Class effects (legacy API, `new` instantiation)

| Name (export) | Class | Description |
|---|---|---|
| `entropy` | `EntropyShader` | Entropy shader effect |
| `ambientField` | `AmbientField` | Ambient particle field |
| `attractor` | `EntropyAttractor` | Entropy attractor |
