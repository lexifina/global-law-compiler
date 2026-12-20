import PacketE
namespace RuleSpan.Editor

private theorem advanceShift (a p : Point) (x : Char) :
    step (shift a p) x = shift a (step p x) := by
  by_cases nl : x = '\n'
  · simp [step,shift,nl,Nat.add_assoc]
  by_cases h : p.row = 0 <;> simp [step,shift,nl,h,Nat.add_assoc]

private theorem mapped (a p : Point) (s : Tape) :
    (index p s).map (shift a) = index (shift a p) s := by
  induction s generalizing p with
  | nil => rfl
  | cons x xs ih => simp [index,ih,advanceShift]

private theorem indexCat (a : Point) (s t : Tape) :
    index a (s ++ t) = (index a s).take s.length ++ index (endAt a s) t := by
  induction s generalizing a with
  | nil => rfl
  | cons x xs ih => simp [index,ih,endAt]

theorem edit01 (xs : List Piece) : E01 xs := by
  intro t
  rw [mapped,indexCat]
  simp [shift,zero,along]

@[simp] theorem count (a : Point) (s : Tape) : (index a s).length = s.length+1 := by
  induction s generalizing a <;> simp_all [index]

theorem nth (s : Tape) (a : Point) (i : Nat) (le : i < (index a s).length) :
    (index a s)[i] = endAt a (s.take i) := by
  induction s generalizing a i with
  | nil => simp at le; subst i; rfl
  | cons x xs ih =>
    cases i with
    | zero => rfl
    | succ n =>
      have small : n < (index (step a x) xs).length := by simp at le ⊢; omega
      simpa [index,endAt] using ih (step a x) n small

theorem earlier {a b c : Point} (ab : before a b) (bc : before b c) : before a c := by
  unfold before at *; omega

theorem advanceBefore (x : Char) (p : Point) : before p (step p x) := by
  by_cases h : x = '\n' <;> simp [before,step,h,units] <;> split <;> omega

theorem following (p : Point) (s : Tape) : p = endAt p s ∨ before p (endAt p s) := by
  induction s generalizing p with
  | nil => exact .inl rfl
  | cons x xs ih =>
    right
    change before p (endAt (step p x) xs)
    rcases ih (step p x) with e|b
    · rw [← e]; exact advanceBefore x p
    · exact earlier (advanceBefore x p) b

theorem monotone (s : Tape) {i j : Nat} (ij : i < j) (jlen : j ≤ s.length) :
    before (along (s.take i)) (along (s.take j)) := by
  have ilen : i < s.length := by omega
  let t := (s.take j).drop (i+1)
  have cat : s.take j = s.take i ++ [s[i]] ++ t := by
    have h := List.take_append_drop (i+1) (s.take j)
    rw [List.take_take, Nat.min_eq_left ij, List.take_add_one,List.getElem?_eq_getElem ilen] at h
    exact h.symm
  rw [cat]
  let p := along (s.take i)
  have endpoint : along (s.take i ++ [s[i]] ++ t) = endAt (step p s[i]) t := by
    simp only [p,endAt,along,List.foldl_append,List.foldl_cons,List.foldl_nil]
  rw [endpoint]
  rcases following (step p s[i]) t with e|b
  · rw [← e]; exact advanceBefore _ _
  · exact earlier (advanceBefore _ _) b
end RuleSpan.Editor
