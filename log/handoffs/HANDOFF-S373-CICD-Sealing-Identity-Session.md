# HANDOFF S373: a proper CI/CD session, RaBbLE-Dev seals versions, quieter Claude traces

```
transcribe ~ grimoire >> cold start for the CI/CD session: publish v0.1.1 to the CDN, seal as RaBbLE-Dev, hide the tooling traces // %S373_HANDOFF%
```

> **Written:** S373, 2026-11-29. **For:** a fresh agent session working for Mark.
> **Mark:** "I honestly need a proper session on CI/CD and begin to use the RaBbLE-Dev GitHub account for sealing versions, and figure out how to not make the Claude contributions and branches as obvious on the githubs." Architecture is his (rule 9): propose with sources, then ask.

## State

All nine repos are released on `main` (Aether, NeBuLA, World, sCoRE `v0.1.1`; Collective, Grimoire, OS, Pocket, ScRiBbLE `v0.1.0`), records in `registry/releases/`, built by `spells/release.sh` (rc, seal, check; dry run until `--go`; fast-forward only). Every seal ran as Mark's git identity from this laptop.

## The job

1. **Publish `v0.1.1` of Aether and NeBuLA to the CDN, then bump World's pins** (`RaBbLE-World/world/js/RaBbLE-config.js`, now `v0.1.1-rc.1`). Tags do not deploy: `publish-cdn.sh` wants Five-Es versions and does a laptop `wrangler pages deploy` of local `dist/`, which drops any version not in that folder (the S324 hazard). Plan W8: a workflow that adds the new path and keeps every earlier `v*` (versioned bundles in R2 served by the Worker, or CI restoring all published versions first). Ward: fetch every earlier `v*` path after a deploy.
2. **RaBbLE-Dev as the sealer.** `release.sh seal` should commit, tag and push `main` and the tag as the RaBbLE-Dev account (name and email per command, never global; a deploy key or fine-grained token held by CI, not the laptop). Decide with Mark: seal from a GitHub Actions workflow triggered by `workflow_dispatch` on the Episode branch, or from the spell with the account's key. Sources: `spells/seal-episode.sh` (identity draft, COLLECTIVE_EMAIL unset), `RaBbLE-Collective/RaBbLE-Secrets-and-Identity.md`, `S346` memory on accounts. The account must exist with a verified noreply email, write access in the repos, and be allowed to push `main`.
3. **Quieter tooling traces.** Found S373: 12 of the last 300 Grimoire commits are authored `Claude <noreply@anthropic.com>`; two `claude/*` branches sit on Grimoire origin (`claude/fervent-darwin-24bo93`, `claude/p1-wards-documentation-hquqnq`); the other repos show none. Commit messages carry no AI attribution (rule 6) but do carry `Session: SNNN` trailers. Options to put to Mark: delete the two branches after checking `git rev-list origin/main..<branch>` is empty or merged; set author identity for agent commits (the hook already exists in all 12 repos); keep `claude/*` branch creation off by a harness setting or a pre-push refusal; decide whether `Session:` trailers stay. History rewrite of the 12 commits is a separate, backed-up decision (the World `main` precedent), not a default.
4. **Open from before:** B-47 hosting privacy (private deploy repo plus a secret origin header from the Worker, both ruled, neither built); W5 doc contradictions (`release/X.Y.Z` in `RaBbLE-Versioning.md` and the doors); Pocket firmware and the Worker deploy off the laptop (W8); root README is one commit past its `v0.1.0` on `main` (dead links fixed after the seal).

## Wards

| Ward | Check that breaks it | State |
|---|---|---|
| Every `main` head is a released version with a record | `release.sh check <member> <version>` | holds for eight repos, root repo is one README fix ahead |
| A CI deploy never deletes a published CDN version | fetch every earlier `v*` path after a tag deploy | not checked, CI deploy not built |
| Nothing deploys only from the laptop | any W8 target with no workflow | broken: Aether and NeBuLA CDN, Pocket firmware |
| Seals are made by RaBbLE-Dev, not Mark's identity | `git log --format=%an main` on each repo | broken: all S372 and S373 seals are Mark |
| No unreviewed AI trace in public refs | `git ls-remote --heads origin \| grep claude/` and `git log --format=%ae \| grep anthropic` per repo | broken in Grimoire |

## Gotchas

- World `main` deploys prod on any push **and** on a `v*` tag: a seal is two deploys.
- `release.sh seal` died mid-way in S373 when `main` and `genesis` shared no history (Pocket, ScRiBbLE); fixed with `--allow-unrelated-histories`. A partial seal leaves `main` and the tag pushed but the branches unjoined and `sessions.jsonl` unwritten: finish by hand.
- Changing the author for `release.sh` is `git -c user.name=... -c user.email=...` on `commit-tree`, `tag` and the `merge -s ours`, not a global config.
- Do not delete `claude/*` branches or rewrite commits without Mark's say; check each for unmerged work first.
