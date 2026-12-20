import ShiftC
namespace RuleSpan.Compare

private theorem bezout (a b c d z : Nat) (h : a*d + 1 = c*b) :
    c*z*b = a*z*d + z := calc
    _ = (c*b)*z := by ac_rfl
    _ = (a*d)*z + z := by rw [← h,Nat.add_mul,Nat.one_mul]
    _ = _ := by rw [Nat.mul_right_comm]

private theorem recover (a b c d x y : Nat) (h : a*d + 1 = c*b)
    (q : x*d ≤ y*c) (p : y*a ≤ x*b) :
    (y*c - x*d)*a + (x*b-y*a)*c = x ∧ (y*c - x*d)*b + (x*b-y*a)*d = y := by
  have z (v : Nat) := bezout a b c d v h
  have r (v : Nat) : v*b*c = v*d*a + v := by
    calc
      _ = c*v*b := by ac_rfl
      _ = _ := by rw [z];congr 1;ac_rfl
  have t (v : Nat) : v*c*b = v*a*d + v := by
    rw [Nat.mul_comm v c, z,Nat.mul_comm a v]
  simp only [Nat.sub_mul]
  have h1 := Nat.mul_le_mul_right a q
  have h2 := Nat.mul_le_mul_right c p
  have h3 := Nat.mul_le_mul_right b q
  have h4 := Nat.mul_le_mul_right d p
  rw [Nat.mul_right_comm y c a,Nat.mul_right_comm x b d,r,t]
  rw [Nat.mul_right_comm y c a] at h1
  rw [r] at h2;rw [t] at h3;rw [Nat.mul_right_comm x b d] at h4
  omega

theorem cut09 (xs : List Piece) : C09 xs := by
  intro ys
  let f := compile xs
  let g := compile ys
  have hf : SoundCut f := compileOk xs
  have hg : SoundCut g := compileOk ys
  change neighbors f g → ∀ w, separates xs ys w ↔ ∃ k m, 0 < k ∧ 0 < m ∧ combine f g k m = w
  rintro ⟨s,t,h⟩ ⟨x,y⟩
  rw [separateIff]
  change valid ⟨x,y⟩ ∧ f.applies x y = true ∧ g.applies x y = false ↔ _
  simp only [Fraction.applies,s,t,decide_eq_true_eq,decide_eq_false_iff_not,Nat.not_le]
  constructor
  · rintro ⟨_,a,b⟩
    obtain ⟨j,k⟩ := recover _ _ _ _ x y h (Nat.le_of_lt b) (Nat.le_of_lt a)
    exact ⟨_,_,Nat.sub_pos_of_lt b,Nat.sub_pos_of_lt a,by simp [combine,j,k]⟩
  · rintro ⟨k,m,pk,pm,e⟩
    simp [combine] at e
    obtain ⟨rfl,rfl⟩ := e
    have z (v : Nat) : v*g.numerator*f.denominator = v*f.numerator*g.denominator + v := by
      rw [Nat.mul_comm v g.numerator,bezout _ _ _ _ _ h,Nat.mul_comm f.numerator v]
    constructor
    · exact ⟨Nat.add_pos_left (Nat.mul_pos pk hf.1) _,
        Nat.add_le_add (Nat.mul_le_mul_left k hf.2) (Nat.mul_le_mul_left m hg.2)⟩
    simp only [Nat.add_mul,z,Nat.mul_right_comm k f.denominator f.numerator,
      Nat.mul_right_comm m g.denominator g.numerator,Nat.mul_right_comm k f.denominator g.numerator,
      Nat.mul_right_comm m g.denominator f.numerator]
    omega
private theorem exactSlope {f : Fraction} (hf : SoundCut f) (s : f.sense = .inclusive) (d : Nat) :
    weight f (f.denominator*d) (f.denominator*d) ≤ f.numerator*d := by
  rw [← price hf];simp [Fraction.applies,s];apply Nat.le_of_eq;ac_rfl

private theorem upperStrict {f : Fraction} (hf : SoundCut f) (s : f.sense = .strict) (b : Nat) :
    weight f b b * f.denominator ≤ b*f.numerator + f.denominator := by
  cases h : weight f b b with
  | zero => simp
  | succ v =>
    have p : ¬weight f b b ≤ v := by omega
    rw [← price hf] at p
    simp [Fraction.applies,s] at p
    rw [Nat.succ_mul];omega

theorem cut10 (xs : List Piece) : C10 xs := by
  intro ys
  let f := compile xs
  let g := compile ys
  have hf : SoundCut f := compileOk xs
  have hg : SoundCut g := compileOk ys
  change neighbors f g → count xs ys (limit f g) = 0 ∧ ∀ b, limit f g < b → 0 < count xs ys b
  rintro ⟨s,t,h⟩
  have pos : 0 < limit f g := Nat.mul_pos hf.1 hg.1
  constructor
  · rw [cut05 xs ys _ pos]
    have lo : ¬weight f (limit f g) (limit f g) ≤ f.numerator*g.denominator := by
      rw [← price hf];simp [Fraction.applies,s,limit];apply Nat.le_of_eq;ac_rfl
    have hi : weight g (limit f g) (limit f g) ≤ g.numerator*f.denominator := by
      unfold limit;rw [Nat.mul_comm f.denominator];apply exactSlope hg t
    change weight g (limit f g) (limit f g) - weight f (limit f g) (limit f g) = 0;omega
  · intro b hb
    rw [cut05 xs ys b (by omega)]
    apply Nat.sub_pos_of_lt
    change weight f b b < weight g b b
    apply Nat.lt_of_not_le
    rw [← price hg]
    simp [Fraction.applies,t]
    refine Nat.lt_of_mul_lt_mul_right (show _ * f.denominator < _ from ?_)
    have rel := bezout _ _ _ _ b h
    have up := Nat.mul_le_mul_right g.denominator (upperStrict hf s b)
    rw [Nat.mul_right_comm,Nat.add_mul,Nat.mul_comm b f.numerator] at up
    rw [Nat.mul_comm b g.numerator,rel]
    unfold limit at hb;omega
end RuleSpan.Compare
