#!/bin/bash
# Fetch the identity core (compiler/ids) at the pinned commit into this clone as an UNTRACKED copy
# Obsolete since glc-core-id merged into main: compiler/ids is tracked from main. Kept for replays of
# older pins (their bundles name the glc-core-id commit). Usage: fetch_ids.sh [commit]
# Run from the clone's top folder.
set -eu
ref=${1:-9499c8f977519c4ae0bcb4434e87d58f23015093}
git cat-file -e "$ref^{commit}" 2>/dev/null || git fetch -q origin glc-core-id
rm -rf compiler/ids
git archive "$ref" compiler/ids | tar -x
echo "identity core at $(git rev-parse --short=12 "$ref") in compiler/ids (untracked)"
