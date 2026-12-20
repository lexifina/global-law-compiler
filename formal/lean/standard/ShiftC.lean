import LoadsC
namespace RuleSpan.Compare

theorem shift {f : Fraction} (hf : SoundCut f) (b k : Nat) :
    let d := b + f.denominator*k
    weight f d d = weight f b b + f.numerator*k := by
  let d := b + f.denominator*k
  have prod : f.denominator*k*f.numerator = f.numerator*k*f.denominator := by ac_rfl
  have trend (v : Nat) : weight f d d ≤ v + f.numerator*k ↔ weight f b b ≤ v := by
    rw [← price hf,← price hf]
    cases s : f.sense <;> simp [Fraction.applies,s,d,Nat.add_mul,prod]
  have init := (price hf d (weight f d d)).mpr (Nat.le_refl _)
  have low : f.numerator*k ≤ weight f d d := by
    apply Nat.le_of_mul_le_mul_right _ hf.1
    cases s : f.sense <;> simp [Fraction.applies,s,d,Nat.add_mul,prod] at init ⊢ <;> omega
  have z := (trend (weight f b b)).mpr (Nat.le_refl _)
  have y := (trend (weight f d d - f.numerator*k)).mp (by omega)
  change weight f d d = _;omega

theorem priceOrder {f g : Fraction} (hf : SoundCut f) (hg : SoundCut g)
    (ord : tighter g f = false) (b : Nat) (pos : 0 < b) :
    weight g b b ≤ weight f b b := by
  rw [← price hg]
  exact implyCut hf hg ord _ b pos ((price hf _ _).mpr (Nat.le_refl _))

theorem cut07 (xs : List Piece) : C07 xs := by
  intro ys b hb
  let f := compile xs
  let g := compile ys
  have hf : SoundCut f := compileOk xs
  have hg : SoundCut g := compileOk ys
  dsimp only
  rw [cut05 xs ys b hb,cut05 xs ys _ (by omega)]
  change loads f g (b+limit f g) = loads f g b + _
  have s := shift hf b g.denominator
  have t := shift hg b f.denominator
  rw [Nat.mul_comm g.denominator] at t
  unfold loads limit
  rw [s,t]
  change _ = _ + (g.numerator * f.denominator - f.numerator*g.denominator)
  cases h : tighter g f with
  | false =>
    have := priceOrder hf hg h b hb
    simp [tighter] at h;omega
  | true =>
    have h' : tighter f g = false := by simp [tighter] at h ⊢;grind
    have := priceOrder hg hf h' b hb
    simp [tighter] at h;omega
end RuleSpan.Compare
