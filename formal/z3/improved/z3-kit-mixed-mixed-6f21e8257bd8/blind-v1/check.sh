#!/bin/bash
# 
set -euo pipefail
unset PYTHONOPTIMIZE PYTHONPATH
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
for f in SHA256SUMS PINS; do sha256sum --quiet -c "$f"; done
(cd ..; sha256sum --quiet -c SHA256SUMS; cd typed-v1; sha256sum --quiet -c SHA256SUMS)
for f in panel1.py holdout1.py; do cmp "$f" "../../tools/$f"; done
nice -n12 python3 -B calibrate.py
nice -n12 python3 -B freeze.py
nice -n12 python3 -B judge.py | cmp - confirmation.json
echo 'confirmation 2 x 466: exact fault locations 233, clean 233 each; no misses, spurious calls or abstentions'
