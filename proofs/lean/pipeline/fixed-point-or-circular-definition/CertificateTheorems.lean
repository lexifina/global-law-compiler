-- proof-id: pf-e345a4fdc83b
/- No law is encoded here. Each checker of the claim pipeline accepts exactly the claims that are true of its data:
no single self-consistent truth value, a share below its threshold, a chain of links, two intervals without a common day, unequal figures.
The interval statements assume well-formed intervals (start not after end) where they say so. -/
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
/-- Every walk has a certificate: the positions of its links. -/
theorem path_iff (es : Links) (i j : Int) : (∃ ks, steps es.toArray j i ks = true) ↔ Walk es i j := by
  refine ⟨fun ⟨ks,h⟩ => path_yes es i j ks h,fun p => ?_⟩
  induction p with
  | stay => exact ⟨[],by simp [steps]⟩
  | more m _ ih =>
    obtain ⟨ks,h⟩ := ih
    obtain ⟨k,lt,e⟩ := List.getElem_of_mem m
    exact ⟨k::ks,by simp [steps,lt,e,h]⟩
/-- Exact: a cycle certificate exists iff the links contain a cycle. -/
theorem cycleCert_iff (es : Links) : (∃ i j ks, cycleCert es i j ks = true) ↔ ∃ a b, (a,b) ∈ es ∧ Walk es b a := by
  refine ⟨fun ⟨i,j,ks,h⟩ => cycleCert_sound es i j ks h,fun ⟨a,b,m,p⟩ => ?_⟩
  obtain ⟨ks,h⟩ := (path_iff es b a).2 p
  exact ⟨a,b,ks,by simp [cycleCert,m,h]⟩
/-- Exact: an end certificate exists iff the walk exists and its end is not live. -/
theorem endCert_iff (es : Links) (i j : Int) (live : List Int) :
    (∃ ks, endCert es i j ks live = true) ↔ Walk es i j ∧ j ∉ live := by
  refine ⟨fun ⟨ks,h⟩ => endCert_sound es i j ks live h,fun ⟨p,n⟩ => ?_⟩
  obtain ⟨ks,h⟩ := (path_iff es i j).2 p
  refine ⟨ks,?_⟩
  simp only [endCert,Bool.and_eq_true,absent_spec]
  exact ⟨h,fun ⟨_,m,e⟩ => n (e ▸ m)⟩

/-! Controls: a chain that does not come back is no cycle, and a chain that ends at a live label is no dead end. -/
example : cycleCert [(1,2),(2,1)] 1 2 [1] = true := by decide
example : cycleCert [(1,2),(2,3)] 1 2 [1] = false := by decide
example : endCert [(1,2),(2,3)] 1 3 [0,1] [1,2] = true ∧ endCert [(1,2),(2,3)] 1 3 [0,1] [1,3] = false := by decide
