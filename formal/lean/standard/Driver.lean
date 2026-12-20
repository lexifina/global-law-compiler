import Inspect
namespace RuleSpan.Session
open Lex Editor Compare

-- The runtime result is Option Review, not this test rendering.
def verifyTrace (D : Book) (s : Text) (es : List Request) : Prop :=
  (inspect D s es = none ↔ ¬ ∃ t, chain s es t) ∧
  ∀ r, inspect D s es = some r → safeReport D s es r ∧
      (r.lost = none ∧ r.gained = none ↔ ∀ w, valid w → (allows D s w ↔ allows D r.after w))

theorem complete {D : Book} (a : safe D = true) (s es) : verifyTrace D s es :=
  ⟨refuse a s es,fun _ p => ⟨sound a p, invariant a p⟩⟩

def nums (xs : List Nat) := String.intercalate "," (xs.map toString)

def dump (s : Text) (k : Flag) :=
  match k with
  | none => "-"
  | some (w,h) =>
    let p := locate s h.lo
    let q := locate s h.hi
    let n := match h.value.sense with | .strict => 1 | .inclusive => 0
    let key := ((select s p q).getD []).map Char.toNat
    nums ([w.base,w.votes,h.value.numerator,h.value.denominator,n,
      h.lo.cp,h.lo.byte,h.hi.cp,h.hi.byte,p.row,p.col,q.row,q.col] ++ key)

def display (D : Book) (s : Text) (es : List Request) :=
  match inspect D s es with
  | none => "reject"
  | some r => nums (r.after.map Char.toNat) ++ "|" ++ dump r.after r.lost ++ "|" ++ dump s r.gained

#print axioms complete
end RuleSpan.Session
