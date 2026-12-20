import CutOrder
namespace RuleSpan.Compare

theorem separateIff (xs ys : List Piece) (w : Poll) : separates xs ys w ↔
    valid w ∧ (compile xs).applies w.votes w.base = true ∧
      (compile ys).applies w.votes w.base = false := by
  by_cases h : valid w
  · simp [separates, h,cut01 xs w h,cut01 ys w h]
  · simp [separates,h]

theorem challenger {f g : Fraction} (hf : SoundCut f) (hg : SoundCut g)
    (h : tighter g f = true) : ∃ w,
    challenge f g = some w ∧ valid w ∧ f.applies w.votes w.base = true ∧
    g.applies w.votes w.base = false ∧ w.base ≤ f.denominator + g.denominator := by
  have hf' := hf.2
  have hg' := hg.2
  have p := hf.1
  have q := hg.1
  simp [challenge,h]
  simp [tighter] at h
  cases s : f.sense <;> cases t : g.sense <;>
    simp [valid,s,t,Fraction.applies,Nat.add_mul] at * <;>
    simp only [Nat.mul_comm f.denominator, Nat.mul_comm g.denominator] <;> omega

theorem cut03 (xs : List Piece) : C03 xs := by
  intro ys
  cases h : tighter (compile ys) (compile xs) with
  | true =>
    obtain ⟨w, hw, a,b,c,d⟩ := challenger (compileOk xs) (compileOk ys) h
    rw [hw]; exact ⟨(separateIff xs ys w).mpr ⟨a,b,c⟩, d⟩
  | false =>
    rw [show challenge (compile xs) (compile ys) = none by simp [challenge,h]]
    rintro ⟨w,hw⟩
    obtain ⟨a,b,c⟩ := (separateIff xs ys w).mp hw
    have := implyCut (compileOk xs) (compileOk ys) h _ _ a.1 b
    simp_all

theorem cut02 (xs : List Piece) : C02 xs := by
  intro p
  let q := p.mark.getD floorCut
  have one (w) (hw : valid w) :
      pass [p] w ↔ (trim q).applies w.votes w.base = true := by
    rw [trimTest _ _ hw]; unfold pass; rw [span09]
    cases m : p.mark <;> simp [q,m,floorCut,Fraction.applies]
  change blocks xs p ↔ tighter (compile xs) (trim q) = false
  constructor
  · intro h
    apply Bool.eq_false_iff.mpr; intro bad
    obtain ⟨w,_,hw,t,f,_⟩ := challenger (trimOk q) (compileOk xs) bad
    have := (cut01 xs w hw).mp (h w hw ((one w hw).mpr t))
    simp_all
  · intro h w hw a
    exact (cut01 xs w hw).mpr (implyCut (trimOk q) (compileOk xs) h _ _ hw.1 ((one w hw).mp a))

end RuleSpan.Compare
