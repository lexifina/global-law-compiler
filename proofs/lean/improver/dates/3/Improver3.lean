-- proof-id: pf-a1930db4414d
/-
  IMPROVER #3 (19 Dec 2026). Strengthened version of FY.Scan.wd_2cab82af1ab9
  (Netherlands, Dordrecht, Participatieverordening gemeente Dordrecht, CVDR756780, preamble:
  «gezien het voorstel van het college van Burgemeester en Wethouders van dinsdag 18 december 2025»).
  Original: ¬(valid ∧ dayNumber % 7 = 1) for 18-12-2025, relative to the spec in Week.lean
  (day number = byYears (y-1) + start y m + d - 1, Monday = 0). That spec is internally checked
  (month boundaries, leap-year count) but two steps were trusted: (i) that consecutive calendar days
  get consecutive day numbers across month and year ends, and (ii) the anchor "day 0 is a Monday".
  Here: (i) proved for every valid date; (ii) tested on independently known dates spanning
  century rules; the printed date has exactly one weekday (Thursday); minimal pairs.
-/
import Week
namespace Improver3

/-- the spec's day number (as in the FY.Scan theorems) -/
def D (y m d : Nat) : Nat := byYears (y-1) + start y m + d - 1

/-- (i) next day inside a month -/
theorem succ_in_month (y m d : Nat) (h : 1 ≤ d) : D y m (d+1) = D y m d + 1 := by
  unfold D; omega
/-- (i) last day of month m (1..11) → first day of month m+1 -/
theorem succ_month_end_any (y m : Nat) (h1 : 1 ≤ m) (h2 : m ≤ 12) :
    D y (m+1) 1 = D y m (lengthOf y m) + 1 := by
  have hb := boundaries y m h1 h2
  have hl : 1 ≤ lengthOf y m := by unfold lengthOf; split <;> (try split) <;> omega
  unfold D; rw [hb]; omega
theorem succ_month_end (y m : Nat) (h1 : 1 ≤ m) (h2 : m < 12) :
    D y (m+1) 1 = D y m (lengthOf y m) + 1 := succ_month_end_any y m h1 (Nat.le_of_lt h2)
/-- (i) 31 December of year n+1 → 1 January of year n+2 (every year from 1) -/
theorem succ_year_end (n : Nat) : D (n+2) 1 1 = D (n+1) 12 31 + 1 := by
  have l : ((n+1) % 400 = 0 ∨ (n+1) % 4 = 0 ∧ (n+1) % 100 ≠ 0) ↔
      (4 ∣ n+1 ∧ (¬100 ∣ n+1 ∨ 400 ∣ n+1)) := by
    simp only [Nat.dvd_iff_mod_eq_zero]; omega
  have e1 : D (n+2) 1 1 = byYears (n+1) := by simp [D, start, offset]
  have e2 : D (n+1) 12 31 = byYears n + start (n+1) 12 + 30 := by simp [D]
  rw [e1, e2, byYears]
  unfold start offset
  by_cases b : (4 ∣ n+1 ∧ (¬100 ∣ n+1 ∨ 400 ∣ n+1))
  · have b' := l.2 b; simp [b, b']
  · have b' : ¬ ((n+1) % 400 = 0 ∨ (n+1) % 4 = 0 ∧ (n+1) % 100 ≠ 0) := fun x => b (l.1 x)
    simp only [b, b', ite_false]; simp

/-- (ii) anchors (0 = Monday … 6 = Sunday), independently known dates across the century rules -/
theorem anchors :
    matchesDay 1582 10 15 4 = true ∧   -- first Gregorian day, a Friday
    matchesDay 1900 3 1 3 = true ∧     -- 1900 not leap: 1 March 1900, a Thursday
    matchesDay 2000 3 1 2 = true ∧     -- 2000 leap (400 rule): 1 March 2000, a Wednesday
    matchesDay 2000 1 1 5 = true ∧     -- a Saturday
    matchesDay 1969 7 20 6 = true ∧    -- a Sunday
    matchesDay 2001 9 11 1 = true ∧    -- a Tuesday
    matchesDay 2025 12 25 3 = true     -- Christmas 2025, a Thursday
  := by decide

/-- the printed date has exactly one weekday, Thursday (3); «dinsdag» (1) is not it -/
theorem printed_date_weekday (w : Nat) : matchesDay 2025 12 18 w = true ↔ w = 3 := by
  rw [weekday]
  have hm := (weekday 2025 12 18 3).mp (by decide)
  have hv := hm.1
  have hd := hm.2
  constructor
  · rintro ⟨_, h⟩; omega
  · intro h; exact ⟨hv, by omega⟩

/-- minimal pairs: one token changed -/
theorem pairs :
    matchesDay 2025 12 18 1 = false ∧  -- as printed: dinsdag 18 december 2025
    matchesDay 2025 12 18 3 = true ∧   -- weekday changed: donderdag 18 december 2025
    matchesDay 2025 12 16 1 = true ∧   -- day changed: dinsdag 16 december 2025
    matchesDay 2025 12 23 1 = true     -- day changed: dinsdag 23 december 2025
  := by decide

end Improver3
#print axioms Improver3.succ_in_month
#print axioms Improver3.succ_month_end
#print axioms Improver3.succ_year_end
#print axioms Improver3.anchors
#print axioms Improver3.printed_date_weekday
#print axioms Improver3.pairs
