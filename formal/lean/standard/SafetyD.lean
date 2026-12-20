import MatchD
open List
namespace RuleSpan.Lex
variable {D : Book} {s : Text}

theorem clean_iff : clean D s = true ↔ ∀ h k : Fact, h.real D s → k.real D s →
    h.atCp < k.stop → k.atCp < h.stop → h = k := by
  simp only [clean,Bool.not_eq_true',Bool.eq_false_iff]
  simp only [Ne,any_eq_true,found,touches,decide_eq_true_eq]
  constructor
  · intro p h k u v a b
    exact Classical.byContradiction fun ne => p ⟨h,u,k,v,ne,a,b⟩
  · rintro p ⟨h,u,k,v,ne,a,b⟩
    exact ne (p h k u v a b)

theorem nested {a b c : Text} (u : a <+: c) (v : b <+: c) (l : a.length ≤ b.length) :
    a <+: b := by
  rw [prefix_iff_eq_take]
  conv => rhs; arg 2; rw [prefix_iff_eq_take.mp v]
  rw [take_take,Nat.min_eq_left l]
  exact prefix_iff_eq_take.mp u

private theorem shiftPrefix {a b : Text} (p : a <+: b) (i : Nat) : a.drop i <+: b.drop i := by
  rcases p with ⟨r,rfl⟩
  rw [drop_append]; exact prefix_append _ _

private theorem safety : safe D = true ↔ ¬ ∃ e ∈ D, ∃ f ∈ D, ∃ i, i < e.key.length ∧
    f.key ≠ [] ∧ (i ≠ 0 ∨ e ≠ f) ∧ (e.key.drop i <+: f.key ∨ f.key <+: e.key.drop i) := by
  simp [safe,Bool.eq_false_iff,any_eq_true,clash,compatible,isPrefixOf_iff_prefix,and_assoc]

private theorem ordered {h k : Fact} (ok : safe D = true) (u : h.real D s) (v : k.real D s)
    (a : h.atCp ≤ k.atCp) (b : k.atCp < h.stop) : h = k := by
  obtain ⟨e,_,p⟩ := real_iff.mp u
  obtain ⟨f,y,q⟩ := real_iff.mp v
  have w := shiftPrefix p (k.atCp - h.atCp)
  rw [drop_drop,Nat.add_sub_of_le a] at w
  apply Classical.byContradiction
  intro ne
  apply safety.mp ok
  refine ⟨_,e,_,f,k.atCp-h.atCp,?_,y,?_,?_⟩
  · unfold Fact.stop at b; omega
  · by_cases j : h.atCp = k.atCp
    · right; intro g; apply ne; cases h; cases k; simp_all
    · exact .inl (by omega)
  · rcases Nat.le_total (h.entry.key.drop (k.atCp-h.atCp)).length k.entry.key.length with l|l
    · exact .inl (nested w q l)
    · exact .inr (nested q w l)

-- Materialize a collision by extending the prefix of e with the longer continuation.
private theorem joinKeys {a b : Text} {i : Nat}
    (l : i ≤ a.length) (p : a.drop i <+: b ∨ b <+: a.drop i) :
    ∃ s : Text, a <+: s ∧ b <+: s.drop i := by
  rcases p with p|p
  · obtain ⟨v,e⟩ := p
    exact ⟨a ++ v, prefix_append _ _,by
      rw [drop_append_of_le_length l,← e]; exact prefix_refl _⟩
  · exact ⟨a,prefix_refl _,p⟩

theorem lex04 (D : Book) : D04 D := by
  constructor
  · intro p s; rw [clean_iff]; intro h k u v a b
    rcases Nat.le_total h.atCp k.atCp with l|l
    · exact ordered p u v l b
    · exact (ordered p v u l a).symm
  · intro p
    rw [safety]
    rintro ⟨e,m,f,n,i,l,ne,d,r⟩
    obtain ⟨s,x,y⟩ := joinKeys (Nat.le_of_lt l) r
    have a : (Fact.mk 0 e).real D s := by
      rw [real_iff]; refine ⟨m,?_,?_⟩
      · intro h; change e.key = [] at h; simp [h] at l
      · simpa using x
    have b : (Fact.mk i f).real D s := real_iff.mpr ⟨n,ne,y⟩
    have hb := (Fact.bound b).1
    have t := clean_iff.mp (p s) _ _ a b (Nat.lt_of_le_of_lt (Nat.zero_le _) hb) (by simp [Fact.stop,l])
    simp only [Fact.mk.injEq] at t
    exact d.elim (· t.1.symm) (· t.2)
end RuleSpan.Lex
