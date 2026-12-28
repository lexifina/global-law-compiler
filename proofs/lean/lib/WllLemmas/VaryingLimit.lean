/-
WllLemmas.VaryingLimit (IMPROVER #6, 19 Dec 2026).
"not more than LIMIT" against "fewer than LIMIT" where LIMIT depends on the case (length, size, ...):
they differ in exactly one count per case, the limit itself; a fixed witness w found for one case separates
in another case iff that case's limit is w. Also: "fewer than LIMIT" is the exact complement of "at least LIMIT".
-/
namespace WllLemmas.VaryingLimit

theorem differ_exactly {α : Type} (lim : α → Nat) (x : α) (p : Nat) :
    (p ≤ lim x ∧ ¬ p < lim x) ↔ p = lim x := by omega

theorem never_reverse {α : Type} (lim : α → Nat) (x : α) (p : Nat) : p < lim x → p ≤ lim x := Nat.le_of_lt

theorem fixed_witness {α : Type} (lim : α → Nat) (w : Nat) (x : α) :
    (w ≤ lim x ∧ ¬ w < lim x) ↔ lim x = w := by omega

theorem fewer_is_not_atleast {α : Type} (lim : α → Nat) (x : α) (p : Nat) : p < lim x ↔ ¬ lim x ≤ p := by omega

end WllLemmas.VaryingLimit
