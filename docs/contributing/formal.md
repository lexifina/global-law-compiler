# A formal library entry

A Lean lemma or theory, or a Z3 encoding, that other formal work can reuse across countries. Schema: [formal.schema.json](../../contributions/schema/formal.schema.json). Examples: [Lean](../../contributions/examples/formal-lean), [Z3](../../contributions/examples/formal-z3).

## Requirements

- **Lean:** compiles with the stated toolchain (`lean_toolchain`; Lean core only for now), with no `sorry`, `admit`, `native_decide` or other trusted evaluation, and no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. List the main theorems in `declarations`.
- **Z3:** SMT-LIB; every `check-sat` answers `sat` or `unsat` within 30 seconds, matching `expected`.
- **A plain statement** (`statement`) of what is proved and under which assumptions, and where it can be reused (`reuse`), with an example.
- **General, not trivial.** A lemma about bands, deadlines, references or list structure that holds for any country is what we want. A statement true by construction, or one that restates its premise, is refused.

## A defect in a specific law

If the entry claims a defect in a specific law (`claims_defect: true`), quote each provision with its official link in `provisions`. The claim goes to blind adjudication like any formal lead; a proof about an encoding does not by itself establish an error in the law ([formal methods](../guides/formal-methods.md)).
