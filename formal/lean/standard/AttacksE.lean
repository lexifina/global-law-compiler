import PacketE
namespace RuleSpan.Editor.Controls

def f : Fraction := ⟨1,2,.strict⟩
def sample : List Piece := [⟨"\r",none⟩,⟨"𐀀\na",some f⟩,⟨"",some f⟩]
def p : Point := ⟨0,1⟩
def gap : Point := ⟨0,2⟩
def right : Point := ⟨0,3⟩
def stop : Point := ⟨1,1⟩
def s := doc sample
def h : Hit := ⟨⟨1,1⟩,⟨4,7⟩,f⟩

-- E01 Keep ending column after a new LF; E02 count scalars rather than units.
theorem joinBad : index zero (s ++ ['\n']) ≠ index zero s ++ [⟨2,1⟩] := by decide
theorem joinGood : index zero (s ++ ['\n']) = index zero s ++ [⟨2,0⟩] := by decide
theorem inverseBad : splitAt? s right ≠ some (s.take 3,s.drop 3) := by decide
theorem inverseGood : splitAt? s right = some (s.take 2,s.drop 2) := by decide
-- E03 count right endpoint; E04 accept any point on row before EOF or inside bounding box.
theorem selectBad : select s p right ≠ some ['𐀀','\n'] := by decide
theorem selectGood : select s p right = some ['𐀀'] ∧ select s right p = none ∧
    select s p p = some [] := by decide
theorem lineBad : splitAt? s ⟨0,4⟩ = none ∧ ¬before stop ⟨0,4⟩ := by unfold before; decide
theorem pairBad : splitAt? s gap = none ∧ before gap right := by unfold before; decide
theorem lineGood : splitAt? s right ≠ none ∧ splitAt? s stop ≠ none := by decide
-- E05 scalar offset as byte offset; E06 include high, or accept interior of surrogate pair.
theorem roundBad : (splitAt? s stop).map (fun v => cursor v.1) ≠ some ⟨4,4⟩ := by decide
theorem roundGood : h ∈ emit origin sample ∧ locate s h.hi = stop ∧
    (splitAt? s stop).map (fun v => cursor v.1) = some ⟨4,7⟩ := by decide
theorem ownerBad : owner sample stop ≠ some h ∧ owner sample gap ≠ some h ∧
    before p gap ∧ before gap stop := by unfold before; decide
theorem ownerGood : owner sample p = some h ∧ owner sample right = some h ∧
    owner sample zero = none := by decide
end RuleSpan.Editor.Controls
