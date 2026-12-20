import Std
/-
Composition metatheory. Integer and predicate indices are interned within one
version of an instrument; their interpretation does not come from the solver.
This small core sits *after* identity and reference resolution, before SMT.
A source of error outside it: choosing the same index for different things.
-/
namespace Compose
structure Env where
  num : Nat → Int
  bit : Nat → Bool

inductive Term where
  | lit : Int → Term
  | var : Nat → Term
  | add : Term → Term → Term
  | mul : Int → Term → Term

def Term.eval (ρ : Env) : Term → Int
  | .lit n => n
  | .var k => ρ.num k
  | .add a b => eval ρ a + eval ρ b
  | .mul c x => c * eval ρ x

inductive Guard where
  | always
  | flag (i : Nat)
  | le (a b : Term)
  | lt (a b : Term)
  | eq (a b : Term)
  | both (x y : Guard)
  | either (x y : Guard)
  | unless (x y : Guard)
  | means (x y : Guard)
  | unknown (slot : Nat) -- semantics under arbitrary completion, never erased

-- Unknowns have a separate family of inputs.
def Guard.holds (ρ : Env) (completion : Nat → Prop) : Guard → Prop
  | .always => True
  | .flag k => ρ.bit k = true
  | .le a b => a.eval ρ ≤ b.eval ρ
  | .lt a b => a.eval ρ < b.eval ρ
  | .eq a b => a.eval ρ = b.eval ρ
  | .both x y => holds ρ completion x ∧ holds ρ completion y
  | .either x y => holds ρ completion x ∨ holds ρ completion y
  | .unless x y => holds ρ completion x ∧ ¬holds ρ completion y
  | .means x y => holds ρ completion x ↔ holds ρ completion y
  | .unknown k => completion k

inductive Formula where
  | tru
  | bit (k : Nat)
  | hole (k : Nat)
  | cmp (x y : Term)
  | conj (a b : Formula)
  | neg (a : Formula)

def Formula.sat (ρ : Env) (c : Nat → Prop) : Formula → Prop
  | .tru => True
  | .bit k => ρ.bit k = true
  | .hole k => c k
  | .cmp x y => x.eval ρ ≤ y.eval ρ
  | .conj a b => sat ρ c a ∧ sat ρ c b
  | .neg a => ¬sat ρ c a

def Guard.compile : Guard → Formula
  | .always => .tru
  | .flag k => .bit k
  | .le a b => .cmp a b
  | .lt a b => .cmp (.add a (.lit 1)) b
  | .eq a b => .conj (.cmp a b) (.cmp b a)
  | .both x y => .conj x.compile y.compile
  | .either x y => .neg (.conj (.neg x.compile) (.neg y.compile))
  | .unless x y => .conj x.compile (.neg y.compile)
  | .means x y => .conj (.neg (.conj x.compile (.neg y.compile)))
                        (.neg (.conj y.compile (.neg x.compile)))
  | .unknown k => .hole k

theorem Guard.correct (ρ : Env) (c : Nat → Prop) (g : Guard) :
    g.compile.sat ρ c ↔ g.holds ρ c := by
  classical
  induction g <;> simp_all [compile, Formula.sat, holds, Term.eval] <;>
    first | omega | grind

inductive Mode where | must | mustNot | may
structure Rule where
  scope : Guard
  cond : Guard
  exception : Guard
  higher : Guard -- disjunction of effective, explicitly overriding guards
  action : Guard
  mode : Mode

def Rule.live (r : Rule) : Guard :=
  .unless (.unless (.both r.scope r.cond) r.exception) r.higher

def Rule.test (r : Rule) : Guard := match r.mode with
  | .must => r.live.unless (Guard.always.unless r.action) -- permissible performance when live
  | .mustNot => r.live.unless r.action
  | .may => r.live -- permission grants availability, not a duty to act

def Rule.eligible (ρ : Env) (c : Nat → Prop) (r : Rule) : Prop :=
  r.scope.holds ρ c ∧ r.cond.holds ρ c ∧ ¬r.exception.holds ρ c ∧ ¬r.higher.holds ρ c

theorem Rule.correct (ρ : Env) (c : Nat → Prop) (r : Rule) :
    r.test.compile.sat ρ c ↔ r.eligible ρ c ∧ (match r.mode with
      | .must => r.action.holds ρ c
      | .mustNot => ¬r.action.holds ρ c
      | .may => True) := by
  rw [Guard.correct]
  cases r; rename_i m; cases m <;> simp [eligible, test, live, Guard.holds, and_assoc]

-- Explicit total priority within a family of alternative dispositions.
-- The head is highest, not necessarily first in the printed instrument.
-- A partial/cyclic order cannot be silently resolved this way.
inductive Winner (ρ : Env) (c : Nat → Prop) : List (Guard × Nat) → Option Nat → Prop
 | none : Winner ρ c [] .none
 | first {g a rs} : g.holds ρ c → Winner ρ c ((g,a)::rs) (some a)
 | later {g a rs b} : ¬g.holds ρ c → Winner ρ c rs b → Winner ρ c ((g,a)::rs) b

noncomputable def decideChain (ρ : Env) (c : Nat → Prop) : List (Guard × Nat) → Option Nat := by
  classical
  exact List.foldr (fun p z => if p.1.compile.sat ρ c then some p.2 else z) none

theorem uniqueAnswer (ρ : Env) (c : Nat → Prop) (ls : List (Guard × Nat)) :
    ∀ a, Winner ρ c ls a ↔ a = decideChain ρ c ls := by
  classical
  induction ls with
  | nil =>
    intro a
    constructor
    · intro h; cases h; rfl
    · intro h; subst a; exact Winner.none
  | cons p ps ih =>
    rcases p with ⟨g, n⟩
    intro a
    change _ ↔ a = if g.compile.sat ρ c then some n else decideChain ρ c ps
    rw [Guard.correct]
    constructor
    · intro h
      cases h with
      | first hg => simp [hg]
      | later h k => rw [ite_eq_right h, ih _ |>.mp k]
    · intro h; subst a
      split
      · exact Winner.first (by assumption)
      · exact Winner.later (by assumption) ((ih _).mpr rfl)

-- Slicing for a fixed completion. Integers and flags can share the same
-- selection index: this may overinclude but cannot separate connected pieces.
def Term.support : Term → List Nat
 | .lit _ => []
 | .var i => [i]
 | .add a b => a.support ++ b.support
 | .mul _ a => a.support

def Formula.support : Formula → List Nat
 | .tru | .hole _ => []
 | .bit i => [i]
 | .cmp x y => x.support ++ y.support
 | .conj f g => f.support ++ g.support
 | .neg f => f.support

def Agree (a b : Env) (xs : List Nat) :=
  ∀ i, i ∈ xs → a.num i = b.num i ∧ a.bit i = b.bit i

theorem agree_append (a b : Env) (xs ys : List Nat) :
    Agree a b (xs ++ ys) ↔ Agree a b xs ∧ Agree a b ys := by
  simp [Agree]; grind

theorem Term.locality (a b : Env) (t : Term) :
    Agree a b t.support → t.eval a = t.eval b := by
  induction t with
  | var k => intro h; exact (h k (by simp [support])).1
  | _ => simp_all [support, eval, agree_append] <;> grind

theorem Formula.locality (a b : Env) (c : Nat → Prop) (f : Formula) :
    Agree a b f.support → (f.sat a c ↔ f.sat b c) := by
  induction f with
  | bit k =>
    intro h
    simp [sat, (h k (by simp [support])).2]
  | cmp x y =>
    simp only [support, sat, agree_append]
    rintro ⟨hx,hy⟩
    rw [x.locality _ _ hx, y.locality _ _ hy]
  | _ => simp_all [support, sat, agree_append] <;> grind

def patch (a b : Env) (inside : Nat → Bool) : Env where
 num := fun i => if inside i then a.num i else b.num i
 bit := fun i => if inside i then a.bit i else b.bit i

-- kept includes the test, dropped is the uncoupled part of the background.
-- dropped has a model under the SAME completion c (from the full B check).
theorem slice (c : Nat → Prop) (kept dropped : List Formula) (inside : Nat → Bool)
    (hk : ∀ f ∈ kept, ∀ i ∈ f.support, inside i = true)
    (hd : ∀ f ∈ dropped, ∀ i ∈ f.support, inside i = false)
    (hb : ∃ b, ∀ f ∈ dropped, f.sat b c) :
    (∃ a, ∀ f ∈ kept ++ dropped, f.sat a c) ↔ (∃ a, ∀ f ∈ kept, f.sat a c) := by
  constructor
  · rintro ⟨a,ha⟩
    exact ⟨a, fun f hf => ha f (List.mem_append_left _ hf)⟩
  · rintro ⟨a,ha⟩
    obtain ⟨b,hb⟩ := hb
    refine ⟨patch a b inside, ?_⟩
    intro f h
    rcases List.mem_append.mp h with k|d
    · apply (f.locality _ a c ?_).mpr (ha f k)
      intro i hi; simp [patch,hk f k i hi]
    · apply (f.locality _ b c ?_).mpr (hb f d)
      intro i hi; simp [patch,hd f d i hi]

/- Small proof checker, not a second SMT engine. A certificate is a formula
   whose signed expansion closes at complementary predicates or crossed
   one-variable integer cuts on every branch. Larger linear systems may
   legitimately return false (not checked). -/
inductive Bound where
 | yes (k : Nat)
 | no (k : Nat)
 | floor (k : Nat) (n : Int)
 | ceil (k : Nat) (n : Int)
 | pass -- weakening, allowed for unsupported comparisons

def Bound.holds (a : Env) : Bound → Prop
 | .yes k => a.bit k = true
 | .no k => a.bit k = false
 | .floor k n => n ≤ a.num k
 | .ceil k n => a.num k ≤ n
 | .pass => True

def Bound.clash : Bound → Bound → Bool
 | .yes i, .no j => i == j
 | .floor i n, .ceil j m => i == j && decide (n > m)
 | _,_ => false

theorem Bound.compat (a : Env) (b d : Bound) :
    b.holds a → d.holds a → b.clash d = false := by
  cases b <;> cases d <;> simp [holds, clash] <;> grind

-- signed x ≤ y. Strict LT in Guard.compile generated as x+1 ≤ y.
def cut : Bool → Term → Term → Bound
 | s, .var k, .lit n => if s then .ceil k n else .floor k (n+1)
 | s, .lit n, .var k => if s then .floor k n else .ceil k (n-1)
 | s, .add (.var k) (.lit t), .lit n => if s then .ceil k (n-t) else .floor k (n-t+1)
 | s, .add (.lit n) (.lit t), .var k => if s then .floor k (n+t) else .ceil k (n+t-1)
 | _, _, _ => .pass

def Signed (s : Bool) (p : Prop) := if s then p else ¬p

theorem cut_ok (a : Env) (s : Bool) (x y : Term) :
    Signed s (x.eval a ≤ y.eval a) → (cut s x y).holds a := by
  unfold cut
  split <;> cases s <;> simp [Signed, Bound.holds, Term.eval] <;> omega

abbrev DNF := List (List Bound)
def meet (xs ys : DNF) : DNF := xs.flatMap fun x => ys.map fun y => x ++ y

def Formula.expand (s : Bool) : Formula → DNF
 | .tru => if s then [[]] else []
 | .bit k => [[if s then .yes k else .no k]]
 | .hole _ => [[]]
 | .cmp x y => [[cut s x y]]
 | .neg f => f.expand (!s)
 | .conj f g => if s then meet (f.expand true) (g.expand true)
                 else f.expand false ++ g.expand false

def Realized (a : Env) (xs : DNF) := ∃ x ∈ xs, ∀ b ∈ x, b.holds a

theorem meet_ok (a : Env) (xs ys : DNF) :
    Realized a xs → Realized a ys → Realized a (meet xs ys) := by
  rintro ⟨x,hx,kx⟩ ⟨y,hy,ky⟩
  refine ⟨x++y, List.mem_flatMap.mpr ⟨x,hx,List.mem_map.mpr ⟨y,hy,rfl⟩⟩, ?_⟩
  intro b hb
  rcases List.mem_append.mp hb with h|h
  · exact kx b h
  · exact ky b h

theorem Formula.expand_ok (a : Env) (c : Nat → Prop) (s : Bool) (f : Formula) :
    Signed s (f.sat a c) → Realized a (f.expand s) := by
  classical
  induction f generalizing s with
  | conj f g hf hg =>
    cases s
    · simp only [sat, Signed, expand, Bool.false_eq_true, ↓reduceIte]
      intro h
      by_cases k : f.sat a c
      · obtain ⟨x,hx,ok⟩ := hg false (fun b => h ⟨k,b⟩)
        exact ⟨x,List.mem_append_right _ hx,ok⟩
      · obtain ⟨x,hx,ok⟩ := hf false k
        exact ⟨x,List.mem_append_left _ hx,ok⟩
    · rintro ⟨h,k⟩
      exact meet_ok _ _ _ (hf true h) (hg true k)
  | cmp x y =>
    intro h
    simp only [expand, Realized, List.mem_singleton, exists_eq_left, forall_eq]
    exact cut_ok a s x y h
  | neg f ih =>
    rw [expand]
    intro h; apply ih; cases s <;> simp_all [Signed,sat]
  | _ => cases s <;> simp [Realized, expand, Signed, sat, Bound.holds]

def check (g : Guard) : Bool :=
  (g.compile.expand true).all fun xs => xs.any fun b => xs.any fun d => b.clash d

theorem certificate (g : Guard) (ok : check g = true) (a : Env) (c : Nat → Prop) :
    ¬g.holds a c := by
  intro h
  obtain ⟨x,hx,k⟩ := Formula.expand_ok a c true _ ((g.correct a c).mpr h)
  obtain ⟨b,hb,hit⟩ := List.any_eq_true.mp (List.all_eq_true.mp ok x hx)
  obtain ⟨d,hd,t⟩ := List.any_eq_true.mp hit
  rw [b.compat a d (k b hb) (k d hd)] at t
  contradiction
end Compose

namespace Compose
-- An independent additive semantics (list of weighted literal or slot
-- occurrences). A coefficient scales the weight directly; no calls to eval.
inductive Leaf where
  | constant (v : Int)
  | slot (n : Nat)

def Term.lin (k : Int) : Term → List (Int × Leaf)
  | .lit n => [(k,.constant n)]
  | .var n => [(k,.slot n)]
  | .add l r => l.lin k ++ r.lin k
  | .mul c t => t.lin (k*c)

def total (a : Env) : List (Int × Leaf) → Int
  | [] => 0
  | (k,.constant n)::t => k*n + total a t
  | (k,.slot n)::t => k*a.num n + total a t

theorem total_append (a : Env) (xs ys : List (Int × Leaf)) :
    total a (xs ++ ys) = total a xs + total a ys := by
  induction xs with
  | nil => simp [total]
  | cons x _ ih =>
    obtain ⟨_,v⟩ := x
    cases v <;> simp [total,ih,Int.add_assoc]

theorem Term.linear (a : Env) (t : Term) (k : Int) :
    total a (t.lin k) = k * t.eval a := by
  induction t generalizing k <;>
    simp_all [lin,total,eval,total_append,Int.mul_add,Int.mul_assoc]

theorem Term.denotation (a : Env) (t : Term) :
    t.eval a = total a (t.lin 1) := by simp [linear]

-- Strength/completeness control on one supported negative cut; not
-- a completeness claim on all cuts (many deliberately pass).
theorem negative_cut (a : Env) (k : Nat) (n : Int) :
    (cut false (.var k) (.lit n)).holds a ↔ ¬ a.num k ≤ n := by
  simp [cut, Bound.holds]; omega
#print axioms Term.denotation
#print axioms negative_cut
end Compose

namespace Compose
-- Numerals on the right are external reference examples, not computed
-- via either semantics; flipping the sign in both semantics must still fail.
theorem positive_seats (a : Env) : (Term.mul 3 (.lit 4)).eval a = 12 := by rfl
theorem subtract_seats (a : Env) : (Term.mul (-2) (.lit 7)).eval a = -14 := by rfl
#print axioms positive_seats
#print axioms subtract_seats
end Compose
