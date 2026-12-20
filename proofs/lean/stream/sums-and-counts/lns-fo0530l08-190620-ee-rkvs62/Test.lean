-- proof-id: pf-1ed7f7fe2417
import Poll
namespace RK
-- Registered 400 days prior; 600 adult members per party. 7,14,21 Jan
-- 2027 are working Thursdays (registration Jan 25). Notice 67 days before.
def examplePoll : Profile where
  citizens := true
  age := 35
  incapacitated := false
  jailed := false
  military := false
  publicOffice := false
  membersPerDistrict := 50
  partyDays := 400
  reps := 1
  noticeBefore := 67
  paidBefore := 59
  filingBefore := 52
  registrationBefore := 41
  documents := true
  wageUnitsEach := 1
  death := false
  withdraw := false
  hour := 12
  stamps := 2
  otherDefect := false
  materialBreach := false
  suspended := false
  roll := fun d => if d.val < 5 then 72000 else 64000
  papers := fun d => if d.val < 5 then 72000 else 64000
  listVotes := fun _ => 100
  personal := fun _ => 420
  blank := fun _ => 0
-- Independently check all districts, not just one. Use Finite list evaluation.
set_option maxRecDepth 8000
set_option maxHeartbeats 8000000
local macro "unpack" : tactic => `(tactic| simp only [ready, running, filed, organisation,
  eligible, voter, marked, clean, exactRoll, localOK, direct, bases, qualifies, district])
theorem admissible : ready examplePoll := by unpack; decide +kernel
theorem counts : total (valid examplePoll) = 30240 ∧ partyBase examplePoll = 25200 ∧
    total examplePoll.listVotes = 1200 ∧ total examplePoll.roll = 808000 ∧
    (∀ d, direct examplePoll d (examplePoll.personal d) ∧
       ¬ direct examplePoll d (examplePoll.listVotes d)) := by unpack; decide +kernel
theorem baseCase : bases examplePoll (total (valid examplePoll)) ∧
    district examplePoll (total (valid examplePoll)) (fun _ => 1) ∧
    total (fun _ => 1) + 89 = 101 := by unpack; decide +kernel
-- Even at the smallest denominator 1200/25200 < .05. All 252 party
-- candidates have >=5% of quota (§62(6)); there is no candidate shortage.
theorem available : 89 ≤ 21*12 ∧ ∀ d, valid examplePoll d ≤
    20 * examplePoll.listVotes d * seats examplePoll d := by decide +kernel
theorem poll (b : Nat) (hb : bases examplePoll b) (k : District → Nat)
    (h : district examplePoll b k) (aw : List Party) : ¬ distribution examplePoll b k aw :=
  fun a => obstruction examplePoll b k aw (by decide +kernel) hb
    (fun d => (counts.2.2.2.2 d).2) h a
end RK
#print axioms RK.admissible
#print axioms RK.counts
#print axioms RK.baseCase
#print axioms RK.available
#print axioms RK.poll
#print axioms RK.unique
