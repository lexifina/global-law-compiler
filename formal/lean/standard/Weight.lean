import Rank
namespace Support

structure Threshold (n : Nat) where
  base : Nat
  amt : Fin n → Nat
  min : Nat
variable {n : Nat}

namespace Threshold
def tally (w : Threshold n) (x : Mask n) : List (Fin n) → Nat
  | [] => w.base
  | i :: js => (if x i then w.amt i else 0) + tally w x js

def apply (w : Threshold n) (x : Mask n) := decide (w.min ≤ w.tally x (List.finRange n))

theorem increase (w : Threshold n) {x y} (h : Moves true x y) (s : List (Fin n)) :
    w.tally x s ≤ w.tally y s := by
  induction s with
  | nil => exact Nat.le_refl _
  | cons i s ih =>
    simp only [tally]
    apply Nat.add_le_add _ ih
    cases e : x i
    · exact Nat.zero_le _
    · simp [h i e]

def system (f : Fin n → Threshold n) : Positive n where
  op x i := (f i).apply x
  mono := by
    intro x y h i hi
    exact decide_eq_true (Nat.le_trans (of_decide_eq_true hi) ((f i).increase h _))
end Threshold

structure Holding (n : Nat) where
  fixed : Nat
  weight : Fin n → Nat
  outside : Nat

namespace Holding
def gross (w : Holding n) := w.fixed + w.outside + ((List.finRange n).map w.weight).sum
def row (w : Holding n) : Threshold n := ⟨w.fixed,w.weight,w.gross / 2 + 1⟩

theorem strict (w : Holding n) (x : Mask n) :
    w.row.apply x = true ↔ 2 * w.row.tally x (List.finRange n) > w.gross := by
  rw [Threshold.apply, decide_eq_true_eq]
  change (w.gross / 2 + 1 ≤ _) ↔ _
  omega
end Holding
end Support
