#!/bin/bash
# Fetch the identity core (compiler/ids) at the pinned commit into this clone as an UNTRACKED copy
# (not on main yet; nothing of it is committed on this branch). Usage: fetch_ids.sh [commit]
set -eu
ref=${1:-6675c9d3df66487db15295d4ee920ee578570330}
git fetch -q origin glc-core-id
rm -rf compiler/ids
git archive "$ref" compiler/ids | tar -x
echo "identity core at $(git rev-parse --short=12 "$ref") in compiler/ids (untracked)"
