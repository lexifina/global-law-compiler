/-!
WllLemmas.DivisorZero (IMPROVER #24, 19 Dec 2026). Divisor methods with standard rounding (Sainte-Laguë /
Webster, a fraction of exactly one half rounded either way): a list entry with zero counted votes always
rounds to zero seats, whatever the divisor, so if every eligible entry has zero counted votes no positive
number of seats can be used up. Divisor D = P / Q with P, Q > 0; `websterOk P Q c n` says c / D rounds to n.
-/
namespace WllLemmas.DivisorZero

/-- c / (P / Q) lies in [n - 1/2, n + 1/2]: 2nP ≤ 2cQ + P and 2cQ ≤ (2n+1)P. -/
def websterOk (P Q c n : Nat) : Prop := 2 * n * P ≤ 2 * c * Q + P ∧ 2 * c * Q ≤ (2 * n + 1) * P

theorem webster_zero {P Q n : Nat} (hP : 0 < P) (h : websterOk P Q 0 n) : n = 0 := by
  have h1 : (2 * n) * P ≤ 1 * P := by
    have := h.1
    simp only [Nat.mul_zero, Nat.zero_mul, Nat.zero_add, Nat.one_mul] at this ⊢
    exact this
  have h2 := Nat.le_of_mul_le_mul_right h1 hP
  omega

/-- One entry with c > 0 counted votes takes all S seats with divisor c / S. -/
theorem webster_full (c S : Nat) : websterOk c S c S := by
  unfold websterOk
  constructor
  · have : 2 * S * c = 2 * c * S := by rw [Nat.mul_assoc, Nat.mul_comm S c, ← Nat.mul_assoc]
    omega
  · have : 2 * c * S = 2 * S * c := by rw [Nat.mul_assoc, Nat.mul_comm c S, ← Nat.mul_assoc]
    rw [Nat.add_mul, Nat.one_mul]
    omega

/-- Exact: an entry rounds to zero under every divisor iff its count is zero. A single counted vote is the planted
fault: some divisor gives it a seat. -/
theorem always_zero_iff (c : Nat) : (∀ P Q n, 0 < P → websterOk P Q c n → n = 0) ↔ c = 0 := by
  constructor
  · intro h
    apply Classical.byContradiction
    intro hc
    exact absurd (h c 1 1 (Nat.pos_of_ne_zero hc) (webster_full c 1)) (by decide)
  · rintro rfl P Q n hP h
    exact webster_zero hP h

/-- The divisor must be positive: with divisor 0 the inequalities hold for every n. -/
theorem zero_divisor_control (Q n : Nat) : websterOk 0 Q 0 n := by unfold websterOk; simp

theorem webster_zero_zero (P Q : Nat) : websterOk P Q 0 0 := by
  unfold websterOk; simp

theorem sum_snd_zero {α : Type} : ∀ (ps : List (α × Nat)), (∀ e ∈ ps, e.2 = 0) → (ps.map Prod.snd).sum = 0
  | [], _ => rfl
  | e :: rest, h => by
    simp only [List.map_cons, List.sum_cons]
    rw [h e (List.mem_cons_self ..), sum_snd_zero rest (fun x hx => h x (List.mem_cons_of_mem _ hx))]

end WllLemmas.DivisorZero
