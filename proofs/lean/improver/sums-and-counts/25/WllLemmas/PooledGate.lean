-- proof-id: pf-9bec74e0c125
import WllLemmas.ShareGate
/-!
WllLemmas.PooledGate (IMPROVER #25, 19 Dec 2026). A share gate whose base also counts a pool that no
recipient can take (blank ballots counted among valid votes, votes for others outside the gate's list).
* `fails_iff_le`   : v is below num/den of V (exactly) iff v ≤ (num*V - 1)/den   (num*V > 0).
* `sum_le_of_le`   : every entry ≤ m ⇒ sum ≤ length * m.
* `fill`           : L ≤ n*m ⇒ some n entries, each ≤ m, sum to L (greedy).
* `pooled_iff`     : n recipients sharing L votes, with B more votes in the base L+B, can all fall below
                     num/den iff L ≤ n * ((num*(L+B) - 1)/den).  B = 0 is ShareGate.allFail_reachable_iff's
                     regime; n = 1 is the pool-only route (one recipient below the gate because of the pool).
Pair with ShareGate.Award / no_award / award_of_pass. Core Lean 4.35.0, no Mathlib.
-/
namespace WllLemmas.PooledGate
open WllLemmas.ShareGate

theorem fails_iff_le (num den V v : Nat) (hden : 0 < den) (hpos : 0 < num * V) :
    ¬ passes num den V v ↔ v ≤ (num * V - 1) / den := by
  rw [Nat.le_div_iff_mul_le hden]
  unfold passes
  omega

theorem sum_le_of_le (m : Nat) : ∀ vs : List Nat, (∀ v ∈ vs, v ≤ m) → vs.sum ≤ vs.length * m
  | [], _ => by simp
  | a :: l, h => by
    have ha := h a (by simp)
    have ih := sum_le_of_le m l (fun v hv => h v (by simp [hv]))
    simp only [List.sum_cons, List.length_cons, Nat.succ_mul]
    omega

theorem fill (m : Nat) : ∀ n L : Nat, L ≤ n * m →
    ∃ vs : List Nat, vs.length = n ∧ vs.sum = L ∧ ∀ v ∈ vs, v ≤ m
  | 0, L, h => ⟨[], rfl, by simp only [Nat.zero_mul] at h; simp only [List.sum_nil]; omega, by simp⟩
  | n + 1, L, h => by
    by_cases hL : L ≤ m
    · obtain ⟨vs, hl, hs, hm⟩ := fill m n 0 (Nat.zero_le _)
      refine ⟨L :: vs, by simp [hl], by simp only [List.sum_cons, hs]; omega, ?_⟩
      intro v hv
      rcases List.mem_cons.1 hv with rfl | hv'
      · exact hL
      · exact hm v hv'
    · obtain ⟨vs, hl, hs, hm⟩ := fill m n (L - m) (by rw [Nat.succ_mul] at h; omega)
      refine ⟨m :: vs, by simp [hl], by simp only [List.sum_cons, hs]; omega, ?_⟩
      intro v hv
      rcases List.mem_cons.1 hv with rfl | hv'
      · exact Nat.le_refl _
      · exact hm v hv'

theorem pooled_iff (num den n L B : Nat) (hden : 0 < den) (hpos : 0 < num * (L + B)) :
    (∃ vs : List Nat, vs.length = n ∧ vs.sum = L ∧ ∀ v ∈ vs, ¬ passes num den (L + B) v)
      ↔ L ≤ n * ((num * (L + B) - 1) / den) := by
  constructor
  · rintro ⟨vs, hl, hs, h⟩
    have hb := sum_le_of_le _ vs (fun v hv => (fails_iff_le num den _ v hden hpos).1 (h v hv))
    rw [hl, hs] at hb
    exact hb
  · intro h
    obtain ⟨vs, hl, hs, hm⟩ := fill _ n L h
    exact ⟨vs, hl, hs, fun v hv => (fails_iff_le num den _ v hden hpos).2 (hm v hv)⟩

end WllLemmas.PooledGate
#print axioms WllLemmas.PooledGate.pooled_iff
