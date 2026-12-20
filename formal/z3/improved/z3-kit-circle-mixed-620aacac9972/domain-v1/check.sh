#!/bin/bash
# read-only sweep. Solver-stream replay separate.
set -euo pipefail
unset PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c SHA256SUMS
(cd ../challenge-v1; nice -n12 bash check.sh)
nice -n12 python3 -B build.py check >/dev/null
nice -n12 python3 -B verify.py
nice -n12 python3 -B attack.py
nice -n12 python3 -B core_guard.py | cmp - strict_cores.json
