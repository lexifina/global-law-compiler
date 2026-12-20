# proofimp-z3-20261217-0345 | numerical review supplement

Use `bash check.sh` here. The parent manifest is unchanged: these are plain checks, not additional candidates, scores of legal proofs or independent legal readings.

Question: do the two rules select exactly the same points in a common closed integer box? Report a coordinate if not. Two methods ran in separate isolated Python invocations, reading shuffled input without IDs, mutation labels or answers. A tests the two original worked coordinates. B counts active intervals at each start and after each inclusive end; between consecutive events the four membership flags are constant. Thus the first unequal event inside the box (including its lower edge) suffices. Both methods have the same author. The oracle independently enumerates the finite sets. This is blindness of method inputs, not independent investigators or new legal evidence. The source group was already reviewed. Confirmation holds out 7 of 20 connected components of exact base and opposite rule serializations (with box); this does not promise disjoint abstract patterns or legal sources.

The generator, plan, inputs, probes and explicit answers were hashed before prediction; the two predictions before scoring. Each `.gz` holds JSON lines:

- `blind`: [ticket,lo,hi,base,trial,old_xs]; rules are [mode,A intervals,B intervals]. Each original has unchanged, reorder/duplicate, decomposition, opposite twin, one B membership toggle on A, and mode switch trials. A switch need not change the answer.
- `callsA`, `callsB`: [ticket,changed coordinate or null]. `oracle`: [ticket,original ID,class,all changed coordinates,fold]. `scores.tsv` tabulates per fold and class. A claimed point outside the difference is not credited.
- `probes`: [original ID,[lo,hi],old_xs,[[x,original_bool,twin_bool],...]]. Two distinct shared coordinates, including a true difference. Selected with the opposite twin visible, **not blind** and not general certificates. Both algorithms rechecked the pairs; sweep also checked all 1,084 individual flags. Distinguishing coverage 39/271 before, 271/271 after.

Decision under `plan.txt`: use B for full numerical comparison. Development: A missed 286/545 changes, B 0/545. Confirmation: A missed 129/243 (75 opposite, 52 single point, 2 direction), B 0/243. No spurious calls on 589 + 249 stable cases; neither method gave a wrong coordinate or abstained. B found the minimum differing point in every changed case. Do not use probes alone for equivalence. Neither method can resolve missing independent source readings.
