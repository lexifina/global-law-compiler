# Contributing

## Errors, methods and libraries from outside the team

To send an error, a detection method, a formal library entry or a linting or macro entry, use the [issue forms](.github/ISSUE_TEMPLATE) or add one folder under `contributions/submissions/` by pull request. Formats, schemas and examples are in [docs/contributing](docs/contributing/README.md); what happens next is in [the pipeline](docs/contributing/pipeline.md). Contributions pass the same checks as our own work, count once and are credited.

The rest of this page is for changes to the compiler itself.

## How a change is made

1. Fetch, then branch from a fresh `main`: `git fetch origin && git switch -c <topic> origin/main`.
2. Commit on the branch. Keep one topic per branch.
3. Before merging, fetch again and rebase the branch on `origin/main`.
4. Merge into `main` with `git merge --no-ff <topic>` and push. Never force-push, never rewrite `main`, never delete someone else's branch.

Parser work under `compiler/frontends` and `compiler/tests` also follows [compiler/CONTRIBUTING.md](compiler/CONTRIBUTING.md) (one folder per family or pilot, shared files left alone).

## What must pass before a merge

- **Compiler tests:** `tools/run_tests.sh` exits 0. It runs `compiler/tests` one folder per pytest process (test modules share names across folders, so one `pytest compiler/tests` fails at collection); set `PY` to the Python that has the dependencies (default `/data/lint/venv/bin/python` where it exists, else `python3`); `pytest` from the top of the repository runs the same script. Without the lint engine or the `/data/` paths below, the tests that need them are reported as skipped with the reason, so a fresh clone exits 0 with passes and skips only. The front ends import the lint engine pinned in `compiler/frontends/LINT_ENGINE_PIN`: a clean `git archive` export of that one commit, made on first use in `~/.cache/glc/lint-engine/<commit>` (`GLC_LINT_ENGINE_CACHE`) from the engine repository (`GLC_LINT_ENGINE_REPO`, default `/data/lint/engine`; only its commits are read), never the engine's working tree. `GLC_LINT_ENGINE=<dir>` overrides the pin; `python3 compiler/frontends/lint_engine.py check` shows what is used. Move the pin in its own commit, with this suite green.
  The tests also use `pdftotext` (poppler-utils) and the packages in `tools/test_requirements.txt`.
- **Reproduction tests:** `python3 -m unittest discover -s tools -p test_reproduce.py` passes. They check that every page in [docs/reproduce](docs/reproduce) has the same parts and is listed in the index, that its relative links resolve, and that the small tools the pages use still behave as the pages say (the bundle replay helpers, the block extractor, the standalone modules on known slips, the counting rule). They do not run the pages' commands. When you change a command, a path or an expected output, change the page, re-run the command and confirm the output.
- **Lean:** every package under `formal/lean/` builds on its own with `lake build` (toolchain in its `lean-toolchain`), with no `sorry`, no `native_decide` or other trusted evaluation, and no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `python3 -IB tools/recheck_lean.py [package ...]` builds each package, refuses a build log reporting `sorry`, replays every module with `leanchecker` and audits every declaration of every module: no axiom beyond those three, and for each theorem the kernel must refuse its proof for a statement changed in one place.
- **Z3:** every `check-sat` of every SMT-LIB file answers `sat` or `unsat` within 30 seconds; `unknown`, a timeout, an error or a missing answer is a failure. `python3 tools/proof_tests.py PROGRAMS PACKAGES`, run from the top of the repository after `formal/lean/juris` is built, runs the selected Python suites and every `.smt2` file in an isolated copy; `PROGRAMS` holds the `z3` binary and the pinned fixtures, `PACKAGES` the Python imports ([verification/proofs.md](verification/proofs.md)). It counts answers against `check-sat` commands. `python3 -IB tools/proof_answers.py Z3_BINARY` compares every answer under `formal/z3` with the stated one in `tools/proof_answers_key.py`, under two random seeds, and checks that one planted fault per file changes the answers; a new `.smt2` file there needs a row in the key.
- **Provenance:** a Lean theorem, solver check or counted error that makes a claim about a provision carries a `glc-prov/1` record whose every place resolves (provision key, expression key, snapshot, byte span, quote hash and quote key of the provenance-fix specification; [docs/GLOSSARY.md](docs/GLOSSARY.md)); a file that makes no such claim is marked `glc-prov: method`. Check a file with `python3 -m compiler.provenance artefact FILE` (it needs the key store: `--store` or `PROV_STORE`). The gates in [compiler/provenance/gate.py](compiler/provenance/gate.py) are in report mode (they log what they would refuse) until the back-fill passes, then refuse.
- **Hygiene:** nothing added holds personal data or a credential, or copies law text into the repository.

## The proof standard

A proof or solver result counts only under [formal/admission/STANDARD.md](formal/admission/STANDARD.md): one question per immutable ID, a typed statement with an exact narrow claim, the hard checks (no overclaim, not true by construction, premises possible, no premise carrying the answer), a saved witness, a planted fault that is detected, and independent admission by someone other than its producer. It is excellent, and may be counted, only with a score of at least 80 and no failed gate. A model or a theorem about an encoding does not certify an error in the law.

## Law texts

The law texts stay in their source repositories (`github.com/lexifina/<country>-law` and the others the compiler reads). Do not copy law texts, corpora, generated trees, IR or build stores into this repository: point to the source repository at a pinned commit, and build trees mechanically from it (see [README](README.md), "What stays out of this repository").

## Questions and security

Use an issue for questions. Report a security problem privately as described in [SECURITY.md](SECURITY.md), never in an issue.
