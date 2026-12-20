# pipeline/: from flag to counted error

The code that finds possible errors in the law and turns them into counted errors: the checks that raise flags, and the ledger that joins them into findings, records how each was confirmed and keeps the one total. The steps are explained, with commands on public samples, in [lint](../docs/reproduce/lint.md), [confirmation](../docs/reproduce/confirm.md), [the errors database](../docs/reproduce/database.md) and [coverage](../docs/reproduce/coverage.md).

| Folder | What is inside |
|---|---|
| [checks/](checks) | The detector modules (`modules`: `text`, `logic`, `refs`, `cross` and their tests), guards and stop rules (`guards`) and the scope filter (`scope.re`), reference evidence verification (`refs_evidence`), and the programs that prepare and replay formal checks (`codeproof`, `spec`, `formal-bulk`, `kit`). |
| [ledger/](ledger) | The findings ledger: the builder that joins flags, readings, official checks and withdrawals into findings (`detect/build.py`), the one total and coverage (`coverage/total.py`, `coverage/cover.py`), goal scoring (`goal`) and total reconciliation (`total`). |

The checks of the mechanical engine are in `checks/modules/engine_*.py`, to be read; the rest of the engine and the errors database are not in this repository.

## How to run it

Python 3. The four modules need only the standard library; `calendar_test.py` and `logic_work/tests.py` also need `pyarrow`:

```bash
python3 -I tools/scan_modules.py --lang ca andorra-law/lleis/2018-031 > flags.jsonl   # flags for the text files of a law folder
(cd pipeline/checks/modules/text_work && python3 test_text.py && python3 calendar_test.py)
(cd pipeline/checks/modules/logic_work && python3 tests.py)
(cd pipeline/ledger/goal && python3 links_test.py && python3 test_once.py)
```

`refs` and `cross` need data files that are not in this repository; the ledger builder and the total need the staged store, which is not in this repository. A flag is a candidate for a reader, never an error: the confirmation routes that make it a counted error are in [docs/GLOSSARY.md](../docs/GLOSSARY.md).

## Provenance

- **Every counted error.** A counted error must carry a `glc-prov/1` record with exactly one witness place: provision key, expression key, snapshot, byte span, quote hash and quote key. The gates in [compiler/provenance/gate.py](../compiler/provenance/gate.py) only report until the back-fill passes; then they refuse. Ledger keys and file paths are aliases, never identity. No law text is copied here: findings point into the source repositories.

## The standard

An error is counted only through one of the six confirmation routes in [docs/GLOSSARY.md](../docs/GLOSSARY.md): two blind readers, the official page, a certified kind, an official register with the words held, adjudication, or certification by proof. A counted error that fails a re-check is withdrawn with a reason. Clashes with higher law remain leads. A solver or proof result used by a check counts only under [formal/admission/STANDARD.md](../formal/admission/STANDARD.md), and a theorem about an encoding does not by itself certify an error in the law.
