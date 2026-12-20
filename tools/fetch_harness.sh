#!/bin/bash
# Fetch the verifier's shared harness (compiler/tests/glcv) into this working tree as an UNTRACKED copy.
# Usage: tools/fetch_harness.sh [commit]   (default: the tip of origin/glc-verify; once the harness is on main, use main's copy instead)
set -eu
ref=${1:-origin/glc-verify}
git fetch -q origin glc-verify
rm -rf compiler/tests/glcv
git archive "$ref" compiler/tests/glcv | tar -x
echo "harness at $(git rev-parse --short=12 "$ref") in compiler/tests/glcv (untracked)"
