# Held lineage cases (lineage_hand.tsv)

These are cases read by hand from the pinned clone (PIN cef0007f8c4a). Each row is one
(act, revision, from_path, to_path). `relation` is the primary relation that the code must
give. `candidate` is evidence that is kept apart from it and is never asserted.

## Counts (checked by test_lineage.py::test_hand_fixture_counts)
- 131 distinct keys: pass 1 (67 rows, file events) and pass 2 (64 rows, carried sentences).
  - Tax acts: 5 (the acts in versions.TAX), all in pass 1. These 5 are **not counted** in the fresh n.
  - Non-tax: 126. This is the fresh n.
- Primary relations: unknown 47 (4 of them tax); split_from 44; merged_into 20; same 11 (1 tax);
  text_changed 3; gone 3; new 2; renumbered_from 1.
- Pass 1: a body that states no status, or an effective date that runs backwards against the predecessor,
  leaves the row unknown. A file event alone never gives a split or merge.

## Pass 2: carried sentences (split_from, merged_into)
The 64 pass-2 rows were labelled from a hand reading of 711 candidate (source, target) pairs in one record and
one act (sentences that leave one section and appear in another); the reader kept 44 splits and 22 merges and
rejected 25 pairs before the rule was written. Two of the 22 merges are not in the fixture: tuos 41 -> 39¹ and
rls 323 -> 146² are a single repealed section whose text moves into a section that is new in the same record;
the rule gives no row for that shape (it cannot be told from a renumbering with rewording), and these 2 are
recorded as misses, not relabelled. The 25 rejected pairs are kept in the test as pairs that must get no
asserted split or merge row. `why` carries the longest carried sentence in Estonian.
Rule (lineage.carry): a claim needs 80 carried characters and one carried sentence of 60 or more; sentences
printed in 3 or more sections of the act are shared wording and do not count. No claim when a section heading
of either number is printed inside one of the four bodies, when the same carried sentences reach two sections,
for a pair already linked by pass 1, or for the preamble. split_from: a source that reaches two or more sections,
or a live source that keeps some of its own sentences (live sources that each reach only one section that two
or more of them reach give no row). merged_into: a repealed or removed source, when two or more such sources
reach one section, or when it reaches an existing section that keeps some of its own earlier sentences.
Rows: source text_comparison, confidence medium, note "N sentences carried".
At PIN: split_from 95, merged_into 25 (120 rows). Hand cases: splits 44/44, merges 20/22, rejects 25/25 with no row.
Other rows (56, not in the hand set): 40 read, 38 right, 1 wrong (msos 20 -> 1: a treaty title carried into
the scope section), 1 doubtful (maars 23³ -> 34¹).

## Candidate evidence (kept separate)
Candidates on unknown rows: split_from 21, merged_into 9, unknown 9, renumbered_from 3, same 2, none 5.
A candidate is only a hint for a reader. It is never re-attached without content evidence.

## Explicit gaps
- renumbered_from: the pinned history has exactly 1 asserted row (rvs 7e50e2bb00e para-113 -> para-131), so the
  fixture has 1. No further held example exists to add. Planted cases in test_lineage.py cover the other shapes
  (chains, gaps, duplicates, consumed deletions) and are scored apart from the held cases.
- split_from / merged_into from file events alone: none, by design (candidates only). Asserted rows come
  only from pass 2.
- Tax rows: only 5 held. Tax is kept out of the fresh n.

## Label history (frozen original, revisions apart)
- 4eb65e5: original labels (frozen; git show 4eb65e5:compiler/tests/ee/fixtures/lineage_hand.tsv).
- 888bac1: three labels revised after code changes.
  - ers 6c397ea8034 para-012 -> para-12-13: same -> text_changed. Body "[Kehtetud]" became "[Kehtetu]"; confirmed by
    the tester (byte and normalised comparison both differ).
  - igus 27f2436e23b para-031 and pandiks bc9bb2822e9 para-066: same -> unknown. The predecessor date 2026-11-17 came
    from commit 7b224cf6dc7 (Kind: documentation), a byte-identical move of 6,401 files across 35 acts.
- FLAG-10134 fix: a layout record that moves a byte-identical blob keeps the predecessor's effective date, so
  igus and pandiks are back to their original label `same`. Only byte identity counts. Text that is equal only after
  normalisation (for example NBSP to space) is not treated as identical.
- Revised labels earn no blind credit. Only ers is revised against the original. It stays revised because the bodies differ.
