-- proof-id: pf-1b4d5f549cab
import Persons
namespace Land
open State
-- S §6(1) “in mindestens zwei Wahlkreisen ein Direktmandat errungen”.
def twice (p : Poll) (a : Party) := ∃ i j : Fin (districts S),
  i ≠ j ∧ winner p i a ∧ winner p j a
/-- Every poll of this kind, regular or not, and whichever side leads. -/
theorem single_any (p : Poll) (a : Party) : ¬twice p a := by
  rintro ⟨i,j,ne,u,v⟩
  have hi : i.val < 60 := i.isLt
  have hj : j.val < 60 := j.isLt
  apply ne; apply Fin.ext
  rcases u with ⟨u,x⟩ | ⟨u,x⟩ <;> rcases v with ⟨v,y⟩ | ⟨v,y⟩
  · have := congrArg Fin.val (u.symm.trans v); simp only [first] at this; omega
  · omega
  · omega
  · have := congrArg Fin.val (u.symm.trans v); simp only [other, first] at this; omega
theorem single {p} (_h : regular S p = true) (a : Party) : ¬twice p a := single_any p a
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
/-- Exact, every poll: a party may take part iff nobody votes at all. -/
theorem participates_iff (s : State) (p : Poll) (a : Party) : participates s p a ↔ perList p = 0 := by
  constructor
  · rintro (share | ⟨_,two⟩)
    · unfold valid votes at share
      have d : 0 < districts s := by cases s <;> decide
      apply Classical.byContradiction; intro n
      have := Nat.mul_pos d (Nat.pos_of_ne_zero n)
      omega
    · exact (single_any p a two).elim
  · intro z; left; simp [valid, z]
/-- One vote per list is enough for the refusal. -/
theorem conflict_any {s p} (h : 0 < perList p) (deduct : Nat) (awards : List Party) :
    ¬assignment s p deduct awards := by
  rintro ⟨bound, exactCount, allowed⟩
  have pos : 0 < districts s * perList p := Nat.mul_pos (by cases s <;> decide) h
  apply WllLemmas.NoRecipient.impossible (votes s p) (valid s p) 100 5
    (districts s * perList p) (fun _ => Nat.le_refl _) _ awards
  · have more : districts s < total s := by cases s <;> decide
    omega
  · intro a mem
    rcases allowed a mem with pass | ⟨sn,win⟩
    · exact pass
    · exact (single_any p a win).elim
  · unfold valid; omega
theorem votes_cast {s p} (h : regular s p = true) : 0 < perList p := by
  simp [regular] at h; unfold perList; omega
theorem conflict {s p} (h : regular s p = true) (deduct : Nat) (awards : List Party) :
    ¬assignment s p deduct awards := conflict_any (votes_cast h) deduct awards
/-- Exact, every poll, regular or not: a first-stage assignment exists iff some party may take part. The right side is
the control: one party at the threshold is enough. -/
theorem assignment_iff (s : State) (p : Poll) :
    (∃ deduct awards, assignment s p deduct awards) ↔ ∃ a, participates s p a := by
  constructor
  · rintro ⟨k, xs, bound, len, all⟩
    cases xs with
    | nil => cases s <;> simp only [total, districts, List.length_nil] at bound len <;> omega
    | cons a _ => exact ⟨a, all a List.mem_cons_self⟩
  · rintro ⟨a, h⟩
    exact ⟨0, List.replicate (total s) a, Nat.zero_le _, by simp, fun b hb => List.eq_of_mem_replicate hb ▸ h⟩
#print axioms assignment_iff
-- Neither the N §33(5) increase nor S §6(4) “mehr als die Hälfte”
-- supplies an initial recipient. This also gives the exact nonparticipant deduction:
-- every district has its winner by contested; none is participating.
theorem noneEligible {s p} (h : regular s p = true) (a : Party) : ¬participates s p a :=
  fun k => Nat.ne_of_gt (votes_cast h) ((participates_iff s p a).1 k)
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
