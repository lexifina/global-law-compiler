#!/bin/bash
# Fetch the identity core (compiler/ids, branch glc-core-id) into this working tree as an UNTRACKED copy,
# at the commit the landing adapter pins (compiler/frontends/landprov/ident.py PIN). Once the core is on
# main, main's tracked copy is used instead and this script is no longer needed.
# Usage: tools/fetch_identity.sh [commit]
set -eu
ref=${1:-97e42aad3cd9de74dd704ed90738f0651e7b2425}
if git ls-files --error-unmatch compiler/ids/keys.py >/dev/null 2>&1; then
  echo "compiler/ids is tracked here (core merged): nothing to fetch"; exit 0
fi
git fetch -q origin glc-core-id
rm -rf compiler/ids
git archive "$ref" compiler/ids | tar -x
echo "identity core at $(git rev-parse --short=12 "$ref") in compiler/ids (untracked)"
