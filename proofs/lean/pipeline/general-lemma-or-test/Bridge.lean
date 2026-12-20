-- proof-id: pf-e24f322f9cc7
import Std
namespace Shared

/-- Actor and occasion are shared variables. Keys must refer to the SAME coded role,
    activity, office, place, occasion, etc., not two potentially different systems of naming.
    A cell fixes all other facts, readings, eligibility, clocks (including whether
    the birthday has passed), active versions and guards. Only birth YEAR varies. -/
structure Side where
  key : Nat
  low : Int
  high : Int
  year : Int
  passed : Bool
  age : Nat
  deriving Repr

/-- The literal model: there has been a birth, and that many *completed* years.
    The birthday happens before or on the test day iff passed. -/
def admits (s : Side) (born : Int) : Prop :=
  born ≤ s.year ∧ ∃ n : Nat, (n : Int) + born + (if s.passed then 0 else 1) = s.year ∧ s.age ≤ n

def applicable (s : Side) (k : Nat) (born : Int) : Prop :=
  s.key = k ∧ s.low ≤ born ∧ born ≤ s.high

def separates (a b : Side) (k : Nat) (born : Int) : Prop :=
  applicable a k born ∧ applicable b k born ∧ ¬(admits a born ↔ admits b born)

def cut (s : Side) : Int := s.year - s.age - if s.passed then 0 else 1

theorem years (s : Side) (x : Int) : admits s x ↔ x ≤ cut s := by
  unfold admits cut
  constructor
  · rintro ⟨_,n,h,e⟩; omega
  · intro h
    exact ⟨by split at h <;> omega,
      (s.year - x - (if s.passed then 0 else 1)).toNat,by omega,by omega⟩

/-- First year that can matter, independent of how far apart the test days are. -/
def first (a b : Side) := max (max a.low b.low) (min (cut a) (cut b) + 1)

def pick (a b : Side) : Option Int :=
  if a.key = b.key ∧ first a b ≤ min (min a.high b.high) (max (cut a) (cut b))
  then some (first a b) else none

theorem sound {a b : Side} {x : Int} (ok : pick a b = some x) :
    separates a b a.key x := by
  unfold pick at ok; split at ok
  · simp only [Option.some.injEq] at ok; subst x
    simp only [separates,applicable,years]
    rename_i h
    have h1 := h.2
    simp only [Int.le_min] at h1
    have hk := h.1
    have hs : min (cut a) (cut b) < first a b := by
      have le : min (cut a) (cut b) + 1 ≤ first a b := Int.le_max_right _ _
      omega
    have ha : a.low ≤ first a b := Int.le_trans (Int.le_max_left _ b.low) (Int.le_max_left _ _)
    have hb : b.low ≤ first a b := Int.le_trans (Int.le_max_right a.low _) (Int.le_max_left _ _)
    by_cases m : cut a ≤ cut b
    · rw [Int.min_eq_left m] at hs; rw [Int.max_eq_right m] at h1; exact ⟨⟨trivial,ha,h1.1.1⟩,⟨hk.symm,hb,h1.1.2⟩,by omega⟩
    · have m1 : cut b ≤ cut a := by omega
      rw [Int.min_eq_right m1] at hs; rw [Int.max_eq_left m1] at h1; exact ⟨⟨trivial,ha,h1.1.1⟩,⟨hk.symm,hb,h1.1.2⟩,by omega⟩
  · contradiction

theorem earliest {a b : Side} {k : Nat} {x : Int} (w : separates a b k x) :
    pick a b = some (first a b) ∧ first a b ≤ x := by
  simp only [separates,applicable,years] at w
  unfold pick; rw [ite_eq_left]
  · unfold first; exact ⟨rfl,by omega⟩
  · unfold first; omega

theorem complete (a b : Side) :
    pick a b = none ↔ ∀ k x, applicable a k x → applicable b k x → (admits a x ↔ admits b x) := by
  constructor
  · intro h k x l r; apply Classical.byContradiction; intro q
    have e := (earliest (show separates a b k x from ⟨l,r,q⟩)).1
    rw [h] at e; contradiction
  · intro h
    cases e : pick a b with
    | none => rfl
    | some y =>
      obtain ⟨u,v,n⟩ := sound e; exact (n (h _ _ u v)).elim

theorem blocks (xs : List (Side × Side)) :
    (xs.filterMap (fun p => pick p.1 p.2)) = [] ↔
      ∀ p ∈ xs, ∀ k x, applicable p.1 k x → applicable p.2 k x → (admits p.1 x ↔ admits p.2 x) := by
  induction xs with
  | nil => simp
  | cons p xs ih =>
    simp only [List.filterMap_cons, List.forall_mem_cons]
    cases e : pick p.1 p.2 with
    | none => exact ih.trans ⟨fun h => ⟨(complete _ _).mp e,h⟩,And.right⟩
    | some y =>
      constructor
      · intro h; cases h
      · intro h; have z := (complete _ _).mpr h.1; rw [e] at z; cases z

end Shared

namespace Shared
-- Hypotheses matter. These examples are refutations of stronger, unsound shortcuts.
private def sample (k : Nat) (p : Bool) (n : Nat) (h : Int := 2026) : Side :=
  ⟨k,1900,h,2026,p,n⟩

theorem sameNumberNotEnough :
    separates (sample 1 true 18) (sample 1 false 18) 1 2008 := by
  apply sound; decide

theorem distinctYearsNotEnough :
    pick (sample 1 true 18) (sample 1 true 21 2005) = none ∧
    applicable (sample 1 true 18) 1 2000 ∧ applicable (sample 1 true 21 2005) 1 2000 := by
  unfold applicable; decide

theorem sameAgeDifferentEvent :
    pick (sample 1 true 18) (sample 2 false 18) = none := by decide
end Shared
#print axioms Shared.years
#print axioms Shared.sound
#print axioms Shared.earliest
#print axioms Shared.complete
#print axioms Shared.blocks
#print axioms Shared.sameNumberNotEnough
#print axioms Shared.distinctYearsNotEnough
#print axioms Shared.sameAgeDifferentEvent
