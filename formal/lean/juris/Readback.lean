import Juris
open Juris
-- Private arithmetic readback only. No new theorem declarations.
-- 0: loop_no rank hypothesis; 1-3: gap_verified & overlap_spec;
-- 4: omitted_spec; 5: adjacent_spec; 6: gap_verified on child;
-- 7: touch_spec with effect equality; 8: empty_spec and gap_verified.
def verdict : List Int → Option Bool
  | 4 :: n :: xs => do
    if n ≤ 0 || n.toNat > xs.length then none else
    return omitted (xs.drop n.toNat) (xs.take n.toNat)
  | 5 :: xs => do
    if xs.length < 2 then none else
    return adj (fun a b : Int => decide (b < a)) xs
  | [6,a,b,c,d] => do
    if a > b || c > d then none else
    return gapTest (c,d) [(a,b)]
  | [7,a,b,c,d,e,f] => do
    if a > b || c > d then none else
    return e != f && touch (a,b) (c,d)
  | 8 :: n :: xs => do
    if n ≤ 0 || 2*n.toNat > xs.length || xs.length % 2 != 0 then none else
    let pairs := (List.range (xs.length / 2)).map (fun i => (xs[2*i]?.getD 0,xs[2*i+1]?.getD 0))
    if !pairs.all (fun e => decide (e.1 ≤ e.2)) then none else
    let permitted := pairs.take n.toNat
    let d := permitted.foldl (fun p q => (max p.1 q.1, min p.2 q.2)) (permitted.headD (0,0))
    if (!(permitted.all (fun p => permitted.all (touch p)))) != decide (d.2 < d.1) then none else
    return decide (d.2 < d.1) || !(gapTest d (pairs.drop n.toNat))
  | 0 :: n :: xs => do
    if n ≤ 0 then none else
    let rs := (xs.take n.toNat).toArray
    let tail := xs.drop n.toNat
    let r := fun i : Int => rs[i.toNat]?.getD 0
    if tail.isEmpty || tail.length % 2 != 0 || tail.any (fun i => decide (i < 0 ∨ i ≥ n)) then none else
    let pairs := (List.range (tail.length / 2)).map (fun i => (tail[2*i]?.getD 0, tail[2*i+1]?.getD 0))
    return !(pairs.all (fun e => decide (r e.1 < r e.2)))
  | mode :: a :: b :: xs => do
    if a > b || mode < 1 || mode > 3 || xs.length % 2 != 0 then none else
    let pairs := (List.range (xs.length / 2)).map (fun i => (xs[2*i]?.getD 0,xs[2*i+1]?.getD 0))
    if !pairs.all (fun e => decide (a ≤ e.1 ∧ e.1 ≤ e.2 ∧ e.2 ≤ b)) then none else
    return (mode != 2 && gapTest (a,b) pairs) || (mode != 1 && intersect pairs)
  | _ => none

def main : IO Unit := do
  let stdin ← IO.getStdin
  repeat
    let line ← stdin.getLine
    if line.isEmpty then break
    match ((line.trimAscii.toString.splitOn " ").mapM String.toInt?).bind verdict with
    | some b => IO.println (if b then "1" else "0")
    | none => IO.println "?"
