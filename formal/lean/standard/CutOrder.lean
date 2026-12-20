import PacketC
import MaskProof
namespace RuleSpan.Compare

def SoundCut (f : Fraction) := 0 < f.denominator ∧ f.numerator ≤ f.denominator

theorem trimOk (f : Fraction) : SoundCut (trim f) := by
  unfold trim
  split
  · split <;> unfold SoundCut <;> decide
  · split
    · unfold SoundCut; omega
    · unfold SoundCut; decide

theorem trimTest (f : Fraction) (w : Poll) (hw : valid w) :
    (trim f).applies w.votes w.base = f.applies w.votes w.base := by
  rcases hw with ⟨hb,hv⟩
  unfold trim
  split
  · rename_i hd
    by_cases hn : f.numerator = 0 <;> cases t : f.sense <;> simp [t,hn,Fraction.applies,ceilCut,floorCut,hd,Nat.not_lt.mpr hv,Nat.mul_eq_zero,Nat.ne_of_gt hb]
  · split
    · rfl
    · rename_i h
      have lt := Nat.mul_lt_mul_of_le_of_lt hv (Nat.lt_of_not_le h) hb
      cases t : f.sense <;> simp [t,Fraction.applies,ceilCut] <;> omega

theorem implyCut {f g : Fraction} (hf : SoundCut f) (hg : SoundCut g)
    (h : tighter g f = false) (v b : Nat) (hb : 0 < b)
    (a : f.applies v b = true) : g.applies v b = true := by
  have rel : f.numerator * g.denominator ≥ g.numerator * f.denominator := by
    simp [tighter] at h; omega
  have weak := Nat.mul_le_mul_left b rel
  have ws := Nat.mul_le_mul_right g.denominator (show b*f.numerator ≤ v*f.denominator by
    cases s : f.sense <;> simp [Fraction.applies,s] at a <;> omega)
  rw [Nat.mul_assoc,Nat.mul_assoc, Nat.mul_comm f.denominator g.denominator] at ws
  have yes := Nat.le_of_mul_le_mul_right (show b*g.numerator*f.denominator ≤ v*g.denominator*f.denominator by
    rw [Nat.mul_assoc, Nat.mul_assoc]; omega) hf.1
  cases t : g.sense <;> simp [Fraction.applies,t]
  · by_cases lt : g.numerator * f.denominator < f.numerator * g.denominator
    · have z := Nat.mul_lt_mul_of_pos_left lt hb
      exact Nat.lt_of_mul_lt_mul_right (show b*g.numerator*f.denominator < v*g.denominator*f.denominator by
        rw [Nat.mul_assoc, Nat.mul_assoc]; omega)
    have eq := Nat.le_antisymm rel (Nat.le_of_not_lt lt)
    have s : f.sense = .strict := by
      cases k : f.sense <;> simp_all [tighter]
    simp [Fraction.applies,s] at a
    have z := Nat.mul_lt_mul_of_pos_right a hg.1
    rw [Nat.mul_assoc,Nat.mul_assoc,Nat.mul_comm f.denominator g.denominator] at z
    exact Nat.lt_of_mul_lt_mul_right (show b*g.numerator*f.denominator < v*g.denominator*f.denominator by
      rw [Nat.mul_assoc, Nat.mul_assoc]; omega)
  · exact yes

theorem compileOk (xs : List Piece) : SoundCut (compile xs) := by
  induction xs with
  | nil => unfold SoundCut; decide
  | cons p ps ih =>
    cases m : p.mark with
    | none => simpa [compile,m]
    | some f => simp only [compile,m]; split; exact trimOk f; exact ih

theorem cut01 (xs : List Piece) : C01 xs := by
  intro w hw
  induction xs with
  | nil => simp [compile,pass,rejected,emit,floorCut,Fraction.applies]
  | cons p ps ih =>
    have cons : pass (p::ps) w ↔
        (∀ f, p.mark = some f → f.applies w.votes w.base = true) ∧ pass ps w := by
      unfold pass
      rw [span09,span09]
      simp
    rw [cons,ih]
    cases m : p.mark with
    | none => simp [compile,m]
    | some f =>
      simp only [compile,m, Option.some.injEq, forall_eq']
      rw [← trimTest f w hw]
      split
      · rename_i h
        have no : tighter (compile ps) (trim f) = false := by
          simp [tighter] at h ⊢; grind
        exact ⟨And.left,fun a => ⟨a,implyCut (trimOk f) (compileOk ps) no _ _ hw.1 a⟩⟩
      · rename_i h
        exact ⟨And.right,fun a => ⟨implyCut (compileOk ps) (trimOk f)
          (Bool.eq_false_iff.mpr h) _ _ hw.1 a,a⟩⟩

end RuleSpan.Compare
