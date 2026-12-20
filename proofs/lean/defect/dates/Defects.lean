-- proof-id: pf-b094319466b8
/-
  Deadlines.Defects (check "deadlines", 17 Dec 2026): DEFECT THEOREMS. Each procedure below is the
  clash the proved checker named (Run.m_p000 / m_p002 / m_p004), cut to the named periods, re-proved
  here directly from PeriodHolds by omega (independent of the checker). Bounds read from the words
  (data/procs.json: sha256 + byte spans) and matched by the blind reader dlblind1.
  Day numbers are whole days; weekday of day n is n % 7 with 0 = Monday (Int.emod).
-/
import Proof
namespace Deadlines.Defects
open Deadlines

/-- France. 0 dissolution, 1 decree convoking electors published, 2 polling day.
  Constitution art. 12 al. 2 (20..40 days after the dissolution); Code électoral L173 al. 1 (the 7th
  Sunday after the decree: 43..49 days, every weekday inside); the decree is not before the dissolution. -/
def frD : List Period := [⟨0, 2, some ⟨20, false⟩, some ⟨40, false⟩⟩, ⟨1, 2, some ⟨43, false⟩, some ⟨49, false⟩⟩,
  ⟨0, 1, some ⟨0, false⟩, none⟩]
theorem fr_L173_vs_art12 : ¬ ∃ t : Nat → Int, ∀ p ∈ frD, PeriodHolds t p := by
  rintro ⟨t, ht⟩
  have h0 := ht ⟨0, 2, some ⟨20, false⟩, some ⟨40, false⟩⟩ (by simp [frD])
  have h1 := ht ⟨1, 2, some ⟨43, false⟩, some ⟨49, false⟩⟩ (by simp [frD])
  have h2 := ht ⟨0, 1, some ⟨0, false⟩, none⟩ (by simp [frD])
  simp [PeriodHolds, meetsLow, meetsHigh] at h0 h1 h2; omega

/-- Germany, Act alone. 0 dissolution, 1 polling day, 2 the step limited by the Act.
  GG Art. 39(1) s. 4 (within 60 days); BWahlG § 18(2) (97th day before), § 18(4) (79th), § 19 (69th);
  no step of the snap election before the dissolution. Cured in the text: § 52(3) + BWahlGFristAbkV 2024. -/
def deD (n : Int) : List Period := [⟨0, 1, none, some ⟨60, false⟩⟩, ⟨1, 2, none, some ⟨-n, false⟩⟩,
  ⟨0, 2, some ⟨0, false⟩, none⟩]
theorem de_act_vs_gg39 (n : Int) (hn : 60 < n) : ¬ ∃ t : Nat → Int, ∀ p ∈ deD n, PeriodHolds t p := by
  rintro ⟨t, ht⟩
  have h0 := ht ⟨0, 1, none, some ⟨60, false⟩⟩ (by simp [deD])
  have h1 := ht ⟨1, 2, none, some ⟨-n, false⟩⟩ (by simp [deD])
  have h2 := ht ⟨0, 2, some ⟨0, false⟩, none⟩ (by simp [deD])
  simp [PeriodHolds, meetsLow, meetsHigh] at h0 h1 h2; omega
theorem de_18_2 : ¬ ∃ t : Nat → Int, ∀ p ∈ deD 97, PeriodHolds t p := de_act_vs_gg39 97 (by decide)
theorem de_18_4 : ¬ ∃ t : Nat → Int, ∀ p ∈ deD 79, PeriodHolds t p := de_act_vs_gg39 79 (by decide)
theorem de_19 : ¬ ∃ t : Nat → Int, ∀ p ∈ deD 69, PeriodHolds t p := de_act_vs_gg39 69 (by decide)
/-- clean twin: the 2024 Ordinance's 47th day fits (polling 47 days after the dissolution) -/
theorem de_ordinance_fits : ∃ t : Nat → Int, ∀ p ∈ deD 47, PeriodHolds t p :=
  ⟨fun i => if i = 1 then 47 else 0, by
    intro p hp; simp [deD] at hp; rcases hp with rfl | rfl | rfl <;> simp [PeriodHolds, meetsLow, meetsHigh]⟩

/-- Romania. 0 dissolution, 1 government decision on the date published, 2 polling day.
  Constitution art. 63(2) (within 3 months: `m` days); Law 208/2015 art. 6(2) (date published at least
  `n` days before polling); the decision is not before the dissolution. -/
def roD (m n : Int) : List Period := [⟨0, 2, none, some ⟨m, false⟩⟩, ⟨2, 1, none, some ⟨-n, false⟩⟩,
  ⟨0, 1, some ⟨0, false⟩, none⟩]
theorem ro_window (m n : Int) (t : Nat → Int) (ht : ∀ p ∈ roD m n, PeriodHolds t p) :
    n ≤ t 2 - t 0 ∧ t 2 - t 0 ≤ m := by
  have h0 := ht ⟨0, 2, none, some ⟨m, false⟩⟩ (by simp [roD])
  have h1 := ht ⟨2, 1, none, some ⟨-n, false⟩⟩ (by simp [roD])
  have h2 := ht ⟨0, 1, some ⟨0, false⟩, none⟩ (by simp [roD])
  simp [PeriodHolds, meetsLow, meetsHigh] at h0 h1 h2; omega
/-- a dissolution whose 3 months are 89 days (e.g. 1 Feb -> 1 May, non-leap year): no polling day at all -/
theorem ro_89 : ¬ ∃ t : Nat → Int, ∀ p ∈ roD 89 90, PeriodHolds t p := by
  rintro ⟨t, ht⟩; have := ro_window 89 90 t ht; omega
/-- Law 208/2015 art. 6(1): polling only on a Sunday (weekday 6). With the MOST generous readings
  (3 months = 92 days, art. 116 count = 89 days of notice), a dissolution on a Wednesday (2), Thursday (3)
  or Friday (4) leaves no lawful polling day. -/
theorem ro_sunday (w : Int) (hw : w = 2 ∨ w = 3 ∨ w = 4) :
    ¬ ∃ t : Nat → Int, (∀ p ∈ roD 92 89, PeriodHolds t p) ∧ t 0 % 7 = w ∧ t 2 % 7 = 6 := by
  rintro ⟨t, ht, hd, he⟩; have := ro_window 92 89 t ht; omega
/-- the literal 90-day count adds Tuesday -/
theorem ro_sunday_tue : ¬ ∃ t : Nat → Int, (∀ p ∈ roD 92 90, PeriodHolds t p) ∧ t 0 % 7 = 1 ∧ t 2 % 7 = 6 := by
  rintro ⟨t, ht, hd, he⟩; have := ro_window 92 90 t ht; omega
/-- clean twins: dissolution on a Tuesday (generous count) or a Monday (literal) has a lawful Sunday -/
theorem ro_twin_tue : ∃ t : Nat → Int, (∀ p ∈ roD 92 89, PeriodHolds t p) ∧ t 0 % 7 = 1 ∧ t 2 % 7 = 6 :=
  ⟨fun i => if i = 2 then 90 else 1, by
    refine ⟨?_, by decide, by decide⟩
    intro p hp; simp [roD] at hp; rcases hp with rfl | rfl | rfl <;> simp [PeriodHolds, meetsLow, meetsHigh]⟩
theorem ro_twin_mon : ∃ t : Nat → Int, (∀ p ∈ roD 92 90, PeriodHolds t p) ∧ t 0 % 7 = 0 ∧ t 2 % 7 = 6 :=
  ⟨fun i => if i = 2 then 90 else 0, by
    refine ⟨?_, by decide, by decide⟩
    intro p hp; simp [roD] at hp; rcases hp with rfl | rfl | rfl <;> simp [PeriodHolds, meetsLow, meetsHigh]⟩

end Deadlines.Defects
