#!/bin/bash
# Fetch the identity core (compiler/ids) at the pinned commit into this clone as an UNTRACKED copy
# (not on main yet; nothing of it is committed on this branch). Usage: fetch_ids.sh [commit]
set -eu
ref=${1:-97e42aad3cd9de74dd704ed90738f0651e7b2425}
git fetch -q origin glc-core-id
rm -rf compiler/ids
git archive "$ref" compiler/ids | tar -x
echo "identity core at $(git rev-parse --short=12 "$ref") in compiler/ids (untracked)"
