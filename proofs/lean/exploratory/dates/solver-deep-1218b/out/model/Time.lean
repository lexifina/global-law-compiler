-- proof-id: pf-9953a5cc62a3
/-! Germany, simplified works council election in two meetings. BetrVG section 14a(1): the council is elected at a second meeting
"eine Woche nach" the first (`voteDate`). Wahlordnung section 31(1): the notice of election is issued at the first meeting (`noticeDate`);
section 30(2): objections to the voter list "nur vor Ablauf von drei Tagen seit Erlass des Wahlausschreibens" (`deadline`), with
BGB sections 187, 188 and 193 through Wahlordnung section 41; section 4(2), applied by section 30(2): the decision on an objection must reach the
employee "spätestens am Tage vor dem Beginn der Stimmabgabe" (`complies`).
Proved: with a first meeting on a Wednesday 20 December the last day for objections is the day of the vote, so an objection filed then cannot be decided in time. `Cycle.lean` derives the closed days from the calendar.
Assumed: 25 and 26 December are the only public holidays in the days counted, and no longer period is given for written votes. -/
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
/-- Exact: an objection can still be decided and served in time iff it is filed before the day of the vote. -/
theorem served_in_time_iff (assembly filed : Nat) :
    (∃ served, complies assembly filed served) ↔ filed < voteDate assembly :=
  ⟨fun ⟨_, h⟩ => Nat.lt_of_le_of_lt h.1 h.2, fun h => ⟨filed, Nat.le_refl _, h⟩⟩
/-- Control: with the same weekend and no public holidays the last day for objections is before the vote. -/
theorem no_holiday_control : deadline 20 [23, 24, 30, 31] = some 25 ∧ ∃ d, complies 20 25 d :=
  ⟨by decide, (served_in_time_iff 20 25).mpr (by decide)⟩
#print axioms served_in_time_iff
#print axioms no_holiday_control
