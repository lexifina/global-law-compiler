/-
  B3Bands (bulk review B3, 17 Dec 2026): ONE theory for band tables (scales, classifications by size, age,
  duration, amount), derived once from the proved version checker (Versions.check_correct, frozen claim
  VClaim.lean). A band table is a list of rows (condition over typed facts, class it gives) and a domain
  (the inputs the table is meant to classify, e.g. the lawful range of the measure).
  Defects: `Overlap` (one valid input meets two rows that give different classes) and `Gap` (a valid
  input of the domain meets no row). Both are decided by the same compiled checker that is proved sound,
  complete and least: no new decision procedure, only two corollaries.
-/
import VProof
namespace B3
open Versions

/-- one row of a band table: a condition on the facts, and the class (consequence) it gives -/
abbrev Row := Cond × Nat

/-- two rows giving different classes both apply to one valid input -/
def Overlap (s : Schema) (a b : Row) : Prop :=
  a.2 ≠ b.2 ∧ ∃ v, Valid s v ∧ eval v a.1 = true ∧ eval v b.1 = true

/-- some row applies -/
def anyRow : List Row → Cond
  | [] => .ff
  | r :: rs => .or r.1 (anyRow rs)

theorem eval_anyRow_false (v : Input) : ∀ rows : List Row,
    eval v (anyRow rows) = false ↔ ∀ r ∈ rows, eval v r.1 = false
  | [] => by simp [anyRow, eval]
  | r :: rs => by simp [anyRow, eval, eval_anyRow_false v rs]

/-- a valid input of the table's domain to which no row applies -/
def Gap (s : Schema) (dom : Cond) (rows : List Row) : Prop :=
  ∃ v, Valid s v ∧ eval v dom = true ∧ ∀ r ∈ rows, eval v r.1 = false

/-- the checker decides overlap: a witness it returns for `a ∧ b` against `never` is an overlap -/
theorem overlap_of_check (s : Schema) (a b : Row) (w : Input) (_hne : a.2 ≠ b.2)
    (h : check s (.and a.1 b.1) .ff = some w) :
    Valid s w ∧ eval w a.1 = true ∧ eval w b.1 = true := by
  have hs := ((check_correct s _ _).2 w h).1
  refine ⟨hs.1, ?_⟩
  have h2 := hs.2
  simp only [eval] at h2
  cases ha : eval w a.1 <;> cases hb : eval w b.1 <;> simp_all

theorem overlap_iff_check (s : Schema) (a b : Row) (hne : a.2 ≠ b.2) :
    Overlap s a b ↔ check s (.and a.1 b.1) .ff ≠ none := by
  constructor
  · rintro ⟨_, v, hv, ha, hb⟩ hn
    have hag := ((check_correct s _ _).1).1 hn
    have := hag v hv
    simp [eval, ha, hb] at this
  · intro h
    match hc : check s (.and a.1 b.1) .ff with
    | none => exact absurd hc h
    | some w => exact ⟨hne, w, overlap_of_check s a b w hne hc⟩

/-- the checker decides gaps: a witness it returns for `dom` against `dom ∧ some row` is a gap -/
theorem gap_of_check (s : Schema) (dom : Cond) (rows : List Row) (w : Input)
    (h : check s dom (.and dom (anyRow rows)) = some w) : Gap s dom rows := by
  have hs := ((check_correct s _ _).2 w h).1
  have h2 := hs.2
  simp only [eval] at h2
  have hd : eval w dom = true := by cases hd : eval w dom <;> simp_all
  have hr : eval w (anyRow rows) = false := by cases hr : eval w (anyRow rows) <;> simp_all
  exact ⟨w, hs.1, hd, (eval_anyRow_false w rows).1 hr⟩

end B3
