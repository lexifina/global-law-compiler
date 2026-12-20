import roots.Rank
namespace Dependency
variable {n : Nat}

/-- Check only the marked part. The witnesses need not include any incoming trees. -/
def trap (b : Lines n) (mark : Fin n → Bool) : Bool :=
  decide ((∃ i, mark i = true) ∧ ∀ i, mark i = true →
    (match b i with
      | .inl _ => false
      | .inr (j,_) => mark j) = true)

/-- A nonempty forward invariant part without constants exists precisely when
    the whole signed book fails to have exactly one assignment. -/
theorem trap_spec (b : Lines n) : (∃ r, trap b r = true) ↔ ¬ unique b := by
  rw [iff_total]
  constructor
  · rintro ⟨r,h⟩ t
    unfold trap at h
    obtain ⟨⟨i,hi⟩,step⟩ := of_decide_eq_true h
    have out {j d} (e : Ends b j d) : r j ≠ true := by
      induction e with
      | base eq => intro m; simpa [eq] using step _ m
      | step eq _ ih => intro m; apply ih; simpa [eq] using step _ m
    obtain ⟨_,p⟩ := t i
    exact out p hi
  · classical
    intro h
    let r (i : Fin n) := decide (¬ ∃ d, Ends b i d)
    refine ⟨r,decide_eq_true ?_⟩
    constructor
    · apply Classical.byContradiction; intro a
      apply h
      intro i
      apply Classical.byContradiction; intro f
      exact a ⟨i,decide_eq_true f⟩
    · intro i m
      have miss : ¬ ∃ d, Ends b i d := of_decide_eq_true m
      cases e : b i with
      | inl d => exact False.elim (miss ⟨d,.base e⟩)
      | inr pair =>
        obtain ⟨j,s⟩ := pair
        change r j = true
        apply decide_eq_true
        rintro ⟨d,p⟩
        exact miss ⟨_,.step e p⟩
end Dependency
