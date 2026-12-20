#!/bin/bash
# Make the identity core (compiler/ids) available at the pinned commit, without deleting anything.
# - If compiler/ids is tracked in HEAD (the core has landed on main and was merged here), do nothing.
# - If an untracked copy exists, compare it with the pinned commit and report; never remove it.
# - Otherwise extract compiler/ids from the pinned commit as an untracked copy.
# The core is a pinned dependency (KEYS_PIN keys/1 on glc-core-id); no file of it is committed on this
# branch. Usage: compiler/frontends/repo_prov/fetch_ids.sh [commit]
set -eu
ref=${1:-c60e59fd418ea62772caaee6437e8d972193f0ea}
cd "$(git rev-parse --show-toplevel)"
if [ -n "$(git ls-files -- compiler/ids | head -1)" ]; then
  echo "compiler/ids is tracked in this checkout: nothing fetched"; exit 0
fi
git cat-file -e "$ref^{commit}" 2>/dev/null || { echo "commit $ref not present: run 'git fetch origin glc-core-id' first" >&2; exit 2; }
if [ -e compiler/ids ]; then
  tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
  git archive "$ref" compiler/ids | tar -x -C "$tmp"
  if diff -r -q -x __pycache__ "$tmp/compiler/ids" compiler/ids >/dev/null; then
    echo "untracked compiler/ids already equals $(git rev-parse --short=12 "$ref")"; exit 0
  fi
  echo "untracked compiler/ids differs from $ref: left unchanged; move it aside yourself" >&2; exit 3
fi
git archive "$ref" compiler/ids | tar -x
echo "identity core at $(git rev-parse --short=12 "$ref") in compiler/ids (untracked)"
