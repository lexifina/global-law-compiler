/-
WllLemmas.DeMorganSlip (RDLN-N, 19 Dec 2026). A rule "applies unless X and Y" (= not (X and Y)) rendered as
"applies if not X and not Y" (each part negated, the connective kept). The rendering never applies where the rule
does not, and it fails exactly where one of X, Y holds and the other does not. Core Lean, no axioms.
Used by: RDLN-N rdlnn-2 (Reg. 261/2004 art. 3(1)(b), CS). Sibling of WllLemmas.MisNegatedUnless.
-/
namespace WllLemmas.DeMorganSlip

def unlessBoth (x y : Bool) : Bool := !(x && y)
def slipped (x y : Bool) : Bool := !x && !y

theorem slipped_le : ∀ x y : Bool, slipped x y = true → unlessBoth x y = true := by decide

theorem lost_exactly : ∀ x y : Bool,
    (unlessBoth x y = true ∧ slipped x y = false) ↔ (x != y) = true := by decide

end WllLemmas.DeMorganSlip
