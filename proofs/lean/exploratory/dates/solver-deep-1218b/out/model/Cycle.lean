-- proof-id: pf-1923d2b26dc0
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
