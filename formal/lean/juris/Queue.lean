import Juris.Finite
import Juris.Literal
open Juris
namespace StreamQ

def drop (a b : Int) := decide (a > b)
def review (a b : List Int) : List Bool :=
  [absent (b.headD 0) a, omitted a b, listsDiffer a b, dropOne a b,
   dupTest a, doubled a, jumps a, adj drop a]

def readList (s : String) : Option (List Int) := do
  let a ← (s.splitOn ",").mapM String.toInt?
  if a.length < 2 then none else some a

def tags (s : String) : Option String := do
  let [k,u,v] := s.trimAscii.toString.splitOn " " | none
  let a ← readList u
  let b ← readList v
  return k ++ " " ++ String.join ((review a b).map fun x => if x then "1" else "0")

-- A proof of either the declarative property or its negation; the only
-- premises are original equivalence and a kernel-checked reduction.
def polarity (v : Bool) (P : Prop) := if v then P else ¬P
theorem certify {b v : Bool} {P : Prop} (equiv : b = true ↔ P) (exec : b = v) : polarity v P := by
  cases v <;> simp_all [polarity]
end StreamQ

def main : IO Unit := do
  let input ← IO.getStdin
  repeat
    let line ← input.getLine
    if line.isEmpty then break
    let some v := StreamQ.tags line | throw (IO.userError "wrong shape")
    IO.println v
