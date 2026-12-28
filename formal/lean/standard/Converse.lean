import Cut
import Daily
import Flow
import Vote
import Close
import Weight
import Rank
import Examples
import Floor
import Roster

/-! Converses and met premises for the general theorems of this package. Nothing here is about a law. glc-prov: method -/

namespace Runoff

/-- `check` and `lift_pair` together: the pairs a table of moves can produce are exactly the viable ones. -/
theorem viable_iff (p q : Counts) : viable p q ↔ ∃ m, before m = p ∧ after m = q :=
  ⟨fun h => ⟨fill p q, lift_pair p q h⟩, fun ⟨m, a, b⟩ => a ▸ b ▸ check m⟩

theorem viable_at : viable ⟨3, 4, 5⟩ ⟨5, 4, 3⟩ := by unfold viable; decide
/-- A pair that loses support for the first option is not one. -/
theorem viable_needed : ¬ viable ⟨3, 4, 5⟩ ⟨2, 5, 5⟩ := by unfold viable; decide

end Runoff

namespace Support
variable {n : Nat}

theorem moves_refl (b : Bool) (x : Mask n) : Moves b x x := fun _ h => h

/-- `same` with its converse. -/
theorem same_iff {x y : Mask n} : x = y ↔ Moves true x y ∧ Moves true y x :=
  ⟨fun h => h ▸ ⟨moves_refl _ _, moves_refl _ _⟩, fun h => same h.1 h.2⟩

/-- One direction is not enough. -/
theorem same_needed : ∃ x y : Mask 1, Moves true x y ∧ x ≠ y :=
  ⟨fun _ => false, fun _ => true, (fun i h => by cases h), fun h => absurd (congrFun h 0) (by decide)⟩

/-- Every operator of this kind has masks meeting the premises of `least`, `greatest` and `certified`. -/
theorem premises (r : Positive n) : Moves true (r.op r.lo) r.lo ∧ Moves true r.hi (r.op r.hi) ∧
    ∀ b, ∃ a, r.ranked b (r.seq b n) a := by
  refine ⟨?_, ?_, fun b => let ⟨a, _, v⟩ := (r.exactRanks b _).mp rfl; ⟨a, (r.validator b _ a).mp v⟩⟩
  · have h : r.op r.lo = r.lo := r.fixed true
    rw [h]; exact moves_refl _ _
  · have h : r.op r.hi = r.hi := r.fixed false
    rw [h]; exact moves_refl _ _

/-- Adding a member can raise the tally, so `increase` is not an equality. -/
theorem increase_at : (⟨1, fun _ => 2, 3⟩ : Threshold 2).tally (fun i => i.val == 0) [0, 1] <
    (⟨1, fun _ => 2, 3⟩ : Threshold 2).tally (fun _ => true) [0, 1] := by decide

end Support

namespace Trade

/-- The premises of `Edge`, and with it of `stock`, `sGe` and `yGe`. -/
theorem edge_at : ∃ a b i o s t x y, Edge a b i o s t x y :=
  ⟨2, 1228, 628, 1, 1236, 1230, 628, 287, by constructor <;> decide⟩

/-- `apart` and `lo` say together that the order is total: an exact form of the two laws. -/
theorem SumTest.order {R : Type} [Add R] [LE R] [LT R] (h : SumTest R) (i j : R) : j < i ↔ ¬ i ≤ j :=
  ⟨fun a b => h.apart i j b a, h.lo i j⟩

end Trade

namespace Notice

/-- A plan that answers from what has been seen exists exactly when the window is at most the notice plus one:
the online form follows from `forecast` one way and from `need` the other. -/
theorem online_iff {w h : Nat} (two : 2 ≤ w) : (∃ F, Online w h F) ↔ w ≤ h + 1 := by
  refine ⟨fun ⟨F, ok, loc⟩ => (need (n := 2) (by decide) two).mp ⟨F, ?_, ?_⟩, forecast⟩
  · intro A B _ _ c; exact ok A B c
  · intro A B X Y d _ _ _ _ s t; exact loc A B X Y d s t

end Notice
