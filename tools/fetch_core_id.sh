#!/bin/bash
# Fetch the identity core (compiler/ids) from its branch at a pinned commit into a FRESH working tree as an
# UNTRACKED copy (CONTRIBUTING: code against the core branch, never copy its files into a builder branch).
# Usage: tools/fetch_core_id.sh [commit]   (default: the B1 pin; once compiler/ids is on main, use main's copy)
# Guards: refuses when compiler/ids is tracked or already exists (it never removes anything), and when the
# local exclude does not ignore it. Add the exclude first:  printf '/compiler/ids/\n' >> "$(git rev-parse --git-path info/exclude)"
set -eu
ref=${1:-6675c9d3df66487db15295d4ee920ee578570330}
if [ -n "$(git ls-files -- compiler/ids)" ]; then echo "refused: compiler/ids is tracked in this branch" >&2; exit 2; fi
if [ -e compiler/ids ]; then echo "refused: compiler/ids already exists (use a fresh clone; nothing removed)" >&2; exit 2; fi
mkdir -p compiler/ids
if ! git check-ignore -q compiler/ids/keys.py; then rmdir compiler/ids; echo "refused: compiler/ids is not ignored (add the local exclude)" >&2; exit 2; fi
rmdir compiler/ids
git fetch -q origin glc-core-id
full=$(git rev-parse "$ref^{commit}")
git archive "$full" compiler/ids | tar -x
printf '%s\n%s\n' "$full" "$(git rev-parse "$full:compiler/ids")" > compiler/ids/PINNED
echo "identity core at $full (tree $(git rev-parse "$full:compiler/ids")) in compiler/ids (untracked)"
