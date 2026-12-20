import Queue
open Juris
namespace StreamWrong
#print axioms Juris.absent_spec
theorem absentWrong : ¬ (absent (104:Int) (([104,1,1958] : List Int).drop 1) = true ↔ (¬ ∃ z ∈ ([104,1,1958] : List Int), z = (104 : Int))) := by
  have eq := Juris.absent_spec (104 : Int) ([104,1,1958] : List Int)
  intro altered
  have h := eq.mpr (altered.mp (by decide))
  revert h
  decide
#print axioms absentWrong
#print axioms Juris.omitted_spec
theorem omittedWrong : ¬ (omitted ([8,8,2,1] : List Int) ([8,8,2] : List Int) = true ↔ (∃ z, z ∈ ([8,8,2,1] : List Int) ∧ z ∉ ([8,8,2] : List Int))) := by
  have eq := Juris.omitted_spec ([8,8,2] : List Int) ([8,8,2,1] : List Int)
  intro altered
  exact (by decide : ¬ omitted ([8,8,2,1] : List Int) ([8,8,2] : List Int) = true) (altered.mpr (eq.mp (by decide)))
#print axioms omittedWrong
#print axioms Juris.lists_spec
theorem listsWrong : ¬ (decide (([5,5,1,2,3,4,5] : List Int) ≠ ([5,5,1,2,3,4] : List Int)) = true ↔ (¬ ∀ z, z ∈ ([5,5,1,2,3,4,5] : List Int) ↔ z ∈ ([5,5,1,2,3,4] : List Int))) := by
  have eq := Juris.lists_spec ([5,5,1,2,3,4,5] : List Int) ([5,5,1,2,3,4] : List Int)
  intro altered
  have h := eq.mpr (altered.mp (by decide))
  revert h
  decide
#print axioms listsWrong
#print axioms Juris.omission_spec
theorem omissionWrong : ¬ (listsDiffer ([11,11,10] : List Int) ([11,11,4] : List Int) = true ↔ (∃ l z r, ([11,11,10] : List Int) = l ++ r ∧ ([11,11,4] : List Int) = l ++ z :: r)) := by
  have eq := Juris.omission_spec ([11,11,10] : List Int) ([11,11,4] : List Int)
  intro altered
  have h := eq.mpr (altered.mp (by decide))
  revert h
  decide
#print axioms omissionWrong
#print axioms Juris.duplicate_spec
theorem duplicateWrong : ¬ (doubled ([105,1,1958,30,25,1957,1,1958] : List Int) = true ↔ (¬ ([105,1,1958,30,25,1957,1,1958] : List Int).Nodup)) := by
  have eq := Juris.duplicate_spec ([105,1,1958,30,25,1957,1,1958] : List Int)
  intro altered
  exact (by decide : ¬ doubled ([105,1,1958,30,25,1957,1,1958] : List Int) = true) (altered.mpr (eq.mp (by decide)))
#print axioms duplicateWrong
#print axioms Juris.doubled_spec
theorem doubledWrong : ¬ (dupTest ([105,1,1958,30,25,1957,1,1958] : List Int) = true ↔ (∃ l z r, ([105,1,1958,30,25,1957,1,1958] : List Int) = l ++ z :: z :: r)) := by
  have eq := Juris.doubled_spec ([105,1,1958,30,25,1957,1,1958] : List Int)
  intro altered
  have h := eq.mpr (altered.mp (by decide))
  revert h
  decide
#print axioms doubledWrong
#print axioms Juris.jump_spec
theorem jumpWrong : ¬ (adj (fun i j => decide (j > i)) ([13,13,1,2,3,4,5,6,7,8] : List Int) = true ↔ (∃ l i j r, ([13,13,1,2,3,4,5,6,7,8] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j)) := by
  have eq := Juris.jump_spec ([13,13,1,2,3,4,5,6,7,8] : List Int)
  intro altered
  have h := eq.mpr (altered.mp (by decide))
  revert h
  decide
#print axioms jumpWrong
#print axioms Juris.adjacent_spec
theorem adjacentWrong : ¬ (adj StreamQ.drop (([11,11,10] : List Int).take 2) = true ↔ (∃ l i j r, ([11,11,10] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true)) := by
  have eq := Juris.adjacent_spec StreamQ.drop ([11,11,10] : List Int)
  intro altered
  exact (by decide : ¬ adj StreamQ.drop (([11,11,10] : List Int).take 2) = true) (altered.mpr (eq.mp (by decide)))
#print axioms adjacentWrong
end StreamWrong
