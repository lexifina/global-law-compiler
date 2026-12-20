-- proof-id: pf-8032aa45be57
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
-- Days to New Year's Day after n completed years; Monday = day zero.
def elapsed (n : Nat) := 365*n + n/4 + n/400 - n/100

def byYears : Nat → Nat
 | 0 => 0
 | n+1 => byYears n + (if 4 ∣ n+1 ∧ (¬100 ∣ n+1 ∨ 400 ∣ n+1) then 366 else 365)

theorem countYears (n : Nat) : elapsed n = byYears n := by
 induction n with
 | zero => rfl
 | succ n ih =>
   rw [byYears, ← ih]
   have t4 : (n+1)/4 = n/4 + (if 4 ∣ n+1 then 1 else 0) := by split <;> omega
   have t100 : (n+1)/100 = n/100 + (if 100 ∣ n+1 then 1 else 0) := by split <;> omega
   have t400 : (n+1)/400 = n/400 + (if 400 ∣ n+1 then 1 else 0) := by split <;> omega
   have bound : n/100 ≤ 365*n := by omega
   have cent : 100 ∣ n+1 → 4 ∣ n+1 := fun h => Nat.dvd_trans (by decide : 4 ∣ 100) h
   have quad : 400 ∣ n+1 → 100 ∣ n+1 := fun h => Nat.dvd_trans (by decide : 100 ∣ 400) h
   unfold elapsed
   rw [t4,t100,t400]
   have h0 : n/100 ≤ 365*n + n/4 + n/400 := Nat.le_trans bound (Nat.le_trans (Nat.le_add_right ..) (Nat.le_add_right ..))
   rw [← Nat.sub_add_comm h0]
   by_cases a : 4 ∣ n+1 <;> by_cases b : 100 ∣ n+1 <;> by_cases c : 400 ∣ n+1 <;> simp [a,b,c] <;> omega

def matchesDay (y m d w : Nat) : Bool := valid y m d &&
 decide ((elapsed (y-1) + start y m + d - 1) % 7 = w)

theorem weekday (y m d w : Nat) : matchesDay y m d w = true ↔
  (0 < y ∧ 1 ≤ m ∧ m ≤ 12 ∧ 1 ≤ d ∧ d ≤ lengthOf y m) ∧
  (byYears (y-1) + start y m + d - 1) % 7 = w := by
 rw [matchesDay, Bool.and_eq_true, calendar, decide_eq_true_eq, countYears]
#print axioms weekday
example (y m d w : Nat) : matchesDay y m d w = true ↔ (0 < y ∧ 1 ≤ m ∧ m ≤ 12 ∧ 1 ≤ d ∧ d ≤ lengthOf y m) ∧ (byYears (y-1) + start y m + d - 1) % 7 = w := weekday y m d w
def badDay (y m d w : Nat) := valid y m d && decide ((elapsed (y-1) + start y m + d) % 7 = w)
example : matchesDay 2006 3 10 4 && !badDay 2006 3 10 4 := by decide
-- drop weekday equality
example : valid 2006 3 15 = true := by decide
example : matchesDay 2006 3 8 0 = false := by decide
example : matchesDay 2006 3 8 1 = false := by decide
example : matchesDay 2006 3 8 2 = true := by decide
example : matchesDay 2006 3 8 3 = false := by decide
example : matchesDay 2006 3 8 4 = false := by decide
example : matchesDay 2006 3 8 5 = false := by decide
example : matchesDay 2006 3 8 6 = false := by decide
example : matchesDay 2006 3 8 7 = false := by decide
example : matchesDay 2006 3 10 0 = false := by decide
example : matchesDay 2006 3 10 1 = false := by decide
example : matchesDay 2006 3 10 2 = false := by decide
example : matchesDay 2006 3 10 3 = false := by decide
example : matchesDay 2006 3 10 4 = true := by decide
example : matchesDay 2006 3 10 5 = false := by decide
example : matchesDay 2006 3 10 6 = false := by decide
example : matchesDay 2006 3 10 7 = false := by decide
example : matchesDay 2006 3 12 0 = false := by decide
example : matchesDay 2006 3 12 1 = false := by decide
example : matchesDay 2006 3 12 2 = false := by decide
example : matchesDay 2006 3 12 3 = false := by decide
example : matchesDay 2006 3 12 4 = false := by decide
example : matchesDay 2006 3 12 5 = false := by decide
example : matchesDay 2006 3 12 6 = true := by decide
example : matchesDay 2006 3 12 7 = false := by decide
example : matchesDay 2006 3 13 0 = true := by decide
example : matchesDay 2006 3 13 1 = false := by decide
example : matchesDay 2006 3 13 2 = false := by decide
example : matchesDay 2006 3 13 3 = false := by decide
example : matchesDay 2006 3 13 4 = false := by decide
example : matchesDay 2006 3 13 5 = false := by decide
example : matchesDay 2006 3 13 6 = false := by decide
example : matchesDay 2006 3 13 7 = false := by decide
example : matchesDay 2006 3 14 0 = false := by decide
example : matchesDay 2006 3 14 1 = true := by decide
example : matchesDay 2006 3 14 2 = false := by decide
example : matchesDay 2006 3 14 3 = false := by decide
example : matchesDay 2006 3 14 4 = false := by decide
example : matchesDay 2006 3 14 5 = false := by decide
example : matchesDay 2006 3 14 6 = false := by decide
example : matchesDay 2006 3 14 7 = false := by decide
example : matchesDay 2006 3 15 0 = false := by decide
example : matchesDay 2006 3 15 1 = false := by decide
example : matchesDay 2006 3 15 2 = true := by decide
example : matchesDay 2006 3 15 3 = false := by decide
example : matchesDay 2006 3 15 4 = false := by decide
example : matchesDay 2006 3 15 5 = false := by decide
example : matchesDay 2006 3 15 6 = false := by decide
example : matchesDay 2006 3 15 7 = false := by decide
example : matchesDay 2006 3 16 0 = false := by decide
example : matchesDay 2006 3 16 1 = false := by decide
example : matchesDay 2006 3 16 2 = false := by decide
example : matchesDay 2006 3 16 3 = true := by decide
example : matchesDay 2006 3 16 4 = false := by decide
example : matchesDay 2006 3 16 5 = false := by decide
example : matchesDay 2006 3 16 6 = false := by decide
example : matchesDay 2006 3 16 7 = false := by decide
example : matchesDay 2006 3 17 0 = false := by decide
example : matchesDay 2006 3 17 1 = false := by decide
example : matchesDay 2006 3 17 2 = false := by decide
example : matchesDay 2006 3 17 3 = false := by decide
example : matchesDay 2006 3 17 4 = true := by decide
example : matchesDay 2006 3 17 5 = false := by decide
example : matchesDay 2006 3 17 6 = false := by decide
example : matchesDay 2006 3 17 7 = false := by decide
example : matchesDay 2006 3 18 0 = false := by decide
example : matchesDay 2006 3 18 1 = false := by decide
example : matchesDay 2006 3 18 2 = false := by decide
example : matchesDay 2006 3 18 3 = false := by decide
example : matchesDay 2006 3 18 4 = false := by decide
example : matchesDay 2006 3 18 5 = true := by decide
example : matchesDay 2006 3 18 6 = false := by decide
example : matchesDay 2006 3 18 7 = false := by decide
example : matchesDay 2006 2 29 2 = false := by decide
