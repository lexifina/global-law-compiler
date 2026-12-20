# How the compiler finds, checks and counts errors

The compiler turns the law we hold into syntax trees, runs checks over them, states some questions formally in Lean and Z3, and counts the errors that survive independent review. These guides explain each step and how we measure the results.

- [From a flag to a counted error](error-pipeline.md) — what readers see, how disagreements are settled and what counts once.
- [Formal methods](formal-methods.md) — what Lean proves, what Z3 tests and how to challenge the translation.
- [Law trees](law-trees.md) — how to trace a result to the right words in the right version.
- [Contributing](../contributing/README.md) — how to send us an error, a detection method or a library entry, and [what happens next](../contributing/pipeline.md).
- [Accuracy](accuracy.md) — what random rechecks tell us and what remains unknown about missed errors.

Related parts of this repository: the [pipeline](../../pipeline/README.md) (checks and the errors ledger), the [formal work](../../formal/README.md) and its [admission standard](../../formal/admission/STANDARD.md), the [verification record](../../verification/proofs.md), the [glossary](../GLOSSARY.md) and the [reproduction guide](../REPRODUCE.md).
