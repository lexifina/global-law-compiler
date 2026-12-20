import Compare
namespace RuleSpan.Compare

def C01 (xs : List Piece) := ∀ w, valid w →
  (pass xs w ↔ (compile xs).applies w.votes w.base = true)

def C02 (xs : List Piece) := ∀ p, blocks xs p ↔
  tighter (compile xs) (trim (p.mark.getD floorCut)) = false

def C03 (xs : List Piece) := ∀ ys,
  match challenge (compile xs) (compile ys) with
  | none => ¬ ∃ w, separates xs ys w
  | some w => separates xs ys w ∧ w.base ≤ (compile xs).denominator + (compile ys).denominator

def C04 (xs : List Piece) := ∀ ys w, smallest (compile xs) (compile ys) = some w ↔
  separates xs ys w ∧ ¬ ∃ z, separates xs ys z ∧ earlier z w

def C05 (xs : List Piece) := ∀ ys b, 0 < b →
  count xs ys b = loads (compile xs) (compile ys) b

def C06 (xs : List Piece) := ∀ b, flipBoundary xs b ↔ period (compile xs) ∣ b

def C07 (xs : List Piece) := ∀ ys b, 0 < b →
  let f := compile xs
  let g := compile ys
  count xs ys (b + limit f g) = count xs ys b +
    (g.numerator * f.denominator - f.numerator * g.denominator)

def C08 (xs : List Piece) := ∀ cuts, retention xs cuts = true ↔
  ∀ w, valid w → (pass xs w ↔ pass (invalidate xs cuts) w)

def C09 (xs : List Piece) := ∀ ys,
  let f := compile xs
  let g := compile ys
  neighbors f g → ∀ w,
    separates xs ys w ↔ ∃ k m, 0 < k ∧ 0 < m ∧ combine f g k m = w

def C10 (xs : List Piece) := ∀ ys,
  let f := compile xs
  let g := compile ys
  neighbors f g → count xs ys (limit f g) = 0 ∧
    ∀ b, limit f g < b → 0 < count xs ys b
end RuleSpan.Compare
