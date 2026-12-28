-- proof-id: pf-1923d2b26dc0
/-! Germany, simplified works council election in two meetings. BetrVG section 14a(1): the council is elected at a second meeting
"eine Woche nach" the first (`voteDate`). Wahlordnung section 31(1): the notice of election is issued at the first meeting (`noticeDate`);
section 30(2): objections to the voter list "nur vor Ablauf von drei Tagen seit Erlass des Wahlausschreibens" (`deadline`), with
BGB sections 187, 188 and 193 through Wahlordnung section 41; section 4(2), applied by section 30(2): the decision on an objection must reach the
employee "spätestens am Tage vor dem Beginn der Stimmabgabe" (`complies`).
Proved: with a first meeting on Wednesday 20 December 2028 or Monday 22 December 2031, the last day for objections is the day of the vote, so an objection filed then cannot be decided in time.
Assumed: 25 and 26 December are the only public holidays in the days counted, and no longer period is given for written votes. -/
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
-- F1
private def closures (weekdayOfFirst : Nat) : List Nat :=
  (List.range 32).filter fun d => d == 25 || d == 26 || (weekdayOfFirst + d - 1) % 7 >= 5
-- December begins Friday (4) in 2028 and Monday (0) in 2031.
-- glc-prov: sha256:3e9b95a545598a40208857590c10aa9e69d9241c1ea089d0da1ec42d84382d14
theorem two_calendars :
    deadline 20 (closures 4) = some 27 ∧
    deadline 22 (closures 0) = some 29 ∧
    (∀ d : Nat, ¬ complies 20 27 d) ∧ (∀ d : Nat, ¬ complies 22 29 d) := by
  refine ⟨by decide, by decide, ?_, ?_⟩
  all_goals
    intro d h
    exact (Nat.not_lt_of_ge h.1) h.2
#print axioms two_calendars
/-- Exact: an objection can still be decided and served in time iff it is filed before the day of the vote. -/
theorem served_iff (assembly filed : Nat) :
    (∃ served, complies assembly filed served) ↔ filed < voteDate assembly :=
  ⟨fun ⟨_, h⟩ => Nat.lt_of_le_of_lt h.1 h.2, fun h => ⟨filed, Nat.le_refl _, h⟩⟩
/-- Control: with the same weekend and no public holidays the last day for objections is before the vote. -/
theorem weekend_control : deadline 20 [23, 24, 30, 31] = some 25 ∧ ∃ d, complies 20 25 d :=
  ⟨by decide, (served_iff 20 25).mpr (by decide)⟩
#print axioms served_iff
#print axioms weekend_control
/-- Exact: over all December calendars (`w` is the weekday of 1 December, Monday = 0) and all first meetings held on a
working day from 1 to 24 December, the last day for objections reaches the day of the vote only in the two calendars above. -/
theorem calendars_iff : ∀ w ∈ List.range 7, ∀ d ∈ List.range 25, 1 ≤ d → (closures w).contains d = false →
    (((deadline d (closures w)).any fun f => decide (voteDate d ≤ f)) = true ↔ (w = 4 ∧ d = 20) ∨ (w = 0 ∧ d = 22)) := by
  decide +kernel
#print axioms calendars_iff
