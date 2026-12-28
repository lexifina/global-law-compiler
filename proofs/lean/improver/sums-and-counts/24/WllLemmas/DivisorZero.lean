-- proof-id: pf-260a8809b99a
import WllLemmas.DivisorZero
/-! The shared lemmas of `proofs/lean/lib/WllLemmas/DivisorZero.lean`, restated; the proofs are there. -/
namespace DivisorZeroResults
open WllLemmas.DivisorZero

theorem webster_zero {P Q n : Nat} (hP : 0 < P) (h : websterOk P Q 0 n) : n = 0 := by
  first | exact WllLemmas.DivisorZero.webster_zero | (apply WllLemmas.DivisorZero.webster_zero <;> assumption)

/-- One entry with c > 0 counted votes takes all S seats with divisor c / S. -/
theorem webster_full (c S : Nat) : websterOk c S c S := by
  first | exact WllLemmas.DivisorZero.webster_full | (apply WllLemmas.DivisorZero.webster_full <;> assumption)

/-- Exact: an entry rounds to zero under every divisor iff its count is zero. A single counted vote is the planted
fault: some divisor gives it a seat. -/
theorem always_zero_iff (c : Nat) : (∀ P Q n, 0 < P → websterOk P Q c n → n = 0) ↔ c = 0 := by
  first | exact WllLemmas.DivisorZero.always_zero_iff | (apply WllLemmas.DivisorZero.always_zero_iff <;> assumption)

/-- The divisor must be positive: with divisor 0 the inequalities hold for every n. -/
theorem zero_divisor_control (Q n : Nat) : websterOk 0 Q 0 n := by
  first | exact WllLemmas.DivisorZero.zero_divisor_control | (apply WllLemmas.DivisorZero.zero_divisor_control <;> assumption)

theorem webster_zero_zero (P Q : Nat) : websterOk P Q 0 0 := by
  first | exact WllLemmas.DivisorZero.webster_zero_zero | (apply WllLemmas.DivisorZero.webster_zero_zero <;> assumption)

theorem sum_snd_zero {α : Type} : ∀ (ps : List (α × Nat)), (∀ e ∈ ps, e.2 = 0) → (ps.map Prod.snd).sum = 0 := by
  first | exact WllLemmas.DivisorZero.sum_snd_zero | (apply WllLemmas.DivisorZero.sum_snd_zero <;> assumption)

end DivisorZeroResults

#print axioms DivisorZeroResults.webster_zero
#print axioms DivisorZeroResults.webster_full
#print axioms DivisorZeroResults.always_zero_iff
#print axioms DivisorZeroResults.zero_divisor_control
#print axioms DivisorZeroResults.webster_zero_zero
#print axioms DivisorZeroResults.sum_snd_zero
