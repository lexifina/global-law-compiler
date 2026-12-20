# proofimp-z3-20261217-0510 | IE kit:limits, 17 Dec 2026

STATUS.tsv indexes every original ID by country labels, both act and provision IDs, unit, anchors and completed review steps. A completed step is an executed audit, **not a passed gate**. All rows were retired. No proposed legal rule, register edit or new score. The L018 subset uses virtual packet identities only. These cannot name real instruments or support legal conclusions. See ../manifest.jsonl for points and failed gates and ../REVIEW.md for the main tests. Required/excluded in anchor_check refers to the selected digit edge in the optimal exact sequence comparison only.

## Masked test of the reviewers

Two software checks on the same shuffled cards with the same source access. No IDs, keys or expected responses passed to the functions. Not independent people, legal readings or admission. For located records, reopen the named held file, verify digest and parse at the supplied character position; this cannot detect that the position itself is semantically wrong. For packets, the reference is only the software record. Test decimal values, not formatting. Card order is by digest.

Per original: unchanged decimal; leading-zero decimal; one-sided edit reversing the existential result; and a two-sided edit preserving the entire exclusive-membership table (transpose unequal marks, move equal marks together). Last case: e.g. 214/214 → 0/0 still gives neither side alone everywhere, despite two wrong fields. Likewise 13/10 → 10/13 keeps the exclusive positions while reversing attribution.

| Reference | Review | TP | FN | TN | FP |
|---|---|---:|---:|---:|---:|
| held digits | exclusive table | 240 | 240 | 480 | 0 |
| held digits | ordered fields | 480 | 0 | 480 | 0 |
| record only | exclusive table | 19 | 19 | 38 | 0 |
| record only | ordered fields | 38 | 0 | 38 | 0 |

For transcription checks compare ordered input fields directly, not only the solver answer or even its full XOR table. This is why the old items remain plain checks.

`bash check.sh` checks the pinned parent, stages no writes and compares all outputs. To generate from scratch use a separate empty directory with identical relative parent paths and the three Python files; run cases.py, judges.py, score.py in order with `stage` instead of `check`. The key is not opened by judges.py. The supplement does not switch the sealed manifest.
