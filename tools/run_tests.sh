#!/usr/bin/env bash
# Run compiler/tests one folder per pytest process.
# Why: test modules share basenames across folders (test_adapter, test_b1, test_corekeys, ...), so a single
# `pytest compiler/tests` fails at collection ("import file mismatch"). Folders named like a package in
# compiler/frontends (clml, common, courts, p6courts, publisher) run without compiler/frontends on the path,
# so the package does not shadow the test folder; all other folders and the top-level files run with it.
# Usage: tools/run_tests.sh [extra pytest args]    Exit status: 0 only if every folder passes.
# Needs: PY with the dependencies, the lint engine pin (exported on first use from the engine repository,
# GLC_LINT_ENGINE_REPO, default /data/lint/engine) and the /data/lint paths the tests read (CONTRIBUTING.md).
# Without the engine or those paths (a fresh clone), the tests that need them are skipped with the reason.
set -u
cd "$(git rev-parse --show-toplevel)" || exit 2
if [ -z "${PY:-}" ]; then if [ -x /data/lint/venv/bin/python ]; then PY=/data/lint/venv/bin/python; else PY=python3; fi; fi
[ -d compiler/tests/glcv ] || bash tools/fetch_harness.sh >/dev/null || { echo "harness fetch failed"; exit 2; }
# the lint engine the front ends import: the pinned clean export (compiler/frontends/LINT_ENGINE_PIN), resolved
# once and passed on so every test process and subprocess reads the same one; GLC_LINT_ENGINE overrides it
if eng=$("$PY" compiler/frontends/lint_engine.py path 2>/dev/null); then
  export GLC_LINT_ENGINE=$eng; echo "lint engine   $eng"
else
  echo "lint engine   not available: tests that need it are skipped (see compiler/frontends/lint_engine.py)"
fi
root=$PWD; fe=$root/compiler/frontends; rc=0
run() { # $1 label, $2 PYTHONPATH, rest: targets
  local label=$1 pp=$2; shift 2
  out=$(PYTHONPATH=$pp "$PY" -m pytest "$@" -q -p no:cacheprovider "${EXTRA[@]}" 2>&1); r=$?
  [ $r -eq 5 ] && r=0  # no tests collected
  printf "%-14s rc=%s  %s\n" "$label" "$r" "$(printf "%s\n" "$out" | tail -n 1)"
  [ $r -eq 0 ] || { rc=1; printf "%s\n" "$out" | grep -E "^(FAILED|ERROR) " | head -n 20 | sed "s/^/    /"; }
}
EXTRA=("$@")
for d in compiler/tests/*/; do
  name=$(basename "$d")
  ls "$d"test_*.py >/dev/null 2>&1 || continue
  if [ -d "$fe/$name" ]; then pp=$root; else pp=$root:$fe; fi
  run "$name" "$pp" "$d"
done
run "top-level" "$root:$fe" compiler/tests/test_*.py
exit $rc
