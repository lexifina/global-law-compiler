import Calendar
namespace Shared

/-- Actor and occasion are shared variables. Keys must refer to the SAME coded role,
    activity, office, place, occasion, etc., not two potentially different systems of naming.
    A cell fixes all other facts, readings, eligibility, clocks (including whether
    the birthday has passed), active versions and guards. Only birth YEAR varies. -/
structure Side where
  key : Nat
  low : Int
  high : Int
  year : Int
  passed : Bool
  age : Nat
  deriving Repr

/-- The literal model: there has been a birth, and that many *completed* years.
    The birthday happens before or on the test day iff passed. -/
def admits (s : Side) (born : Int) : Prop :=
  born ≤ s.year ∧ ∃ n : Nat, (n : Int) + born + (if s.passed then 0 else 1) = s.year ∧ s.age ≤ n

def applicable (s : Side) (k : Nat) (born : Int) : Prop :=
  s.key = k ∧ s.low ≤ born ∧ born ≤ s.high

def separates (a b : Side) (k : Nat) (born : Int) : Prop :=
  applicable a k born ∧ applicable b k born ∧ ¬(admits a born ↔ admits b born)

def cut (s : Side) : Int := s.year - s.age - if s.passed then 1 else 0

def first (a b : Side) := max (max a.low b.low) (min (cut a) (cut b) + 1)

def pick (a b : Side) : Option Int :=
  if True ∧ first a b ≤ min (min a.high b.high) (max (cut a) (cut b))
  then some (first a b) else none

end Shared
namespace Juris
def follow : List Bool → Bool → Bool
  | [], b => b
  | s::ss, b => if !s then !(follow ss b) else follow ss b
end Juris
namespace Transition
open Juris
def chain : List Bool → Bool → List Bool
 | [],v => [v]
 | s::ss,v => follow (s::ss) v :: chain ss v

mutual
 inductive Node where
 | guard : Bool → Forest → Node
 inductive Forest where
 | empty
 | more : Node → Forest → Forest
end

mutual
 def applyRule : Node → Bool
  | .guard g others => g && !blocks others
 def blocks : Forest → Bool
  | .empty => false
  | .more n rest => applyRule n || blocks rest
end

/-- Stack entries include an accumulator over the current siblings. -/
inductive Ins where
 | openList
 | closeRule : Bool → Ins
 | merge

def execute : List Ins → List Bool → Option (List Bool)
 | [],st => some st
 | .openList::p,st => execute p (false::st)
 | .closeRule g::p,b::st => execute p ((g && !b)::st)
 | .merge::p,b::a::st => execute p ((a && b)::st)
 | _,_ => none

mutual
 def code : Node → List Ins → List Ins
  | .guard g others,p => siblings others (.closeRule g :: p)
 def siblings : Forest → List Ins → List Ins
  | .empty,p => .openList::p
  | .more n rest,p => code n (siblings rest (.merge::p))
end

def leaf (g : Bool) := Node.guard g .empty
def tree (g h : Bool) : Node :=
  .guard true (.more (.guard true (.more (leaf g) .empty)) (.more (leaf h) .empty))

end Transition
def verifiedClaim {b : Bool} {P : Prop} (_ : b = true ↔ P) (sign : Bool) := if sign then P else ¬ P
open Transition

def digit (b : Bool) : String := if b then "1" else "0"
def top : Option (List Bool) → String
  | some [v] => digit v
  | _ => "-1"

def render : String → List Nat → String
  | "date", [y,m,d,w] =>
    if less : w < 7 then
      match classify (y,m,d,⟨(w+1)%7,by omega⟩) with
      | none => "-1"
      | some b => digit b
    else "bad index"
  | "pick", [k,l,h,y,p,a,k',l',h',y',p',a'] =>
    match Shared.pick ⟨k,l,h,y,p==1,a⟩ ⟨k',l',h',y',p'==1,a'⟩ with
    | some v => toString v
    | none => "-1"
  | "trace", s::bits => String.join ((chain (bits.map (· == 1)) (s==1)).map digit)
  | "tree", [] => top (execute [.merge] [])
  | "tree", [g,h] => top (execute (code (tree (g==1) (h==1)) []) [])
  | "tree", [g,h,s] => top (execute (code (tree (g==1) (h==1)) [.merge]) [s==1])
  | "sign", [b,p,s] => digit ((b==1)==(s==1)) ++ digit (b==p) ++ digit (b==s)
  | "month", [y,m] => toString (Juris.monthDays y m + 1)
  | "ord", [y,m,d] => toString (Juris.ordinal y m d + 1)
  | "limit", [y,m,d,w] => digit (decide (Juris.ordinal y m d % 7 = w))
  | "wood", s::bits =>
    let forest := bits.foldr (fun b ns => Forest.more (leaf (b==1)) ns) Forest.empty
    top (execute (siblings forest [.merge]) [s==1])
  | "list", flags =>
    let pairs := flags.map fun i =>
      (Shared.Side.mk 0 1900 2025 2026 false 18, Shared.Side.mk i 1900 2025 2026 false 21)
    digit ((pairs.filterMap fun p => Shared.pick p.1 p.2).isEmpty)
  | "cut", [y,p,a,x] => digit (decide ((x : Int) ≤ Shared.cut ⟨0,0,0,y,p==1,a⟩))
  | _, _ => "bad row"

def main : IO Unit := do
  let f ← IO.getStdin
  for line in (← f.readToEnd).splitOn "\n" do
    if line != "" then
      let fields := line.splitOn " "
      IO.println (render fields.head! (fields.tail.map String.toNat!))
