import WllLemmas.NoRecipient
namespace Land
-- S=SächsWahlG, N=NRW LWahlG. Restricted regular Sunday elections only.
inductive State where | N | S deriving DecidableEq
open State
-- N §13 “128 Wahlkreise”; S §1 “60 nach Kreiswahlvorschlägen”
def districts : State → Nat | N => 128 | S => 60
-- N §§1–4 “das sechzehnte Lebensjahr”, “seit mindestens drei Monaten”;
-- S §§11–15 “seit mindestens zwölf Monaten”, “infolge Richterspruchs”.
-- Uniform minima over all actors from meeting to election, months of main residence.
structure Population where
  age : Nat
  months : Nat
  german : Bool
  lostVote : Bool
  lostOffice : Bool
  lostEligibility : Bool
  ownRoll : Bool
-- Full month sufficient for N “seit dem 16. Tag”; own roll only, no certificates.
def voter (s : State) (p : Population) := p.german && !p.lostVote && p.ownRoll &&
  decide (p.age ≥ (if s = N then 16 else 18) ∧ p.months ≥ (if s = N then 1 else 3))
def candidate (s : State) (p : Population) := voter s p && !p.lostOffice && !p.lostEligibility &&
  decide (18 ≤ p.age ∧ (if s = N then 3 else 12) ≤ p.months)
-- PartG §2 “dauernd oder für längere Zeit”, “sechs Jahre lang”, “in der Mehrheit Ausländer”.
-- New, unrelated all-natural German memberships/boards, party seat AND management here.
structure PartyFacts where
  years : Nat
  home : Bool
  visible : Bool
  organised : Bool
  longTermLandtagGoal : Bool
  reports : Nat
  bans : Nat
-- N §17a / S §18 “mindestens drei Mitgliedern”, “Parteieigenschaft festgestellt”.
-- Each has exactly one three-person board; all sign including chair. Days before poll, noon.
-- N §18 “in geheimer Wahl”, “vorschlagsberechtigt”, “Niederschrift”; S §21
-- “in geheimer Wahl mit Stimmzetteln”; N §19 “schriftlich”, S §20 “unwiderruflich”.
-- Max deficits over all meetings and forms, not assumed acceptance by an authority.
structure Papers where
  absentInvitations : Nat
  nonmembers : Nat
  doubleMembers : Nat
  deniedProposalsOrSpeeches : Nat
  nonsecretSelectionsOrRanks : Nat
  missingConsentsOrCertificates : Nat
  missingMinutesOrOaths : Nat
  missingProgramOrStatutes : Nat
  incompleteTrustContacts : Nat
  deriving DecidableEq
structure Filing where
  papers : Papers
  pop : Population
  party : PartyFacts
  month : Nat
  meeting : Nat
  notice : Nat
  recognition : Nat
  signing : Nat
  delivery : Nat
  decision : Nat
  published : Nat
  boardHands : Nat
  localHands : Nat
  listPerDistrict : Nat
  rows : Nat
  names : Nat
  minutesWitnesses : Nat
  objections : Nat
-- N Art34 “letzten Vierteljahr”, §7; S §16 “frühestens 58, spätestens 60 Monate”.
-- Govt appointed Sunday with presidium agreement; month measured continuously at a point
-- inside month 59. Meetings in month 54; 4 intervening full months before poll minimum.
-- N §18 “innerhalb der letzten 15 Monate”; S §21 “frühestens vier Jahre”.
def calendar (s : State) (f : Filing) : Bool := decide (
  58 ≤ f.month ∧ f.month < 60 ∧ (if s = N then 45 else 48) ≤ f.meeting ∧
  f.meeting + 5 ≤ f.month ∧ f.notice < 4*28 ∧ f.notice ≥ (if s = N then 97 else 90) ∧
  f.notice > f.recognition ∧ f.recognition ≥ (if s = N then 79 else 72) ∧
  f.recognition > f.signing ∧ f.signing > f.delivery ∧
  f.delivery ≥ (if s = N then 69 else 66) ∧ f.delivery > f.decision ∧
  f.decision = 58 ∧ f.decision > f.published ∧ f.published ≥ (if s = N then 50 else 48))
-- N §§19–22 “mindestens 200”, “mindestens 2000”; S §§19–28 “mindestens 100”,
-- “mindestens 1 000”; orders N §§23,28 S §§30,30a,35. No challenged or amended papers.
-- Each district has a separate numbered block of 300 members per party. First localHands
-- sign its local proposal if any, NEXT listPerDistrict sign its list. Others for offices.
-- Independent names and full declarations, minutes, oaths and documentary proofs as in Facts.md.
def admitted (s : State) (f : Filing) : Bool :=
  decide (f.papers = ⟨0,0,0,0,0,0,0,0,0⟩) && candidate s f.pop && calendar s f &&
  f.party.home && f.party.visible && f.party.organised && f.party.longTermLandtagGoal &&
  decide (0 < f.party.years ∧ f.party.years < 6 ∧ f.party.reports ≥ f.party.years ∧
   f.party.bans = 0 ∧ f.boardHands = 3 ∧ f.minutesWitnesses = 2 ∧ f.objections = 0 ∧
   f.localHands ≥ (if s = N then 200 else 100) ∧
   districts s * f.listPerDistrict ≥ (if s = N then 2000 else 1000) ∧
   f.localHands + f.listPerDistrict + 20 ≤ 300 ∧ 5 ≤ f.names ∧ f.names ≤ 4 * districts s)
-- One independent set of facts, not an assumption that lists qualify for awards.
def filed : Filing := ⟨⟨0,0,0,0,0,0,0,0,0⟩,⟨30,120,true,false,false,false,true⟩, ⟨2,true,true,true,true,2,0⟩,
  59,54,108,86,80,72,58,51,3,200,40,60,182,2,0⟩
end Land
