#!/bin/bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c SHA256SUMS
for d in .. ../plain-v1 ../validation-v1; do (cd "$d"; sha256sum --quiet -c SHA256SUMS); done
python3 -B challenge.py ids | nice -n12 /data/lint/venv/bin/python -B ../../../../standard/lookup.py | nice -n12 python3 -B challenge.py | cmp - cases.jsonl
