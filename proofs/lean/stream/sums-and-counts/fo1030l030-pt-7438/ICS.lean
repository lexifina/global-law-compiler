-- proof-id: pf-796aacc4be5c
import WllLemmas.MandatoryRoster
namespace ICS7438
-- Despacho 7438/2024, annex. Person identifiers refer to the same appointment date.
structure Round where
  investigator : Nat → Bool
  student : Nat → Bool
  researchers : List Nat
  staff : List Nat
  learner : Nat
  proposed : List Nat
  appointed : List Nat
  chairProposal : Nat
  chair : Nat
  businessDay : Nat
  termYear : Nat
  resigned : List Nat

-- Arts 9, 5(1–3) “no dia útil seguinte à publicação”, “três anos”,
-- “podendo ser renovado uma vez”, “podem renunciar ... por escrito”,
-- “substituir um membro ... período remanescente”. Initial appointments only:
-- day 1 = first working day after publication, no later replacements or renewals.
def Initial (r : Round) : Prop :=
  r.businessDay = 1 ∧ r.termYear = 1 ∧ r.termYear ≤ 3 ∧ r.resigned = []

-- Art 4(1) “quatro investigadores, dois membros do pessoal não investigador”:
-- counts of persons in opposite staff categories, not counts of job titles.
def StaffRule (r : Round) : Prop :=
  r.researchers.length = 4 ∧ r.staff.length = 2 ∧
  r.researchers.Nodup ∧ r.staff.Nodup ∧
  (∀ x ∈ r.researchers, r.investigator x = true) ∧
  (∀ x ∈ r.staff, r.investigator x = false)

-- Art 4(1) “e um/a estudante nomeados pelo Conselho Científico sob proposta do/a Diretor/a”.
-- Proposed by Director, appointed by Scientific Council. Membership by person:
-- the student can coincide with any appointee. Art 4(3) “em acumulação”
-- preserves underlying duties, does not merge opposite staff classes.
def Base (r : Round) : Prop :=
  Initial r ∧ StaffRule r ∧ r.student r.learner = true ∧ r.appointed.Nodup ∧
  (∀ x, x ∈ r.appointed ↔ x ∈ r.researchers ++ r.staff ∨ x = r.learner) ∧
  (∀ x ∈ r.appointed, x ∈ r.proposed) ∧
  -- Art 4(2) “Presidente ... de entre ... pelo Conselho Científico sob proposta do/a Diretor/a”
  r.chair ∈ r.appointed ∧ r.chair = r.chairProposal

-- Art 4(2) “de entre os seus cinco membros”: size of that same body.
def Five (r : Round) : Prop := r.appointed.length = 5
-- Art 7(2) “maioria dos seus membros ... ou seja, três membros, tendo cada membro um voto”.
-- Test the numerical gloss alone, counting each participant once regardless of mode.
def ThreeMajority (r : Round) : Prop := r.appointed.length < 2 * 3

def first : Round := ⟨fun x => x < 4, fun x => x == 6, [0,1,2,3], [4,5], 6,
  [0,1,2,3,4,5,6], [0,1,2,3,4,5,6], 0, 0, 1, 1, []⟩

theorem baseCase : Base first := by
  simp [Base, Initial, StaffRule, first, List.nodup_cons, or_assoc]

-- No constraint on the identity of the student beyond art 4(1).
theorem conflict (r : Round) (b : Base r) : ¬ Five r ∧ ¬ ThreeMajority r := by
  obtain ⟨_, ⟨h4,h2,hr,hs,yes,no⟩,_,_,cover,_⟩ := b
  have unique : (r.researchers ++ r.staff).Nodup := by
    apply List.nodup_append.mpr
    refine ⟨hr,hs,?_⟩
    intro x hx y hy eq
    subst y
    exact Bool.noConfusion ((yes x hx).symm.trans (no x hy))
  have lower : ¬ r.appointed.length ≤ 5 := by
    intro h
    apply WllLemmas.MandatoryRoster.excess _ 5 unique _ r.appointed h
    · exact fun x hx => (cover x).mpr (.inl hx)
    · simp [h4,h2]
  unfold Five ThreeMajority
  omega

theorem instanceFault : Base first ∧ ¬ Five first ∧ ¬ ThreeMajority first :=
  ⟨baseCase, conflict first baseCase⟩
#print axioms baseCase
#print axioms conflict
#print axioms instanceFault
end ICS7438
