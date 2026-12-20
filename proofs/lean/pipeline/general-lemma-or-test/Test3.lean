-- proof-id: pf-11b263d8a9bc
import Std
-- One check in terms of elapsed days from New Year. Month 13 denotes next New Year.
def offset (m : Nat) : Nat :=
 match m with
 | 1 => 0 | 2 => 31 | 3 => 59 | 4 => 90 | 5 => 120 | 6 => 151
 | 7 => 181 | 8 => 212 | 9 => 243 | 10 => 273 | 11 => 304 | 12 => 334 | _ => 365

def start (y m : Nat) := offset m +
 if m ≥ 3 ∧ (y % 400 = 0 ∨ y % 4 = 0 ∧ y % 100 ≠ 0) then 1 else 0

def valid (y m d : Nat) : Bool :=
 decide (0 < y ∧ 1 ≤ m ∧ m ≤ 12 ∧ start y m < start y m + d ∧ start y m + d ≤ start y (m+1))

-- Independent rule: day fits in named month's length; leap years via divisibility.
def lengthOf (y m : Nat) :=
 if m = 2 then if 4 ∣ y ∧ (¬100 ∣ y ∨ 400 ∣ y) then 29 else 28
 else if m = 4 ∨ m = 6 ∨ m = 9 ∨ m = 11 then 30 else 31

theorem boundaries (y m : Nat) (h : 1 ≤ m) (k : m ≤ 12) :
    start y (m+1) = start y m + lengthOf y m := by
 have l : (y % 400 = 0 ∨ y % 4 = 0 ∧ y % 100 ≠ 0) ↔
    (4 ∣ y ∧ (¬100 ∣ y ∨ 400 ∣ y)) := by
    simp only [Nat.dvd_iff_mod_eq_zero]; omega
 have months : m=1 ∨ m=2 ∨ m=3 ∨ m=4 ∨ m=5 ∨ m=6 ∨ m=7 ∨ m=8 ∨ m=9 ∨ m=10 ∨ m=11 ∨ m=12 := by omega
 rcases months with h|h|h|h|h|h|h|h|h|h|h|h <;> subst m <;>
   by_cases b : (4 ∣ y ∧ (¬100 ∣ y ∨ 400 ∣ y)) <;>
   simp [start,offset,lengthOf,l,b]

theorem calendar (y m d : Nat) : valid y m d = true ↔
    0 < y ∧ 1 ≤ m ∧ m ≤ 12 ∧ 1 ≤ d ∧ d ≤ lengthOf y m := by
 simp only [valid, decide_eq_true_eq]
 by_cases h : 1 ≤ m ∧ m ≤ 12
 · rw [boundaries y m h.1 h.2]; omega
 · omega
#print axioms calendar
example : valid 1938 2 10 = true := by decide
example : valid 1938 2 30 = false := by decide
example : ∀ y, valid y 2 30 = false := by
 intro y; rw [Bool.eq_false_iff]; intro h; have k := ((calendar _ _ _).mp h).2.2.2.2; simp only [lengthOf, ↓reduceIte] at k; split at k <;> omega
example : valid 1986 9 31 = false := by decide
example : valid 1900 2 29 = false := by decide
example : valid 2000 2 29 = true := by decide
example : valid 2100 2 29 = false := by decide
example (y m d : Nat) : valid y m d = true ↔ 0 < y ∧ 1 ≤ m ∧ m ≤ 12 ∧ 1 ≤ d ∧ d ≤ lengthOf y m := calendar y m d
def badValid (y m d : Nat) := decide (0 < y ∧ 1 ≤ m ∧ m ≤ 12 ∧ start y m < start y m + d ∧ start y m + d < start y (m+1))
example : valid 1938 2 28 && !badValid 1938 2 28 := by decide
-- drop upper day bound
def loose (y m d : Nat) := decide (0 < y ∧ 1 ≤ m ∧ m ≤ 12 ∧ start y m < start y m + d)
example : loose 1938 2 30 = true := by decide
example : valid 1938 2 0 = false := by decide
example : valid 1938 2 1 = true := by decide
example : valid 1938 2 28 = true := by decide
example : valid 1938 2 29 = false := by decide
example : valid 2000 2 0 = false := by decide
example : valid 2000 2 1 = true := by decide
example : valid 2000 2 29 = true := by decide
example : valid 2000 2 30 = false := by decide
example : valid 1900 2 0 = false := by decide
example : valid 1900 2 1 = true := by decide
example : valid 1900 2 28 = true := by decide
example : valid 1900 2 29 = false := by decide
example : valid 2004 2 0 = false := by decide
example : valid 2004 2 1 = true := by decide
example : valid 2004 2 29 = true := by decide
example : valid 2004 2 30 = false := by decide
example : valid 2100 2 0 = false := by decide
example : valid 2100 2 1 = true := by decide
example : valid 2100 2 28 = true := by decide
example : valid 2100 2 29 = false := by decide
example : valid 1986 9 0 = false := by decide
example : valid 1986 9 1 = true := by decide
example : valid 1986 9 30 = true := by decide
example : valid 1986 9 31 = false := by decide
example : valid 1 1 0 = false := by decide
example : valid 1 1 1 = true := by decide
example : valid 1 1 31 = true := by decide
example : valid 1 1 32 = false := by decide
example : valid 1 12 0 = false := by decide
example : valid 1 12 1 = true := by decide
example : valid 1 12 31 = true := by decide
example : valid 1 12 32 = false := by decide
example : valid 0 1 1 = false := by decide
example : valid 1 0 1 = false := by decide
example : valid 1 13 1 = false := by decide
example : valid 1938 2 30 = false := by decide
