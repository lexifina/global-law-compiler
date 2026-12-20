import InverseE
namespace RuleSpan.Editor

private theorem tri (a p : Point) : before p a ∨ p = a ∨ before a p := by
  cases a; cases p; simp [before]; omega

private theorem skip (s : Tape) (a p : Point) : p ∉ index a s ↔
    before p a ∨ before (endAt a s) p ∨ ∃ l x r, s = l ++ x :: r ∧
      before (endAt a l) p ∧ before p (step (endAt a l) x) := by
  induction s generalizing a with
  | nil =>
    simp [index,endAt]
    rcases tri a p with e|e|e
    · unfold before at *; grind
    · subst p; simp [before]
    · unfold before at *; grind
  | cons c cs ih =>
    rw [index,List.mem_cons,not_or,ih]
    constructor
    · rintro ⟨ne,h|h|⟨l,x,r,cat,b,d⟩⟩
      · rcases tri a p with e|e|e
        · exact .inl e
        · exact False.elim (ne e)
        · exact .inr (.inr ⟨[],c,cs,rfl,e,h⟩)
      · exact .inr (.inl h)
      · exact .inr (.inr ⟨c::l,x,r,by simp [cat],b,d⟩)
    · have stepUp := advanceBefore c a
      have later (l : Tape) : before a (endAt (step a c) l) := by
        rcases following (step a c) l with e|e
        · rw [← e]; exact stepUp
        · exact earlier stepUp e
      have differ {x y : Point} (h : before x y) : x ≠ y := by
        intro e; subst x; simp [before] at h
      rintro (h|h|⟨l,x,r,cat,b,d⟩)
      · exact ⟨differ h,.inl (earlier h stepUp)⟩
      · exact ⟨(differ (earlier (later cs) h)).symm,.inr (.inl h)⟩
      · cases l with
        | nil =>
          simp at cat; rcases cat with ⟨rfl,rfl⟩
          exact ⟨(differ b).symm,.inl d⟩
        | cons y ys =>
          simp at cat; rcases cat with ⟨rfl,h⟩
          exact ⟨(differ (earlier (later ys) b)).symm,.inr (.inr ⟨ys,x,r,h,b,d⟩)⟩

private theorem inside (a p : Point) (x : Char) : before a p ∧ before p (step a x) ↔
    p.row = a.row ∧ a.col < p.col ∧ (x = '\n' ∨ 65536 ≤ x.toNat ∧ p.col = a.col+1) := by
  by_cases h : x = '\n'
  · simp [before,step,h]; omega
  simp [before,step,h,units]; split <;> omega

theorem edit04 (xs : List Piece) : E04 xs := by
  intro p
  rw [missing,skip]
  have h : ¬before p zero := by simp [zero,before]
  simp only [h,false_or,inside,along]
end RuleSpan.Editor
