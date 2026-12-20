import Inputs
import BasisProof
open Contrast

def panel : List (Trial → Bool) :=
  [Trial.live, Trial.alt, Trial.erased, (fun _ => true), (fun _ => false), (fun r => !r.live)]

def serial (ts : List Trial) : String := String.intercalate "," (ts.map fun t => toString t.index)
def showRow (x : Trial) : String :=
  String.join (panel.map fun f => if f x then "1" else "0")

def exercise (rules : List (Trial → Bool)) (ts : List Trial) : IO Unit := do
  let kept := basis rules ts
  IO.println (serial kept)

def main : IO Unit := do
  for ts in suites do
    IO.println (String.intercalate "," (ts.map showRow))
    exercise panel ts
    exercise panel.reverse ts
    exercise (panel ++ panel) ts
  exercise panel []
  exercise [] (suites.flatten)
  exercise [Trial.live] (suites.flatten)
