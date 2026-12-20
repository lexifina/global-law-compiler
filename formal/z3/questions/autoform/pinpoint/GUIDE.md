# Section 12(c) has no such part?

**Evidence needed.** Final target inventory including annexes, amendments and other editions. Wave 3 (zero means record quality).

**Run.** From the project root: `nice -n12 env/bin/python -B autoform/pinpoint/translate.py < packet.jsonl`. Try `examples.jsonl` here as input; check against `worked.jsonl`. Use `test.py` instead for controls. Type tag: `pinpoint`. No personal or restricted text. No finding about legal validity. A ruling or a complete official inventory may change the answer.

**Selected text path.** Send outer `type` and `raw`. Inside `raw`: same `type`, `id`, `source`, `docs` (3 in order: each has `lang`, `ref`, `text`, `sha` = lowercase SHA-256 of UTF-8 text). Kenya cross-reference; proposed article heading; proposed body. Kind or final component only, assuming earlier steps. Not intent. Match the supported wording and units; see pin/README.md. Selection itself needs review.

For literal symptoms only there is also a two-parser `texts` path. See ROUTER.md for exact input order.

**Target.** `cited:key|available:key+`. A bar separates rows; a plus repeats whole groups; star repeats a row. Use one canonical unit across all readings. See GROUNDED.md for the types and the two input formats. The schema is a syntax envelope, not a substitute for running validation. There is no implicit scope check outside what is supplied.

**Workflow.** Collect both readings separately from the same source. Enter exact words and evidence, not guesses. The selected templates share framing; their second parse is not an independent legal opinion. Submit once without approval. Give only the card to a new reader, not the fields or a suggested answer. If approved independently, submit again with outer `approval` and that receipt as described in ROUTER.md. Invalid or insufficient evidence, disagreement or timeout means unknown. The packet below the lock, not mutable external state, is the question checked.

**Check.** finite closed inventory. set index then ordered scan. O(n log n) sorting. This is a conditional test of the stated symptom. An alert requests review. Even agreement does not verify the choice of question. Controls use manufactured inputs; do not report them as findings.
