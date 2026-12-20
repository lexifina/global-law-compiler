import Fan
open Fan

def pairs : List Nat → Option (List (Nat × Nat))
  | a::b::xs => (pairs xs).map ((a,b) :: ·)
  | [] => some []
  | _ => none

def main : IO Unit := do
  let input ← IO.getStdin
  repeat
    let line ← input.getLine
    if line.isEmpty then break
    let some (key::d::keep::k::xs) := (line.trimAscii.toString.splitOn " ").mapM String.toNat?
      | throw <| IO.userError "bad row"
    let some es := pairs xs | throw <| IO.userError "odd leg count"
    let p : Input := ⟨d, es.toArray, keep⟩
    IO.println s!"{key} {es.length} {survives p k} {(candidates p).length}"
