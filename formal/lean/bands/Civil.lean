import Init
namespace Juris
def leap (y : Nat) : Prop := y%400 = 0 ∨ (y%4 = 0 ∧ y%100 ≠ 0)
instance (y) : Decidable (leap y) := by unfold leap; infer_instance
def monthDays (y m : Nat) := if m = 2 then (if leap y then 29 else 28)
  else if m ∈ [4,6,9,11] then 30 else 31
def greg (y m d : Nat) : Prop := 0 < y ∧ y ≤ 9999 ∧ 0 < m ∧ m ≤ 12 ∧ 1 ≤ d ∧ d ≤ monthDays y m
def badDate (y m d : Nat) : Bool := decide (y = 0 ∨ y > 9999 ∨ m = 0 ∨ m > 12 ∨ d = 0 ∨ monthDays y m < d)
def ordinal (y m d : Nat) :=
  let k := y-1
  365*k + (k/4 - k/100 + k/400) + ((List.range (m-1)).map (fun i => monthDays y (i+1))).sum + (d-1)
end Juris
