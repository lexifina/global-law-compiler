import Certificates
open Juris
namespace Extra

def missing (xs : List Int) (b : Bool) : Prop :=
  match xs with
  | x :: ys => b = true ↔ ¬∃ y ∈ ys, y = x
  | _ => False

def repeated (xs : List Int) (b : Bool) : Prop := b = true ↔ ¬xs.Nodup

def sum (xs : List Int) (b : Bool) : Prop :=
  match xs with
  | x :: ys => b = true ↔ x ≠ ys.sum
  | _ => False

def empty (xs : List Int) (b : Bool) : Prop :=
  match xs with
  | [l,u] => b = true ↔ ¬∃ x, l ≤ x ∧ x ≤ u
  | _ => False

def different (xs : List Int) (b : Bool) : Prop :=
  match xs with
  | [x,y] => b = true ↔ ¬x = y
  | _ => False

def endpoints (xs : List Int) (b : Bool) : Prop :=
  match xs with
  | [l,u,r,v] => b = true ↔ r ≤ l ∧ u ≤ v
  | _ => False

def unbalanced (xs : List Int) (b : Bool) : Prop :=
  b = true ↔ xs.sum ≠ 0 ∨ ∃ l r, xs = l ++ r ∧ l.sum < 0

def differentLists (xs : List Int) (b : Bool) : Prop :=
  match xs with
  | n :: ys => 0 ≤ n ∧ n.toNat ≤ ys.length ∧
      (b = true ↔ ¬∃ z, z = ys.take n.toNat ∧ z = ys.drop n.toNat)
  | _ => False

def alternatives (xs : List Int) (b : Bool) : Prop :=
  match xs with
  | [a,c] => b = true ↔ ¬∃ x : Bool, (if x then c == 1 else a == 1) = x ∧
      ∀ y : Bool, (if y then c == 1 else a == 1) = y → y = x
  | _ => False

def halves (xs : List Int) (b : Bool) : Prop :=
  match xs with
  | [v,t,s] => b = true ↔ ¬(if s == 1 then v > t-v else v ≥ t-v)
  | _ => False

def flatten (es : Links) : List Int := es.flatMap fun p => [p.1,p.2]

def witness (m i j : Int) (es : Links) (ks : List Nat) (live : List Int) (b : Bool) : Prop :=
  if m = 0 then b = endCert es i j ks live
  else m = 1 ∧ live = [] ∧ b = cycleCert es i j ks

def paths (xs : List Int) (b : Bool) : Prop :=
  match xs with
  | m::i::j::n::ys =>
    let r := n.toNat
    let more := ys.drop (2*r)
    let cnt := if m = 0 then r else r-1
    let indices := more.take cnt
    1 ≤ n ∧ n ≤ 512 ∧ ∃ es,
      flatten es = ys.take (2*r) ∧ es.length = r ∧
      indices.length = cnt ∧ (∀ x ∈ indices, 0 ≤ x) ∧
      witness m i j es (indices.map Int.toNat) (more.drop cnt) b
  | _ => False
end Extra
