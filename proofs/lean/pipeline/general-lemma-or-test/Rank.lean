-- proof-id: pf-e9fe9aabc106
import roots.End

namespace Dependency
variable {n : Nat}
abbrev Lines (n : Nat) := Book (Fin n)

def down (b : Lines n) (height : Fin n → Nat) : Bool :=
  decide (∀ i, (match b i with
    | .inl _ => true
    | .inr (j,_) => decide (height j < height i)) = true)

def region (b : Lines n) (mark : Fin n → Bool) : Bool :=
  decide ((∃ i, mark i = true) ∧ ∀ i, (match b i with
    | .inl _ => !mark i
    | .inr (j,_) => mark i == mark j) = true)

variable {b : Lines n}

theorem down_ok {r : Fin n → Nat} (h : down b r = true) : unique b := by
  apply determines
  unfold down at h
  have H := of_decide_eq_true h
  have aux : ∀ k, ∀ i, r i < k → ∃ d, Ends b i d := by
    intro k
    induction k with
    | zero => intro i h; omega
    | succ k ih =>
      intro i hi
      have p := H i
      cases e : b i with
      | inl d => exact ⟨_,.base e⟩
      | inr x =>
        obtain ⟨j,s⟩ := x
        have lt : r j < r i := by simpa [e] using p
        obtain ⟨_,q⟩ := ih j (by omega)
        exact ⟨_,.step e q⟩
  exact fun i => aux _ i (Nat.lt_succ_self _)

theorem region_ok {r : Fin n → Bool} (h : region b r = true) : ¬ unique b := by
  unfold region at h
  obtain ⟨p,H⟩ := of_decide_eq_true h
  refine flip (f := fun i => r i = true) ⟨p,?_,?_⟩
  · intro i d e
    simpa [e] using H i
  · intro i j s e
    have hs : r i = r j := by simpa [e] using H i
    dsimp
    rw [hs]

#print axioms down_ok
#print axioms region_ok
end Dependency
