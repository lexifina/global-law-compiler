/-
  DefSpec: a typed form for statutes written as defaults and exceptions, its
  declarative reading, a computable evaluator, computable detectors, and the
  claims (frozen before any proof; the proofs live in DefProof.lean).
  Check "defaults", 17 Dec 2026. Core Lean only.
-/
namespace Defaults

/-! ## 1. The form -/

/-- comparison of one fact with a constant -/
inductive Op | lt | le | eq
  deriving DecidableEq, Repr

/-- conditions over typed facts (fact = index into the case) -/
inductive Cond
  | tt
  | ff
  | atom (v : Nat) (op : Op) (k : Int)
  | not (a : Cond)
  | and (a b : Cond)
  | or (a b : Cond)
  deriving Repr

/-- a typed fact: its integer range. bool = [0,1]; enum of m labels = [0,m-1];
    an amount = optional lower and upper bounds. -/
structure Fact where
  lo : Option Int
  hi : Option Int
  deriving Repr

/-- the markers the text uses to rank provisions -/
inductive Marker
  | unless          -- rule a: "... unless b"            : b prevails over a
  | except          -- rule a: "... except (where) b"    : b prevails over a
  | subjectTo       -- rule a: "subject to b, ..."        : b prevails over a
  | notwithstanding -- rule a: "notwithstanding b, ..."   : a prevails over b
  | disapplies      -- rule a: "b does not apply where.." : a prevails over b
  | specialis       -- the text itself says a (special) prevails over b (general)
  deriving DecidableEq, Repr

/-- `Mark.mk m a b`: the text of rule `a` carries marker `m` naming rule `b` -/
structure Mark where
  m : Marker
  a : Nat
  b : Nat
  deriving Repr

/-- a rule: a condition and an outcome label -/
structure Rule where
  cond : Cond
  out : Nat
  deriving Repr

structure Act where
  facts : List Fact
  rules : List Rule
  marks : List Mark
  deriving Repr

/-- the priority pair (winner, loser) that a marker states -/
def Mark.edge (k : Mark) : Nat × Nat :=
  match k.m with
  | .unless | .except | .subjectTo => (k.b, k.a)
  | .notwithstanding | .disapplies | .specialis => (k.a, k.b)

def Act.prio (A : Act) : List (Nat × Nat) := A.marks.map Mark.edge

def Act.n (A : Act) : Nat := A.rules.length

/-- rule i (a rule that never applies when i is out of range) -/
def Act.rule (A : Act) (i : Nat) : Rule := A.rules.getD i ⟨.ff, 0⟩

/-- the outcome of rule i -/
def Act.Out (A : Act) (i : Nat) : Nat := (A.rule i).out

/-- the fact typing of index v -/
def Act.fact (A : Act) (v : Nat) : Fact := A.facts.getD v ⟨none, none⟩

/-! ## 2. Meaning of conditions and of valid cases (shared reading of the language) -/

def Op.eval : Op → Int → Int → Bool
  | .lt, x, k => decide (x < k)
  | .le, x, k => decide (x ≤ k)
  | .eq, x, k => decide (x = k)

/-- a case gives each fact an integer value -/
def Cond.eval (c : List Int) : Cond → Bool
  | .tt => true
  | .ff => false
  | .atom v op k => op.eval (c.getD v 0) k
  | .not a => !(a.eval c)
  | .and a b => a.eval c && b.eval c
  | .or a b => a.eval c || b.eval c

/-- x lies within the fact's bounds -/
def Fact.okb (f : Fact) (x : Int) : Bool :=
  (match f.lo with | some l => decide (l ≤ x) | none => true) &&
  (match f.hi with | some h => decide (x ≤ h) | none => true)

/-- a valid case: one value per fact, each within its type -/
def Act.Valid (A : Act) (c : List Int) : Prop :=
  c.length = A.facts.length ∧ ∀ v, v < A.facts.length → (A.fact v).okb (c.getD v 0) = true

/-! ## 3. Declarative reading -/

/-- rule i applies on case c -/
def Act.Applies (A : Act) (c : List Int) (i : Nat) : Prop :=
  i < A.n ∧ (A.rule i).cond.eval c = true

/-- priority: the transitive closure of the pairs the markers state -/
inductive Act.Beats (A : Act) : Nat → Nat → Prop
  | edge {a b : Nat} : (a, b) ∈ A.prio → a < A.n → b < A.n → A.Beats a b
  | trans {a b d : Nat} : A.Beats a b → A.Beats b d → A.Beats a d

/-- rule i decides case c: it applies and no applicable rule prevails over it -/
def Act.Wins (A : Act) (c : List Int) (i : Nat) : Prop :=
  A.Applies c i ∧ ∀ j, A.Applies c j → ¬ A.Beats j i

/-- the law gives outcome o on case c -/
def Act.Holds (A : Act) (c : List Int) (o : Nat) : Prop :=
  ∃ i, A.Wins c i ∧ A.Out i = o

/-- some rule prevails over itself -/
def Act.Cycle (A : Act) : Prop := ∃ a, A.Beats a a

/-- rules e and b can never apply together on a valid case -/
def Act.Dead (A : Act) (e b : Nat) : Prop :=
  ¬ ∃ c, A.Valid c ∧ A.Applies c e ∧ A.Applies c b

/-- b applies on some valid case, and on every valid case where it applies
    some applicable rule prevails over it -/
def Act.Swallowed (A : Act) (b : Nat) : Prop :=
  (∃ c, A.Valid c ∧ A.Applies c b) ∧
  ∀ c, A.Valid c → A.Applies c b → ∃ e, A.Applies c e ∧ A.Beats e b

/-- on some valid case rules i and j both decide, with different outcomes -/
def Act.Clash (A : Act) (i j : Nat) : Prop :=
  ∃ c, A.Valid c ∧ A.Wins c i ∧ A.Wins c j ∧ A.Out i ≠ A.Out j

/-- on some valid case i and j both apply, outcomes differ, neither prevails over the other -/
def Act.RawClash (A : Act) (i j : Nat) : Prop :=
  ∃ c, A.Valid c ∧ A.Applies c i ∧ A.Applies c j ∧ A.Out i ≠ A.Out j ∧
    ¬ A.Beats i j ∧ ¬ A.Beats j i

/-- rule i exists and applies on no valid case -/
def Act.Never (A : Act) (i : Nat) : Prop :=
  i < A.n ∧ ¬ ∃ c, A.Valid c ∧ A.Applies c i

/-! ## 4. Computation -/

/-- tabulate an n×n Boolean matrix (so each closure step reads a table) -/
def tab (n : Nat) (f : Nat → Nat → Bool) : Nat → Nat → Bool :=
  let rows := (List.range n).map (fun i => (List.range n).map (fun j => f i j))
  fun i j => (rows.getD i []).getD j false

/-- one Warshall step through node k -/
def wstep (n : Nat) (M : Nat → Nat → Bool) (k : Nat) : Nat → Nat → Bool :=
  tab n (fun i j => M i j || (M i k && M k j))

/-- the priority closure, computed -/
def closure (n : Nat) (E : List (Nat × Nat)) : Nat → Nat → Bool :=
  (List.range n).foldl (wstep n) (tab n (fun i j => decide ((i, j) ∈ E)))

def Act.cl (A : Act) : Nat → Nat → Bool := closure A.n A.prio

def Act.appB (A : Act) (c : List Int) (i : Nat) : Bool := (A.rule i).cond.eval c

/-- rule i decides c, computed against a given closure -/
def Act.winB (A : Act) (cl : Nat → Nat → Bool) (c : List Int) (i : Nat) : Bool :=
  A.appB c i && (List.range A.n).all (fun j => !(A.appB c j && cl j i))

/-- the constants fact v is compared with -/
def Cond.consts (v : Nat) : Cond → List Int
  | .atom w _ k => if w = v then [k] else []
  | .not a => a.consts v
  | .and a b => a.consts v ++ b.consts v
  | .or a b => a.consts v ++ b.consts v
  | _ => []

def Act.consts (A : Act) (v : Nat) : List Int := A.rules.flatMap (fun r => r.cond.consts v)

/-- representative values of fact v: each constant and its neighbours, the bounds, 0; kept if in range -/
def Act.reps (A : Act) (v : Nat) : List Int :=
  ((A.consts v).flatMap (fun k => [k - 1, k, k + 1]) ++ (A.fact v).lo.toList ++
    (A.fact v).hi.toList ++ [0]).filter (A.fact v).okb

/-- cartesian product -/
def prod : List (List Int) → List (List Int)
  | [] => [[]]
  | R :: Rs => R.flatMap (fun x => (prod Rs).map (fun c => x :: c))

/-- the finite grid of representative cases -/
def Act.grid (A : Act) : List (List Int) := prod ((List.range A.facts.length).map A.reps)

/-- verdict of the evaluator -/
inductive Verdict | none | one (o : Nat) | clash
  deriving DecidableEq, Repr

def classify : List Nat → Verdict
  | [] => .none
  | o :: os => if os.all (fun x => x == o) then .one o else .clash

/-- the evaluator, against a given closure -/
def Act.evalWith (A : Act) (cl : Nat → Nat → Bool) (c : List Int) : Verdict :=
  classify (((List.range A.n).filter (A.winB cl c)).map A.Out)

def Act.eval (A : Act) (c : List Int) : Verdict := A.evalWith A.cl c

/-- detectors (the `With` forms take a precomputed closure, so a run computes it once) -/
def Act.hasCycleWith (A : Act) (cl : Nat → Nat → Bool) : Bool := (List.range A.n).any (fun a => cl a a)
def Act.hasCycle (A : Act) : Bool := A.hasCycleWith A.cl

def Act.deadB (A : Act) (e b : Nat) : Bool := !(A.grid.any (fun c => A.appB c e && A.appB c b))

def Act.swallowedWith (A : Act) (cl : Nat → Nat → Bool) (b : Nat) : Bool :=
  A.grid.any (fun c => A.appB c b) &&
  A.grid.all (fun c => !A.appB c b || (List.range A.n).any (fun e => A.appB c e && cl e b))
def Act.swallowedB (A : Act) (b : Nat) : Bool := A.swallowedWith A.cl b

def Act.clashWith (A : Act) (cl : Nat → Nat → Bool) (i j : Nat) : Bool :=
  A.grid.any (fun c => A.winB cl c i && A.winB cl c j && A.Out i != A.Out j)
def Act.clashB (A : Act) (i j : Nat) : Bool := A.clashWith A.cl i j

def Act.rawClashWith (A : Act) (cl : Nat → Nat → Bool) (i j : Nat) : Bool :=
  A.grid.any (fun c => A.appB c i && A.appB c j && A.Out i != A.Out j && !cl i j && !cl j i)
def Act.rawClashB (A : Act) (i j : Nat) : Bool := A.rawClashWith A.cl i j

def Act.neverB (A : Act) (i : Nat) : Bool := decide (i < A.n) && !(A.grid.any (fun c => A.appB c i))

/-! ## 5. Claims (frozen; DefProof.lean proves each `theorem x : Claim_x`) -/

/-- the computed closure is exactly the priority relation -/
def Claim_closure : Prop := ∀ (A : Act) (a b : Nat), A.cl a b = true ↔ A.Beats a b

/-- the finite grid is sound and complete: it holds only valid cases, and every valid case
    (any integers in range) agrees on every rule's condition with some grid case -/
def Claim_grid : Prop := ∀ (A : Act),
  (∀ c, c ∈ A.grid → A.Valid c) ∧
  ∀ c, A.Valid c → ∃ c', c' ∈ A.grid ∧ ∀ i, A.appB c' i = A.appB c i

/-- the evaluator's verdict, characterised without hypotheses -/
def Claim_eval : Prop := ∀ (A : Act) (c : List Int),
  (A.eval c = .none ↔ ∀ i, ¬ A.Wins c i) ∧
  (∀ o, A.eval c = .one o ↔ (∃ i, A.Wins c i) ∧ ∀ i, A.Wins c i → A.Out i = o) ∧
  (A.eval c = .clash ↔ ∃ i j, A.Wins c i ∧ A.Wins c j ∧ A.Out i ≠ A.Out j)

/-- determinacy: with an acyclic priority and no clash on the case, the evaluator is silent
    exactly when no rule applies, otherwise it gives the unique outcome of the declarative reading -/
def Claim_det : Prop := ∀ (A : Act) (c : List Int),
  ¬ A.Cycle → (∀ i j, A.Wins c i → A.Wins c j → A.Out i = A.Out j) →
  (A.eval c = .none ↔ ∀ i, ¬ A.Applies c i) ∧
  (∀ o, A.eval c = .one o ↔ A.Holds c o) ∧
  (∀ o₁ o₂, A.Holds c o₁ → A.Holds c o₂ → o₁ = o₂) ∧
  A.eval c ≠ .clash

/-- certification: when the proved detectors report no cycle and no clash, the evaluator is
    the law's unique answer on every valid case -/
def Claim_cert : Prop := ∀ (A : Act),
  A.hasCycle = false → (∀ i j, A.clashB i j = false) → ∀ c, A.Valid c →
  (A.eval c = .none ↔ ∀ i, ¬ A.Applies c i) ∧ (∀ o, A.eval c = .one o ↔ A.Holds c o)

def Claim_cycle : Prop := ∀ (A : Act), A.hasCycle = true ↔ A.Cycle
def Claim_dead : Prop := ∀ (A : Act) (e b : Nat), A.deadB e b = true ↔ A.Dead e b
def Claim_swallowed : Prop := ∀ (A : Act) (b : Nat), A.swallowedB b = true ↔ A.Swallowed b
def Claim_clash : Prop := ∀ (A : Act) (i j : Nat), A.clashB i j = true ↔ A.Clash i j
def Claim_rawClash : Prop := ∀ (A : Act) (i j : Nat), A.rawClashB i j = true ↔ A.RawClash i j
def Claim_never : Prop := ∀ (A : Act) (i : Nat), A.neverB i = true ↔ A.Never i

end Defaults
