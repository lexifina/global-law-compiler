import Std
namespace WllLemmas.MandatoryRoster
/-- A distinct list of compulsory recipients exceeding the capacity precludes
any roster, even one allowing duplicate slots or unfilled seats. le685. -/
theorem excess {α : Type} (required : List α) (cap : Nat) (unique : required.Nodup)
    (over : cap < required.length) (roster : List α) (bounded : roster.length ≤ cap)
    (all : ∀ x ∈ required, x ∈ roster) : False :=
  Nat.not_lt_of_ge (Nat.le_trans (unique.length_le_of_subset all) bounded) over
end WllLemmas.MandatoryRoster
