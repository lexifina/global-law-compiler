import PeriodC
import EarliestC
import AdjacentC
import RetainC
import AttacksS
namespace CompareAttacks
open RuleSpan RuleSpan.Compare SpanAttacks

def H : Piece := ⟨"χ",some ⟨3,2,.inclusive⟩⟩
def U : Piece := ⟨"u",some (alter .inclusive f)⟩
def V : Piece := ⟨"v",some (alter .strict g)⟩
def D : Piece := ⟨"d",some ⟨3,4,.inclusive⟩⟩
-- C01: trim must respect BOTH parts of valid.
example : rejected [H] 0 0 = none ∧ !(compile [H]).applies 0 0 ∧
    rejected [H] 5 4 ≠ none ∧ (compile [H]).applies 5 4 := by decide
-- C02: tie without sense.
example : (compile [A]).numerator * (compile [U]).denominator =
    (compile [U]).numerator * (compile [A]).denominator ∧ ¬ blocks [A] U := by
  rw [cut02];decide
-- C03: endpoint-only search and tighter bound max(d,d').
example : challenge f g = some ⟨3,5⟩ ∧ rejected [A] 1 2 ≠ none ∧ rejected [B] 2 3 = none ∧
    count [A] [B] 1 + count [A] [B] 2 + count [A] [B] 3 = 0 := by decide
-- C04: substituting any bounded challenge need not return the earliest.
example : challenge (compile []) (compile [B]) = some ⟨0,1⟩ ∧
    challenge f (compile [V]) = some ⟨2,3⟩ ∧
    smallest (compile [U]) (compile [B]) = some ⟨1,2⟩ ∧
    challenge (compile [U]) (compile [H]) = some ⟨1,2⟩ ∧
    smallest (compile [U]) (compile [H]) = some ⟨1,1⟩ := by decide
-- C05,C07: removing positive b is unsound, in particular for raw malformed tokens.
example : count [] [H] 0 = 0 ∧ loads floorCut (compile [H]) 0 = 1 ∧
    limit floorCut (compile [H]) = 1 ∧ count [] [H] 1 = 2 ∧
    (compile [H]).numerator*floorCut.denominator - floorCut.numerator*(compile [H]).denominator = 1 := by decide
-- C06: an unreduced ratio needs gcd; strict instead of inclusive changes at base 2.
example : let r : Fraction := ⟨2,4,.inclusive⟩
          period r = 2 ∧ ¬r.denominator ∣ 2 ∧ r.applies 1 2 ≠ (alter .strict r).applies 1 2 := by decide
-- C08: losing the highest mark is not enough to conclude a change.
example : retention [A,A] [0] ∧ suspect [0] x ∧ ¬retention [A,B] [3] := by decide
-- C09: remove strict lower or inclusive upper guard: either endpoint can now separate.
example : count [U] [B] 2 = 1 ∧ count [A] [V] 3 = 1 ∧
    (∀ k m : Nat, k > 0 → m > 0 → (combine f g k m).base ≥ 5) := by
  refine ⟨by decide,by decide,?_⟩;simp [combine,f,g];omega
-- C09 without adjacency: (3,5) strictly between, smaller than sum of bases.
example : count [A] [D] 5 = 1 ∧
    (∀ k m : Nat, k > 0 → m > 0 → (combine f (compile [D]) k m).base ≥ 6) := by
  refine ⟨by decide,?_⟩;rw [show compile [D] = ⟨3,4,.inclusive⟩ by decide]
  simp [combine,f];omega
-- C10: same three independent single-guard attacks, at each pair's own product.
example : count [A] [B] 6 = 0 ∧ count [A] [B] 7 = 1 ∧
    count [U] [B] 6 = 1 ∧ count [A] [V] 6 = 1 ∧ count [A] [D] 8 = 1 := by decide
end CompareAttacks
