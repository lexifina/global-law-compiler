#!/bin/bash
# Dry landing check (no branch or ref is changed; only loose objects are written in this clone).
# For main M, identity core I and this branch O it builds both landing orders (M+I+O, M+O+I) with
# git merge-tree and reports how many files under the shared identity paths differ from I.
# A safe graph gives 0 in both orders. With --repair it also simulates the approved repair:
# merge integrated main (M+I) into O and restore the shared paths exactly from it.
# Usage: landing_check.sh [O=HEAD] [I=origin/glc-core-id] [M=origin/main] [--repair]
set -eu
O=${1:-HEAD}; I=${2:-origin/glc-core-id}; M=${3:-origin/main}; R=${4:-}
cd "$(git rev-parse --show-toplevel)"
export GIT_AUTHOR_NAME=dry GIT_AUTHOR_EMAIL=dry@example.invalid GIT_COMMITTER_NAME=dry GIT_COMMITTER_EMAIL=dry@example.invalid
sp="compiler/ids compiler/tests/identity compiler/schema"
fam="compiler/frontends/repo_prov compiler/tests/repo_prov docs/families"
mk(){ t=$(git merge-tree --write-tree "$1" "$2" | head -1) || { echo CONFLICT; return 0; }
      git commit-tree "$t" -p "$1" -p "$2" -m dry; }
rc=0
for order in IO OI; do
  if [ $order = IO ]; then a=$(mk $M $I); b=$(mk $a $O); else a=$(mk $M $O); b=$(mk $a $I); fi
  if [ "$b" = CONFLICT ] || [ "$a" = CONFLICT ]; then echo "$order conflict"; rc=1; continue; fi
  n=$(git diff --name-only $I $b -- $sp | wc -l); f=$(git diff --name-only $O $b -- $fam | wc -l)
  echo "$order shared_diff_vs_I=$n family_diff_vs_O=$f"; [ $n -eq 0 ] && [ $f -eq 0 ] || rc=1
done
if [ "$R" = --repair ]; then
  M2=$(mk $M $I); t=$(git merge-tree --write-tree $O $M2 | head -1)
  export GIT_INDEX_FILE=$(mktemp -u /tmp/landing_idx.XXXXXX)
  git read-tree $t; git rm -r -q --cached --ignore-unmatch -- $sp >/dev/null
  for p in $sp; do git ls-tree -r $M2 -- $p | git update-index --index-info; done
  F=$(git commit-tree $(git write-tree) -p $O -p $M2 -m repaired); rm -f "$GIT_INDEX_FILE"; unset GIT_INDEX_FILE
  echo "repair shared_diff_vs_M2=$(git diff --name-only $M2 $F -- $sp | wc -l) family_diff_vs_O=$(git diff --name-only $O $F -- $fam | wc -l) outside_family_vs_M2=$(git diff --name-only $M2 $F | grep -cvE '^(compiler/frontends/repo_prov|compiler/tests/repo_prov|docs/families)/' || true)"
  for order in IO OI; do
    if [ $order = IO ]; then a=$M2; b=$(mk $a $F); else a=$(mk $M $F); b=$(mk $a $I); fi
    echo "repair $order shared_diff_vs_I=$(git diff --name-only $I $b -- $sp | wc -l)"
  done
fi
exit $rc
