-- proof-id: pf-1b4d5f549cab
import Persons
namespace Land
open State
-- S §6(1) “in mindestens zwei Wahlkreisen ein Direktmandat errungen”.
def twice (p : Poll) (a : Party) := ∃ i j : Fin (districts S),
  i ≠ j ∧ winner p i a ∧ winner p j a
theorem single {p} (h : regular S p = true) (a : Party) : ¬twice p a := by
  rintro ⟨i,j,ne,u,v⟩
  have eq := ((plurality h _ _).mp u).symm.trans ((plurality h _ _).mp v)
  have hi : i.val < 60 := i.isLt
  have hj : j.val < 60 := j.isLt
  apply ne; apply Fin.ext
  simpa [first,Nat.mod_eq_of_lt hi,Nat.mod_eq_of_lt hj] using congrArg Fin.val eq
-- The one-seat alternative really would admit every party, not just an abstract possibility.
theorem oneEach (a : Party) : ∃ i : Fin (districts S), winner election i a := by
  refine ⟨a, (plurality (base S) _ _).mpr ?_⟩
  apply Fin.ext
  exact (Nat.mod_eq_of_lt a.isLt).symm
-- N §33(2) “weniger als 5 vom Hundert” ... “unberücksichtigt”; S §6(1)
-- “mindestens fünf Prozent” ... “oder”. Inclusive, prior to any adjustments.
def participates (s : State) (p : Poll) (a : Party) :=
  5 * valid s p ≤ 100 * votes s p a ∨ (s = S ∧ twice p a)
-- N §14 “181 Sitzen”, S §1 “120 Abgeordneten”. N §33(3) / S §6(2)
-- “abgezogen”: relax to ANY deduction up to one per constituency.
def total : State → Nat | N => 181 | S => 120
-- N §33(4) “insgesamt so viele Sitze wie nach der Ausgangszahl”; S §6(3)
-- “bis so viele Höchstzahlen ermittelt sind, wie Sitze zu vergeben sind”.
-- Necessary first-stage conditions ONLY. Allow every divisor, every ordering and
-- tie resolution, even arbitrary repetitions. Not eventual occupancy (§33(6)/§6(5)).
def assignment (s : State) (p : Poll) (deduct : Nat) (awards : List Party) :=
  deduct ≤ districts s ∧ awards.length = total s - deduct ∧
  ∀ a ∈ awards, participates s p a
-- No arbitrary ballot block sizes satisfying the domain permit even this relaxation.
theorem conflict {s p} (h : regular s p = true) (deduct : Nat) (awards : List Party) :
    ¬assignment s p deduct awards := by
  rintro ⟨bound, exactCount, allowed⟩
  have pos := positive h
  apply WllLemmas.NoRecipient.impossible (votes s p) (valid s p) 100 5
    (districts s * perList p) (fun _ => Nat.le_refl _) _ awards
  · have more : districts s < total s := by cases s <;> decide
    omega
  · intro a mem
    rcases allowed a mem with pass | ⟨sn,win⟩
    · exact pass
    · subst s; exact (single h a win).elim
  · unfold valid; omega
-- Neither the N §33(5) increase nor S §6(4) “mehr als die Hälfte”
-- supplies an initial recipient. This also gives the exact nonparticipant deduction:
-- every district has its winner by contested; none is participating.
theorem noneEligible {s p} (h : regular s p = true) (a : Party) : ¬participates s p a := by
  rintro (share | ⟨ss,two⟩)
  · have hp := positive h
    unfold valid votes at share; omega
  · subst s; exact single h a two
theorem allDeducted (s) (d : Fin (districts s)) :
    ∃ a, winner election d a ∧ ¬participates s election a :=
  ⟨_, (contested s d).2.1, noneEligible (base s) _⟩
-- Even the maximal deduction leaves 53 or 60. Instantiate independently of the general proof.
theorem north : regular N election = true ∧ total N - districts N = 53 ∧
    ∀ k xs, ¬assignment N election k xs := ⟨base N, rfl, conflict (base N)⟩
theorem saxony : regular S election = true ∧ total S - districts S = 60 ∧
    ∀ k xs, ¬assignment S election k xs := ⟨base S, rfl, conflict (base S)⟩
end Land
#print axioms Land.oneEach
#print axioms Land.single
#print axioms Land.noneEligible
#print axioms Land.allDeducted
#print axioms Land.conflict
#print axioms Land.north
#print axioms Land.saxony
