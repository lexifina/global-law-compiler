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
theorem commonEdge (a b c d : Int) (l : a ≤ b) (r : c ≤ d) (order : a ≤ d) :
    touch (a,b) (c,d) = true ↔ c ≤ b := by
  rw [touch_spec]
  simp only [hit]
  constructor
  · rintro ⟨x,h⟩; omega
  · intro h; exact ⟨max a c, by omega⟩
theorem fastPair (a b c d : Int) (l : a ≤ b) (r : c ≤ d) (order : a ≤ d) :
    (gapTest (a,d) [(a,b),(c,d)] || touch (a,b) (c,d)) = true ↔ b+1 ≠ c := by
  rw [Bool.or_eq_true, gapEdge a b c d (by omega) (by omega), commonEdge a b c d (by omega) (by omega) (by omega)]
  omega
end Boundary
