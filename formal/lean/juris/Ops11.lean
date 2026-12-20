def check : Nat → Nat → Nat → Bool
  | 0, a, b => decide (a ≠ b)
  | 1, a, b => decide (a = b)
  | 2, a, b => decide (a < 1 ∨ b < a)
  | _, a, b => decide (a < b)
