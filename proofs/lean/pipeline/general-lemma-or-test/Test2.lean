-- proof-id: pf-21ee6c44b8ad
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
example (d : Nat) : large (d+1) = large d + (if d % 200000 = 0 then 2 else 0) := jumps d
def invertParity (n : Nat) := if n % 2 = 1 then n+1 else n
example : invertParity (25+(1+99999)/100000) = 26 := by decide
-- ignore first 100000 already included
example : large 200001 = 29 ∧ large 100001 = 27 := by decide
example : large 0 = 25 := by decide
example : large 1 = 27 := by decide
example : large 99999 = 27 := by decide
example : large 100000 = 27 := by decide
example : large 100001 = 27 := by decide
example : large 199999 = 27 := by decide
example : large 200000 = 27 := by decide
example : large 200001 = 29 := by decide
