import Basis
namespace Contrast
variable {X T : Type}

private def Covers (hit : X → T → Bool) (ts : List T) (xs ys : List X) : Prop :=
  ∀ t ∈ ts, ∀ x ∈ xs, hit x t = true → ∃ y ∈ ys, hit y t = true

private theorem prune (hit : X → T → Bool) (xs : List X) (ts : List T) :
    (reduce hit ts xs).Sublist xs ∧ Covers hit ts xs (reduce hit ts xs) ∧
    ∀ zs, zs.Sublist (reduce hit ts xs) → Covers hit ts xs zs → zs = reduce hit ts xs := by
  induction xs generalizing ts with
  | nil => simp [reduce, Covers]
  | cons x xs ih =>
    rw [reduce]; split
    · rename_i hd
      obtain ⟨sub,cov,minim⟩ := ih ts
      refine ⟨sub.cons x, ?_, ?_⟩
      · intro t mt y my hy
        rcases List.mem_cons.mp my with rfl|m
        · have step := List.all_eq_true.mp hd t mt
          simp [hy] at step
          obtain ⟨z,hz,h⟩ := step
          exact cov t mt z hz h
        · exact cov t mt y m hy
      · exact fun zs s c => minim zs s fun t mt y m => c t mt y (List.mem_cons_of_mem x m)
    · rename_i hd
      obtain ⟨sub,cov,minim⟩ := ih (ts.filter fun t => !hit x t)
      refine ⟨sub.cons_cons x, ?_, ?_⟩
      · intro t mt y my hy
        by_cases h : hit x t = true
        · exact ⟨x,by simp,h⟩
        rcases List.mem_cons.mp my with rfl|m
        · contradiction
        obtain ⟨z,mz,hz⟩ := cov t (by simp [mt,h]) y m hy
        exact ⟨z,List.mem_cons_of_mem x mz,hz⟩
      · intro zs s c
        rcases List.sublist_cons_iff.mp s with omitHead|⟨r,rfl,sr⟩
        · exfalso; apply hd; apply List.all_eq_true.mpr
          intro t mt
          by_cases h : hit x t = true
          · obtain ⟨y,my,hy⟩ := c t mt x (by simp) h
            simp only [Bool.or_eq_true, List.any_eq_true]; exact .inr ⟨y,sub.subset (omitHead.subset my),hy⟩
          · simp [h]
        · apply congrArg (List.cons x); apply minim r sr
          intro t mt y my hy
          obtain ⟨mt',hx⟩ := List.mem_filter.mp mt
          obtain ⟨z,mz,hz⟩ := c t mt' y (List.mem_cons_of_mem x my) hy
          rcases List.mem_cons.mp mz with rfl|m
          · simp [hz] at hx
          exact ⟨z,m,hz⟩

/-- A sublist preserving agreement for every pair on the supplied panel, with no
    proper sublist that also does. Not a smallest-cardinality guarantee. -/
theorem basis_exact (rules : List (X → Bool)) (xs : List X) :
    (basis rules xs).Sublist xs ∧
    ∀ ys, ys.Sublist (basis rules xs) →
      ((∀ f ∈ rules, ∀ g ∈ rules, (∀ y ∈ ys, f y = g y) ↔ (∀ x ∈ xs, f x = g x)) ↔
        ys = basis rules xs) := by
  let ps := rules.flatMap fun f => rules.map fun g => (f,g)
  let hit := fun x (p : (X → Bool) × (X → Bool)) => p.1 x != p.2 x
  obtain ⟨s,c,m⟩ := prune hit xs ps
  refine ⟨s, fun ys sy => ⟨?_,?_⟩⟩
  · intro agree; apply m ys sy
    rintro ⟨f,g⟩ tp x mx hx
    simp [ps] at tp
    simp [hit] at hx ⊢
    apply Classical.byContradiction; intro hn
    have h : ∀ y ∈ ys, f y = g y := fun y my => Classical.byContradiction (fun ne => hn ⟨y,my,ne⟩)
    exact hx ((agree f tp.1 g tp.2).mp h x mx)
  · rintro rfl f mf g mg
    refine ⟨?_,fun h y hy => h y (s.subset hy)⟩
    intro h x mx; apply Classical.byContradiction; intro hx
    obtain ⟨y,my,hy⟩ := c (f,g) (by simp [ps,mf,mg]) x mx (by simp [hit,hx])
    simp [hit,h y my] at hy

#print axioms Contrast.basis_exact
end Contrast
