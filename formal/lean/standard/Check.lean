import Memo
open Support
/- One line: n, b, then per node: fixed, outside, asserted, rank, n incoming weights.
   Output: valid bit, n low bits, n high bits, n possible-discrepancy bits. Internal test channel. -/
private def checkRow (r : List Nat) : Option String := do
  let n :: b :: tail := r | none
  guard (b < 2 && n ≤ 6 && tail.length == n * (n+4))
  let a := tail.toArray
  let get := fun (i : Fin n) (j : Nat) => a[(n+4)*i.val+j]!
  let all := List.finRange n
  guard (all.all (fun i => get i 2 < 2 && get i (4+i.val) == 0))
  let hw (i : Fin n) : Holding n := ⟨get i 0, fun j => get i (4+j.val), get i 1⟩
  guard (all.all (fun i => 0 < (hw i).gross))
  let f := Threshold.system fun i => (hw i).row
  let x : Mask n := fun i => get i 2 == 1
  let rank := fun i => get i 3
  let print := fun p : Bool => if p then "1" else "0"
  let bits := fun z : Mask n => String.join (all.map fun i => print (z i))
  let ends := f.endpoints
  return print (f.validate (b == 1) x rank) ++ bits ends.1 ++ bits ends.2 ++ bits (fun i => ends.2 i && !ends.1 i)

def main : IO Unit := do
  let stdin ← IO.getStdin
  repeat
    let l ← stdin.getLine
    if l.isEmpty then break
    let result := (l.trimAscii.toString.splitOn " ").mapM String.toNat? >>= checkRow
    IO.println (result.getD "x")
