import AttacksE
namespace RuleSpan.Editor.Controls
-- Dropping E05 membership allows a stale scalar offset past EOF or an old byte count.
def stale : Hit := ⟨⟨1,1⟩,⟨4,4⟩,f⟩
theorem missingPremise : stale ∉ emit origin sample ∧
    (splitAt? s (locate s stale.hi)).map (fun a => cursor a.1) ≠ some stale.hi := by decide
-- In E06 the RHS checks are conclusions on one reading and premises in reverse.
theorem nonmember : stale ∉ emit origin sample ∧ p ∈ index zero s ∧
    ¬ before p (locate s stale.lo) ∧ before p (locate s stale.hi) ∧ owner sample p ≠ some stale := by
  unfold before; decide
theorem interior : h ∈ emit origin sample ∧ gap ∉ index zero s ∧
    ¬ before gap (locate s h.lo) ∧ before gap (locate s h.hi) ∧ owner sample gap ≠ some h := by
  unfold before; decide
theorem prior : h ∈ emit origin sample ∧ zero ∈ index zero s ∧
    before zero (locate s h.lo) ∧ before zero (locate s h.hi) ∧ owner sample zero ≠ some h := by
  unfold before; decide
theorem later : h ∈ emit origin sample ∧ stop ∈ index zero s ∧
    ¬ before stop (locate s h.lo) ∧ ¬ before stop (locate s h.hi) ∧ owner sample stop ≠ some h := by
  unfold before; decide
end RuleSpan.Editor.Controls
