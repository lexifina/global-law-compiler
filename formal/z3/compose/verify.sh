#!/usr/bin/env bash
# Pipe one or more UTF-8 JSONL run.py outputs to this script from this folder.
# No input tree writes. Set LEAN to the absolute lean binary of 4.35.0.
set -eu -o pipefail
code=$(mktemp ./ReplayXXXXXX.lean)
trap 'rm -f "$code"' EXIT
{ echo 'import Lean.Data.Json'; cat Compose.lean Lia.leanpart Split.leanpart Witness.leanpart Driver.leanpart; } >"$code"
replay(){
 if [[ -z ${LEAN:-} ]]; then
   ~/.elan/bin/lean +leanprover/lean4:v4.35.0 -j1 -DwarningAsError=true --run "$code"
 else
   "$LEAN" -j1 -DwarningAsError=true --run "$code"
 fi
}
if [[ ${1:-} == '--pairs' ]]; then replay
else "${P:-python3.12}" -B hints.py | replay; fi
