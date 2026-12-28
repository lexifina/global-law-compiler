namespace Reach
/-- Two classifications with a common automatic route and a gated ceiling
    differ exactly inside the added band when that route fails. rd029. -/
theorem band (auto gate : Prop) (income low high : Nat) (h : low ≤ high) :
    (¬ ((auto ∨ gate ∧ income ≤ low) ↔ (auto ∨ gate ∧ income ≤ high))) ↔
    ¬ auto ∧ gate ∧ low < income ∧ income ≤ high := by
  by_cases a : auto
  · simp [a]
  by_cases g : gate
  · simp only [a, g, false_or, true_and, not_false_eq_true]
    omega
  · simp [g]
end Reach
