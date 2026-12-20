import Coord
namespace RuleSpan.Editor

def E01 (xs : List Piece) := ∀ tail : Tape,
  index zero (doc xs ++ tail) = (index zero (doc xs)).take (doc xs).length ++
     (index zero tail).map (shift (along (doc xs)))

def E02 (xs : List Piece) := ∀ p l r, splitAt? (doc xs) p = some (l,r) ↔
  doc xs = l ++ r ∧ along l = p

def E03 (xs : List Piece) := ∀ p q m, select (doc xs) p q = some m ↔
  ∃ l r, doc xs = l ++ m ++ r ∧ along l = p ∧ along (l ++ m) = q

def E04 (xs : List Piece) := ∀ p, splitAt? (doc xs) p = none ↔
  before (along (doc xs)) p ∨ ∃ l x r, doc xs = l ++ x :: r ∧
    p.row = (along l).row ∧ (along l).col < p.col ∧
      (x = '\n' ∨ 65536 ≤ x.toNat ∧ p.col = (along l).col+1)

def E05 (xs : List Piece) := ∀ h ∈ emit origin xs,
  (splitAt? (doc xs) (locate (doc xs) h.lo)).map (fun a => cursor a.1) = some h.lo ∧
  (splitAt? (doc xs) (locate (doc xs) h.hi)).map (fun a => cursor a.1) = some h.hi ∧
  select (doc xs) (locate (doc xs) h.lo) (locate (doc xs) h.hi) =
    some (h.chars (printText xs)).toList

def E06 (xs : List Piece) := ∀ p h, owner xs p = some h ↔
  h ∈ emit origin xs ∧ p ∈ index zero (doc xs) ∧
  ¬ before p (locate (doc xs) h.lo) ∧ before p (locate (doc xs) h.hi)

end RuleSpan.Editor
