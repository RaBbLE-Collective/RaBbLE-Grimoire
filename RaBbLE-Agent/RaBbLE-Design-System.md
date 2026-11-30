# RaBbLE-Design-System.md: how to build anything RaBbLE looks at

> **Read this first for any UI or visual work.** Aether owns CSS. NeBuLA owns drawing. Your page owns structure and state, nothing else.
> **All UI means all:** web pages, the account and companion apps, desktop and browser themes, login, lock and boot, the device mocks. A surface that cannot load the bundles follows them instead: the Pocket takes its colours from the palette header and its poses from the entity registry, both generated; the `rabble` terminal reads the palette.

## Six rules

1. **Never type a colour, font or shadow.** Use `var(--rabble-*)`.
2. **Never style a component that exists.** Use its class. Missing? Add it to Aether, with a gallery specimen, then use it.
3. **Never draw in a page.** No canvas, no three.js, no `@keyframes`. Missing? Add it to NeBuLA, with a gallery specimen and a tier.
4. **Themes for other programs live in `RaBbLE-Aether/themes`** (GTK, Qt, KDE, bar, terminal, login, boot), never in a member; `themes/install.sh` installs them.
5. **Glow only on the active thing.** **One radius ladder, VSCodium's own:** `--rabble-radius-xs` 2, `-sm` 4 (buttons, inputs), `-md` 6 (tabs, fields), `-lg` 8 (menus, panel rings), `-xl` 12 (palette, dialog); `--rabble-radius-max` 12 is the most any box is rounded (a pill or circle is a shape, not a corner). Controls take `--rabble-radius-edge` (sm); the outermost box of a surface takes `--rabble-radius-window`, 10. Every app uses the same rungs: Firefox's five `--border-radius-*` are these five, 1 to 1. A panel of an app wears the flowing ring (`.rabble-frame`, Aether's `rabble-frame.css`); a resting box on a web page does not. At rest nothing is coloured; activity is how much magenta (`--rabble-rung-*`). (S371, Mark: the earlier "hard inside, never above 10" was too little rounding.)
6. **RaBbLE is spelled RaBbLE.** Never uppercased by CSS. No em dashes in copy. No Unicode symbols as icons.

## Find the right part

| You need | Use |
|---|---|
| To see everything, live | gallery: `bash RaBbLE-Grimoire/spells/dev-serve.sh`, `http://localhost:8080/gallery/` |
| Class and token names | `RaBbLE-Design-Reference.md` (generated, always current) |
| Which colour | `RaBbLE-Colour-Roles.md`: neutral at rest, magenta ladder for activity, cyan names. Values are data: `registry/palette`, carried by `spells/palette.py` (`check` before you commit); never type a hex |
| An entity | `createEntityBody` (any angle) or `<rabble-entity>`; not nimbus unless the page is built around it |
| A Crew face | `NeBuLA.ui.createEntityMini('quibble')` |
| The device | `<nebula-pocket>`, `<nebula-deck>` |
| What is safe to build on | `../RaBbLE-NeBuLA/RaBbLE-NeBuLA-Entropy-Tiers.md` |
| JS API | `../RaBbLE-NeBuLA/RaBbLE-NeBuLA-API.md` |
| A theme for another program | `../RaBbLE-Aether/themes/README.md`. Map Aether roles onto the program's own tokens where it has them (Firefox: `themes/firefox/rabble-tokens.css`), so its parts follow instead of being painted one by one |
| How pages load the bundles, theming | `RaBbLE-Theme-System.md`; recipes in `RaBbLE-Frontend-Guide.md` |

## A thin shell

```html
<link rel="stylesheet" href="https://aether.joinrabble.world/v0.1.0/aether.min.css">
<script src="https://nebula.joinrabble.world/v0.1.0/nebula.iife.js"></script>
<link rel="stylesheet" href="page.css">   <!-- layout only: grid, gap, width -->

<main class="my-page">
  <section class="rabble-panel">
    <h2 class="rabble-section-header">Pocket</h2>
    <p>Linked over USB.</p>
    <button class="rabble-btn rabble-btn-primary">Connect</button>
  </section>
</main>
```

`page.css` holds layout with spacing tokens. If it contains a colour, a border or a font, it belongs in Aether. Reference page: `RaBbLE-World/world/os.html` (14 lines of its own CSS).

## Before you finish

```bash
python3 RaBbLE-Grimoire/spells/design-lint.py            # must stay at 0 errors
python3 RaBbLE-Grimoire/spells/design-ref.py             # after changing Aether classes or tokens
cd RaBbLE-NeBuLA && node test/gallery-effects.mjs        # after adding a token, control or specimen (needs PLAYWRIGHT=)
cd RaBbLE-NeBuLA && node test/gallery.playwright.mjs     # gallery still works
```

`design-lint: ok, <reason>` on a line exempts it: only where a token cannot be read (a meta tag, first paint, a load-failure banner, saved user data).

## Releases

Published bundles are immutable and pinned by version. The working tree is ahead of 0.1.0 (S356 to S358 changed class looks and removed the `rc-` aliases, `<rabble-floor>`, `<rabble-doors>`, the Three.js entity and the ring). **Ship new Aether and NeBuLA before a page that uses new parts, and repin.** `backend="nimbus"` needs a release after 0.1.0; until then World keeps `backend="alive"`.

## README art

A member holds no README art. Logos, badges, diagrams and screenshots live in the Grimoire and a README loads them by URL when GitHub draws the page:

| Where | What |
|---|---|
| `assets/badges/` | Badges more than one member carries, named by what they say (`version-0.1.0.svg`, `license.svg`) |
| `RaBbLE-<Member>/assets/` | That member's own `logo.*`, `architecture.svg`, `badges/` and `shots/` |
| `RaBbLE-Collective/assets/` | The Collective root's art |
| `assets/` | The Grimoire's own art; its README uses relative paths |

A README links `https://raw.githubusercontent.com/RaBbLE-Collective/RaBbLE-Grimoire/main/<path>`, so art shows on GitHub only once the Grimoire release that carries it is on `main`. Every SVG takes its colours from Aether tokens: run `python3 spells/svg-tokens.py <path>` on new art. Files a member's installer or generator reads (the OS wallpaper and its generators, Aether's design library) are not README art and stay in the member.
