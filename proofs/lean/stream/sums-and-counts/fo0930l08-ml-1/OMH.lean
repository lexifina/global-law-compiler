-- proof-id: pf-bf415e660957
import WllLemmas.Distinct
open WllLemmas.Distinct
namespace OMH
-- Decree 2024-0782 art.1: « L’article 5 ... est modifié ainsi qu’il suit ».
-- Static design of the board under the replacement wording, not a meeting or actual appointments.
-- Each Nat identifies a person; sources may designate the same individual.
structure Sources where
  -- « Président : Le ministre chargé de l’Habitat ou son représentant »
  housing : Nat
  delegate : Nat
  -- « le représentant du ministre chargé des Finances »
  finance : Nat
  -- « le représentant du ministre chargé de l’Emploi »
  jobs : Nat
  -- « le représentant du ministre chargé de l’Administration territoriale »
  territory : Nat
  -- « le représentant du ministre chargé de l’Industrie »
  industry : Nat
  revenue : Nat
  -- « le Directeur national de l’Urbanisme et de l’Habitat »
  urban : Nat
  -- « le Directeur général des Domaines et du Cadastre »
  land : Nat
  -- « un (01) représentant du Conseil national du Patronat du Mali (CNPM) »
  cnpm : Nat
  -- « un (01) représentant de la Chambre de Commerce et d’Industrie du Mali (CCIM) »
  ccim : Nat
  -- « un (01) représentant des travailleurs »
  staff : Nat

-- « 1. Représentants des pouvoirs publics » including the chair, one of the alternatives.
def publicSeats (s : Sources) (proxy : Bool) :=
  [if proxy then s.delegate else s.housing, s.finance, s.jobs, s.territory,
   s.industry, s.revenue, s.urban, s.land]
-- « 2. Représentants des usagers »; « 3. Représentant du personnel »
def seats (s : Sources) (proxy : Bool) := publicSeats s proxy ++ [s.cnpm,s.ccim] ++ [s.staff]
-- « dont les sièges sont repartis comme suit »: every member must have a listed seat.
-- Relax to a subset for the impossibility proof: even leaving positions vacant cannot help.
def closed (s : Sources) (p : Bool) (board : List Nat) := board ⊆ distinct (seats s p)
-- « est composé de douze (12) membres » counts members, not duplicate names.
def total (board : List Nat) := board.Nodup ∧ board.length = 12

-- All designations available, no double duty. Both chair alternatives form full listed rosters.
def sample : Sources := ⟨0,11,1,2,3,4,5,6,7,8,9,10⟩
theorem attainable (p : Bool) :
    closed sample p (seats sample p) ∧ (seats sample p).Nodup ∧
    (seats sample p).length = 11 := by
  constructor
  · simp [closed, List.subset_def, mem_distinct]
  · cases p <;> decide

-- If the list were open, a twelfth distinct individual could be added.
example : ([0,1,2,3,4,5,6,7,8,9,10,11] : List Nat).Nodup ∧
    ([0,1,2,3,4,5,6,7,8,9,10,11] : List Nat).length = 12 := by decide

theorem conflict (s : Sources) (p : Bool) (board : List Nat)
    (allocation : closed s p board) (size : total board) : False := by
  have upper : (distinct (seats s p)).length ≤ 11 := length_distinct_le (seats s p)
  have h : board.length ≤ 11 := Nat.le_trans (List.Nodup.length_le_of_subset size.1 allocation) upper
  have n : board.length = 12 := size.2
  omega

theorem instanceFault : closed sample false (seats sample false) ∧
    ∀ board, closed sample false board → ¬total board :=
  ⟨(attainable false).1, conflict sample false⟩
#print axioms attainable
#print axioms conflict
#print axioms instanceFault
/-- Exact on the sample, minister or delegate: a board of n different people from the listed seats exists iff n ≤ 11. The
twelve members of the text are the planted fault. -/
theorem size_iff (p : Bool) (n : Nat) :
    (∃ board, closed sample p board ∧ board.Nodup ∧ board.length = n) ↔ n ≤ 11 := by
  constructor
  · rintro ⟨board, c, d, rfl⟩
    exact Nat.le_trans (List.Nodup.length_le_of_subset d c) (length_distinct_le (seats sample p))
  · intro h
    refine ⟨(seats sample p).take n, fun x hx => (attainable p).1 (List.mem_of_mem_take hx),
      (attainable p).2.1.sublist (List.take_sublist _ _), ?_⟩
    rw [List.length_take, (attainable p).2.2]; exact Nat.min_eq_left h
#print axioms size_iff
/-- Exact for any holders, one person in several seats included: n members iff the listed seats name n different people. -/
theorem size_any_iff (s : Sources) (p : Bool) (n : Nat) :
    (∃ board, closed s p board ∧ board.Nodup ∧ board.length = n) ↔ n ≤ (distinct (seats s p)).length := by
  rw [← board_iff]
  constructor
  · rintro ⟨b, c, d, l⟩; exact ⟨b, d, l, fun x hx => (mem_distinct _ x).1 (c hx)⟩
  · rintro ⟨b, d, l, c⟩; exact ⟨b, fun x hx => (mem_distinct _ x).2 (c x hx), d, l⟩
#print axioms size_any_iff
end OMH
