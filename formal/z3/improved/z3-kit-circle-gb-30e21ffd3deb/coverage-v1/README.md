# proofimp-z3-20261217-0840 | 2026-12-17 UTC

Item-level check of the installed GB kit:circle group. `status.tsv` is the list:
138 complete / 0 in progress / 0 not started. Complete means **retired**, not
admitted. All the controls apply to supplied programs. No legal conclusion.
Reproduce after the parent `check.sh` with `nice -n12 bash coverage-v1/check.sh`
from the parent. Read-only reconstruction: generate basis from shared.py, freeze
predictions with blind.py freeze before blind.py score, then coverage.py for TSV.
`SHA256SUMS` pins the parent and this version. No new score, no manifest switch.

## Cross-checks

The queue's sorted compact JSON metadata hash and ID-list digest are both
checked. Every ID joins the queue, sources, review codes, manifest, plain check,
ring, frozen reviewer experiment and the exact profiles used. The parent checks
against the official v3 lookup. There are 2,622 L001–019 observations, not
2,622 failures. For supporting evidence use the same ID in ../scope.json and
../manifest.jsonl. See ../REVIEW.md for scope, reviewer, attacks and verdicts
on all five angles, with the robustness decision under proof quality. Search:
kit:circle, circle, fixed sets, rotation and simultaneous state; shared tool
plain_circle_a1 rather than any new solver proof. TSV peer comparison distinguishes
133 identical ordered programs from five same-table peers with different steps;
this is not a claim of legal equivalence. Family breakdown by producer labels:

|Category and role|Complete|In progress|Not started|alarm / no alarm|
|---|---:|---:|---:|---:|
|national child|91|0|0|82 / 9|
|packet child|38|0|0|11 / 27|
|national article|4|0|0|2 / 2|
|national pair assumption|4|0|0|4 / 0|
|national exception assumption|1|0|0|0 / 1|

## Shared verification actually used

`shared.py` pins validation-v1's general.py, script, solver result and exact
plain program. Not a new Z3 run. Cached symbolic step: background SAT, no
counterexample for program or equivalent twin, two bad transitions SAT. At zero
when both masks include zero the bad priority outputs false instead of true.
At one when neither guard fires and inversion is selected, input false should
become true; ignoring inversion leaves it false. Replayed both models. Verified
all 2,048 state/guard/flip/point/seed transition bits and decoded membership
by direct comparison. Base is the identity. Since a step takes every possible
prefix map to the specified next map, induction covers finite compositions.
The actual packed evaluator runs on all 138, not on an example subset.

39 UNSAT alarm rows share two original forms. The extra initial copy changes
only names of guard parameters. With ordered endpoints and integer x fixed as
structural conditions, each inclusion-minimal lock set needs both scenario bounds
and one endpoint at 0 from the no-guard, one at 1 from the yes-guard. Each such
endpoint forces coverage at its point. Omitting an entire pair permits moving
that guard away; omitting a bound permits an exterior point. No flip matters.
`basis.json` maps four cores per form to actual slot names with drop witnesses
[x,no-low,no-high,yes-low,yes-high]. Shared cards.py enumerates subsets on
representatives -1..2 (clip endpoints for x=0,1; outside use original singleton
guards). Rechecked the witnesses including all remaining locks after renaming.
These are minimal semantic sets for the encoded alarm, not conflict cores of law.

## Review the reviewers

Two previously implemented methods: packed forward and backwards preimage.
Separate isolated processes get the same shuffled packet bytes (steps, claimed
sets and alarm) without ID, expected decision, fault label or other predictions.
Frozen `predictions.json` before `scored.json`. Neither is a human or legal
reader. Six cards per ID: clean, extra copy, wrong alarm, wrong set at zero,
wrong set at one, supplied twin answer on original. Count exact wrong fields,
not just whether a card is bad. Per method: 276 correct passes and 552 correct
rejections, zero misses, false blocks or abstentions. Scores by method, split
and class in scored.json. These 828 incidences reduce to **23 unique packets**.
One-step and two-step slices each touch 12 packets with one shared; not independent
holdout populations. All 11 packets exclusive to the two-step slice also agree.
No stronger reviewer selected; keep both as checks, not positive merits.
