namespace WllLemmas.NoRecipient
/-- fo0530l01. On any poll whose largest support fails a share floor,
no nonempty award sequence can consist solely of qualifying recipients. -/
theorem impossible {α : Type} (support : α → Nat) (valid scale floor bound : Nat)
    (cap : ∀ a, support a ≤ bound) (low : scale * bound < floor * valid)
    (awards : List α) (must : 0 < awards.length)
    (gate : ∀ a ∈ awards, floor * valid ≤ scale * support a) : False := by
  cases awards with
  | nil => simp at must
  | cons a as =>
    exact (Nat.not_le_of_gt low) (Nat.le_trans (gate a (by simp))
      (Nat.mul_le_mul_left scale (cap a)))
end WllLemmas.NoRecipient
#print axioms WllLemmas.NoRecipient.impossible
