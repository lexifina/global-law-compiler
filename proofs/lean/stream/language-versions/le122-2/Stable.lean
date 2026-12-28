-- proof-id: pf-7f5f3cad8159
prelude
import Init
namespace Moncton
/- Z-222 through .71, Table 17.2 RR-3 P:
“Stable, kennel or cattery, subject to subsection 36(2)” /
“Écurie, chenil ou chatterie, sous réserve du paragraphe 36(2)”
Fixed new stable, horses only. Check the listed building conditions only:
“if the building:” / “si le bâtiment réunit les conditions suivantes :”
not the classification of the use, a variance, or a final permission.
Whole-metre sites; nearest property line is used for setbacks. -/
structure Site where
  area : Nat -- m²
  height : Nat
  horses : Nat
  nearest : Nat
  stream : Nat
  front : Bool
  flank : Bool

-- (a) “does not exceed 120 square metres” / “sa superficie n’est pas supérieure à 120 m2”
-- (b) “does not exceed a height of nine metres” / “sa hauteur n’est pas supérieure à 9 m”
-- (c) “no more than four horses” / “un maximum de 4 chevaux”
-- (e) “is not located within the front yard or flankage yard” /
-- “il n’est pas situé dans la cour avant ou dans une cour de flanc”
def common (s : Site) : Prop :=
  s.area ≤ 120 ∧ s.height ≤ 9 ∧ s.horses ≤ 4 ∧ s.front = false ∧ s.flank = false

-- (d) “at least three metres from a property line”
def enLine (m : Nat) : Prop := 3 ≤ m
-- d) “à moins de 3 m des limites de propriété”
def frLine (m : Nat) : Prop := m < 3
-- (d) “and 30 metres from a watercourse” (literal; also test minimum)
def english (s : Site) : Prop := common s ∧ enLine s.nearest ∧ s.stream = 30
-- d) “et à une distance minimale de 30 m d’un cours d’eau”
def french (s : Site) : Prop := common s ∧ frLine s.nearest ∧ 30 ≤ s.stream

def exampleSite : Site := ⟨60, 4, 1, 6, 30, false, false⟩

theorem incompatible (m : Nat) : ¬ (enLine m ∧ frLine m) := by
  intro h
  exact Nat.not_lt_of_ge h.1 h.2

theorem witness : english exampleSite ∧
    (common exampleSite ∧ enLine exampleSite.nearest ∧ 30 ≤ exampleSite.stream) ∧
    ¬ french exampleSite := by
  unfold english french common enLine frLine exampleSite
  decide
#print axioms incompatible
#print axioms witness
/-- Exact, every distance: the French line condition is the negation of the English one. -/
theorem opposite (m : Nat) : frLine m ↔ ¬ enLine m := (Nat.not_le).symm
/-- Every site: no stable meets both versions, whichever way the watercourse words are read. -/
theorem never_both (s : Site) : ¬ ((common s ∧ enLine s.nearest) ∧ french s) :=
  fun h => incompatible _ ⟨h.1.2, h.2.2.1⟩
/-- Every site meeting the common conditions at 30 m or more from water meets exactly one version. -/
theorem exactly_one (s : Site) (h : common s) (w : 30 ≤ s.stream) : french s ↔ ¬ (common s ∧ enLine s.nearest) :=
  ⟨fun f e => never_both s ⟨e, f⟩, fun e => ⟨h, (opposite _).2 fun l => e ⟨h, l⟩, w⟩⟩
/-- Exact, every site: exactly one version is met iff the common conditions hold and, closer than 3 m to a property line,
the water is at least 30 m away. -/
theorem exactly_one_iff (s : Site) : (french s ↔ ¬ (common s ∧ enLine s.nearest)) ↔
    common s ∧ (s.nearest < 3 → 30 ≤ s.stream) := by
  unfold french enLine frLine
  by_cases c : common s <;> by_cases l : s.nearest < 3 <;> by_cases w : 30 ≤ s.stream <;> simp [c, l, w] <;> omega
/-- Control: with "pas à moins de 3 m" the two line conditions are the same. -/
theorem corrected (m : Nat) : ¬ frLine m ↔ enLine m := Nat.not_lt
end Moncton
#print axioms Moncton.opposite
#print axioms Moncton.never_both
#print axioms Moncton.exactly_one
#print axioms Moncton.corrected
