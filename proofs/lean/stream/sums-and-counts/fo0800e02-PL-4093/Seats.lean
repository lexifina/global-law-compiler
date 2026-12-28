-- proof-id: pf-4ca68ea49110
import Ballot
import WllLemmas.FixedMass
open WllLemmas.CapacitySum Election
-- LIX/464/22, annex §3(1) 'Młodzieżowa Rada Miejska liczy 13 członków'.
def statutory (n : Nat) : Prop := n = 13
-- §3(3) 'w liczbie wynikającej z podziału mandatów', exhaustive, by seat source,
-- not by venue. '2 mandaty dla każdej szkoły ponadpodstawowej działającej na terenie
-- Miasta Świętochłowice.' and '2 mandaty dla uczniów, którzy są mieszkańcami
-- Miasta Świętochłowice i uczą się w szkołach średnich poza Miastem Świętochłowice.'
def distribution (units : List Poll) (localSeats outside total : Nat) : Prop :=
  Reach (fun _ k => k = 2) units localSeats ∧ outside = 2 ∧ total = localSeats + outside
-- Positive ordinary ballot before imposing the separately stated total.
def venues := [host, host, localPoll, localPoll, localPoll, localPoll]
theorem voting : venues.all ranked = true ∧ (orderByVote host).take 3 = [0,1,10] ∧
    (orderByVote localPoll).take 2 = [0,1] ∧ (venues.map Poll.guests).sum = 2 := by decide
theorem possible : distribution venues 12 2 14 :=
  ⟨(fixedMass 2 venues 12).mpr rfl,rfl,rfl⟩
-- Also local-only elections, independent of how outside residence zones are delimited.
theorem alone : (List.replicate 7 localPoll).all ranked = true ∧
    Reach (fun _ k => k = 2) (List.replicate 7 localPoll) 14 :=
  ⟨by decide, (fixedMass 2 _ _).mpr rfl⟩
-- Any poll, districts or grouped units, arbitrary choices of all allotments and occupants.
theorem incompatible (u : List Poll) (s o n : Nat) (d : distribution u s o n)
    (h : statutory n) : False := by
  obtain ⟨a,b,c⟩ := d
  have mass := (fixedMass 2 u s).mp a
  unfold statutory at h
  omega
theorem instanceConflict (s o n : Nat) : distribution venues s o n → statutory n → False :=
  incompatible venues s o n
#print axioms voting
#print axioms possible
#print axioms alone
#print axioms incompatible
#print axioms instanceConflict

/-- Exact, any schools: the allotments give 2 · (number of schools) + 2 seats and nothing else, so the total is always
even and never 13. The planted fault is the figure 14 (`possible`, six schools). -/
theorem total_iff (u : List Poll) (n : Nat) : (∃ s o, distribution u s o n) ↔ n = 2 * u.length + 2 := by
  constructor
  · rintro ⟨s, o, a, b, c⟩
    have mass := (fixedMass 2 u s).mp a
    omega
  · rintro rfl
    exact ⟨u.length * 2, 2, (fixedMass 2 u _).mpr rfl, rfl, by omega⟩
#print axioms total_iff
