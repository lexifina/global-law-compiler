import VProof
import B3Bands
/-! Exact forms for the proofs that compare two versions of a rule (`defect/language-versions`) or the rows of a band
table (`defect/threshold-or-boundary`). Each theorem there shows one input at which the fault appears and the least such
input. The lemmas below give the whole set of such inputs as a condition `c` of the same small language, decided by the
same proved checker: it accepts `c` exactly when `c` describes that set (`*_iff`), so a set that is one value too wide or
too narrow is refused. -/
namespace Versions

/-- The inputs on which two conditions give different answers. -/
def xor (a b : Cond) : Cond := .or (.and a (.not b)) (.and b (.not a))

theorem eval_xor (v : Input) (a b : Cond) : eval v (xor a b) = true ↔ eval v a ≠ eval v b := by
  simp only [xor, eval]; cases eval v a <;> cases eval v b <;> decide

theorem agree_iff (s : Schema) (d c : Cond) :
    check s d c = none ↔ ∀ v, Valid s v → (eval v d = true ↔ eval v c = true) := by
  rw [(check_correct s d c).1]
  exact forall_congr' fun v => forall_congr' fun _ => Bool.eq_iff_iff

/-- `c` is exactly where the two versions differ. -/
theorem differ_exact_iff (s : Schema) (a b c : Cond) :
    check s (xor a b) c = none ↔ ∀ v, Valid s v → (eval v a ≠ eval v b ↔ eval v c = true) := by
  simp only [agree_iff, eval_xor]
theorem differ_exact {s : Schema} {a b c : Cond} (h : check s (xor a b) c = none) :
    ∀ v, Valid s v → (eval v a ≠ eval v b ↔ eval v c = true) := (differ_exact_iff s a b c).mp h

end Versions
namespace B3
open Versions

/-- `c` is exactly where both rows of a table apply. -/
theorem overlap_exact_iff (s : Schema) (a b : Row) (c : Cond) :
    check s (.and a.1 b.1) c = none ↔
      ∀ v, Valid s v → (eval v a.1 = true ∧ eval v b.1 = true ↔ eval v c = true) := by
  simp only [agree_iff, eval, Bool.and_eq_true]
theorem overlap_exact {s : Schema} {a b : Row} {c : Cond} (h : check s (.and a.1 b.1) c = none) :
    ∀ v, Valid s v → (eval v a.1 = true ∧ eval v b.1 = true ↔ eval v c = true) := (overlap_exact_iff s a b c).mp h

/-- `c` is exactly the part of the table's domain that no row reaches. -/
theorem gap_exact_iff (s : Schema) (dom : Cond) (rows : List Row) (c : Cond) :
    check s (.and dom (.not (anyRow rows))) c = none ↔
      ∀ v, Valid s v → (eval v dom = true ∧ (∀ r ∈ rows, eval v r.1 = false) ↔ eval v c = true) := by
  simp only [agree_iff, eval, Bool.and_eq_true, Bool.not_eq_true', eval_anyRow_false]
theorem gap_exact {s : Schema} {dom : Cond} {rows : List Row} {c : Cond}
    (h : check s (.and dom (.not (anyRow rows))) c = none) :
    ∀ v, Valid s v → (eval v dom = true ∧ (∀ r ∈ rows, eval v r.1 = false) ↔ eval v c = true) :=
  (gap_exact_iff s dom rows c).mp h

/-! Controls: "under 18" against "18 or under" differs at 18 only; a set that also holds 17, or nothing, is refused. -/
example : check [⟨0, none⟩] (xor (.cmp 0 .lt 18) (.cmp 0 .le 18)) (.cmp 0 .eq 18) = none := by decide
example : check [⟨0, none⟩] (xor (.cmp 0 .lt 18) (.cmp 0 .le 18)) (.between 0 17 true 18 true) = some [17] := by decide
example : check [⟨0, none⟩] (xor (.cmp 0 .lt 18) (.cmp 0 .le 18)) .ff = some [18] := by decide

end B3
