-- proof-id: pf-9953a5cc62a3
-- December, Wednesday 20, direct two-meeting election. Days in month.
-- B14a
private def voteDate (assembly : Nat) := assembly + 7
-- W31
private def noticeDate (assembly : Nat) := assembly
-- W30
private def daysAllowed : Nat := 3
-- G187
private def initial (notice : Nat) := notice + 1
-- G188
private def finish (start length : Nat) := start + length - 1
-- G193
private def nextWork (d : Nat) (closed : List Nat) : Option Nat :=
  (List.range 8).map (fun i => d+i) |>.find? (fun i => !(closed.contains i))
-- W41
private def deadline (assembly : Nat) (closed : List Nat) :=
  nextWork (finish (initial (noticeDate assembly)) daysAllowed) closed
-- W4
private def complies (assembly filed served : Nat) : Prop :=
  filed ≤ served ∧ served < voteDate assembly
-- glc-prov: sha256:07171e1ba403949ab4fa0c45d5c7afb09119bda1c5bae2a2d52e0e7009dd02f2
theorem holiday_collision :
    deadline 20 [23,24,25,26] = some 27 ∧
    voteDate 20 = 27 ∧ (∀ d : Nat, ¬ complies 20 27 d) := by
  refine ⟨by decide, rfl, ?_⟩
  intro d h
  exact (Nat.not_lt_of_ge h.1) h.2
#print axioms holiday_collision
