-- proof-id: pf-4b2711621f98
-- Count rows, not distinct labels. Half-open; none means no ceiling.
structure Band where
  lo : Nat
  stop : Option Nat

def covers (b : Band) (x : Nat) : Bool :=
  decide (b.lo ≤ x) && match b.stop with
  | none => true
  | some y => decide (x < y)

def count (t : List Band) (x : Nat) := (t.filter (fun b => covers b x)).length

def cuts : List Band → List Nat
  | [] => []
  | b :: t => b.lo :: (b.stop.toList ++ cuts t)

def check (t : List Band) : Bool :=
  (0 :: cuts t).all fun x => count t x == 1

theorem steady (t : List Band) (x : Nat) (h : x+1 ∉ cuts t) :
    count t (x+1) = count t x := by
  induction t with
  | nil => rfl
  | cons b t ih =>
    simp only [cuts, List.mem_cons, List.mem_append, not_or] at h
    have eq : covers b (x+1) = covers b x := by
      obtain ⟨l,s⟩ := b
      have left : (l ≤ x+1) ↔ (l ≤ x) := by simp at h; omega
      cases s <;> simp [covers, left] at h ⊢
      congr 1
      simp only [decide_eq_decide]
      omega
    specialize ih h.2.2
    unfold count at *
    simp only [List.filter_cons, eq]
    split <;> simp [ih]

theorem exactCover (t : List Band) : check t = true ↔ ∀ x, count t x = 1 := by
  simp only [check, List.all_eq_true, beq_iff_eq]
  constructor
  · intro h x
    induction x with
    | zero => exact h 0 (by simp)
    | succ x ih =>
      by_cases m : x+1 ∈ cuts t
      · exact h (x+1) (by simp [m])
      · exact (steady t x m).trans ih
  · exact fun h x _ => h x

-- BR art. 29-A. Shift population origin by 1 (x = residents - 1).
-- 'entre' read inclusively except parameter k: first population of II.
def br (k last : Nat) : List Band :=
  [⟨0,some 100000⟩, ⟨k-1,some 300000⟩, ⟨300000,some 500000⟩,
   ⟨500000,some 3000000⟩, ⟨3000000,some 8000000⟩, ⟨last-1,none⟩]

theorem brHole : ∀ k, count (br k 8000002) 8000000 = 0 := by
  intro k
  simp [count, br, covers]

/-- Exact, with class II starting at 100,001: every population is in one class except 8,000,001 residents, which is in none. -/
theorem brExact : ∀ x, count (br 100001 8000002) x = if x = 8000000 then 0 else 1 := by
  intro x
  simp only [count, br, covers, List.filter_cons, List.filter_nil, Bool.and_eq_true, Bool.and_true, decide_eq_true_eq]
  repeat' split
  all_goals first | rfl | (simp only [List.length_cons, List.length_nil]; omega)
/-- Exact, with class II starting at 100,000: that number of residents is in two classes as well. -/
theorem brExact' : ∀ x, count (br 100000 8000002) x = if x = 99999 then 2 else if x = 8000000 then 0 else 1 := by
  intro x
  simp only [count, br, covers, List.filter_cons, List.filter_nil, Bool.and_eq_true, Bool.and_true, decide_eq_true_eq]
  repeat' split
  all_goals first | rfl | (simp only [List.length_cons, List.length_nil]; omega)

theorem brFails (k : Nat) : check (br k 8000002) ≠ true := by
  intro ok
  have bad := (exactCover _).mp ok 8000000
  rw [brHole] at bad
  contradiction

example : count (br 100000 8000002) 99999 = 2 := by decide
example : count (br 100001 8000002) 49999 = 1 := by decide
example : check (br 100001 8000002) = false := by decide
example : check (br 100000 8000002) = false := by decide
theorem brRepair : ∀ x, count (br 100001 8000001) x = 1 := (exactCover _).mp (by decide)
-- Twin: widen V by one, moving its start back into IV.
example : check ((br 100001 8000002).set 4 ⟨2999999,some 8000000⟩) = false := by decide
example : count ((br 100001 8000002).set 4 ⟨2999999,some 8000000⟩) 2999999 = 2 := by decide
#print axioms exactCover
#print axioms brFails
#print axioms brRepair
