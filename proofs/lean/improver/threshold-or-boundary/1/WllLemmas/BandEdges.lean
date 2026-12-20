-- proof-id: pf-29b436aa4e52
/-
  WllLemmas.BandEdges (IMPROVER, 19 Dec 2026). General lemmas for threshold tables
  ("below a" / "above b", "at most a" / "at least b", three-band scales), used to strengthen the
  band-table gap and overlap proofs (B3Bands Gap/Overlap) from one witness to the exact set of
  affected inputs, and to test edge mutants. Standard axioms only, no sorry; Lean 4.35.0, core (omega).
  Used by: IMPROVER #1.
-/
namespace WllLemmas.BandEdges

/-- Rows "x < a" and "x > b": an input is in neither row exactly when a ≤ x ≤ b
    (the whole gap, not one witness). -/
theorem uncovered_iff (a b x : Int) : (¬ x < a ∧ ¬ b < x) ↔ (a ≤ x ∧ x ≤ b) := by omega

/-- Rows "fewer than a" / "more than a" (same number, both strict): the gap is exactly {a}. -/
theorem strict_pair_gap_exact (a x : Int) : (¬ x < a ∧ ¬ a < x) ↔ x = a := by omega

/-- Making either edge inclusive ("a or more" / "at least a") closes a strict pair: every input is covered. -/
theorem inclusive_upper_closes (a x : Int) : x < a ∨ a ≤ x := by omega
theorem inclusive_lower_closes (a x : Int) : x ≤ a ∨ a < x := by omega

/-- Rows "x ≤ a" and "x ≥ b": both apply exactly when b ≤ x ≤ a (the whole overlap). -/
theorem overlap_iff (a b x : Int) : (x ≤ a ∧ b ≤ x) ↔ (b ≤ x ∧ x ≤ a) := by omega

/-- Rows "at most a" / "at least a": the overlap is exactly {a}. -/
theorem closed_pair_overlap_exact (a x : Int) : (x ≤ a ∧ a ≤ x) ↔ x = a := by omega

/-- Middle band of a three-band scale "< lo" / "lo..hi" / "≥ hi"; `loIn`/`hiIn`: whether the
    middle band includes lo / hi (the readings of "between lo and hi"). -/
def mid (loIn hiIn : Bool) (lo hi x : Int) : Prop :=
  (if loIn = true then lo ≤ x else lo < x) ∧ (if hiIn = true then x ≤ hi else x < hi)

/-- With lo < hi, the scale "< lo" / middle / "≥ hi" covers every input with no overlap between the
    middle and top bands iff the middle band is half-open [lo, hi): including hi overlaps at hi,
    excluding lo leaves a gap at lo. -/
theorem scale_clean_iff (loIn hiIn : Bool) (lo hi : Int) (h : lo < hi) :
    (∀ x, (x < lo ∨ mid loIn hiIn lo hi x ∨ hi ≤ x) ∧ ¬ (mid loIn hiIn lo hi x ∧ hi ≤ x)) ↔
      (loIn = true ∧ hiIn = false) := by
  constructor
  · intro hall
    cases loIn <;> cases hiIn
    · have := (hall lo).1; simp [mid] at this; omega
    · have := (hall lo).1; simp [mid] at this; omega
    · exact ⟨rfl, rfl⟩
    · have := (hall hi).2; simp [mid] at this; omega
  · rintro ⟨rfl, rfl⟩ x
    simp [mid]; omega

end WllLemmas.BandEdges
#print axioms WllLemmas.BandEdges.uncovered_iff
#print axioms WllLemmas.BandEdges.scale_clean_iff
