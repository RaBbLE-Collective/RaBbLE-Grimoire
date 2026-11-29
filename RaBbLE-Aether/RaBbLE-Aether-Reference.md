# RaBbLE-Aether reference

> Moved verbatim from the RaBbLE-Aether README in S372, when READMEs were cut to overview, quickstart and doc map. Content below was **not re-audited** during the move: check a command or version against the code before relying on it.

## Style your own elements

Use the `--rabble-*` variables instead of colour values, so your page follows the palette:

```css
.panel {
  color: var(--rabble-text);
  background: var(--rabble-surface);
  border: 1px solid var(--rabble-border);
  box-shadow: var(--rabble-glow-cyan-sm);
}
```

The full list of variables is in `assets/palette/rabble-palette.css`. The colours themselves are defined in the [RaBbLE palette](https://github.com/RaBbLE-Collective/RaBbLE-Grimoire/blob/main/RaBbLE-Agent/RaBbLE-Palette.md).

## Turn the glow down

```html
<html data-aether="muted">
```

Or set the intensity yourself, anywhere from `0` to `1`:

```css
:root { --aether-neon: 0.5; }
```

## Build from source

```bash
npm install
npm run build        # writes dist/aether.min.css
```
