import Std
namespace WllLemmas.CapacitySum
/-- Reachable totals from one nonnegative integer satisfying p per cell.
Used by lns-fo0530l00-190540. -/
inductive Reach {α : Type} (p : α → Nat → Prop) : List α → Nat → Prop where
  | nil : Reach p [] 0
  | cons {d ds x y} : p d x → Reach p ds y → Reach p (d :: ds) (x+y)

/-- Every total up to the sum of independent integer caps and no other total
is attainable, for any number of cells. Used by lns-fo0530l00-190540. -/
theorem exactTotal {α : Type} {p : α → Nat → Prop} (cap : α → Nat)
    (bounds : ∀ d x, p d x ↔ x ≤ cap d) (ds : List α) (n : Nat) :
    Reach p ds n ↔ n ≤ (ds.map cap).sum := by
  induction ds generalizing n with
  | nil =>
    constructor
    · intro h; cases h; simp
    · intro h; simp at h; subst n; exact .nil
  | cons d ds ih =>
    simp only [List.map_cons, List.sum_cons]
    constructor
    · intro h
      cases h with
      | cons hx hy => exact Nat.add_le_add ((bounds _ _).mp hx) ((ih _).mp hy)
    · intro h
      have hx := (bounds d (min n (cap d))).mpr (Nat.min_le_right _ _)
      have hy := (ih (n - min n (cap d))).mpr (by omega)
      simpa only [Nat.add_sub_of_le (Nat.min_le_left n (cap d))] using Reach.cons hx hy
end WllLemmas.CapacitySum
