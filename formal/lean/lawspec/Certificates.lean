import Library
open Juris
def nonunique (f g : Bool) := decide (f ≠ g)
def fallsShort (v t : Int) (strict : Bool) := if strict then decide (2*v ≤ t) else decide (2*v < t)
def cycleCert (es : Links) (i j : Int) (ks : List Nat) :=
  decide ((i,j) ∈ es) && steps es.toArray i j ks
def endCert (es : Links) (i j : Int) (ks : List Nat) (live : List Int) :=
  steps es.toArray j i ks && absent j live
def edges : List Int → Option Links
  | [] => some []
  | a::b::xs => (edges xs).map ((a,b) :: ·)
  | _ => none
def route (mode i j n : Int) (xs : List Int) : Option Bool := do
  if n < 1 ∨ n > 512 then return ← none
  let r := n.toNat
  let es ← edges (xs.take (2*r))
  let cnt := if mode == 0 then r else r-1
  let more := xs.drop (2*r)
  let ks := more.take cnt
  if es.length != r || ks.length != cnt || ks.any (· < 0) then return ← none
  if mode == 0 then return endCert es i j (ks.map Int.toNat) (more.drop cnt)
  if mode == 1 && more.length == cnt then return cycleCert es i j (ks.map Int.toNat)
  none
def vote : List Int → Option Bool
 | 1 :: a :: b :: xs => some (doubled (a::b::xs) || jumps (a::b::xs))
 | [2,a,b,c,d] => some (gapTest (a,d) [(a,b),(c,d)] || touch (a,b) (c,d))
 | 3 :: x :: ys => some (absent x ys)
 | 4 :: xs => some (dupTest xs)
 | [5,y,m,d] => if y<0 ∨ m<0 ∨ d<0 then none else some (badDate y.toNat m.toNat d.toNat)
 | 6 :: total :: xs => some (decide (tally 0 xs ≠ total))
 | [7,a,b] => some (!touch (a,b) (a,b))
 | [8,a,b] => some (decide (a ≠ b))
 | [9,a,b,c,d] => some (decide (c ≤ a ∧ b ≤ d))
 | 10 :: xs => some (!balanced 0 xs)
 | [11,y,m,d,w] => if y<1 ∨ m<1 ∨ d<1 ∨ w<0 ∨ w≥7 ∨ badDate y.toNat m.toNat d.toNat then none
    else some (decide (ordinal y.toNat m.toNat d.toNat % 7 ≠ w.toNat))
 | 12 :: mode :: i :: j :: n :: xs => route mode i j n xs
 | 13 :: n :: xs => if n<0 ∨ n.toNat>xs.length then none else some (pairDiff (xs.take n.toNat) (xs.drop n.toNat))
 | [14,a,b] => some (nonunique (a == 1) (b == 1))
 | [15,v,t,s] => some (fallsShort v t (s == 1))
 | _ => none
