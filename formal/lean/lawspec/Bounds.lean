import Cells
open Juris
namespace Bounds
abbrev Input := Int × Int × Int × Int
def flag (x : Input) :=
  gapTest (x.1,x.2.2.2) [(x.1,x.2.1),(x.2.2.1,x.2.2.2)] || touch (x.1,x.2.1) (x.2.2.1,x.2.2.2)
def deviation (x : Input) : Prop :=
  (∃ y, uncovered (x.1,x.2.2.2) [(x.1,x.2.1),(x.2.2.1,x.2.2.2)] y) ∨
  ∃ y, hit (x.1,x.2.1) y ∧ hit (x.2.2.1,x.2.2.2) y
end Bounds
