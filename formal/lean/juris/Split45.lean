import Lean.Data.Json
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

/- Partial arithmetic certificates. A branch hint specifies a sum of
   nonnegative multiples of signed comparisons (zero based index, weight).
   Indices out of range add zero, never ground truth. To close a branch,
   every variable's coefficient must vanish and the constant must be > 0.
   Uses ℤ to interpret the *source* comparisons (strict/negated cuts).
   May decline genuine integer or Boolean contradictions. -/
namespace Compose.Lia
abbrev Sum := List (Int × Leaf)
-- Split off every occurrence of the selected variable.
def peel (i : Nat) : Sum → Int × Sum
  | [] => (0,[])
  | (w,.constant n)::xs => let (k,ys) := peel i xs; (k,(w,.constant n)::ys)
  | (w,.slot j)::xs => let (k,ys) := peel i xs
                        if i == j then (w+k,ys) else (k,(w,.slot j)::ys)

theorem peel_total (i : Nat) (a : Env) (xs : Sum) :
    total a xs = (peel i xs).1 * a.num i + total a (peel i xs).2 := by
  induction xs with
  | nil => simp [total,peel]
  | cons x xs ih =>
    obtain ⟨w,v⟩ := x
    cases v with
    | constant n => simp only [peel,total]; omega
    | slot j =>
      by_cases h : i = j
      · subst j; simp [peel,total,Int.add_mul]; omega
      · simp [peel,h,total]; omega

def reduce : Nat → Sum → Option Int
  | 0, _ => none
  | _+1, [] => some 0
  | n+1, (k,.constant x)::xs => (reduce n xs).map (fun y => k*x+y)
  | n+1, (k,.slot i)::xs =>
     if k + (peel i xs).1 = 0 then reduce n (peel i xs).2 else none

theorem reduce_ok (a : Env) (n : Nat) (xs : Sum) (c : Int)
    (ok : reduce n xs = some c) : total a xs = c := by
  induction n generalizing xs c with
  | zero => simp [reduce] at ok
  | succ n ih =>
    cases xs with
    | nil => simp [reduce] at ok; exact ok
    | cons v xs =>
      obtain ⟨k,v⟩ := v
      cases v with
      | constant x =>
        simp only [reduce,Option.map_eq_some_iff] at ok
        obtain ⟨y,h,rfl⟩ := ok
        rw [total, ih xs _ h]
      | slot i =>
        rw [reduce] at ok
        split at ok
        · rename_i h
          rw [total,peel_total i a xs, ih _ _ ok, ← Int.add_assoc, ← Int.add_mul,h]
          simp
        · contradiction

abbrev Row := Term × Term
abbrev Branch := List Row
abbrev Cases := List Branch
abbrev Hint := List (Nat × Nat)
def trueRow (a : Env) (r : Row) := r.1.eval a ≤ r.2.eval a
def possible (a : Env) (xs : Cases) := ∃ x ∈ xs, ∀ b ∈ x, trueRow a b
def join (xs ys : Cases) : Cases := xs.flatMap fun x => ys.map fun y => x ++ y

def unfoldRows (s : Bool) : Formula → Cases
 | .tru => if s then [[]] else []
 | .bit _ | .hole _ => [[]] -- weakening
 | .cmp x y => [[if s then (x,y) else (.add y (.lit 1),x)]]
 | .neg f => unfoldRows (!s) f
 | .conj f g => if s then join (unfoldRows true f) (unfoldRows true g)
                 else unfoldRows false f ++ unfoldRows false g

theorem join_ok (a : Env) (xs ys : Cases) :
    possible a xs → possible a ys → possible a (join xs ys) := by
  rintro ⟨x,hx,kx⟩ ⟨y,hy,ky⟩
  refine ⟨x++y, List.mem_flatMap.mpr ⟨x,hx,List.mem_map.mpr ⟨y,hy,rfl⟩⟩, ?_⟩
  intro b hb
  rcases List.mem_append.mp hb with h|h
  · exact kx b h
  · exact ky b h

theorem unfold_ok (a : Env) (c : Nat → Prop) (s : Bool) (f : Formula) :
    Signed s (f.sat a c) → possible a (unfoldRows s f) := by
  classical
  induction f generalizing s with
  | conj f g hf hg =>
    cases s
    · simp only [Formula.sat, Signed, unfoldRows, Bool.false_eq_true, ↓reduceIte]
      intro h
      by_cases k : f.sat a c
      · obtain ⟨x,hx,ok⟩ := hg false (fun b => h ⟨k,b⟩)
        exact ⟨x,List.mem_append_right _ hx,ok⟩
      · obtain ⟨x,hx,ok⟩ := hf false k
        exact ⟨x,List.mem_append_left _ hx,ok⟩
    · rintro ⟨h,k⟩
      exact join_ok _ _ _ (hf true h) (hg true k)
  | cmp x y =>
    cases s <;> simp [possible,unfoldRows,Signed,Formula.sat,trueRow,Term.eval]; omega
  | neg f ih =>
    rw [unfoldRows]
    intro h; apply ih; cases s <;> simp_all [Signed,Formula.sat]
  | _ => cases s <;> simp [possible,unfoldRows,Signed,Formula.sat]

def combine (rs : Branch) : Hint → Sum
  | [] => []
  | (j,m)::ks => match rs[j]? with
    | none => combine rs ks
    | some (x,y) => x.lin m ++ y.lin (-m) ++ combine rs ks

theorem combine_ok (a : Env) (rs : Branch) (hs : Hint)
    (hr : ∀ r ∈ rs, trueRow a r) : total a (combine rs hs) ≤ 0 := by
  induction hs with
  | nil => simp [combine,total]
  | cons k ks ih =>
    obtain ⟨j,m⟩ := k
    rw [combine]
    split
    · exact ih
    · rename_i x y h
      have eq : x.eval a ≤ y.eval a := hr (x,y) (List.mem_of_getElem? h)
      have bound := Int.mul_le_mul_of_nonneg_left eq (Int.natCast_nonneg m)
      simp only [total_append, Term.linear, Int.neg_mul]; omega

def dead (rs : Branch) (h : Hint) : Bool :=
  let ws := combine rs h
  match reduce (ws.length+1) ws with
  | none => false
  | some v => decide (0 < v)

theorem dead_ok (rs : Branch) (h : Hint) (ok : dead rs h = true)
    (a : Env) : ¬∀ r ∈ rs, trueRow a r := by
  unfold dead at ok
  dsimp only at ok
  split at ok
  · contradiction
  · rename_i v hv
    intro live
    have b := combine_ok a rs h live
    rw [reduce_ok _ _ _ _ hv] at b
    simp only [decide_eq_true_eq] at ok; omega

def accepts : Cases → List Hint → Bool
  | [], [] => true
  | r::rs,h::hs => dead r h && accepts rs hs
  | _,_ => false

theorem accepts_ok (cs : Cases) (hs : List Hint) (ok : accepts cs hs = true)
    (a : Env) : ¬possible a cs := by
  induction cs generalizing hs with
  | nil => simp [possible]
  | cons r rs ih =>
    cases hs with
    | nil => contradiction
    | cons h hs =>
      simp only [accepts, Bool.and_eq_true] at ok
      rintro ⟨x,hx,k⟩
      rcases List.mem_cons.mp hx with eq|inside
      · subst x; exact dead_ok r h ok.1 a k
      · exact ih _ ok.2 ⟨x,inside,k⟩

def verify (g : Guard) (hs : List Hint) : Bool := accepts (unfoldRows true g.compile) hs

theorem certificate (g : Guard) (hs : List Hint) (ok : verify g hs = true)
    (a : Env) (c : Nat → Prop) : ¬g.holds a c := by
  intro h
  exact accepts_ok _ _ ok a (unfold_ok a c true _ ((g.correct a c).mpr h))
#print axioms certificate
end Compose.Lia
/- Integer split: every value on exactly one side of a suggested cut.
   No reliance on a solver's choice of variable, cut or upper/lower hints. -/
namespace Compose.Lia

def splitGuards (g : Guard) (i : Nat) (n : Int) : Guard × Guard :=
  (.both g (.le (.var i) (.lit n)), .both g (.lt (.lit n) (.var i)))

def splitVerify (g : Guard) (i : Nat) (n : Int) (lo hi : List Hint) : Bool :=
  let gs := splitGuards g i n
  verify gs.1 lo && verify gs.2 hi

theorem splitCert (g : Guard) (i : Nat) (n : Int) (lo hi : List Hint)
    (ok : splitVerify g i n lo hi = true) (a : Env) (c : Nat → Prop) : ¬g.holds a c := by
  intro hg
  simp only [splitVerify,splitGuards,Bool.and_eq_true] at ok
  by_cases h : a.num i ≤ n
  · exact certificate _ _ ok.1 a c ⟨hg, h⟩
  · have lt : n < a.num i := by omega
    exact certificate _ _ ok.2 a c ⟨hg, lt⟩
#print axioms splitCert
end Compose.Lia

namespace Compose
/- Executable witness check after compilation. Even for unknowns this only
   proves satisfaction for the indicated completion. No claim is made here
   about suppressed text not present in the input formula. -/
def Formula.run (ρ : Env) (c : Nat → Bool) : Formula → Bool
 | .tru => true
 | .bit i => ρ.bit i
 | .hole k => c k
 | .cmp a b => decide (a.eval ρ ≤ b.eval ρ)
 | .conj f g => run ρ c f && run ρ c g
 | .neg f => !(run ρ c f)

theorem Formula.run_ok (ρ : Env) (c : Nat → Bool) (f : Formula) :
    f.run ρ c = true ↔ f.sat ρ (fun k => c k = true) := by
  induction f <;> simp_all [run,sat] <;> grind

def witness (g : Guard) (ρ : Env) : Bool := g.compile.run ρ (fun _ => false)

theorem witness_iff (g : Guard) (ρ : Env) : witness g ρ = true ↔
    g.holds ρ (fun _ => False) := by
  simp [witness,Formula.run_ok, Guard.correct]
#print axioms witness_iff

-- External sample: receipt on Friday (5), both actors live, day 53 on
-- Tuesday. Can designate at 0 given 45 days; not given 60. Toggle each
-- bit directly in Env; intended input convention is true = applies.
def receipt (s t : Bool) : Env :=
  ⟨fun i => [5,50,53,0].getD i 0, fun i => [s,t].getD i false⟩
def eligibility (n : Int) : Guard :=
  .both (.both (.flag 0) (.flag 1))
    (.both (.eq (.var 0) (.lit 5))
      (.both (.eq (.var 1) (.lit 50))
        (.both (.eq (.var 2) (.add (.var 1) (.lit 3)))
          (.both (.le (.lit 0) (.var 3)) (.le (.add (.var 3) (.lit n)) (.var 2))))))
example : witness (eligibility 45) (receipt true true) = true := by decide +kernel
example : witness (eligibility 45) (receipt false true) = false := by decide +kernel
example : witness (eligibility 45) (receipt true false) = false := by decide +kernel
example : witness (eligibility 45) (receipt false false) = false := by decide +kernel
example : witness (eligibility 60) (receipt true true) = false := by decide +kernel
example : witness (eligibility 53) (receipt true true) = true := by decide +kernel
example : witness (eligibility 54) (receipt true true) = false := by decide +kernel
end Compose

/- Runtime adapter. Read run.py's own JSON, no Python-written Lean terms,
   no parsing of the pretty story or solver syntax. TRUSTED glue and I/O,
   separate from the theorems. Guard.compile / witness / check / Lia.verify
   below are EXACTLY the functions in the proven core. -/
namespace Wire
open Lean Compose
abbrev E := Except String
abbrev Vars := Array Json
abbrev Val := Json × Json

def req (b : Bool) (why : String) : E Unit := if b then pure () else throw why
def get (j : Json) (k : String) := j.getObjVal? k
def slot (v : Json) : E Json := do
  let a ← ["subject","measure","unit","when","frame"].mapM fun k => do
    return Json.str (← (← get v k).getStr?)
  return .arr a.toArray

def lookupVar (vs : Vars) (v : Json) (bit : Bool) : E Nat := do
  let k ← slot v
  req (((← k.getArrVal? 2) == .str "bool") == bit) "wrong lookupVar sort"
  let some i := vs.findIdx? (· == k) | throw "lookupVar absent"
  return i

def number (vs : Vars) (n : Json) : E Compose.Term := do
  if let .ok i := n.getInt? then return .lit i
  if let .ok args := get n "terms" then
    let mut t := Term.lit (← (← get n "constant").getInt?)
    for pair in (← args.getArr?) do
      let #[a,b] ← pair.getArr? | throw "bad term"
      t := .add t (.mul (← a.getInt?) (.var (← lookupVar vs b false)))
    return t
  return .var (← lookupVar vs n false)

def no (x : Guard) : Guard := .unless .always x

def atom (vs : Vars) (a : Json) : E Guard := do
  let v ← get a "var"
  let op ← (← get a "op").getStr?
  let n ← get a "value"
  if (← get v "unit") == .str "bool" then
    req (op == "=") "flag operator"
    let x := Guard.flag (← lookupVar vs v true)
    return if (← n.getBool?) then x else no x
  let x := Term.var (← lookupVar vs v false)
  let y ← number vs n
  match op with
  | "<=" => return .le x y
  | "<" => return .lt x y
  | "=" => return .eq x y
  | ">" => return .lt y x
  | ">=" => return .le y x
  | _ => throw "unsupported comparison"

def expr (vs : Vars) (atoms : Json) : Nat → Json → E Guard
  | 0,_ => throw "depth cap"
  | _+1,.bool v => return if v then .always else no .always
  | _+1,.str key => do atom vs (← get atoms key)
  | l+1,j => do
    let op :: args := (← j.getArr?).toList | throw "empty operator"
    match (← op.getStr?), ← args.mapM (expr vs atoms l) with
    | "and",a::as => return as.foldl Guard.both a
    | "or",a::as => return as.foldl Guard.either a
    | "iff",[a,b] => return .means a b
    | "not",[a] => return no a
    | _,_ => throw "bad operator or arity"

/- Variables are re-interned from all non-null atoms, not from a
   suggested variable list. Hints use row numbers, not variable ids. -/
def intern (vs : Vars) (v : Json) : E Vars := do
  let k ← slot v
  return if vs.contains k then vs else vs.push k

def slots (atoms : Json) : E Vars := do
  let mut vs := #[]
  for (_,a) in (← atoms.getObj?).toList do
    let x ← get a "var"
    let k ← (← get a "kind").getStr?
    req ((k == "UNKNOWN") == (x == .null)) "UNKNOWN requires null var and vice versa"
    if x != .null then
      vs ← intern vs x
      let y ← get a "value"
      if let .ok _ := y.getObj? then
        if let .ok args := get y "terms" then
          for p in (← args.getArr?) do
            let #[_,v] ← p.getArr? | throw "term arity"
            vs ← intern vs v
        else vs ← intern vs y
  return vs

def readWitness (vs : Vars) (a : Json) (f : Formula) : E Env := do
  let mut bits := Array.replicate vs.size false
  let mut nums := Array.replicate vs.size (0:Int)
  let mut seen := #[]
  for (k,y) in (← (← get a "values").getObj?).toList do
    let key ← Json.parse k
    let some i := vs.findIdx? (· == key) | throw "extra assignment"
    req (!(seen.contains i)) "duplicate slot"
    seen := seen.push i
    if (← key.getArrVal? 2) == .str "bool" then bits := bits.set! i (← y.getBool?)
    else nums := nums.set! i (← y.getInt?)
  let u := f.support
  req (u.all seen.contains && seen.all u.contains) "assignment domain"
  return ⟨fun i => nums[i]?.getD 0, fun i => bits[i]?.getD false⟩

-- Resource guard only. Do not materialize a large product.
def count (s : Bool) : Formula → E Nat
  | .neg f => count (!s) f
  | .conj f g => do
    let a ← count s f
    let b ← count s g
    let n := if s then a*b else a+b
    req (n ≤ 512) "expanded cases >512"
    return n
  | .tru => return if s then 1 else 0
  | _ => return 1

def weights (xs : Json) : E (List Lia.Hint) := do
  let hs ← xs.getArr?
  return ← hs.toList.mapM fun row => do
    (← row.getArr?).toList.mapM fun p => do
      let #[a,b] ← p.getArr? | throw "bad coefficient pair"
      return (← a.getNat?, ← b.getNat?)

-- Lia.combine is total (unused bad indices contribute nothing). Reject
-- out-of-branch references as a matter of trace hygiene too.
def inRange (g : Guard) (hs : List Lia.Hint) : Bool :=
  let bs := Lia.unfoldRows true g.compile
  bs.length == hs.length && (bs.zip hs).all fun (b,h) => h.all fun (i,_) => i < b.length

def close (vs : Vars) (g : Guard) (h : Json) (key : String) : E String := do
  let _ ← count true g.compile
  if Compose.check g then return "cut"
  let some xs := (get h key).toOption | throw "cut open; no hints"
  if let .ok v := get xs "slot" then
    let i ← lookupVar vs v false
    let n ← (← get xs "value").getInt?
    let l ← weights (← get xs "lo")
    let r ← weights (← get xs "hi")
    let gs := Lia.splitGuards g i n
    req (inRange gs.1 l && inRange gs.2 r) "bad split index"
    req (Lia.splitVerify g i n l r) "split proof rejected"
    return "integer"
  let hints ← weights xs
  req (inRange g hints) "bad linear index"
  req (Lia.verify g hints) "proof rejected"
  return "linear"

structure Named where
  label : String
  guard : Guard
  ident : String

abbrev Fs := Array Named

def named (vs : Vars) (atoms : Json) (p : Json) (id : String) : E Named := do
  if id.startsWith "b" then
    let #[_,_,issues] ← p.getArr? | throw "background arity"
    let _ ← issues.getArr?
  else req ((← p.getArr?).size == 2) "test arity"
  return ⟨← (← p.getArrVal? 0).getStr?,← expr vs atoms 90 (← p.getArrVal? 1),id⟩

def clauses (vs : Vars) (atoms : Json) (j : Json) (tag : String) : E Fs := do
  let mut xs := #[]
  for p in (← j.getArr?) do
    xs := xs.push (← named vs atoms p (tag ++ toString xs.size))
  return xs

def conj (xs : Fs) : Guard :=
  match xs.toList with
  | [] => .always
  | x::ys => ys.foldl (fun g y => .both g y.guard) x.guard

def allNo (xs : Fs) : Named :=
  let labels := (xs.toList.map (·.label)).eraseDups
  ⟨"NOT (" ++ String.intercalate " ; " labels ++ ")", no (conj xs),"t0"⟩

def selectCore (xs : Fs) (a : Json) : E Fs := do
  let ids ← (← get a "core_ids").getArr?
  let ns ← (← get a "core").getArr?
  req (ids.size == ns.size) "core cardinality"
  let mut out : Fs := #[]
  for i in [:ids.size] do
    let id ← ids[i]!.getStr?
    let some f := xs.find? (·.ident == id) | throw "core id"
    req (f.label == (← ns[i]!.getStr?) && !out.any (·.ident == id)) "core label or duplicate"
    out := out.push f
  return out

-- Test the actual slice boundary. Also test the combined valuation on
-- the full question, not just on the part handed to Z3.
def adjudicate (vs : Vars) (b : Env) (xs rest : Fs) (a h : Json) (key : String) : E String := do
  let g := conj xs
  let outside := conj rest
  let u := g.compile.support
  req (!(outside.compile.support.any u.contains)) "slice split"
  match ← (← get a "result").getStr? with
  | "sat" =>
    let v ← readWitness vs a g.compile
    req (witness g v) "model failed"
    let v' := patch v b u.contains
    req (witness (.both g outside) v') "full model failed"
    return "model"
  | "unsat" =>
    let a1 ← close vs g h key
    let a2 ← close vs (conj (← selectCore xs a)) h (key ++ ":core")
    return a1 ++ "/" ++ a2
  | _ => throw "no solver result"

def fieldArray (j : Json) (k : String) : E (Array Json) := do (← get j k).getArr?

def checkRow (vs : Vars) (atoms : Json) (b : Env) (bg : Fs) (z h : Json) (i : Nat) : E (Array String) := do
  let mut js := #[]
  for j in (← fieldArray z "background_indices") do
    let m ← j.getNat?
    req (m < bg.size && !js.contains m) "background index"
    js := js.push m
  let bs := js.filterMap fun j => bg[j]?
  let rest := (Array.range bg.size).filterMap fun j => if js.contains j then none else bg[j]?
  let q ← get z "question"
  let ts ← clauses vs atoms (← get q "test") "t"
  let mut plan := #[("slice",bs),("positive",bs ++ ts),("negative",bs.push (allNo ts))]
  let fs ← fieldArray q "contrast"
  for j in [:fs.size] do
    plan := plan.push ("contrast" ++ toString j,bs.push (← named vs atoms fs[j]! "t0"))
  let cs ← fieldArray q "controls"
  for j in [:cs.size] do
    plan := plan.push ("live" ++ toString j,bs.push (← named vs atoms cs[j]! "t0"))
  let ds ← fieldArray q "remove"
  for j in [:ds.size] do
    let k ← ds[j]!.getStr?
    req (bs.any (·.label == k)) "definition not in slice"
    plan := plan.push ("without_definition" ++ toString j,(bs.filter (·.label != k)) ++ ts)
  let mut messages := #[]
  for (key,xs) in plan do
    let a ← get z key
    let k := s!"{i}:{key}"
    if let .ok y := get z "cvc5" then
      req ((← get a "result") == (← get y key)) (k ++ " cvc5 mismatch")
    match adjudicate vs b xs rest a h k with
    | .ok mode => messages := messages.push (k ++ "=" ++ mode)
    | .error e => throw (k ++ " " ++ e)
  return messages

def replay (d h : Json) : E (Array String) := do
  let p ← get d "program"
  let atoms ← get p "atoms"
  let vs ← slots atoms
  let bg ← clauses vs atoms (← get p "background") "b"
  let g := conj bg
  let a ← get d "background"
  req ((← get a "result") == .str "sat") "background not SAT"
  let b ← readWitness vs a g.compile
  req (witness g b) "background failed"
  let zs ← fieldArray d "questions"
  let mut messages := #["background=model"]
  for i in [:zs.size] do
    messages := messages ++ (← checkRow vs atoms b bg zs[i]! h i)
  return messages
end Wire

open Lean

def main : IO UInt32 := do
  let stdin ← IO.getStdin
  let mut n := 0
  let mut bad := false
  repeat
    let l ← stdin.getLine
    if l.isEmpty then break
    let hs ← stdin.getLine
    n := n+1
    let result : Wire.E _ := do
      Wire.replay (← Json.parse l) (← Json.parse hs)
    match result with
    | .ok msgs => IO.println s!"CHECKED-FORMULAS {n} {String.intercalate " " msgs.toList}"
    | .error e =>
      IO.println s!"UNVERIFIED {n} {e}"
      bad := true
    (← IO.getStdout).flush
  return if bad || n == 0 then 1 else 0
