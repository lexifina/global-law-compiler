import Flow
open Runoff

example : let p : Plans := ⟨1,0,0,0,0,0,0,0,0,0,0,0⟩; p.prior = ⟨1,0,0,0,0,0⟩ ∧ p.later = ⟨1,0,0,0,0,0⟩ := by
  dsimp only; constructor; · rfl
  rfl
example : let p : Plans := ⟨0,1,0,0,0,0,0,0,0,0,0,0⟩; p.prior = ⟨0,1,0,0,0,0⟩ ∧ p.later = ⟨0,1,0,0,0,0⟩ := by
  dsimp only; constructor; · rfl
  rfl
example : let p : Plans := ⟨0,0,1,0,0,0,0,0,0,0,0,0⟩; p.prior = ⟨0,0,1,0,0,0⟩ ∧ p.later = ⟨1,0,0,0,0,0⟩ := by
  dsimp only; constructor; · rfl
  rfl
example : let p : Plans := ⟨0,0,0,1,0,0,0,0,0,0,0,0⟩; p.prior = ⟨0,0,1,0,0,0⟩ ∧ p.later = ⟨0,0,1,0,0,0⟩ := by
  dsimp only; constructor; · rfl
  rfl
example : let p : Plans := ⟨0,0,0,0,1,0,0,0,0,0,0,0⟩; p.prior = ⟨0,0,0,1,0,0⟩ ∧ p.later = ⟨1,0,0,0,0,0⟩ := by
  dsimp only; constructor; · rfl
  rfl
example : let p : Plans := ⟨0,0,0,0,0,1,0,0,0,0,0,0⟩; p.prior = ⟨0,0,0,1,0,0⟩ ∧ p.later = ⟨0,0,1,0,0,0⟩ := by
  dsimp only; constructor; · rfl
  rfl
example : let p : Plans := ⟨0,0,0,0,0,0,1,0,0,0,0,0⟩; p.prior = ⟨0,0,0,1,0,0⟩ ∧ p.later = ⟨0,0,0,1,0,0⟩ := by
  dsimp only; constructor; · rfl
  rfl
example : let p : Plans := ⟨0,0,0,0,0,0,0,1,0,0,0,0⟩; p.prior = ⟨0,0,0,0,1,0⟩ ∧ p.later = ⟨0,1,0,0,0,0⟩ := by
  dsimp only; constructor; · rfl
  rfl
example : let p : Plans := ⟨0,0,0,0,0,0,0,0,1,0,0,0⟩; p.prior = ⟨0,0,0,0,1,0⟩ ∧ p.later = ⟨0,0,0,0,1,0⟩ := by
  dsimp only; constructor; · rfl
  rfl
example : let p : Plans := ⟨0,0,0,0,0,0,0,0,0,1,0,0⟩; p.prior = ⟨0,0,0,0,0,1⟩ ∧ p.later = ⟨0,1,0,0,0,0⟩ := by
  dsimp only; constructor; · rfl
  rfl
example : let p : Plans := ⟨0,0,0,0,0,0,0,0,0,0,1,0⟩; p.prior = ⟨0,0,0,0,0,1⟩ ∧ p.later = ⟨0,0,0,0,1,0⟩ := by
  dsimp only; constructor; · rfl
  rfl
example : let p : Plans := ⟨0,0,0,0,0,0,0,0,0,0,0,1⟩; p.prior = ⟨0,0,0,0,0,1⟩ ∧ p.later = ⟨0,0,0,0,0,1⟩ := by
  dsimp only; constructor; · rfl
  rfl
example : let p : Plans := ⟨0,7,3,0,0,0,5,0,4,0,0,2⟩; p.prior = ⟨0,7,3,5,4,2⟩ ∧ p.later = ⟨3,7,0,5,4,2⟩ ∧ p.switches := by
  dsimp only; constructor; · rfl
  constructor; · rfl
  unfold Plans.switches Profile.strict Profile.second Profile.wins Profile.loses Profile.versusB Profile.versusC
  decide
example : let p : Plans := ⟨7,0,0,4,0,0,2,3,0,0,0,5⟩; p.prior = ⟨7,0,4,2,3,5⟩ ∧ p.later = ⟨7,3,4,2,0,5⟩ ∧ p.switches := by
  dsimp only; constructor; · rfl
  constructor; · rfl
  unfold Plans.switches Profile.strict Profile.second Profile.wins Profile.loses Profile.versusB Profile.versusC
  decide
example : let p : Plans := ⟨7,0,0,4,0,0,2,3,0,0,0,5⟩; p.prior = ⟨7,0,4,2,3,5⟩ ∧ p.later = ⟨7,3,4,2,0,5⟩ ∧ p.switches := by
  dsimp only; constructor; · rfl
  constructor; · rfl
  unfold Plans.switches Profile.strict Profile.second Profile.wins Profile.loses Profile.versusB Profile.versusC
  decide
example : let p : Plans := ⟨4,0,1,2,0,0,0,0,3,0,0,3⟩; p.prior = ⟨4,0,3,0,3,3⟩ ∧ p.later = ⟨5,0,2,0,3,3⟩ ∧ ¬p.switches := by
  dsimp only; constructor; · rfl
  constructor; · rfl
  unfold Plans.switches Profile.strict Profile.second Profile.wins Profile.loses Profile.versusB Profile.versusC
  decide
example : let p : Plans := ⟨0,6,0,5,0,0,0,2,0,0,0,4⟩; p.prior = ⟨0,6,5,0,2,4⟩ ∧ p.later = ⟨0,8,5,0,0,4⟩ ∧ ¬p.switches := by
  dsimp only; constructor; · rfl
  constructor; · rfl
  unfold Plans.switches Profile.strict Profile.second Profile.wins Profile.loses Profile.versusB Profile.versusC
  decide
-- cases 17
