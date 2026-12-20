import MaskV
namespace RuleSpan

def M01 (xs : List Piece) := ∀ cuts c,
  emit c (mask cuts c xs) = (emit c xs).filter (fun h => !suspect cuts h)

def M02 (xs : List Piece) := ∀ cuts h, h ∈ affected xs cuts ↔
  h ∈ emit origin xs ∧ h ∉ emit origin (invalidate xs cuts)

def M03 (xs : List Piece) := ∀ cuts i, atByte (invalidate xs cuts) i =
  (atByte xs i).filter (fun h => decide (h ∉ affected xs cuts))

def M04 (xs : List Piece) := ∀ a b,
  invalidate xs a = invalidate xs b ↔
  ∀ h, h ∈ affected xs a ↔ h ∈ affected xs b

def M05 (xs : List Piece) := ∀ cuts,
  lost xs cuts = ((affected xs cuts).eraseDups).length

def M06 (xs : List Piece) := ∀ a b,
  lost xs (a ++ b) + lost xs (a.filter (fun i =>
    ((atByte xs i).any (fun h => decide (h ∈ affected xs b))))) = lost xs a + lost xs b

def M07 (xs : List Piece) := ∀ cuts v b,
  rejected (invalidate xs cuts) v b = none ↔
    ∀ h ∈ emit origin xs, h.value.applies v b = false → h ∈ affected xs cuts

def M08 (xs : List Piece) := ∀ v b,
  (∃ cuts, rejected (invalidate xs cuts) v b = none) ↔
    ∀ f : Fraction, ⟨"",some f⟩ ∈ xs → f.applies v b = true

def M09 (xs : List Piece) := ∀ v b n,
  (∃ cuts : List Nat, cuts.length ≤ n ∧ rejected (invalidate xs cuts) v b = none) ↔
   (dropPositive xs v b).length ≤ n ∧
   rejected (invalidate xs (dropPositive xs v b)) v b = none

def M10 (xs : List Piece) := ∀ v b,
  invalidate xs (dropPositive xs v b) =
  xs.map (fun p => if p.text = "" then p else
    {p with mark := p.mark.filter (fun f => f.applies v b)})
end RuleSpan
