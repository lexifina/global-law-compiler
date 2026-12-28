import WllLemmas.CapacitySum
namespace WllLemmas.CapacitySum
/-- An exact uniform allotment has one possible total, for arbitrary recipients.
Used by lns-fo0800e02-190820. -/
theorem fixedMass {α : Type} (width : Nat) (xs : List α) (n : Nat) :
    Reach (fun _ k => k = width) xs n ↔ n = xs.length * width := by
  induction xs generalizing n with
  | nil =>
    constructor
    · intro h; cases h; simp
    · intro h; simp at h; subst n; exact .nil
  | cons a xs ih =>
    simp only [List.length_cons, Nat.succ_mul]
    constructor
    · intro h
      cases h with
      | cons hx hy => rw [hx, (ih _).mp hy, Nat.add_comm]
    · intro h
      rw [h, Nat.add_comm]
      exact .cons rfl ((ih _).mpr rfl)
end WllLemmas.CapacitySum
#print axioms WllLemmas.CapacitySum.fixedMass
