# RaBbLE-Colour-Roles.md: what each colour means and when to use it

```
status: the energy axis is Mark's (S358). How it maps to components is a PROPOSAL until ruled. Hexes stay locked in RaBbLE-Palette.md.
```

Live: gallery, **Energy axis (proposal)**, drag the energy slider.

## Ruled by Mark (S358)

- **Cyan is low energy. Magenta is high energy.** RaBbLE is both at once: opposed colours, staying in an equilibrium of flow.
- The contrast is wanted. What is wrong is that it feels randomly applied.
- Crew: base colour is the job, second colour is the partner's, on trial.
- Withdrawn: the earlier draft's "cyan is you, magenta is RaBbLE". RaBbLE is not one pole.

## The proposal: colour says how much energy, not who

| Energy | Colour | It is | Interface |
|---|---|---|---|
| low | cyan | at rest, ready, listening, receiving | focus, links, caret, connected and idle, RaBbLE listening |
| equilibrium | violet, or the cyan to magenta flow | steady, thinking, remembering, in progress | progress, thinking, the infinity flow, RaBbLE at rest as a whole |
| high | magenta | acting, speaking, firing, on | the pressed or armed key, RaBbLE speaking, live and recording |

Three things sit **off** the axis, because they are not energy:

| Kind | Colours | Meaning |
|---|---|---|
| verdicts | green, yellow, red | it held, it is unfinished, it broke. Always with a word or shape too: red and green look alike to many people |
| place | pink, bg, surface, raised, border | the horizon and the void |
| reading | text, muted, dimmer | must read, may read, ornament |

Rules:

1. **Energy shows in more than hue.** Low is a thin, dim, unglowing edge; high is thick and lit. This is needed, not taste: cyan is about three times as luminous as magenta (0.74 against 0.25), so at equal weight "low" looks louder than "high".
2. A control climbs the axis as you use it: neutral at rest, cyan when ready (focus, hover), magenta while it acts. The same order everywhere.
3. A gradient always runs cyan to magenta through violet, low to high. Never as decoration.
4. Both poles at full strength together means RaBbLE itself. Nothing else earns that.
5. If nothing has energy or a verdict, use text and border.

## What today breaks

| Where | Today | Under the axis |
|---|---|---|
| Focus ring | magenta on keys, radios, tabs; cyan elsewhere | cyan (ready) |
| Link, then hover | cyan, then magenta | already right: touch adds energy |
| Key hover edge | magenta | cyan; magenta only when active |
| Status dots | online cyan, busy magenta, **idle violet** | idle cyan, working violet, busy magenta |
| `.pill` | green for online | cyan; green only for a check that passed |
| RaBbLE's log tag violet, its words magenta | looked inconsistent | right: the name is equilibrium, speaking is high |
| Statusbar pulse cyan, uptime magenta | arbitrary | pulse by its value; uptime is text |
| Deck and panel dividers magenta | a resting line at high energy | border |
| Card markers magenta by default | resting at high energy | border, coloured only with meaning |

## What cyberpunk neon usually means

From the S358 look at the genre. Web sources were mostly design blogs; **the film and game column is general knowledge, not sourced**.

| Colour | Convention | With our axis |
|---|---|---|
| near-black | the void that lets neon read | same |
| cyan and blue | the system: cold, technical, nominal, holograms. Sci-fi screens average out blue (Make It So survey, 1968 to 2011) | fits: low energy |
| magenta and pink | nightlife, desire, the body, the sign that wants you; in UI the call to action | fits: high energy |
| violet | twilight between the two; the uncanny, AI | fits: equilibrium |
| yellow and amber | hazard, corporate, caution; old terminals | verdict: unfinished |
| red | danger, damage, the enemy; urgency more than evil | verdict: broken |
| green | hacking, old terminals, "confirmed" | verdict: held |

Two conventions worth taking: **restraint** (neon on small things; large neon fields look cheap) and **separation** (cyan directly against magenta vibrates, so put dark or violet between them).

Where we differ on purpose: the genre uses the pair as decoration, for mood. Ours is a measurement.

## Thinking out loud (Mark, S358): stable and unstable

"Cyan could be read as active/stable while magenta could be unstable/error too." Not a ruling. Weighed:

- **Stable to unstable is the same axis.** A low-energy state is the stable one; a high-energy state is the unstable one. It needs no second scheme, it fits entropy, and the Matrix Builder already has an Unstable switch. "Energy" and "stability" can be one axis named twice.
- **"Active" would move to cyan.** Then the key that is on is cyan (it holds), and magenta is what is spending energy: firing, recording, speaking, transitioning. That matches latched against momentary, and gives every state a colour: steady on = cyan, changing = magenta.
- **Error is the part that does not fit.** Magenta and red are 8.1 apart in OKLab, so error as magenta leaves red with no job; and RaBbLE is half magenta, so it would always look half broken. Suggested line: magenta is *unstable* (it may tip), red is *broken* (it tipped). Magenta that stays too long may become red.

Both readings differ in one visible place: **is a latched, steady-on control cyan or magenta?** Today it is magenta.

## For Mark to rule

0. Steady-on control: cyan (stable) or magenta (high energy)?

1. Does the interface follow the energy axis as above?
2. Control climb: neutral, cyan ready, magenta acting?
3. Equilibrium drawn as violet, or as the flow itself (both poles moving)?

When ruled: apply in Aether in one commit, add the rules to `design-lint.py`.
