# Locations of proofs and error records

Every proof and every published error record has a stable id that does not depend on where its file sits.

| What | Where | Id |
|---|---|---|
| Lean proof file | `proofs/lean/<source>/<family>/...` | first line `-- proof-id: pf-<12 hex>`; a theorem is `<file id>#<name>` |
| Python or SMT-LIB proof file | `proofs/z3/<source>/<family>/...` | `# proof-id: pf-...` (Python, after a shebang line) or `; proof-id: pf-...` (SMT-LIB) |
| Z3 question record | `proofs/z3/questions/<family>/<check>.jsonl` | field `proof_id` (`zq-<12 hex>`), one record per line; `role` says what it can show |
| Error record | `errors/<country>/<key>.json` | field `key`, with `"record": "error"` |

Sources: `pipeline` (theorems and solver files of the checking pipeline), `defect` (one Lean theorem per error), `stream`,
`exploratory` and `improver`. Families follow the error explorer's proof families.

To run every Python proof, solver file and recorded question again (Python 3.12 or later): `pip install z3-solver numpy`, then `python3 proofs/z3/replay.py`. Add a
folder or file to run part of it, `--seeds 3,11` for other random seeds, `--second` to ask cvc5 as well. Each check states the answer it
expects; another answer, no answer or a time-out fails. Files marked `not-a-proof` only searched or printed texts and are listed, not run.

The 9,551 recorded questions are not 9,551 proofs about law. Each row says in `role` what it can show:

| Role | Rows | |
|---|---:|---|
| question about a text | 1,897 | figures read from a law, put to the solver; 1,465 name the held text, the origin of the other 432 is lost |
| record comparison | 949 | dates or numbers of one document in two registers |
| supposed circle | 932 | a cross-reference, supposing that nothing else decides the case; seven different formulas in all (with the 77 planted changes: 1,009 rows), settled for circles of any length by one theorem, `settled_iff` in [QuestionRows](../proofs/lean/lib/QuestionRows.lean); no row shows that a law is circular |
| trivial control | 3,751 | a figure compared with itself: true by construction, no proof about law |
| planted change | 778 | a figure changed on purpose, which the check must find; `changed` gives the figure asked and the figure printed |
| test of a check | 1,194 | no law: pairs, lists and sizes. 540 of the 548 rows on one pair or list are instances of general theorems ([QuestionInstances](../proofs/lean/pipeline/general-lemma-or-test/QuestionInstances.lean)) |
| withdrawn | 50 | the reading was wrong; the reason is in `withdrawn`. `tools/check_question_readings.py` looks for the four ways it went wrong: two units on one axis, a range over midnight, places that are not counterparts, figures that are not at the place named |

An error record holds the key, country, kind, act and its title, provision, the quoted words, the reason, the official page,
the status and confirmation route, and the ids of the proofs that back it. Only counted errors are published; errors in tax acts
are not.

## The manifest

`manifest/locations.json` maps each proof id to its path, git blob id and, for Lean files, the line of each theorem, and each
error key to its path and blob id. A link is `https://github.com/<owner>/<repo>/blob/main/<path>#L<line>`, or the same with a
commit in place of `main` for a permanent link.

After moving or renaming any of these files, rebuild the manifest with one command and commit it:

```sh
python3 tools/rebuild_manifest.py
python3 tools/rebuild_manifest.py --check   # exit 1 when the manifest is out of date
```

The script finds every file by its id line or key, so no path is written anywhere else.
