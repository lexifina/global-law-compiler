import Wheel
import Lift

namespace Boundary

def tallies (low : Nat) (high ys : List Nat) := high ++ low :: ys

theorem pack {s k v b low : Nat} {high ys : List Nat} (r : Realized s k v b low high ys) :
    let xs := tallies low high ys
    Wheel.Fits b s xs (Wheel.deal b 0 xs) ∧ (Wheel.deal b 0 xs).flatten.length = v := by
  obtain ⟨full, _, _, _, bound, lo, hi⟩ := r
  have tot := full.2.2.1
  simp [votes] at tot
  have eq : (tallies low high ys).sum = v := by simp [tallies]; omega
  have h : Wheel.Enough b s (tallies low high ys) := by
    refine ⟨?_, by omega, by omega⟩
    intro x hx
    apply bound x
    simp [tallies] at hx
    simp; rcases hx with a|a|a
    · exact .inr (.inl a)
    · exact .inl a
    · exact .inr (.inr a)
  exact ⟨Wheel.construct h, by simp [Wheel.chain, Wheel.arc, eq]⟩

#print axioms pack
end Boundary
