-- proof-id: pf-fc1b576c21b2
import WllLemmas.Distinct
-- Peru Ley 16076, promulgated 1966-03-04, art 14, p:01pxpg500.
-- Person identifiers are illustrative; offices in both organs are not counted twice.
namespace Ayacucho
structure Appointments where
  -- a) «Por el Presidente del Consejo de Delegados, que también lo presidirá»
  chair : Nat
  -- b) «Por un representante del Poder Ejecutivo designado por Resolución Suprema»
  executive : Nat
  -- c) «El delegado del Instituto Nacional de Planificación acreditado ante el Consejo de Delegados»
  planner : Nat
  -- d) «Cuatro miembros designados por el Consejo de Delegados»
  -- «uno que represente a los profesionales»
  professional : Nat
  -- «uno a los empleados y obreros»
  labour : Nat
  -- «uno que represente a las Instituciones agropecuarias e industriales»
  industry : Nat
  -- «y uno que represente a la Minería y el Comercio»
  trade : Nat

-- «estará formado por ...» a)-d), all offices filled, order immaterial to size.
def members (r : Appointments) :=
  [r.chair, r.executive, r.planner, r.professional, r.labour, r.industry, r.trade].eraseDups
-- «El Directorio estará formado por seis miembros»
def sizeRule (n : Nat) : Prop := n = 6
-- Even allowing a person in two roles, absent overlap the count cannot work.
def compliant (r : Appointments) := sizeRule (members r).length

def separate : Appointments := ⟨0,1,2,3,4,5,6⟩
theorem fullAllocation : (members separate).length = 7 ∧ ¬ compliant separate := by
  unfold compliant sizeRule
  decide
#print axioms fullAllocation
-- Sensitivity only: no legal authorisation for merger inferred.
theorem overlapControl : compliant { separate with professional := 0 } := by
  unfold compliant sizeRule
  decide
#print axioms overlapControl
/-! The later proof le421-1r states the same for any type of persons and any assignment; both rest on
`WllLemmas.Distinct`. -/
/-- General: with seven different people in the seven offices, whoever they are, the board has seven members, not six. -/
theorem separate_never (r : Appointments)
    (d : [r.chair, r.executive, r.planner, r.professional, r.labour, r.industry, r.trade].Nodup) :
    ¬ sizeRule (WllLemmas.Distinct.distinct
      [r.chair, r.executive, r.planner, r.professional, r.labour, r.industry, r.trade]).length := by
  rw [WllLemmas.Distinct.length_distinct_of_pairwise _ d]
  simp [sizeRule]
end Ayacucho
#print axioms Ayacucho.separate_never
