-- proof-id: pf-59a2c031ae70
/-! United States: a constitutional clause read by its words beside the rule the courts apply, on fixed facts, for five subjects.
1. Criminal jury: art. III s. 2 cl. 3 ("all Crimes, except in Cases of Impeachment") and the Sixth Amendment ("all criminal prosecutions") beside
   the petty-offence exception (six months or less for each offence; Lewis v. United States, 518 U.S. 322 (1996)).
2. Compacts: art. I s. 10 cl. 3 (no agreement between States without the consent of Congress) beside the test of increased state power
   (Virginia v. Tennessee, 148 U.S. 503 (1893)).
3. Recess appointments: art. II s. 2 cl. 3 ("Vacancies that may happen during the Recess") beside NLRB v. Noel Canning, 573 U.S. 513 (2014).
4. Appointed counsel: the Sixth Amendment beside the actual-imprisonment rule (Scott v. Illinois, 440 U.S. 367 (1979); Alabama v. Shelton,
   535 U.S. 654 (2002)).
5. The same comparisons applied to several charges and to a board member's appointment.
The `...Frontier` theorems give the exact cases in which clause and rule differ; the `controls`, `alternatives`, `timing` and `...Control` theorems
change one fact at a time; the theorems with a reading switched on show that the rule is the clause under that reading.
This compares readings; it does not say which is right. -/
-- Fixed domain: ordinary contested civilian federal criminal trial, jury requested,
-- two statutory counts, maxima in months; no contempt. Output: jury required.
structure Trial where
  first : Nat
  second : Nat
  severeOther : Bool
  impeachment : Bool

def serious (t : Trial) := decide (max t.first t.second > 6) || t.severeOther
def artIII (narrow : Bool) (t : Trial) := !t.impeachment && (!narrow || serious t)
def sixth (narrow : Bool) (t : Trial) := !t.impeachment && (!narrow || serious t)
def eitherRight (a b : Bool) (t : Trial) := artIII a t || sixth b t
def judicial (t : Trial) := !t.impeachment && serious t
def mail : Trial := ⟨6,6,false,false⟩
theorem juryGap : mail.first + mail.second = 12 ∧ eitherRight false false mail = true ∧
    judicial mail = false := by decide
theorem partialRules : eitherRight true false mail = true ∧ eitherRight false true mail = true ∧
    decide (mail.first + mail.second > 6) = true := by decide
theorem historyBoth (t : Trial) : eitherRight true true t = judicial t := by
  simp [eitherRight, artIII, sixth, judicial]
theorem controls : judicial {mail with first := 7} = true ∧
    judicial {mail with severeOther := true} = true ∧
    eitherRight false false {mail with impeachment := true} = false := by decide

-- Peacetime interstate settlement, not a treaty. Output: consent obstacle remains.
structure Terms where
  assent : Bool
  express : Bool
  implied : Bool
  powerRisk : Bool

def objection (political : Bool) (t : Terms) :=
  t.assent && (!political || t.powerRisk) && !(t.express || t.implied)
def decreeRule (t : Terms) := if t.express || t.implied then false else t.assent && t.powerRisk
def line : Terms := ⟨true,false,false,false⟩
theorem compactGap : objection false line = true ∧ decreeRule line = false := by decide
theorem alternatives : objection false {line with implied := true} = false ∧
    objection false {line with assent := false} = false ∧
    decreeRule {line with powerRisk := true} = true := by decide
theorem politicalReading (t : Terms) : objection true t = decreeRule t := by
  cases t with | mk m e i p => cases e <;> cases i <;> simp [objection,decreeRule]

-- Day 0 starts an inter-session interval. Appointment at day 1. Vacancy still open
-- if it started by appointment. Ordinary conditions, proper commission, no consent.
structure Interval where
  start : Int
  days : Nat
  sitting : Bool

def openBreak (x : Interval) := !x.sitting && decide (10 ≤ x.days)
def power (state : Bool) (x : Interval) := openBreak x && decide (x.start ≤ 1) &&
  (state || decide (0 ≤ x.start))
def officeRule (x : Interval) := decide (x.start ≤ 1) && openBreak x
def before : Interval := ⟨-2,30,false⟩
theorem vacancyGap : power false before = false ∧ officeRule before = true := by decide
theorem timing : officeRule {before with days := 3} = false ∧
    officeRule {before with days := 8} = false ∧ officeRule {before with sitting := true} = false ∧
    power false {before with start := 0} = true ∧ officeRule {before with start := 2} = false := by decide
theorem continuing (x : Interval) : power true x = officeRule x := by
  simp [power,officeRule,Bool.and_comm]

-- Indigent misdemeanor accused without waiver, no paid or volunteer counsel.
inductive Outcome | fine | jail | suspended deriving DecidableEq
def appointment (effective incorporate : Bool) (o : Outcome) :=
  incorporate && (effective || decide (o ≠ .fine))
def originalLine (o : Outcome) := decide (o = .jail)
def laterLine (o : Outcome) := match o with | .fine => false | _ => true
theorem counsel : appointment true true .fine = true ∧ laterLine .fine = false ∧
    appointment true false .fine = false ∧ originalLine .suspended = false ∧
    laterLine .suspended = true := by decide
theorem limitedDuty (o : Outcome) : appointment false true o = laterLine o := by cases o <;> rfl
#print axioms juryGap
#print axioms partialRules
#print axioms historyBoth
#print axioms controls
#print axioms compactGap
#print axioms alternatives
#print axioms politicalReading
#print axioms vacancyGap
#print axioms timing
#print axioms continuing
#print axioms counsel
#print axioms limitedDuty

-- Multiple charged violations, each measured separately. Excludes merely civil measures.
def listRight (limitIII limitVI : Bool) (months : List Nat) (severeStat : Bool) :=
  !months.isEmpty && (!limitIII || !limitVI || severeStat || months.any (· > 6))
def docketRule (months : List Nat) (severeStat : Bool) :=
  if months.isEmpty then false else severeStat || decide (6 < months.foldl max 0)
def citations : List Nat := [6,6,6,6,6]
theorem district : listRight false false citations false = true ∧
    docketRule citations false = false ∧ listRight true true citations false = false ∧
    docketRule citations true = true ∧ docketRule (7 :: citations) false = true := by decide
-- Check threshold by different implementations, not by equating two references to serious.
theorem pairThreshold (i j : Nat) :
    listRight true true [i,j] false = docketRule [i,j] false := by
  simp [listRight,docketRule,List.foldl, Nat.max_def] <;> split <;> simp_all <;> omega

-- Board appointment. Distinguish onset, type of break, alternate grant, expiry.
structure Board where
  oldVacancy : Bool
  withinSession : Bool
  longEnough : Bool
  interrupted : Bool
  expired : Bool
  otherGrant : Bool

def inOffice (continuity bothBreaks : Bool) (b : Board) :=
  b.otherGrant || ((!b.oldVacancy || continuity) && (!b.withinSession || bothBreaks) &&
    b.longEnough && !b.interrupted && !b.expired)
def rehearing (b : Board) := if b.otherGrant then true else
  !(b.expired || b.interrupted || !b.longEnough)
def boardVote : Board := ⟨true,true,true,false,false,false⟩
theorem boardGap : inOffice false true boardVote = false ∧ rehearing boardVote = true ∧
    inOffice true false boardVote = false ∧ inOffice true true boardVote = true := by decide
theorem boardControls : rehearing {boardVote with expired := true} = false ∧
    rehearing {boardVote with interrupted := true} = false ∧
    inOffice false false {boardVote with otherGrant := true} = true ∧
    inOffice false true {boardVote with oldVacancy := false} = true := by decide
theorem bothReadings (b : Board) : inOffice true true b = rehearing b := by
  cases b with | mk a w d i e o => cases o <;> cases e <;> cases i <;> cases d <;> simp [inOffice,rehearing]
#print axioms district
#print axioms pairThreshold
#print axioms boardGap
#print axioms boardControls
#print axioms bothReadings

-- Exact separation sets, not just selected witnesses. The promised limit is
-- irrelevant on the petty side; no claim about capping a serious offense.
theorem juryFrontier (i j : Nat) (extra : Bool) :
    (eitherRight false false ⟨i,j,extra,false⟩ = true ∧
     judicial ⟨i,j,extra,false⟩ = false) ↔ i ≤ 6 ∧ j ≤ 6 ∧ extra = false := by
  cases extra <;> simp [eitherRight, artIII, sixth, judicial, serious, Nat.max_def] <;>
    split <;> omega

theorem consentFrontier (t : Terms) :
    (objection false t = true ∧ decreeRule t = false) ↔
    t.assent = true ∧ t.express = false ∧ t.implied = false ∧ t.powerRisk = false := by
  cases t with | mk a b c d => cases a <;> cases b <;> cases c <;> cases d <;> decide

theorem eventFrontier (x : Interval) :
    (power false x = false ∧ officeRule x = true) ↔
      x.start < 0 ∧ x.sitting = false ∧ 10 ≤ x.days := by
  cases x with | mk i n s => cases s <;> simp [officeRule, power, openBreak] <;> omega

-- Test separate gates that can make the dispute immaterial.
-- Appointment under a different grant assumes its remaining conditions met.
def authorized (state consent inferior vested : Bool) (x : Interval) :=
  consent || (inferior && vested) || power state x

theorem separateGrant : authorized false true false false before = true ∧
    authorized false false true true before = true ∧
    authorized false false true false before = false ∧
    authorized false false false true before = false ∧
    authorized true false false false before = true := by decide

-- Article I §3 distinguishes an impeachment hearing from a later prosecution.
-- A past impeachment does not make the subsequent criminal trial an impeachment.
inductive Stage | senate | subsequent | ordinary deriving DecidableEq
def stageTrial (s : Stage) := {mail with impeachment := decide (s = Stage.senate)}
theorem stageControl : eitherRight false false (stageTrial .senate) = false ∧
    eitherRight false false (stageTrial .subsequent) = true ∧
    judicial (stageTrial .subsequent) = false ∧ stageTrial .subsequent = stageTrial .ordinary := by
  refine ⟨by decide, by decide, by decide, rfl⟩

-- A decree alone and an agreed decree are not identical inputs.
-- Judicial jurisdiction is not itself congressional assent.
def settlement (undertaking decreeOnly laterRecognition : Bool) :=
  {line with assent := undertaking && !decreeOnly, implied := laterRecognition}
theorem decreeControl : objection false (settlement true false false) = true ∧
    objection false (settlement false true false) = false ∧
    objection false (settlement true false true) = false ∧
    decreeRule (settlement true false false) = false := by decide
#print axioms juryFrontier
#print axioms consentFrontier
#print axioms eventFrontier
#print axioms separateGrant
#print axioms stageControl
#print axioms decreeControl
