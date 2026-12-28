-- proof-id: pf-97b7b4630227
import WllLemmas.QuotaFloor
/-! The shared lemmas of `proofs/lean/lib/WllLemmas/QuotaFloor.lean`, restated; the proofs are there. -/
namespace QuotaFloorResults
open WllLemmas.QuotaFloor

theorem sum_bound (S T : Nat) : ∀ vs : List Nat, (∀ v ∈ vs, v * S < T) → vs.sum * S + vs.length ≤ vs.length * T := by
  first | exact WllLemmas.QuotaFloor.sum_bound | (apply WllLemmas.QuotaFloor.sum_bound <;> assumption)

/-- all lists below the quota with some vote cast ⇒ more lists than seats -/
theorem more_lists_than_seats (S : Nat) (vs : List Nat) (hT : 0 < vs.sum) (h : allBelow S vs) : S < vs.length := by
  first | exact WllLemmas.QuotaFloor.more_lists_than_seats | (apply WllLemmas.QuotaFloor.more_lists_than_seats <;> assumption)

theorem sum_rep (n c : Nat) : (List.replicate n c).sum = n * c := by
  first | exact WllLemmas.QuotaFloor.sum_rep | (apply WllLemmas.QuotaFloor.sum_rep <;> assumption)

/-- n equal lists of c > 0 votes are all below the quota iff n > S -/
theorem equal_allBelow_iff (S n c : Nat) (hn : 0 < n) (hc : 0 < c) : allBelow S (List.replicate n c) ↔ S < n := by
  first | exact WllLemmas.QuotaFloor.equal_allBelow_iff | (apply WllLemmas.QuotaFloor.equal_allBelow_iff <;> assumption)

/-- a floor-rounded quota (T / S) agrees with the exact comparison whenever S divides T -/
theorem floor_agrees_exact (S T v : Nat) (hS : 0 < S) (h : T % S = 0) : T / S ≤ v ↔ T ≤ v * S := by
  first | exact WllLemmas.QuotaFloor.floor_agrees_exact | (apply WllLemmas.QuotaFloor.floor_agrees_exact <;> assumption)

/-- exact: n lists with some vote cast can all be below the quota iff there are more lists than seats -/
theorem all_below_iff (S n : Nat) : (∃ vs : List Nat, vs.length = n ∧ 0 < vs.sum ∧ allBelow S vs) ↔ S < n := by
  first | exact WllLemmas.QuotaFloor.all_below_iff | (apply WllLemmas.QuotaFloor.all_below_iff <;> assumption)

end QuotaFloorResults

#print axioms QuotaFloorResults.sum_bound
#print axioms QuotaFloorResults.more_lists_than_seats
#print axioms QuotaFloorResults.sum_rep
#print axioms QuotaFloorResults.equal_allBelow_iff
#print axioms QuotaFloorResults.floor_agrees_exact
#print axioms QuotaFloorResults.all_below_iff
