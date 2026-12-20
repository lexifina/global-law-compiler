import Civil
open Juris
namespace Calendar
abbrev Input := Nat × Nat × Nat
def flag (x : Input) := badDate x.1 x.2.1 x.2.2
def deviation (x : Input) : Prop := ¬greg x.1 x.2.1 x.2.2
end Calendar
