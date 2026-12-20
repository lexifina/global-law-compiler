import substance.Transitions

namespace Transition.Image

inductive Cell where
  | root : Node → Cell
  | kids : Forest → Cell

/-- Typed stack. No implicit conversion of a bare forest to a rule. -/
def readBack : List Ins → List Cell → Option Node
  | [], [.root n] => some n
  | .openList :: p, st => readBack p (.kids .empty :: st)
  | .closeRule g :: p, .kids f :: st => readBack p (.root (.guard g f) :: st)
  | .merge :: p, .kids f :: .root n :: st => readBack p (.kids (.more n f) :: st)
  | _, _ => none

/-- For a supplied program either reject it or return its rule and actual VM answer. -/
def recover (p : List Ins) : Option (Node × Bool) := do
  let n ← readBack p []
  let [b] ← execute p [] | none
  return (n,b)

end Transition.Image
