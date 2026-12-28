-- proof-id: pf-93da6a22e616
import WllLemmas.Distinct
open WllLemmas.Distinct

/-!
le421-1r (supersedes le421-1). Peru Ley 16076 (1966) art 14, Directorio of the Ayacucho development
corporation: 'El Directorio estará formado por seis miembros:' then (a)-(d). Over EVERY assignment of
persons (any type) to the listed posts, not one example.
-/

/-- The posts art 14 lists, one per singular office and one per represented sector in (d). -/
inductive Post where
  /-- a) 'Por el Presidente del Consejo de Delegados, que también lo presidirá' -/
  | president
  /-- b) 'Por un representante del Poder Ejecutivo designado por Resolución Suprema' -/
  | executive
  /-- c) 'El delegado del Instituto Nacional de Planificación acreditado ante el Consejo' -/
  | planning
  /-- d) 'Cuatro miembros designados por el Consejo de Delegados uno que represente a los
  profesionales, uno a los empleados y obreros, uno que represente a las Instituciones agropecuarias
  e industriales y uno que represente a la Minería y el Comercio' -/
  | professionals
  | workers
  | agroIndustry
  | miningCommerce
  deriving DecidableEq

/-- (a)-(d) in order; (d) contributes its 'Cuatro miembros'. -/
def listed : List Post :=
  [.president, .executive, .planning, .professionals, .workers, .agroIndustry, .miningCommerce]

/-- (d) alone: 'Cuatro miembros'. -/
def listedD : List Post := [.professionals, .workers, .agroIndustry, .miningCommerce]

theorem d_is_cuatro : listedD.length = 4 := rfl

theorem listed_distinct : listed.Pairwise (· ≠ ·) := by decide

/-- Head of art 14: 'estará formado por seis miembros'. -/
def size : Nat := 6

/-- A board formed under art 14: the members are the distinct holders of the listed posts and their
number is the one the head fixes. -/
def compliant {Person : Type} [DecidableEq Person] (holder : Post → Person) : Prop :=
  (members listed holder).length = size

/-- Every assignment with separate holders gives seven members: never six. -/
theorem separate_not_compliant {Person : Type} [DecidableEq Person] (holder : Post → Person)
    (sep : ∀ p q, p ≠ q → holder p ≠ holder q) : ¬ compliant holder := by
  unfold compliant size
  rw [members_of_separate listed listed_distinct holder sep]
  decide

/-- Every compliant board, for every assignment, has one person in two different listed posts,
a dual holding art 14 neither provides for nor regulates. -/
theorem compliant_needs_dual {Person : Type} [DecidableEq Person] (holder : Post → Person)
    (h : compliant holder) : ∃ p ∈ listed, ∃ q ∈ listed, p ≠ q ∧ holder p = holder q :=
  shared_of_fewer listed listed_distinct holder (by
    unfold compliant size at h
    rw [h]
    decide)

/-- Non-vacuous: separate holders exist for any supply of persons at least seven strong. -/
theorem separate_exists : ∃ holder : Post → Nat, (∀ p q, p ≠ q → holder p ≠ holder q) ∧
    (members listed holder).length = 7 := by
  refine ⟨fun p => match p with
    | .president => 0 | .executive => 1 | .planning => 2 | .professionals => 3
    | .workers => 4 | .agroIndustry => 5 | .miningCommerce => 6, ?_, by decide⟩
  intro p q hpq
  cases p <;> cases q <;> simp_all

/-- Control: a board of six does exist once one person holds two of the listed posts (president and executive). -/
theorem compliant_exists : ∃ holder : Post → Nat, compliant holder ∧ holder .president = holder .executive := by
  refine ⟨fun p => match p with
    | .president => 0 | .executive => 0 | .planning => 2 | .professionals => 3
    | .workers => 4 | .agroIndustry => 5 | .miningCommerce => 6, ?_, rfl⟩
  unfold compliant; decide

#print axioms listed_distinct
#print axioms separate_not_compliant
#print axioms compliant_needs_dual
#print axioms separate_exists
