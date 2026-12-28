-- proof-id: pf-4597479eae61
/-! United States, Social Security Act s. 202(h), 42 U.S.C. 402(h), parent's insurance benefits. (h)(1)(D): a parent with an old-age benefit of
his or her own is entitled only if it is less than 82 1/2 percent of the worker's primary insurance amount, "or 75 percent ... in any other case";
(h)(2)(A), (B): the 75 percent rate applies for a month "for which more than one parent is entitled".
`p` is the primary insurance amount, `r` the second parent's own old-age benefit; 33/40 is 82 1/2 percent and 30/40 is 75 percent.
Proved (`gap`): counting the parents who are in fact entitled, there is no consistent answer exactly when 75 percent <= r/p < 82 1/2 percent.
`solved` is the control: testing each applicant as if admitted gives one answer.
Assumed: every other condition is met by both parents and the first parent has no old-age benefit. -/
-- Monetary units arbitrary. Cross-multiply rather than round 3/4 and 33/40.
-- Joint first-month applications; all nonfinancial conditions true;
-- A has no old-age benefit. B has one of amount r.
def threshold (p : Nat) (both : Bool) := if both then 30*p else 33*p

def actual (p r : Nat) (a b : Bool) : Prop :=
  a = true ∧ (b = true ↔ 40*r < threshold p (a && b))

theorem gap (p r : Nat) :
    (¬ ∃ a b, actual p r a b) ↔ 30*p ≤ 40*r ∧ 40*r < 33*p := by
  simp [actual, Bool.exists_bool, threshold]
  <;> omega

-- Alternative: the claimant is included provisionally, so the *other*
-- parent's entitlement suffices for the lower threshold.
def prospective (p r : Nat) (a b : Bool) : Prop :=
  a = true ∧ (b = true ↔ 40*r < threshold p a)

/-- General: for all amounts the provisional test has exactly one answer, entitled iff the benefit is below 75 percent. -/
theorem prospective_iff (p r : Nat) (a b : Bool) :
    prospective p r a b ↔ a = true ∧ b = decide (40*r < 30*p) := by
  cases a <;> cases b <;> simp [prospective, threshold]

theorem solved (a b : Bool) : prospective 1080 864 a b ↔ a = true ∧ b = false :=
  prospective_iff 1080 864 a b

-- Keep payment separate. A has no offset. B retains retirement.
def supplement (p r : Nat) (a b : Bool) :=
  if b then threshold p (a && b) / 40 - r else 0

theorem no_payment_fix : ¬ ∃ a b s, actual 1080 864 a b ∧
    s = supplement 1080 864 a b := by
  rintro ⟨a,b,_,h,_⟩
  exact (gap 1080 864).mpr (by decide) ⟨a,b,h⟩

#check gap
#check solved
#check no_payment_fix
#print axioms gap

-- Instead of assuming an outsider test, leave its result entirely open.
-- On the only contested row (A in, B out), would B pass?
def openTest (p r : Nat) (passOut a b : Bool) : Prop :=
  a = true ∧ (b = true ↔
    if b then 40*r < threshold p (a && b) else passOut = true)

theorem complete_split (p r : Nat) (outcome a b : Bool) (lo : 30*p ≤ 40*r) :
    openTest p r outcome a b ↔ outcome = false ∧ a = true ∧ b = false := by
  cases outcome <;> cases a <;> cases b <;> simp [openTest, threshold, Nat.not_lt.mpr lo]

-- Both applicants have identical, marginal old-age amounts. Each person is
-- provisionally included, so the test depends solely on the OTHER person.
def bothClaims (a b : Bool) : Prop :=
  (a = true ↔ 40*864 < threshold 1080 b) ∧
  (b = true ↔ 40*864 < threshold 1080 a)

theorem asymmetry (a b : Bool) : bothClaims a b ↔ a ≠ b := by
  unfold bothClaims; cases a <;> cases b <;> decide

theorem no_uniform : ¬∃ a b, bothClaims a b ∧ a = b := by
  rintro ⟨a,b,h,e⟩
  exact (asymmetry a b).mp h e

-- Abandon either direction of the entitlement equivalence separately.
def passes (a b : Bool) := 40*864 < threshold 1080 (a && b)
theorem one_direction :
    ((passes true true → true = true) ∧ ¬ actual 1080 864 true true) ∧
    ((false = true → passes true false) ∧ ¬ actual 1080 864 true false) := by
  unfold actual passes threshold; decide

#check complete_split
#check asymmetry
#check no_uniform
#check one_direction
/-- Two applicants with the same own benefit r, any amounts. -/
def bothClaimsAt (p r : Nat) (a b : Bool) : Prop :=
  (a = true ↔ 40*r < threshold p b) ∧ (b = true ↔ 40*r < threshold p a)

/-- Exact: the outcome "one of the two, but not which" arises on the same band as `gap` and nowhere else. -/
theorem asymmetry_iff (p r : Nat) :
    (∀ a b, bothClaimsAt p r a b ↔ a ≠ b) ↔ 30*p ≤ 40*r ∧ 40*r < 33*p := by
  simp only [bothClaimsAt, Bool.forall_bool, threshold]
  simp
  omega
#print axioms prospective_iff
#print axioms asymmetry_iff
