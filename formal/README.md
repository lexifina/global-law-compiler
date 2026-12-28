# formal/: statements, proofs and solver questions

The formal work on the law: rules written as typed statements, proofs checked by Lean, questions put to the Z3 solver, and the standard that decides which results may be counted. Where each file came from, and how to replay it, is in [MANIFEST.md](../MANIFEST.md); what the last full replay found is in [verification/proofs.md](../verification/proofs.md).

| Folder | What is inside |
|---|---|
| [lean/](lean) | 16 Lean 4 packages (`prelude`, `juris`, `lawspec`, `standard`, `improved`, `bands`, `span`, `rule-span`, `trace` and others), each with its own `lakefile.toml` and `lean-toolchain` (Lean 4.35.0, no other dependencies). `lean/lawspec` and `lean/improved` keep their Apache-2.0 licences and NOTICE files. |
| [z3/](z3) | Solver encodings and question generators (`encodings`, `questions`), composition and the source-linked rule extractor (`compose`), typed rules (`strong`), further encodings (`improved`) and standalone SMT-LIB inputs (`wave`). |
| [admission/](admission) | The proof standard ([STANDARD.md](admission/STANDARD.md)) and what applies it: scoring and review (`quality`), the gate (`gate`), the proof register, repair and lane scripts (`register`, `repair`, `lanes`) and national checks (`national`). |

## How to run it

Lean 4.35.0 (`lean`, `lake`, `leanchecker` on `PATH`) and Z3 5.5 are enough, with its Python package for `proof_unknown.py` and `proof_callers.py`; nothing here reads a law text.

```bash
(cd formal/lean/prelude && lake build)                 # one package; build each package on its own
python3 -IB tools/recheck_lean.py                      # every package: build, leanchecker replay and audit of every module
python3 -IB tools/proof_answers.py "$(command -v z3)"  # every .smt2 here: stated answers, two seeds, one planted fault each
python3 -B tools/proof_unknown.py                      # an undecided solver answer must never count as yes or no
python3 -B tools/proof_callers.py                      # ten pinned solver programs: a planted fault each, 120 seconds each; also needs cvc5
(cd formal/z3/wave/wlform-intl && z3 -smt2 -T:30 B1.smt2)   # one standalone solver question
(cd formal/admission/quality && python3 -m unittest test_q test_q2 test_q3)   # the scoring rules of the standard
```

The audit in `tools/recheck_lean.py` fails on any axiom beyond the three below and, for every theorem, plants a one-place change in its statement that the kernel must refuse for the same proof. `tools/proof_answers.py` compares each solver answer with `tools/proof_answers_key.py`, which was recorded from Z3 and confirmed by cvc5 (`--cvc5`) for all files but four. For the general lemmas, `lean/juris/validation` and `lean/standard/Converse.lean` hold exact forms (`Exact`, `Tight`), counterexamples without a premise (`Needed`), met premises (`Inhabited`) and the threshold questions of `z3/wave` for all numbers (`Windows`, `Samples`). The three `OneWay` files there and in `lean/standard`, and `lean/lawspec/OneWayTheorems.lean`, give the converse of the other one-way results or an example in which it fails.

What a proof is about: [z3/wave/README.md](z3/wave/README.md) gives the provision, encoding and assumptions of each wave file. None of these files is by itself a finding about law.

One theorem says nothing: `anchor`, in the `Juris/Parts.lean` of `bands`, `juris`, `sign-tests`, `span` and `trace` and in `GeneralTheorems.lean` of `improved` and `lawspec`, states that the end of a chain has exactly one value, which is true of every function. The statement meant, that a constant at the start leaves exactly one assignment to all members, is `anchor_chain` in [proofs/lean/pipeline/threshold-or-boundary/Parts.lean](../proofs/lean/pipeline/threshold-or-boundary/Parts.lean). The `Hit` theorems in `lawspec/DomainTheorems.lean` say only that the premises of a lemma can be met together, sometimes by an empty list; for a lemma without premises they say nothing.

`tools/proof_tests.py` runs every selected Python suite and every `.smt2` file in an isolated copy; it needs a folder with the `z3` binary and the fixed fixtures named in it (see [verification/proofs.md](../verification/proofs.md)). A build or a solver answer checks the statement as encoded, not that the encoding says what the law says: a result counts only after admission under [admission/STANDARD.md](admission/STANDARD.md). Terms: [docs/GLOSSARY.md](../docs/GLOSSARY.md).

## Provenance

- **Every claim about the law.** A Lean theorem or Z3 check that makes a claim about a provision must carry a `glc-prov/1` record whose every place resolves: provision key, expression key, snapshot, byte span, quote hash and quote key, from a named key-store release. A file that makes no such claim is marked `glc-prov: method` and is never admitted as a finding about law. Check a file with `python3 -m compiler.provenance artefact FILE` (it needs the key store). The gates in [compiler/provenance/gate.py](../compiler/provenance/gate.py) only report until the back-fill passes; then they refuse.

## The proof standard

[admission/STANDARD.md](admission/STANDARD.md) in short:

- one question per immutable ID, and a typed statement with an exact, narrow claim;
- the hard checks: no overclaim (L001), not true by construction (L002), premises possible (L005), no premise that carries the answer (L006), consistent facts (L012), no unbound input used as a fact (L015), no extraneous hypothesis that yields the result (L016);
- a saved witness, a planted fault that is caught, and admission by someone other than the producer, after reviews from five angles (faithfulness, reuse, generality, robustness, scope);
- Lean: no `sorry`, no `native_decide` or other trusted evaluation, and no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. Z3: every check gives the answer it states, and `unknown`, a timeout or an error is a failure;
- excellent, and countable, only with Q ≥ 80 and no veto.

Quality is not confirmation: an error in the law is counted only through the confirmation routes ([pipeline/README.md](../pipeline/README.md)).
