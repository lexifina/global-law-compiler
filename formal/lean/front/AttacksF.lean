import FrontProof
import AttacksS
namespace FrontAttacks
open RuleSpan SpanAttacks
-- at base=7 x needs 4, y needs 5; at base=2 both need 2.
-- F01 use non-strict lookup on a strict record boundary.
example : lookup 7 7 4 (frontier [A,B] 7 7) = rejected [A,B] 4 7 ∧
    rejected [A,B] 4 7 ≠ ((frontier [A,B] 7 7).find? (fun h => decide (4 ≤ weight h.value 7 7))) := by decide
-- F02 allowing ties would retain the never-reported y.
example : y ∉ frontier [A,B] 2 2 ∧ y ∈ emit origin [A,B] ∧
    weight x.value 2 2 = weight y.value 2 2 ∧
    (List.range 3).all (fun v => rejected [A,B] v 2 != some y) := by decide
-- F03 nonoverlap cannot require a positive gap.
example : frontier [A,B] 7 7 = [x,y] ∧ x.hi.byte = y.lo.byte ∧ x.hi.cp = y.lo.cp := by decide
-- F04 cap rather than cap+1.
example : (frontier [A,B] 7 0).length = 1 ∧ (frontier [A,B] 7 0).length > 0 := by decide
-- F05 dropping the length constraint from uniqueness is unsound.
example : sameReport [A,B] 7 7 [x,y,x] ∧ [x,y,x] ≠ frontier [A,B] 7 7 := by
  refine ⟨fun v => ?_, by decide⟩
  have hh := front01 [A,B] 7 7 v
  rw [← hh, show frontier [A,B] 7 7 = [x,y] by decide]
  simp [lookup,List.find?]; split <;> simp_all
-- F06 open left endpoint drops y at its first vote.
example : rejected [A,B] 4 7 = some y ∧ startOf 7 7 y (frontier [A,B] 7 7) = 4 := by decide
-- F07 a strict terminal test misses exact passage.
example : stopAt 7 7 0 (frontier [A,B] 7 7) = 5 ∧ rejected [A,B] 5 7 = none := by decide
-- F08 equality instead of sublist loses a newly exposed hit.
example : frontier [A,B] 2 2 = [x] ∧ suspect [1] x ∧
   frontier (invalidate [A,B] [1]) 2 2 = [y] := by decide
-- F09 a cut covering an emitted non-record does not change any report.
example : (∀ v, rejected [A,B] (min v 2) 2 = rejected (invalidate [A,B] [3]) (min v 2) 2) ∧
    y ∈ affected [A,B] [3] := by
  rw [front09]; constructor
  · intro h; rw [show frontier [A,B] 2 2 = [x] by decide]; simp; rintro rfl; decide
  · decide
-- F10 filtering on weight instead of start omits y.
example : frontier [A,B] 7 4 = [x,y] ∧ weight y.value 7 7 > 4 := by decide
end FrontAttacks
