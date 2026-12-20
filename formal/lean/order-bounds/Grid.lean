import Forward
import orders.Layers
import ladder.Check
import stages.Choice

namespace Trials

def book (n m : Nat) (cs hs : Array Nat) : List Bool :=
  let b : Dependency.Lines n := fun i =>
    let k := cs[i.val]!
    if k < 2 then .inl (k == 1) else
    let j := k / 2 - 1
    if h : j < n then .inr (⟨j,h⟩, k%2 == 1) else .inl false
  let r := fun i : Fin n => m.testBit i.val
  [Dependency.trap b r, Dependency.region b r, Dependency.down b (fun i => hs[i.val]!)]

def priority (n e : Nat) : List Bool :=
  let vs := List.range n
  let g : Priority.Graph Nat := fun i => vs.filter fun j => e.testBit (i*n+j)
  (vs.map (Priority.killed g)) ++
    ((List.range (2^n)).flatMap fun m => vs.map (Priority.step g (m.testBit ·))) ++
    ((List.range 6).flatMap fun k => vs.map (Priority.round g k))

def row (x b : Nat) : Schedule.Row :=
  ⟨x,match b with
    | 0 => []
    | 1 => [⟨1,0,1,1,1,0⟩]
    | 2 => [⟨1,0,0,1,1,1⟩]
    | _ => [⟨1,1,0,2,1,0⟩,⟨3,0,1,1,2,0⟩]⟩

def sets (k : Nat) := [0,1].filter fun i => k.testBit i

def test : List Nat → List Bool
  | 0::n::m::vs => book n m (vs.take n).toArray (vs.drop n).toArray
  | [1,n,e] => priority n e
  | [2,x,b,z,c,n,m] =>
    let a := row x b
    let l := [row z c]
    Schedule.checkBox a l n m :: ((List.range (m+1)).map (Schedule.checkSeams a l n))
  | 3::x::b::hi::t::i::qs => [Schedule.validCuts (row x b) hi t qs i]
  | [4,s,c,d,t,u,v,lo,hi] =>
    let ps : List Choice.Timed := [⟨sets s,(c:Int)-1,(d:Int)-1⟩,⟨sets t,(u:Int)-1,(v:Int)-1⟩]
    (List.range 4).map fun k => Choice.scan [0,1] ((lo:Int)-1,(hi:Int)-1) ps (fun xs => xs == [k.testBit 0,k.testBit 1])
  | _ => []
end Trials

def main : IO Unit := do
  let h ← IO.getStdin
  repeat
    let s ← h.getLine
    if s.isEmpty then break
    let xs := ((s.trimAscii.toString).splitOn " ").map String.toNat!
    IO.println (String.ofList ((Trials.test xs).map fun b => if b then '1' else '0'))
