import Juris.Checks
open Juris
namespace Boundary
theorem gapEdge (a b c d : Int) (l : a ≤ b+1) (r : c-1 ≤ d) :
    gapTest (a,d) [(a,b),(c,d)] = true ↔ b+1 < c := by
  rw [gap_verified]
  simp only [uncovered, hit, List.mem_cons, List.not_mem_nil, or_false, forall_eq_or_imp, forall_eq]
  constructor
  · rintro ⟨x,h⟩; omega
  · intro h; exact ⟨b+1, by omega⟩
end Boundary
