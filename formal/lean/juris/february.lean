import Juris.Checks
open Juris
namespace Boundary
theorem february (y : Nat) (lo : 0 < y) (hi : y ≤ 9999) :
    badDate y 2 29 = false ↔ y%4 = 0 ∧ (y%100 ≠ 0 ∨ y%400 = 0) := by
  simp [badDate, monthDays, leap]
  split <;> omega
end Boundary
