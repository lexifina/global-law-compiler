import Separate
namespace RuleSpan.Compare

private theorem reducePeriod (f : Fraction) (ok : SoundCut f) (b : Nat) :
    f.denominator ∣ b * f.numerator ↔ period f ∣ b := by
  let k := Nat.gcd f.denominator f.numerator
  have pos : 0 < k := Nat.gcd_pos_of_pos_left _ ok.1
  have hc : Nat.Coprime (f.denominator/k) (f.numerator/k) := Nat.coprime_div_gcd_div_gcd pos
  have d : (f.denominator/k)*k = f.denominator := Nat.div_mul_cancel (Nat.gcd_dvd_left _ _)
  have n : (f.numerator/k)*k = f.numerator := Nat.div_mul_cancel (Nat.gcd_dvd_right _ _)
  change _ ↔ f.denominator/k ∣ b
  constructor
  · rintro ⟨v,hv⟩
    apply hc.dvd_of_dvd_mul_right
    refine ⟨v,Nat.eq_of_mul_eq_mul_right pos ?_⟩
    rw [Nat.mul_assoc, n,Nat.mul_right_comm, d,hv]
  · rintro ⟨v,rfl⟩
    refine ⟨v*(f.numerator/k), ?_⟩
    calc
      _ = f.denominator/k * v * (f.numerator/k*k) := by rw [n]
      _ = f.denominator/k * k * (v*(f.numerator/k)) := by ac_rfl
      _ = _ := by rw [d]

theorem cut06 (xs : List Piece) : C06 xs := by
  intro b
  let f := compile xs
  have ok := compileOk xs
  rw [← reducePeriod _ ok]
  change (∃ v, v ≤ b ∧ (alter .strict f).applies v b ≠ (alter .inclusive f).applies v b) ↔
    f.denominator ∣ b*f.numerator
  have flip (v : Nat) :
      (alter .strict f).applies v b ≠ (alter .inclusive f).applies v b ↔
      b*f.numerator = f.denominator*v := by
    rw [Nat.mul_comm f.denominator]
    simp [alter,Fraction.applies]; grind
  simp only [flip]
  refine ⟨fun ⟨v,_,h⟩ => ⟨v,h⟩,?_⟩
  rintro ⟨v,h⟩
  refine ⟨v, Nat.le_of_mul_le_mul_right ?_ ok.1, h⟩
  rw [Nat.mul_comm v, ← h]
  exact Nat.mul_le_mul_left _ ok.2
end RuleSpan.Compare
