-- proof-id: pf-bb74c44ad2ee
import Cases.ZimbabweTermShield
/-! Zimbabwe, Constitution s.328(6), (7), (9) and Act 6 of 2026 ss.5 and 10. The model, with its three open readings, and
the proofs are in `proofs/lean/lib/Cases/ZimbabweTermShield.lean`; this file states the results. -/
open Cases.ZimbabweTermShield
theorem ratchet (sem : Sem) (hrel : sem.personRelative = false)
    (s : St) (hs : s.shield = true) (M : Nat) (hM : s.len < M) (hinc : s.inc = s.len) :
    Reach sem 0 s (step sem (step sem s (.setTerm (M + 1))) (.setTerm M)) ∧
    (step sem (step sem s (.setTerm (M + 1))) (.setTerm M)).inc = M ∧
    s.inc < (step sem (step sem s (.setTerm (M + 1))) (.setTerm M)).inc := by
  first | exact Cases.ZimbabweTermShield.ratchet | (apply Cases.ZimbabweTermShield.ratchet <;> assumption)

theorem no_twoThirds_route (sem : Sem) (hov : sem.overrideEffective = false)
    (hrel : sem.personRelative = true) :
    ∀ {n s t}, Reach sem n s t → n = 0 → s.lock = true → s.shield = true →
      t.lock = true ∧ t.shield = true ∧ t.inc ≤ s.inc ∧ t.rights = s.rights := by
  first | exact Cases.ZimbabweTermShield.no_twoThirds_route | (apply Cases.ZimbabweTermShield.no_twoThirds_route <;> assumption)

theorem no_route_at_all (sem : Sem) (hov : sem.overrideEffective = false)
    (hrel : sem.personRelative = true) (hself : sem.shieldSelf = true) :
    ∀ {n s t}, Reach sem n s t → s.shield = true → t.shield = true ∧ t.inc ≤ s.inc := by
  first | exact Cases.ZimbabweTermShield.no_route_at_all | (apply Cases.ZimbabweTermShield.no_route_at_all <;> assumption)

/-- Otherwise one referendum is enough, and by `no_twoThirds_route` it is also needed. -/
theorem one_referendum_suffices (sem : Sem) (hself : sem.shieldSelf = false)
    (s : St) (y : Nat) :
    Reach sem 1 s (step sem (step sem s .repealShield) (.setTerm y)) ∧
    (step sem (step sem s .repealShield) (.setTerm y)).inc = y := by
  first | exact Cases.ZimbabweTermShield.one_referendum_suffices | (apply Cases.ZimbabweTermShield.one_referendum_suffices <;> assumption)

theorem collapse (sem : Sem) (hov : sem.overrideEffective = true) (s : St) (r y : Nat) :
    let t := step sem (step sem s (.overrideTerm y)) (.overrideRights r)
    Reach sem 0 s t ∧ t.inc = y ∧ t.len = y ∧ t.rights = r ∧ t.lock = s.lock := by
  first | exact Cases.ZimbabweTermShield.collapse | (apply Cases.ZimbabweTermShield.collapse <;> assumption)

/-- Under that reading a referendum never adds a reachable operative state:
    whatever (incumbent term, text term, Chapter 4 content) any sequence reaches,
    two two-thirds Bills reach too. -/
theorem referendum_adds_nothing (sem : Sem) (hov : sem.overrideEffective = true)
    {n s t} (_h : Reach sem n s t) :
    ∃ u, Reach sem 0 s u ∧ u.inc = t.inc ∧ u.len = t.inc ∧ u.rights = t.rights := by
  first | exact Cases.ZimbabweTermShield.referendum_adds_nothing | (apply Cases.ZimbabweTermShield.referendum_adds_nothing <;> assumption)

/-- Under the other reading the Act's own clause cannot pass by two-thirds, and even
    with a referendum it does not reach the incumbent while s.328(7) is operative. -/
theorem override_needs_referendum_and_still_fails (sem : Sem)
    (hov : sem.overrideEffective = false) (hrel : sem.personRelative = true)
    (s : St) (hl : s.lock = true) (hs : s.shield = true) (y : Nat) :
    ¬ okTwoThirds sem s (.overrideTerm y) ∧ (step sem s (.overrideTerm y)).inc ≤ s.inc := by
  first | exact Cases.ZimbabweTermShield.override_needs_referendum_and_still_fails | (apply Cases.ZimbabweTermShield.override_needs_referendum_and_still_fails <;> assumption)

/-- From 2023: raise the term to 7 (does not reach the incumbent), then lower it to 6: on the reading measured against the
text the incumbent gets 6. -/
theorem ratchet_witness : (step ⟨false, false, false⟩ (step ⟨false, false, false⟩ s2023 (.setTerm 7)) (.setTerm 6)).inc = 6 := by
  decide
/-- Control: measured against the person, the same two Bills leave the incumbent at 5. -/
theorem ratchet_control : (step ⟨false, true, false⟩ (step ⟨false, true, false⟩ s2023 (.setTerm 7)) (.setTerm 6)).inc = 5 := by
  decide

#print axioms ratchet
#print axioms no_twoThirds_route
#print axioms no_route_at_all
#print axioms one_referendum_suffices
#print axioms collapse
#print axioms referendum_adds_nothing
#print axioms override_needs_referendum_and_still_fails
