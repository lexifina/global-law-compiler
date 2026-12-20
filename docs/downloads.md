# Download the errors

Every counted error in the law we hold, outside tax acts, as one table in several formats. This build holds **52,974 errors** (errors database of 2026-12-19 18:46 UTC): the headline count of 55,098 counted errors, less 2,124 in tax acts, which these files leave out.

| Format | What it holds | Link |
|---|---|---|
| CSV | All columns, UTF-8 with BOM, comma separated; opens in Excel and LibreOffice | [current CSV files](https://lexifina.com/global-law/errors) (in the Download menu; split by country code) |
| Excel (XLSX) | The same rows as a spreadsheet | [errors.xlsx](https://global-law.lexifina.com/errors/v1/downloads/errors.xlsx) (11.8 MB) |
| Parquet | The same rows, typed, for pandas, R, Spark or DuckDB | [errors.parquet](https://global-law.lexifina.com/errors/v1/downloads/errors.parquet) (8.4 MB) |
| DuckDB | Table `errors` (the rows) and table `meta` (build date, headline, counting rules) | [errors.duckdb](https://global-law.lexifina.com/errors/v1/downloads/errors.duckdb) (19.7 MB) |

The same rows, one JSON file per country, are listed in [index.json](https://global-law.lexifina.com/errors/v1/index.json) (`shards`), with counts by country, kind, level and label (`facets`). Each error also has its own record in [`errors/<country>/<key>.json`](../errors/) and its place in [`manifest/locations.json`](../manifest/locations.json).

## Columns

`key`, `cc`, `country`, `region`, `level`, `act`, `act_title`, `prov`, `kind`, `labels`, `words`, `why`, `status`, `found_by`, `detector`, `first_found`, `official_url`, `prov_key`, `proof_ids`, `repo_url`, `explorer_anchor`.

`status` is the route by which the error counts: two readers, official page, certified kind, adjudicated, register or publication slip. A field is empty when it is not known.

## Refresh

The files are rebuilt from the errors database at most once a day; this page and the links follow. Each file name stays the same, so a link always gives the latest build. Check a download against `SHA256SUMS` next to the files.

## Licence

CC0 1.0 Universal, as the rest of this repository ([LICENSE](../LICENSE)). The quoted words are short extracts of the law held, limited to the erroneous words and their context.

## How to cite

Lexifina (2026). *Errors in the law: counted errors, version 1, data of 2026-12-19*. Global law compiler. https://github.com/lexifina/global-law-compiler/blob/main/docs/downloads.md

See also [CITATION.cff](../CITATION.cff).
