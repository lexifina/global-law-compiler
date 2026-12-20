# proofimp-z3-20261217-0840 | 17 Dec 2026 UTC

## Does a free constant matter even when the query stays SAT?

Yes. The parent tests **existence** of an alarm after relaxing an equality.
An original SAT witness still works, so 0/497 changed SAT statuses does not
establish irrelevance. Here, for each fixed completion of the released slots,
ask if an alarm occurs at either scenario, then look for an opposite alarm
**over completions**. Do not substitute existence of one unique scenario.
Repeat for the whole table, which can change while the alarm stays unchanged.

For example, on `ab79175a` the false guard is [0,0] and the fallback copies.
At one, both bits survive. Release its right endpoint. Leaving it at zero
still gives the old witness; moving it to one leaves only false at both
points. Thus the same relaxed SAT problem also permits a complete repair.
On `d817f333`, the yes interval [1,1] can instead be extended down to zero.
At zero yes takes precedence over no and the unique answer changes to true;
uniqueness itself is preserved. Both examples use only binary endpoints.

## Complete scope

`rows.tsv` lists every original ID with its form, source label, status, core
counts, and every influential single or pair. Omitted slots have no effect
when freed alone. `documents.tsv` accounts for all **60** supplied digest
labels (58 in the numeric-citation subset, not 58 overall). These are not
verified statutes, titles or byte spans. All 138 retained only as plain checks.
No evidence added to the quality scorer or the legal record.

`profiles.json` is the shared evidence, not one proof per copy. Four ordered
forms, 95+38+4+1 uses. On both domains, of 497 single releases, 99 can change
the alarm, 142 more only the table (103 polarity, 39 priority), 256 neither.
All 177 endpoint-pair releases permit an opposite alarm in some completion.
These contrast with 78/177 changes in the parent's existential status.
The 99 positive rows need only the upper endpoint of the false guard fixed
at zero to guarantee an alarm. Preserving both returned sets also needs each
copy bit. For each of the 39 negatives, one endpoint of each guard suffices
for uniqueness (four choices); for the exact table the yes lower endpoint
must stay fixed at one (two choices). Per domain: 255 minimal subsets for
alarms and 177 for tables counted across IDs, not distinct proof claims.

## Why complete for these programs

The axis stays {0,1}. Both directions of axis relaxation in the untyped
integer query were tested separately in the parent; -1 and 2 are uncovered
by all original guards. This is not a guess that the axis matches law.
Each original integer lock is equality to zero or one. Endpoint order is
structural. Saturating values outside [-1,2] to the nearest boundary preserves
order, every lock's truth and each guard test at zero and one. Each resulting
ordered pair is itself valid in the integer encoding. This finite quotient is
therefore exact, including guards that miss both scenarios. Also check the
stricter plain program input domain allowing only binary endpoints. Neither
is a new legal premise. Polarity is Boolean throughout. One representative
per slot assignment, then group completions by changed coordinates; reuse
`../../tools/plain_circle_a1.py` packed compute and its existing general
transition validation. No fresh solver queries. 660 integer representative
and 72 binary assignments across the four forms; 120 subsets per domain.

`necessity.py` checks subset-union results against direct filtering under
all lock sets and checks the antichain of minimal sufficient sets in both
directions. It joins every disposition, checks old existential statuses,
and compares negative alarm cores to coverage-v1 after fixing the axis.
`replay.py` independently sends each seed through the actual integer guards
for every listed release, erasure and minimal-set deletion example. It checks
permitted changes, endpoint order, priority, conclusion and lock membership,
then rejects corruption of scenario zero. Counts refer to witness records,
not independent samples. No helper service and no second legal reading.

## Reproduction on lint

From the installed group: `nice -n12 bash necessity-v1/check.sh` (read-only).
Generate profiles with `python3 -B necessity.py`, rows with `python3 -B
necessity.py tsv`, documents with `python3 -B replay.py docs` from this
subdirectory. Parent and coverage-v1 are immutable pins, not overwritten.
