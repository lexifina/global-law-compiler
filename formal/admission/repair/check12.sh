#!/bin/bash
# Check archived manifests only; does not re-run any producer or gate.
set -euo pipefail
sha256sum -c --quiet index12.sha
( tail -n +2 inputs.sha
  while read -r hash f; do
    case "$f" in
    inputs.sha) ;;
    blind.sha|windows.sha) sed 's,  ../../strong/strong.py$,  strong.py,' "$f" ;;
    *.sha) cat "$f" ;;
    esac
  done < index12.sha
) | sha256sum -c --quiet -
echo 'Pinned archive checks OK; superseded draft inputs.sha:1 excluded, exact local strong.py substituted for upstream path.'
