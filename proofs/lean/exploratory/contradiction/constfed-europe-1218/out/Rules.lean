-- proof-id: pf-879539fb59cc
/-! Five European constitutions: a clause read by its words beside the reading of the constitutional court, on fixed facts.
Belgium: Constitution art. 159 (courts apply decrees only so far as they agree with the statutes) beside the power to keep the effects of an annulled
decree. Germany: Basic Law art. 5(2) (limits of free speech by "general laws", youth protection and honour) beside the exception for one law that is
not general; art. 9(3) (measures against the freedom to associate); art. 19(3) (basic rights of "inländische juristische Personen") beside their
extension to companies of other Union states. Austria: annulment of an election if the breach "was of influence" beside "could have been of
influence". Switzerland: Federal Constitution art. 121(3) (loss of the right to stay) beside proportionality.
Each constant is a condition of the clause (true = met). The theorems over all truth values (`preservation`, `historyNeeded`, `proportional`,
`electionDelta`, `integration`, `conditionsBE`) give the exact cases in which the two readings differ; the others are single cases that change one fact.
This compares readings; it does not say which is right. -/
-- True = barred from applying the instrument (not: claimant wins money).
def ban (lawful : Bool) := !lawful
def be (lawful preserved excluded : Bool) := !lawful && (!preserved || excluded)
def effects (lawful preserved excluded : Bool) := !(lawful || (preserved && !excluded))
theorem belgium : ban false = true ∧ be false true false = false ∧
    be false true true = true ∧ be false false false = true := by decide
theorem independentBasis : ∀ l p x, be l p x = effects l p x := by decide
-- If one still calls the result application of the decree, does preserving effects cure illegality?
theorem preservation : ∀ l p x, (ban l != be l p x) = (!l && p && !x) := by decide
-- Permission at the Art 5 gate; qualified youth/honour grounds, material safeguards held separately.
def list5 (general youth honour safeguards : Bool) := (general || youth || honour) && safeguards
def speech (general youth honour special safeguards : Bool) :=
  safeguards && (special || general || honour || youth)
theorem speechCase : list5 false false false true = false ∧
    speech false false false true true = true ∧ speech false false false true false = false := by decide
-- Art 8 outdoor statutory power is cumulative, not an alternative to Art 5.
theorem outdoor : (true && list5 false false false true) = false := by decide
theorem historyException : ∀ g y h n s, speech g y h n s = list5 (g || n) y h s := by decide
theorem historyNeeded : ∀ g y h n s, (speech g y h n s != list5 g y h s) =
    (n && s && !g && !y && !h) := by decide
-- Expulsion required; only specified final robbery convictions, no independent impediments.
def trigger (foreignOffender finalRobbery : Bool) := foreignOffender && finalRobbery
def expel (f r hardship publicPrevails : Bool) := trigger f r && !(hardship && !publicPrevails)
-- Under binding permissive legislation an order is one possible outcome.
def statuteAllows (f r hardship publicPrevails order : Bool) :=
  trigger f r && (order || (hardship && !publicPrevails))
theorem swiss : trigger true true = true ∧ expel true true true false = false ∧
    expel true true true true = true ∧ expel true true false false = true := by decide
theorem discretion : ∀ order, statuteAllows true true true false order = true := by decide
theorem proportional : ∀ f r h p, expel f r h p = (trigger f r && (!h || p)) := by decide
-- Eligibility for the substantive property guarantee; 'scope' includes EU equal treatment duty.
def domestic (home apt : Bool) := home && apt
def eligible (home apt scope link : Bool) := apt && (home || (scope && link))
theorem company : domestic false true = false ∧ eligible false true true true = true ∧
    eligible false true true false = false ∧ eligible false true false true = false := by decide
-- 'also' as one-way implication creates no negative right-holder rule.
theorem floorOnly : ∀ d a u l, domestic d a = true → eligible d a u l = true := by decide
theorem integration : ∀ d a u l, eligible d a u l = (domestic d a || (u && l && a)) := by decide
#print axioms belgium
#print axioms independentBasis
#print axioms preservation
#print axioms speechCase
#print axioms outdoor
#print axioms historyException
#print axioms historyNeeded
#print axioms swiss
#print axioms discretion
#print axioms proportional
#print axioms company
#print axioms floorOnly
#print axioms integration
-- Additional switches: competence is not itself priority; later change is a sensitivity test.
def review (valid saved excepted competence priority : Bool) :=
  !valid && !(saved && !excepted && competence && priority)
theorem legalCertainty : review false true false true false = true ∧
  review false true false true true = false := by decide
def preexisting (shield139 amended : Bool) := shield139 || amended || list5 false false false true
theorem shield : preexisting false false = false ∧ preexisting true false = true ∧
  preexisting false true = true := by decide
-- A narrower hardship finding matters only if it changes the input.
theorem stricter : ∀ h, expel true true h false = !h := by decide
-- One cannot infer a direct order where the provision has no direct effect.
def direct (selfExecuting f r : Bool) := if selfExecuting then some (trigger f r) else none
theorem implementation : direct false true true = none ∧ direct true true true = some true := by decide
#print axioms legalCertainty
#print axioms shield
#print axioms stricter
#print axioms implementation
-- Criminal prosecution dependent on the unlawful measure (Art 12(2)).
def prosecutorial (l p x necessary : Bool) := be l p x || (necessary && !l)
theorem criminalLimit : prosecutorial false true false true = true ∧
  prosecutorial false true false false = false := by decide
#print axioms criminalLimit
-- Constitutional election challenge: test the influence criterion only.
-- Fixed: postal counting safeguard, admissible challenge, no other grounds.
def actualGate (proven actual : Bool) := proven && actual
def riskGate (proven capable : Bool) := capable && proven
theorem election : actualGate true false = false ∧ riskGate true true = true := by decide
theorem electionDelta : ∀ b a c : Bool, (a = true → c = true) →
 (actualGate b a != riskGate b c) = (b && c && !a) := by decide
-- Irregularity affecting verifiability as a kind of influence; capability alone
-- does not imply failed verification without an additional premise.
def integrity (b a lost : Bool) := actualGate b (a || lost)
theorem electionIntegrity : integrity true false true = riskGate true true ∧
 integrity true false false ≠ riskGate true true := by decide
-- Sufficiency alone imposes no negative duty.
theorem sufficient : ∀ b a c : Bool, (a = true → c = true) →
 actualGate b a = true → riskGate b c = true := by decide
#print axioms election
#print axioms electionDelta
#print axioms electionIntegrity
#print axioms sufficient
-- Remedy at the hospital witness. Absence of a bridge gives no answer.
def objection (enforceable sameInstrument : Bool) : Option Bool :=
  if enforceable && sameInstrument then some (ban false) else none
theorem bridge : objection true true ≠ some (be false true false) ∧
  objection false true = none ∧ objection true false = none := by decide
-- At the final robbery witness test actual permissible dispositions, not just a duty bit.
def constitutionAccepts (directDuty sameOrder lost order : Bool) :=
  !(directDuty && sameOrder && lost) || order
def benchAccepts (hardship publicPrevails order : Bool) :=
  order == !(hardship && !publicPrevails)
theorem noJointOrder : ∀ o, (constitutionAccepts true true true o &&
  benchAccepts true false o) = false := by decide
theorem waiverCompatible : ∀ d s l, (constitutionAccepts d s l false &&
  benchAccepts true false false) = !(d && s && l) := by decide
theorem bindingChoice : ∀ h p o, benchAccepts h p o = true →
  statuteAllows true true h p o = true := by decide
-- A second independently sufficient defect can mask a criterion difference.
theorem alternateGround : ∀ other : Bool,
 ((actualGate true false || other) != (riskGate true true || other)) = !other := by decide
-- An extension treated as a textual change needs express revision; otherwise test integration.
def euRoute (textChange express validTransfer : Bool) :=
  eligible false true (validTransfer && (!textChange || express)) true
theorem revision : euRoute true false true = false ∧ euRoute false false true = true ∧
  euRoute false false false = false := by decide
#print axioms bridge
#print axioms noJointOrder
#print axioms waiverCompatible
#print axioms bindingChoice
#print axioms alternateGround
#print axioms revision
-- Reallocate just valid votes; no new ballots, and no use of invalid ballots.
abbrev overtakes (n : Nat) := 2220654 + n > 2251517 - n
theorem swing : 34479 + 41311 = 75790 ∧ 75790 + 1979 = (77769 : Nat) ∧
  15432 ≤ 41311 ∧ overtakes 15432 ∧ ¬ overtakes 15431 ∧ ¬ overtakes 0 ∧
  (2220654 - 34479 + 77769) - (2251517 - 41311) = (53738 : Nat) := by decide
-- A conclusive proxy vs one which is rebuttable by proof of no change.
def inferred (b a c rebutted : Bool) := b && (a || (c && !rebutted))
theorem proxy : (∀ b a c : Bool, (a = true → c = true) →
  inferred b a c false = riskGate b c) ∧
  inferred true false true true ≠ riskGate true true := by decide
-- Restricted scope via a security condition for the loss under paragraph 3.
theorem antecedent : ∀ security order : Bool,
 (constitutionAccepts true true security order && benchAccepts true false order) =
 (!security && !order) := by decide
-- At the company witness: conditional on Art 23 requiring both limits here.
def transferGate (otherConditions votes limits : Bool) :=
 euRoute false false (otherConditions && votes && limits)
theorem limitsGate : ∀ v l, transferGate true v l = (v && l) := by decide
#print axioms swing
#print axioms proxy
#print axioms antecedent
#print axioms limitsGate
-- Reconstruct the valid preservation input from cumulative conditions (BE B.9.3).
def coveredBE (order inPeriod exceptional general timely exempted : Bool) :=
 be false (order && inPeriod && exceptional && general) (timely && exempted)
theorem conditionsBE : ∀ o t e g timely x,
 (ban false != coveredBE o t e g timely x) = (o && t && e && g && !(timely && x)) := by decide
-- This gate concerns the refusal ground, not whether an order can be collaterally reviewed.
theorem equalAccess : ∀ equal assigned : Bool,
 (equal && assigned && !be false true false) = (equal && assigned) ∧
 (equal && assigned && !ban false) = false := by decide
-- For the same viewpoint-selective law: speaker neutrality vs viewpoint neutrality.
def alternateList (formalOnly independentHonour honourPurpose safeguards : Bool) :=
 list5 formalOnly false (independentHonour && honourPurpose) safeguards
theorem alternateSpeech : ∀ f h p : Bool,
 (alternateList f h p true != speech false false false true true) = !(f || (h && p)) := by decide
-- Article 5(2) read only as sufficient, not exhaustive.
theorem speechFloor : ∀ g y h n s, list5 g y h s = true → speech g y h n s = true := by decide
-- Swiss order at fixed robbery facts: Art 190 alone leaves both options under the
-- permissive text; include the narrower judicial construction only when invoked.
def bindingSet (proportionateReading order : Bool) :=
 statuteAllows true true true false order && (!proportionateReading || benchAccepts true false order)
theorem choice190 : ∀ p o, (bindingSet p o && constitutionAccepts true true true o) =
 (!p && o) := by decide
-- Article 9(3) measures: fixed ordinary strike sanction, not emergency action.
-- Is the sanction unlawful? A measure against formation is a different witness.
def sanctionBar (againstFormation coveredStrike unqualified emergency : Bool) :=
 againstFormation || (coveredStrike && (unqualified || emergency))
theorem strikeScope : sanctionBar false true true false = true ∧
 sanctionBar false true false false = false ∧ sanctionBar false true false true = true ∧
 sanctionBar true false false false = true := by decide
#print axioms conditionsBE
#print axioms equalAccess
#print axioms alternateSpeech
#print axioms speechFloor
#print axioms choice190
#print axioms strikeScope
