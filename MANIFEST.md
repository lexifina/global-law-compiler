# Proofs and checks

Start with [the proof standard](formal/admission/STANDARD.md) and the [verification record](verification/proofs.md). A successful replay checks the encoded statement, not its relationship to any particular document.

## Where to look

A source can move to a different package to preserve its import names. Run each Lean package **separately**: names in different packages can overlap. Each package has its own Lean 4.35.0 pin, generated Lake configuration, explicit module roots and no dependency downloads. Use `lake build` from the package in a clean scratch copy. For the full replay use `python3 -IB tools/recheck_lean.py` at the overlay root; see verification for prerequisites.

| Directory beneath formal/lean/ | What it checks | Origin |
|---|---|---|
| prelude | Composition and reusable foundations | compose, macro, kit/formal |
| juris | Juris library, certificate checks, applications, repair and gate lemmas, audit | formal, formal-bulk, strong, proofs/{gate,register,repair} |
| lawspec | Specifications, bridges, migration, checks and bounds | formal/lawspec |
| standard | Standard proof library, coordinated and certified checks | proofs/standard |
| improved | Separate specification revision | proofs/improved/lean/lean-lawspec |
| agrees, bulk-replay, front, order-bounds, sharing-helpers, weekday | Separate interface, replay, ordering, sharing and calendar checks | matching lean-* directories in proofs/improved/lean |
| bands | Range and sharing proofs | lean-sharing-helpers/bands-v1 in the same area |
| span, rule-span | Span and rule-span libraries | lean-juris-span there |
| sign-tests, trace | Sign and trace checks | lean-sign-tests and lean-trace there |

Keep both `formal/lean/{lawspec,improved}/NOTICE` and their unchanged Apache-2.0 licenses. They identify the modified audit, revision and sources. Additional notices and license texts under lawspec preserve the original profile attributions. Paths in inherited notices describe the original layout, not an instruction to fetch data. The standard records separate Apache-2.0 review ideas.

| Directory | Live inputs | Use / replay |
|---|---|---|
| formal/z3/encodings, formal/z3/questions | kit/formal, formal | Solver helpers, kinds and question generation; use the question suites. |
| formal/z3/compose, formal/z3/strong | compose, strong | Composition, typed rules, solver and cross-checks; run the composition and typed suites. |
| formal/z3/improved, formal/z3/wave | proofs/improved/z3, formal-wave | Additional encodings and standalone SMT-LIB inputs; run the improved suites and the solver sweep. Z3 quality code is shared in [formal/admission/quality](formal/admission/quality), not duplicated. |
| pipeline/checks/modules, pipeline/checks/guards, pipeline/checks/scope.re | detect, total-climb | Logic, text, references, cross-document checks, filters and stop rules; run the module and prefix tests. |
| pipeline/checks/refs_evidence | detect/refs_evidence | Evidence verification and tests; requires separately held fixtures. |
| pipeline/checks/codeproof, pipeline/checks/spec, pipeline/checks/formal-bulk, pipeline/checks/kit | formal/codeproof, formal/lawspec, formal-bulk, kit | Source preparation, replay and validation programs; input batches and evidence are not present. |
| pipeline/ledger/detect, pipeline/ledger/incremental | detect, detect-incr/inc | Database builder (`build.py`), counting and incremental maintenance; require a separately staged store. |
| pipeline/ledger/coverage, pipeline/ledger/goal, pipeline/ledger/total | waves/coverage, goal-climb, total-climb | Coverage (`total.py`), goal scoring and total reconciliation; run the goal tests. |
| formal/admission/STANDARD.md, formal/admission/quality, formal/admission/national | proofs/STANDARD.md, proofs/standard | Shared standard, scoring, review and checks; run the quality suites. |
| formal/admission/gate, formal/admission/register, formal/admission/repair, formal/admission/lanes | proofs/{gate,register,repair,improved/lean} | Admission, proof register, repair and lane scripts; require original packets and review inputs. |

Use `tools/proof_tests.py` for the suites above, **not** general discovery. Many other programs are archival source, not installed entry points, and need inputs that are not in this repository.
