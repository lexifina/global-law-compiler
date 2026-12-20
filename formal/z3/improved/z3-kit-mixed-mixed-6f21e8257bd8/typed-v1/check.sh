#!/bin/bash
# supplemental replay
set -euo pipefail
unset PYTHONOPTIMIZE
export PYTHONPATH=..:../../tools OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c SHA256SUMS
(cd ..; sha256sum --quiet -c SHA256SUMS)
cmp typed_controls1.py ../../tools/typed_controls1.py
nice -n12 /data/lint/venv/bin/python -B coverage.py
