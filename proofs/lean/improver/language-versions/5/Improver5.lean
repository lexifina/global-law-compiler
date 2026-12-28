-- proof-id: pf-07278804da19
import WllLemmas.MisNegatedUnless
/-
IMPROVER #5 (19 Dec 2026). Regulation (EC) No 261/2004, art. 5(1)(c)(i)-(iii) with art. 7(1)-(2).
The first version compared the words of clause (iii) only, as a positive condition, in each language.
This file compares the OUTCOME (compensation, and the least amount payable) built from the whole of art. 5(1)(c)
in each version's own frame, over every case. Units: minutes for all three times. Core Lean only.
-/
namespace Improver5

def wk : Nat := 14 * 24 * 60   -- "two weeks"
def sd : Nat := 7 * 24 * 60    -- "seven days"

/- n: minutes between being informed and the scheduled departure; o: re-routing offered;
    e: minutes the re-route leaves before the scheduled departure (0 if not earlier);
    l: minutes the re-route reaches the final destination after the scheduled arrival (0 if not later). -/

/-- EN (and FR, IT, ES, NL): "... unless (i) at least two weeks ...; or (ii) between two weeks and seven days ...
    depart no more than two hours before ... less than four hours after ...; or (iii) less than seven days ...
    no more than one hour before ... less than two hours after". -/
abbrev exEN (n : Nat) (o : Bool) (e l : Nat) : Prop :=
  wk ≤ n ∨ (sd ≤ n ∧ n ≤ wk ∧ o = true ∧ e ≤ 120 ∧ l < 240) ∨ (n < sd ∧ o = true ∧ e ≤ 60 ∧ l < 120)
abbrev compEN (n : Nat) (o : Bool) (e l : Nat) : Prop := ¬ exEN n o e l

/-- DE "es sei denn ... höchstens vier / höchstens zwei Stunden"; DA "medmindre ... senest";
    PL "chyba że ... najwyżej"; PT "salvo se ... até"; SV "såvida inte ... senast": same frame, at-most bounds. -/
abbrev exDE (n : Nat) (o : Bool) (e l : Nat) : Prop :=
  wk ≤ n ∨ (sd ≤ n ∧ n ≤ wk ∧ o = true ∧ e ≤ 120 ∧ l ≤ 240) ∨ (n < sd ∧ o = true ∧ e ≤ 60 ∧ l ≤ 120)
abbrev compDE (n : Nat) (o : Bool) (e l : Nat) : Prop := ¬ exDE n o e l

/-- CS, its own frame: "mají ... právo na náhradu ..., jestliže i) NEJSOU o zrušení informováni alespoň dva týdny
    ..., NEBO ii) NEJSOU ... informováni ve lhůtě od dvou týdnů do sedmi dnů ... A NENÍ jim nabídnuto přesměrování,
    které by jim umožnilo [R2] ..., NEBO iii) NEJSOU informováni ... ve lhůtě kratší sedmi dnů ... A NENÍ jim
    nabídnuto přesměrování ..., které by jim umožnilo [R3]".  R2, R3 left open: no reading of the time words is assumed. -/
abbrev compCS (R2 R3 : Nat → Nat → Prop) (n : Nat) (o : Bool) (e l : Nat) : Prop :=
  ¬ (wk ≤ n) ∨ (¬ (sd ≤ n ∧ n ≤ wk) ∧ ¬ (o = true ∧ R2 e l)) ∨ (¬ (n < sd) ∧ ¬ (o = true ∧ R3 e l))

/-- The original's clause-level encodings (notice in whole days there; here in minutes). -/
abbrev origA (n e l : Nat) : Prop := n < sd ∧ e ≤ 60 ∧ l < 120
abbrev origB (n e l : Nat) : Prop := n < sd ∧ e ≤ 60 ∧ l ≤ 120

/-! ## 1. EN vs DE group: the exact set of cases where the outcome differs, over every case -/

theorem de_never_grants_more : ∀ n o e l, compDE n o e l → compEN n o e l := by
  intro n o e l; cases o <;> simp [wk, sd] <;> omega

theorem en_de_differ_exactly : ∀ n o e l,
    (compEN n o e l ∧ ¬ compDE n o e l) ↔
    (o = true ∧ n < wk ∧ ((n < sd ∧ e ≤ 60 ∧ l = 120) ∨ (sd ≤ n ∧ e ≤ 120 ∧ l = 240))) := by
  intro n o e l; cases o <;> simp [wk, sd] <;> omega

/-- With an offer and under seven days' notice, the original clause-level separation is exactly the outcome-level one. -/
theorem orig_separation_matches_outcome : ∀ n e l, n < sd →
    ((¬ origA n e l ∧ origB n e l) ↔ (compEN n true e l ∧ ¬ compDE n true e l)) := by
  intro n e l h
  simp only [origA, origB, compEN, exEN, compDE, exDE, wk, sd] at h ⊢
  simp only [true_and]
  omega

/-! ## 2. Minimal pairs (each changes one condition) -/

-- informed 2 days ahead, re-route leaves on time; arrival 119 / 120 / 121 minutes late
theorem p_late119 : ¬ compEN 2880 true 0 119 ∧ ¬ compDE 2880 true 0 119 := by decide
theorem p_late120 : compEN 2880 true 0 120 ∧ ¬ compDE 2880 true 0 120 := by decide
theorem p_late121 : compEN 2880 true 0 121 ∧ compDE 2880 true 0 121 := by decide
-- the same 120 minutes, but informed exactly seven days ahead: clause (ii) applies, no difference
theorem p_notice7d : ¬ compEN sd true 0 120 ∧ ¬ compDE sd true 0 120 := by decide
-- the same 120 minutes, re-route leaves 61 minutes early: both pay
theorem p_early61 : compEN 2880 true 61 120 ∧ compDE 2880 true 61 120 := by decide
-- no re-routing offered: both pay
theorem p_nooffer : compEN 2880 false 0 120 ∧ compDE 2880 false 0 120 := by decide
-- informed two weeks ahead: neither pays
theorem p_twoweeks : ¬ compEN wk true 0 120 ∧ ¬ compDE wk true 0 120 := by decide
-- sibling clause (ii): informed ten days ahead, arrival exactly four hours late, and one minute less
theorem p_sibling_ii_240 : compEN 14400 true 0 240 ∧ ¬ compDE 14400 true 0 240 := by decide
theorem p_sibling_ii_239 : ¬ compEN 14400 true 0 239 ∧ ¬ compDE 14400 true 0 239 := by decide

/-! ## 3. Czech: its own frame grants compensation to everyone informed less than two weeks ahead -/

theorem cs_all_under_two_weeks : ∀ (R2 R3 : Nat → Nat → Prop) n o e l, n < wk → compCS R2 R3 n o e l := by
  intro R2 R3 n o e l h; exact Or.inl (Nat.not_le.mpr h)

/-- Exact, every reading of the time words: the Czech frame pays everyone informed less than two weeks ahead, everyone
without a clause (iii) offer, and everyone informed more than two weeks ahead without a clause (ii) offer. It refuses
only what is left: informed at least two weeks ahead with an offer meeting the words of (iii), and of (ii) too unless
exactly two weeks ahead. -/
theorem cs_iff : ∀ (R2 R3 : Nat → Nat → Prop) n o e l, compCS R2 R3 n o e l ↔
    n < wk ∨ ¬ (o = true ∧ R3 e l) ∨ (wk < n ∧ ¬ (o = true ∧ R2 e l)) := by
  intro R2 R3 n o e l
  have a : ¬ wk ≤ n ↔ n < wk := Nat.not_le
  have b : n < wk ∨ (¬ (sd ≤ n ∧ n ≤ wk) ↔ wk < n) := by simp only [wk, sd]; omega
  have c : n < wk ∨ ¬ n < sd := by simp only [wk, sd]; omega
  simp only [compCS, a]
  by_cases h : n < wk
  · simp [h]
  · have b' := b.resolve_left h
    have c' := c.resolve_left h
    simp only [h, b', c', false_or, not_false_eq_true, true_and]
    exact Or.comm

/-- At the original witness (informed < 7 days, re-route on time, 120 minutes late) Czech pays, like EN, so Czech
    does not belong in the "at most two hours (no compensation)" group, whatever "nejpozději" means. -/
theorem cs_at_witness : ∀ R2 R3 : Nat → Nat → Prop,
    compCS R2 R3 0 true 0 120 ∧ compEN 0 true 0 120 ∧ ¬ compDE 0 true 0 120 := by
  intro R2 R3; exact ⟨cs_all_under_two_weeks R2 R3 _ _ _ _ (by decide), by decide, by decide⟩

/-- A whole region where EN and DE refuse and the Czech frame pays: offered a re-route within the limits. -/
theorem cs_vs_en_region : ∀ (R2 R3 : Nat → Nat → Prop) n e l,
    n < sd → e ≤ 60 → l < 120 → compCS R2 R3 n true e l ∧ ¬ compEN n true e l ∧ ¬ compDE n true e l := by
  intro R2 R3 n e l hn he hl
  refine ⟨cs_all_under_two_weeks R2 R3 n true e l (by simp only [wk, sd] at *; omega), ?_, ?_⟩
  · exact fun h => h (Or.inr (Or.inr ⟨hn, rfl, he, hl⟩))
  · exact fun h => h (Or.inr (Or.inr ⟨hn, rfl, he, Nat.le_of_lt hl⟩))

/-- Informed a month ahead, no re-routing offered: EN and DE refuse (clause (i)), the Czech frame pays
    whenever the offer-dependent words are not met (here: no offer at all). -/
theorem cs_month_no_offer : ∀ R2 R3 : Nat → Nat → Prop,
    compCS R2 R3 43200 false 0 0 ∧ ¬ compEN 43200 false 0 0 ∧ ¬ compDE 43200 false 0 0 := by
  intro R2 R3
  refine ⟨Or.inr (Or.inr ⟨by decide, fun h => Bool.false_ne_true h.1⟩), by decide, by decide⟩

/-- The Czech frame is an instance of the shared mis-negated "unless" pattern (Bool level, every truth value). -/
theorem cs_is_misnegated_unless : ∀ a b r c s : Bool,
    WllLemmas.MisNegatedUnless.misNegated a b r c s = (!a || (!b && !r) || (!c && !s)) ∧
    (WllLemmas.MisNegatedUnless.unlessRule a b r c s = true → WllLemmas.MisNegatedUnless.misNegated a b r c s = true) :=
  fun a b r c s => ⟨rfl, WllLemmas.MisNegatedUnless.weaker a b r c s⟩

/-! ## 4. Consequence: the least amount payable (art. 7(1), 7(2) "may reduce ... by 50 %") -/

/-- dist: 0 = 1500 km or less; 1 = intra-Community over 1500 km or other 1500-3500 km; 2 = all others. -/
def base (dist : Nat) : Nat := if dist = 0 then 250 else if dist = 1 then 400 else 600
def cap (dist : Nat) : Nat := if dist = 0 then 120 else if dist = 1 then 180 else 240
/-- 7(2): arrival "does not exceed ... by two/three/four hours" (DE "nicht später als"): reduction allowed at the cap. -/
def leastPay (comp : Bool) (dist late : Nat) : Nat :=
  if comp then (if late ≤ cap dist then base dist / 2 else base dist) else 0

theorem money_at_120 : ∀ dist : Nat,
    leastPay (decide (compEN 2880 true 0 120)) dist 120 ≥ 125 ∧
    leastPay (decide (compDE 2880 true 0 120)) dist 120 = 0 := by
  intro dist
  have h1 : decide (compEN 2880 true 0 120) = true := by decide
  have h2 : decide (compDE 2880 true 0 120) = false := by decide
  rw [h1, h2]
  refine ⟨?_, rfl⟩
  by_cases h0 : dist = 0
  · simp [leastPay, base, cap, h0]
  · by_cases h1 : dist = 1
    · simp [leastPay, base, cap, h1]
    · simp [leastPay, base, cap, h0, h1]

end Improver5

#print axioms Improver5.de_never_grants_more
#print axioms Improver5.en_de_differ_exactly
#print axioms Improver5.cs_month_no_offer
#print axioms Improver5.p_late120
#print axioms Improver5.orig_separation_matches_outcome
#print axioms Improver5.cs_at_witness
#print axioms Improver5.cs_vs_en_region
#print axioms Improver5.money_at_120
#print axioms Improver5.p_sibling_ii_240
#print axioms Improver5.cs_is_misnegated_unless
#print axioms Improver5.cs_iff
