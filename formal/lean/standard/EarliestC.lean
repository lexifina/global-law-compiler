import LoadsC
namespace RuleSpan.Compare

private def good (f g : Fraction) (d : Nat) := 0 < d ∧ 0 < loads f g d

private theorem scan (f g : Fraction) (n d : Nat) : sweep f g n = some d ↔
    d ≤ n ∧ good f g d ∧ ∀ j, good f g j → d ≤ j := by
  induction n generalizing d with
  | zero => simp [sweep,good];omega
  | succ n ih =>
    have step : sweep f g (n+1) =
        (sweep f g n).or (if 0 < loads f g (n+1) then some (n+1) else none) := by
      unfold sweep; rw [List.range_succ,List.filter_append,List.find?_append]
      simp [List.filter]
    rw [step]
    cases r : sweep f g n with
    | some j =>
      have first : j ≤ n ∧ good f g j ∧ ∀ i, good f g i → j ≤ i := by
        -- The discovery itself is necessary, not just the induction target d.
        exact (ih j).mp r
      simp only [Option.or,Option.some.injEq]
      constructor
      · intro h;subst d;exact ⟨by omega,first.2⟩
      · rintro ⟨_,a,k⟩
        exact Nat.le_antisymm (first.2.2 d a) (k j first.2.1)
    | none =>
      have later (i) (ok : good f g i) : n+1 ≤ i := by
        unfold sweep at r
        rw [List.find?_eq_none] at r
        have : ¬i ∈ (List.range (n+1)).filter (· > 0) := fun h =>
          r i h (decide_eq_true ok.2)
        simp [ok.1] at this;omega
      simp only [Option.or]
      split
      · rename_i h
        simp only [Option.some.injEq]
        exact ⟨fun e => by subst d;exact ⟨Nat.le_refl _,⟨Nat.succ_pos _,h⟩,later⟩,
          fun ⟨a,b,_⟩ => Nat.le_antisymm (later d b) a⟩
      · rename_i h
        refine ⟨by simp,?_⟩
        rintro ⟨a,b,_⟩
        have e := Nat.le_antisymm (later d b) a
        subst d;exact False.elim (h b.2)

private theorem firstSpec (f g : Fraction) (w : Poll) : smallest f g = some w ↔
    w.base ≤ f.denominator + g.denominator ∧ good f g w.base ∧
    (∀ j, good f g j → w.base ≤ j) ∧ weight f w.base w.base = w.votes := by
  rw [← and_assoc, ← and_assoc, and_assoc (a := w.base ≤ f.denominator + g.denominator), ← scan]
  cases w
  unfold smallest
  cases sweep f g _ <;> simp [bind,Option.bind] <;> grind

theorem cut04 (xs : List Piece) : C04 xs := by
  intro ys w
  let f := compile xs
  let g := compile ys
  have atBase (j) : good f g j ↔ separates xs ys ⟨weight f j j,j⟩ := by
    rw [band];simp [good,loads,f,g];omega
  have base (z) (hz : separates xs ys z) : good f g z.base := by
    have r := (band xs ys z).mp hz
    unfold good loads f g;omega
  rw [firstSpec]
  constructor
  · rintro ⟨_,r,h,t⟩
    constructor
    · have a := (atBase w.base).mp r
      rw [t] at a;exact a
    · rintro ⟨z,hz,c⟩
      obtain ⟨_,e,_⟩ := (band xs ys z).mp hz
      have j := h z.base (base z hz)
      rcases c with lt|⟨eq,lt⟩
      · omega
      · rw [eq,t] at e;omega
  · rintro ⟨r,h⟩
    have small (j) (a : good f g j) : w.base ≤ j := by
      apply Nat.le_of_not_lt;intro e
      exact h ⟨_,(atBase j).mp a,Or.inl e⟩
    have bound : w.base ≤ f.denominator+g.denominator := by
      have s := cut03 xs ys
      cases q : challenge (compile xs) (compile ys) <;> rw [q] at s
      · exact False.elim (s ⟨w,r⟩)
      · exact Nat.le_trans (small _ (base _ s.1)) s.2
    refine ⟨bound,base w r,small,Nat.le_antisymm ((band xs ys w).mp r).2.1 ?_⟩
    apply Nat.le_of_not_lt;intro lt
    exact h ⟨_,(atBase w.base).mp (base _ r),Or.inr ⟨rfl,lt⟩⟩
end RuleSpan.Compare
