import WllLemmas.QuotaFloor

/-! Non-strict share gate ("not more than num/den" excludes): `weakFail_reachable_iff`: some poll of n ≥ 1 recipients leaves
every one at or below num/den iff den ≤ num * n (5 per cent needs 20). Core Lean 4.35.0. -/

open WllLemmas.QuotaFloor

namespace WllLemmas.WeakGate

theorem weak_sum (c T : Nat) : ∀ vs : List Nat, (∀ v ∈ vs, c * v ≤ T) → c * vs.sum ≤ vs.length * T
  | [], _ => by simp
  | v :: vs, h => by
      have h1 := h v (List.mem_cons_self ..)
      have h2 := weak_sum c T vs (fun w hw => h w (List.mem_cons_of_mem _ hw))
      simp only [List.sum_cons, List.length_cons, Nat.mul_add, Nat.add_mul, Nat.one_mul]
      omega

/-- Some poll of n ≥ 1 recipients leaves every one at or below num/den iff den ≤ num * n. -/
theorem weakFail_reachable_iff (num den n : Nat) (hn : 0 < n) :
    (∃ vs : List Nat, vs.length = n ∧ 0 < vs.sum ∧ ∀ v ∈ vs, den * v ≤ num * vs.sum) ↔ den ≤ num * n := by
  constructor
  · rintro ⟨vs, hl, hT, h⟩
    have hb := weak_sum den (num * vs.sum) vs h
    rw [hl, Nat.mul_left_comm n num vs.sum, ← Nat.mul_assoc] at hb
    refine Nat.le_of_not_lt fun hlt => ?_
    have hc : (num * n + 1) * vs.sum ≤ den * vs.sum := Nat.mul_le_mul_right _ hlt
    rw [Nat.add_mul, Nat.one_mul] at hc
    omega
  · intro h
    refine ⟨List.replicate n 1, by simp, ?_, ?_⟩
    · rw [sum_rep]; omega
    · intro v hv
      rw [List.eq_of_mem_replicate hv, sum_rep, Nat.mul_one, Nat.mul_one]
      exact h

end WllLemmas.WeakGate

#print axioms WllLemmas.WeakGate.weakFail_reachable_iff
