import Juris.Checks
open Juris
namespace Boundary
theorem repeat400 (y m d : Nat) (pos : 1 ≤ y) :
    ordinal (y+400) m d = ordinal y m d + 146097 := by
  have days : (fun i => monthDays (y+400) (i+1)) = (fun i => monthDays y (i+1)) := by
    funext i
    have h : leap (y+400) ↔ leap y := by unfold leap; omega
    simp [monthDays,h]
  unfold ordinal
  simp only [days]
  omega
end Boundary
