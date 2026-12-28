#!/bin/bash
# Fetch the verifier's shared harness (compiler/tests/glcv) into this working tree as an UNTRACKED copy.
# Usage: tools/fetch_harness.sh [commit]   (default: the tip of origin/glc-verify; once the harness is on main, use main's copy instead)
set -eu
ref=${1:-origin/glc-verify}
git fetch -q origin glc-verify
new=$(mktemp -d compiler/tests/.glcv.XXXXXX)
trap 'rm -rf "$new"' EXIT
git archive -o "$new/glcv.tar" "$ref" compiler/tests/glcv   # the old copy goes only once the new one is whole
tar -xf "$new/glcv.tar" -C "$new"
rm -rf compiler/tests/glcv
mv "$new/compiler/tests/glcv" compiler/tests/glcv
echo "harness at $(git rev-parse --short=12 "$ref") in compiler/tests/glcv (untracked)"
