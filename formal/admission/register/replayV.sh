#!/bin/bash
set -euo pipefail
export PATH=$HOME/.elan/toolchains/leanprover--lean4---v4.35.0/bin:/usr/bin:/bin LEAN_PATH=. LEAN_NUM_THREADS=1
cd proofs/standard
echo 'ae5a962388b63c05acc3584ae8e3307dac05a69f075e7cbcc162a3854ffa140e  maskV.sha' | sha256sum --quiet -c -
sha256sum --quiet -c maskV.sha spanS.sha
mkdir ../register/rv
cp {RuleSpan,Packet,SpanProof,AttacksS,Consumer,Streams,MaskV,PacketV,MaskProof,AttacksV,ConsumerV,AppsV,RunV}.lean ../register/rv/
cd ../register/rv
! grep -E '\b(sorry|admit|axiom|unsafe|native_decide|partial|run_cmd)\b' *.lean || exit 17
mods=(RuleSpan Packet SpanProof AttacksS Consumer Streams MaskV PacketV MaskProof AttacksV ConsumerV AppsV)
for k in "${mods[@]}"; do
 echo "$k"; cmp "$k.lean" "../../standard/$k.lean"
 time lean -j1 -o "$k.olean" "$k.lean" >"$k.log"
done
(time lean -j1 --run RunV.lean |gzip -n > got.gz)
gzip -dc got.gz|sha256sum;gzip -dc got.gz |wc -l
(time leanchecker --verbose "${mods[@]}")
echo 'import AppsV' >Probe.lean
for i in $(seq -w 1 10); do echo "#check @RuleSpan.mask$i"; echo "#print axioms RuleSpan.mask$i"; echo "#print RuleSpan.M$i"; done >>Probe.lean
(time lean -j1 Probe.lean >Probe.log);echo done
