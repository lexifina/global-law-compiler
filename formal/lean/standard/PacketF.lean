import Front
namespace RuleSpan

def F01 (xs : List Piece) := ∀ b cap, sameReport xs b cap (frontier xs b cap)

def F02 (xs : List Piece) := ∀ b cap h, h ∈ frontier xs b cap ↔
   ∃ v, v ≤ cap ∧ rejected xs v b = some h

def F03 (xs : List Piece) := ∀ b cap, (frontier xs b cap).Pairwise (fun x y =>
   weight x.value b cap < weight y.value b cap ∧ x.hi.byte ≤ y.lo.byte ∧ x.hi.cp ≤ y.lo.cp)

def F04 (xs : List Piece) := ∀ b cap, (frontier xs b cap).length ≤ cap + 1

def F05 (xs : List Piece) := ∀ b cap rs,
   (sameReport xs b cap rs ∧ rs.length ≤ (frontier xs b cap).length) ↔
    rs = frontier xs b cap

def F06 (xs : List Piece) := ∀ b cap v h,
   rejected xs (min v cap) b = some h ↔ h ∈ frontier xs b cap ∧
   startOf b cap h (frontier xs b cap) ≤ min v cap ∧ min v cap < weight h.value b cap

def F07 (xs : List Piece) := ∀ b cap v,
   rejected xs (min v cap) b = none ↔ stopAt b cap 0 (frontier xs b cap) ≤ min v cap

def F08 (xs : List Piece) := ∀ b cap cuts,
   ((frontier xs b cap).filter fun h => !(suspect cuts h)).Sublist
     (frontier (invalidate xs cuts) b cap)

def F09 (xs : List Piece) := ∀ b cap cuts,
   (∀ v, rejected xs (min v cap) b = rejected (invalidate xs cuts) (min v cap) b) ↔
   ∀ h ∈ frontier xs b cap, h ∉ affected xs cuts

def F10 (xs : List Piece) := ∀ b cap k,
   frontier xs b (min k cap) =
   (frontier xs b cap).filter (fun h => decide (startOf b cap h (frontier xs b cap) ≤ k))
end RuleSpan
