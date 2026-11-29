# HANDOFF S366: P1, Wards into the Grimoire docs

```
transcribe ~ grimoire >> cold start for P1: wards and the misses rule, docs only // %S366_HANDOFF%
```

> **Written:** S366, 2026-11-27. **For:** a fresh agent session.
> **Source of truth:** `log/plans/Prior-Art-LifeOS-Ideas-Spec.md`. Read only section 0 (isolation rules), I-4, I-6 and the "P1 covers these docs" list in section 4.

## Isolation (Mark, S366)

This work grows from an outside project, kept clean on purpose. **Do not open, fetch or search for LifeOS** or anything by its author while doing P1, and do not ask for it. If the spec is not enough, stop and ask Mark. Write everything in RaBbLE's own voice and vocabulary.

## The job

Add **Wards** to how the Collective plans and hands off work, and the rule that misses sharpen them. Docs only, Grimoire only. Five changes, listed in the spec's section 4 under "P1 covers these docs":

1. `RaBbLE-Agent/RaBbLE-Development-Methodology.md`: new "Wards (Adopted)" section.
2. `RaBbLE-Agent/RaBbLE-DocTemplates.md`: add a plan template and a handoff template (neither exists), each with `## Wards`.
3. `RaBbLE-Agent/RaBbLE-Agent-Protocols.md`: the two rules (not checked is not holding; a miss adds a ward the same session). Grep it; never `cat` it whole.
4. `log/plans/CONTEXT.md` and `log/handoffs/CONTEXT.md`: one line each.
5. `bash spells/distill-gists.sh`.

## Wards for this handoff

| Ward | Check that would break it | State |
|---|---|---|
| A new agent can learn what a ward is from the Grimoire alone | Read only the methodology section and the template; can you write wards for a sample plan? If not, it is broken | not checked (S368: the writer had read the spec, so could not run it fairly; needs a cold reader) |
| No outside project is named in the changed docs except via a link to the spec | `git diff` and grep the changed files for the outside project's name | holds (S368: one hit, the spec link in Methodology) |
| The rules are short | Each new protocol rule is three sentences or fewer | holds (S368: two sentences each) |
| Nothing outside the Grimoire changed | `git status` in each member repo is clean | holds (S368: Collective, OS, sCoRE clean; other members were not in the session, and none were touched) |
| Mark approved the wording | Mark said so | holds (S368: "commit this") |

**S368 close:** changes 1 to 4 landed (`58b822c`). Change 5 was not run: the spell's map has no gist for these docs, logged as B-46.

## After P1

Next slices, in the spec's section 4: P2 (the Pulse log spell: murmurs, ripples, WhimPuLsEs), P3 (Horizons as their own Cosmos space, the Personal Cosmos doc), P8 (skills from I-14, one per slice, each A/B tested against its original by a separate agent).
