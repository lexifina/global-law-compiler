/-
  Zimbabwe, Constitution s.328(6),(7),(9) and the Constitution of Zimbabwe
  Amendment (No. 3) Act 2026 (Act 6 of 2026), ss.5 and 10, which insert
  s.95(2a) and s.143(2a): "Notwithstanding section 328(7), ... shall apply to
  the continuation in office of the President / the Senate and National
  Assembly."

  Model: a constitutional state, and amendments made one Bill at a time.
  Three interpretive switches are left open and every theorem states which
  setting it needs:
    overrideEffective : a "Notwithstanding X" clause in a Bill passed by
                        two-thirds alone displaces X without counting as an
                        amendment of X (the reading the 2026 Act relies on);
                        false = s.332 "amend" includes vary/modify/adapt, so
                        displacing X amends X.
    personRelative    : "the effect of which is to extend the length of time
                        that a person may hold ... office" is measured against
                        the length that applies to that person; false = it is
                        measured against the length written in the text.
    shieldSelf        : s.328(7) is itself a "term-limit provision" and an
                        amendment that removes it has the "effect" of
                        extending (enabling effect counts).
-/

namespace Cases.ZimbabweTermShield

inductive Proc where
  | twoThirds   -- s.328(5) only
  | referendum  -- s.328(5) and s.328(6)(a)-(b)
deriving DecidableEq, Repr

inductive Amd where
  | setTerm (y : Nat)        -- amend a term-limit provision (s.95(2), s.143(1)): length := y
  | overrideTerm (y : Nat)   -- setTerm y with "Notwithstanding section 328(7)" (Act 6/2026 ss.5, 10)
  | repealShield             -- amend s.328(7)
  | repealLock               -- amend s.328(6)/(9) so that no referendum is needed
  | setRights (r : Nat)      -- amend a provision of Chapter 4 directly
  | overrideRights (r : Nat) -- clause in an unentrenched section: "Notwithstanding [Chapter 4 provision] ..."
deriving Repr

structure Sem where
  overrideEffective : Bool
  personRelative : Bool
  shieldSelf : Bool

structure St where
  lock : Bool     -- s.328(6),(9) in force: referendum for Chapter 4 and for s.328
  shield : Bool   -- s.328(7) operative in relation to the incumbent
  len : Nat       -- term length written in the text (applies to new office-holders)
  inc : Nat       -- term length that applies to the incumbent
  rights : Nat    -- operative content of one Chapter 4 provision

/-- Does the Bill need a referendum while s.328(6),(9) are in force? -/
def needsRef (sem : Sem) : Amd → Bool
  | .setTerm _ => false
  | .overrideTerm _ => !sem.overrideEffective
  | .repealShield => true
  | .repealLock => true
  | .setRights _ => true
  | .overrideRights _ => !sem.overrideEffective

/-- A Bill passed by two-thirds alone is valid. -/
def okTwoThirds (sem : Sem) (s : St) (a : Amd) : Prop :=
  ¬ (needsRef sem a = true ∧ s.lock = true)

/-- "the effect of which is to extend the length of time" -/
def lengthens (sem : Sem) (s : St) (y : Nat) : Bool :=
  if sem.personRelative then decide (s.inc < y) else decide (s.len < y)

/-- s.328(7): the change does not apply in relation to the incumbent. -/
def blocked (sem : Sem) (s : St) (y : Nat) : Bool :=
  s.shield && lengthens sem s y

def step (sem : Sem) (s : St) : Amd → St
  | .setTerm y => { s with len := y, inc := if blocked sem s y then s.inc else y }
  | .overrideTerm y =>
      if sem.overrideEffective then { s with len := y, inc := y }
      else { s with len := y, inc := if blocked sem s y then s.inc else y }
  | .repealShield => { s with shield := s.shield && sem.shieldSelf }
  | .repealLock => { s with lock := false }
  | .setRights r => { s with rights := r }
  | .overrideRights r => { s with rights := r }

/-- Reachable by any number of Bills, `n` of them with a referendum. -/
inductive Reach (sem : Sem) : Nat → St → St → Prop where
  | refl (s : St) : Reach sem 0 s s
  | two {n s t} (a : Amd) : Reach sem n s t → okTwoThirds sem t a → Reach sem n s (step sem t a)
  | ref {n s t} (a : Amd) : Reach sem n s t → Reach sem (n + 1) s (step sem t a)

/-- The position on the day Act 6/2026 was made: a five-year term, all locks on. -/
def s2023 : St := { lock := true, shield := true, len := 5, inc := 5, rights := 0 }

/-! ## 1. The ratchet: text-relative "effect" lets two two-thirds Bills extend the incumbent -/

/-- From every state, whatever s.328(7) does and whatever M is: two two-thirds Bills give the incumbent a term of M. -/
theorem ratchet_any (sem : Sem) (hrel : sem.personRelative = false) (s : St) (M : Nat) :
    Reach sem 0 s (step sem (step sem s (.setTerm (M + 1))) (.setTerm M)) ∧
    (step sem (step sem s (.setTerm (M + 1))) (.setTerm M)).inc = M := by
  refine ⟨Reach.two _ (Reach.two _ (Reach.refl s) (by simp [okTwoThirds, needsRef]))
      (by simp [okTwoThirds, needsRef]), ?_⟩
  simp [step, blocked, lengthens, hrel]
  omega

/-- The two Bills lengthen the incumbent's term iff M is longer than it: the shield and the general term do not matter. -/
theorem ratchet_gain_iff (sem : Sem) (hrel : sem.personRelative = false) (s : St) (M : Nat) :
    s.inc < (step sem (step sem s (.setTerm (M + 1))) (.setTerm M)).inc ↔ s.inc < M := by
  rw [(ratchet_any sem hrel s M).2]

theorem ratchet (sem : Sem) (hrel : sem.personRelative = false)
    (s : St) (_hs : s.shield = true) (M : Nat) (hM : s.len < M) (hinc : s.inc = s.len) :
    Reach sem 0 s (step sem (step sem s (.setTerm (M + 1))) (.setTerm M)) ∧
    (step sem (step sem s (.setTerm (M + 1))) (.setTerm M)).inc = M ∧
    s.inc < (step sem (step sem s (.setTerm (M + 1))) (.setTerm M)).inc := by
  obtain ⟨r, hM'⟩ := ratchet_any sem hrel s M
  exact ⟨r, hM', (ratchet_gain_iff sem hrel s M).2 (by omega)⟩

/-- Concretely, from 2023: raise the term to 7 (does not reach the incumbent), then
    lower it to 6 (not an extension on the face of the text): the incumbent gets 6. -/
example : (step ⟨false, false, false⟩ (step ⟨false, false, false⟩ s2023 (.setTerm 7)) (.setTerm 6)).inc = 6 := by
  simp [step, blocked, lengthens, s2023]

/-- Mutation check: with person-relative measurement the same two Bills leave the incumbent at 5. -/
example : (step ⟨false, true, false⟩ (step ⟨false, true, false⟩ s2023 (.setTerm 7)) (.setTerm 6)).inc = 5 := by
  simp [step, blocked, lengthens, s2023]

/-! ## 2. Person-relative "effect": no sequence of two-thirds Bills ever lengthens the incumbent -/

theorem no_twoThirds_route (sem : Sem) (hov : sem.overrideEffective = false)
    (hrel : sem.personRelative = true) :
    ∀ {n s t}, Reach sem n s t → n = 0 → s.lock = true → s.shield = true →
      t.lock = true ∧ t.shield = true ∧ t.inc ≤ s.inc ∧ t.rights = s.rights := by
  intro n s t h
  induction h with
  | refl s => intro _ hl hs; exact ⟨hl, hs, Nat.le_refl _, rfl⟩
  | two a h hok ih =>
      intro hn hl hs
      obtain ⟨tl, ts, ti, tr⟩ := ih hn hl hs
      cases a <;> simp_all [okTwoThirds, needsRef, step, blocked, lengthens]
      all_goals (split <;> omega)
  | ref a h ih => intro hn; omega

/-! ## 3. If s.328(7) also governs its own repeal, no route exists at all -/

theorem no_route_at_all (sem : Sem) (hov : sem.overrideEffective = false)
    (hrel : sem.personRelative = true) (hself : sem.shieldSelf = true) :
    ∀ {n s t}, Reach sem n s t → s.shield = true → t.shield = true ∧ t.inc ≤ s.inc := by
  intro n s t h
  induction h with
  | refl s => intro hs; exact ⟨hs, Nat.le_refl _⟩
  | two a h _ ih =>
      intro hs; obtain ⟨ts, ti⟩ := ih hs
      cases a <;> simp_all [step, blocked, lengthens]
      all_goals (split <;> omega)
  | ref a h ih =>
      intro hs; obtain ⟨ts, ti⟩ := ih hs
      cases a <;> simp_all [step, blocked, lengthens]
      all_goals (split <;> omega)

/-- Otherwise one referendum is enough, and by `no_twoThirds_route` it is also needed. -/
theorem one_referendum_suffices (sem : Sem) (hself : sem.shieldSelf = false)
    (s : St) (y : Nat) :
    Reach sem 1 s (step sem (step sem s .repealShield) (.setTerm y)) ∧
    (step sem (step sem s .repealShield) (.setTerm y)).inc = y := by
  refine ⟨Reach.two _ (Reach.ref _ (Reach.refl s)) (by simp [okTwoThirds, needsRef]), ?_⟩
  simp [step, blocked, hself]

/-! ## 4. The 2026 device: an effective override makes every referendum lock idle -/

theorem collapse (sem : Sem) (hov : sem.overrideEffective = true) (s : St) (r y : Nat) :
    let t := step sem (step sem s (.overrideTerm y)) (.overrideRights r)
    Reach sem 0 s t ∧ t.inc = y ∧ t.len = y ∧ t.rights = r ∧ t.lock = s.lock := by
  refine ⟨Reach.two _ (Reach.two _ (Reach.refl s) (by simp [okTwoThirds, needsRef, hov]))
      (by simp [okTwoThirds, needsRef, hov]), ?_⟩
  simp [step, hov]

/-- Two two-thirds Bills reach every operative state there is, from every state. -/
theorem two_bills_reach_any (sem : Sem) (hov : sem.overrideEffective = true) (s t : St) :
    ∃ u, Reach sem 0 s u ∧ u.inc = t.inc ∧ u.len = t.inc ∧ u.rights = t.rights := by
  obtain ⟨h0, hi, hl, hr, _⟩ := collapse sem hov s t.rights t.inc
  exact ⟨_, h0, hi, hl, hr⟩

/-- Under that reading a referendum never adds a reachable operative state:
    whatever (incumbent term, text term, Chapter 4 content) any sequence reaches,
    two two-thirds Bills reach too. -/
theorem referendum_adds_nothing (sem : Sem) (hov : sem.overrideEffective = true)
    {n s t} (_h : Reach sem n s t) :
    ∃ u, Reach sem 0 s u ∧ u.inc = t.inc ∧ u.len = t.inc ∧ u.rights = t.rights := two_bills_reach_any sem hov s t

/-- Under the other reading the Act's own clause cannot pass by two-thirds, and even
    with a referendum it does not reach the incumbent while s.328(7) is operative. -/
theorem override_needs_referendum_and_still_fails (sem : Sem)
    (hov : sem.overrideEffective = false) (hrel : sem.personRelative = true)
    (s : St) (hl : s.lock = true) (hs : s.shield = true) (y : Nat) :
    ¬ okTwoThirds sem s (.overrideTerm y) ∧ (step sem s (.overrideTerm y)).inc ≤ s.inc := by
  refine ⟨by simp [okTwoThirds, needsRef, hov, hl], ?_⟩
  simp [step, hov, blocked, lengthens, hrel, hs]
  split <;> omega

end Cases.ZimbabweTermShield
