import SpanProof
/- Preselected positive checks and refutations of one damaged claim per row.
   These are fixtures, never counted among real applications. -/
namespace SpanAttacks
open RuleSpan

def f : Fraction := ⟨1,2,.strict⟩
def g : Fraction := ⟨2,3,.inclusive⟩
def A : Piece := ⟨"甲",some f⟩
def B : Piece := ⟨"β",some g⟩
def G : Piece := ⟨"é",none⟩
def E : Piece := ⟨"",some g⟩
def x : Hit := ⟨⟨0,0⟩,⟨1,3⟩,f⟩
def y : Hit := ⟨⟨1,3⟩,⟨2,5⟩,g⟩

-- S01. Restart on a second chunk without advancing over unmarked text.
example : emit origin ([G] ++ [B]) = emit origin [G] ++ emit (advance origin "é") [B] ∧
    emit origin ([G] ++ [B]) ≠ emit origin [G] ++ emit origin [B] := by decide
-- S02. Replace high byte by high character count.
example : x ∈ emit origin [A] ∧ { x with hi := ⟨1,1⟩ } ∉ emit origin [A] := by decide
-- S03. Extend the byte slice to a closed endpoint. Witness has only one piece of its value.
example : x.bytes (printText [A,B]) = A.text.toUTF8 ∧ x.chars (printText [A,B]) = A.text ∧
    ({x with hi := ⟨1,4⟩} : Hit).bytes (printText [A,B]) ≠ A.text.toUTF8 := by decide
-- S04. Demand a positive byte gap.
example : emit origin [A,B] = [x,y] ∧ x.hi.byte ≤ y.lo.byte ∧ ¬ x.hi.byte < y.lo.byte := by decide
-- S05. Shift low but not high.
example : emit ⟨1,3⟩ [B] = [y] ∧ emit ⟨1,3⟩ [B] ≠ [⟨⟨1,3⟩,⟨1,2⟩,g⟩] := by decide
-- S06. Keep zero-width marks on the right only.
example : ((emit origin [E,A]).filter Hit.positive).map Hit.value = [f] ∧
    ((emit origin [E,A]).filter Hit.positive).map Hit.value ≠ [E,A].filterMap Piece.mark := by decide
-- S07. Permit upper endpoint in membership criterion.
example : x ∈ emit origin [A,B] ∧ x.lo.byte ≤ 3 ∧ 3 ≤ x.hi.byte ∧
    atByte [A,B] 3 ≠ some x ∧ atByte [A,B] 2 = some x := by decide
-- S08. Character-unit length instead of byte-unit length gives a false miss.
example : (printText [A]).length ≤ 1 ∧ atByte [A] 1 ≠ none ∧ atByte [G] 1 = none := by decide
-- S09. Ordinal test changed from > to ≥ at equality.
example : rejected [A] 1 2 ≠ none ∧ ({ f with sense := .inclusive } : Fraction).applies 1 2 ∧
    rejected [A] 2 2 = none := by decide
-- S10. Drop passing-prefix requirement: y is emitted at the indicated cut and fails.
example : y ∈ emit origin [A,B] ∧ y.value.applies 1 2 = false ∧
    rejected [A,B] 1 2 ≠ some y ∧ rejected [A,B] 1 2 = some x := by decide
end SpanAttacks
