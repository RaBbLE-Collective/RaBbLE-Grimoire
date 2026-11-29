# HANDOFF S368: P2, the Pulse log

```
transcribe ~ grimoire >> cold start for P2: one line files a murmur, ripple or WhimPuLsE; commits name what they answer // %S368_HANDOFF%
```

> **Written:** S368, 2026-11-27. **For:** a fresh agent session.
> **Source of truth:** `log/plans/Prior-Art-LifeOS-Ideas-Spec.md`. Read only section 0 (isolation rules), I-9, and the P2 row of the slice table in section 4.

## Isolation (Mark, S366)

This slice grows from an outside project, kept clean on purpose. **Do not open, fetch or search for it** or anything by its author, and do not ask for it. The spec is the only bridge; if it is not enough, stop and ask Mark. Name everything in RaBbLE's own vocabulary. Changed files name the outside project only through a link to the spec.

## State

- `new-horizons` carries P1 (Wards): `RaBbLE-Development-Methodology.md` Wards (Adopted), plan and handoff templates in `RaBbLE-DocTemplates.md`, two rules in `RaBbLE-Agent-Protocols.md`.
- One P1 ward is still not checked: a cold reader learns wards from the Grimoire alone. **You are that reader** (step 0).
- B-46 (open, Mark): `distill-gists.sh` has no gist for the rule docs. Not this slice.

## The job

0. **Before reading the spec:** read only `RaBbLE-Development-Methodology.md` section "Wards (Adopted)" and the Plan Template in `RaBbLE-DocTemplates.md`. Write three wards for a sample plan ("add a dark-mode toggle to ScRiBbLE"). Record in `HANDOFF-S366-P1-Wards.md` whether you could, and what was unclear. Could not: that ward is broken; say why.
1. Read the spec sections named above.
2. Put the questions below to Mark. **Build nothing until he rules.**
3. Build the Pulse log spell in `spells/`, with its stream and generated view in `log/` next to `log/BLOCKERS.md`.
4. One line in `RaBbLE-Agent/RaBbLE-CommitStyle.md`: a commit may name the Pulse log entry it answers.
5. Register the spell in `SPELLS.md`; add the file pair to `INDEX.md`.
6. Report every ward's state before stopping.

## Questions for Mark (proposed answers, his to rule)

1. **Files.** Proposed: stream `log/pulse/pulse.jsonl` (append-only), view `log/PULSE-LOG.md` (generated, never hand-edited), the same shape as the blocker ledger.
2. **Entry ids.** Proposed `PL-NN`. Not `P-NN`: that reads as a slice (P1 to P8).
3. **How a commit names an entry.** Proposed: a body line `Pulse: PL-07`, so the Pulse Protocol subject line stays as it is.
4. **Triage.** Proposed states: `open`, then `kept` (a ward was added, a WhimPuLsE granted or graduated) or `let go`, each with a one-line note.
5. **Who files.** Mark, surely. May agents file their own murmurs (an agent's GruMbLE at a broken spell), marked as theirs?

## Wards

Confirmed with Mark: not yet. Confirm these with the questions above.

| Ward | Check that breaks it | State |
|---|---|---|
| Filing is one line, and context is captured without typing it | File one of each kind in a throwaway copy of the Grimoire; an entry missing date, session, repo, branch or commit breaks it | not checked |
| The log is append-only | File, then triage, then diff the stream: any changed or removed line breaks it | not checked |
| Only the six signals exist, and a WhimPuLsE always carries a real impulse | Filing an unknown kind, a WhimPuLsE with no impulse, or an impulse not in `RaBbLE-CommitStyle.md` is accepted | not checked |
| Ripples come before murmurs | The open list shows a GruMbLE or ChuCkLE above an open TreMbLE or SpaRkLE | not checked |
| A WhimPuLsE can name what it came from | File a WhimPuLsE linked to an earlier entry; the link is refused or missing from the view | not checked |
| It works in any harness | Run with no Claude transcript and `RABBLE_SESSION_ID` set; it fails or records no session | not checked |
| CommitStyle gains one line and nothing more | `git diff` of `RaBbLE-CommitStyle.md` shows more than one added line | not checked |
| No outside project is named except via the spec link | grep the diff for the outside project's name | not checked |
| Nothing outside the Grimoire changed | `git status` in each member repo is not clean | not checked |

## Gotchas

- **Mirror the house pattern, do not invent one.** `spells/blockers.sh` is the shape: an append-only stream plus a generated view. For the session id, use `spells/lib/session-id.sh` (what `session-number.sh`, `mine.sh` and `end-session.sh` use); `blockers.sh` carries its own older copy of that logic, so do not copy from it.
- **Never test against the real stream.** Use a throwaway copy; follow "Never use /tmp for RaBbLE work" in `RaBbLE-Agent-Protocols.md`.
- **Rules block** (`RaBbLE-Agent/RaBbLE-Rules.md`): comment what you write, readable beats short, no AI attribution in commits, stage only your files (`spells/mine.sh`).
- **Session numbers:** `session-number.sh` can offer a number already used in prose (it offered S367 in S368). Check the top of `log/SESSION-LOG.md` before using the one it gives.
- In a cloud session the member checkouts can lag `new-horizons`; `rules-check.py` then fails on them. Fetch before reading a failure as yours.

## After this

P3 (Horizons as their own Cosmos space; `RaBbLE-Personal-Cosmos.md` to Mark's S366 definition) and P8 (skills, one per slice, each A/B tested), in the spec's section 4. A TreMbLE usually earns a ward (I-6): once both exist, link them.
