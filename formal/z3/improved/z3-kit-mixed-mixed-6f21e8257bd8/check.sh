#!/bin/bash
# frozen group check
set -euo pipefail
unset PYTHONOPTIMIZE
export PYTHONPATH=../tools OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c SHA256SUMS
cmp mixed_plain1.py ../tools/mixed_plain1.py
cmp bridge.py ../tools/table_bridge1.py
cmp single_field1.py ../tools/single_field1.py
for py in build.py single_field1.py probe.py; do
  nice -n12 /data/lint/venv/bin/python -B "$py"
done
