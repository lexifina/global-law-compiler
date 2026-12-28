/-
WllLemmas.MisNegatedUnless (IMPROVER #5, 19 Dec 2026).
A rule "X applies unless (i) a, or (ii) b and r, or (iii) c and s" rendered as
"X applies if (i) not a, or (ii) not b and not r, or (iii) not c and not s" (each clause negated, connectives kept).
The rendering grants in every case the rule grants, and more: exactly where the true rule refuses through any
exception while (i) fails, or where (i) holds but some later clause is negated in full.
-/
namespace WllLemmas.MisNegatedUnless

def unlessRule (a b r c s : Bool) : Bool := !(a || (b && r) || (c && s))
def misNegated (a b r c s : Bool) : Bool := !a || (!b && !r) || (!c && !s)

theorem weaker : ∀ a b r c s : Bool, unlessRule a b r c s = true → misNegated a b r c s = true := by decide

theorem extra_exactly : ∀ a b r c s : Bool,
    (misNegated a b r c s = true ∧ unlessRule a b r c s = false) ↔
    ((a = false ∧ ((b && r) || (c && s)) = true) ∨ (a = true ∧ ((!b && !r) || (!c && !s)) = true)) := by decide

/-- Whenever clause (i) fails, the rendering grants, whatever the other clauses say. -/
theorem first_clause_decides : ∀ b r c s : Bool, misNegated false b r c s = true := by decide

end WllLemmas.MisNegatedUnless
