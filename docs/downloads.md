# Download the errors

Every counted error in the law we hold, outside tax acts, as one table in several formats. This build holds **82,149 errors** (errors database of 2026-12-29 00:32 UTC): the headline count of 84,852 counted errors, less 2,703 that these files leave out: nearly all are in tax acts, some quote personal details of private people, and a few have no identified act.

| Format | What it holds | Link |
|---|---|---|
| CSV | All columns, UTF-8 with BOM, comma separated; opens in Excel and LibreOffice | [current CSV files](https://lexifina.com/global-law/errors) (in the Download menu; split by country code) |
| Excel (XLSX) | The same rows as a spreadsheet | [errors.xlsx](https://global-law.lexifina.com/errors/v1/downloads/errors.xlsx) (20.5 MB) |
| Parquet | The same rows, typed, for pandas, R, Spark or DuckDB | [errors.parquet](https://global-law.lexifina.com/errors/v1/downloads/errors.parquet) (13.6 MB) |
| DuckDB | Table `errors` (the rows) and table `meta` (build date, headline, counting rules) | [errors.duckdb](https://global-law.lexifina.com/errors/v1/downloads/errors.duckdb) (30.4 MB) |

The same rows, one JSON file per country, are listed in [index.json](https://global-law.lexifina.com/errors/v1/index.json) (`shards`), with counts by country, kind, level and label (`facets`). The errors counted up to 19 December 2026 and those of the review of 26 to 28 December 2026 (52,765) also have their own record in [`errors/<country>/<key>.json`](../errors/) and their place in [`manifest/locations.json`](../manifest/locations.json).

## Columns

`key`, `cc`, `country`, `region`, `level`, `act`, `act_title`, `prov`, `kind`, `labels`, `words`, `why`, `status`, `found_by`, `detector`, `first_found`, `official_url`, `prov_key`, `proof_ids`, `repo_url`, `explorer_anchor`.

`status` is the route by which the error counts: two readers, official page, certified kind, adjudicated, register or publication slip. A field is empty when it is not known.

## Refresh

The files are rebuilt from the errors database at most once a day; this page and the links follow. Each file name stays the same, so a link always gives the latest build. Check a download against `SHA256SUMS` next to the files.

## Licence

CC0 1.0 Universal, as the rest of this repository ([LICENSE](../LICENSE)). The quoted words are short extracts of the law held, limited to the erroneous words and their context.

## How to cite

Lexifina (2026). *Errors in the law: counted errors, version 1, data of 2026-12-29*. Global law compiler. https://github.com/lexifina/global-law-compiler/blob/main/docs/downloads.md

See also [CITATION.cff](../CITATION.cff).
