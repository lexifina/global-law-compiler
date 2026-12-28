-- proof-id: pf-29b436aa4e52
import WllLemmas.BandEdges
/-! The shared lemmas of `proofs/lean/lib/WllLemmas/BandEdges.lean`, restated; the proofs are there. -/
namespace BandEdgesResults
open WllLemmas.BandEdges

/-- Rows "x < a" and "x > b": an input is in neither row exactly when a ≤ x ≤ b
    (the whole gap, not one witness). -/
theorem uncovered_iff (a b x : Int) : (¬ x < a ∧ ¬ b < x) ↔ (a ≤ x ∧ x ≤ b) := by
  first | exact WllLemmas.BandEdges.uncovered_iff | (apply WllLemmas.BandEdges.uncovered_iff <;> assumption)

/-- Rows "fewer than a" / "more than a" (same number, both strict): the gap is exactly {a}. -/
theorem strict_pair_gap_exact (a x : Int) : (¬ x < a ∧ ¬ a < x) ↔ x = a := by
  first | exact WllLemmas.BandEdges.strict_pair_gap_exact | (apply WllLemmas.BandEdges.strict_pair_gap_exact <;> assumption)

/-- Making either edge inclusive ("a or more" / "at least a") closes a strict pair: every input is covered. -/
theorem inclusive_upper_closes (a x : Int) : x < a ∨ a ≤ x := by
  first | exact WllLemmas.BandEdges.inclusive_upper_closes | (apply WllLemmas.BandEdges.inclusive_upper_closes <;> assumption)

/-- Rows "x ≤ a" and "x ≥ b": both apply exactly when b ≤ x ≤ a (the whole overlap). -/
theorem overlap_iff (a b x : Int) : (x ≤ a ∧ b ≤ x) ↔ (b ≤ x ∧ x ≤ a) := by
  first | exact WllLemmas.BandEdges.overlap_iff | (apply WllLemmas.BandEdges.overlap_iff <;> assumption)

/-- Rows "at most a" / "at least a": the overlap is exactly {a}. -/
theorem closed_pair_overlap_exact (a x : Int) : (x ≤ a ∧ a ≤ x) ↔ x = a := by
  first | exact WllLemmas.BandEdges.closed_pair_overlap_exact | (apply WllLemmas.BandEdges.closed_pair_overlap_exact <;> assumption)

/-- With lo < hi, the scale "< lo" / middle / "≥ hi" covers every input with no overlap between the
    middle and top bands iff the middle band is half-open [lo, hi): including hi overlaps at hi,
    excluding lo leaves a gap at lo. -/
theorem scale_clean_iff (loIn hiIn : Bool) (lo hi : Int) (h : lo < hi) :
    (∀ x, (x < lo ∨ mid loIn hiIn lo hi x ∨ hi ≤ x) ∧ ¬ (mid loIn hiIn lo hi x ∧ hi ≤ x)) ↔
      (loIn = true ∧ hiIn = false) := by
  first | exact WllLemmas.BandEdges.scale_clean_iff | (apply WllLemmas.BandEdges.scale_clean_iff <;> assumption)

end BandEdgesResults

#print axioms BandEdgesResults.uncovered_iff
#print axioms BandEdgesResults.strict_pair_gap_exact
#print axioms BandEdgesResults.inclusive_upper_closes
#print axioms BandEdgesResults.overlap_iff
#print axioms BandEdgesResults.closed_pair_overlap_exact
#print axioms BandEdgesResults.scale_clean_iff
