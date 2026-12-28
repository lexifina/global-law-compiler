/-!
WllLemmas.FirstTime (RDLN-I, le131-7r). "The date when X becomes Y": the first day a status holds.
Standard axioms only, no sorry.
-/
namespace WllLemmas.FirstTime

/-- `becomes p d`: day `d` is the first day on which status `p` holds. -/
def becomes (p : Nat → Prop) (d : Nat) : Prop := p d ∧ ∀ s, s < d → ¬ p s

/-- If the status holds on some day, there is a first such day (Nat is well-ordered). -/
theorem exists_becomes_of (p : Nat → Prop) : ∀ t, p t → ∃ d, becomes p d := by
  intro t
  induction t using Nat.strongRecOn with
  | _ t ih =>
    intro ht
    by_cases h : ∃ s, s < t ∧ p s
    · obtain ⟨s, hs, hps⟩ := h
      exact ih s hs hps
    · exact ⟨t, ht, fun s hs hps => h ⟨s, hs, hps⟩⟩

/-- A "date when the status is acquired" exists iff the status ever holds. Used by le131-7r. -/
theorem exists_becomes_iff (p : Nat → Prop) : (∃ d, becomes p d) ↔ ∃ t, p t :=
  ⟨fun ⟨d, hd, _⟩ => ⟨d, hd⟩, fun ⟨t, ht⟩ => exists_becomes_of p t ht⟩

/-- The first day is unique. -/
theorem becomes_unique (p : Nat → Prop) {d e : Nat} (hd : becomes p d) (he : becomes p e) :
    d = e := by
  rcases Nat.lt_trichotomy d e with h | h | h
  · exact absurd hd.1 (he.2 d h)
  · exact h
  · exact absurd he.1 (hd.2 e h)

/-- A date rule keyed on status `q` gives no date on any history where `q` never holds, whatever
other status `p` (the trigger of the right) does: the right is then undated. -/
theorem undated_of_never (p q : Nat → Prop) (hq : ∀ t, ¬ q t) (hp : ∃ t, p t) :
    (∃ d, becomes p d) ∧ ¬ ∃ d, becomes q d :=
  ⟨(exists_becomes_iff p).2 hp, fun ⟨d, hd, _⟩ => hq d hd⟩

end WllLemmas.FirstTime
