import InverseE
namespace RuleSpan.Editor

theorem choose (s : Tape) (p q : Point) (m : Tape) : select s p q = some m ↔
    ∃ l r, s = l ++ m ++ r ∧ along l = p ∧ along (l ++ m) = q := by
  constructor
  · cases a : splitAt? s p with
    | none => simp [select,a]
    | some x =>
      cases b : splitAt? s q with
      | none => simp [select,a,b]
      | some y =>
        rcases x with ⟨l,t⟩; rcases y with ⟨u,r⟩
        simp [select,a,b]
        intro ok e
        obtain ⟨atP,pe⟩ := (inv _ _ _ _).mp a
        obtain ⟨atQ,qe⟩ := (inv _ _ _ _).mp b
        have len : s.length = l.length + t.length := by rw [atP,List.length_append]
        have le : l.length ≤ u.length := by omega
        rw [show s.length - t.length = l.length by omega] at e
        have common : u.take l.length = l := by
          have z : s.take l.length = l := by rw [atP]; simp
          rw [atQ,List.take_append_of_le_length le] at z
          exact z
        have ue := List.take_append_drop l.length u
        rw [common,e] at ue
        exact ⟨l,⟨r,by rw [← List.append_assoc,ue];exact atQ⟩,pe,by rw [ue];exact qe⟩
  · rintro ⟨l,r,rfl,rfl,rfl⟩
    have a := (inv (l ++ m ++ r) (along l) l (m ++ r)).mpr ⟨List.append_assoc ..,rfl⟩
    have b := (inv (l ++ m ++ r) (along (l ++ m)) (l ++ m) r).mpr ⟨rfl,rfl⟩
    unfold select; rw [a,b]; simp

theorem edit03 (xs : List Piece) : E03 xs := choose (doc xs)
end RuleSpan.Editor
