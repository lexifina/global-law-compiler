-- proof-id: pf-fa2a2207f04c
/-
  IMPROVER #1 (19 Dec 2026). Strengthened version of
  B3.Defects_v3.be_arrete_emploi_travail_concertation_sociale_2004_8bb187_gap_50
  (Belgium, AR 4 May 2004, CCT 7 July 2003, CP 111, delegation statute, art. 19).
  Original: one witness (50) of "∃ v, no row applies", French text only.
  Here: (1) the gap is EXACTLY {50}, for every non-negative head count, in BOTH official versions;
  (2) the versions encode the same rows (the gap is not a translation artefact);
  (3) minimal pairs: 49 / 50 / 51, and the one-word mutants "au moins 50" / "50 ou moins" close it;
  (4) adjacent clause (seniority scale inside row 2): defect-free only under the half-open reading of
      "entre 10 et 20"; the Dutch "20 jaar anciënniteit telt" admits the French "20 ans et plus" reading,
      so no proven language divergence there.
-/
import WllLemmas.BandEdges
import WllLemmas.Versions
namespace Improver1
open WllLemmas.BandEdges

/-- fr: «Dans les établissements occupant moins de 50 travailleurs» → one year's gross pay -/
def frRow1 (x : Int) : Prop := x < 50
/-- fr: «Dans les établissements occupant plus de 50 travailleurs» → 2–4 years' gross pay -/
def frRow2 (x : Int) : Prop := 50 < x
/-- nl: «In de ondernemingen met minder dan 50 werknemers» -/
def nlRow1 (x : Int) : Prop := x < 50
/-- nl: «In de ondernemingen met meer dan 50 werknemers» -/
def nlRow2 (x : Int) : Prop := 50 < x

/-- (1) the uncovered head counts are exactly {50}, French version, whole domain -/
theorem gap_exact_fr (x : Int) : (¬ frRow1 x ∧ ¬ frRow2 x) ↔ x = 50 :=
  strict_pair_gap_exact 50 x
/-- (1) same in the Dutch version -/
theorem gap_exact_nl (x : Int) : (¬ nlRow1 x ∧ ¬ nlRow2 x) ↔ x = 50 :=
  strict_pair_gap_exact 50 x
/-- (2) the two official versions give the same rows for every head count. True by the encoding: "minder dan 50" and
"meer dan 50" were read as the same two strict comparisons as the French; the reading is the content, not the proof -/
theorem versions_same (x : Int) : (frRow1 x ↔ nlRow1 x) ∧ (frRow2 x ↔ nlRow2 x) := ⟨Iff.rfl, Iff.rfl⟩
/-- the rows never overlap (so the only defect is the gap) -/
theorem rows_disjoint (x : Int) : ¬ (frRow1 x ∧ frRow2 x) := by unfold frRow1 frRow2; omega

/-- (3) minimal pairs: 49 → row 1 only, 51 → row 2 only, 50 → neither -/
theorem pair_49 : frRow1 49 ∧ ¬ frRow2 49 := by unfold frRow1 frRow2; omega
theorem pair_51 : ¬ frRow1 51 ∧ frRow2 51 := by unfold frRow1 frRow2; omega
theorem pair_50 : ¬ frRow1 50 ∧ ¬ frRow2 50 := (gap_exact_fr 50).2 rfl
/-- mutant "au moins 50" for row 2 closes the gap: every head count is covered -/
theorem mutant_atleast_closes (x : Int) : frRow1 x ∨ 50 ≤ x := inclusive_upper_closes 50 x
/-- mutant "50 ou moins" for row 1 closes the gap -/
theorem mutant_atmost_closes (x : Int) : x ≤ 50 ∨ frRow2 x := inclusive_lower_closes 50 x

/-- (4) seniority scale inside row 2 (fr): «moins de 10 ans» / «entre 10 et 20 ans» / «20 ans et plus».
    Clean (no gap, no overlap) iff "entre 10 et 20" is read as [10, 20). -/
theorem seniority_clean_iff (loIn hiIn : Bool) :
    (∀ s, (s < 10 ∨ mid loIn hiIn 10 20 s ∨ 20 ≤ s) ∧ ¬ (mid loIn hiIn 10 20 s ∧ 20 ≤ s)) ↔
      (loIn = true ∧ hiIn = false) :=
  scale_clean_iff loIn hiIn 10 20 (by decide)

/-- nl last band «4 jaar wanneer hij 20 jaar anciënniteit telt»: narrowest faithful reading s = 20,
    widest s ≥ 20; fr «20 ans d'ancienneté et plus»: s ≥ 20 (lo = hi). They share a faithful reading,
    so no language divergence is proved there. -/
def nlLo (s : Nat) : Bool := s == 20
def nlHi (s : Nat) : Bool := decide (20 ≤ s)
def frBand (s : Nat) : Bool := decide (20 ≤ s)
theorem seniority_versions_share_reading :
    WllLemmas.Versions.Faithful nlLo nlHi frBand ∧ WllLemmas.Versions.Faithful frBand frBand frBand := by
  refine ⟨fun s => ⟨fun h => ?_, fun h => h⟩, fun s => ⟨id, id⟩⟩
  simp only [nlLo, frBand, beq_iff_eq, decide_eq_true_eq] at h ⊢; omega

end Improver1
#print axioms Improver1.gap_exact_fr
#print axioms Improver1.gap_exact_nl
#print axioms Improver1.mutant_atleast_closes
#print axioms Improver1.seniority_clean_iff
#print axioms Improver1.seniority_versions_share_reading
