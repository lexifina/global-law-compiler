#!/bin/bash
set -euo pipefail
export LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum -c --quiet SHA256SUMS pins
cmp queue.txt ../ids.txt
(cd ../inverse-v1 && bash verify.sh)
python3 -B extract.py
python3 -B status.py
sha256sum -c --quiet SHA256SUMS pins
