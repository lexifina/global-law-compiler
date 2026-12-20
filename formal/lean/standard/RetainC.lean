import Separate
namespace RuleSpan.Compare

private theorem attained (xs : List Piece) (c : Cursor) :
    compile xs = floorCut ∨ ∃ h ∈ emit c xs, compile xs = trim h.value := by
  induction xs generalizing c with
  | nil => exact Or.inl rfl
  | cons p ps ih =>
    obtain alt := ih (advance c p.text)
    cases m : p.mark with
    | none => simpa [emit,compile,m]
    | some f =>
      simp only [emit,compile,m]
      split
      · exact Or.inr ⟨_, List.mem_cons_self,rfl⟩
      · rcases alt with e | ⟨h,v,e⟩
        · exact Or.inl e
        · exact Or.inr ⟨h,List.mem_cons_of_mem _ v,e⟩

private theorem passAll (xs : List Piece) (w : Poll) :
    pass xs w ↔ ∀ h ∈ emit origin xs, h.value.applies w.votes w.base = true := by
  simp [pass,rejected,List.find?_eq_none]

theorem cut08 (xs : List Piece) : C08 xs := by
  intro cuts
  let ys := invalidate xs cuts
  have survivors (h) : h ∈ emit origin ys ↔ h ∈ emit origin xs ∧ suspect cuts h = false := by
    simp [ys,invalidate,mask01 xs cuts origin]
  have criterion : retention xs cuts = true ↔
      tighter (compile xs) floorCut = false ∨
      ∃ h ∈ emit origin ys, tighter (compile xs) (trim h.value) = false := by
    simp [retention,List.any_eq_true,survivors,and_assoc]
  rw [criterion]
  constructor
  · intro test w hw
    constructor
    · intro a
      exact (passAll ys w).mpr fun h hh => (passAll xs w).mp a h ((survivors h).mp hh).1
    · intro a
      apply (cut01 xs w hw).mpr
      rcases test with z|⟨h,v,z⟩
      · exact implyCut (show SoundCut floorCut by unfold SoundCut;decide) (compileOk xs) z _ _ hw.1
          (by simp [floorCut,Fraction.applies])
      · apply implyCut (trimOk h.value) (compileOk xs) z _ _ hw.1
        rw [trimTest _ w hw]
        exact (passAll ys w).mp a h v
  · intro equiv
    have a : tighter (compile xs) (compile ys) = false := by
      apply Bool.eq_false_iff.mpr
      intro bad
      obtain ⟨w,_,hw,b,c,_⟩ := challenger (compileOk ys) (compileOk xs) bad
      have d := (cut01 xs w hw).mp ((equiv w hw).mpr ((cut01 ys w hw).mpr b))
      simp_all
    rcases attained ys origin with z | ⟨h,v,z⟩
    · rw [z] at a;exact Or.inl a
    · rw [z] at a;exact Or.inr ⟨h,v,a⟩
end RuleSpan.Compare
