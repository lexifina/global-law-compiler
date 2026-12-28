-- proof-id: pf-57e5ab5edfbe
import WllLemmas.BarSum
/-! The shared lemmas of `proofs/lean/lib/WllLemmas/BarSum.lean`, restated; the proofs are there. -/
namespace BarSumResults
open WllLemmas.BarSum
theorem sum_bound (T : Nat) : ∀ xs : List (Nat × Nat), (∀ p ∈ xs, fails T p) →
    100 * votes xs + xs.length ≤ bars xs * T := by
  first | exact WllLemmas.BarSum.sum_bound | (apply WllLemmas.BarSum.sum_bound <;> assumption)

theorem all_fail_bars (xs : List (Nat × Nat)) (pos : 0 < votes xs)
    (h : ∀ p ∈ xs, fails (votes xs) p) : 100 < bars xs := by
  first | exact WllLemmas.BarSum.all_fail_bars | (apply WllLemmas.BarSum.all_fail_bars <;> assumption)

theorem witness_votes : ∀ bs : List Nat, votes (bs.map fun b => (b, b)) = bs.sum := by
  first | exact WllLemmas.BarSum.witness_votes | (apply WllLemmas.BarSum.witness_votes <;> assumption)

theorem witness_bars : ∀ bs : List Nat, bars (bs.map fun b => (b, b)) = bs.sum := by
  first | exact WllLemmas.BarSum.witness_bars | (apply WllLemmas.BarSum.witness_bars <;> assumption)

theorem exists_all_fail_iff (bs : List Nat) (hpos : ∀ b ∈ bs, 0 < b) :
    (∃ xs : List (Nat × Nat), xs.map Prod.snd = bs ∧ 0 < votes xs ∧
      ∀ p ∈ xs, fails (votes xs) p) ↔ 100 < bs.sum := by
  first | exact WllLemmas.BarSum.exists_all_fail_iff | (apply WllLemmas.BarSum.exists_all_fail_iff <;> assumption)

end BarSumResults

#print axioms BarSumResults.sum_bound
#print axioms BarSumResults.all_fail_bars
#print axioms BarSumResults.witness_votes
#print axioms BarSumResults.witness_bars
#print axioms BarSumResults.exists_all_fail_iff
