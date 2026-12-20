#!/bin/bash
set -euo pipefail
export PATH=$HOME/.elan/toolchains/leanprover--lean4---v4.35.0/bin:/usr/bin:/bin LEAN_PATH=. LEAN_NUM_THREADS=1
cd proofs/standard
echo '9a385c79ce0eda1cd3a1fc137a38326b70f78d256ec71c5c48dfea452ac073e3  spanS.sha' | sha256sum --quiet -c -
sha256sum --quiet -c spanS.sha
mkdir ../register/rs
cp {RuleSpan,Packet,SpanProof,AttacksS,Consumer,Streams,AppsS,RunS}.lean ../register/rs/
cd ../register/rs
! grep -E '\b(sorry|admit|axiom|unsafe|native_decide|partial|run_cmd)\b' *.lean || exit 17
mods=(RuleSpan Packet SpanProof AttacksS Consumer Streams AppsS)
for k in "${mods[@]}"; do
 echo "$k"; cmp "$k.lean" "../../standard/$k.lean"
 time lean -j1 -o "$k.olean" "$k.lean" >"$k.log"
done
(time lean -j1 --run RunS.lean |gzip -n > got.gz)
gzip -dc got.gz|sha256sum;gzip -dc got.gz |wc -l
(time leanchecker --verbose "${mods[@]}")
echo 'import AppsS' >Probe.lean
for i in $(seq -w 1 10); do echo "#check @RuleSpan.span$i"; echo "#print axioms RuleSpan.span$i"; echo "#print RuleSpan.S$i"; done >>Probe.lean
(time lean -j1 Probe.lean >Probe.log);echo done
