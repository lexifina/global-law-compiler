-- proof-id: pf-5d9bc21a87d9
-- evaluated if the OTHER grant is absent, and if present respectively
structure Law where
  alone : Prop
  alongside : Prop
  mono : alongside → alone

def fits (p b : Law) (x y : Prop) : Prop :=
  (x ↔ (¬ y ∧ p.alone) ∨ (y ∧ p.alongside)) ∧
  (y ↔ (¬ x ∧ b.alone) ∨ (x ∧ b.alongside))

theorem solution (p b : Law) : ∃ x y, fits p b x y := by
  by_cases hp : p.alone
  · by_cases hb : b.alongside
    · by_cases h : p.alongside
      · exact ⟨True, True, by simp [fits, h, hb]⟩
      · exact ⟨False, True, by simp [fits, h, b.mono hb]⟩
    · exact ⟨True, False, by simp [fits, hp, hb]⟩
  · exact ⟨False, b.alone, by simp [fits, hp, mt p.mono hp]⟩

theorem insured (p b : Law) (x y : Prop) (s : fits p b x y) :
    (x ∨ y) ↔ (p.alone ∨ b.alone) := by
  constructor
  · rintro (h|h)
    · exact Or.inl ((s.1.mp h).elim (·.2) (fun t => p.mono t.2))
    · exact Or.inr ((s.2.mp h).elim (·.2) (fun t => b.mono t.2))
  · rintro (h|h)
    · by_cases hy : y
      · exact Or.inr hy
      · exact Or.inl (s.1.mpr (.inl ⟨hy,h⟩))
    · by_cases hx : x
      · exact Or.inl hx
      · exact Or.inr (s.2.mpr (.inl ⟨hx,h⟩))

theorem allFamilies {I : Type} (p : I → Law) (b : Law) :
    (∀ i x y, fits (p i) b x y → x ∨ y) ↔ b.alone ∨ (∀ i, (p i).alone) := by
  constructor
  · intro h
    by_cases hb : b.alone
    · exact Or.inl hb
    · right
      intro i
      obtain ⟨x,y,s⟩ := solution (p i) b
      exact ((insured (p i) b x y s).mp (h i x y s)).resolve_right hb
  · intro h i x y s
    exact (insured (p i) b x y s).mpr (h.elim Or.inr (fun a => Or.inl (a i)))

-- every exposed pair removed by changing at most one role per place, iff all remaining
-- failures live on one side, or both sides have just the same one jurisdiction.
theorem network {C : Type} (p b : C → Prop) :
    (∀ i j, i ≠ j → p i ∨ b j) ↔
    (∀ i, p i) ∨ (∀ j, b j) ∨ (∃ k, ∀ i, i ≠ k → p i ∧ b i) := by
  constructor
  · intro h
    by_cases h1 : ∀ i, p i
    · exact Or.inl h1
    by_cases h2 : ∀ j, b j
    · exact Or.inr (Or.inl h2)
    obtain ⟨i,hi⟩ := Classical.not_forall.mp h1
    obtain ⟨j,hj⟩ := Classical.not_forall.mp h2
    have he : i = j := Classical.byContradiction fun ne => hj ((h i j ne).resolve_left hi)
    subst j
    exact Or.inr (Or.inr ⟨i, fun l ne => ⟨(h l i ne).resolve_right hj, (h i l (Ne.symm ne)).resolve_left hi⟩⟩)
  · intro h i j ne
    rcases h with h | h | ⟨k,h⟩
    · exact Or.inl (h i)
    · exact Or.inr (h j)
    · by_cases h' : i = k
      · subst k; exact Or.inr (h j (Ne.symm ne)).2
      · exact Or.inl (h i h').1
#print axioms solution
#print axioms insured
#print axioms allFamilies
#print axioms network

/-! Controls: `mono` is needed. With a grant given alongside the other but not alone, no pair of answers exists. -/
example : ¬ ∃ x y : Prop, (x ↔ (¬ y ∧ True) ∨ (y ∧ False)) ∧ (y ↔ (¬ x ∧ False) ∨ (x ∧ True)) := by
  rintro ⟨x, y, h, k⟩
  by_cases a : x <;> by_cases b : y <;> simp [a, b] at h k
