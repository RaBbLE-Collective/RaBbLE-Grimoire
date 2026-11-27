# Collective MCP plan (S365)

Status: slices 1 and 2 built in `RaBbLE-sCoRE` (uncommitted at time of writing, 673 tests pass bar one unrelated orchestra failure). Mark's asks (2026-11-24): an MCP that gives Claude context into the Collective so Claude Code can manage and implement features without being local or in the monorepo, and so Claude web sessions can read and write context and plans in the Grimoire.

Rulings (Mark, S365):
- The MCP lives inside the sCoRE server (`/mcp`), with its own OAuth login page that uses the portal's accounts.
- **The login decides the Grimoire.** The RaBbLE-Collective Grimoire is for the Architect (admin tier) only. Every other account, Mark's personal one included, gets a personal R2-backed Grimoire.
- Mark connects Claude Code to the Architect account first.
- The Collective Grimoire comes from the public GitHub repo for now. Writes to it start as branch commits (not built).

## Slice 1: tools and the Collective source (done)
- `server/grimoire_mcp.py`, mounted in `main.py`. MCP streamable HTTP, stateless JSON replies, JSON-RPC by hand (no SDK dependency). Tools: `grimoire_orient`, `grimoire_list`, `grimoire_read` (paged), `grimoire_search`. All carry `readOnlyHint`.
- Source: a local checkout when found (`GRIMOIRE_PATH` or the sibling repo), else a text-only snapshot of the GitHub repo (see slice 2).
- Auth: see slice 2.
- Tests: `tests/test_grimoire_mcp.py` (12).

## Slice 2: OAuth login connector and per-account Grimoires (done)
- `server/mcp_oauth.py`: OAuth 2.1 authorization server for `/mcp`. Protected-resource and authorization-server metadata (`/.well-known/...`), dynamic client registration (`/oauth/register`, public clients, https or loopback redirects only), the login page (`GET/POST /oauth/authorize`, PKCE S256 required, same accounts and the same rate limits as the portal through `accounts_routes.authenticate`), `/oauth/token` (code, then rotating refresh tokens; reuse of a used refresh token revokes its family). Migration `0011_mcp_oauth.sql`.
- The access token is a 60 min JWT for the member's own account, audience = the `/mcp` URL. The audience keeps it out of every other API route (tested). Tier is read per request, not from the token.
- `/mcp` answers a request with no credentials with 401 and `WWW-Authenticate` pointing at the metadata, even when the public demo would treat it as a guest (this bit during testing: guests got 403 and the connector flow would never start). The portal's own Bearer token and `X-API-Key` still work for Claude Code with a header.
- Routing (`grimoire_mcp.source_for`): admin tier gets the Collective Grimoire, read-only (4 tools). Every other account gets `PersonalSource`: R2 objects under `<R2_PREFIX>grimoires/<user_id>/` (local `DATA_DIR/grimoires/<id>/` when R2 is unset), with a fifth tool `grimoire_write` (replace or append; `.md .yml .yaml .txt .json`; 200 KB a file, 500 files). Members cannot see each other's files (tested).
- Collective source on Render: **no extra storage needed.** `SnapshotSource` streams the repo tarball to a temp file and keeps only the text files: 7.1 MB on disk, 13 s cold, 0.2 s warm, refreshed when the branch head moves (checked at most every 5 minutes, one GitHub API call). The R2-and-GH-Actions copy is not needed unless Render's disk or GitHub rate limits prove a problem; Render's disk is ephemeral, so a restart re-fetches.
- The Cloudflare Worker (`cf-proxy.js`) forwards every path and header verbatim, so `/mcp`, `/oauth/*` and `/.well-known/*` need no Worker change.
- Env: `MCP_PUBLIC_URL` (issuer; default `https://score.joinrabble.world`), `MCP_ACCESS_TTL_MIN`, `MCP_REFRESH_TTL_DAYS`, `GRIMOIRE_REPO`, `GRIMOIRE_REF` (default `new-horizons`), `GITHUB_TOKEN` (optional), `GRIMOIRE_SOURCE=snapshot` to ignore a local checkout.
- Tests: `tests/test_mcp_oauth.py` (24), `tests/test_grimoire_mcp.py` (12).

### Connecting
- Claude web: Settings, Connectors, add a custom connector with the URL `https://score.joinrabble.world/mcp`. It registers itself, opens the login page, and you sign in with the portal account. Sign in as RaBbLE-Architect for the Collective Grimoire, or a personal account for a personal one.
- Claude Code: `claude mcp add --transport http rabble https://score.joinrabble.world/mcp`, then `/mcp` to authenticate. Fallback without OAuth: `--header "X-API-Key: <key>"`.
- Neither works until this is deployed to Render (a push to the release branch auto-deploys; Mark's call).

## Slice 3: writes
Collective writes (personal Grimoires already have `grimoire_write`). Tools `grimoire_write_note` and `grimoire_propose_plan`: commit to an `agent-inbox` branch of RaBbLE-Grimoire through the GitHub API (a GitHub App or fine-grained token, contents write on that branch only), path-limited to `log/plans/`, `log/handoffs/` and an `inbox/` folder, one commit per call, author recorded as the member and the client. Mark merges. Never writes to `new-horizons` or `main`. Later: an R2 `Source` behind the same interface for personal Grimoires; `set_source()` already exists for the swap.

## Slice 4: Claude Code without the monorepo
Beyond reading: tools for the work itself (open blockers, epoch evidence, member status from `registry/`, task queue), plus prompts/resources so a remote session boots from `grimoire_orient`. Scope after slice 2.

## Open for Mark
- Scopes: one scope (`grimoire`) for now; split read and write when the Collective gets writes.
- Whether Mark's day-to-day account should also be allowed the Collective Grimoire (today only admin tier is).
- Migrating a personal Grimoire between R2 prefixes when personal Grimoires get a proper store.
- Which Grimoire paths a web session may write.
- Whether `grimoire_orient` should also surface the Collective `AGENT.md` Current State block (it lives in the Collective repo, not the Grimoire).
