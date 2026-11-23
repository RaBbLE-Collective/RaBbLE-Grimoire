#!/usr/bin/env bash
# S333 cutover: dev.joinrabble.world moves from the rabble-dev router to rabble-world-dev (static only),
# and the sCoRE proxy cron goes to */14. Content deployed = origin/new-horizons, so nothing else changes.
# Undo: re-attach the domain to rabble-dev in the dashboard (Workers > rabble-dev > Domains).
set -euo pipefail
C=/home/rabble/RaBbLE-Collective
A=0391968396156c874398a9696e0b3598
T=$(grep -m1 oauth_token ~/.config/.wrangler/config/default.toml | cut -d'"' -f2)

echo "== 1. detach dev.joinrabble.world from rabble-dev"
curl -sf -X DELETE -H "Authorization: Bearer $T" \
  "https://api.cloudflare.com/client/v4/accounts/$A/workers/domains/49e3cf39d332b69c89ea84c4f86727ff0ca434bf" >/dev/null && echo ok

echo "== 2. deploy rabble-world-dev (origin/new-horizons content + new config) with the domain"
git -C $C/RaBbLE-World fetch -q origin
W=$(mktemp -d /tmp/world-dev-XXXX)
git -C $C/RaBbLE-World archive origin/new-horizons | tar -x -C "$W"
cp $C/RaBbLE-World/wrangler.dev.jsonc "$W/"
(cd "$W" && wrangler deploy -c wrangler.dev.jsonc)

echo "== 3. deploy rabble-score proxy with the */14 cron (cf-proxy.js unchanged)"
S=$(mktemp -d /tmp/score-proxy-XXXX)
git -C $C/RaBbLE-sCoRE archive origin/new-horizons cf-proxy.js | tar -x -C "$S"
cp $C/RaBbLE-sCoRE/wrangler.jsonc "$S/"
(cd "$S" && wrangler deploy)

echo "== 4. verify"
sleep 20
curl -s -o /dev/null -w "dev /           %{http_code}\n" https://dev.joinrabble.world/
curl -s -o /dev/null -w "dev /chrysalis  %{http_code} -> %{redirect_url}\n" https://dev.joinrabble.world/chrysalis/
curl -s -o /dev/null -w "score /health   %{http_code}\n" https://score.joinrabble.world/health
curl -s -H "Authorization: Bearer $T" "https://api.cloudflare.com/client/v4/accounts/$A/workers/domains" |
  python3 -c "import json,sys;[print(' ',x['hostname'],'->',x['service']) for x in json.load(sys.stdin)['result'] if x['hostname'].startswith(('dev.','score.'))]"
echo "If dev / is 200 and points at rabble-world-dev: delete the router with  wrangler delete --name rabble-dev"
