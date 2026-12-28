-- proof-id: pf-33ba9c5faf5e
import Replay
/-! The checker of `Replay.lean` in this folder, restated: the same theorems about the same definitions; the proofs are there. -/
namespace ReplayResults
open Juris

theorem nonunique_spec (f g : Bool) : nonunique f g = true ↔
    ¬∃ x : Bool, (if x then g else f) = x ∧ ∀ y : Bool, (if y then g else f) = y → y=x := by
  first | exact _root_.nonunique_spec | (apply _root_.nonunique_spec <;> assumption)

theorem fallsShort_spec (v t : Int) (strict : Bool) : fallsShort v t strict = true ↔
    ¬(if strict then v > t-v else v ≥ t-v) := by
  first | exact _root_.fallsShort_spec | (apply _root_.fallsShort_spec <;> assumption)

theorem cycleCert_sound (es : Links) (i j : Int) (ks : List Nat)
    (h : cycleCert es i j ks) : ∃ a b, (a,b) ∈ es ∧ Walk es b a := by
  first | exact _root_.cycleCert_sound | (apply _root_.cycleCert_sound <;> assumption)

theorem endCert_sound (es : Links) (i j : Int) (ks : List Nat) (live : List Int)
    (h : endCert es i j ks live) : Walk es i j ∧ j ∉ live := by
  first | exact _root_.endCert_sound | (apply _root_.endCert_sound <;> assumption)

/-- Every walk has a certificate: the positions of its links. -/
theorem path_iff (es : Links) (i j : Int) : (∃ ks, steps es.toArray j i ks = true) ↔ Walk es i j := by
  first | exact _root_.path_iff | (apply _root_.path_iff <;> assumption)

/-- Exact: a cycle certificate exists iff the links contain a cycle. -/
theorem cycleCert_iff (es : Links) : (∃ i j ks, cycleCert es i j ks = true) ↔ ∃ a b, (a,b) ∈ es ∧ Walk es b a := by
  first | exact _root_.cycleCert_iff | (apply _root_.cycleCert_iff <;> assumption)

/-- Exact: an end certificate exists iff the walk exists and its end is not live. -/
theorem endCert_iff (es : Links) (i j : Int) (live : List Int) :
    (∃ ks, endCert es i j ks live = true) ↔ Walk es i j ∧ j ∉ live := by
  first | exact _root_.endCert_iff | (apply _root_.endCert_iff <;> assumption)

theorem joint_spec (a b : Int) : (!touch (a,b) (a,b)) = true ↔ ¬∃ x, a ≤ x ∧ x ≤ b := by
  first | exact _root_.joint_spec | (apply _root_.joint_spec <;> assumption)

theorem pair_cells_spec (a b c d : Int) :
    (gapTest (a,d) [(a,b),(c,d)] || touch (a,b) (c,d)) = true ↔
    (∃ x, uncovered (a,d) [(a,b),(c,d)] x) ∨ ∃ y, hit (a,b) y ∧ hit (c,d) y := by
  first | exact _root_.pair_cells_spec | (apply _root_.pair_cells_spec <;> assumption)

theorem same_spec (a b : Int) : decide (a ≠ b) = true ↔ ¬a = b := by
  first | exact _root_.same_spec | (apply _root_.same_spec <;> assumption)

theorem swallow_spec (a b c d : Int) (hab : a ≤ b) :
    decide (c ≤ a ∧ b ≤ d) = true ↔ ∀ x : Int, hit (a,b) x → hit (c,d) x := by
  first | exact _root_.swallow_spec | (apply _root_.swallow_spec <;> assumption)

end ReplayResults

/-! Controls: a chain that does not come back is no cycle, and a chain that ends at a live label is no dead end. -/
example : cycleCert [(1,2),(2,1)] 1 2 [1] = true := by decide
example : cycleCert [(1,2),(2,3)] 1 2 [1] = false := by decide
example : endCert [(1,2),(2,3)] 1 3 [0,1] [1,2] = true ∧ endCert [(1,2),(2,3)] 1 3 [0,1] [1,3] = false := by decide

#print axioms ReplayResults.nonunique_spec
#print axioms ReplayResults.fallsShort_spec
#print axioms ReplayResults.cycleCert_sound
#print axioms ReplayResults.endCert_sound
#print axioms ReplayResults.path_iff
#print axioms ReplayResults.cycleCert_iff
#print axioms ReplayResults.endCert_iff
#print axioms ReplayResults.joint_spec
#print axioms ReplayResults.pair_cells_spec
#print axioms ReplayResults.same_spec
#print axioms ReplayResults.swallow_spec
