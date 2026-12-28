/-
  VCheck: the checker (program). Written after VLang/VClaim were frozen.
  Idea: a condition can only change its answer on fact x where x crosses a threshold k named for x,
  i.e. between k - 1 and k or between k and k + 1. So the values {lower end of the domain} ∪ {k, k+1}
  are the left ends of every stretch on which all atoms are constant; the product of these values
  over the facts (the grid) meets every stretch-box at its lexicographically smallest corner.
  The checker evaluates both readings on the grid and returns the smallest separating point.
-/
import VLang
namespace Versions

/-- every (fact, threshold) pair named by a condition -/
def keys : Cond → List (Nat × Int)
  | .tt => []
  | .ff => []
  | .cmp x _ k => [(x, k)]
  | .between x lo _ hi _ => [(x, lo), (x, hi)]
  | .incl x ks => ks.map fun k => (x, k)
  | .excl x ks => ks.map fun k => (x, k)
  | .and a b => keys a ++ keys b
  | .or a b => keys a ++ keys b
  | .not a => keys a
  | .unless a b => keys a ++ keys b

/-- the cut points of fact x: every threshold k named for x, and k + 1 -/
def cuts (ps : List (Nat × Int)) (x : Nat) : List Int :=
  ps.flatMap fun p => if p.1 = x then [p.2, p.2 + 1] else []

/-- drop repeated values -/
def uniq : List Int → List Int
  | [] => []
  | a :: l =>
    let r := uniq l
    if a ∈ r then r else a :: r

/-- candidate values of a fact with domain d: the lower end and every cut, kept inside the domain -/
def cands (d : Dom) (cs : List Int) : List Int :=
  (uniq (d.lo :: cs)).filter d.ok

/-- the grid: one candidate per fact (facts numbered from i) -/
def grid (ps : List (Nat × Int)) : Nat → Schema → List Input
  | _, [] => [[]]
  | i, d :: s => (cands d (cuts ps i)).flatMap fun a => (grid ps (i + 1) s).map (a :: ·)

/-- lexicographic order, as a program -/
def lexLeB : Input → Input → Bool
  | [], _ => true
  | _ :: _, [] => false
  | a :: v, b :: w => decide (a < b) || (decide (a = b) && lexLeB v w)

/-- keep the smaller of the best so far and the next -/
def pickMin : Option Input → Input → Option Input
  | none, w => some w
  | some m, w => if lexLeB m w then some m else some w

/-- `none`: the readings agree on every valid input; `some w`: the smallest valid input on which they differ -/
def check (s : Schema) (c₁ c₂ : Cond) : Option Input :=
  let ps := keys c₁ ++ keys c₂
  ((grid ps 0 s).filter fun w => eval w c₁ != eval w c₂).foldl pickMin none

end Versions
