#!/bin/bash
# Read-only checks, not fresh compilation. Optional absolute path containing a fresh replay.
set -euo pipefail
export LC_ALL=C PYTHONDONTWRITEBYTECODE=1
py=/data/lint/venv/bin/python
export REPLAY=$(realpath -e "${1:-.}")
test -n "$REPLAY"; test -d "$REPLAY"
sha256sum --quiet -c SHA256SUMS
sha256sum --quiet -c parents
for n in juris-v1 rulespan-v1; do
 (cd ../"$n" && bash verify.sh "$REPLAY/replay/$n")
 diff -qr ../"$n"/result replay/"$n"/result
done
diff -qr ../rulespan-v1/extra replay/rulespan-v1/extra
"$py" -B check.py
"$py" -B contrast.py
"$py" -B shortcut.py |cmp - shortcut.json
"$py" -B twins.py
"$py" -B manifest.py |cmp - manifest.jsonl
"$py" -B - <<'PY'
from dataset import *
x=json.load(open('candidate.json'))
assert x['id']=='improved/lean/lean-juris-span/splice-v1/src/Splice.lean:Splice.locate_spec'
assert x['q'] is None and not x['counted']
for n,h in x['sha256'].items():assert H(P(n).read_bytes())==h
PY
sha256sum --quiet -c parents
echo 'Verified: unchanged v3 100 originals, 24 at 85, 76 at 0. Candidate unadmitted.'
