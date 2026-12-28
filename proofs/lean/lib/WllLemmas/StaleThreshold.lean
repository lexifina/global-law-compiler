/-
WllLemmas.StaleThreshold (IMPROVER #8, 19 Dec 2026).
A route open to minors (age < M) from age E serves exactly the ages in [E, M).
It is dead for every age exactly when M ≤ E, so lowering the majority age to the
route's own age kills a route that served real people before. Whether that is an
error of the law then turns on one premise only: is the route still in force after
the lowering. Core Lean 4.35.0, no Mathlib.
-/
namespace WllLemmas.StaleThreshold

/-- open to a person aged a: still a minor (a < M) and at least the route's age E -/
def openAt (M E a : Nat) : Prop := a < M ∧ E ≤ a

theorem open_iff (M E a : Nat) : openAt M E a ↔ E ≤ a ∧ a < M := by
  unfold openAt
  constructor
  · rintro ⟨h1, h2⟩; exact ⟨h2, h1⟩
  · rintro ⟨h1, h2⟩; exact ⟨h2, h1⟩

/-- dead for every age exactly when the majority age is at or below the route's age -/
theorem dead_iff (M E : Nat) : (∀ a, ¬ openAt M E a) ↔ M ≤ E := by
  constructor
  · intro h
    rcases Nat.lt_or_ge E M with hlt | hge
    · exact absurd ⟨hlt, Nat.le_refl E⟩ (h E)
    · exact hge
  · rintro h a ⟨h1, h2⟩
    omega

/-- the youngest person served when the route is live -/
theorem open_witness (M E : Nat) (h : E < M) : openAt M E E := ⟨h, Nat.le_refl E⟩

/-- lowering the majority from M to M' (E unchanged) kills a live route iff M' ≤ E < M -/
theorem killed_by_lowering (M M' E : Nat) (hlive : E < M) (hdead : M' ≤ E) :
    (∃ a, openAt M E a) ∧ ∀ a, ¬ openAt M' E a :=
  ⟨⟨E, open_witness M E hlive⟩, (dead_iff M' E).2 hdead⟩

/-- exact: the change from M to M' kills a live route iff M' ≤ E < M -/
theorem killed_iff (M M' E : Nat) : ((∃ a, openAt M E a) ∧ ∀ a, ¬ openAt M' E a) ↔ M' ≤ E ∧ E < M := by
  rw [dead_iff]
  exact ⟨fun ⟨⟨_, h1, h2⟩, h⟩ => ⟨h, Nat.lt_of_le_of_lt h2 h1⟩, fun ⟨h, hl⟩ => ⟨⟨E, open_witness M E hl⟩, h⟩⟩

/-- "a provision in force that applies to no one" at some version, for any status map:
    it holds exactly at the versions where the route is dead and the status says in force -/
theorem defect_iff {V : Type} (inForce : V → Prop) (M E : V → Nat) :
    (∃ v, inForce v ∧ ∀ a, ¬ openAt (M v) (E v) a) ↔ ∃ v, inForce v ∧ M v ≤ E v := by
  constructor
  · rintro ⟨v, hi, hd⟩; exact ⟨v, hi, (dead_iff _ _).1 hd⟩
  · rintro ⟨v, hi, hle⟩; exact ⟨v, hi, (dead_iff _ _).2 hle⟩

#print axioms dead_iff
#print axioms killed_by_lowering
#print axioms killed_iff
#print axioms defect_iff
end WllLemmas.StaleThreshold
