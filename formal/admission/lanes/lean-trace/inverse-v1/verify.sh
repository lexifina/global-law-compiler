#!/bin/bash
set -euo pipefail
export LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum -c --quiet SHA256SUMS
sha256sum -c --quiet pins bindings.pin
/data/lint/venv/bin/python -B check.py
python3 -B bind.py
test ! -s result/bindings.log
grep -Fxq 'replaying Bindings' result/bindings.kernel
test "$(wc -l < result/bindings.kernel)" -eq 1
head -1 result/bindings.sha | sha256sum -c -
sha256sum -c --quiet pins bindings.pin
sha256sum -c --quiet SHA256SUMS
