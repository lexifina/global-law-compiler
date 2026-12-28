import Std
namespace WllLemmas
/-- An upper ratio bound with fixed rounding slack per block carries to totals
with slack proportional to block count. Used by fo1100l000. -/
theorem blockSlack {α : Type} (xs : List α) (a b : α → Nat) (factor slack : Nat)
    (h : ∀ x ∈ xs, a x ≤ factor * b x + slack) :
    (xs.map a).sum ≤ factor * (xs.map b).sum + slack * xs.length := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have hx := h x (by simp)
    have ht := ih (fun y hy => h y (by simp [hy]))
    simp only [List.map_cons, List.sum_cons, List.length_cons, Nat.mul_add, Nat.mul_one]
    omega
end WllLemmas
