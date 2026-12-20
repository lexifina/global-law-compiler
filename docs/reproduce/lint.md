# 3. Linting laws

[Guide index](../REPRODUCE.md) · Tested 17 December 2026: [transcript](../../verification/reproduce/lint-2026-12-17.txt)

## What it does

Linting runs simple, testable checks over every provision of a law, the way a linter checks code: a word printed twice, a parenthesis opened and never closed, a date that cannot exist, a number in digits that differs from the same number in words, two paragraphs with the same number or a number skipped, a reference to a provision that does not exist or has been repealed, a scale whose bands leave a value uncovered. Each hit is a **flag**: a candidate for a reader, not yet an error. [Confirmation](confirm.md) turns flags into counted errors; [error types](error-types.md) goes through each kind.

Two sets of detectors exist:

| Detectors | Where | Kinds | Who can run them |
|---|---|---|---|
| The mechanical engine (`lawlint`) | Its own repository on the lint server, `/data/lint/engine`; **not in this repository** | repeated words, punctuation, numbers and dates, numbering, dead and wrong references, outdated names, expired rules | Anyone with access to the lint server (part B) |
| The standalone modules | [pipeline/checks/modules](../../pipeline/checks/modules) in this repository | scale gaps, impossible ranges, inverted penalties, quorum above size, weekday and era slips, drafting blanks, corrections | Anyone with this repository (part A) |

## What you need

- Part A: this repository (`GLC` is your checkout), Python 3 (tested with 3.12.3), Git, network access to github.com. About 30 MB and 20 seconds.
- Part B: a shell on the lint server; Python 3.12 with the six packages pinned below; about 1 GB of disk and 10 minutes for one country.
- Public data only: Andorra's laws (andorra-law `a4fbdda050f1109299dc8123311176a5d4afbc92`) and Austria's federal law (austria-law `edc790b8f00d2a8bb5e1251dfef1533f28e2bb1b`, 15 December 2026).

## Run it on a small public sample

**Part A. The standalone modules on Andorra's 33,020 law files.** [tools/scan_modules.py](../../tools/scan_modules.py) runs the `text` and `logic` modules over every Markdown file of a folder and prints one JSON line per flag.

```bash
set -euo pipefail
: "${GLC:?set GLC to your compiler checkout}"
pin=a4fbdda050f1109299dc8123311176a5d4afbc92
git init -q andorra-law
git -C andorra-law fetch -q --depth 1 --filter=blob:none https://github.com/lexifina/andorra-law.git "$pin"
git -C andorra-law sparse-checkout set --no-cone /lleis/
git -C andorra-law checkout -q FETCH_HEAD
find andorra-law/lleis -type f | wc -l
python3 -I "$GLC/tools/scan_modules.py" --lang ca --cc ad andorra-law/lleis > flags-ad.jsonl
python3 -c 'import collections,json,sys; c=collections.Counter(json.loads(l)["check"] for l in open(sys.argv[1])); print(sorted(c.items()))' flags-ad.jsonl
grep -F '2018-031/article-108.md' flags-ad.jsonl | python3 -c 'import json,sys; [print(r["check"], r["score"], repr(r["words"])) for r in map(json.loads, sys.stdin)]'
```

**Part B. The mechanical engine on Austria's federal law (lint server).** The engine reads a country repository, writes an index (acts, provisions, citations) and then a fault list.

Without lint server access, run part A above on Andorra’s laws instead.

```bash server
set -euo pipefail
git clone -q /data/lint/engine engine
git -C engine checkout -q 40f9ab2c2841b49f641b7da552905c5a629cd283
python3 -m venv .venv && . .venv/bin/activate
pip -q --disable-pip-version-check install pyarrow==26.0.1 regex==2026.12.10 PyYAML==6.0.4 duckdb==2.0.1 lxml==6.2.1 polars==2.2.0
mkdir -p corpora ref
git init -q corpora/austria-law
git -C corpora/austria-law fetch -q --depth 1 https://github.com/lexifina/austria-law.git edc790b8f00d2a8bb5e1251dfef1533f28e2bb1b
git -C corpora/austria-law checkout -q FETCH_HEAD
echo '[{"code":"AT","name":"Austria","fam":"de","repo":"austria-law"}]' > rows.json
export LINT_CORPORA=$PWD/corpora LINT_INDEX=$PWD/index LINT_ROWS=$PWD/rows.json
export LAWLINT_INDEX=$PWD/index LAWLINT_RESULTS=$PWD/results LAWLINT_REF=$PWD/ref
(cd engine && python -m lawlint.adapters.build at && python -m lawlint.cli run at --workers 6) 2>&1 | grep -E '^at'
python3 -c 'import collections,json; print(collections.Counter(json.loads(l)["kind"] for l in open("results/at/faults.jsonl")).most_common())'
(cd engine && python -m lawlint.cli text hu 'Határidő: 2015. április 31., azt követően évente' | python3 -c 'import json,sys; r=json.loads(sys.stdin.readline()); print(r["kind"], "|", r["explanation"])')
(cd engine && python -m lawlint.cli text en 'The Minister shall publish the the list of bodies (other than companies.' | python3 -c 'import json,sys; [print(r["kind"], "|", r["explanation"]) for r in map(json.loads, sys.stdin)]')
```

`text LANG 'words'` lints one passage as a one-provision act: the quickest way to test a single provision you have read.

## Expected output

Part A:

```text
33020
33020 files, 2 flags
[('gaps', 2)]
gaps 81 '200 a 499 assalariats: 9 membres.\ne) A les empreses de més de 500 assalariats'
```

Both flags are the same scale: article 108 of Llei 31/2018 (9 members for 200 to 499 employees, 11 for more than 500, nothing for exactly 500) and article 10 of Llei 3/2026, which rewrote that article with the same bands. No other check fires on Andorra's laws: the module checks are narrow by design.

Part B:

```text
at austria-law: 7039 acts 92429 provs q={'ok': 91178, 'unread': 1103, 'ocr_suspect': 148} ...
at: pass 1 7039 acts ... (times vary)
at: held levels not analysed: 1158 documents, 1701 provisions {'other_docs': 1158}
at: 93 faults {'punctuation': 26, 'duplicateDesignation': 37, 'extraWord': 27, 'figureSlip': 3} citations 627014 ...
[('duplicateDesignation', 37), ('extraWord', 27), ('punctuation', 26), ('figureSlip', 3)]
figureSlip | '2015. április 31.': no such date
extraWord | 'the the': the word is printed twice
punctuation | a parenthesis is opened and never closed
```

Each line of `results/at/faults.jsonl` carries the kind, the exact words, the provision, the official link, the detector and its version ([fault contract](#the-fault-contract)). Counts are for the pinned commits of the engine and of austria-law; other commits give other counts.

## Scale it up

- Part A: point `scan_modules.py` at a whole repository, with `--lang` set to its language; each module lists the languages each check supports (`CHECKS` in the module).
- Part B: build and run any country: put its repository under `corpora/`, add its row to `rows.json` (`code`, `name`, `fam` = layout family, `repo`) and run `lawlint.adapters.build <cc>` then `lawlint.cli run <cc>`. `--only refs,numbering,punctuation,wording,figures,outdated` limits the detector groups; `--levels all` analyses every document level.
- The lint server runs the same engine over 209 countries, their regional and local law and treaties, into `/data/lint/results`, `/data/lint/sub/results`, `/data/lint/local/results`, `/data/lint/nat2/results` and `/data/lint/intl/results`; the [errors database](database.md) reads all of them.

## Limits

- **The engine is only partly in this repository.** Its checks are in [pipeline/checks/modules](../../pipeline/checks/modules) (`engine_*.py`), to be read; its index builder and language packs are not here, so the checks do not run on their own. Without the lint server you can run part A, check any finding by hand against the public repository and the official page ([error types](error-types.md)), and read its fault contract below.
- **A fresh run does not reproduce the confirmed count.** The count was built over many runs and engine versions, plus findings from trees, comparisons and reading ([database](database.md)). Detectors also need inputs a fresh run lacks: official status of each act (`index/<cc>/status.parquet`, joined from official registers: without it most dead references are not raised), and reference tables for renamed bodies and withdrawn currencies (`/data/lint/ref`, built from public sources but not shipped); an empty `ref/` folder, as above, turns those checks off. References to EU acts no longer in force come from a separate pass ([error types](error-types.md#the-boundary-of-international-and-national-law)).
- **Precision gates switch checks off.** Each kind is switched off for a language family when a read sample showed too many false alarms; English numbering and references, for example, are partly off. With these two causes, Malta, with 169 confirmed errors, gives 18 flags on a fresh run.
- **Known false alarms and their guards:** doubled words that are grammatical ("that that", "en en" before a gerund, Dutch "regels regels"), quotations and amending text that repeat words on purpose, parentheses split across pages, scanned text (recognition noise), flattened tables, numbering that restarts in a nested list, inserted items (`2a`, `bis`), references in titles or in text being amended, and a reference to a repealed act made by the act that repeals it. Guards for these are in `lawlint/detectors/qa_guards*.py` and the tests; a provision whose text quality is not `ok` is never linted.
- **Part A modules are narrow by design**: each check fires only for the languages listed and on a cheap gate pattern. `refs` and `cross` also need sibling data files (`refs_keys.json.gz`, `cross_pt.json.gz`) that are not part of this repository.
- A flag is a lead for a reader. It does not decide what the law says, and a clash with higher or international law stays a lead until a court or parliament decides.

### The fault contract

One JSON line per fault: `id` (first 16 hex of SHA-1 of kind, provision and words) · `family` (reference, numbering, wording, outdated) · `kind` · `basis` (mechanical or reading) · `citation` · `official_url` · `words` (exact quote) · `target_citation` · `explanation` · `evidence` · `detector` · `detector_version` · `as_of` · `corpus_commit` · `second_route` · `state` (candidate, published, withdrawn). Kinds: `danglingRef`, `refToInactive`, `wrongReference`, `failedAmendment`; `duplicateDesignation`, `designationGap`, `rangeGap`; `figureSlip`, `punctuation`, `extraWord`, `missingWord`, `languageMismatch`; `expired`, `staleName`.

## Where the code lives

- Standalone modules: [pipeline/checks/modules](../../pipeline/checks/modules) (`text.py`, `logic.py`, `refs.py`, `cross.py`; each has a `CHECKS` table and a `scan()` function) and the driver [tools/scan_modules.py](../../tools/scan_modules.py).
- Numbering, missed parts and dead cross-references, on trees and on legislation.gov.uk XML: [compiler/tools/treecheck](../../compiler/tools/treecheck/README.md).
- Numbering against a source listing, on trees: [compiler/tools/tluse/difflint.py](../../compiler/tools/tluse/difflint.py) ([trees](trees.md#check-numbering-in-a-real-tree-against-the-source-listing)).
- The engine, on the lint server: `/data/lint/engine` (`lawlint/adapters` index builder, `lawlint/detectors` checks, `lawlint/grammars` one pack per language, `tests`).
