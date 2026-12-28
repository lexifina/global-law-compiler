-- proof-id: pf-d85293d16c03
prelude
import Init
namespace Moncton
/- Z-222 through .71, Table 17.2 RR-3 P:
“Stable, kennel or cattery, subject to subsection 36(2)” /
“Écurie, chenil ou chatterie, sous réserve du paragraphe 36(2)”
Fixed new stable, horses only. Check the listed building conditions only:
“if the building:” / “si le bâtiment réunit les conditions suivantes :”
not the classification of the use, a variance, or a final permission.
The conditions are in subsection 36(2); both languages were compared with the city's consolidation (to Z-222.47,
April 2025) on 23 December 2026. The later amendments were not read.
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

/-- No site at all satisfies the conditions in both languages. -/
theorem never_both (s : Site) : ¬ (english s ∧ french s) := fun h => incompatible s.nearest ⟨h.1.2.1, h.2.2.1⟩

/-- Control: with the French distance read the English way round ("at least 3 m"), the example meets both versions. -/
example : english exampleSite ∧ common exampleSite ∧ ¬ frLine exampleSite.nearest ∧ 30 ≤ exampleSite.stream := by
  unfold english common enLine frLine exampleSite; decide

theorem witness : english exampleSite ∧
    (common exampleSite ∧ enLine exampleSite.nearest ∧ 30 ≤ exampleSite.stream) ∧
    ¬ french exampleSite := by
  unfold english french common enLine frLine exampleSite
  decide
#print axioms incompatible
#print axioms witness
end Moncton
