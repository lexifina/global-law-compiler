# proofimp-z3-20261217-2005 | 17 Dec 2026 UTC

## Cycle 2: does comparing both answers and all input sizes certify the inputs?

No. Version of review only. ZA kit:limits 391/391 retired already; **zero new
retirements**, no admissible replacements, no legal result. Mean Q zero, zero
excellent before and after. One line per original in `manifest.jsonl`. New ID
null. Official v3 gate and points unchanged (only L012 verified, remaining
L014 and L017 on all 391); no self-awarded clearances. Each line binds the
parent manifest and its own `evidence.jsonl` record SHA-256 (compact sorted
JSON, no LF). Sources and incumbent evidence remain pinned in the parent:
`sources.json.gz`, `plain.jsonl`, `official.jsonl`, `reviews.jsonl` with
L001–019, `necessity.json.gz` by plain key, `bounds-v1/guards.jsonl.gz`.
`bash check.sh` includes the parent lookup vs quality and register projection,
both ancestor checks and byte comparisons. Neither answers nor invocations
are proof counts. No new readings of legal bytes.

### Attack and verdict, applied per ID

* Faithfulness: block. `either` is existence of a difference on a closed
  integer axis, not exactly one witness. Both singleton marks lie inside;
  equality gives zero witnesses, inequality gives two. All selected rows have
  A shared between tests. `kit/formal/schema.py` checks a distinct twin and
  equal mode here, not a requirement to keep A. Test the consequences of
  removing that extra link. A successful twin is not a second reading.
* Reuse: block. Selected question lookup by singleton shape and numeric pair
  including axis: 150 states, 332 IDs with named peer in parental review.
  `tools/limits1.run` replaces every calculation. For this stress test searched
  prior limits/union tools for shared side, cardinality, anchors and aggregate
  checks. `probes_limits4` holds twin fixed when varying the original;
  `fiber_limits1` fixes a shared side while varying both inputs. Here both
  tests can vary, with neither side assumed shared. Reuse both prior plain
  machinery and the latter's normalized cache. `tools/anchor_limits1.py`
  shared by all 391 for release and control generation. Local copy pins panel.
* Generality: block. No quantification left beyond comparing supplied values.
  389 printed integer, one label, one section. Software ticks only, no amounts,
  independent binding, translation or lawful domain inferred.
* Robustness: changes needed. Outputs, worked checks, direction, even sizes
  do not force the inputs. Retain an anchor or check actual clipped sets.
  Identity of these sets would still not certify source or extraction.
* Scope: block. Error target is undetected changes to the inputs of a paired
  check. A solver per pair adds nothing. No known defect in a statute follows.

### Inversion and hypothesis tests

`k=split_index` is 0 for unequal original (3), 1 for unequal twin (388).
Write x,y for A-only and B-only ticks there. The other test shows equality.
With shared A, the equal pair must be two copies of split A. For connected
clips, the split allows only singletons or the private marks with the full
interior gap in common. 388 adjacent, three ambiguous (47/147, 4/2 twice).
One negative probe in the gap resolves each ambiguity. With unions, adding
any other tick to all inputs preserves these ordered answers: 38,929 such
single omissions checked. See `evidence.jsonl` for each replay. Reused
`tools/fiber_limits1.py` via adapted `build.py` and `judge.py` from
`z3-kit-limits-za-12e9b03c29ea/fiber-v1`. Exact `inverse.smt2`, `inverse.out`
and `cache.json` matched pinned earlier bytes, Z3 4.15.4 hash in cache;
14 shared checks (8 SAT/6 UNSAT), no new solve. They concern **only** the
connected split and linked pointwise inverse. Separate finite judge: 87,376
ordered subset pairs over sizes 2..8. Tying the two endpoints of each mark
changes sign sensitivity on 3,107 of 6,256 lock masks and table sensitivity
on 3,128. Minimal tied masks 5,6,9,10 select one endpoint per side; all
1,564 previous single-release table witnesses leave singleton shape. Not a
refutation of interval tests, but no transfer of necessity to tied literals.

### Without the link (new, direct argument)

Fix ordered signed outputs on n ticks. The split has arbitrary overlap outside
x,y (n−2 free bits); the equal test independently chooses a common set (n bits).
This describes unrestricted subsets, not the size-limited interval grammar.
Even **all four cardinalities** at the original value one only reduce this to
n possibilities. E.g. split A 47 and B 147. Move the equal inputs from both
47 to both 147: the implied shared side switches to B, with all answers,
worked checks, historical flip and sizes unchanged. Keeping singleton shape
and allowing endpoints of the closed box, 39,320 other equal marks checked
across 391 records. Without singleton restrictions a membership-only check
against these answers needs 78,640 bits across the records: split common
bits absent, equal common bits absent except the expected one present. Every
individual omission admits a rule-level change (including clipping a lone
out-of-box interval to empty); this is not a bound on aggregate checks.

For this baseline there is a compact sufficient test P over any clipped sets:
(1) signed split table unchanged; (2) equal table unchanged; (3) total number
of ticks covered by the two A inputs, counted separately, is two; (4) equal
A contains the old equal mark. Then each A contains at least one forced tick,
so each contains only its required tick. Directed tables force each B. The
converse holds by substitution. `drops_split_first` shows each of four checks
necessary given the other three, not optimality among all ways to summarize.
`adjudicate.py` additionally enumerates 1,118,208 ordered quadruples of subsets
for n=3..5 with fixed distinct marks by relabeling. No extra SMT needed.

### Label-blind software panel (not independent people or gate evidence)

PANEL pins methods, deck, key and plan; CALLS pins predictions before scoring.
Both programs saw only the same 4,692 token-ordered cards on stdin. C uses
bit masks, collecting all four sizes alongside signed answers. P uses tick
membership and the compact test. Target: ordered clipped set identity on the
same fixed axis. Each includes 391 clean, 391 duplicate, 391 out-of-box padding
controls. Both 1,173 TN, no FP, no abstentions, no incorrect explanations of
reported discrepancies. On nine change classes C: 2,737 TP and 782 FN
(both equal relocation classes); P: 3,519 TP and zero FN. Directed tables
alone miss 2,346. C missed 462 in development and 320 held out, P none on
either. No tuning. Prefer P to C for this narrow test, not to direct comparison
in general. Full confusion by class in `review-result.json`. `plan.txt` and
`adjudicate.py` specify split by axis and unordered private marks, 102/48
numeric keys. This was a constructed rule panel, not a sample of prevalence.

### Rebuild in an empty sibling with unchanged ancestors

```bash
set -euo pipefail
cp ../fiber-v1/{*.py,plan.txt} .
nice -n12 python3 -B build.py input
cmp inverse.smt2 ../fiber-v1/inverse.smt2
cp ../fiber-v1/inverse.out .
nice -n12 python3 -B build.py build
nice -n12 python3 -B judge.py > result.json
nice -n12 python3 -B panel.py build
sha256sum plan.txt sizes.py probe.py panel.py anchor_limits1.py deck.gz key.json > PANEL
for m in sizes probe;do gzip -dc deck.gz | nice -n12 python3 -B "$m.py" | gzip -n > "$m.gz";done
sha256sum sizes.gz probe.gz > CALLS
nice -n12 python3 -B adjudicate.py > review-result.json
for f in *; do cmp "$f" "../fiber-v1/$f"; done
```

For sweep, `bash check.sh` and rerun `inverse.smt2` against `inverse.out`
once per unique pinned stream in addition to the parent 0 and 1 streams.
Do not carry any gate judgment to a changed receipt.
