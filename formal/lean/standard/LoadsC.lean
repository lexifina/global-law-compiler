import Separate
namespace RuleSpan.Compare

theorem topCost (f : Fraction) (b : Nat) : weight f b b ≤ b+1 := by
  cases s : f.sense <;> simp [weight,s] <;> split <;> first | omega | (split <;> omega)

/- Distinct from the fixed-cap test: on a sound cut the sentinel b+1
   itself is an admissible input of the arithmetic predicate. -/
theorem price {f : Fraction} (hf : SoundCut f) (b v : Nat) :
    f.applies v b = true ↔ weight f b b ≤ v := by
  have p := hf.1
  have t := Nat.mul_le_mul_left b hf.2
  by_cases h : v ≤ b
  · have test (n : Nat) : (n-1)/f.denominator < v ↔ n-1 < v*f.denominator :=
      Nat.div_lt_iff_lt_mul p
    cases s : f.sense <;> simp [weight,Fraction.applies,s,Nat.ne_of_gt p]
    · have := test (b*f.numerator+1);simp at this;omega
    · have := test (b*f.numerator);split <;> omega
  · have lt := Nat.mul_lt_mul_of_pos_right (Nat.lt_of_not_le h) p
    have := topCost f b
    cases s : f.sense <;> simp [Fraction.applies,s] <;> omega

theorem band (xs ys : List Piece) (w : Poll) : separates xs ys w ↔
    0 < w.base ∧ weight (compile xs) w.base w.base ≤ w.votes ∧
     w.votes < weight (compile ys) w.base w.base := by
  rw [separateIff,← Bool.not_eq_true,price (compileOk xs),price (compileOk ys)]
  have := topCost (compile ys) w.base
  unfold valid; omega

private theorem tally (l h n : Nat) :
    ((List.range n).filter fun v => decide (l ≤ v ∧ v < h)).length = min n h - l := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [List.range_succ,List.filter_append,List.length_append,ih]
    by_cases hc : l ≤ n ∧ n < h <;> simp [List.filter,hc] <;> grind

theorem cut05 (xs : List Piece) : C05 xs := by
  intro ys b hb
  have eqn := tally (weight (compile xs) b b) (weight (compile ys) b b) (b+1)
  rw [Nat.min_eq_right (topCost _ _)] at eqn
  unfold count loads; rw [← eqn]
  apply congrArg List.length
  apply List.filter_congr
  intro v hv
  have h : v ≤ b := Nat.le_of_lt_succ (List.mem_range.mp hv)
  apply Bool.eq_iff_iff.mpr
  simpa [separates,valid,hb,h,pass,Option.isSome_iff_ne_none] using band xs ys ⟨v,b⟩
end RuleSpan.Compare
