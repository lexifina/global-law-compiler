-- proof-id: pf-94870f649679
/-
  IMPROVER #2 (19 Dec 2026). Improved version of
  B3.Defects_v3.fr_textes_decret_1991_decret_91_155_art_42_7bfd50_overlap_2
  (France, décret n° 91-155 du 6 février 1991, art. 42, notice for dismissed contract staff).
  Original spec: integer YEARS; row 1 «au moins six mois et au plus deux ans» encoded as 0 ≤ x ≤ 2
  (the six-month floor was lost: six months truncated to 0 years) and row 1° «moins de six mois»
  (eight days) omitted, so the spec gave one month's notice to an agent with three months of service.
  Here: all three rows, any unit of seniority (days, months), any thresholds six < two:
  the table covers every seniority, the only overlap is exactly at `two` (two years of service),
  the six-month edge is clean, and the one-word mutant «moins de deux ans» gives a partition.
-/
import WllLemmas.BandEdges
namespace Improver2
open WllLemmas.BandEdges

variable (six two : Int)
/-- 1° «Huit jours pour les agents qui ont moins de six mois de services» -/
def r0 (x : Int) : Prop := x < six
/-- 2° «Un mois pour ceux qui ont au moins six mois et au plus deux ans de services» -/
def r1 (x : Int) : Prop := six ≤ x ∧ x ≤ two
/-- 3° «Deux mois pour ceux qui ont au moins deux ans de services» -/
def r2 (x : Int) : Prop := two ≤ x

/-- every seniority is covered (no gap), for any unit and any thresholds -/
theorem covered (x : Int) : r0 six x ∨ r1 six two x ∨ r2 two x := by
  unfold r0 r1 r2; omega
/-- the six-month edge is clean: 1° and 2° never both apply -/
theorem lower_edge_clean (x : Int) : ¬ (r0 six x ∧ r1 six two x) := by unfold r0 r1; omega
/-- 1° and 3° never both apply -/
theorem outer_disjoint (h : six ≤ two) (x : Int) : ¬ (r0 six x ∧ r2 two x) := by unfold r0 r2; omega
/-- the overlap of 2° and 3° (one month vs two months) is EXACTLY the seniority `two` -/
theorem overlap_exact (h : six ≤ two) (x : Int) : (r1 six two x ∧ r2 two x) ↔ x = two := by
  unfold r1 r2; omega

/-- exact without the hypothesis: the overlap is `two`, and it is there iff the six-month floor is not above `two` -/
theorem overlap_iff_any (x : Int) : (r1 six two x ∧ r2 two x) ↔ x = two ∧ six ≤ two := by unfold r1 r2; omega

/-- concrete instance in months (six = 6, two = 24): minimal pairs -/
theorem pair_23 : r1 6 24 23 ∧ ¬ r2 24 23 := by unfold r1 r2; omega
theorem pair_24 : r1 6 24 24 ∧ r2 24 24 := (overlap_exact 6 24 (by decide) 24).2 rfl
theorem pair_25 : ¬ r1 6 24 25 ∧ r2 24 25 := by unfold r1 r2; omega
theorem pair_5 : r0 6 5 ∧ ¬ r1 6 24 5 := by unfold r0 r1; omega
theorem pair_6 : ¬ r0 6 6 ∧ r1 6 24 6 := by unfold r0 r1; omega
/-- the original encoding (years, row 1 as 0 ≤ x ≤ 2) put 0 years (e.g. three months) in row 2°;
    the law puts three months in 1° only -/
theorem original_floor_wrong : (0 ≤ (0:Int) ∧ (0:Int) ≤ 2) ∧ r0 6 3 ∧ ¬ r1 6 24 3 := by
  unfold r0 r1; omega

/-- mutant «moins de deux ans» in 2°: the scale becomes a partition (scale_clean_iff, [six, two)) -/
theorem mutant_partition (h : six < two) :
    ∀ x, (x < six ∨ mid true false six two x ∨ two ≤ x) ∧ ¬ (mid true false six two x ∧ two ≤ x) :=
  (scale_clean_iff true false six two h).2 ⟨rfl, rfl⟩
/-- as printed («au plus deux ans», closed middle band) the scale is not clean -/
theorem printed_not_clean (h : six < two) :
    ¬ ∀ x, (x < six ∨ mid true true six two x ∨ two ≤ x) ∧ ¬ (mid true true six two x ∧ two ≤ x) :=
  fun hall => by have := (scale_clean_iff true true six two h).1 hall; simp at this

/-- exact: with 2° closed at `two` as printed the scale is clean iff `two` lies below the six-month floor, which the
decree's figures (6 and 24 months) do not satisfy; `mutant_partition` needs no hypothesis -/
theorem printed_clean_iff :
    (∀ x, (x < six ∨ mid true true six two x ∨ two ≤ x) ∧ ¬ (mid true true six two x ∧ two ≤ x)) ↔ two < six := by
  constructor
  · intro h
    have := (h two).2
    simp [mid] at this; omega
  · intro h x
    simp [mid]; omega
theorem mutant_partition_any (x : Int) :
    (x < six ∨ mid true false six two x ∨ two ≤ x) ∧ ¬ (mid true false six two x ∧ two ≤ x) := by
  simp [mid]; omega

end Improver2
#print axioms Improver2.covered
#print axioms Improver2.overlap_exact
#print axioms Improver2.original_floor_wrong
#print axioms Improver2.mutant_partition
#print axioms Improver2.printed_not_clean
#print axioms Improver2.overlap_iff_any
#print axioms Improver2.printed_clean_iff
#print axioms Improver2.mutant_partition_any
