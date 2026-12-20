# 8. Linting a bill

[Guide index](../REPRODUCE.md) · Tested 17 December 2026: [transcript](../../verification/reproduce/bills-2026-12-17.txt) · The worked example and its own clean run: [examples/bill-lint](../../examples/bill-lint/README.md)

## What it does

A bill is linted before it becomes law, against the law of its country as held in the public law repository and as the bill would leave it. [tools/lint_bill.py](../../tools/lint_bill.py) writes a text report, an HTML report and a JSON list of findings, each with the provision, the words and the official link, and a severity: **error** (a fault the texts themselves show), **lead** (for a person to look at) or **note** (context).

| Layer | What it checks |
|---|---|
| Slips | The bill's own text: the [standalone modules](lint.md) that apply to its language, numbering of points, articles, paragraphs and letters, unbalanced quotation marks, penalty ranges whose lower bound is not below the upper, doubled words, the title of each act the bill names against the title we hold |
| Amendments | Each amendment instruction it understands: the unit it names exists on the date, the words it strikes or replaces are there, a new unit does not already exist, renumbering covers the units that follow; instructions it does not understand are listed as not read |
| References | Every provision the bill cites, resolved against the law as the bill would leave it, and references elsewhere in the law to units the bill renumbers or repeals and does not update |
| Other bills | Other pending bills that change the same provisions |
| Terms | Terms the amended act defines, redefined or replaced by their long form in the bill; terms other acts define and the amended act does not |
| Higher law | Leads only: EU acts the bill cites that are not in force or not held, directives the amended act transposes that share words with the changed provisions, constitutional court decisions on the changed provisions, a fixed commencement date already past |
| Courts | Decisions of the top courts held that cite the provisions the bill changes |

## What you need

- This repository (`GLC`), Python 3 (tested with 3.12.3) and Git; the linter uses the standard library only.
- The public [czechia-law](https://github.com/lexifina/czechia-law) repository at `ef2c0b671d4b6db4ddca2a675f48c511fb04c0e9` (10 December 2026), only the folders the linter reads: about 1.9 GB and a few minutes to fetch; each lint takes under a minute. With the top courts' decisions (step 4 of the example): 5.0 GB.

## Run it on a small public sample

Czech government bill, Chamber of Deputies print 376/0 (10th term, sent to members on 26 November 2026), amending the Criminal Code, the Code of Criminal Procedure and the Road Transport Act; official text https://www.psp.cz/sqw/text/orig2.sqw?idd=283392. First the bill as printed, then a **control**: the same bill with six slips planted by [control.py](../../examples/bill-lint/control.py).

```bash
set -euo pipefail
: "${GLC:?set GLC to your compiler checkout}"
pin=ef2c0b671d4b6db4ddca2a675f48c511fb04c0e9
git init -q czechia-law
git -C czechia-law fetch -q --depth 1 --filter=blob:none https://github.com/lexifina/czechia-law.git "$pin"
git -C czechia-law sparse-checkout set sb sbms eu local data/czechvoc navrhy/data navrhy/snemovna/2025
git -C czechia-law checkout -q FETCH_HEAD
python3 "$GLC/tools/lint_bill.py" --country cz --law czechia-law --bill czechia-law/navrhy/snemovna/2025/376 --date 2026-12-17 --without-courts --out out/376
python3 "$GLC/examples/bill-lint/control.py" czechia-law/navrhy/snemovna/2025/376/t037600.md control-376.md
python3 "$GLC/tools/lint_bill.py" --country cz --law czechia-law --bill control-376.md --date 2026-12-17 --without-courts --out out/control
ls out/376
sed -n 7,9p out/376/report.txt
```

## Expected output

```text
Sněmovní tisk 376/0: 17 of 17 instructions read; 0 errors, 16 leads, 0 notes; ... -> out/376
planted 6
Sněmovní tisk 376/0: 17 of 17 instructions read; 5 errors, 19 leads, 0 notes; ... -> out/control
findings.json
report.html
report.txt
Scope:         all (levels: constitution, acts, secondary, regional, local); international: yes; courts: no
Read:          17 of 17 amendment instructions understood; 14 of them match the text we hold; 4 articles
Findings:      0 errors, 16 leads, 0 notes
```

The bill as printed gives no errors and 16 leads. All six planted slips are found in the control; the example's README says which are errors and which are leads. Times vary. The saved reports of every run, with and without courts, are in [examples/bill-lint/output](../../examples/bill-lint/output).

## Scale it up

- Add the top courts' decisions: `git -C czechia-law sparse-checkout add caselaw/nejvyssi-soud caselaw/ustavni-soud caselaw/nss`, then run without `--without-courts` (step 4 of the example).
- Lint every pending bill of a parliamentary session in the same repository; `--scope constitution|legislation|all` chooses which levels the amendment, reference and term checks cover, and `--fast` skips the scans of the whole law.
- Other countries: `--country` with another code runs only the language checks of [pipeline/checks/modules](../../pipeline/checks/modules) on the bill's text, and says so.

## Limits

- **One country reads amendment instructions today (Czechia).** Instructions in forms the reader does not know are listed as not read, not checked.
- **Against the law as held.** A missing act, edition or commencement order in our record shows as a gap, not as a fault of the bill. A shallow clone has the latest texts only, so no history checks are made.
- **Higher law gives leads only:** a clash with the constitution or with international or EU law is a question for a court or parliament, never a counted error.
- **The control tests recall on six planted slips in one bill,** not on real drafting errors in general. Findings still go through [confirmation](confirm.md) before anything is counted.

## Where the code lives

[tools/lint_bill.py](../../tools/lint_bill.py), the worked example [examples/bill-lint](../../examples/bill-lint/README.md) (README, `control.py`, `RUN.txt`, `output/`), and the tests in [compiler/tests/repo_prov](../../compiler/tests/repo_prov) (`test_bill_memorandum.py`, `test_short_bill.py`); it reuses [pipeline/checks/modules](../../pipeline/checks/modules).
