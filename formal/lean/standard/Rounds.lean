import Ballots
namespace Runoff.Poll
open Rank Name Outcome

theorem optimum : (∃ l : Box, l.length = 21 ∧ count l) ∧
    ∀ l : Box, count l → 21 ≤ l.length := by
  exact ⟨(exact_size 21).mpr minimum.1, fun l h =>
    minimum.2 _ ((exact_size l.length).mp ⟨l,rfl,h⟩)⟩

theorem least (l : Box) (h : count l) : 21 ≤ l.length := optimum.2 l h

def code : Outcome → Nat
| order => 0
| direct => 1
| absent => 2
| draw => 3
| win => 4
| loss => 5

def report (l : List Rank) :=
  [tally l none A, tally l none B, tally l none C, tally l (some C) A,
   tally l (some B) A,code (poll l)]

def inspect (l : Box) : List Nat :=
  [l.length,(valid l).toNat,(count l).toNat] ++ report (early l) ++ report (late l)

#print axioms optimum
end Runoff.Poll
