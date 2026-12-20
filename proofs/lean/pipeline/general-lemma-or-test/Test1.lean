-- proof-id: pf-3dd0c91e87cb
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

example (t : List Band) : check t = true ↔ ∀ x, count t x = 1 := exactCover t
def tooFar (b : Band) (x : Nat) := decide (b.lo ≤ x) && match b.stop with
  | none => true
  | some y => decide (x ≤ y)
example : ((br 100000 8000002).filter (fun b => tooFar b 8000000)).length = 1 := by decide
-- drop the VI lower limit
def early := (br 100000 8000002).set 5 ⟨0,none⟩
example : count early 49999 = 2 := by decide
example : count (br 100000 8000002) 0 = 1 := by decide
example : count (br 100000 8000002) 99998 = 1 := by decide
example : count (br 100000 8000002) 99999 = 2 := by decide
example : count (br 100000 8000002) 100000 = 1 := by decide
example : count (br 100000 8000002) 299998 = 1 := by decide
example : count (br 100000 8000002) 299999 = 1 := by decide
example : count (br 100000 8000002) 300000 = 1 := by decide
example : count (br 100000 8000002) 499998 = 1 := by decide
example : count (br 100000 8000002) 499999 = 1 := by decide
example : count (br 100000 8000002) 500000 = 1 := by decide
example : count (br 100000 8000002) 2999998 = 1 := by decide
example : count (br 100000 8000002) 2999999 = 1 := by decide
example : count (br 100000 8000002) 3000000 = 1 := by decide
example : count (br 100000 8000002) 7999998 = 1 := by decide
example : count (br 100000 8000002) 7999999 = 1 := by decide
example : count (br 100000 8000002) 8000000 = 0 := by decide
example : count (br 100000 8000002) 8000001 = 1 := by decide
