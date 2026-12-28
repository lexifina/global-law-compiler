-- proof-id: pf-9bec74e0c125
import WllLemmas.PooledGate
/-! The shared lemmas of `proofs/lean/lib/WllLemmas/PooledGate.lean`, restated; the proofs are there. -/
namespace PooledGateResults
open WllLemmas.PooledGate
open WllLemmas.ShareGate

theorem fails_iff_le (num den V v : Nat) (hden : 0 < den) (hpos : 0 < num * V) :
    ¬ passes num den V v ↔ v ≤ (num * V - 1) / den := by
  first | exact WllLemmas.PooledGate.fails_iff_le | (apply WllLemmas.PooledGate.fails_iff_le <;> assumption)

theorem sum_le_of_le (m : Nat) : ∀ vs : List Nat, (∀ v ∈ vs, v ≤ m) → vs.sum ≤ vs.length * m := by
  first | exact WllLemmas.PooledGate.sum_le_of_le | (apply WllLemmas.PooledGate.sum_le_of_le <;> assumption)

theorem fill (m : Nat) : ∀ n L : Nat, L ≤ n * m →
    ∃ vs : List Nat, vs.length = n ∧ vs.sum = L ∧ ∀ v ∈ vs, v ≤ m := by
  first | exact WllLemmas.PooledGate.fill | (apply WllLemmas.PooledGate.fill <;> assumption)

theorem pooled_iff (num den n L B : Nat) (hden : 0 < den) (hpos : 0 < num * (L + B)) :
    (∃ vs : List Nat, vs.length = n ∧ vs.sum = L ∧ ∀ v ∈ vs, ¬ passes num den (L + B) v)
      ↔ L ≤ n * ((num * (L + B) - 1) / den) := by
  first | exact WllLemmas.PooledGate.pooled_iff | (apply WllLemmas.PooledGate.pooled_iff <;> assumption)

end PooledGateResults

#print axioms PooledGateResults.fails_iff_le
#print axioms PooledGateResults.sum_le_of_le
#print axioms PooledGateResults.fill
#print axioms PooledGateResults.pooled_iff
