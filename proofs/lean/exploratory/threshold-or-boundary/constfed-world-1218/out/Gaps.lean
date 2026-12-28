-- proof-id: pf-c1d00584cb2a
/-! India, Argentina and Canada: a constitutional clause read by its words beside the outcome of the leading judgment, on fixed facts.
India: Constitution art. 368(4)-(5) (no review of amendments), art. 323A (administrative tribunals), art. 124 with 124A (appointment of judges) and
art. 31B (listed laws), each beside the basic-structure limit. Argentina: Constitution art. 99(4), new appointment at 75, before and after the 2017
judgment. Canada: a law held unconstitutional whose invalidity is suspended (Constitution Act 1982 s. 52(1)).
Each field is one condition (true = met). `impossible`, `selfPriority`, `partialStrike`, `restoredAge`, `delayCA` and `grantLink` hold for every case;
the others are single cases that change one fact. `hierarchy`, `restoration` and `restrictedMandate` only show that a reading reduces to the other
once its premise is given, and hold by unfolding.
This compares readings; it does not say which is right. -/
-- All outputs concern one specific power, condition or immunity, not ultimate success.
-- 368: other jurisdictional requirements met. Is review barred by clause 4?
structure Attempt where
  formal : Bool
  purports : Bool
  structuralDefect : Bool
  deriving Repr

def covered (x : Attempt) := x.formal || x.purports
def bar (shieldValid : Bool) (x : Attempt) := shieldValid && covered x
def survives (formal damage : Bool) := formal && !damage
-- The shield itself disables enforcement of the limits on the amendment power.
def shield (enforceLimit : Bool) := survives true enforceLimit
def reviewCourt (x : Attempt) := covered x && x.structuralDefect
-- only structural challenges with actual defect; no converse on other grounds

def commission : Attempt := ⟨true,true,true⟩
def selfShield : Attempt := ⟨true,true,true⟩
theorem clash : (bar true commission && reviewCourt commission) = true := by decide
theorem selfCase : (bar true selfShield && reviewCourt selfShield) = true := by decide
theorem badForm : bar true ⟨false,true,false⟩ = true := by decide
theorem narrowerVerb : bar true (commission) = true ∧
    survives commission.formal commission.structuralDefect = false := by decide
theorem hierarchy (x : Attempt) : bar (shield true) x = false := by rfl
-- 323A: post-judgment civilian service dispute, competent territorial court.
-- Does HC scrutiny remain after a purported exclusion?
structure Service where
  tribunalDone : Bool
  excludes : Bool
  saves136 : Bool
  deriving Repr

def scrutiny (powerValid : Bool) (s : Service) :=
  s.tribunalDone && !(powerValid && s.excludes && s.saves136)
def bench (s : Service) := s.tribunalDone
def pay : Service := ⟨true,true,true⟩
theorem tribunal : scrutiny true pay = false ∧ bench pay = true := by decide
theorem noExclusion : scrutiny true ⟨true,false,true⟩ = true := by decide
theorem first : bench ⟨false,true,true⟩ = false := by decide
theorem partialStrike (s : Service) : scrutiny false s = bench s := by cases s with | mk a b c => cases a <;> cases b <;> cases c <;> decide
-- 124: ordinary Supreme Court judgeship. Is the recommendation condition met?
structure File where
  njac : Bool
  collegium : Bool
  vacancyOnly : Bool

def recommendation (amendment : Bool) (f : File) :=
  if amendment then f.njac else f.collegium
-- vacancy alone does not negate an actual recommendation

def oldFile : File := ⟨false,true,false⟩
theorem orders : recommendation true oldFile = false ∧ oldFile.collegium = true := by decide
theorem reverseFile : recommendation true ⟨true,false,true⟩ = true ∧
    recommendation false ⟨true,false,true⟩ = false := by decide
theorem restoration (f : File) : recommendation (survives true true) f = f.collegium := by rfl
-- 31B: loss of listed protection in a fresh, live challenge, not transaction relief.
structure Law where
  listed : Bool
  insertion : Nat
  rightsViolation : Bool
  coreDamage : Bool
  upheld : Bool

def vulnerable (l : Law) := l.listed && !l.upheld && decide (l.insertion >= 19730424)
  && l.rightsViolation && l.coreDamage
def printedImmunity (l : Law) := l.listed && l.rightsViolation
def afterReview (l : Law) := printedImmunity l && !vulnerable l
def detention : Law := ⟨true,20010101,true,true,false⟩
theorem listGap : printedImmunity detention = true ∧ afterReview detention = false := by decide
theorem ordinary : afterReview {detention with coreDamage := false} = true := by decide
theorem early : afterReview {detention with insertion := 19730423} = true := by decide
theorem settled : afterReview {detention with upheld := true} = true := by decide
theorem cutoff : afterReview {detention with insertion := 19730424} = false := by decide
-- Treat only constitutionally surviving entries as specified.
theorem secondLevel (l : Law) :
    printedImmunity {l with listed := survives l.listed (vulnerable l)} = afterReview l := by
  simp only [printedImmunity,survives,afterReview]
  rw [Bool.and_assoc, Bool.and_comm (!vulnerable l), ← Bool.and_assoc]
#print axioms clash
#print axioms selfCase
#print axioms badForm
#print axioms narrowerVerb
#print axioms hierarchy
#print axioms tribunal
#print axioms noExclusion
#print axioms first
#print axioms partialStrike
#print axioms orders
#print axioms reverseFile
#print axioms restoration
#print axioms listGap
#print axioms ordinary
#print axioms early
#print axioms settled
#print axioms cutoff
#print axioms secondLevel
-- Counterreadings: retain 368(4) even for void instruments; restrict to valid acts;
-- or keep 368(5) literally unlimited. All else (procedure, standing) fixed.
def actsOnly (x : Attempt) := survives x.formal x.structuralDefect
theorem wordsMatter : actsOnly commission = false ∧ bar true commission = true := by decide
theorem unlimited : survives commission.formal false = true ∧ actsOnly commission = false := by decide
-- A general writ power plus the specific notwithstanding clause.
def localReview (generalGrant overrideApplies : Bool) := generalGrant && !overrideApplies
theorem priority : localReview true true = false ∧ localReview true false = true := by decide
-- Vacancy protection presupposes an act; it cannot generate a missing act.
def usable (act vacancy onlyVacancy : Bool) := act && (!vacancy || onlyVacancy)
theorem defect : usable false true true = false ∧ usable true true true = true := by decide
-- A closed transaction is not reopened merely because the insertion fails.
def openChallenge (l : Law) (finalized : Bool) := vulnerable l && !finalized
theorem closedTxn : openChallenge detention true = false ∧ openChallenge detention false = true := by decide
#print axioms wordsMatter
#print axioms unlimited
#print axioms priority
#print axioms defect
#print axioms closedTxn
-- Independent of the merits or the reason for invalidity: if decided adversely
-- on the merits, the instrument was necessarily called in question.
inductive Outcome where | declined | upheld | annulled
  deriving DecidableEq

def questioned (result : Outcome) := result != .declined
def consistent (x : Attempt) (result : Outcome) := !(bar true x && questioned result)
theorem impossible (x : Attempt) (h : x.purports = true) : consistent x .annulled = false := by
  unfold consistent bar covered
  rw [h, Bool.or_true]
  rfl
-- Build the two inputs from the enactment and operative order, not the reasons.
theorem orderWitness : consistent commission .annulled = false := by decide
theorem refusal : consistent commission .declined = true := by decide
#print axioms impossible
#print axioms orderWitness
#print axioms refusal

-- Argentina: incumbent appointed before reform, good conduct, no separate
-- removal. At first age checkpoint only, not renewal of a five-year term.
structure Bench where
  delayElapsed : Bool
  reached75 : Bool
  appointment : Bool
  consent : Bool

def stillEligible (valid : Bool) (b : Bench) : Bool :=
  !(valid && b.delayElapsed && b.reached75) || (b.appointment && b.consent)
inductive Reading where | strict1999 | defer2017
def competent : Reading → Bool | .strict1999 => false | .defer2017 => true
def underJudgment (r : Reading) (b : Bench) :=
  if competent r && b.reached75 && b.delayElapsed then b.consent && b.appointment else true

def incumbent : Bench := ⟨true,true,false,false⟩
theorem tenureGap : stillEligible true incumbent = false ∧
    underJudgment .strict1999 incumbent = true := by decide
theorem beforeDelay : stillEligible true {incumbent with delayElapsed := false} = true := by decide
theorem younger : stillEligible true {incumbent with reached75 := false} = true := by decide
theorem missingConsent : stillEligible true {incumbent with appointment := true} = false := by decide
theorem withBoth : stillEligible true ⟨true,true,true,true⟩ = true := by decide
theorem restrictedMandate (b : Bench) : stillEligible false b = underJudgment .strict1999 b := by rfl
theorem restoredAge (b : Bench) : stillEligible true b = underJudgment .defer2017 b := by
  cases b with | mk d a n c => cases d <;> cases a <;> cases n <;> cases c <;> decide
-- Treating good conduct as sufficient even against a valid specific age clause.
theorem grandfather : underJudgment .defer2017 incumbent ≠ true := by decide
#print axioms tenureGap
#print axioms beforeDelay
#print axioms younger
#print axioms missingConsent
#print axioms withBoth
#print axioms restrictedMandate
#print axioms restoredAge
#print axioms grandfather

-- Priority check, #1. A protected object includes the very insertion of
-- the bar. A prior requirement of enforceability is the disputed premise.
def canTest (effective : Bool) (x : Attempt) := !bar effective x
def preservesTest (effective : Bool) :=
  canTest effective selfShield && canTest effective commission

theorem selfPriority (effective : Bool) :
    preservesTest effective = true ↔ effective = false := by
  cases effective <;> decide
-- No paradox in the ban alone: refusing both challenges respects it.
theorem noPriorLimit : canTest true selfShield = false ∧
    canTest true commission = false ∧ consistent selfShield .declined = true := by decide
-- Exempting only challenges to the shield is insufficient for the later order.
inductive ObjectKind where | barItself | subsequent
  deriving DecidableEq
def carve (k : ObjectKind) (x : Attempt) := (k == .barItself) || canTest true x
theorem carveOnly : carve .barItself selfShield = true ∧
    carve .subsequent commission = false := by decide
-- Article 13(4) removes one possible rights ground for an amendment made
-- under 368. It does not confer any permission to challenge on other grounds.
inductive Basis where | rights13 | structure
  deriving DecidableEq
def route (effective made : Bool) (x : Attempt) (g : Basis) :=
  canTest effective x && !(made && g == .rights13)
theorem grounds (g : Basis) : route true true commission g = false := by rfl
theorem reciprocal : route false true commission .rights13 = false ∧
    route false true commission .structure = true := by decide
-- Article 323A's option versus the stronger claim of a mandatory exclusion.
theorem optionalExclusion (s : Service) (h : s.excludes = false) :
    scrutiny true s = bench s := by
  unfold scrutiny bench
  rw [h]
  cases s.tribunalDone <;> rfl
-- A file with both institutional acts does not decide the dispute.
theorem bothBodies : recommendation true ⟨true,true,false⟩ =
    recommendation false ⟨true,true,false⟩ := by decide
-- No inference from valid prior acts to eligibility after the 2017 decision.
structure TemporalResult where
  earlierActsSaved : Bool
  mayStay : Bool
def outcome2017 (b : Bench) : TemporalResult := ⟨true,underJudgment .defer2017 b⟩
theorem separateRemedy : (outcome2017 incumbent).earlierActsSaved = true ∧
    (outcome2017 incumbent).mayStay = false := by decide
#print axioms selfPriority
#print axioms noPriorLimit
#print axioms carveOnly
#print axioms grounds
#print axioms reciprocal
#print axioms optionalExclusion
#print axioms bothBodies
#print axioms separateRemedy

-- Ontario: otherwise due under the unchanged enactment, post-order only.
structure Registry where
  classCovered : Bool
  justified : Bool
  overrideActive : Bool
  balanceMet : Bool
  ordered : Bool
  withinTerm : Bool
  personalRelief : Bool

def conflictCA (r : Registry) := r.classCovered && !r.justified && !r.overrideActive
def stayCA (r : Registry) := r.ordered && r.balanceMet && r.withinTerm
def immediateCA (r : Registry) := !r.personalRelief && !conflictCA r
def operativeCA (r : Registry) := !r.personalRelief && (!conflictCA r || stayCA r)
def extentCA (r : Registry) := !r.personalRelief && !(conflictCA r && !stayCA r)
def dueCA : Registry := ⟨true,false,false,true,true,true,false⟩
theorem splitCA : immediateCA dueCA = false ∧ operativeCA dueCA = true := by decide
theorem exemptCA : operativeCA {dueCA with personalRelief := true} = false := by decide
theorem expireCA : operativeCA {dueCA with withinTerm := false} = false := by decide
theorem interestCA : operativeCA {dueCA with balanceMet := false} = false := by decide
theorem refuseCA : operativeCA {dueCA with ordered := false} = false := by decide
theorem othersCA : immediateCA {dueCA with classCovered := false} = true ∧
    operativeCA {dueCA with classCovered := false} = true := by decide
theorem savedCA : immediateCA {dueCA with justified := true} = true ∧
    immediateCA {dueCA with overrideActive := true} = true := by decide
theorem delayCA (r : Registry) : extentCA r = operativeCA r := by
  unfold extentCA operativeCA
  cases conflictCA r <;> cases stayCA r <;> cases r.personalRelief <;> decide
theorem noticeCA : ¬(immediateCA dueCA = operativeCA dueCA) := by decide
#print axioms splitCA
#print axioms exemptCA
#print axioms expireCA
#print axioms interestCA
#print axioms refuseCA
#print axioms othersCA
#print axioms savedCA
#print axioms delayCA
#print axioms noticeCA

-- Two possible delegated subjects, no independent subject in transition power.
structure Grant where
  appointments : Bool
  tenure : Bool
  related : Bool
  forbidden : Bool
  transitions : Bool

def agePower (r : Reading) (g : Grant) :=
  !g.forbidden && (g.tenure || match r with
    | .strict1999 => false
    | .defer2017 => g.appointments && g.related)
def grant1993 : Grant := ⟨true,false,true,false,true⟩
def delayedPower (r : Reading) (g : Grant) := agePower r g && g.transitions
theorem grantLink (r : Reading) (b : Bench) :
    stillEligible (delayedPower r grant1993) b = underJudgment r b := by
  cases r
  · exact restrictedMandate b
  · exact restoredAge b
theorem onlyDelay (r : Reading) : delayedPower r ⟨false,false,true,false,true⟩ = false := by
  cases r <;> decide
theorem bothSubjects (r : Reading) : delayedPower r {grant1993 with tenure := true} = true := by
  cases r <;> decide
theorem weakLink : agePower .defer2017 {grant1993 with related := false} = false ∧
    agePower .defer2017 {grant1993 with forbidden := true} = false := by decide
#print axioms grantLink
#print axioms onlyDelay
#print axioms bothSubjects
#print axioms weakLink

-- Exclusion under s 28, not affirmative jurisdiction of saved bodies.
inductive Forum28 where | supreme | industrial | high | ordinary
  deriving DecidableEq
def ousted28 (withinScope exercisable : Bool) (f : Forum28) :=
  withinScope && exercisable && !(f == .supreme || f == .industrial)
def local28 (covered ready : Bool) : Service :=
  ⟨true,ousted28 covered ready .high, !(ousted28 covered ready .supreme)⟩
theorem enactedSplit : scrutiny true (local28 true true) = false ∧
    bench (local28 true true) = true ∧ scrutiny false (local28 true true) = true := by decide
theorem savedForums : ousted28 true true .supreme = false ∧
    ousted28 true true .industrial = false ∧ ousted28 true true .ordinary = true := by decide
theorem inactive28 (f : Forum28) : ousted28 false true f = false ∧
    ousted28 true false f = false := by cases f <;> decide
#print axioms enactedSplit
#print axioms savedForums
#print axioms inactive28
