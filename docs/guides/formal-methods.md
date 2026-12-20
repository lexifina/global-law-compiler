# Formal methods

Lean checks a proof of a statement. Z3 checks whether a set of constraints has a solution. Neither checks that the statement says what the law says. That is the central question in reviewing a formal lead.

The requirements below are from the **18 December 2026 draft standard**. They are not a claim that every earlier entry in the [verification record](../../verification/proofs.md) passed this process. The admission rules themselves are in the [proof standard](../../formal/admission/STANDARD.md).

In this repository, the Lean packages are under [formal/lean](../../formal/lean/) and the solver encodings and questions under [formal/z3](../../formal/z3/). A rule pairs a typed norm, such as a duty or prohibition, with the subdivision it quotes. A proof that an index lacks an entry can be valid even when the index is incomplete.

## Before looking for a conflict

1. **Register the question.** State the population, dates, conditions and proposed test in plain English. Freeze and hash that record. Changing the question or the premises after seeing the answer requires a new test.
2. **Try to resolve the issue by interpretation first.** Test every applicable rule, not just the most obvious one. Check ordinary grammar, separate numbering sequences, insertions and repeals. Check scope, effective dates, delegated powers, exceptions and superior rules. Follow savings clauses, transitions and redirected references. Test whether a more specific or later rule governs. Check subsequent amendments and controlling judgments. Rule out extraction and transcription errors.
3. **Account for the text.** Link each premise to a [stable key](law-trees.md), the exact quoted bytes and the official source. Map the entire passage to the encoding so that omitted qualifications are visible. Obtain independent literal and preferred readings without disclosing the proposed result.

## Test the strictest and loosest readings

Suppose a fictional rule says, “Make every filing public.” Another says, “Do not make sealed filings public.” First establish that a sealed filing is possible and that both rules apply to the same filing, person and time.

Under a strict reading, publication is both required and forbidden. Under a looser reading, the second rule creates an exception to the first. Keeping the sealed filing private then satisfies both. The strict result alone does **not** establish an unavoidable conflict. If the exception governs, the apparent conflict is resolved.

This shortcut works only when the permitted actions under each narrower reading are a subset of those under the broader reading:

- If even the loosest defensible reading leaves no common action, tightening it cannot restore one.
- If the strictest allows a common action, that action works throughout the range for this case.
- Otherwise the result depends on interpretation. Test readings that cannot be ordered separately.

## Check the execution

Compare the final claim with the registered one. Reject added premises, narrower definitions and changes to the population. Record the versions, last successful run and limitations. Under the draft, a failed file suspends counting for its family until it passes again.

**Lean.** Compile the frozen sources in a clean build with pinned versions. Require a pass in the latest hourly run, with a time limit per file. Check the proof again with a second kernel. Reject `sorry`, `admit`, `sorryAx` and `native_decide`. Inspect `#print axioms`: only `propext`, `Classical.choice` and `Quot.sound` are allowed. The [Lean packages](../../formal/lean/) supply reusable definitions for the statements.

**Z3.** First show that the background conditions alone are satisfiable. Otherwise an impossible premise could make any proposed conflict appear genuine. Replay the frozen query with a pinned version and time limit. Check the result and any returned model against the constraints. Require agreement from a second solver. A timeout or `unknown` is not `unsat`.

**Mutation test.** Change a decisive premise. The proof must fail or the witness must change as expected. Check that the test catches a planted fault and passes its clean counterpart. Where the source prints an answer, compare it with the computed answer. Do not supply the answer as a premise.

## Reuse and review

A modular proof isolates a shared fact in a lemma. Other proofs can cite it instead of repeating the argument. Memoisation saves checked results for identical inputs and scope. A change to a premise, version or dependency invalidates the affected results.

Independent review checks the statement against the text, the proof, the source trail, novelty and legal consequence. A routine date calculation, a threshold comparison or a proof that a section exists is not itself an error. A surviving lead still goes through [blind reading, independent adjudication and the official-page check](error-pipeline.md). A proof of an already counted fault adds no second count.
