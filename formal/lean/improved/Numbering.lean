import Sequence
open Juris
namespace Numbering
abbrev Input := List Int
def flag (x : Input) := doubled x || jumps x
def deviation (x : Input) : Prop :=
  (∃ l a r, x = l ++ a :: a :: r) ∨
  ∃ l a b r, x = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b
end Numbering
