#!/bin/bash
set -euo pipefail
export LC_ALL=C PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
p=${PYTHON:-/data/lint/venv/bin/python}
sha256sum --quiet -c SHA256SUMS
sha256sum --quiet -c parent.sha
(cd ..;sha256sum --quiet -c SHA256SUMS; "$p" -B rebuild.py check)
"$p" -B ../../../../standard/lookup.py < queue | cmp - after.jsonl
# capture the exit separately so a broken pipeline isn't mistaken for an expected refusal
set +e
"$p" -B ../../../../standard/lookup.py < tool-id 2>&1 | cmp - candidate.lookup
rc=("${PIPESTATUS[@]}");set -e
test "${rc[*]}" = '1 0'
"$p" -B panel.py check
