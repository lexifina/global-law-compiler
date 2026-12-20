import RuleSpan

/- Annotator sidecar invalidation at disputed byte windows. Never alter the print.
   Each disputed byte invalidates its entire token, not just an interior byte.
   Empty tokens have no disputed bytes. -/
namespace RuleSpan

def touched (cuts : List Nat) (a b : Cursor) : Bool :=
  cuts.any (fun i => decide (a.byte ≤ i ∧ i < b.byte))

def suspect (cuts : List Nat) (h : Hit) : Bool := touched cuts h.lo h.hi

def mask (cuts : List Nat) (c : Cursor) : List Piece → List Piece
  | [] => []
  | p::ps =>
    let d := advance c p.text
    let t := if touched cuts c d then none else p.mark
    ⟨p.text,t⟩ :: mask cuts d ps

def invalidate (xs : List Piece) (cuts : List Nat) := mask cuts origin xs

def affected (xs : List Piece) (cuts : List Nat) :=
  cuts.filterMap (atByte xs)

def lost (xs : List Piece) (cuts : List Nat) :=
  (emit origin xs).length - (emit origin (invalidate xs cuts)).length

def dropPositive (xs : List Piece) (v b : Nat) : List Nat :=
  ((emit origin xs).filter fun h => h.positive && !(h.value.applies v b)).map (fun h => h.lo.byte)

end RuleSpan
