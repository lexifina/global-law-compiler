import Wheel
open Wheel

-- Arithmetic acceptance cannot ignore any of the three conditions.
example : ∃ b s : Nat, ∃ xs : List Nat, b ≤ xs.sum ∧ xs.sum ≤ s*b ∧
    ¬ ∃ cs, Fits b s xs cs := by
  refine ⟨3,2,[4,1],by decide,by decide,?_⟩
  rw [exactFit]; intro h; have := h.1 4 (by simp); contradiction
example : ∃ b s : Nat, ∃ xs : List Nat, (∀ x ∈ xs, x ≤ b) ∧ xs.sum ≤ s*b ∧
    ¬ ∃ cs, Fits b s xs cs := by
  refine ⟨3,2,[1,1],?_,by decide,?_⟩
  · simp
  rw [exactFit]; intro h; have := h.2.1; simp at this
example : ∃ b s : Nat, ∃ xs : List Nat, (∀ x ∈ xs, x ≤ b) ∧ b ≤ xs.sum ∧
    ¬ ∃ cs, Fits b s xs cs := by
  refine ⟨3,2,[3,3,1],?_,by decide,?_⟩
  · simp
  rw [exactFit]; intro h; have := h.2.2; simp at this

-- Adequate margins do not imply every candidate assignment realizes them.
example : Enough 3 2 [2,2,1] := by simp [Enough]
example : Fits 3 2 [2,2,1] (deal 3 0 [2,2,1]) := construct (by simp [Enough])

-- Reset cursor at every column. Ballot two (zero based) empty.
example : ¬ Fits 3 2 [2,2,1] ([2,2,1].map (arc 3 0)) := by
  intro h; have := (h.2.2 2 (by decide)).1; simp [arc, List.range'_succ] at this
-- Repeated column mark, otherwise right loads.
example : ¬ Fits 3 2 [2,2,1] [[0,0],[1,2],[1]] := by
  intro h; have := (h.2.1 [0,0] (by simp)).1; simp at this
-- Bad index even though each required row individually has legal load.
example : ¬ Fits 3 2 [2,2,1] [[0,1],[1,2],[3]] := by
  intro h; have := (h.2.1 [3] (by simp)).2 3 (by simp); contradiction
-- Load exceeds s without other violations.
example : ¬ Fits 3 2 [2,2,1] [[0,1],[0,2],[0]] := by
  intro h; have := (h.2.2 0 (by decide)).2; simp at this
-- Wrong tally, balanced rows.
example : ¬ Fits 3 2 [2,2,1] [[0,1],[1],[2]] := by
  intro h; have := h.1; simp at this
