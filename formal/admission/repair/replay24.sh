set -e
export LEAN_PATH=$PWD
L=${L:-../tool/bin/lean}
"$L" --version
timeout 70 "$L" -j1 -o Resolve.olean Resolve.lean >orig24.log
timeout 35 "$L" -j1 Batch24.lean > batch24.log
! grep -E '(error:|sorry|native|admit)' orig24.log batch24.log
