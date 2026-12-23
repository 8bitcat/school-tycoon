#!/bin/bash
# alla speltester, fyra åt gången med egna portar. Loggar i tools/out/log. Skriver en rad per test.
cd "$(dirname "$0")/.."; mkdir -p tools/out/log
kor() { local n=$1 p=$2; shift 2; local s=$SECONDS; PROV_PORT=$p timeout 420 node tools/$n.mjs "$@" > tools/out/log/$n.log 2>&1; echo "$n kod $? $((SECONDS-s)) s: $(tail -n 1 tools/out/log/$n.log | cut -c1-160)"; }
export -f kor
printf '%s\n' "prov 9877 --snabb" "guide-prov 9878" "tavla-prov 9879" "on-prov 9880" "moln-prov 9881" "stadier-prov 9882" "rum-prov 9883" "liv-prov 9884" "gata-prov 9885" "handelse-prov 9886" "i18n-sprak 9887" "i18n-koll 9888" "dela-prov 9889" | xargs -P 4 -I{} bash -c 'kor {}'
