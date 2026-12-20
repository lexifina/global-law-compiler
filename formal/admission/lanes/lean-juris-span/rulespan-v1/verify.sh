#!/bin/bash
# Lint, from inside this immutable directory; optional single argument: fresh build root
set -euo pipefail
export LC_ALL=C
sha256sum --quiet -c SHA256SUMS
export REPLAY=${1:-.}
/data/lint/venv/bin/python -B boundary.py
/data/lint/venv/bin/python -B check.py
if [ "$#" -eq 0 ]; then exit 0; fi
for m in RunS RunV RunPermit; do cmp <(gzip -dc result/$m.gz) <(gzip -dc "$REPLAY/result/$m.gz"); done
