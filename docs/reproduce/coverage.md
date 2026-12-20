# 9. Coverage: how much of each country's law is held

[Guide index](../REPRODUCE.md) · Tested 17 December 2026: [transcript](../../verification/reproduce/coverage-2026-12-17.txt)

## What it does

Coverage compares what we hold with what exists, country by country and **level by level**: constitutions, national acts, national secondary legislation (regulations, decrees), state and regional law, and local law. International law and court decisions are measured separately. Three steps:

1. **Holdings by level.** Every document of every index gets a level from fixed rules (title words, act kinds, issuer, folder), and we count documents and provisions per level.
2. **Coverage per country and level.** Holdings divided by what exists: a published count of laws in force, else the official register (entries of unknown status counted as half), else the median of countries of similar population; capped at 100%. Regions count as represented with at least three acts or 50 provisions; local law is held by-laws against the number expected from comparable authorities.
3. **One figure.** Per-level coverage is weighted by population over the countries it applies to, and the five levels are combined with fixed weights: constitutions 5%, national acts 30%, secondary 25%, state and regional 20%, local 20%. On 17 December 2026 (08:40 UTC) this gave **73.7%**, with a range of 51.3% to 85.8% from varying the assumptions about what exists and what we hold. The range is not a confidence interval.

## What you need

- Public part: Python 3 (tested with 3.12.3), curl, network access. Under 1 MB and a few seconds.
- Holdings by level on the lint server: a shell there, Python with `duckdb`.

## Run it on a small public sample

Estonia's repository states its own coverage of national acts in `PLAN.md`: laws in force counted by a government review, and laws held complete. Then recompute the five-level combination from the published per-level figures.

```bash
set -euo pipefail
curl -q -fsSL --max-time 60 https://raw.githubusercontent.com/lexifina/estonia-law/cef0007f8c4a292578f9eb76c441e86bb2605f75/PLAN.md -o PLAN.md
grep -E '^\| Laws in force(, end of 2024| held by either rule)' PLAN.md | cut -d'|' -f2,3
python3 -c 'print(f"Estonian national acts held: {229 / 392:.1%} (about 229 of 392 in force)")'
python3 - <<'PY'
weights = dict(constitution=.05, acts=.30, secondary=.25, regional=.20, local=.20)
published = dict(constitution=(100, 99.9, 100), acts=(87.4, 65.5, 96.1), secondary=(81.4, 38.7, 90.8),
                 regional=(94.9, 70.8, 98.8), local=(15.9, 14.0, 47.7))   # (estimate, low, high), 17 Dec 2026 08:40 UTC
for i, name in enumerate(('estimate', 'low', 'high')):
    print(name, round(sum(weights[k] * published[k][i] for k in weights), 1))
PY
```

**On the lint server**, holdings by level for one country (Austria's national index, read-only):

Without lint server access, run the Estonia example above instead.

```bash server
/data/lint/venv/bin/python -I - <<'PY'
import duckdb
q = "select level, count(*) as documents, sum(provisions) as provisions from read_parquet('/data/lint/index/at/levels.parquet') group by 1 order by 3 desc"
for row in duckdb.sql(q).fetchall():
    print(*row)
PY
```

## Expected output

```text
 Laws in force, end of 2024 (government review of good lawmaking, reported by ERR on 22 April 2025) | 392
 Laws in force held by either rule | about 229 (233 with unvalidated texts)
Estonian national acts held: 58.4% (about 229 of 392 in force)
estimate 73.7
low 51.3
high 85.8
```

On the lint server, one line per level with documents and provisions (on 17 December: `acts 1740 55142`, `secondary 3748 27059`, `constitution 72 676`). The index changes as the repository grows. Levels such as `other_docs` and `courts` are held but not counted as coverage.

The national estimate uses a different rule from Estonia's own `PLAN.md`: it compares the documents held (amendments and duplicates included, capped at 100%) with the published count, which is why the world figure for national acts (87.4%) is not an average of per-country "complete" counts like Estonia's 58%.

## Scale it up

- Every country repository has a `README.md` and `FRESHNESS.md` with its counts; some (Estonia, Poland) have a `PLAN.md` or `vulnerabilities/` list with denominators and gaps.
- On the lint server, `/data/lint/work/levels_summary.json` gives documents and provisions by level for every index (national, regional, local, other national collections, international), rebuilt from the `levels.parquet` sidecars by `python -m lawlint.levels_summary` in the engine.

## Limits

- **Denominators are not public.** What exists in each country comes from official registers, published counts and population figures collected into a census on the lint server; the per-country table behind the five figures is not published. You can reproduce the combination (step 3) and one country's own count (Estonia above), not the world estimate from scratch.
- **Not a share of documents.** 73.7% is a population-weighted share at five domestic levels. It excludes international law (no comparable world count exists yet), guidance and all case law (courts have their own inventory: records from 390 of 642 courts in scope).
- **Holdings can overstate.** Our copies include amendments and duplicates, and a scan or an index entry counts as held even when its text cannot be checked; constitutions are held for all 209 jurisdictions, but not every copy is checked for the latest amendment. Older gap lists (local by-laws in India, China, the US, Indonesia, Pakistan and Nigeria; national acts in Nigeria, Ethiopia, Mexico and Indonesia) are not current rankings.
- **Levels are assigned by rules,** and a document whose level is unsure is marked so; regional coverage counts regions reached, not how much of each region's law is held.
- Coverage of **checking** (how much of what we hold has been linted or read) is a separate, rough figure; held is not the same as checked.

## Where the code lives

- Level rules and their application: the engine on the lint server (`lawlint/levels.py`, `lawlint/levels_rules.json`, `lawlint/levels_summary.py`; see [lint](lint.md)).
- Coverage of checking and the one total: [pipeline/ledger/coverage](../../pipeline/ledger/coverage) (`cover.py`, `checked.py`, `total.py`).
- Each country's own counts: its repository (`README.md`, `FRESHNESS.md`, `PLAN.md`).
