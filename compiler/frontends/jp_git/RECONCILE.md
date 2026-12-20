# Japan (P5) source reconciliation, 15 Dec 2026

Corpus: japan-law repository, shallow tip b4469f0 (455,607 files) on the lint server.
Full history: main 2bc61c1, 50,356 commits (metadata digest jp-history-meta.tsv.gz,
sha256 prefix d2d0d559, oldest first). Historical blobs are not held: only the tip
tree is present, so per-revision text lineage is a gap; version rows come from
commit metadata only.

## Denominators
- scope-1819-JP: 9,004 law IDs, 50,423 revision rows (revisions.json, built 2026-12-10).
- laws.csv: 50,406 physical lines; not a revision denominator.
- day-laws.csv: 51,510 rows = 50,311 main commits + 1,199 rows from the `mishiko`
  branch (branch not held).

## Commit kinds (main, 50,356)
| kind | commits |
|---|---|
| correction | 41,177 |
| baseline | 8,981 |
| no kind | 160 (153 day-law rows, 7 tooling) |
| documentation | 38 |

- All 41,177 corrections carry Supersedes; Corrects ranges: closed D..D 35,744
  (the retrospective commits), open D.. 5,433.
- In-force date equals the Corrects start in 41,177/41,177; Corrects start equals
  the commit date in 0/41,177. Corrections and 8,980 baselines were recorded in
  2026-10; day-law commits are back-dated (1970-01-01 etc.), so their commit time
  is not a recording date (date_basis marks this).
- Distinct revision IDs on commits: 44,878 (5,433 repeats are tip restorations).

## Missing source rows (reported separately)
- revisions.json IDs absent from main: 5,545 = 1,139 on `mishiko` + 4,406 in no
  commit (PreviousEnforced 3,948, CurrentEnforced 235, UnEnforced 223; 1,318 acts).
- 59 `mishiko` revisions absent from revisions.json.
