-- proof-id: pf-d4b76df1f134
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

namespace Shared
theorem cell0 : pick ⟨0,1900,2025,2026,false,18⟩ ⟨0,1900,2025,2026,false,21⟩ = some 2005 := by decide
#print axioms cell0
theorem cell1 : pick ⟨0,1900,2025,2026,false,18⟩ ⟨1,1900,2025,2026,false,21⟩ = none := by decide
#print axioms cell1
theorem cell2 : pick ⟨0,1904,1904,2026,false,18⟩ ⟨0,1904,1904,2026,true,18⟩ = none := by decide
#print axioms cell2
theorem cell3 : pick ⟨0,1908,1908,2026,false,18⟩ ⟨0,1908,1908,2026,true,18⟩ = none := by decide
#print axioms cell3
theorem cell4 : pick ⟨0,1912,1912,2026,false,18⟩ ⟨0,1912,1912,2026,true,18⟩ = none := by decide
#print axioms cell4
theorem cell5 : pick ⟨0,1916,1916,2026,false,18⟩ ⟨0,1916,1916,2026,true,18⟩ = none := by decide
#print axioms cell5
theorem cell6 : pick ⟨0,1920,1920,2026,false,18⟩ ⟨0,1920,1920,2026,true,18⟩ = none := by decide
#print axioms cell6
theorem cell7 : pick ⟨0,1924,1924,2026,false,18⟩ ⟨0,1924,1924,2026,true,18⟩ = none := by decide
#print axioms cell7
theorem cell8 : pick ⟨0,1928,1928,2026,false,18⟩ ⟨0,1928,1928,2026,true,18⟩ = none := by decide
#print axioms cell8
theorem cell9 : pick ⟨0,1932,1932,2026,false,18⟩ ⟨0,1932,1932,2026,true,18⟩ = none := by decide
#print axioms cell9
theorem cell10 : pick ⟨0,1936,1936,2026,false,18⟩ ⟨0,1936,1936,2026,true,18⟩ = none := by decide
#print axioms cell10
theorem cell11 : pick ⟨0,1940,1940,2026,false,18⟩ ⟨0,1940,1940,2026,true,18⟩ = none := by decide
#print axioms cell11
theorem cell12 : pick ⟨0,1944,1944,2026,false,18⟩ ⟨0,1944,1944,2026,true,18⟩ = none := by decide
#print axioms cell12
theorem cell13 : pick ⟨0,1948,1948,2026,false,18⟩ ⟨0,1948,1948,2026,true,18⟩ = none := by decide
#print axioms cell13
theorem cell14 : pick ⟨0,1952,1952,2026,false,18⟩ ⟨0,1952,1952,2026,true,18⟩ = none := by decide
#print axioms cell14
theorem cell15 : pick ⟨0,1956,1956,2026,false,18⟩ ⟨0,1956,1956,2026,true,18⟩ = none := by decide
#print axioms cell15
theorem cell16 : pick ⟨0,1960,1960,2026,false,18⟩ ⟨0,1960,1960,2026,true,18⟩ = none := by decide
#print axioms cell16
theorem cell17 : pick ⟨0,1964,1964,2026,false,18⟩ ⟨0,1964,1964,2026,true,18⟩ = none := by decide
#print axioms cell17
theorem cell18 : pick ⟨0,1968,1968,2026,false,18⟩ ⟨0,1968,1968,2026,true,18⟩ = none := by decide
#print axioms cell18
theorem cell19 : pick ⟨0,1972,1972,2026,false,18⟩ ⟨0,1972,1972,2026,true,18⟩ = none := by decide
#print axioms cell19
theorem cell20 : pick ⟨0,1976,1976,2026,false,18⟩ ⟨0,1976,1976,2026,true,18⟩ = none := by decide
#print axioms cell20
theorem cell21 : pick ⟨0,1980,1980,2026,false,18⟩ ⟨0,1980,1980,2026,true,18⟩ = none := by decide
#print axioms cell21
theorem cell22 : pick ⟨0,1984,1984,2026,false,18⟩ ⟨0,1984,1984,2026,true,18⟩ = none := by decide
#print axioms cell22
theorem cell23 : pick ⟨0,1988,1988,2026,false,18⟩ ⟨0,1988,1988,2026,true,18⟩ = none := by decide
#print axioms cell23
theorem cell24 : pick ⟨0,1992,1992,2026,false,18⟩ ⟨0,1992,1992,2026,true,18⟩ = none := by decide
#print axioms cell24
theorem cell25 : pick ⟨0,1996,1996,2026,false,18⟩ ⟨0,1996,1996,2026,true,18⟩ = none := by decide
#print axioms cell25
theorem cell26 : pick ⟨0,2000,2000,2026,false,18⟩ ⟨0,2000,2000,2026,true,18⟩ = none := by decide
#print axioms cell26
theorem cell27 : pick ⟨0,2004,2004,2026,false,18⟩ ⟨0,2004,2004,2026,true,18⟩ = none := by decide
#print axioms cell27
theorem cell28 : pick ⟨0,2008,2008,2026,false,18⟩ ⟨0,2008,2008,2026,true,18⟩ = some 2008 := by decide
#print axioms cell28
theorem cell29 : pick ⟨0,2012,2012,2026,false,18⟩ ⟨0,2012,2012,2026,true,18⟩ = none := by decide
#print axioms cell29
theorem cell30 : pick ⟨0,2016,2016,2026,false,18⟩ ⟨0,2016,2016,2026,true,18⟩ = none := by decide
#print axioms cell30
theorem cell31 : pick ⟨0,2020,2020,2026,false,18⟩ ⟨0,2020,2020,2026,true,18⟩ = none := by decide
#print axioms cell31
theorem cell32 : pick ⟨0,2024,2024,2026,false,18⟩ ⟨0,2024,2024,2026,true,18⟩ = none := by decide
#print axioms cell32
theorem cell33 : pick ⟨0,1904,1904,2026,true,18⟩ ⟨0,1904,1904,2026,true,21⟩ = none := by decide
#print axioms cell33
theorem cell34 : pick ⟨0,1908,1908,2026,true,18⟩ ⟨0,1908,1908,2026,true,21⟩ = none := by decide
#print axioms cell34
theorem cell35 : pick ⟨0,1912,1912,2026,true,18⟩ ⟨0,1912,1912,2026,true,21⟩ = none := by decide
#print axioms cell35
theorem cell36 : pick ⟨0,1916,1916,2026,true,18⟩ ⟨0,1916,1916,2026,true,21⟩ = none := by decide
#print axioms cell36
theorem cell37 : pick ⟨0,1920,1920,2026,true,18⟩ ⟨0,1920,1920,2026,true,21⟩ = none := by decide
#print axioms cell37
theorem cell38 : pick ⟨0,1924,1924,2026,true,18⟩ ⟨0,1924,1924,2026,true,21⟩ = none := by decide
#print axioms cell38
theorem cell39 : pick ⟨0,1928,1928,2026,true,18⟩ ⟨0,1928,1928,2026,true,21⟩ = none := by decide
#print axioms cell39
theorem cell40 : pick ⟨0,1932,1932,2026,true,18⟩ ⟨0,1932,1932,2026,true,21⟩ = none := by decide
#print axioms cell40
theorem cell41 : pick ⟨0,1936,1936,2026,true,18⟩ ⟨0,1936,1936,2026,true,21⟩ = none := by decide
#print axioms cell41
theorem cell42 : pick ⟨0,1940,1940,2026,true,18⟩ ⟨0,1940,1940,2026,true,21⟩ = none := by decide
#print axioms cell42
theorem cell43 : pick ⟨0,1944,1944,2026,true,18⟩ ⟨0,1944,1944,2026,true,21⟩ = none := by decide
#print axioms cell43
theorem cell44 : pick ⟨0,1948,1948,2026,true,18⟩ ⟨0,1948,1948,2026,true,21⟩ = none := by decide
#print axioms cell44
theorem cell45 : pick ⟨0,1952,1952,2026,true,18⟩ ⟨0,1952,1952,2026,true,21⟩ = none := by decide
#print axioms cell45
theorem cell46 : pick ⟨0,1956,1956,2026,true,18⟩ ⟨0,1956,1956,2026,true,21⟩ = none := by decide
#print axioms cell46
theorem cell47 : pick ⟨0,1960,1960,2026,true,18⟩ ⟨0,1960,1960,2026,true,21⟩ = none := by decide
#print axioms cell47
theorem cell48 : pick ⟨0,1964,1964,2026,true,18⟩ ⟨0,1964,1964,2026,true,21⟩ = none := by decide
#print axioms cell48
theorem cell49 : pick ⟨0,1968,1968,2026,true,18⟩ ⟨0,1968,1968,2026,true,21⟩ = none := by decide
#print axioms cell49
theorem cell50 : pick ⟨0,1972,1972,2026,true,18⟩ ⟨0,1972,1972,2026,true,21⟩ = none := by decide
#print axioms cell50
theorem cell51 : pick ⟨0,1976,1976,2026,true,18⟩ ⟨0,1976,1976,2026,true,21⟩ = none := by decide
#print axioms cell51
theorem cell52 : pick ⟨0,1980,1980,2026,true,18⟩ ⟨0,1980,1980,2026,true,21⟩ = none := by decide
#print axioms cell52
theorem cell53 : pick ⟨0,1984,1984,2026,true,18⟩ ⟨0,1984,1984,2026,true,21⟩ = none := by decide
#print axioms cell53
theorem cell54 : pick ⟨0,1988,1988,2026,true,18⟩ ⟨0,1988,1988,2026,true,21⟩ = none := by decide
#print axioms cell54
theorem cell55 : pick ⟨0,1992,1992,2026,true,18⟩ ⟨0,1992,1992,2026,true,21⟩ = none := by decide
#print axioms cell55
theorem cell56 : pick ⟨0,1996,1996,2026,true,18⟩ ⟨0,1996,1996,2026,true,21⟩ = none := by decide
#print axioms cell56
theorem cell57 : pick ⟨0,2000,2000,2026,true,18⟩ ⟨0,2000,2000,2026,true,21⟩ = none := by decide
#print axioms cell57
theorem cell58 : pick ⟨0,2004,2004,2026,true,18⟩ ⟨0,2004,2004,2026,true,21⟩ = none := by decide
#print axioms cell58
theorem cell59 : pick ⟨0,2008,2008,2026,true,18⟩ ⟨0,2008,2008,2026,true,21⟩ = some 2008 := by decide
#print axioms cell59
theorem cell60 : pick ⟨0,2012,2012,2026,true,18⟩ ⟨0,2012,2012,2026,true,21⟩ = none := by decide
#print axioms cell60
theorem cell61 : pick ⟨0,2016,2016,2026,true,18⟩ ⟨0,2016,2016,2026,true,21⟩ = none := by decide
#print axioms cell61
theorem cell62 : pick ⟨0,2020,2020,2026,true,18⟩ ⟨0,2020,2020,2026,true,21⟩ = none := by decide
#print axioms cell62
theorem cell63 : pick ⟨0,2024,2024,2026,true,18⟩ ⟨0,2024,2024,2026,true,21⟩ = none := by decide
#print axioms cell63
theorem cell64 : pick ⟨0,1900,2025,2026,false,18⟩ ⟨0,1900,2025,2026,false,18⟩ = none := by decide
#print axioms cell64
theorem cell65 : pick ⟨0,1900,2025,2026,false,18⟩ ⟨0,1900,2026,2026,true,18⟩ = some 2008 := by decide
#print axioms cell65
theorem cell66 : pick ⟨0,1900,2025,2026,false,18⟩ ⟨0,1900,2004,2026,false,21⟩ = none := by decide
#print axioms cell66
theorem cell67 : pick ⟨0,1900,2025,2026,false,18⟩ ⟨0,2026,2025,2026,false,21⟩ = none := by decide
#print axioms cell67
end Shared
