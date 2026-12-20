/-!
Example formal library entry. Two bands of whole amounts, `[lo₁, hi₁]` and `[lo₂, hi₂]`:
if the second starts more than one unit after the first ends, the amount `hi₁ + 1` is in neither band,
and two bands cover a whole range only if they meet. Reusable for any rule that sets rates, fees or duties by bands.
-/
namespace Contrib.BandGap

/-- An amount is in the band `[lo, hi]`. -/
def InBand (lo hi x : Nat) : Prop := lo ≤ x ∧ x ≤ hi

/-- If the second band starts after `hi₁ + 1`, the amount `hi₁ + 1` is in neither band. -/
theorem gap_witness (lo₁ hi₁ lo₂ hi₂ : Nat) (h : hi₁ + 1 < lo₂) :
    ¬ InBand lo₁ hi₁ (hi₁ + 1) ∧ ¬ InBand lo₂ hi₂ (hi₁ + 1) := by
  unfold InBand
  omega

/-- Two bands that cover every amount from `lo₁` to `hi₂` must meet: the second starts by `hi₁ + 1`. -/
theorem cover_needs_meeting (lo₁ hi₁ lo₂ hi₂ : Nat) (hlo : lo₁ ≤ hi₁ + 1) (hhi : hi₁ + 1 ≤ hi₂)
    (cover : ∀ x, lo₁ ≤ x → x ≤ hi₂ → InBand lo₁ hi₁ x ∨ InBand lo₂ hi₂ x) : lo₂ ≤ hi₁ + 1 := by
  have h := cover (hi₁ + 1) hlo hhi
  unfold InBand at h
  omega

end Contrib.BandGap
