-- proof-id: pf-79bb396545e9
import Init
-- 鹿沼市職員定数条例 p:01df6vv24, effective 2026-04-01.
-- Count only Art 1 「常時勤務する職員（副市長及び臨時に雇用される者を除く。）」.
-- Art 3 「次に掲げる職員は、前条の定数に含まないものとする。」 including
-- 「(７)　職を兼務し、又は併任されている職員」; no concurrent credit.
-- Returning staff placed 「当該定数の外」 are also outside this model.
structure Posts where
  mayor : Nat
  assembly : Nat
  audit : Nat
  elections : Nat
  equity : Nat
  education : Nat
  agriculture : Nat
  fire : Nat
  water : Nat

-- 第２条　職員の定数は、次に掲げるとおりとする。
def listed : Posts where
  mayor := 618     -- (１)　市長の事務部局の職員　618人
  assembly := 8    -- (２)　議会の事務部局の職員　８人
  audit := 3       -- (３)　監査委員の事務部局の職員　３人
  elections := 3   -- (４)　選挙管理委員会の事務部局の職員　３人
  equity := 3      -- (５)　公平委員会の事務部局の職員　３人
  education := 90  -- (６)　教育委員会の事務部局の職員　90人
  agriculture := 6 -- (７)　農業委員会の事務部局の職員　６人
  fire := 150      -- (８)　消防職員　150人
  water := 45      -- (９)　地方公営企業法に基づく水道事業及び下水道事業に従事する職員　45人

def printed : Nat := 925 -- 総計　925人
-- Art 4 「当該事務部局内の配分」: internal subdivisions do not change these totals.
def total (p : Posts) := p.mayor + p.assembly + p.audit + p.elections + p.equity +
  p.education + p.agriculture + p.fire + p.water

def within (p q : Posts) : Prop := p.mayor ≤ q.mayor ∧ p.assembly ≤ q.assembly ∧
  p.audit ≤ q.audit ∧ p.elections ≤ q.elections ∧ p.equity ≤ q.equity ∧
  p.education ≤ q.education ∧ p.agriculture ≤ q.agriculture ∧ p.fire ≤ q.fire ∧ p.water ≤ q.water

def vacant (p q : Posts) := (q.mayor - p.mayor) + (q.assembly - p.assembly) +
  (q.audit - p.audit) + (q.elections - p.elections) + (q.equity - p.equity) +
  (q.education - p.education) + (q.agriculture - p.agriculture) +
  (q.fire - p.fire) + (q.water - p.water)

/-- Exact: people in post and vacancies add up to the quotas iff no bureau is over its own quota. -/
theorem accounting_iff (p q : Posts) : total p + vacant p q = total q ↔ within p q := by
  unfold within vacant total
  omega

theorem accounting (p q : Posts) (h : within p q) :
    total p + vacant p q = total q := (accounting_iff p q).2 h

theorem witness : total listed = 926 := by decide

theorem mismatch : total listed ≠ printed := by decide

-- Sensitivity test only: even reading the total as a ceiling prevents full use.
/-- Also when some bureau is over its own quota. -/
theorem cannotFill_any (p : Posts) (cap : total p ≤ printed) : 0 < vacant p listed := by
  simp only [total, printed, vacant, listed] at *
  omega

theorem cannotFill (p : Posts) (_h : within p listed) (cap : total p ≤ printed) :
    0 < vacant p listed := cannotFill_any p cap

-- No claim that ordinary partial staffing is impossible.
def partialRoster : Posts := { listed with mayor := 617 }
theorem tight : within partialRoster listed ∧ total partialRoster = printed ∧
    vacant partialRoster listed = 1 := by
  unfold within
  decide
#print axioms accounting
#print axioms witness
#print axioms mismatch
#print axioms cannotFill
#print axioms tight

/-- Exact: a printed total T is the sum of the listed quotas iff T = 926. The planted fault is that figure. -/
theorem total_iff (T : Nat) : total listed = T ↔ T = 926 := by rw [witness]; exact eq_comm
/-- Exact: all posts can be filled under a ceiling T iff T ≥ 926. -/
theorem full_iff (T : Nat) : (∃ p, within p listed ∧ vacant p listed = 0 ∧ total p ≤ T) ↔ 926 ≤ T := by
  constructor
  · rintro ⟨p, h, hv, hc⟩
    have := accounting p listed h
    have := witness
    omega
  · exact fun h => ⟨listed, by unfold within; decide, by decide, by rw [witness]; exact h⟩
#print axioms total_iff
#print axioms full_iff
