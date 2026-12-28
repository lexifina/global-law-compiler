import Std
namespace WllLemmas
/-- If every rival's kth award costs at least k times the excluded first
score, and score is capped per vote, total awards obey a mass bound. Used
by fo0530l04. Rivals are listed once with their multiplicities. -/
theorem rankMass {α : Type} (xs : List α) (votes seats : α → Nat) (price cap : Nat)
    (h : ∀ i ∈ xs, seats i * price ≤ votes i * cap) :
    (xs.map seats).sum * price ≤ (xs.map votes).sum * cap := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    simp only [List.map_cons, List.sum_cons, Nat.add_mul]
    exact Nat.add_le_add (h a (by simp)) (ih (fun i hi => h i (by simp [hi])))
end WllLemmas
