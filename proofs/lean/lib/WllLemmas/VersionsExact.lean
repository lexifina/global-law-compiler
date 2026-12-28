import WllLemmas.Versions
/-!
WllLemmas.VersionsExact. Two language versions, each with a narrowest reading `lo` and a widest reading `hi`.
* `forced_apart_iff`: every pair of faithful readings gives different answers on case x iff one version covers x even
  at its narrowest and the other excludes it even at its widest.
* `forced_same_iff` : every pair gives the same answer on x iff both cover it at their narrowest or both exclude it at
  their widest.
Each equivalence carries its own control: off the stated region some pair of readings behaves otherwise.
-/
namespace WllLemmas.Versions

theorem faithful_lo {α : Type} {lo hi : α → Bool} (h : ∀ x, lo x = true → hi x = true) : Faithful lo hi lo :=
  fun x => ⟨id, h x⟩
theorem faithful_hi {α : Type} {lo hi : α → Bool} (h : ∀ x, lo x = true → hi x = true) : Faithful lo hi hi :=
  fun x => ⟨h x, id⟩

theorem forced_apart_iff {α : Type} (lo₁ hi₁ lo₂ hi₂ : α → Bool) (h₁ : ∀ x, lo₁ x = true → hi₁ x = true)
    (h₂ : ∀ x, lo₂ x = true → hi₂ x = true) (x : α) :
    (∀ R S, Faithful lo₁ hi₁ R → Faithful lo₂ hi₂ S → R x ≠ S x) ↔
      (lo₁ x = true ∧ hi₂ x = false) ∨ (lo₂ x = true ∧ hi₁ x = false) := by
  constructor
  · intro h
    have a := h _ _ (faithful_lo h₁) (faithful_hi h₂)
    have b := h _ _ (faithful_hi h₁) (faithful_lo h₂)
    have e := h _ _ (faithful_lo h₁) (faithful_lo h₂)
    have c := h₁ x
    have d := h₂ x
    revert a b c d e
    cases lo₁ x <;> cases hi₁ x <;> cases lo₂ x <;> cases hi₂ x <;> decide
  · rintro h R S hR hS
    have a := hR x
    have b := hS x
    revert h a b
    cases lo₁ x <;> cases hi₁ x <;> cases lo₂ x <;> cases hi₂ x <;> cases R x <;> cases S x <;> decide

theorem forced_same_iff {α : Type} (lo₁ hi₁ lo₂ hi₂ : α → Bool) (h₁ : ∀ x, lo₁ x = true → hi₁ x = true)
    (h₂ : ∀ x, lo₂ x = true → hi₂ x = true) (x : α) :
    (∀ R S, Faithful lo₁ hi₁ R → Faithful lo₂ hi₂ S → R x = S x) ↔
      (lo₁ x = true ∧ lo₂ x = true) ∨ (hi₁ x = false ∧ hi₂ x = false) := by
  constructor
  · intro h
    have a := h _ _ (faithful_lo h₁) (faithful_hi h₂)
    have b := h _ _ (faithful_hi h₁) (faithful_lo h₂)
    have c := h₁ x
    have d := h₂ x
    revert a b c d
    cases lo₁ x <;> cases hi₁ x <;> cases lo₂ x <;> cases hi₂ x <;> decide
  · rintro h R S hR hS
    have a := hR x
    have b := hS x
    revert h a b
    cases lo₁ x <;> cases hi₁ x <;> cases lo₂ x <;> cases hi₂ x <;> cases R x <;> cases S x <;> decide

end WllLemmas.Versions
#print axioms WllLemmas.Versions.forced_apart_iff
#print axioms WllLemmas.Versions.forced_same_iff
