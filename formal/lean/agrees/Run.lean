import CoreSigns
open Juris Transition

def digit (b : Bool) := if b then "1" else "0"

def main : IO Unit := do
  let input ← IO.getStdin
  repeat
    let s ← input.getLine
    if s.isEmpty then break
    let ss := s.trimAscii.toString.toList.map (· == '1')
    let flags := [false,true].map fun v =>
      digit (follow ss v) ++ ":" ++ String.join ((chain ss v).map digit)
    IO.println (String.intercalate " " flags)
