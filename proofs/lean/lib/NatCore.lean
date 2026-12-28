import Juris.Literal
/-!
# National numbering and calendar facts (17 Dec 2026)

Frozen meaning (written before any proof): a numbered sequence `xs` of a country's law is *clean* when no number occurs
twice and no two neighbours leave a number out (`a, b` with some `z`, `a < z < b`). A written date is *possible* when it
is a Gregorian date (`Juris.greg`). Both are stated from the gate-passed specs of `formal/Juris/Literal.lean`
(`duplicate_spec`, `jump_spec`, `calendar_spec`), not from the programs.

Program: `bad` decides cleanness in linear time on strictly increasing sequences (almost all) and falls back to
`Juris.dupTest` only when a descent occurs. `bad_iff` proves it right for every input, once; each national theorem is
`national_of_filter` instantiated with a kernel-evaluated `filter` over the extracted data.
-/
namespace National
open Juris

/-- Frozen: a clean numbered sequence. -/
def Clean (xs : List Int) : Prop :=
  xs.Nodup ∧ ¬ ∃ l a b r, xs = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b

/-- Neighbours that do not increase (a descent or a repeat). -/
def desc (xs : List Int) : Bool := adj (fun a b => decide (b ≤ a)) xs

theorem pairwise_of_desc_false : ∀ xs : List Int, desc xs = false → xs.Pairwise (· < ·)
  | [], _ => List.Pairwise.nil
  | [_], _ => List.pairwise_singleton _ _
  | a :: b :: r, h => by
    simp only [desc, adj, Bool.or_eq_false_iff, decide_eq_false_iff_not, Int.not_le] at h
    have ih := pairwise_of_desc_false (b :: r) h.2
    refine List.Pairwise.cons ?_ ih
    intro y hy
    rcases List.mem_cons.mp hy with rfl | hy
    · exact h.1
    · exact Int.lt_trans h.1 (List.rel_of_pairwise_cons ih hy)

theorem nodup_of_desc_false (xs : List Int) (h : desc xs = false) : xs.Nodup :=
  (pairwise_of_desc_false xs h).imp (fun h => Int.ne_of_lt h)

/-- The program run over the data. -/
def bad (xs : List Int) : Bool := jumps xs || (desc xs && dupTest xs)

theorem descdup_iff (xs : List Int) : (desc xs && dupTest xs) = true ↔ ¬ xs.Nodup := by
  cases h : desc xs
  · simp [nodup_of_desc_false xs h]
  · simp [duplicate_spec]

/-- Proved once, for every input. -/
theorem bad_iff (xs : List Int) : bad xs = true ↔ ¬ Clean xs := by
  unfold bad Clean
  rw [Bool.or_eq_true, descdup_iff, jump_spec]
  constructor
  · rintro (h | h) ⟨h1, h2⟩
    · exact h2 h
    · exact h h1
  · intro h
    by_cases hj : ∃ l a b r, xs = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b
    · exact Or.inl hj
    · exact Or.inr (fun hn => h ⟨hn, hj⟩)

/-- National theorem shape: the exceptions of a body of sequences are exactly the kernel-computed filter. -/
theorem national_of_filter (L E : List (List Int)) (h : L.filter bad = E) :
    ∀ xs ∈ L, (¬ Clean xs ↔ xs ∈ E) := by
  intro xs hx
  rw [← h, List.mem_filter, bad_iff]
  simp [hx]

/-- Chunked form: the data is a concatenation of chunks, each decided separately. -/
theorem filter_chunks {α : Type} (p : α → Bool) (Ls Es : List (List α)) (h : Ls.map (fun L => L.filter p) = Es) :
    (Ls.flatten).filter p = Es.flatten := by
  rw [← h, List.filter_flatten]

/-- A date written as day `d` of month `m` of year `y`. -/
abbrev Date := Nat × Nat × Nat
def badD (t : Date) : Bool := badDate t.1 t.2.1 t.2.2

theorem dates_of_filter (L E : List Date) (h : L.filter badD = E) :
    ∀ t ∈ L, (¬ greg t.1 t.2.1 t.2.2 ↔ t ∈ E) := by
  intro t ht
  rw [← h, List.mem_filter]
  simp only [badD, calendar_spec]
  simp [ht]

end National
