import Juris.Checks
open Juris
namespace Boundary
theorem commonEdge (a b c d : Int) (l : a ≤ b) (r : c ≤ d) (order : a ≤ d) :
    touch (a,b) (c,d) = true ↔ c ≤ b := by
  rw [touch_spec]
  simp only [hit]
  constructor
  · rintro ⟨x,h⟩; omega
  · intro h; exact ⟨max a c, by omega⟩
end Boundary
