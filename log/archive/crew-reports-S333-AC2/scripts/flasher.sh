#!/usr/bin/env bash
# S334: Pocket flasher 0.1.0 live. Private R2 bucket, gate Worker on pocket.joinrabble.world, secrets from
# ~/.config/rabble/pocket-companion.secrets (never echoed). Undo: wrangler delete --name rabble-pocket-companion
set -euo pipefail
P=/home/rabble/RaBbLE-Collective/RaBbLE-Pocket
W=$P/companion-app/web
set -a; . ~/.config/rabble/pocket-companion.secrets; set +a
cd "$W"

echo "== 1. private bucket"
wrangler r2 bucket list | grep -q rabble-pocket-firmware || wrangler r2 bucket create rabble-pocket-firmware </dev/null

echo "== 2. upload 0.1.0 (16 parts + manifest)"
(cd "$P" && python3 ops/release-firmware.py 0.1.0 --no-build --upload remote)

echo "== 3. deploy gate Worker"
wrangler deploy

echo "== 4. secrets"
printf '%s' "$POCKET_CODE" | wrangler secret put EARLY_ACCESS_CODES >/dev/null
printf '%s' "$ACCESS_SIGNING_KEY"   | wrangler secret put ACCESS_SIGNING_KEY >/dev/null
echo ok

echo "== 5. verify (expect 200 page, 401 firmware without cookie, 401 bad code)"
sleep 20
curl -s -o /dev/null -w "page              %{http_code}\n" https://pocket.joinrabble.world/
curl -s -o /dev/null -w "manifest no-cookie %{http_code}\n" https://pocket.joinrabble.world/firmware/pocket/manifest.json
curl -s -o /dev/null -w "unlock bad code   %{http_code}\n" -X POST -H 'content-type: application/json' \
  -d '{"code":"nope"}' https://pocket.joinrabble.world/api/unlock
echo "Then open https://pocket.joinrabble.world, unlock with your code, flash the 1.75-B."
