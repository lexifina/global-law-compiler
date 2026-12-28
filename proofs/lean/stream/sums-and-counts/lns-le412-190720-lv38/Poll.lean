import Base
namespace LV
-- §17 “no pulksten 8.00 līdz 20.00 oktobra pirmajā sestdienā”; Satversme 11,14,48,49
-- Ordinary cycle, Saturday 3 October 2026; not recalled or dissolution.
-- §8 “līdz veselo skaitļu summa ir vienāda ar 100” so no rounding or lottery here.
def regular (f : Facts) := !(f.dissolution || f.recalled) && decide (f.month=10 ∧ f.day=3 ∧
  f.weekday=6 ∧ 8 ≤ f.hour ∧ f.hour < 20 ∧ 145 ≤ f.publication ∧
  5*f.electors=100*unit f ∧ 0 < unit f ∧ f.electors=quota f*unit f ∧ 5*quota f=100)
-- §20 “derīgu personu apliecinošu dokumentu”; §22 “nav atzīmes”, “Vēlētājs parakstās”,
-- §23 “vienu vēlēšanu zīmi”, “negrozītu (bez atzīmēm)”, “aploksni aizlīmē”.
-- §31(5) “saplēstas”, “nav apzīmogotas”, “nosaukums un ievēlējamās Saeimas kārtas numurs”.
def goodEnvelope (f : Facts) := f.closedEnv && f.stamp && f.properLabel && !f.torn
-- §§32–33 “viena attiecīgā apgabala vēlēšanu zīme”, “tukšās vēlēšanu aploksnes”,
-- “sagrupē pēc kandidātu sarakstu nosaukumiem”. Local paper unmarked = one list vote;
-- empty envelope contributes to denominator only. No empties used for admissibility.
def casting (f : Facts) (p : Party) (i : Nat) : Option Party :=
  if i < f.votes p then some p else none
-- Each called-up supporter i < votes p gets all 21 papers and deposits just p's.
-- Thus the size of p's block counts EXACTLY its votes, not scores assigned by fiat.
theorem contributes (f : Facts) (p q : Party) (i : Nat) :
    casting f p i = some q ↔ i < f.votes p ∧ p=q := by
  unfold casting; split <;> simp_all <;> omega
-- §§31(7),38 “derīgo vēlēšanu aplokšņu kopskaits”, “kopā pa visu Latviju”.
def turnout (f : Facts) := ((List.finRange 21).map f.votes).sum + f.blanks
def valid (f : Facts) := if goodEnvelope f then 5*turnout f else 0
def support (f : Facts) (p : Party) := if goodEnvelope f then 5*f.votes p else 0
-- TP16 “skaita manuāli”; CEC law 12 “pārkāpumi un tie ietekmējuši ... rezultātus”,
-- §52¹ “notiesājošu spriedumu”; no violation, mail, duplicate, replacement, challenge or recount.
-- Unused residents outside the 21 member blocks abstain; no blank voters needed.
def base (f : Facts) := regular f && filing26 f && f.idShown && f.checkedFresh && f.signed &&
  goodEnvelope f && f.manual && !(f.offence || f.materialBreach) && decide (f.blanks=0 ∧
  21*f.members ≤ f.electors ∧ turnout f ≤ f.electors) &&
  (List.finRange 21).all (fun p => decide (0 < f.votes p ∧ f.votes p ≤ f.members))
def example26 : Facts := {
  electors := 300000, publication := 150, month := 10, day := 3, weekday := 6, hour := 12
  dissolution := false, recalled := false, foundedYears := 3, rollMonths := 3, fileBefore := 100
  wages := 6, members := 1100, nominees := 20, programme := 2000, age := 38
  citizen := true, fullRights := true, registered := true, authorised := true, signature := true
  application := true, paymentRecord := true, consent := true, manifesto := true
  declaration := true, language := true, particulars := true, ward := false, jailed := false
  intentional := false, uncleared := false, atrocious := false, medical := false
  foreignAgent := false, sovietStaff := false, active91 := false, ban := false
  conflictingJob := false, dead := false, idShown := true, checkedFresh := true, signed := true
  closedEnv := true, stamp := true, properLabel := true, torn := false, manual := true
  offence := false, materialBreach := false, votes := fun p => 1000+p.val, blanks := 0 }
theorem reachable : base example26 = true ∧ valid example26 = 106050 ∧ quota example26 = 20 := by
  decide +kernel
/-- Control: supporters who outnumber the party members on whom the blocks rest are refused. -/
theorem overfull_control : base { example26 with votes := fun p => 2000+p.val } = false := by decide +kernel
end LV
