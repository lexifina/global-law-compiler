#!/bin/bash
set -euo pipefail
export PATH=$HOME/.elan/toolchains/leanprover--lean4---v4.35.0/bin:/usr/bin:/bin LEAN_PATH=. LEAN_NUM_THREADS=1
cd proofs/standard
echo '1d17ae68751c8efa940cd62599bbaf552103398947a72f3bb414886c8d9a9e0d  frontF.sha' | sha256sum --quiet -c -
sha256sum --quiet -c frontF.sha maskV.sha spanS.sha
mkdir ../register/rf
cp {RuleSpan,Packet,SpanProof,AttacksS,Consumer,Streams,MaskV,PacketV,MaskProof,Front,PacketF,FrontProof,AttacksF,ConsumerF,AppsF,RunF}.lean ../register/rf/
cd ../register/rf
! grep -E '\b(sorry|admit|axiom|unsafe|native_decide|partial|run_cmd)\b' *.lean || exit 17
mods=(RuleSpan Packet SpanProof AttacksS Consumer Streams MaskV PacketV MaskProof Front PacketF FrontProof AttacksF ConsumerF AppsF)
for k in "${mods[@]}"; do
 echo "$k"; cmp "$k.lean" "../../standard/$k.lean"
 time lean -j1 -o "$k.olean" "$k.lean" >"$k.log"
done
(time lean -j1 --run RunF.lean |gzip -n > got.gz)
gzip -dc got.gz|sha256sum;gzip -dc got.gz |wc -l
(time leanchecker --verbose "${mods[@]}")
echo 'import AppsF' >Probe.lean
for i in $(seq -w 1 10); do echo "#check @RuleSpan.front$i"; echo "#print axioms RuleSpan.front$i"; echo "#print RuleSpan.F$i"; done >>Probe.lean
(time lean -j1 Probe.lean >Probe.log);echo done
