#!/bin/bash
# Legacy entry point: compiler/ids is tracked now. Check rather than overwrite it.
set -eu
ref=${1:-3cc461450a9f9aa1f05f74bb4c2c2304caea2fed}
cd "$(git rev-parse --show-toplevel)"
if [ "$(git rev-parse "$ref:compiler/ids")" != "$(git rev-parse HEAD:compiler/ids)" ] ||
   ! git diff --quiet HEAD -- compiler/ids; then
    echo "compiler/ids differs from pin $ref" >&2
    exit 1
fi
echo "compiler/ids matches $ref"
