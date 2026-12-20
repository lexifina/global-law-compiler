#!/bin/bash
# from group directory; uses frozen solver responses
set -euo pipefail
unset PYTHONOPTIMIZE
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
py=/data/lint/venv/bin/python
sha256sum --quiet -c SHA256SUMS
"$py" -B ../../../standard/lookup.py <ids | cmp - official.jsonl
"$py" -B freeze.py | cmp - sources.json
python3 -B graph.py check | cmp - certificates.json
python3 -B audit.py | cmp - manifest.jsonl
python3 -B verify.py manifest.jsonl
