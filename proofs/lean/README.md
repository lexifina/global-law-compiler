# proofs/lean: how to replay

```bash
python3 -IB proofs/lean/replay.py --jobs 4                       # every file: build, axiom audit, controls
python3 -IB proofs/lean/replay.py --only defect/numbering lib/    # only paths that contain one of these texts
(cd proofs/lean/lib && lake build)                                # the shared library on its own
```

Lean 4.35.0 and this repository are enough. A file passes when Lean accepts it and there is no `sorry` in anything it uses, nor an axiom other than `propext`, `Classical.choice` and `Quot.sound`. Files under `controls` in [replay.json](replay.json) are planted faults and must be refused with the stated error; controls inside a file are `example`s that Lean checks with it.

| Folder | What is inside |
|---|---|
| [lib/](lib) | The shared library: general lemmas that the proofs instantiate. New shared modules go here, once. |
| defect/ | Statements about one place in a law, or about an extracted list of labels or a printed date. |
| improver/, stream/, pipeline/, exploratory/ | Further proofs, by the work that produced them. |

Imports are found in the file's own folder and the folders above it, then in the extra roots of `replay.json`, then in `lib/`, then in [formal/lean/juris](../../formal/lean/juris).

| Module of lib/ | Use |
|---|---|
| `SeqFaults` | Repeated and left-out numbers of a list, exactly, decided on its runs; one label at several places (`TwiceDefect`) |
| `DateFaults` | Impossible dates and wrong weekdays, with the reason (uses `Week` in pipeline/dates) |
| `NatCore`, `NatFast`, `NatData` | Clean number sequences and Gregorian dates, and quick kernel checkers for long data |
| `VLang`, `VClaim`, `VCheck`, `VProof` | Two versions of a rule compared over typed facts: a checker proved sound, complete and least |
| `B3Bands` | Overlaps and gaps in band tables, from the same checker |
| `Exact` | The whole set of inputs where two versions differ, two rows overlap or no row applies |
| `DefSpec`, `DefProof` | Defaults and exceptions of an act, rules that can never apply |
| `Deadlines.*` | Periods between events and whether they can all be kept |
| `Nationality.*` | Nationality at birth: rules of each country as clauses, the coverage checker and its proof |
| `Precedent` | Later provisions that end or revive earlier ones |
| `QuestionRows` | What the recorded solver questions on pairs, lists, ranges, links and circles decide, for every pair, list and circle |
| `WllLemmas.*` | Sums, shares, quotas, bands, versions and dates used by single proofs |
