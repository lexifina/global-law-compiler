set -euo pipefail
L=${L:-../tool/bin/lean}; SRC=${SRC:-../src/formal-wave/wlform-lean/evidence}
"$L" --version
for k in Seats Bands Six;do
 echo ==== "$k"
 cat "$SRC/$k.lean" "${k}18.inc"|timeout 40 "$L" -j1 --stdin
done
