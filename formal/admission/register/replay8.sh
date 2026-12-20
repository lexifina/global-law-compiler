set -euo pipefail
cd /data/lint/work
source proofs/env
export PATH=$(lean35 --print-prefix)/bin:$PATH
export LEAN_PATH=.
mkdir -p proofs/register/r8/Juris
cd proofs/register/r8
cp ../../../formal/Juris/{Finite,Literal}.lean Juris/
cp ../../repair/{Queue,Attacks8}.lean .
for k in Finite Literal; do cmp Juris/$k.lean ../../repair/Juris/$k.lean; done
sha256sum Juris/*.lean *.lean $(which lean leanchecker)
for k in Juris/Finite Juris/Literal Queue Attacks8; do echo build $k; time lean -j1 -o $k.olean $k.lean >$k.log; done
(echo 'import Queue';for k in absent omitted lists omission duplicate doubled jump adjacent; do echo "#check @Juris.${k}_spec";echo "#print axioms Juris.${k}_spec"; done) > Probe.lean
lean -j1 Probe.lean > Probe.log; cat Probe.log
echo replaying; time leanchecker --verbose Juris.Finite Juris.Literal Queue Attacks8
echo starting-batches
for k in Absent Omitted Lists Omission Duplicate Doubled Jump Adjacent;do
 (echo 'import Queue'; for f in ../../repair/Batch$k[0-9]*.lean;do tail -n+2 "$f"; done) > App$k.lean
 echo $k; time lean -j1 -o App$k.olean App$k.lean >App$k.log; wc -l App$k.log
done
echo replay-again
time leanchecker --verbose App{Absent,Omitted,Lists,Omission,Duplicate,Doubled,Jump,Adjacent}
echo done
