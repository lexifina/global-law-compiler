import Sweep
import Lower
namespace Council
open Calibrate

def checked := checkPrimal people tests (10^6) ticks 14

def Feasible (d : Nat) := ∃ x : List Int, (∀ v ∈ x, 0 ≤ v) ∧ Fits people tests (10^d) x

theorem atSix : checked ↔ Fits people tests (10^6) ticks :=
  checkPrimal_iff _ _ _ _ _

theorem minimumIfChecked (h : checked) : Feasible 6 ∧ ∀ d, Feasible d → 6 ≤ d := by
  constructor
  · exact ⟨ticks, by decide +kernel, atSix.mp h⟩
  · rintro d ⟨x, _, works⟩
    apply Nat.le_of_not_lt
    intro small
    exact noCoarser d (by omega) x works

end Council
#print axioms Council.minimumIfChecked
