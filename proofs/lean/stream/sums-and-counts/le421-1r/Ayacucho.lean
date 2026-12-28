-- proof-id: pf-c4015c5a787e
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

/-- Fewer than seven members, for whatever reason, already means a dual holding. -/
theorem fewer_needs_dual {Person : Type} [DecidableEq Person] (holder : Post → Person)
    (h : (members listed holder).length < 7) : ∃ p ∈ listed, ∃ q ∈ listed, p ≠ q ∧ holder p = holder q :=
  shared_of_fewer listed listed_distinct holder h

/-- Every compliant board, for every assignment, has one person in two different listed posts,
a dual holding art 14 neither provides for nor regulates. -/
theorem compliant_needs_dual {Person : Type} [DecidableEq Person] (holder : Post → Person)
    (h : compliant holder) : ∃ p ∈ listed, ∃ q ∈ listed, p ≠ q ∧ holder p = holder q :=
  fewer_needs_dual holder (by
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

#print axioms listed_distinct
#print axioms separate_not_compliant
#print axioms compliant_needs_dual
#print axioms separate_exists

/-- Exact: over every assignment of people to the seven posts, a board can have n members iff n is from 1 to 7. Six is
possible only with one person in two posts (`compliant_needs_dual`); eight is the control and is impossible. -/
theorem size_iff (n : Nat) : (∃ holder : Post → Nat, (members listed holder).length = n) ↔ 1 ≤ n ∧ n ≤ 7 := by
  constructor
  · rintro ⟨holder, rfl⟩
    refine ⟨List.length_pos_of_mem ((mem_distinct _ (holder .president)).2 (List.mem_map_of_mem (by decide))), ?_⟩
    exact Nat.le_trans (length_distinct_le _) (by simp [listed])
  · rintro ⟨h1, h7⟩
    have key : ∀ k : Fin 7, (members listed (fun p => min (listed.idxOf p) k.val)).length = k.val + 1 := by decide
    exact ⟨_, (key ⟨n - 1, by omega⟩).trans (by simp only; omega)⟩
#print axioms size_iff
