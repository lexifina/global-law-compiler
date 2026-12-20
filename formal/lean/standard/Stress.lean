import Spread
open Roster Roster.Row Trade

-- A singleton can be counted twice only in the absence of the frequency guard.
def forged : Table := [⟨1,true,true,false,false⟩]
example : accept forged p ∧ accept forged q ∧ ¬accept forged r ∧ ¬accept forged t ∧
    ¬test forged ∧ score [1] p forged + score [1] q forged ≠
    score [1] r forged + score [1] t forged := by decide

-- Zero shares: syntactic balance does not ensure domain membership.
example : equalUse ⟨0,true,false,false,true⟩ ∧ ¬valid ⟨0,true,false,false,true⟩ := by decide
example : ¬ test [] := by decide
-- Signed weights, distinct even on two equal rows. No hidden length requirement.
def vv : Table := [⟨4,true,false,true,false⟩, ⟨4,true,false,true,false⟩]
example : score [-9,7] p vv = -2 ∧ score [-9] p vv = -9 ∧ score [-9,7,4] p vv = -2 := by decide

-- Exact inclusive boundaries separately; moving one represented share reverses one test only.
def ways (k : Nat) : Table := [⟨k,true,false,true,false⟩,⟨1,true,false,true,false⟩,
    ⟨1,true,false,true,false⟩,⟨18-k,false,false,false,false⟩]
example : 100 * total ((ways 9).filter p) = 55*total (ways 9) ∧ accept (ways 9) p ∧
    ¬ accept (ways 8) p ∧ 3 * voice ((ways 8).filter p) > 2*voice (ways 8) := by decide
def tied : Table := [⟨1,true,false,true,false⟩, ⟨1,true,false,true,false⟩, ⟨1,false,false,false,false⟩]
example : 3*voice (tied.filter p) = 2*voice tied ∧ accept tied p ∧
    100 * total (tied.filter p) > 55*total tied := by decide

-- Liveness and occupancy are essential to representation by positive entries.
example : ¬ ∃ a : Cell, a.n = 0 ∧ a.s = 1 := by
  rintro ⟨a,h,k⟩; have := a.live h; omega
example : ¬ ∃ a : Cell, a.n = 2 ∧ a.s = 1 := by
  rintro ⟨a,h,k⟩; have := a.represented; omega

-- Explicit sharpness for actual expanded populations.
theorem enough : (∃ xs : Table, test xs ∧ xs.length = 8 ∧ total xs = 564) ∧
     (∃ xs : Table, test xs ∧ total xs = 15) := by
  constructor
  · exact ⟨_, (complete _ _ _ _ _ _).mpr sizeReach, rfl, rfl⟩
  · exact ⟨_, (complete _ _ _ _ _ _).mpr stockReach, rfl⟩
#print axioms enough
