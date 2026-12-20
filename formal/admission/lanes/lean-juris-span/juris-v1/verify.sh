#!/bin/bash
set -euo pipefail
export LC_ALL=C
sha256sum --quiet -c SHA256SUMS
export REPLAY=${1:-.}
/data/lint/venv/bin/python -B check.py
if [ "$#" -ne 0 ]; then
 for m in Queue Grid; do cmp <(gzip -dc result/$m.gz) <(gzip -dc "$REPLAY/result/$m.gz"); done
fi
