-- proof-id: pf-e345a4fdc83b
import Certificates
import GeneralTheorems
open Juris
theorem nonunique_spec (f g : Bool) : nonunique f g = true ↔
    ¬∃ x : Bool, (if x then g else f) = x ∧ ∀ y : Bool, (if y then g else f) = y → y=x := by
  cases f <;> cases g <;> decide
theorem fallsShort_spec (v t : Int) (strict : Bool) : fallsShort v t strict = true ↔
    ¬(if strict then v > t-v else v ≥ t-v) := by
  cases strict <;> simp [fallsShort] <;> omega
theorem cycleCert_sound (es : Links) (i j : Int) (ks : List Nat)
    (h : cycleCert es i j ks) : ∃ a b, (a,b) ∈ es ∧ Walk es b a := by
  simp only [cycleCert,Bool.and_eq_true,decide_eq_true_eq] at h
  exact loop_yes es i j ks h.2 h.1
theorem endCert_sound (es : Links) (i j : Int) (ks : List Nat) (live : List Int)
    (h : endCert es i j ks live) : Walk es i j ∧ j ∉ live := by
  simp only [endCert,Bool.and_eq_true,absent_spec] at h
  exact ⟨path_yes es i j ks h.1, fun m => h.2 ⟨j,m,rfl⟩⟩
theorem joint_spec (a b : Int) : (!touch (a,b) (a,b)) = true ↔ ¬∃ x, a ≤ x ∧ x ≤ b := by
  simp [← Bool.not_eq_true,touch_spec,hit]
theorem pair_cells_spec (a b c d : Int) :
    (gapTest (a,d) [(a,b),(c,d)] || touch (a,b) (c,d)) = true ↔
    (∃ x, uncovered (a,d) [(a,b),(c,d)] x) ∨ ∃ y, hit (a,b) y ∧ hit (c,d) y := by
  rw [Bool.or_eq_true,gap_verified,touch_spec]
theorem same_spec (a b : Int) : decide (a ≠ b) = true ↔ ¬a = b := by simp
theorem swallow_spec (a b c d : Int) (hab : a ≤ b) :
    decide (c ≤ a ∧ b ≤ d) = true ↔ ∀ x : Int, hit (a,b) x → hit (c,d) x := by
  simp only [hit,decide_eq_true_eq]
  constructor
  · intro h x hx; omega
  · intro h
    exact ⟨(h a ⟨by omega,hab⟩).1,(h b ⟨hab,by omega⟩).2⟩
