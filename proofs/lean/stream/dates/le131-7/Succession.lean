-- proof-id: pf-71effa61631a
-- NZ 1987 No 129. Local succession rule, not an award calculation.
-- Fixed: married biological parents from conception, both alive throughout,
-- no appointments, removals, court orders or bereavement leave. Days from maternal notice.
-- Mother employed, existing payment right; father employed before stopping.
structure Facts where
  -- s72B(1) 'after the employee gives notice to his or her employer of a wish to take parental leave'
  maternalNotice : Nat
  -- s72B(1)(b) 'becomes the person who has permanent primary responsibility
  -- for the care, development, and upbringing of the child, to the exclusion of
  -- the employee'. Day of this factual change, not a court order.
  takeover : Nat
  -- s2BA(4)(a)(i) 'at least an average of 10 hours a week for any 26 of the
  -- 52 weeks immediately preceding' 'the expected date of delivery'. Best 26.
  hours26 : Nat
  -- s72B(3A)(b) 'stops working ... for the period in relation to which
  -- the parental leave payments are made'
  stoppedForPeriod : Bool
  -- s72B(3A)(c) 'gives reasonable notice to the department'
  reasonableNotice : Bool
  -- s72C(2) 'notice ... is received on or after that date'
  received : Nat

-- Care of Children Act 2004 s17(1) 'father and the mother of a child are
-- guardians jointly' (married, s17(2), no s17(4),(5) event). s16(6) allows
-- 'exclusive responsibility for the child's day-to-day living arrangements'.
inductive Status where | joint | sole deriving DecidableEq
def status (_ : Nat) : Status := .joint
def becameSole (d : Nat) := status d = .sole ∧ ∀ t, t < d → status t ≠ .sole

-- s72B(1),(5) 'may succeed ... if, at any time after' and 'subject to
-- subsections (3) and (3A)'; (3) addresses employee leave, not this payment.
-- (3A) 'if, and only if' the successor meets the threshold, stops and notifies.
def qualifies (f : Facts) : Prop :=
  f.maternalNotice < f.takeover ∧ 26 * 10 ≤ f.hours26 ∧
  f.stoppedForPeriod = true ∧ f.reasonableNotice = true

-- s72C(1)(a) 'the date ... when the spouse or partner becomes sole guardian,
-- as the case may be'; (b) 'bereavement leave ... (if any)' absent here.
-- Non-death branch. Use the enacted trigger, not the s72B replacement.
def dateRule (_f : Facts) (d : Nat) : Prop := becameSole d
-- s72C(2) 'includes an amount for the period from the date of succession if
-- the notice ... is received on or after that date'. Only the dating inputs.
def backdatingInputs (f : Facts) (d : Nat) := dateRule f d ∧ d ≤ f.received

-- Mother permanently incapacitated on day 77 but still a legal guardian.
-- Father worked 20 hours each week, stops on day 77, notice received day 78.
def exampleFamily : Facts := ⟨0, 77, 520, true, true, 78⟩

theorem gap : qualifies exampleFamily ∧
    (¬ ∃ d, dateRule exampleFamily d) ∧
    (¬ ∃ d, backdatingInputs exampleFamily d) ∧
    exampleFamily.takeover ≤ exampleFamily.received := by
  have missing : ¬ ∃ d, dateRule exampleFamily d := by
    simp [dateRule, becameSole, status]
  exact ⟨⟨by decide, by decide, rfl, rfl⟩, missing,
    fun ⟨d, hd, _⟩ => missing ⟨d, hd⟩, by decide⟩
#print axioms gap
