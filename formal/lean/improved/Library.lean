import Sequence
import Cells
import Civil
namespace Juris
abbrev State := Nat → Bool
def enumerate : List Nat → List State
  | [] => [fun _ => false]
  | x::xs => (enumerate xs).flatMap fun w => [fun y => if y=x then false else w y,
                                        fun y => if y=x then true else w y]
def table (xs : List Nat) := enumerate xs.eraseDups
abbrev Lit := Nat × Bool
abbrev Clauses := List (List Lit)
def names (cs : Clauses) := cs.flatten.map Prod.fst
def holds (cs : Clauses) (w : State) := ∀ c ∈ cs, ∃ l ∈ c, w l.1 = l.2
def unsat (cs : Clauses) :=
  !(table (names cs)).any fun w => cs.all fun c => c.any fun l => decide (w l.1 = l.2)
abbrev Rule := Nat × (Bool ⊕ Lit)
def right (v : State) : (Bool ⊕ Lit) → Bool
  | .inl b => b
  | .inr l => decide (v l.1 = l.2)
def fixes (rs : List Rule) (v : State) := ∀ r ∈ rs, v r.1 = right v r.2
def support (rs : List Rule) := rs.flatMap fun r => r.1 :: r.2.elim (fun _ => []) (fun l => [l.1])
def models (rs : List Rule) := (table (support rs)).filter fun v =>
    rs.all (fun r => decide (v r.1 = right v r.2))
def uniqueModel (rs : List Rule) := (models rs).any fun v =>
    (models rs).all fun w => (support rs).all (fun i => decide (v i = w i))
end Juris
namespace Juris
structure Event where
  actor : Nat
  act : Nat
  trigger : Nat
  place : Nat
  day : Int
  unit : Nat
  object : Nat
  deriving DecidableEq
inductive Ground where
  | higher | later | special | express
structure Provision where
  source : Nat
  version : Nat
  start : Int
  stop : Int
  scope : Event → Prop
  condition : Event → Prop
  effect : Bool
  references : List Nat
  exceptions : List (Event → Prop)
  terms : List Nat
structure Reading where
  liveVersion : Nat → Nat → Int → Prop
  binds : Provision → Event → Prop
  interprets : Nat → Event → Prop
  priority : Ground → Provision → Provision → Event → Prop
  appliesOrder : Ground → Event → Prop
  feasible : Event → Prop
def raw (r : Reading) (p : Provision) (e : Event) : Prop :=
  r.feasible e ∧ r.liveVersion p.source p.version e.day ∧ p.start ≤ e.day ∧ e.day ≤ p.stop ∧
  p.scope e ∧ p.condition e ∧ r.binds p e ∧ (∀ t ∈ p.terms, r.interprets t e) ∧
  ¬ ∃ x ∈ p.exceptions, x e
def active (L : List Provision) (r : Reading) (p : Provision) (e : Event) : Prop :=
  p ∈ L ∧ raw r p e ∧ ¬ ∃ other ∈ L, raw r other e ∧ ∃ g, r.appliesOrder g e ∧ r.priority g other p e
def collision (L : List Provision) (r : Reading) : Prop :=
  ∃ e p q, active L r p e ∧ active L r q e ∧ p.effect ≠ q.effect
variable {A : Type}
def robust (ok bad : A → Prop) := (∃ a, ok a) ∧ ∀ a, ok a → bad a
def lead (ok bad : A → Prop) := ∃ a, ok a ∧ bad a
def top (xs : List (Int × Bool)) (r : Int × Bool) := r ∈ xs ∧ ∀ s ∈ xs, s.1 ≤ r.1
end Juris
namespace Juris
variable {A : Type} [DecidableEq A]
def dupTest : List A → Bool
  | [] => false
  | a::xs => decide (a ∈ xs) || dupTest xs
def dropOne : List A → List A → Bool
  | _, [] => false
  | [], _::ys => decide (ys = [])
  | x::xs, y::ys => decide (x::xs = ys) || (decide (x=y) && dropOne xs ys)
def pairDiff (a b : A) := !decide (a = b)
end Juris
namespace Juris
end Juris
namespace Juris
variable {V D : Type}
abbrev Test (V D : Type) := (V → D) → Prop
def localTo (P : Test V D) (S : V → Bool) :=
  ∀ x y, (∀ i, S i = true → x i = y i) → (P x ↔ P y)
inductive BoundPath (edge : V → V → Int → Prop) : V → V → Int → Prop
  | nil (i : V) : BoundPath edge i i 0
  | step {i j k : V} {a b : Int} : edge i j a → BoundPath edge j k b → BoundPath edge i k (a+b)
def follow : List Bool → Bool → Bool
  | [], b => b
  | s::ss, b => if s then !(follow ss b) else follow ss b
def below (x y : V → Prop) := ∀ v, x v → y v
def lower (f : (V → Prop) → V → Prop) (i : V) := ∀ y, below (f y) y → y i
end Juris
namespace Juris
abbrev ProofStep := List Lit × List Nat
abbrev DB := Array (List Lit)
def flipLit (l : Lit) : Lit := (l.1, !l.2)
def rup (db : DB) (trail : List Lit) : List Nat → Bool
  | [] => false
  | i :: hs =>
    match db[i]? with
    | none => false
    | some c =>
      match c.filter (fun l => !(trail.contains l)) with
      | [] => true
      | [l] => rup db (flipLit l :: trail) hs
      | _ => false
def known (db : DB) (v : State) := ∀ c ∈ db, ∃ l ∈ c, v l.1 = l.2
def replay (db : DB) : List ProofStep → Bool
  | [] => false
  | (c,h)::ss => rup db c h && (c.isEmpty || replay (db.push c) ss)
end Juris
namespace Juris
def balanced (n : Int) : List Int → Bool
  | [] => decide (n = 0)
  | x::xs => decide (0 ≤ n) && balanced (n+x) xs
def contenders (xs : List (Int × Bool)) :=
  xs.filter fun r => xs.all fun s => decide (s.1 ≤ r.1)
def intersect : List Band → Bool
  | [] => false
  | p::ps => ps.any (touch p) || intersect ps
end Juris
namespace Juris
abbrev Edge := Int × Int × Int
abbrev Times := Int → Int
def onTime (x : Times) (p : Edge) := x p.1 - x p.2.1 ≤ p.2.2
def possible (es : List Edge) := ∃ x, ∀ p ∈ es, onTime x p
def lowers (i : Int) (es : List Edge) := es.filter (fun p => decide (p.2.1 = i ∧ p.1 ≠ i))
def uppers (i : Int) (es : List Edge) := es.filter (fun p => decide (p.1 = i ∧ p.2.1 ≠ i))
def rest (i : Int) (es : List Edge) := es.filter (fun p => decide (p.1 ≠ i ∧ p.2.1 ≠ i))
def join (p q : Edge) : Edge := (p.1,q.2.1,p.2.2 + q.2.2)
def reduceOne (i : Int) (es : List Edge) :=
  rest i es ++ (lowers i es).flatMap fun p => (uppers i es).map (join p)
def noLoop (es : List Edge) := es.all fun p => decide (p.1 ≠ p.2.1 ∨ 0 ≤ p.2.2)
def solveTimes : List Int → List Edge → Bool
  | [],_ => true
  | i::is,es => noLoop es && solveTimes is (reduceOne i es)
end Juris
namespace Juris
variable {A : Type} [DecidableEq A]
def absent (a : A) (xs : List A) := !decide (a ∈ xs)
def omitted (held required : List A) := required.any (absent · held)
def listsDiffer (left right : List A) := omitted left right || omitted right left
def tally (n : Int) (xs : List Int) := xs.foldl (· + ·) n
def accrues (p i d : Int) : Nat → Int × Int
  | 0 => (p,1)
  | n+1 => let r := accrues p i d n; (r.1*i,r.2*d)
end Juris
namespace Juris
abbrev Links := List (Int × Int)
inductive Walk (es : Links) : Int → Int → Prop where
  | stay (i) : Walk es i i
  | more {a b c} : (a,b) ∈ es → Walk es b c → Walk es a c
variable {a b i j k : Int} {es : Links}
def conn : Links → Int → Int → Bool
  | [],i,j => decide (i=j)
  | (a,b)::es,i,j => conn es i j || (conn es i a && conn es b j)
end Juris
namespace Juris
def steps (es : Array (Int × Int)) (j : Int) : Int → List Nat → Bool
  | i,[] => decide (i=j)
  | i,k::ks => match es[k]? with
    | none => false
    | some (a,b) => decide (i=a) && steps es j b ks
def addCost (es : Array Edge) (j : Int) : Int → Int → List Nat → Bool
  | i,z,[] => decide (i=j ∧ z<0)
  | i,z,k::ks => match es[k]? with
    | none => false
    | some (a,b,c) => decide (i=a) && addCost es j b (z+c) ks
end Juris
