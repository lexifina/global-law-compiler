import Std

/-! Exact answers, for every choice of the numbers, to the one-variable questions that `formal/z3/wave` asks at fixed
numbers: when can one value satisfy two limits at once. The files there are instances. What the numbers stand for, and
whether a law says so, is not stated here. glc-prov: method -/

namespace Windows

/-- `hours.smt2`, `F10`, `F11`: a value of the window lies over the limit. -/
theorem over (lo hi c : Int) : (∃ x, lo ≤ x ∧ x ≤ hi ∧ c < x) ↔ lo ≤ hi ∧ c < hi :=
  ⟨fun ⟨x, h⟩ => by omega, fun h => ⟨hi, by omega⟩⟩

/-- `N50`, `N51`: a value of the window reaches the limit. -/
theorem reaches (lo hi c : Int) : (∃ x, lo ≤ x ∧ x ≤ hi ∧ c ≤ x) ↔ lo ≤ hi ∧ c ≤ hi :=
  ⟨fun ⟨x, h⟩ => by omega, fun h => ⟨hi, by omega⟩⟩

/-- `M10` to `M21`: more than one amount and at most the other. -/
theorem between (c hi : Int) : (∃ x, c < x ∧ x ≤ hi) ↔ c < hi :=
  ⟨fun ⟨x, h⟩ => by omega, fun h => ⟨hi, by omega⟩⟩

/-- `N10` to `N41`: two minimums treat some value differently exactly when they are different numbers. -/
theorem minimums (a b : Int) : (∃ x : Int, ¬ (a ≤ x ↔ b ≤ x)) ↔ a ≠ b := by
  refine ⟨fun ⟨x, h⟩ e => h (e ▸ Iff.rfl), fun h => ?_⟩
  rcases Int.lt_or_gt_of_ne h with l | l
  · exact ⟨a, by omega⟩
  · exact ⟨b, by omega⟩

/-- `T1` to `T3`, `Z1`: at least one number and less than the other. -/
theorem classes (a b : Int) : (∃ x, a ≤ x ∧ x < b) ↔ a < b :=
  ⟨fun ⟨x, h⟩ => by omega, fun h => ⟨a, by omega⟩⟩

/-- `F30`, `F31`: a fact that does not depend on the value. -/
theorem fixed (lo hi : Int) (p : Prop) : (∃ x, lo ≤ x ∧ x < hi ∧ p) ↔ lo < hi ∧ p :=
  ⟨fun ⟨x, a, b, h⟩ => ⟨by omega, h⟩, fun ⟨a, h⟩ => ⟨lo, by omega, a, h⟩⟩

/-- `T10`, `T11`: a limit extended by the part already served, at most `k`. -/
theorem extended (c k : Int) (positive : 0 ≤ c) :
    (∃ v x, 0 ≤ v ∧ v ≤ k ∧ v ≤ x ∧ c < x ∧ x ≤ c + v) ↔ 1 ≤ k :=
  ⟨fun ⟨v, x, h⟩ => by omega, fun h => ⟨1, c + 1, by omega⟩⟩

/-- `N60`: a report before `last`, an answer within `d` of it, and a moment after `c` and before the answer.
Rational times, so nothing depends on counting whole hours. -/
theorem late (last d c far : Rat) (h0 : 0 < last) (hd : 0 ≤ d) (hf : c < far) :
    (∃ r a x, 0 ≤ r ∧ r < last ∧ r ≤ a ∧ a ≤ r + d ∧ x ≤ far ∧ c < x ∧ x < a) ↔ c < last + d := by
  constructor
  · rintro ⟨r, a, x, h⟩; grind
  · intro h
    -- a report late enough, and the middle of what is left
    let s := last + d - c
    let r := if last ≤ s / 2 then 0 else last - s / 2
    have hr : 0 ≤ r ∧ r < last ∧ c < r + d := by
      by_cases k : last ≤ s / 2 <;> simp only [r, k, ite_true, ite_false] <;> grind
    let x := if far ≤ (c + (r + d)) / 2 then far else (c + (r + d)) / 2
    refine ⟨r, r + d, x, hr.1, hr.2.1, by grind, by grind, ?_, ?_, ?_⟩ <;>
      by_cases k : far ≤ (c + (r + d)) / 2 <;> simp only [x, k, ite_true, ite_false] <;> grind

/-- `N61`: the same with the report allowed at `last` itself; the condition is unchanged. -/
theorem late_closed (last d c far : Rat) (h0 : 0 ≤ last) (hd : 0 ≤ d) (hf : c < far) :
    (∃ r a x, 0 ≤ r ∧ r ≤ last ∧ r ≤ a ∧ a ≤ r + d ∧ x ≤ far ∧ c < x ∧ x < a) ↔ c < last + d := by
  constructor
  · rintro ⟨r, a, x, h⟩; grind
  · intro h
    by_cases k : far ≤ (c + (last + d)) / 2
    · exact ⟨last, last + d, far, by grind⟩
    · exact ⟨last, last + d, (c + (last + d)) / 2, by grind⟩

/-- `Z8`: between the end `p` of one class and the start `q` of the next, a whole multiple of the unit. With classes
written `p` and `p + u` for a multiple `p`, there is none; one unit more and there is one. -/
theorem gap (p q u : Int) (hu : 0 < u) : (∃ c, p < c ∧ c < q ∧ u ∣ c) ↔ (p / u + 1) * u < q := by
  have e := Int.mul_ediv_add_emod p u
  have l := Int.emod_nonneg p (Int.ne_of_gt hu)
  have m := Int.emod_lt_of_pos p hu
  have k : (p / u + 1) * u = u * (p / u) + u := by rw [Int.add_mul, Int.one_mul, Int.mul_comm]
  constructor
  · rintro ⟨c, a, b, n, rfl⟩
    have : p / u < n := by
      apply Int.lt_of_not_ge; intro h
      have := Int.mul_le_mul_of_nonneg_left h (Int.le_of_lt hu)
      omega
    have := Int.mul_le_mul_of_nonneg_left (show p / u + 1 ≤ n from this) (Int.le_of_lt hu)
    rw [Int.mul_add, Int.mul_one] at this
    omega
  · intro h; exact ⟨_, by omega, h, Int.dvd_mul_left _ _⟩

theorem no_gap (n u : Int) (hu : 0 < u) : ¬ ∃ c, n * u < c ∧ c < n * u + u ∧ u ∣ c := by
  rw [gap _ _ _ hu, Int.mul_ediv_cancel _ (Int.ne_of_gt hu), Int.add_mul, Int.one_mul]; omega

/- The numbers of the files, as instances. -/
example : ¬ ∃ x : Int, 0 ≤ x ∧ x ≤ 24 ∧ 24 < x := by rw [over]; decide
example : ∃ x : Int, 0 ≤ x ∧ x ≤ 25 ∧ 24 < x := by rw [over]; decide
example : ¬ ∃ x : Int, 100000 < x ∧ x ≤ 100000 := by rw [between]; decide
example : ∃ x : Int, ¬ (18 ≤ x ↔ 19 ≤ x) := by rw [minimums]; decide
example : ¬ ∃ x : Int, 16 ≤ x ∧ x < 15 := by rw [classes]; decide
example : ∃ x : Int, 2500000 < x ∧ x < 2500200 ∧ 100 ∣ x := by rw [gap _ _ _ (by decide)]; decide

end Windows
