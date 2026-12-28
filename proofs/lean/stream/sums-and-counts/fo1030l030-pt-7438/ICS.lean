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
/-- Six or more researchers and staff, all different and all appointed, are enough. -/
theorem conflict_atleast (r : Round) (six : 6 ≤ r.researchers.length + r.staff.length)
    (hr : r.researchers.Nodup) (hs : r.staff.Nodup) (yes : ∀ x ∈ r.researchers, r.investigator x = true)
    (no : ∀ x ∈ r.staff, r.investigator x = false) (cover : ∀ x ∈ r.researchers ++ r.staff, x ∈ r.appointed) :
    ¬ Five r ∧ ¬ ThreeMajority r := by
  have unique : (r.researchers ++ r.staff).Nodup := by
    refine List.nodup_append.mpr ⟨hr,hs,?_⟩
    intro x hx y hy eq
    subst y
    exact Bool.noConfusion ((yes x hx).symm.trans (no x hy))
  have lower : ¬ r.appointed.length ≤ 5 := by
    intro h
    apply WllLemmas.MandatoryRoster.excess _ 5 unique _ r.appointed h
    · exact cover
    · rw [List.length_append]; omega
  unfold Five ThreeMajority
  omega

/-- Only the six staff seats of art 4(1), all appointed, are used. -/
theorem conflict_any (r : Round) (s : StaffRule r) (cover : ∀ x ∈ r.researchers ++ r.staff, x ∈ r.appointed) :
    ¬ Five r ∧ ¬ ThreeMajority r :=
  conflict_atleast r (by rw [s.1, s.2.1]; decide) s.2.2.1 s.2.2.2.1 s.2.2.2.2.1 s.2.2.2.2.2 cover

theorem conflict (r : Round) (b : Base r) : ¬ Five r ∧ ¬ ThreeMajority r :=
  conflict_any r b.2.1 fun x hx => (b.2.2.2.2.1 x).2 (.inl hx)

theorem instanceFault : Base first ∧ ¬ Five first ∧ ¬ ThreeMajority first :=
  ⟨baseCase, conflict first baseCase⟩
#print axioms baseCase
#print axioms conflict
#print axioms instanceFault
/-- Exact, every appointment under art 4(1): the body has six members (the student is also one of the staff) or seven. -/
theorem six_or_seven_any (r : Round) (s : StaffRule r) (nd : r.appointed.Nodup)
    (cover : ∀ x, x ∈ r.appointed ↔ x ∈ r.researchers ++ r.staff ∨ x = r.learner) :
    r.appointed.length = if r.learner ∈ r.researchers ++ r.staff then 6 else 7 := by
  obtain ⟨h4,h2,hr,hs,yes,no⟩ := s
  have unique : (r.researchers ++ r.staff).Nodup := by
    refine List.nodup_append.mpr ⟨hr,hs,?_⟩
    intro x hx y hy eq
    subst y
    exact Bool.noConfusion ((yes x hx).symm.trans (no x hy))
  split
  · rename_i h
    have p : r.appointed.Perm (r.researchers ++ r.staff) := (List.perm_ext_iff_of_nodup nd unique).2 fun x => by
      rw [cover]; exact ⟨fun k => k.elim id (fun e => e ▸ h), .inl⟩
    rw [p.length_eq]; simp [h4,h2]
  · rename_i h
    have p : r.appointed.Perm (r.learner :: (r.researchers ++ r.staff)) :=
      (List.perm_ext_iff_of_nodup nd (List.nodup_cons.2 ⟨h, unique⟩)).2 fun x => by
        rw [cover, List.mem_cons]; exact Or.comm
    rw [p.length_eq]; simp [h4,h2]
theorem six_or_seven (r : Round) (b : Base r) :
    r.appointed.length = if r.learner ∈ r.researchers ++ r.staff then 6 else 7 :=
  six_or_seven_any r b.2.1 b.2.2.2.1 b.2.2.2.2.1

/-- Control: with one research seat and one staff seat fewer the five of art 4(2) and the three of art 7(2) agree. -/
theorem five_control : ([0,1,2] ++ [3] ++ [4] : List Nat).Nodup ∧ ([0,1,2] ++ [3] ++ [4] : List Nat).length = 5 ∧
    ([0,1,2] ++ [3] ++ [4] : List Nat).length < 2 * 3 := by decide
end ICS7438
#print axioms ICS7438.six_or_seven
#print axioms ICS7438.five_control
