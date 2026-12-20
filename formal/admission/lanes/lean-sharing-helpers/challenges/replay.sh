#!/bin/bash
set -eCu -o pipefail
export LEAN_ROOT=$HOME/work/proof-repair/tool
export PATH=$LEAN_ROOT/bin:$PATH LEAN_PATH=.:$LEAN_ROOT/lib/lean LD_LIBRARY_PATH=$LEAN_ROOT/lib/lean LEAN_SYSROOT=$LEAN_ROOT
sha256sum -c olean.hash
echo "bf8d54e4714cc4b03d3f6bb34c83b7202b87e49c8bfcbff6895c085bb90ceb38  $LEAN_ROOT/bin/lean
12c38901cdbfab178f1bf6145dd30012e9a3b2c11ca695292a5884fa3cbaddb6  leanchecker" | sha256sum -c -
for f in Trials Hits; do
 timeout 60 nice -n12 lean -j1 -DwarningAsError=true -o $f.olean $f.lean 2>&1 | tee -a $f.ax
done
rc=0
timeout 60 nice -n12 lean -j1 -DwarningAsError=true Miss.lean > miss.out 2>&1 || rc=$?
cat miss.out; test "$rc" = 1; grep -iq '^Miss.lean:4:.*error: type mismatch' miss.out
timeout 90 nice -n12 ./leanchecker --verbose Trials Hits Apps Calendar Steps Week Civil > check.log 2>&1
sha256sum Trials.lean Hits.lean Miss.lean replay.sh Trials.olean Hits.olean > receipt
echo "Miss exit $rc; Trials Hits checker exit 0" >> receipt
tail -4 check.log
