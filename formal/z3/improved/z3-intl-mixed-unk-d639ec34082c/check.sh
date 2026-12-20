#!/bin/bash
# 
set -euo pipefail
unset PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c SHA256SUMS
timeout 40 nice -n12 /data/lint/venv/bin/python -B reject.py
exec timeout 70 nice -n12 /data/lint/venv/bin/python -B build.py check
