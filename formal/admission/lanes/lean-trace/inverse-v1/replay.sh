#!/bin/bash
# In a fresh copy (no result/, no files not listed in the README).
set -euo pipefail
export LC_ALL=C
python3 -B samples.py > words
bash build.sh
bash variants.sh
sha256sum words > result/query
printf '%s\n' 'native and interpreted identical; kernel, dependencies, variants complete' > result/ok
