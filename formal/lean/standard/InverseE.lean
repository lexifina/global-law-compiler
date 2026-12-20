import ArrayE
namespace RuleSpan.Editor

theorem indexed (s : Tape) (p : Point) : p ∈ index zero s ↔
    ∃ i, i ≤ s.length ∧ along (s.take i) = p := by
  rw [List.mem_iff_getElem]
  constructor
  · rintro ⟨i,a,b⟩
    rw [nth] at b
    exact ⟨i,by simpa [Nat.lt_succ_iff] using a,b⟩
  · rintro ⟨i,a,b⟩
    exact ⟨i,by simpa [Nat.lt_succ_iff] using a,by rw [nth]; exact b⟩

theorem missing (s : Tape) (p : Point) : splitAt? s p = none ↔ p ∉ index zero s := by
  simp [splitAt?,← List.idxOf_lt_length_iff]; omega

theorem ordered (s : Tape) {i j : Nat} (il : i ≤ s.length) (jl : j ≤ s.length) :
    before (along (s.take i)) (along (s.take j)) ↔ i < j := by
  constructor
  · intro h
    apply Classical.byContradiction; intro w
    have u : along (s.take i) = along (s.take j) ∨ before (along (s.take j)) (along (s.take i)) := by
      rcases Nat.eq_or_lt_of_le (Nat.le_of_not_gt w) with e|lt
      · exact .inl (by rw [e])
      exact .inr (monotone s lt il)
    rcases u with u|u
    · rw [u] at h; unfold before at h; omega
    · unfold before at h u; omega
  exact fun h => monotone s h jl

theorem inv (s : Tape) (p : Point) (l r : Tape) : splitAt? s p = some (l,r) ↔
    s = l ++ r ∧ along l = p := by
  let i := (index zero s).idxOf p
  have pos (a : i ≤ s.length) : along (s.take i) = p := by
    have b : i < (index zero s).length := by simpa [Nat.lt_succ_iff] using a
    rw [along,← nth s zero i b]
    exact List.getElem_idxOf b
  constructor
  · unfold splitAt?
    dsimp only
    split
    · rename_i a
      rintro h; cases h; exact ⟨(List.take_append_drop _ _).symm,pos a⟩
    · simp
  · rintro ⟨rfl,rfl⟩
    have le : l.length ≤ (l ++ r).length := by simp
    have m : along l ∈ index zero (l ++ r) :=
      (indexed _ _).mpr ⟨l.length,le,by simp⟩
    have a : i ≤ (l ++ r).length := by simpa [i,Nat.lt_succ_iff] using List.idxOf_lt_length_iff.mpr m
    have e : i = l.length := by
      have h := ordered _ a le
      have k := ordered _ le a
      simp [pos a,before] at h k
      omega
    unfold splitAt?
    dsimp only [i] at e
    simp [e]

theorem edit02 (xs : List Piece) : E02 xs := inv (doc xs)
end RuleSpan.Editor
