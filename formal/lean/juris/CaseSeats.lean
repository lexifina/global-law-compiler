-- One added seat per full or partial block, then one if even.
-- d = population beyond the end of the last fixed row.
def adjust (n : Nat) := if n % 2 = 0 then n+1 else n

theorem paired (base k d : Nat) (odd : base % 2 = 1) :
    adjust (base + (d + 99999)/100000) = base + 2*k ↔
    (k = 0 ∧ d = 0) ∨ (2*k*100000 - 200000 < d ∧ d ≤ 2*k*100000) := by
  unfold adjust
  split <;> omega

theorem rounded (base d : Nat) (odd : base % 2 = 1) :
    adjust (base + (d + 99999)/100000) = base + 2*((d+199999)/200000) := by
  unfold adjust
  split <;> omega

def large (d : Nat) := adjust (25 + (d + 99999)/100000)
theorem largeES (d : Nat) : large d = 25 + 2*((d+199999)/200000) := rounded 25 d (by decide)

theorem jumps (d : Nat) : large (d+1) = large d + (if d % 200000 = 0 then 2 else 0) := by
  rw [largeES,largeES]; split <;> omega
example : large 1 = 27 ∧ large 100001 = 27 ∧ large 200001 = 29 := by decide
example : ¬ ((25 + (1+99999)/100000) % 2 = 1) := by decide
#print axioms paired
#print axioms jumps


-- L2 excess 1 resident above last row, Spain art.179(1).
example := paired 25 1 1 (by decide)
example := rounded 25 1 (by decide)

