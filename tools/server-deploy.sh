#!/usr/bin/env bash
# Driftsätter School Tycoons server (server/) på Cloudflare: Worker + Durable Object (Hub = pushkoderna) + cron
# + egen domän schooltycoon.8bitcat.io. Kör i Git Bash. (Samma upplägg som Santa Surfers skript.)
#   bash tools/server-deploy.sh            # ny kod
#   bash tools/server-deploy.sh --secrets  # första gången: APNS_KEY (Apples .p8) och TEST_NYCKEL (för server/test.mjs)
# Nycklarna läses bara här och skrivs aldrig ut.
set -euo pipefail
cd "$(dirname "$0")/../server"
export CLOUDFLARE_API_TOKEN="$(tr -d '\r\n ' < /c/Users/palss/.secrets/cloudflare-workers.txt)"
[ -d node_modules ] || npm install --no-audit --no-fund > /dev/null 2>&1
# konto-id:t direkt från Cloudflares API (wrangler whoami kan hänga i minuter när datorn är upptagen, 13 dec)
export CLOUDFLARE_ACCOUNT_ID="$(curl -s -m 30 -H "Authorization: Bearer $CLOUDFLARE_API_TOKEN" https://api.cloudflare.com/client/v4/accounts | grep -oE '"id":"[0-9a-f]{32}"' | head -1 | cut -d'"' -f4)"
npx wrangler deploy 2>&1 | grep -vE "^\s*$" | tail -8
if [ "${1:-}" = "--secrets" ]; then
  tr -d '\r' < /c/Users/palss/Downloads/AuthKey_LSUKCX663J.p8 | npx wrangler secret put APNS_KEY > /dev/null && echo "APNS_KEY satt"
  TESTFIL=/c/Users/palss/.secrets/schooltycoon-test.txt
  [ -s "$TESTFIL" ] || node -e "process.stdout.write(require('crypto').randomBytes(24).toString('hex'))" > "$TESTFIL"
  tr -d '\r\n ' < "$TESTFIL" | npx wrangler secret put TEST_NYCKEL > /dev/null && echo "TEST_NYCKEL satt"
fi
echo "---"; curl -s https://schooltycoon.8bitcat.io/ || true; echo
