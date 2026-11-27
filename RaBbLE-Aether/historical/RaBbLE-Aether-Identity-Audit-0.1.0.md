# RaBbLE-Aether-Identity-Audit-0.1.0.md

```
transcribe ~ aether >> every 0.1.0 component group rendered and graded for RaBbLE feel vs AI tells // %AUDIT_S356%
```

> Purpose: let a model (or Mark) raise the RaBbLE identity of each Aether component and cut the vibe-coded tells, so anyone who uses the library gets the RaBbLE design language without trying hard. Same method as `RaBbLE-NeBuLA/historical/RaBbLE-NeBuLA-Identity-Audit-0.1.0.md` (rubric, tells T1..T12, grades, card format), with Aether-specific tells added as T13+.
> **S358:** both `examples/gallery.html` pages are replaced by `RaBbLE-NeBuLA/gallery/` (`stage.html?c=<id>`, see `RaBbLE-NeBuLA-Gallery.md`). Aether ids `keys` and `hard` folded into `buttons`, `cards`, `inputs`, `tabs`. The `-key`, `-plate` and `-hard` alias classes below were never released and are removed: use `.rabble-btn`, `.rabble-card`, `.rabble-input`.
> Renders: `RaBbLE-Aether/gallery/0.1.0/*.png`, made with `RaBbLE-Aether/examples/gallery.html?c=<id>` (headless Chromium, 1280x800, S356).
> Source rendered: Aether `new-horizons`, `package.json` 0.1.0, `dist/aether.css` banner `0.1.0+253dd63`. Palette: `RaBbLE-Agent/RaBbLE-Palette.md`. Rules: `RaBbLE-Theme-System.md`, `RaBbLE-Frontend-Guide.md` (palette vars only, no raw hex).
> Audit only: no Aether CSS was changed. Every "Do" below is an instruction for a later session.

**Honesty notes.** Stills cannot show motion, so the shimmer sweep, the holo text cycle, the neon flicker, grid drift, status pulse and the conic harmony ring are graded from code and marked `(code)`. Hover and active were captured by real pointer events for buttons, cards and nav only. Focus rings were captured by script focus in headless Chromium, which does not always paint `:focus-visible`; the input focus shot looked identical to rest, so treat input focus as "too subtle to see" and verify in a headed browser. Web fonts (Orbitron, Exo 2, Share Tech Mono) came from Google Fonts at render time; offline they fall back and the look changes. Things not rendered are listed in UNGRADED, not guessed.

---

## How to read the grades

Two scores and a letter per component, same as the NeBuLA audit.

- **R (RaBbLE feel), 1 to 5.** 5 = could only be RaBbLE. 1 = could be any app.
- **T (AI tells), 1 to 5.** 5 = reads vibe-coded at a glance. 1 = no tells.
- **Letter.** A: ship as the reference. B: small fixes. C: recognisable but generic in places, fix before it represents the brand. D: rework.

### What counts as RaBbLE (raise R)
1. Palette discipline: only Aether tokens, void backgrounds, luminosity hierarchy, off-white never pure white.
2. Instrument and hardware honesty: bezels, seams, engraved labels, sockets, pressed-in controls, not floating cards.
3. Two poles: cyan and magenta opposed; violet tertiary; pink is the horizon.
4. The outrun grid and horizon used as structure.
5. Specific, named things: mono labels, state words (`calm`, `curious`), the real wordmark casing `RaBbLE`.
6. Restraint: glow only on the thing that is active.

### AI tells (raise T). T1..T12 are reused from the NeBuLA audit; T13+ are Aether-specific.
| Tell | What it looks like in Aether | Fix |
|---|---|---|
| T1 Generic space wallpaper | Not found in Aether CSS (starfield lives in NeBuLA) | n/a |
| T2 Same-size repeated units | Every tone chip, badge, dot and card uses the same radius and the same 1px tinted border | Vary shape by role (see T14, T17) |
| T3 Stock symbol icons | `*` glyph in whisper and statusbar examples, `◈ ▸` sigils in `.rabble-log-who` comments | Draw kernel-grid glyphs; no Unicode as icon |
| T4 Placeholder copy | Not in CSS; the docs examples use "Action" | Use organ and state words in every doc sample |
| T5 Off-palette colour | Raw `rgba(255,121,198,...)`, `rgba(191,95,255,...)`, `#222340`, white overlays in component CSS | Resolve through tokens; add the missing alpha tokens |
| T6 Glow as the only idea | Glow on primary button, hover cards, status pill, section header, eyebrow, links, hr, overlay login, whisper glyph | Glow only on the active element; hard edge for the rest |
| T7 Gradient border on a rounded rectangle | `.rabble-card::before` gradient bar, `.rabble-border-harmony` conic ring, gradient fills on every default button | Seam, bevel, bracket or single coloured edge |
| T8 Spinner geometry | Not found | n/a |
| T9 Unstyled leftovers | `<select>`, checkbox, textarea, `<table>`, disabled and invalid states have no Aether look | Style them or document that they do not exist |
| T10 Em dashes and chatty comments | 91 em dashes in Aether CSS (all in comments); 13 AGENT.md, 26 CONTEXT.md, 51 Visual-Spec; 58 across the three Grimoire guides | Colons and periods; one-line comments |
| T11 Cyan only, or violet only | Mostly fine; the muted theme leaves one blue-violet default | Keep two poles |
| T12 Everything centred and symmetric | Examples centre one object in a void | Off-axis, diagonal placement |
| **T13 Neon-gradient button** | Magenta to violet 135deg fill on the default button, cyan to violet on `-cyan`, white text, outer bloom | Matte raised surface, coloured edge, glow only on active |
| **T14 Hover lift and shimmer** | `translateY(-2px)` plus double glow, `::before` white sweep, card `translateY(-4px)` with top gradient bar | Remove lift and shimmer; hover = border colour change only |
| **T15 Wordmark casing broken** | `.rabble-brand-text` uppercases the brand: "RABBLE"; `.brandmark` same | `text-transform: none` on every wordmark; the brand is `RaBbLE` |
| **T16 Duplicated, conflicting rules** | `.rabble-card`, `.rabble-btn`, `.rabble-log-line` each defined twice; base and components both define scanlines, vignette, floor, brand text | One definition per class; delete the earlier or later copy |
| **T17 Pill and 8px rounding everywhere** | 8px and 9999px radii on nearly all controls | Use the radius scale deliberately: 2px or 0 for instruments, pill only for status |
| **T18 Missing states** | No disabled, invalid, loading or selected style for buttons and inputs; tabs and tables absent | Add states; see cross-cutting rule 5 |
| **T19 Tokens that do not re-skin** | `--aether-grad-a` set on a descendant does not change the button gradient (resolved at `:root`) | Define gradient tokens with `var()` at use site, or document root-only |

### Measured evidence (grep over `assets/`, S356)
- Raw `#rrggbb`: components 0 (good), motion 0, palette 30 (sanctioned source), theme 28 (muted overrides), base 10 (all are `var(--x, #fallback)` defaults, duplicated from components).
- `rgba()` literals: components 49, base 16, palette 21, theme 18. `var(--rabble-*)` uses in components: 318. Ratio roughly 6:1 in favour of tokens: good, but the 49 are the off-token tints (violet 0.08 to 0.4, pink 0.24 to 0.65, white 0.03 to 0.15).
- Gradients: components 27, base 15, motion 8, palette 4 (plus the three signature gradient tokens).
- Shadow lines (box-shadow, text-shadow, drop-shadow): components 57, motion 19, base 8. `text-shadow` alone 12 in components: eyebrow, section header, links, status text all glow.
- `transition: all`: 0 (good). Generic `ease` timings: 11 vs 11 using `cubic-bezier` or `--rabble-ease-*` tokens.
- Hover lifts (`translateY(-n)`): 4 in components (button -2, ghost -1, secondary -1, card -4) plus 6 in motion keyframes.
- Shimmer sweep `::before` pseudo-element: 1 (`.rabble-btn::before`, white 15 percent, 0.5 s).
- Border radius: 8px (`md`) on 8 rules, pill on 5, 50% on 2, 12px on 2. One scale, used almost uniformly.
- Pure white: `color: white` on `.rabble-btn` (violates "off-white never pure white").
- Hardcoded `font-size` px: 30 vs 4 using `--rabble-fs-*`; hardcoded `padding/margin/gap` px: 34 vs 21 using `--rabble-space-*`.
- Legacy aliases: 60 lines of `rc-` and `rd2-` selectors and tokens still shipped.
- `!important`: 4 (all visibility helpers, acceptable).
- Em dashes: 91 in CSS comments; 0 in `content:` strings.

---

## Grade table

| Component group | R | T | Grade | One-line verdict |
|---|---|---|---|---|
| Tokens: palette and semantic colour | 4.5 | 1.5 | A- | The strongest part. Void, two poles, off-white text, no pastels |
| Tokens: glow, elevation, spacing, radius, type | 3.5 | 2.5 | B- | Good scales; glow tokens invite glow everywhere; radius scale is generic |
| Themes (neon dial, muted, poles) | 3.5 | 2.5 | B- | Neon dial is a real idea; scoped re-skin does not work; muted leaves tell intact |
| Typography (wordmark, eyebrow, display, mono) | 3.5 | 3 | C+ | Right faces; wordmark is uppercased; holo gradient text is the tell |
| Buttons (all variants) | 2 | 4.5 | D | Gradient, shimmer, lift, bloom: the textbook neon button |
| Cards | 2.5 | 4 | C- | Left stripe plus rounded corners plus hover lift and gradient bar; defined twice |
| Inputs and fields | 3 | 3 | C | Mono face is right; subtle focus; no disabled, invalid, select, checkbox |
| Status: pills, dots, tags, badges, progress | 3.5 | 3 | C+ | Mono caps tags are good; all are the same tinted pill |
| Navigation (nav, statusbar, dock) | 3.5 | 3 | C+ | Statusbar and dock read as instruments; nav has underline gradient and link glow |
| Panels, glass, overlay, whisper | 3 | 3.5 | C | Glass blur plus ring plus bloom; login modal is a glowing rounded box |
| Chat, log, terminal | 3.5 | 3 | C+ | Mono log voice is right; bubbles are standard chat bubbles |
| Backgrounds (scanlines, vignette, grid, floor, horizon) | 4 | 2 | B+ | Outrun floor and horizon are identity; some layers too faint to register |
| Layout utilities and tables/tabs | n/a | n/a | UNGRADED | Not rendered here; tabs and tables do not exist |

---

## Component cards

Each card: image, what is RaBbLE, tells found, and **model instructions** (do exactly these).

### 1. Tokens: palette and semantic colour  A-  (R 4.5, T 1.5)
![tokens](gallery/0.1.0/tokens.png)
- RaBbLE: void `#0a0010` as ground, magenta and cyan as poles, violet and pink as supporting tones, text off-white `#e8e6f0`, a documented dim tone that says "decorative only". The tokens are the identity.
- Tells: green `#50fa7b` and yellow `#f1fa8c` are the Dracula greens and yellows, the most generic values in the set (T5 mild). `--rabble-elevation-3: #222340` is a raw hex outside the palette doc (T5). The three gradient tokens make blending the default (T7).
- Do: add `--rabble-elevation-3` to the palette doc or derive it with `color-mix(in srgb, var(--rabble-raised) 85%, var(--rabble-violet))`. Add alpha tokens for the tints actually used (`--rabble-pink-24`, `--rabble-white-06`, `--rabble-black-05`) so no component CSS needs a raw `rgba()`. Keep the gradient tokens but mark them in the palette doc as "signature moments only: wordmark and Pocket ring".

### 2. Tokens: glow, elevation, spacing, radius, type  B-  (R 3.5, T 2.5)
- RaBbLE: the neon dial multiplies every glow, so a single value changes the whole mood. Spacing is a clean 4-8-12-16-24-32-48-64 scale. Type has three real faces (hero, UI, mono) and tracking tokens.
- Tells: glow tokens exist in sm, md, lg sizes for three colours, which makes glow the easy answer (T6). Radius tokens are 4, 8, 12, 20, pill: a soft-UI scale (T17). Elevation uses shadow only, no bevel or seam token (T7).
- Do: add `--rabble-radius-hard: 0` and `--rabble-radius-edge: 2px` and document them as the default for controls; keep `md` and `pill` for status and chips only. Add an instrument token set: `--rabble-edge-w: 1px`, `--rabble-edge-press: 3px` (the bottom edge used by the pressed state, see Buttons). Rename `--rabble-glow-*` docs to say "active state only". Add `--rabble-glow-active` (one composite) and discourage direct use of the 18 sm/md/lg tokens in components.

### 3. Themes: neon dial, muted, pole recolour  B-  (R 3.5, T 2.5)
![themes](gallery/0.1.0/themes.png)
- RaBbLE: `--aether-neon` is a real idea: one dial from lights-off to full neon. Muted is a calm "night" mode.
- Tells: setting `--aether-grad-a` on a wrapper changes nothing (bottom-left panel is identical to default) because the gradient tokens resolve at `:root` (T19). Muted leaves the cyan button as a blue-violet gradient and the card stripe still glows (T13). In muted the neon dial is 0.2 but the 135deg gradient remains the loudest thing.
- Do: define the three gradient tokens as plain custom properties holding `var(--aether-grad-a)` strings inside each component that uses them, or register `--aether-grad-a/b` with `@property` as `<color>` so `:root` resolution is not the barrier; verify with the themes shot (wrapper must change). Add `[data-aether="muted"]` overrides that drop button gradients to flat fills. Add a `[data-aether="hard"]` variant (neon 0, no bloom) as the default for dense tooling pages. State in the Theme System doc that pole recolouring works only at `:root` until fixed.

### 4. Typography  C+  (R 3.5, T 3)
![type](gallery/0.1.0/type.png)
- RaBbLE: Orbitron for lockups, Exo 2 for UI, Share Tech Mono for labels is a distinctive stack; the `rabble-brand-flow` comment states a real brand rule ("RaBbLE is never all-caps, never stretched").
- Tells: `.rabble-brand-text` and `.brandmark` render the wordmark as "RABBLE" (T15), contradicting the rule in the CSS itself. Holographic gradient text (`brand-text`, `brand-text-2`, `brand-flow`) is the canonical "AI gradient headline" (T7, T13). Eyebrow, section header and links all carry cyan `text-shadow` (T6). Wide-tracked Exo 2 caps on `rabble-display` is a common sci-fi default (T2).
- Do: set `text-transform: none; letter-spacing: 0` on `.rabble-brand-text`, `.rabble-brand-text-2` and `.brandmark`. Keep exactly one gradient wordmark class (`brand-flow`) and make the other two solid `--rabble-text` with a coloured underline seam. Remove `text-shadow` from `.rabble-eyebrow`, `.rabble-section-header`, `a`, and `.sb-*`; give links a 1px underline in `--rabble-cyan` instead and glow only on `:focus-visible`. Replace `drop-shadow` on `.rabble-brand-text` (code).

### 5. Buttons  D  (R 2, T 4.5)
![buttons](gallery/0.1.0/buttons.png)
![buttons hover](gallery/0.1.0/buttons-hover.png)
![buttons active](gallery/0.1.0/buttons-active.png)
- RaBbLE: uppercase tracked UI label, `--rabble-font-ui` weight 600, focus ring in cyan. That is all.
- Tells: default fill is a 135deg magenta to violet gradient with white text and a magenta bloom (T13). Hover adds a second violet bloom, a 2px lift, and a white shimmer sweep via `::before` (T14, code for the sweep; the lift and double bloom are visible in the hover shot). `.rabble-btn-cyan` is cyan to violet at 135deg (T13) and violet is not the opposed pole. `color: white` is pure white. Disabled buttons render identical to enabled in the shot (T18). `.is-secondary` is the only variant that reads `--rabble-accent`, so tones are not general. The pill variant is the stock rounded gradient pill (T17). The active shot barely differs from hover: there is no pressed state.
- Do (this is the direction Mark chose; it is already prototyped in `RaBbLE-Pocket/companion-app/web/public/portal.css`, `#flasher .rabble-btn`): replace the `.rabble-btn` rules with
  ```css
  .rabble-btn { background: var(--rabble-raised); color: var(--rabble-text);
    border: 1px solid var(--rabble-border); border-bottom-width: 3px;
    border-radius: var(--rabble-radius-edge, 2px); box-shadow: none;
    text-transform: uppercase; letter-spacing: var(--rabble-tracking-ui); font-weight: 600;
    transition: border-color var(--rabble-t-fast) var(--rabble-ease-snap), background var(--rabble-t-fast) var(--rabble-ease-snap); }
  .rabble-btn::before { content: none; }
  .rabble-btn:hover { background: var(--rabble-surface); border-color: var(--rabble-accent); }
  .rabble-btn:active { border-bottom-width: 1px; margin-top: 2px; }
  .rabble-btn:focus-visible { outline: 2px solid var(--rabble-magenta); outline-offset: 2px; }
  .rabble-btn:disabled, .rabble-btn[aria-disabled="true"] { opacity: .45; cursor: not-allowed; border-bottom-width: 1px; }
  .rabble-btn.is-active { border-color: var(--rabble-accent); box-shadow: var(--rabble-glow-md) color-mix(in srgb, var(--rabble-accent) 40%, transparent); }
  ```
  Tones: `.rabble-btn-cyan` becomes `--rabble-accent: var(--rabble-cyan); color: var(--rabble-cyan); border-color: var(--rabble-cyan)` only. Delete the gradient, the `::before` shimmer, every `translateY` and the second bloom. `.rabble-btn-ghost` = transparent background, muted text, no border until hover. `.rabble-btn-pill` stays only for status chips, not actions; remove from docs examples. Make every tone variant read `--rabble-accent` so `.rabble-accent-*` works on all buttons. Replace `color: white` with `var(--rabble-text)`. Then delete the `#flasher .rabble-btn` override in Pocket and re-render.

### 6. Cards  C-  (R 2.5, T 4)
![cards](gallery/0.1.0/cards.png)
![cards hover](gallery/0.1.0/cards-hover.png)
- RaBbLE: accent stripe on the left via `--rabble-accent` is a usable data cue (owner colour); mono-adjacent title spacing.
- Tells: the hover state lifts the card 4px, adds a drop shadow plus violet bloom, and animates a magenta-to-cyan 2px bar across the top (T14, T7); visible in the hover shot as the rainbow top edge. `.rabble-card` is defined twice (section 5 and section 16) with different padding, background, hover; the later one wins and drops the 28px padding, so cards render with no inner padding unless the host adds it (T16; the shot needed inline padding). `.is-active` and `.is-raised` use large soft glows (T6). 12px radius with a coloured left border is the generic "callout card" (T17).
- Do: keep one `.rabble-card`: `background: var(--rabble-raised)`, 1px `--rabble-border`, `border-left: 3px solid var(--rabble-accent)`, radius `var(--rabble-radius-edge)`, padding `var(--rabble-space-5)`, no `overflow: hidden` unless needed. Hover = `border-color` to accent only, no lift, no top bar, no shadow. `.is-active` = accent border all round plus an inset 1px line, no glow. Delete the `.rabble-card-magenta|cyan|violet` duplicates (they are what `.rabble-accent-*` already does) or alias them to it. Give the stripe a variation that carries data: width 3px normal, 6px when `.is-active`.

### 7. Inputs and fields  C  (R 3, T 3)
![inputs](gallery/0.1.0/inputs.png)
- RaBbLE: mono face, uppercase mono field labels, violet caret, dimmer placeholder.
- Tells: 8px radius on a translucent blue fill is the stock dark input (T17). Focus is a 0.45 violet border and an 18px violet halo that is faint in the shot (T6, T18). Disabled, invalid, select, checkbox and textarea look default or identical to the filled input (T9, T18). Placeholder uses `--rabble-dimmer`, whose own token comment says it is not for text.
- Do: input = `background: var(--rabble-bg)`, `border: 1px solid var(--rabble-border)`, `border-bottom: 2px solid var(--rabble-border)`, radius edge, no translucent fill. Focus = bottom border `var(--rabble-cyan)`, no halo. `.typing` = bottom border magenta. Add `:disabled` (opacity .45), `[aria-invalid="true"]` (border `--rabble-red`, label red), `select.rabble-input` (custom caret from a token SVG data URI), `input[type=checkbox].rabble-check` (square 14px, filled accent when checked), `textarea.rabble-input`. Placeholder to `--rabble-muted`. Add these to the gallery as already present test cells.

### 8. Status: pills, dots, tags, badges, progress  C+  (R 3.5, T 3)
![status](gallery/0.1.0/status.png)
- RaBbLE: mono, uppercase, tracked, small; `offline` dot loses its glow and pulse; the dot colours (cyan online, magenta busy, violet idle) carry state. Progress bars are 2px hairlines.
- Tells: three near-identical components do one job (status-pill, tag, badge, plus legacy `.pill`) (T16). All are 9999px or 4px rounded rectangles with a 12 percent fill and a 20 percent border of the same hue (T17). Legacy `.pill` is the generic green glowing pill (T6). Status dot pulses forever, including `online` (code; motion should signal change, not steady state).
- Do: one chip system: `.rabble-tag` (square 2px, mono caps, tone via `--rabble-accent`) for labels, `.rabble-status` (dot plus word, no pill, no fill) for state. Remove the fill tint; use a 1px accent border only. Animate the dot only on state change. Alias `.rabble-badge`, `.rabble-status-pill`, `.pill` to the new classes, then remove in the next minor. Add tones red, yellow, pink to `.rabble-tag-*` (only magenta, cyan, violet, green exist). Make the 2px progress fill solid accent, no glow.

### 9. Navigation: nav, statusbar, dock  C+  (R 3.5, T 3)
![nav](gallery/0.1.0/nav.png)
![nav hover](gallery/0.1.0/nav-hover.png)
- RaBbLE: the waybar-style three-zone statusbar and the bar-to-pane dock read as instruments; mono labels; entity state word in the centre zone.
- Tells: nav links have a cyan glow at rest (T6) and the active link glows magenta. The brand mark prints "RABBLE" (T15). The gradient hairline under the nav is a stock gradient rule (T7). `.statusbar`/`.sb-*` and `.rabble-statusbar` duplicate each other (T16). No tabs, breadcrumbs, pagination or segmented control exist (T18).
- Do: remove `text-shadow` from nav links and `sb-*`; active link = 2px bottom border in accent, not glow. Replace the gradient hairline with `border-bottom: 1px solid var(--rabble-border)` plus a 24px accent segment at the left. Fix wordmark casing. Delete `.statusbar/.sb-*` in favour of `.rabble-statusbar-zone`. Add `.rabble-tabs` (mono caps, square, selected = border-top accent plus raised fill), designed in the same hard-edge grammar as the button.

### 10. Panels, glass, overlay, whisper  C  (R 3, T 3.5)
![panels](gallery/0.1.0/panels.png)
- RaBbLE: glass over void is a legitimate surface for the HUD context; the conic harmony ring is a signature (code for the rotation).
- Tells: `.rabble-panel` carries a dual magenta and cyan 28px halo at rest (T6). `.rabble-overlay-login` has `0 0 28px` and `0 0 64px` accent bloom (visible as the cyan fog in the shot) on a rounded box (T6, T7, T17). Whisper uses a left accent stripe on a rounded card: the same pattern as the card (T2). The panel collapses to content width in a flex column unless given width (T9).
- Do: panel = `--rabble-surface`, 1px border, optional 2px accent top edge; no halo. `.rabble-border-harmony` stays but opt-in for hero panels only; document it as one per page. Login overlay: remove both blooms, keep a 1px accent border and a 2px accent top edge, radius edge. Whisper: replace left stripe with a leader line (1px accent) from the target, mono text. Set `.rabble-panel { width: 100% }` or document it.

### 11. Chat, log, terminal  C+  (R 3.5, T 3)
![chat](gallery/0.1.0/chat.png)
![terminal](gallery/0.1.0/terminal.png)
- RaBbLE: mono voice, role sigils (`rabble`, `sys`, `user`) and a tagged log line (OK, WARN, ERR, RBL) is genuinely instrument-like; entity speaks in magenta, system is muted italic.
- Tells: bubbles are the stock rounded chat bubble with one flattened corner (T17); entity bubbles use cyan text on cyan tint, i.e. the entity is coloured as a user-interface accent rather than as the magenta pole (T11). `.rabble-log-line` is defined twice with different layouts, and in the terminal shot the ts, tag and message columns do not align (T16). Askbox input shows a nested cyan outline from the global `:focus-visible` inside the accent border (visible as the double ring around "say something") (T6, T9).
- Do: drop bubbles; use a log of lines with a 2px left rule coloured by speaker (entity magenta, user cyan, system border). One `.rabble-log-line` rule: `display: grid; grid-template-columns: 8ch 5ch 1fr` so ts, tag, msg align. In `.rabble-askbox-input input` set `outline: none; box-shadow: none` to stop the inner ring, and let the container's `:focus-within` draw one ring. Cursor stays (it is a good detail).

### 12. Backgrounds: scanlines, vignette, grid, floor, horizon  B+  (R 4, T 2)
![backgrounds](gallery/0.1.0/backgrounds.png)
- RaBbLE: the outrun floor with perspective, the neon horizon line, and the CRT sweep belong to the entity's world; they are structure, not wallpaper.
- Tells: scanlines at 5 percent, chromatic at 1.5 percent and the crt-sweep at 3 percent are almost invisible in the shot (`chromatic` renders as nothing) (too timid, the inverse of T6). `.rabble-tint-radial` is a generic soft radial glow. `drop-shadow` on the moving floor (`filter`) is expensive and blooms the lines (T6, code for drift). Raw pink `rgba(255,121,198,...)` in the floor (T5). Scanlines, vignette, floor and horizon are defined in both base and components (T16).
- Do: keep one definition (components) and delete the base copy. Raise scanlines to 0.08 alpha with a 4px pitch so they register; drop `.rabble-chromatic` or make it a 1px magenta/cyan offset on text only. Move the floor colour to `var(--rabble-pink)` with `color-mix` for alpha; replace `drop-shadow` with a plain brighter nearest line. Make the horizon `--rabble-magenta` at full strength at the vanishing point and keep the double glow only on that line (it is the one allowed glow). Remove `.rabble-tint-radial` or replace it with a hard diagonal pole split (magenta bottom-left, cyan top-right) at 6 percent.

---

## Cross-cutting rules for a model improving these

1. **One definition per class.** `.rabble-card`, `.rabble-btn`, `.rabble-log-line`, and the overlay, floor and brand-text blocks exist twice (base and components, or sections 4/5 and 16). Merge, delete the extras, and add a CI grep: `awk '/^\.[a-z-]+ *\{/{print $1}' assets/components/rabble-components.css | sort | uniq -d` must be empty.
2. **Hard edge by default, glow when active.** Rest and hover change colour of an edge. Bloom is reserved for `.is-active`, the horizon, and the focused input ring. Success check: `grep -c "box-shadow\|text-shadow\|drop-shadow" assets/components/rabble-components.css` falls from 57 to under 15.
3. **No hover lift, no shimmer.** `grep -n "translateY(-" assets/components` returns nothing; `grep -n "left: -100%" assets/components` returns nothing.
4. **Poles, not gradients.** Cyan and magenta are opposed poles; violet is tertiary; the only gradients allowed are the wordmark and the horizon. Success check: components gradient count from 27 to under 8, no `135deg`.
5. **Every component has the full state set:** rest, hover, focus-visible, active (pressed), disabled, and where relevant invalid and selected. Add tabs and a table as components (`.rabble-tabs`, `.rabble-table`) so consumers stop inventing their own.
6. **Tokens, not literals.** Success check: `grep -nE "rgba?\(|#[0-9a-fA-F]{3,6}" assets/components assets/motion` returns nothing outside `@keyframes`. Add the missing alpha tokens (rule from card 1).
7. **Radius is meaningful.** Controls 0 or 2px, panels 2 or 4px, pill only for status. Radius 8 and 12 stay in the token set for consumers but are not used in the shipped components.
8. **Wordmark is `RaBbLE`.** No `text-transform: uppercase` on any element that prints the brand.
9. **No em dashes** in CSS comments, docs, and examples (91 in CSS, 150+ across Aether and the three Grimoire guides). One-line comments saying why.
10. **Docs examples use real words** (organ names, state words), not "Action" and "Lorem".
11. **Reference check:** place the new button and card next to `pocket.png` from the NeBuLA audit and ask whether they come from the same hand (hard edge, one coloured edge, mono labels).
12. **Pocket override is the spec.** Once the new `.rabble-btn` lands, delete the `#flasher .rabble-btn` override in `RaBbLE-Pocket/companion-app/web/public/portal.css` and any `rc-`/`rd2-` aliases still unreferenced (60 lines).

## Re-run

```bash
cd RaBbLE-Aether && npm run build:dev            # dist/aether.css
python3 -m http.server 8081                      # serves examples/ and dist/
# open http://localhost:8080/gallery/stage.html?c=<id>
# ids: buttons cards inputs status nav panels chat terminal type backgrounds tokens themes
# or: bash RaBbLE-Grimoire/spells/dev-serve.sh   (serves /aether/v0.0.0.0/aether.css on :8080; note it maps /examples/ to NeBuLA, so use the 8081 server for this gallery)
```
Headless script: Playwright, 1280x800, `page.goto(...?c=<id>)`, wait for `window.__ready`, 1.2 s settle, screenshot. Hover shots: `page.hover('#b-primary')` (buttons), `#c-hover` (cards), `#n-hover` (nav). Re-score after each change with the same rubric. A component graduates to A when it has no T5, T9, T13, T14, T15, T16 findings and R is 4.5 or higher. If the stylesheet is missing, the gallery prints a "Needs the Aether bundle" message instead of a blank page.

## UNGRADED (not rendered here)
- Layout utilities: `.rabble-container`, `.rabble-grid-2/3/auto`, flex helpers, visibility helpers, `.shell`, `.rabble-page`, `.rabble-sr-only`.
- Motion library (`assets/motion/rabble-motion.css`, 40 keyframes: holo, neon flicker, glow pulses, glitch veil, text shudder, reveal-3d, stagger-in): needs video or a frame series. The glitch veil and text shudder were not mounted.
- Tabs, tables, breadcrumbs, pagination, tooltips, toasts, switches: do not exist in Aether 0.1.0 (see T18).
- Non-CSS theme targets: `themes/firefox`, `gtk3`, `gtk4`, `kvantum`, `vscodium`, `_palette`. They apply the palette to other toolkits and need a host app to render.
- Icons (`assets/icons`, `assets/logos`, `rabble-portal-glyphs.svg`): not a component; grade with the glyph-set work in the NeBuLA audit (cross-cutting rule 2 there).
- Light or high-contrast variants: none ship.
- Mobile and tablet breakpoints: only 1280x800 was rendered.
- Real-hardware colour: the Pocket and Deck LCD gamut differs from the desktop render.

---

## Re-grade after S356 pass

> **Superseded (S356, later the same day):** Mark reversed the opt-in ruling. The hard-edge set below is now the default look, and the `-key`, `-plate`, `-hard` classes stay as working aliases. Read the section "Default promotion after S356" at the end of this file for the current grades. The text in this section describes the opt-in step as it was built.

Source: Aether `new-horizons`, commits `f9fdfeb` (opt-in set), `b3b11c5` (bug fixes), `4a27812` (gallery). Renders: `gallery/after/*.png` (same 1280x800 method; `before-after-*.png` stack the 0.1.0 render over the new one). Nothing was deployed, versioned or published; `dist/` is git-ignored and was only rebuilt locally. Mark's ruling: the new look ships as opt-in classes first, so the default `.rabble-btn`, `.rabble-card`, `.rabble-input` keep their look and their grades. Opt-in classes are graded on their own rows. Every opt-in grade is from still renders only; none has been seen on World or Pocket yet.

### Grades, before and after

| Component group | Before R / T | After R / T | After grade | What moved |
|---|---|---|---|---|
| Tokens: palette and semantic colour | 4.5 / 1.5 | 4.5 / 1.5 | A- | Unchanged. `--rabble-elevation-3` hex and the hex inside the glow tokens are still there |
| Tokens: glow, elevation, spacing, radius, type | 3.5 / 2.5 | 4 / 2 | B | Added `--rabble-radius-hard`, `--rabble-radius-edge`, `--rabble-edge-w`, `--rabble-edge-press` |
| Themes | 3.5 / 2.5 | 4 / 1.5 | B+ | T19 fixed: a wrapper that sets `--aether-grad-a` now re-skins (see `before-after-themes.png`) |
| Typography | 3.5 / 3 | 4 / 2.5 | B- | T15 fixed: wordmark prints RaBbLE. Holo text and text-shadows remain (default look) |
| Buttons, default `.rabble-btn` | 2 / 4.5 | 2 / 4.2 | D | Only the white label became off-white. Gradient, shimmer, lift remain until Mark approves |
| **Buttons, opt-in `.rabble-btn-key`** | n/a | 4.5 / 1.5 | A- | Matte, one coloured edge, collapse on press, glow only when active |
| Cards, default `.rabble-card` | 2.5 / 4 | 2.5 / 3.5 | C- | T16 fixed; the `-cyan`/`-violet` stripes now work. Lift, top bar remain |
| **Cards, opt-in `.rabble-card-plate`** | n/a | 4 / 1.5 | B+ | Hard edge, bevel, accent segment, no lift, no glow |
| Inputs, default `.rabble-input` | 3 / 3 | 3 / 3 | C | Unchanged |
| **Inputs, opt-in `.rabble-input-hard`, `.rabble-check`, `.rabble-radio`** | n/a | 4 / 2 | B+ | disabled, invalid, select, textarea, check, radio all styled |
| **Tabs, `.rabble-tabs`** | missing | 4 / 1.5 | B+ | New |
| **Table, `.rabble-table`** | missing | 3.5 / 2 | B | New |
| Status | 3.5 / 3 | 3.5 / 3 | C+ | Unchanged (rgba to color-mix only) |
| Navigation | 3.5 / 3 | 3.5 / 2.5 | C+ | Wordmark casing fixed; link glow and gradient hairline remain |
| Panels, glass, overlay, whisper | 3 / 3.5 | 3 / 3.5 | C | Unchanged |
| Chat, log, terminal | 3.5 / 3 | 3.5 / 2.5 | C+ | `.rabble-log-line` defined once; bubbles remain |
| Backgrounds | 4 / 2 | 4 / 1.5 | A- | Duplicates removed; raw rgba gone. Faint scanlines left as they were |

Graduation rule from this doc (no T5, T9, T13, T14, T15, T16 and R 4.5 or more): only the key button reaches it, and only after Mark sees it on World and Pocket.

### Measured, same greps as before

| Check | 0.1.0 | Now |
|---|---|---|
| Duplicate class rules in components (`awk ... uniq -d`) | 3 (card, btn, log-line) plus base overlap | 0 |
| `rgba()` literals in components and base | 49 and 16 | 0 and 0 |
| Raw hex in components and base (including `var(x, #fallback)`) | 0 and 10 | 0 and 0 |
| Em dashes in CSS comments | 91 | 0 (docs and AGENT.md not touched) |
| `color: white` | 1 | 0 (the `white` in `mask` gradients stays: it is a mask, not a colour) |
| Shadow lines in components | 57 | 46 default plus 11 in the opt-in file (target under 15 needs the default look to change) |
| `translateY(-` in components | 4 | 4 (all in the default look) |
| New file: raw colours, gradients, lifts, shimmer | n/a | 0 raw colours, 0 lifts, 0 shimmer, 4 gradient lines (select caret triangles) |

### Opt-in classes (file `assets/components/rabble-hard-edge.css`, bundled after components)

`.rabble-btn-key`, `-key-cyan`, `-key-magenta`, `-key-ghost`, `-key-sm`, `-key-lg`, states `:hover`, `:focus-visible`, `:active` or `.is-pressed`, `:disabled` or `aria-disabled`, `aria-invalid` or `.is-invalid`, `.is-active` or `aria-pressed`. `.rabble-card-plate` (`.is-active`, `.is-flat`). `.rabble-input-hard` (`.typing`, `:disabled`, `aria-invalid`), `select.rabble-input-hard`, `textarea.rabble-input-hard`, `.rabble-check`, `.rabble-radio`. `.rabble-tabs` and `.rabble-tab` (`aria-selected` or `.is-active`, disabled). `.rabble-table` (`tr.is-selected`, `.is-num`). Tokens added to the palette: `--rabble-radius-hard`, `--rabble-radius-edge`, `--rabble-edge-w`, `--rabble-edge-press`. All opt-in glow is computed at the use site from `--rabble-accent` and `--aether-neon`, so a wrapper can re-skin or dim it. Gallery: `?c=keys` and `?c=hard`.

### Changes that could alter other members' pages (default classes)

1. **Wordmark casing.** `.rabble-brand-text`, `.rabble-brand-text-2` and `.brandmark` now print RaBbLE with no tracking (they printed RABBLE or tracked 0.18em to 0.28em). No member page was found using them outside Aether, Chrysalis and examples, so the visible impact should be small, but any page that uses them will look different.
2. **`.rabble-card-cyan`, `-magenta`, `-violet` now show their stripe.** Before the merge the later `.rabble-card` rule reset them, so all three rendered the accent stripe (magenta). World `account.html`, World `RaBbLE-Catalog.html` and Pocket `index.html` use `-cyan` or `-violet` and will now show cyan and violet stripes (see `before-after-cards.png`). Likely what they wanted.
3. **Card padding: no bug found.** The audit says the later rule dropped the 28px padding. A computed-style probe (gallery `padding probe` cell, no inline padding) reads 28px before and after, and the renders are pixel-identical there. The merge keeps 28px, the glass background and the existing hover (lift, violet border, accent shadow). The one real card difference is item 2. The hover also still repaints the stripe violet; left as is.
4. **Button label colour.** White (`#fff`) to `--rabble-text` (off-white). About 9 percent dimmer on every default button.
5. **Gradients resolve per scope.** `.rabble-btn`, `.rabble-progress-fill`, `.rabble-rail-fill`, the nav hairline, the card bar and both brand-text classes read `--aether-grad-a/b` at the use site. At `:root` nothing changes. A page that already set those vars on a wrapper (they did nothing before) will now re-skin. The `--rabble-gradient-*` tokens still exist for consumers and still resolve at `:root`.
6. **rgba to color-mix.** Same hue and alpha, so renders differ by at most 12 of 255 per channel. Black overlays (vignette, scanlines, card shadows) now mix `--rabble-bg` and white overlays mix `--rabble-text`, so under `[data-aether="muted"]` or a re-skinned wrapper they follow the palette instead of staying fixed.
7. **Base and components duplicates removed.** Resets, prose, focus ring, scanlines, vignette, chromatic, floor, horizon, crt-sweep, grid-bg, brand text, tagline, mono, cursor now live only in `rabble-base.css`. The bundle (`src/entry.css`) is unaffected. Anything that loads `rabble-components.css` on its own without base would lose them; no member does (checked by grep), and the root dev entry `rabble.css` now imports base. `rabble.css` also imports the new hard-edge file.
8. **Legacy aliases** (`.rc-panel`, `.rc-badge`, `.rc-stat-row` and parts, `.rd2-transmission`, all `--rc-*`) are marked deprecated in a comment and kept. Users by grep: RaBbLE-World (`world/css/RaBbLE-panels.css`, `RaBbLE-dock.css`, `RaBbLE-unified.css`, `RaBbLE-os.css`, `world/js/RaBbLE-dock.js`, `RaBbLE-ui.js`, `RaBbLE-movements.js`, `RaBbLE-stage.js`), RaBbLE-Chrysalis (ep1 and world-2026-06 copies), and NeBuLA (`src/elements/doors.js` reads `--rc-font-mono`). BaBbLE, OS, Pocket, sCoRE, ScRiBbLE, Xperimental: none.

### Migration note

A page opts in by using the new class names next to or instead of the old ones: `class="rabble-btn-key rabble-btn-key-cyan"` replaces `rabble-btn rabble-btn-cyan`, `rabble-card-plate` replaces `rabble-card`, `rabble-input-hard` replaces `rabble-input`, and the tab and table classes are new. Set the edge colour with a tone class or `rabble-accent-*` on the element or any wrapper, and mark the latched key with `is-active` or `aria-pressed="true"`. Pocket's `#flasher .rabble-btn` override in `RaBbLE-Pocket/companion-app/web/public/portal.css` is the prototype of `.rabble-btn-key`; once Mark approves, swap the Deck's buttons to `rabble-btn-key` (cyan keys to `-key-cyan`, ghost to `-key-ghost`), re-render the Deck, then delete the override block and the page-scoped comment above it. The default `.rabble-btn` can then be flipped to the key look in one later release (alias `.rabble-btn` to the key rules, delete the gradient, shimmer and lifts), with World pages reviewed first. That flip is not part of this pass.

### Not done in this pass (needs Mark)

Default-look changes: glow, text-shadow and lift removal from default components, faint scanlines raised, `.rabble-tint-radial`, eyebrow and link glows, panel halos, overlay blooms, bubble replacement, status chip merge, `.pill` and `.statusbar`/`.sb-*` removal. Also left: hex in the glow tokens and `--rabble-elevation-3` (palette file, Collective-wide), em dashes in AGENT.md, CONTEXT.md, README and the Visual Spec, and a headed-browser check of focus rings (headless focus capture was used again).

---

## Default promotion after S356

Source: Aether `new-horizons`, commit `39ce606` (promotion) on top of the commits above, plus the gallery label commit. Mark's ruling changed: the new look is the default and is live on the dev pages (dev-serve maps `/aether/v0.0.0.0/aether.css` to the local `dist/aether.css`, rebuilt with the plain local `npm run build:dev` and `npm run build`; no deploy, version bump or CDN action). Renders: `gallery/after/*.png` (components) and `gallery/after/page-*.png` (before on the left, after on the right, real pages, 1280 wide).

### What became the default

- `.rabble-btn` is the matte key: neutral raised face, 1px edge, 3px bottom edge that collapses on press, off-white uppercase tracked label, no gradient, shimmer or lift, glow only on `.is-active` or `aria-pressed`. Mapped variants: `-cyan` = cyan edge key, `-ghost` = transparent key with a visible edge, `-sm`, `-lg`, `.is-secondary`/`.secondary` = quiet key, `-pill` = rounded edge. **Default accent edge: neutral at rest, magenta on hover and when active** (magenta is the primary pole, and a neutral rest state keeps colour meaningful: cyan keys read "connect or link", a lit edge reads "this is the one that is on"). It also matches the approved Pocket Deck prototype.
- `.rabble-card` is the plate (hard 2px edge, top bevel, 24px accent segment, no lift or glow). `-magenta`, `-cyan`, `-violet` set the accent; `.is-flat`, `.is-raised` (3px bottom edge), `.is-active` map onto it.
- `.rabble-input`, `select`, `textarea` take the hard field look; `.rabble-check` and `.rabble-radio` are new classes (native unclassed checkboxes are not restyled, on purpose). `.rabble-tabs` and `.rabble-table` exist.
- One chip grammar: `.rabble-tag`, `.rabble-badge`, `.rabble-status-pill`, `.pill` (and `.rc-badge`) are square mono caps with a 1px chip-coloured edge and no fill. Added tones red, yellow, pink. Status dots no longer glow or pulse; `.is-live` pulses.
- Glow and tells removed from defaults: link, eyebrow, section-header, statusbar and whisper text-shadows; hr glow; focus-ring halo (now a plain 2px outline); floor drop-shadow; wordmark drop-shadow; panel halo; login overlay blooms; ask-box focus halo (and the double ring); progress and rail glow and gradient (solid accent); applet rest glow; chat entity bubble glow (entity bubble is now magenta). `.rabble-brand-text` and `-2` are solid off-white with a 2px accent underline seam (the only gradient wordmark class left is `.rabble-brand-flow`). Nav: gradient hairline replaced by a bottom border plus a 24px accent segment; the active link is a 2px accent bottom edge. Scanlines raised to 8 percent on a 4px pitch. `.statusbar` is merged into `.rabble-statusbar`; `.sb-*` keep their layout minus glow.
- Left alone on purpose: `.rabble-horizon`, `.rabble-horizon-glow` and `.applet.wm-active` (the allowed glows), `.rabble-border-harmony` (opt-in ring), `.rabble-brand-flow`, `.rabble-tint-radial`, chat and log bubbles' shape, `.sb-*` markup, the glow tokens in the palette.

### New default grades (R / T)

| Component group | Before S356 | Now | Grade |
|---|---|---|---|
| Tokens: palette and semantic colour | 4.5 / 1.5 | 4.5 / 1.5 | A- |
| Tokens: glow, spacing, radius, type | 3.5 / 2.5 | 4 / 2 | B |
| Themes | 3.5 / 2.5 | 4 / 1.5 | B+ |
| Typography | 3.5 / 3 | 4 / 2 | B+ |
| Buttons | 2 / 4.5 | 4.5 / 1.5 | A- |
| Cards | 2.5 / 4 | 4 / 1.5 | B+ |
| Inputs and fields | 3 / 3 | 4 / 2 | B+ |
| Status chips and progress | 3.5 / 3 | 4 / 2 | B+ |
| Navigation (nav, statusbar, dock) | 3.5 / 3 | 4 / 2 | B+ |
| Panels, glass, overlay, whisper | 3 / 3.5 | 3.5 / 2.5 | B- |
| Chat, log, terminal | 3.5 / 3 | 3.5 / 2.5 | C+ |
| Backgrounds | 4 / 2 | 4 / 1.5 | A- |
| Tabs and tables | missing | 4 / 1.5 and 3.5 / 2 | B+ and B |

Buttons meet the graduation rule on stills (no T5, T9, T13, T14, T15, T16 findings, R 4.5); the rest stay at B. Still renders only: motion, real hover on every page, and headed-browser focus rings are unchecked.

### Measured

Em dashes in CSS 0; raw rgba or hex in components, hard-edge and base 0; duplicate class rules in components 0; `translateY(-n)` lifts in components and the hard-edge file 0 (the `-50%` centring on the whisper is not a lift); shadow, text-shadow and drop-shadow lines: components 10, base 1, hard-edge 11 (the audit target of under 15 was for the components file; the remaining ones are the active-element glows, the horizon, the wm-active tile and `box-shadow: none` resets).

### Pages checked (before and after, local dev build)

World `/` (dev-serve :8080), `/world/account.html`, `/world/RaBbLE-Catalog.html`, `/world/os.html`; Pocket Deck `public/index.html` (login state, and the signed-in sections forced visible to see the `#flasher` buttons); ScRiBbLE `index.html`; BaBbLE `prototypes/RaBbLE-Strata.html`. Chrysalis ep1 ships its own copy `css/aether.css`, so the Aether source does not reach it. The `rc-`/`rd2-` dock and panel rules in World are page CSS that sit on top of the aliases and were exercised only through the loaded scene on `/`; the dock bar itself did not open under script, so it is not verified.

### Breakages found

1. ScRiBbLE toolbar (eraser, T, undo, close) used `.rabble-btn-ghost` and became near-invisible when ghost lost its edge. Cause was Aether; fixed in the same pass (ghost keeps a visible edge and off-white label). No page edit needed.
2. No page was found with a layout shift or unreadable text. Differences to expect, none of them breakage: buttons and chips are square (2px) instead of 8px or pill; cards are 24px padded instead of 28px; inputs have a near-black fill; the sign-in card is matte instead of glass; the World index wordmark and the page-specific wordmarks are untouched.
3. Page text now stale (page edit, not done): `RaBbLE-World/world/RaBbLE-Catalog.html` describes `.rabble-section-header` as "mono, cyan, glow" and cards as "lift plus glow" in its sample copy; Pocket `RaBbLE-Pocket/companion-app/web/public/portal.css` had a code comment about Aether's gradient button that went away with the override.
4. Pocket: the `#flasher .rabble-btn` override block (19 lines at the end of `portal.css`) is removed (Pocket commit `2c2785e`); `python3 test/portal_test.py` shows 0 failures; the Deck keys render the same matte look from Aether alone (the Deck's keys are now 2px radius instead of its former 8px).

### What remains

Mark to review the page renders in a headed browser (focus rings, hover, pressed). Not done: `.rabble-tint-radial` pole split, native unclassed checkboxes, `.rabble-border-harmony` as one-per-page, panel 2px accent top edge, status dot pulse on state change only (now `.is-live`), glow tokens' hex in the palette, em dashes in the markdown docs, the dock bar check, and the version bump and CDN release (not started, by instruction).
