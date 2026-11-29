# Session isolation (PROPOSAL, S370)

Status (S370, 2026-11-29): **proposal only, not ruled.** Held out of `Versioning-Episode-Lineage-Plan.md` on purpose; Mark decides whether it happens.

## Problem

Concurrent sessions edit the same working tree on `new-horizons`. Scope claims and `spells/mine.sh` stop most clobbers, but two sessions in one tree cannot be on different branches, so a branch per session needs its own checkout. The anti-clobber history: `log/handoffs/HANDOFF-S290-Anti-Clobber-Sessions.md`.

## Constraint

No worktrees inside member repos (Mark's ruling; worktrees clutter the repo). He allowed "a dedicated space for them" if ever needed.

## Proposal

- **Default stays as today:** a small or single-repo session works on `new-horizons` in the main tree, with scope claims and `mine.sh`.
- **Isolated session** (large, long, or overlapping another live session's scope): `session-start.sh --isolate <repo>` creates branch `feature/SNNN-<slug>` and a worktree **outside every member**, at one dedicated root (for example `~/RaBbLE-Worktrees/<repo>/SNNN`). Nothing is added inside a member repo except git's own bookkeeping in `.git/worktrees/`.
- **At the end**, `end-session.sh` rebases the branch onto `new-horizons`, fast-forwards, pushes, and removes the worktree and branch. A rebase conflict stops and hands back to Mark; it never force-pushes.
- `RaBbLE-Versioning.md` section 3 already allows short-lived `feature/*` branches rebased onto `new-horizons`; this only automates them.

## Open for Mark

- Is git's `.git/worktrees/` bookkeeping acceptable, or must isolation be a separate clone (no worktree at all)? [worktree outside the member; separate clone if not]
- Which trigger: on request only, or automatic when `session-start.sh` sees an overlapping live claim? [automatic offer, Mark or the agent accepts]
- Where the dedicated root lives. [`~/RaBbLE-Worktrees/`]

## Wards

| Ward | Check that breaks it | State |
|---|---|---|
| No new files inside a member repo | `git status --ignored` in the member's main tree shows anything new after an isolated session | not checked |
| An isolated session never loses or overwrites another's work | an isolated end that needed a force-push, or a fast-forward that drops a commit on `new-horizons` | not checked |
