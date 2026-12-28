import Poll
namespace Land
-- N §19 “nur in einem Wahlvorschlag”, S §27 “nur in einer Landesliste”.
-- Identity is district × single party × member number. Up to four list nominees
-- per district, one slot reserved for a direct nominee, none recycled as supporters.
abbrev Member (s : State) := Fin (districts s) × Party × Fin 300
def nominee (s : State) (a : Party) (i : Fin filed.names) : Member s :=
  (⟨i.val / 4, by
    have hi : i.val < 182 := i.isLt
    cases s <;> simp [districts] <;> omega⟩, a, ⟨240 + i.val % 4, by omega⟩)
def localName {s : State} (d : Fin (districts s)) (a : Party) : Member s := (d,a,244)
theorem uniqueNames {s a b i j} (e : nominee s a i = nominee s b j) : a = b ∧ i = j := by
  simp [nominee, Fin.ext_iff] at e
  constructor
  · apply Fin.ext; omega
  · apply Fin.ext; omega
theorem disjoint {s} (d : Fin (districts s)) (a b i) : localName d a ≠ nominee s b i := by
  intro h
  have bad := congrArg (fun m : Member s => m.2.2.val) h
  change 244 = 240 + i.val % 4 at bad
  omega
-- N order §23 “nur einen Kreiswahlvorschlag”; S order §30a “nur einen”.
-- Separate eligible people for local support and statewide support; fixed blocks
-- within each district. First and other party different by Land.separate.
def signsDistrict {s} (m : Member s) (a : Party) := m.2.1 = a ∧ m.2.2.val < filed.localHands ∧
  (a = first m.1 ∨ a = other m.1)
def signsList {s} (m : Member s) (a : Party) := m.2.1 = a ∧ filed.localHands ≤ m.2.2.val ∧
  m.2.2.val < filed.localHands + filed.listPerDistrict
theorem supporters (s) (d : Fin (districts s)) (a : Party) :
    (∀ i : Fin filed.listPerDistrict, signsList (s:=s)
      (d,a,⟨200+i.val,by have : i.val < 40 := i.isLt; omega⟩) a) ∧
    ((a = first d ∨ a = other d) → ∀ i : Fin filed.localHands, signsDistrict (s:=s)
      (d,a,⟨i.val,by have : i.val < 200 := i.isLt; omega⟩) a) := by
  constructor
  · intro i
    exact ⟨rfl, Nat.le_add_right _ _, Nat.add_lt_add_left i.isLt _⟩
  · intro h i; exact ⟨rfl, i.isLt, h⟩
theorem noDouble {s} {m : Member s} {a b} (h : signsDistrict m a) : ¬signsList m b :=
  fun g => (Nat.not_lt_of_ge g.2.1) h.2.1
-- N §26 / S §4: “zwei Stimmen”. No joint ticket constraint. Each member gets just
-- this ordered pair of crosses. Number < 200: 200 members; remaining 100 choose other.
def marks {s} (m : Member s) : Party × Party :=
  (if m.2.2.val < election.left then first m.1 else other m.1, m.2.1)
theorem ballot {s} (m : Member s) : (marks m).2 = m.2.1 ∧
    ((marks m).1 = first m.1 ↔ m.2.2.val < 200) := by
  refine ⟨rfl, ?_⟩
  change (if m.2.2.val < 200 then first m.1 else other m.1) = first m.1 ↔ _
  simp [Ne.symm (separate m.1)]
end Land
#print axioms Land.uniqueNames
#print axioms Land.disjoint
#print axioms Land.supporters
#print axioms Land.noDouble
#print axioms Land.ballot
