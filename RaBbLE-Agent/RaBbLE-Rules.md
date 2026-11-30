# RaBbLE-Rules.md: the rules every change obeys

> **The one source.** `spells/sync-rules.py apply` writes the block below into every member's `AGENT.md`, because an agent started
> inside a member may never see the Collective's. Edit here, then apply. `sync-rules.py check` fails if a copy was edited by hand.
> Keep the block short enough to be read every time: a rule needs a reason to be here rather than in the doc it points to.

<!-- rules:begin -->
## Rules (every repo; from `RaBbLE-Grimoire/RaBbLE-Agent/RaBbLE-Rules.md`, do not edit here)

Paths below are in the Grimoire: `RaBbLE-Grimoire/` at the Collective root, `../RaBbLE-Grimoire/` beside a member.

1. **All UI is Aether and NeBuLA.** Aether owns every colour, font, edge and component; NeBuLA owns everything drawn or animated, the entity included. A page or app owns structure and state only. Missing a part? Add it there, with a gallery specimen, then use it. Themes for other programs live in `RaBbLE-Aether/themes`. Read `RaBbLE-Agent/RaBbLE-Design-System.md` first. A device that cannot load the bundles (Pocket) follows the same palette and entity registry.
2. **Never type a colour.** Values are data: `registry/palette`, carried by `spells/palette.py`. Inherit a name.
3. **Comment the code you write and touch.** Every file says what it is for; every function that is not obvious says what it does, its units and its limits; every formula says what it computes and where it comes from; no bare magic number. Never strip a comment that is still true. `RaBbLE-Agent/RaBbLE-Code-Style.md`.
4. **Readable beats short.** One statement a line, names that say the quantity, no packed one-liners. A refactor for reading must not change behaviour, and must prove it.
5. **Docs live in the Grimoire.** Members hold code and their door (`AGENT.md`, `CONTEXT.md`, `README.md`); a `README.md` is a copy of its Grimoire source, `RaBbLE-<Member>/README.md` (`spells/readmes.sh`). A change that makes a door wrong fixes the door in the same commit.
6. **Commits:** `[impulse] ~ [organ] >> [revelation] // %STATE%`, on `new-horizons`. No AI attribution. Stage only what you wrote (`spells/mine.sh`).
7. **Spelling:** RaBbLE, sCoRE, NeBuLA, as written. No em dashes in anything a visitor reads.
8. **Third-party code:** permissive only, in its own folder with its licence.
9. **Architecture is Mark's.** Propose, with sources; do not decide.

Before you finish: `python3 spells/rules-check.py <repo>` runs every check that applies.
<!-- rules:end -->

## Where each rule is enforced

| Rule | Check |
|---|---|
| 1 | `spells/design-lint.py` (pages and bundles); review for firmware and TUI |
| 2 | `spells/palette.py check` |
| 3, 4 | `spells/code-lint.py`: C, Python, JavaScript, TypeScript, Rust, bash. `check` is a ratchet (the count may only fall); `same` proves a change is comments only |
| 5 | `spells/door-check.py`: paths named in doors must exist, retired words must not |
| 6 | git hooks (`spells/install-hooks.sh`), in every member |
| the block itself | `spells/sync-rules.py check` |

The pre-commit hook runs `rules-check.py --staged` and warns. It does not block: a hook that stops a commit gets bypassed, and then warns nobody.
