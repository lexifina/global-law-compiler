-- proof-id: pf-4597479eae61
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

theorem solved (a b : Bool) : prospective 1080 864 a b ↔ a = true ∧ b = false := by
  unfold prospective; cases a <;> cases b <;> decide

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
