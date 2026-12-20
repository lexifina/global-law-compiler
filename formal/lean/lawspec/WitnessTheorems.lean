import AllPackets
import Main

-- Synthetic inhabitation tests, not evidence about a source.
example : vote [1,2,2] = some true := by decide
example : vote [1,1,2] = some false := by decide
example : vote [2,1,2,4,5] = some true := by decide
example : vote [2,1,2,3,4] = some false := by decide
example : vote [3,1,2] = some true := by decide
example : vote [3,1,1] = some false := by decide
example : vote [4,1,2,1] = some true := by decide
example : vote [4,1,2] = some false := by decide
example : vote [5,1900,2,29] = some true := by decide
example : vote [5,2000,2,29] = some false := by decide
example : vote [6,3,2,2] = some true := by decide
example : vote [6,3,1,2] = some false := by decide
example : vote [7,1,0] = some true := by decide
example : vote [7,1,1] = some false := by decide
example : vote [8,1,0] = some true := by decide
example : vote [8,0,0] = some false := by decide
example : vote [9,1,2,0,2] = some true := by decide
example : vote [9,1,3,0,2] = some false := by decide
example : vote [10,-1,1] = some true := by decide
example : vote [10,1,-1] = some false := by decide
example : vote [11,1,1,1,1] = some true := by decide
example : vote [11,1,1,1,0] = some false := by decide
example : vote [12,1,1,1,1,1,1] = some true := by decide
example : vote [12,1,1,1,1,1,2] = some false := by decide
example : vote [12,0,1,2,1,1,2,0] = some true := by decide
example : vote [12,0,1,2,1,1,2,0,2] = some false := by decide
example : vote [13,1,1,2] = some true := by decide
example : vote [13,1,1,1] = some false := by decide
example : vote [14,1,2] = some true := by decide
example : vote [14,1,1] = some false := by decide
example : vote [15,1,2,1] = some true := by decide
example : vote [15,1,2,2] = some false := by decide

example : vote [] = none := by decide
example : vote [16,0] = none := by decide
example : vote [1,0] = none := by decide
example : vote [2,1,2,3,5,6] = none := by decide
example : vote [5,1,1,-1] = none := by decide
example : vote [11,1,1,1,7] = none := by decide
example : vote [11,1900,2,29,1] = none := by decide
example : vote [12,0,1,2,1,1,2,-1] = none := by decide
example : vote [12,1,1,1,1,1,1,1] = none := by decide
example : vote [12,2,1,2,1,1,2] = none := by decide
example : vote [12,1,1,2,0] = none := by decide
example : vote [12,1,1,2,513] = none := by decide
example : vote [13,-1,1] = none := by decide
example : vote [13,2,1] = none := by decide

-- Unordered empty left interval lies inside every interval as a set,
-- but tag 9 only compares endpoints. Tag 2 accepts a singleton, band does not.
example : vote [9,3,2,4,5] = some false ∧ (∀ x : Int, 3 ≤ x ∧ x ≤ 2 → 4 ≤ x ∧ x ≤ 5) := by
  constructor; decide; omega
example : vote [2,1,1,2,3] = some false ∧ evaluate "band" [1,1,2,3] = none := by decide
