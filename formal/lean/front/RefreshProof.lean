import Refresh
import FrontProof
namespace RuleSpan

private theorem first_change {α : Type} (xs : List α) (p drop : α → Bool) :
    (xs.find? p).any drop = true ↔
    xs.find? p ≠ (xs.filter fun x => !(drop x)).find? p := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    cases e : p x with
    | false => cases d : drop x <;> simpa [e,d] using ih
    | true =>
      cases d : drop x with
      | false => simp [e,d]
      | true =>
        have miss : (xs.filter fun y => !(drop y)).find? p ≠ some x := by
          intro found
          have kept := (List.mem_filter.mp (List.mem_of_find?_eq_some found)).2
          simp [d] at kept
        simp only [List.find?_cons, e, Option.any_some, d,
          List.filter_cons, Bool.not_true, Bool.false_eq_true, ite_false]
        exact iff_of_true trivial (Ne.symm miss)

/-- Exact at one vote, even for a patch which changes some other vote. -/
theorem needsRefresh_spec (xs : List Piece) (cuts : List Nat) (b cap v : Nat) :
    needsRefresh (frontier xs b cap) cuts b cap v = true ↔
    rejected xs (min v cap) b ≠ rejected (invalidate xs cuts) (min v cap) b := by
  unfold needsRefresh
  rw [front01 xs b cap v]
  unfold rejected invalidate
  rw [mask01 xs cuts origin]
  exact first_change _ _ _
end RuleSpan
#print axioms RuleSpan.needsRefresh_spec
