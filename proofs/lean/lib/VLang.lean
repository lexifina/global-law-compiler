/-
  VLang: a typed condition language for the operative condition of one rule, and its meaning.
  Written and frozen (sha256 in frozen/FROZEN.txt) before any checker was written.
  Check "versions", 17 Dec 2026.

  Facts are numbered 0, 1, 2, ...; fact i has a domain `Dom` (integers from `lo`, up to `hi` when
  given). Amounts, ages, days and counts are integer facts; an enumerated list (a category, a type
  of vehicle, a kind of person) is a finite domain 0..n-1 whose names live outside Lean; a yes/no
  fact is the domain 0..1.
-/
namespace Versions

/-- The domain of one fact: every integer `a` with `lo ≤ a`, and `a ≤ h` when `hi = some h`. -/
structure Dom where
  lo : Int
  hi : Option Int
deriving Repr, DecidableEq

/-- Is `a` in the domain? -/
def Dom.ok (d : Dom) (a : Int) : Bool :=
  decide (d.lo ≤ a) && (match d.hi with
    | none => true
    | some h => decide (a ≤ h))

/-- One domain per fact. -/
abbrev Schema := List Dom
/-- One value per fact (fact i is `v.getD i 0`). -/
abbrev Input := List Int

/-- An input is valid for a schema when it has one value per fact and each value is in its domain. -/
def Valid : Schema → Input → Prop
  | [], [] => True
  | d :: s, a :: v => d.ok a = true ∧ Valid s v
  | _, _ => False

/-- Comparison of a fact with a threshold, as the words say it:
    lt "less than / under", le "not more than / at most / up to and including",
    gt "more than / over / exceeding", ge "at least / not less than / or more",
    eq "exactly / equal to", ne "other than". -/
inductive Op
  | lt | le | gt | ge | eq | ne
deriving Repr, DecidableEq

/-- The condition language. -/
inductive Cond
  /-- always met -/
  | tt
  /-- never met -/
  | ff
  /-- fact `x` compared with threshold `k` -/
  | cmp (x : Nat) (op : Op) (k : Int)
  /-- fact `x` between `lo` and `hi`; each bound inclusive (true) or exclusive (false) -/
  | between (x : Nat) (lo : Int) (loIncl : Bool) (hi : Int) (hiIncl : Bool)
  /-- fact `x` is one of the listed values ("including A, B and C") -/
  | incl (x : Nat) (ks : List Int)
  /-- fact `x` is none of the listed values ("excluding A, B and C") -/
  | excl (x : Nat) (ks : List Int)
  | and (a b : Cond)
  | or (a b : Cond)
  | not (a : Cond)
  /-- `base` is met, except where `exc` is met ("unless", "except", "other than where") -/
  | unless (base exc : Cond)
deriving Repr, DecidableEq

/-- The value of fact `x` in input `v`. -/
def Input.at (v : Input) (x : Nat) : Int := v.getD x 0

/-- What a comparison means. -/
def Op.holds : Op → Int → Int → Bool
  | .lt, a, k => decide (a < k)
  | .le, a, k => decide (a ≤ k)
  | .gt, a, k => decide (k < a)
  | .ge, a, k => decide (k ≤ a)
  | .eq, a, k => decide (a = k)
  | .ne, a, k => !decide (a = k)

/-- What a condition means on one input. -/
def eval (v : Input) : Cond → Bool
  | .tt => true
  | .ff => false
  | .cmp x op k => op.holds (v.at x) k
  | .between x lo li hi hi' =>
      (if li then decide (lo ≤ v.at x) else decide (lo < v.at x)) &&
      (if hi' then decide (v.at x ≤ hi) else decide (v.at x < hi))
  | .incl x ks => decide (v.at x ∈ ks)
  | .excl x ks => !decide (v.at x ∈ ks)
  | .and a b => eval v a && eval v b
  | .or a b => eval v a || eval v b
  | .not a => !eval v a
  | .unless a b => eval v a && !eval v b

end Versions
