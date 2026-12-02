#!/usr/bin/env bash
# Compare src/alif.py with tatarnetes/lib/alif.sh on sample strings (skips if the sibling repo is absent).
set -euo pipefail
here="$(cd "$(dirname "$0")/.." && pwd)"
lib="$here/../tatarnetes/lib/alif.sh"
[ -f "$lib" ] || { echo "skip: $lib not found"; exit 0; }
# shellcheck source=/dev/null
source "$lib"
fail=0
while IFS= read -r s; do
  for m in latin arab; do
    want="$(printf '%s\n' "$s" | { [ "$m" = latin ] && cyrl_to_latin || cyrl_to_arab; })"
    got="$(printf '%s\n' "$s" | python3 "$here/src/alif.py" "$m")"
    [ "$want" = "$got" ] || { echo "FAIL $m: $s"; fail=1; }
  done
done <<'EOS'
1 гыйнвар 2027, җомга
31 гыйнвар 2027, якшәмбе
Яңа ел белән! Кузакларың сау булсын!
Өчпочмагың өч почмаклы булсын!
EOS
[ "$fail" = 0 ] && echo "ok: alif.py matches alif.sh"
exit "$fail"
