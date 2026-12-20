# proofimp-z3-20261217-0555 | free endpoints

The register's `lift.py` orders interval endpoints but bounds only the query point.
The first sensitivity replay tested representatives from the box. This supplement
proves completeness of the outcome sets for arbitrary integer endpoints; it
does not identify the representative set with the entire space of settings.
No change to the retirement manifest or its scores. No new solver queries.

## Why finite counts here cover Z

The observable for one interval is its set of integers inside the box. Moving
all endpoints below L to L−1, and above H to H+1 preserves order, every locked
value (all inside), and membership at all points of interest. Thus no behaviour
is lost. A nonempty clipped interval has a unique first and last point. Those
points give a realising original interval, even with retained endpoints, since a
retained endpoint lies inside and survives clipping. Empty is possible precisely
when neither endpoint is retained, e.g. use [L−1,L−1]. Count it only once.

Let A and B be the two families of possible clipped sets. The number of ordered
choices with no exclusive point is |A ∩ B|: one diagonal pair per common set.
Combine retained start restrictions and end restrictions to count that
intersection. Conflicting starts, conflicting ends, or start > end exclude a
common member. Remaining pairs in A × B give some exclusive point. Counts are
neither probabilities nor counts of unbounded assignments. The classifier is
shared `../../tools/clipcount1.py` (258 IDs, 184 states). `union_limits1` gives
independent point witnesses and core deletion checks. A second test enumerates
literal sets on small boxes including endpoint ties, non-singletons and edges.

All original marks lie strictly inside. For any non-full lock mask extend any
unlocked endpoint outward one tick. At that new point exactly one membership
changes. Hence only mask 15 fixes the directed table. This argument does not
assume the global existence bit changes. With unequal marks, some two-lock
subsets suffice to retain a hit. `range.tsv` shows minima and changes by ID;
mask bits 1,2,4,8 = A start, A end, B start, B end. `classes.json.gz` keyed by
plain state gives [no hit, hit, of which no hit with empty, of which hit with
empty] for each mask. Counts summed across rows/masks include repeated states.

Example: IE/CH day 25 vs 25 on [1,30], no locks. Each side has 465 nonempty
clipped intervals, plus empty. Both empty gives one extra agreement, and exactly
one empty gives 930 extra differences. The original two polarities are still
attainable. At all four locks the only sets are {25} and {25}. Extend A alone
to 26 and the point 26 witnesses the difference. No event identity inferred.

Run `bash check.sh` here. To rebuild the data in a clean sibling at identical
relative paths run `certify.py stage` with lint Python (`-B`), which creates
`.new` files exclusively. Compare before installation; never overwrite outputs.
