import Juris.Finite
import Juris.Certificate
import Juris.Checks
import Juris.Paths
open Juris

def sayBits (s : String) (bs : List Bool) : IO Unit :=
  IO.println (s ++ " " ++ String.join (bs.map fun b => if b then "1" else "0"))

def shortLists {A : Type} (as : List A) :=
  [[]] ++ as.map (fun a => [a]) ++ as.flatMap (fun a => as.map (fun b => [a,b]))

def small : List Int := [-1,0,1,2]
def bands : List Band := small.flatMap fun i => small.map fun j => (i,j)
def ds : List Int := [0,1]
def links : Links := ds.flatMap fun i => ds.map fun j => (i,j)

def main : IO Unit := do
  for xs in shortLists small do
    let bs := xs.map fun x => decide (x > 0)
    sayBits "prefix" [balanced 0 xs, balanced 1 xs, follow bs false, follow bs true,
      decide (tally 1 xs = 1), dupTest xs, doubled xs, jumps xs, adj (fun x y => decide (x>y)) xs]
    for ys in shortLists small do
      sayBits "pair" [listsDiffer xs ys, dropOne xs ys, omitted xs ys, absent (ys.headD 0) xs]
  for ps in shortLists bands do
    sayBits "band" [intersect ps, !(ps.all (fun p => ps.all (touch p)))]
    for d in bands do
      sayBits "gap" [gapTest d ps, ps.all (touch d), miss d 0]
  for y in [0,1,4,100,400,1582,1900,2000,2024,9999,10000] do
    for m in List.range 14 do
      for d in [0,1,28,29,30,31,32] do
        if badDate y m d then sayBits "date" [true]
        else sayBits "date" (false :: (List.range 7).map fun w => decide (ordinal y m d % 7 ≠ w))
  for es in shortLists links do
    for (i,j) in links do
      sayBits "walk" [conn es i j, es.any (fun p => conn es p.2 p.1)]
      for ks in shortLists [0,1,2] do
        sayBits "path" [steps es.toArray j i ks]
  for es in shortLists (links.flatMap fun (i,j) => [-1,0,1].map fun z => (i,j,z)) do
    sayBits "time" [solveTimes (es.flatMap fun p => [p.1,p.2.1]) es, noLoop es]
    for ks in shortLists [0,1,2] do
      sayBits "weight" [addCost es.toArray 0 0 0 ks]
  let lits : List Lit := [(0,false),(0,true),(1,false),(1,true)]
  for cs in shortLists (shortLists lits) do
    sayBits "sat" [unsat cs, replay cs.toArray [([], [0,1])], rup cs.toArray [] [0],
      cs.all (fun c => c.any (fun l => l.2))]
  for rs in shortLists (ds.flatMap fun i =>
        ([false,true].map fun b => (i.toNat, Sum.inl b)) ++
        (lits.map fun l => (i.toNat, Sum.inr l))) do
    sayBits "unique" [uniqueModel rs]
  for xs in shortLists (ds.flatMap fun i => [(i,false),(i,true)]) do
    sayBits "tie" [(contenders xs).any fun a => (contenders xs).any fun b => a.2 != b.2]
  for i in small do
    for j in small do
      for n in List.range 5 do
        sayBits "product" [decide (accrues 2 i j n = (0,0)), decide (2*i^n ≠ j^n),
          pairDiff i j, listsDiffer [i.toNat] [j.toNat]]
