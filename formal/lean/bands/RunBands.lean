import Bands
open Shared

def describe (a b : Side) : String :=
  let firstTag := match pick a b with
    | none => "N"
    | some x => "Y" ++ toString x
  let one := fun (v : Bool × Bool) => match band a b v.1 v.2 with
    | none => "N"
    | some (l,h) => toString l ++ ":" ++ toString h
  String.intercalate " " (firstTag :: ([(false,false),(false,true),(true,false),(true,true)].map one))

def parsePair (line : String) : String := Id.run do
  let some [k,l,h,y,p,a,u,i,j,z,q,b] := (line.splitOn " ").mapM String.toInt? | return "bad"
  if k < 0 || u < 0 || a < 0 || b < 0 || p < 0 || p > 1 || q < 0 || q > 1 then return "bad"
  return describe ⟨k.toNat,l,h,y,p==1,a.toNat⟩ ⟨u.toNat,i,j,z,q==1,b.toNat⟩

def main : IO Unit := do
  let f ← IO.getStdin
  for line in (← f.readToEnd).splitOn "\n" do
    if line != "" then IO.println (parsePair line)
