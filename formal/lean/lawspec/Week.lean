import Civil
open Juris
namespace Week
abbrev Input := Nat × Nat × Nat × Fin 7
def flag (x : Input) := decide (ordinal x.1 x.2.1 x.2.2.1 % 7 ≠ x.2.2.2.val)
def deviation (x : Input) : Prop :=
  ¬∃ weeks, ordinal x.1 x.2.1 x.2.2.1 = 7 * weeks + x.2.2.2.val
end Week
