/-
WllLemmas.Versions: equally authentic language versions of one provision, each read at its strictest
and at its loosest faithful reading (19 Dec 2026). Standard axioms only, no sorry.
Used by: RDLN-C, RDLN-E (CH SR 101 DE/FR/IT). Import with `import WllLemmas.Versions`.
RDLN-E added `common_iff` and `diverge_iff_witness` (any number of versions; classical, standard axioms).

A reading is a Bool-valued rule over one shared typed model (true = the rule applies). For each version,
`lo` is its narrowest faithful reading and `hi` its widest; every faithful reading R lies between them.
The versions "overlap" when one reading R is faithful to all of them (nothing to ask). They "diverge"
when no such R exists; a single case x that one version covers even at its narrowest and another
excludes even at its widest proves it, and x is the plain question to ask.
-/
namespace WllLemmas.Versions

/-- R is a faithful reading of a version whose narrowest faithful reading is `lo` and widest is `hi`. -/
def Faithful {α : Type} (lo hi R : α → Bool) : Prop :=
  ∀ x, (lo x = true → R x = true) ∧ (R x = true → hi x = true)

/-- Two versions share a faithful reading iff each one's narrowest reading stays inside the other's
    widest reading (given lo ≤ hi for both). -/
theorem common_two_iff {α : Type} (lo₁ hi₁ lo₂ hi₂ : α → Bool)
    (h₁ : ∀ x, lo₁ x = true → hi₁ x = true) (h₂ : ∀ x, lo₂ x = true → hi₂ x = true) :
    (∃ R, Faithful lo₁ hi₁ R ∧ Faithful lo₂ hi₂ R) ↔
      ((∀ x, lo₁ x = true → hi₂ x = true) ∧ (∀ x, lo₂ x = true → hi₁ x = true)) := by
  constructor
  · rintro ⟨R, hR₁, hR₂⟩
    exact ⟨fun x hx => (hR₂ x).2 ((hR₁ x).1 hx), fun x hx => (hR₁ x).2 ((hR₂ x).1 hx)⟩
  · rintro ⟨a, b⟩
    refine ⟨fun x => lo₁ x || lo₂ x, fun x => ⟨?_, ?_⟩, fun x => ⟨?_, ?_⟩⟩
    · intro hx; simp [hx]
    · intro hx
      cases h : lo₁ x
      · simp [h] at hx; exact b x hx
      · exact h₁ x h
    · intro hx; simp [hx]
    · intro hx
      cases h : lo₁ x
      · simp [h] at hx; exact h₂ x hx
      · exact a x h

/-- Divergence from one witness, for any number of versions indexed by ι: if version i covers x even
    at its narrowest and version j excludes x even at its widest, no reading is faithful to all. -/
theorem no_common_of_witness {α ι : Type} (lo hi : ι → α → Bool) (i j : ι) (x : α)
    (hi_ : lo i x = true) (hj : hi j x = false) :
    ¬ ∃ R : α → Bool, ∀ k, Faithful (lo k) (hi k) R := by
  rintro ⟨R, hR⟩
  have h1 : R x = true := ((hR i) x).1 hi_
  have h2 : hi j x = true := ((hR j) x).2 h1
  rw [hj] at h2
  exact Bool.false_ne_true h2

/-- Two-version form of `no_common_of_witness`. -/
theorem no_common_two_of_witness {α : Type} (lo₁ hi₁ lo₂ hi₂ : α → Bool) (x : α)
    (h₁ : lo₁ x = true) (h₂ : hi₂ x = false) :
    ¬ ∃ R, Faithful lo₁ hi₁ R ∧ Faithful lo₂ hi₂ R := by
  rintro ⟨R, hR₁, hR₂⟩
  have := (hR₂ x).2 ((hR₁ x).1 h₁)
  rw [h₂] at this
  exact Bool.false_ne_true this

/-- Any number of versions share a faithful reading iff every version's narrowest reading stays
    inside every version's widest reading. (No lo ≤ hi hypothesis needed: it is the case i = j.) -/
theorem common_iff {α ι : Type} (lo hi : ι → α → Bool) :
    (∃ R : α → Bool, ∀ k, Faithful (lo k) (hi k) R) ↔
      ∀ i j x, lo i x = true → hi j x = true := by
  constructor
  · rintro ⟨R, hR⟩ i j x h
    exact ((hR j) x).2 (((hR i) x).1 h)
  · intro h
    classical
    refine ⟨fun x => decide (∃ i, lo i x = true), fun k x => ⟨?_, ?_⟩⟩
    · intro hx
      exact decide_eq_true ⟨k, hx⟩
    · intro hx
      obtain ⟨i, hi'⟩ := of_decide_eq_true hx
      exact h i k x hi'

/-- Completeness of witnesses: the versions diverge iff some case is covered by one version even at
    its narrowest and excluded by another even at its widest. So listing every such (i, j, x) lists
    every question on which the versions part. -/
theorem diverge_iff_witness {α ι : Type} (lo hi : ι → α → Bool) :
    (¬ ∃ R : α → Bool, ∀ k, Faithful (lo k) (hi k) R) ↔
      ∃ i j x, lo i x = true ∧ hi j x = false := by
  rw [common_iff lo hi]
  constructor
  · intro h
    apply Classical.byContradiction
    intro hn
    apply h
    intro i j x hl
    cases hh : hi j x
    · exact absurd ⟨i, j, x, hl, hh⟩ hn
    · rfl
  · rintro ⟨i, j, x, hl, hh⟩ h
    have := h i j x hl
    rw [hh] at this
    exact Bool.false_ne_true this

end WllLemmas.Versions
