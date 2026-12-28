-- proof-id: pf-009b461fb69f
import Juris
open Juris
-- Return maps on a single Boolean, and exact comparisons to half.
def nonunique (f g : Bool) := decide (f ≠ g)

theorem nonunique_spec (f g : Bool) : nonunique f g = true ↔
    ¬∃ x : Bool, (if x then g else f) = x ∧ ∀ y : Bool, (if y then g else f) = y → y=x := by
  cases f <;> cases g <;> decide

def fallsShort (v t : Int) (strict : Bool) := if strict then decide (2*v ≤ t) else decide (2*v < t)

theorem fallsShort_spec (v t : Int) (strict : Bool) : fallsShort v t strict = true ↔
    ¬(if strict then v > t-v else v ≥ t-v) := by
  cases strict <;> simp [fallsShort] <;> omega
-- A certificate supplies an edge of the displayed witness, and a walk back,
-- or a walk to a label outside the supplied live set. No completeness premise
-- about the underlying act is inferred from these positive witnesses.
def cycleCert (es : Links) (i j : Int) (ks : List Nat) :=
  decide ((i,j) ∈ es) && steps es.toArray i j ks

theorem cycleCert_sound (es : Links) (i j : Int) (ks : List Nat)
    (h : cycleCert es i j ks) : ∃ a b, (a,b) ∈ es ∧ Walk es b a := by
  simp only [cycleCert,Bool.and_eq_true,decide_eq_true_eq] at h
  exact loop_yes es i j ks h.2 h.1

def endCert (es : Links) (i j : Int) (ks : List Nat) (live : List Int) :=
  steps es.toArray j i ks && absent j live

theorem endCert_sound (es : Links) (i j : Int) (ks : List Nat) (live : List Int)
    (h : endCert es i j ks live) : Walk es i j ∧ j ∉ live := by
  simp only [endCert,Bool.and_eq_true,absent_spec] at h
  exact ⟨path_yes es i j ks h.1, fun m => h.2 ⟨j,m,rfl⟩⟩

/-- Every walk has a certificate: the positions of its links. -/
theorem path_iff (es : Links) (i j : Int) : (∃ ks, steps es.toArray j i ks = true) ↔ Walk es i j := by
  refine ⟨fun ⟨ks,h⟩ => path_yes es i j ks h,fun p => ?_⟩
  induction p with
  | stay => exact ⟨[],by simp [steps]⟩
  | more m _ ih =>
    obtain ⟨ks,h⟩ := ih
    obtain ⟨k,lt,e⟩ := List.getElem_of_mem m
    exact ⟨k::ks,by simp [steps,lt,e,h]⟩
/-- Exact: a cycle certificate exists iff the links contain a cycle. -/
theorem cycleCert_iff (es : Links) : (∃ i j ks, cycleCert es i j ks = true) ↔ ∃ a b, (a,b) ∈ es ∧ Walk es b a := by
  refine ⟨fun ⟨i,j,ks,h⟩ => cycleCert_sound es i j ks h,fun ⟨a,b,m,p⟩ => ?_⟩
  obtain ⟨ks,h⟩ := (path_iff es b a).2 p
  exact ⟨a,b,ks,by simp [cycleCert,m,h]⟩
/-- Exact: an end certificate exists iff the walk exists and its end is not live. -/
theorem endCert_iff (es : Links) (i j : Int) (live : List Int) :
    (∃ ks, endCert es i j ks live = true) ↔ Walk es i j ∧ j ∉ live := by
  refine ⟨fun ⟨ks,h⟩ => endCert_sound es i j ks live h,fun ⟨p,n⟩ => ?_⟩
  obtain ⟨ks,h⟩ := (path_iff es i j).2 p
  refine ⟨ks,?_⟩
  simp only [endCert,Bool.and_eq_true,absent_spec]
  exact ⟨h,fun ⟨_,m,e⟩ => n (e ▸ m)⟩

def edges : List Int → Option Links
  | [] => some []
  | a::b::xs => (edges xs).map ((a,b) :: ·)
  | _ => none

-- mode i j n (edge endpoints) indices-in-es [live]. n counts edges;
-- cycle certificates start at j, with the asserted (i,j) first.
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

theorem joint_spec (a b : Int) : (!touch (a,b) (a,b)) = true ↔ ¬∃ x, a ≤ x ∧ x ≤ b := by
  simp [← Bool.not_eq_true,touch_spec,hit]

theorem pair_cells_spec (a b c d : Int) :
    (gapTest (a,d) [(a,b),(c,d)] || touch (a,b) (c,d)) = true ↔
    (∃ x, uncovered (a,d) [(a,b),(c,d)] x) ∨ ∃ y, hit (a,b) y ∧ hit (c,d) y := by
  rw [Bool.or_eq_true,gap_verified,touch_spec]
-- Only mathematical packets cross this interface. Reject unknown shapes.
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

theorem same_spec (a b : Int) : decide (a ≠ b) = true ↔ ¬a = b := by simp

theorem swallow_spec (a b c d : Int) (hab : a ≤ b) :
    decide (c ≤ a ∧ b ≤ d) = true ↔ ∀ x : Int, hit (a,b) x → hit (c,d) x := by
  simp only [hit,decide_eq_true_eq]
  constructor
  · intro h x hx; omega
  · intro h
    exact ⟨(h a ⟨by omega,hab⟩).1,(h b ⟨hab,by omega⟩).2⟩

def main : IO Unit := do
  let stdin ← IO.getStdin
  repeat
    let line ← stdin.getLine
    if line.isEmpty then break
    match (line.trimAscii.toString.splitOn " ").mapM String.toInt? >>= vote with
    | some b => IO.println (if b then "1" else "0")
    | none => throw (IO.userError "unknown certificate")

/-! Controls: a chain that does not come back is no cycle, and a chain that ends at a live label is no dead end. -/
example : cycleCert [(1,2),(2,1)] 1 2 [1] = true := by decide
example : cycleCert [(1,2),(2,3)] 1 2 [1] = false := by decide
example : endCert [(1,2),(2,3)] 1 3 [0,1] [1,2] = true ∧ endCert [(1,2),(2,3)] 1 3 [0,1] [1,3] = false := by decide
