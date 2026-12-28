/-
WllLemmas.QuotaFloor (IMPROVER #11, 19 Dec 2026). A floor "not lower than the quota T/S" on seat allocation,
compared exactly (v*S < T, no rounding). If every list is below the quota, there are more lists than seats
(pigeonhole over the vote sum); n equal lists are all below iff n > S. Core Lean 4.35.0, no Mathlib.
-/
namespace WllLemmas.QuotaFloor

/-- every list's votes below the quota (sum of votes / S), exactly -/
def allBelow (S : Nat) (vs : List Nat) : Prop := ∀ v ∈ vs, v * S < vs.sum

theorem sum_bound (S T : Nat) : ∀ vs : List Nat, (∀ v ∈ vs, v * S < T) → vs.sum * S + vs.length ≤ vs.length * T
  | [], _ => by simp
  | a :: l, h => by
    have ha : a * S < T := h a (by simp)
    have ih := sum_bound S T l (fun v hv => h v (by simp [hv]))
    simp only [List.sum_cons, List.length_cons, Nat.add_mul, Nat.succ_mul]
    omega

/-- all lists below the quota with some vote cast ⇒ more lists than seats -/
theorem more_lists_than_seats (S : Nat) (vs : List Nat) (hT : 0 < vs.sum) (h : allBelow S vs) : S < vs.length := by
  have hb := sum_bound S vs.sum vs h
  have hlen : 0 < vs.length := by
    cases vs with
    | nil => simp at hT
    | cons a l => simp
  have hc : vs.sum * S = S * vs.sum := Nat.mul_comm _ _
  by_cases hn : S < vs.length
  · exact hn
  · have : vs.length * vs.sum ≤ S * vs.sum := Nat.mul_le_mul_right _ (by omega)
    omega

theorem sum_rep (n c : Nat) : (List.replicate n c).sum = n * c := by
  induction n with
  | zero => simp
  | succ k ih => rw [List.replicate_succ, List.sum_cons, ih, Nat.succ_mul, Nat.add_comm]

/-- n equal lists of c > 0 votes are all below the quota iff n > S -/
theorem equal_allBelow_iff (S n c : Nat) (hn : 0 < n) (hc : 0 < c) : allBelow S (List.replicate n c) ↔ S < n := by
  unfold allBelow
  rw [sum_rep]
  constructor
  · intro h
    have h1 : c * S < n * c := h c (List.mem_replicate.2 ⟨by omega, rfl⟩)
    rw [Nat.mul_comm n c] at h1
    exact Nat.lt_of_mul_lt_mul_left h1
  · intro h v hv
    rw [(List.mem_replicate.1 hv).2, Nat.mul_comm n c]
    exact Nat.mul_lt_mul_of_pos_left h hc

/-- a floor-rounded quota (T / S) agrees with the exact comparison whenever S divides T -/
theorem floor_exact (S T v : Nat) (h : T % S = 0) : T / S ≤ v ↔ T ≤ v * S := by
  rcases Nat.eq_zero_or_pos S with rfl | hS
  · simp at h; simp [h]
  have hT : T = S * (T / S) := (Nat.mul_div_cancel' (Nat.dvd_of_mod_eq_zero h)).symm
  constructor
  · intro hl
    have : S * (T / S) ≤ S * v := Nat.mul_le_mul_left S hl
    rw [Nat.mul_comm S v] at this; omega
  · intro hl
    rw [hT, Nat.mul_comm v S] at hl
    exact Nat.le_of_mul_le_mul_left hl hS

theorem floor_agrees_exact (S T v : Nat) (_hS : 0 < S) (h : T % S = 0) : T / S ≤ v ↔ T ≤ v * S := floor_exact S T v h

/-- exact: n lists with some vote cast can all be below the quota iff there are more lists than seats -/
theorem all_below_iff (S n : Nat) : (∃ vs : List Nat, vs.length = n ∧ 0 < vs.sum ∧ allBelow S vs) ↔ S < n := by
  constructor
  · rintro ⟨vs, rfl, hT, h⟩
    exact more_lists_than_seats S vs hT h
  · intro h
    exact ⟨List.replicate n 1, by simp, by rw [sum_rep]; omega, (equal_allBelow_iff S n 1 (by omega) (by decide)).2 h⟩

#print axioms all_below_iff
#print axioms more_lists_than_seats
#print axioms equal_allBelow_iff
#print axioms floor_agrees_exact
end WllLemmas.QuotaFloor
