import Std
namespace WllLemmas.LocalShare
/-- A compulsory local slot cannot be awarded when the whole pool of local
organisations jointly falls short of the global threshold, even if they could
pool votes. Used by lns-fo0530l05-190550. -/
theorem obstruction {P : Type} (stands : P → Prop) (votes : P → Nat)
    (base scale need total : Nat) (small : scale * base < need * total)
    (bound : ∀ p, stands p → votes p ≤ base)
    (awarded : P → Prop) (fill : ∃ p, awarded p)
    (here : ∀ p, awarded p → stands p)
    (gate : ∀ p, awarded p → need * total ≤ scale * votes p) : False := by
  obtain ⟨p,h⟩ := fill
  exact Nat.not_le_of_lt small (Nat.le_trans (gate p h)
    (Nat.mul_le_mul_left scale (bound p (here p h))))
end WllLemmas.LocalShare
