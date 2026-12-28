import Week
import NatCore
/-!
# Faults of a written date, with the reason

`WrongWeekday y m d w r`: the date exists and falls on weekday `r`, not on the printed `w` (Monday = 0 … Sunday = 6).
`NoSuchDate y m d n`: the month exists and has `n` days, and the printed day is 0 or above `n`.
Both are decided by a checker proved sound and complete for every input. Encoded: the printed numbers and the Gregorian
calendar. Not encoded: which part of the printed date is the slip.
-/
namespace DateFaults

/-- The printed date is a real one (Gregorian, any year from 1). -/
def Real (y m d : Nat) : Prop := 0 < y ∧ 1 ≤ m ∧ m ≤ 12 ∧ 1 ≤ d ∧ d ≤ lengthOf y m

/-- The weekday of a real date: days since Monday 1 January of year 1, modulo 7. -/
def dayName (y m d : Nat) : Nat := (byYears (y - 1) + start y m + d - 1) % 7

structure WrongWeekday (y m d w r : Nat) : Prop where
  real : Real y m d
  day : dayName y m d = r
  differs : r ≠ w

def chkWeekday (y m d w r : Nat) : Bool := matchesDay y m d r && !Nat.beq r w

theorem wrongWeekday_iff (y m d w r : Nat) : WrongWeekday y m d w r ↔ chkWeekday y m d w r = true := by
  have e : chkWeekday y m d w r = true ↔ matchesDay y m d r = true ∧ r ≠ w := by
    unfold chkWeekday; rw [Bool.and_eq_true]
    cases h : Nat.beq r w
    · simp [Nat.ne_of_beq_eq_false h]
    · simp [Nat.eq_of_beq_eq_true h]
  rw [e, weekday]
  exact ⟨fun h => ⟨⟨h.real, h.day⟩, h.differs⟩, fun h => ⟨h.1.1, h.1.2, h.2⟩⟩

theorem wrongWeekday {y m d w r : Nat} (h : chkWeekday y m d w r = true) : WrongWeekday y m d w r :=
  (wrongWeekday_iff ..).mpr h

/-- The printed weekday is refuted: the date is not a real date falling on `w`. -/
theorem WrongWeekday.refutes {y m d w r : Nat} (h : WrongWeekday y m d w r) :
    ¬ ((0 < y ∧ 1 ≤ m ∧ m ≤ 12 ∧ 1 ≤ d ∧ d ≤ lengthOf y m) ∧ (byYears (y - 1) + start y m + d - 1) % 7 = w) :=
  fun k => h.differs (h.day.symm.trans k.2)

structure NoSuchDate (y m d n : Nat) : Prop where
  month : 0 < y ∧ 1 ≤ m ∧ m ≤ 12
  length : lengthOf y m = n
  outside : d = 0 ∨ n < d

def chkDate (y m d n : Nat) : Bool :=
  Nat.blt 0 y && Nat.ble 1 m && Nat.ble m 12 && Nat.beq (lengthOf y m) n && (Nat.beq d 0 || Nat.blt n d)

theorem noSuchDate_iff (y m d n : Nat) : NoSuchDate y m d n ↔ chkDate y m d n = true := by
  simp only [chkDate, Bool.and_eq_true, Bool.or_eq_true, Nat.blt_eq, Nat.ble_eq, Nat.beq_eq]
  exact ⟨fun h => ⟨⟨⟨⟨h.month.1, h.month.2.1⟩, h.month.2.2⟩, h.length⟩, h.outside⟩,
    fun h => ⟨⟨h.1.1.1.1, h.1.1.1.2, h.1.1.2⟩, h.1.2, h.2⟩⟩

theorem noSuchDate {y m d n : Nat} (h : chkDate y m d n = true) : NoSuchDate y m d n := (noSuchDate_iff ..).mpr h

theorem NoSuchDate.refutes {y m d n : Nat} (h : NoSuchDate y m d n) :
    ¬ (0 < y ∧ 1 ≤ m ∧ m ≤ 12 ∧ 1 ≤ d ∧ d ≤ lengthOf y m) := by
  rintro ⟨_, _, _, h1, h2⟩; rw [h.length] at h2; rcases h.outside with h | h <;> omega

/-- The two calendar rules in this library agree (`Juris.monthDays`, `lengthOf` of `Week`). -/
theorem monthDays_eq {y m : Nat} (_ : 1 ≤ m) (_ : m ≤ 12) : Juris.monthDays y m = lengthOf y m := by
  have l : Juris.leap y ↔ (4 ∣ y ∧ (¬100 ∣ y ∨ 400 ∣ y)) := by
    simp only [Juris.leap, Nat.dvd_iff_mod_eq_zero]; omega
  simp [Juris.monthDays, lengthOf, l]

theorem NoSuchDate.notGreg {y m d n : Nat} (h : NoSuchDate y m d n) : ¬ Juris.greg y m d := by
  rintro ⟨_, _, h1, h2, h3, h4⟩
  rw [monthDays_eq h1 h2, h.length] at h4; rcases h.outside with h | h <;> omega

theorem NoSuchDate.short {y m d n : Nat} (h : NoSuchDate y m d n) (h0 : d ≠ 0) : Juris.monthDays y m < d := by
  rw [monthDays_eq h.month.2.1 h.month.2.2, h.length]; rcases h.outside with h | h <;> omega

/-! Controls: a right weekday, a wrong stated weekday and a real date are refused. -/
example : chkWeekday 2003 3 23 6 6 = false := by decide   -- 23 March 2003 was a Sunday, as printed
example : chkWeekday 2003 3 23 1 2 = false := by decide   -- and not a Wednesday
example : WrongWeekday 2003 3 23 1 6 := wrongWeekday (by decide)
example : ¬ NoSuchDate 2000 2 29 29 := by rw [noSuchDate_iff]; decide
example : ¬ NoSuchDate 1900 2 29 29 := by rw [noSuchDate_iff]; decide   -- 28 days: the stated length must be right
example : NoSuchDate 1900 2 29 28 := noSuchDate (by decide)

end DateFaults
