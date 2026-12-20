import InverseProof
open Transition Transition.Image
-- The original closed conjunctions, one per distinct statement. No new theorem IDs.
example : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  obtain ⟨h,e⟩ := (recover_iff [.openList,.closeRule true,.openList,.merge,.closeRule true] (.guard true (.more (.guard true .empty) .empty)) false).mp rfl
  exact ⟨h.symm,e⟩
example : code (.guard true .empty) [] = [.openList,.closeRule true] ∧ applyRule (.guard true .empty) = true := by
  obtain ⟨h,e⟩ := (recover_iff [.openList,.closeRule true] (.guard true .empty) true).mp rfl
  exact ⟨h.symm,e⟩
example : code (.guard true (.more (.guard false .empty) .empty)) [] = [.openList,.closeRule false,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard false .empty) .empty)) = true := by
  obtain ⟨h,e⟩ := (recover_iff [.openList,.closeRule false,.openList,.merge,.closeRule true] (.guard true (.more (.guard false .empty) .empty)) true).mp rfl
  exact ⟨h.symm,e⟩
