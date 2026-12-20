# 6. The errors database

[Guide index](../REPRODUCE.md) · Tested 17 December 2026: [transcript](../../verification/reproduce/database-2026-12-17.txt)

## What it does

One read-only DuckDB file on the lint server, `/data/lint/db/errors.duckdb`, holds every finding of every method and its state, and gives the headline count. It is rebuilt every 10 minutes from the files the detectors, readers and checks write; nothing is edited by hand.

| Table or view | What it holds |
|---|---|
| `findings` | Every finding once (repeats from several runs or methods joined): `key`, country, level, language, act, provision, `kind`, exact `words`, official `url`, `why`, `found_by` (script, tree, comparison, reading), `status` |
| `faults`, `verdicts`, `confirmed`, `published` | The mechanical engine's faults, each reader's verdict, two-reader agreements, the latest publication dry run |
| `certified`, `certified_kinds` | Findings that count through a validated check, and those kinds |
| `proofs`, `tree_faults` | The quality of each solver and proof result; faults of the parsers (trees that do not match their source) |
| `acts`, `levels` | Document metadata and the level of law of each document |
| `v_errors` | **The headline:** every confirmed error once: status `copy` (two readers agreed on our copy) or `official` (the official page shows it), plus certified findings; scope law or tax |
| `v_total` | One row: `read_twice`, `certified`, `total`, and for context `not_read` (flags nobody has read) and `one_yes` (one reader so far) |
| `v_errors_by_kind` | Confirmed errors per kind |

Statuses in `findings`: `flag` (not read), `once` (one reader so far), `copy`, `official`, `rejected` (a reader ruled it out), `lead` (a legal question, never counted), `unsettled`, `withdrawn` (left the count after a re-check). Only `copy`, `official` and certified findings count.

## What you need

- A small database of your own (public sample): Python 3 (tested with 3.12.3), a venv with `duckdb==2.0.1`, this repository. Under 100 MB and a minute.
- The real database: a shell on the lint server (2.7 GB file; reading needs no write access).

## Run it on a small public sample

[tools/errors_db.py](../../tools/errors_db.py) builds a database with the same `findings` columns and the same headline views from flags or engine faults, readers' verdicts and official-page checks, with the counting rule of [confirm](confirm.md). The verdicts below are **invented** to show the rule; they are not readings.

```bash
set -euo pipefail
: "${GLC:?set GLC to your compiler checkout}"
python3 -m venv .venv && . .venv/bin/activate
pip -q --disable-pip-version-check install duckdb==2.0.1
get() { mkdir -p "$(dirname "$1/$3")"; curl -q -fsSL --max-time 60 "https://raw.githubusercontent.com/lexifina/$1/$2/$3" -o "$1/$3"; }
get belgium-law e8cd25c79c43ecba00a96c817c8ed19cb209c485 loi/defense-nationale/2018/2018040552/text.md
get canada-law f7de6251d01d89608881bdccf635c1a4ee41c9f8 SOR-2010-120/text.md
get andorra-law a4fbdda050f1109299dc8123311176a5d4afbc92 lleis/2018-031/article-108.md
for x in fr:belgium-law en:canada-law ca:andorra-law; do python3 -I "$GLC/tools/scan_modules.py" --lang "${x%%:*}" "${x#*:}"; done > flags.jsonl
python3 - flags.jsonl <<'PY'
import csv, hashlib, json, sys
# Invented verdicts and one official-page check, to show the counting rule. Not real readings.
plan = {'belgium': [('r1', 'error'), ('r2', 'error')],      # two blind readers agree: counts
        'canada': [('r1', 'error'), ('r2', 'not_error')],   # one reader rules it out: does not count
        'andorra': [('r1', 'error')]}                         # one reader, and the official page shows it: counts
with open('verdicts.csv', 'w', newline='') as v, open('official.csv', 'w', newline='') as o:
    vw, ow = csv.writer(v), csv.writer(o)
    vw.writerow(['id', 'reader', 'verdict', 'saw_claim']); ow.writerow(['id', 'url', 'shows'])
    for r in map(json.loads, open(sys.argv[1], encoding='utf-8')):
        key = hashlib.sha1(f"{r['module']}:{r['check']}:{r['file']}:{r['start']}".encode()).hexdigest()[:16]
        country = r['file'].split('-law')[0]
        for reader, verdict in plan[country]:
            vw.writerow([key, reader, verdict, 'no'])
        if country == 'andorra':
            ow.writerow([key, 'https://www.bopa.ad/', 'yes'])
PY
python3 -I "$GLC/tools/errors_db.py" --flags flags.jsonl --verdicts verdicts.csv --official official.csv --out errors.duckdb
python3 -c 'import duckdb; c = duckdb.connect("errors.duckdb", read_only=True); print(c.sql("select act, kind, status from findings order by act").fetchall()); print(c.sql("select * from v_errors_by_kind").fetchall())'
```

**On the lint server**, the real database, read-only (the lint server venv has `duckdb`):

Without lint server access, run the sample above with invented verdicts instead.

```bash server
/data/lint/venv/bin/python -I - <<'PY'
import duckdb
c = duckdb.connect('/data/lint/db/errors.duckdb', read_only=True)
print(c.sql('select * from v_total').fetchall())
print(c.sql('select how, count(*) from v_errors group by 1 order by 2 desc').fetchall())
print(c.sql('select kind, errors from v_errors_by_kind').fetchall())
print(c.sql("select status, count(*) from findings group by 1 order by 2 desc").fetchall())
PY
```

## Expected output

```text
1 files, 1 flags
1 files, 1 flags
1 files, 1 flags
[(2, 0, 2, 0, 0)]
[('andorra-law/lleis/2018-031/article-108.md', 'Gaps in coverage', 'official'), ('belgium-law/loi/defense-nationale/2018/2018040552/text.md', 'Contradictions', 'copy'), ('canada-law/SOR-2010-120/text.md', 'Gaps in coverage', 'rejected')]
[('Contradictions', 1), ('Gaps in coverage', 1)]
```

`v_total` reads: 2 confirmed (`read_twice` includes official-page confirmations, as on the server), 0 certified, 2 in all, no unread flags, no single readings. The last line lists two kinds with one error each; kinds with equal counts can come in either order.

On the lint server the build of 10:50 UTC on 17 December 2026 gave `[(31048, 305, 31353, 9551238, 30059)]`: 31,353 confirmed errors (31,048 read twice or shown on the official page, 305 through a validated check), with 9,551,238 flags nobody has read and 30,059 findings with one reader so far. The database is rebuilt every 10 minutes, so your numbers will be those of the latest build; the transcript shows the build it read.

Re-run on 18 December 2026 (build of 23:54 UTC on 17 December): `v_total` on the lint server now has 19 columns (`read_twice`, `certified`, `register_attested`, `certified_by_proof`, `total`, `deeper`, `not_read`, `not_read_court`, `one_yes`, `one_no`, `one_unsure`, `split`, `needs_official_check`, `needs_independent_read`, `merged`, `withdrawn`, `once_legacy`, `publication_errors`, `official_publication_errors`), and the first line read `[(34439, 305, 805, 0, 35549, 507, 3985532, 20593, 53, 30114, 2433, 1543, 2147, 118, 41, 290, 31991, 30, 30)]`; the second line also lists `lead adjudication`, `official register` and `official page, checked by machine`. The public sample above still builds the five-column `v_total` of 17 December.

## Scale it up

- Pass every fault list of a lint run (`--faults results/<cc>/faults.jsonl`, repeatable) and every flag file (`--flags`), then the verdicts of your readers. A key seen twice counts once.
- Add `--withdrawn` with the ids that failed a re-check: they leave the count.
- Query by country, level or kind: `select cc, level, kind, count(*) from v_errors group by all`.

## Limits

- **The real database is not public.** It holds reader verdicts, internal file paths and findings not yet published. The README's headline and the published examples come from it; the public check of any single error is the official page in its `url`.
- **This repository cannot rebuild it.** The builder reads the live result folders on the lint server (`/data/lint/work/dash/build_errors_db.py`, outside this repository); the findings ledger it reads is built by [pipeline/ledger/detect](../../pipeline/ledger/detect), which needs a separately staged store. `tools/errors_db.py` reproduces the views and the counting rule, not the history of readings.
- **One finding, not one law.** An act can hold several errors; a finding found by several methods counts once. Counts by country follow what we hold (see [coverage](coverage.md)), not how well a country drafts.
- Leads (including every clash with higher or international law), single readings, disputed findings and flags nobody has read are never in `v_errors`.
- Kinds are display groups (for example, engine `danglingRef` and `refToInactive` are both "Dead references"); the mapping is in `tools/errors_db.py`.

## Where the code lives

- [tools/errors_db.py](../../tools/errors_db.py): the public builder, views and counting rule.
- [pipeline/ledger/detect](../../pipeline/ledger/detect) (`build.py`, `credit.py`, `families.py`): the findings ledger; [pipeline/ledger/coverage/total.py](../../pipeline/ledger/coverage/total.py): one total with its history; [pipeline/ledger/total](../../pipeline/ledger/total): reconciliation checks.
- On the lint server: `/data/lint/work/dash/build_errors_db.py` (the database builder) and `/data/lint/db/errors_db_meta.json` (sizes and sources of the latest build).
