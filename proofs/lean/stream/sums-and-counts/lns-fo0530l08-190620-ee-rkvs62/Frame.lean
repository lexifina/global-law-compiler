import Std
namespace RK
-- RKVS §6 “12-s mitmemandaadilises valimisringkonnas”; 21 parties chosen, not mandated.
abbrev District := Fin 12
abbrev Party := Fin 21
-- One candidate per party in each district plus one independent. Identified by
-- district × Option Party, so no dual candidacy. §§27,29 “ainult ühes valimisringkonnas”
abbrev Candidate := District × Option Party
-- §32 “algavad 101-st ... pärast erakondade kandidaatidele”; one possible draw.
def number (c : Candidate) : Nat := match c.2 with
 | some p => 101 + p.val * 12 + c.1.val
 | none => 353 + c.1.val
theorem unique (x y : Candidate) (e : number x = number y) : x = y := by
  rcases x with ⟨d, _ | p⟩ <;> rcases y with ⟨f, _ | q⟩ <;>
    simp only [number] at e <;> simp [Fin.ext_iff] <;> (try constructor) <;> omega
-- Uniform profile; unchanged roll. Indexed voters (district, local serial).
structure Profile where
  citizens : Bool
  age : Nat
  incapacitated : Bool
  jailed : Bool
  military : Bool
  publicOffice : Bool
  membersPerDistrict : Nat
  partyDays : Nat
  reps : Nat
  noticeBefore : Nat
  paidBefore : Nat
  filingBefore : Nat
  registrationBefore : Nat
  documents : Bool
  wageUnitsEach : Nat
  death : Bool
  withdraw : Bool
  hour : Nat
  stamps : Nat
  otherDefect : Bool
  materialBreach : Bool
  suspended : Bool
  roll : District → Nat
  papers : District → Nat
  listVotes : District → Nat -- each party, disjoint blocks
  personal : District → Nat -- independent
  blank : District → Nat -- empty with no discernible intent
-- §§4,22 “Eesti kodanikul ... 18-aastaseks”, “teovõimetuks”, “kannab vanglakaristust”
def voter (s : Profile) := s.citizens = true ∧ 18 ≤ s.age ∧ s.incapacitated = false ∧ s.jailed = false
-- §4 “21-aastaseks”, “tegevväelane”; civilians, age lower bound already at filing.
def eligible (s : Profile) := voter s ∧ 21 ≤ s.age ∧ s.military = false
-- EKS §§5,6 “ainult ühte”, “vähemalt 500 liiget”; party p owns block
-- [p*m,(p+1)*m), first member runs; independent at 21*m. No excluded offices.
-- §26 “hiljemalt 90 päeva”, “kuni kaks isikut”; §29 “mõlemas nimekirjas”:
-- each party's national order is district order; singleton district lists.
def organisation (s : Profile) := eligible s ∧ s.publicOffice = false ∧
  500 ≤ 12*s.membersPerDistrict ∧ 90 ≤ s.partyDays ∧ 1 ≤ s.reps ∧ s.reps ≤ 2
-- §2 “vähemalt kolm kuud”; ordinary first Sunday 7 Mar 2027 after 2023.
-- Call 2 Nov 2026, apportion Nov 10, opens Nov 11 (116 days before).
-- §§26–32 “pärast ... teatise”, “enne ... esitamist”, “kuutasu alammäär”,
-- “45. päeval kell 18.00”, “hiljemalt 40. päeval”; noon filing.
-- documents = complete written founding and membership records, own-name notice,
-- authorised delivery, both signed lists, applications, payment copies, signed
-- declarations with all eight data fields; independents self-file §30(4).
def filed (s : Profile) := organisation s ∧ s.documents = true ∧
  s.noticeBefore ≤ s.partyDays ∧ s.filingBefore < s.noticeBefore ∧
  s.filingBefore < s.paidBefore ∧ s.wageUnitsEach = 1 ∧
  s.filingBefore ≤ 116 ∧ 45 ≤ s.filingBefore ∧
  40 ≤ s.registrationBefore ∧ s.registrationBefore < 45
-- §32(5), §62(9) “loobub ... sureb”; no deaths, cancellation or foreign ballots.
def running (s : Profile) := filed s ∧ s.death = false ∧ s.withdraw = false
-- §§1,37–39,57 “üks hääl”, “9.00 ... 20.00”, “kaht jäljendit”,
-- “ühe ... kandidaadi registreerimisnumbri”; serials [0,21*l) in l-sized
-- blocks for party candidates, then independent, blank, then abstentions.
-- No other defect = identified, signed, local, secret, exact legible uncorrected
-- single local number on each marked paper, no advance/electronic voting.
def marked (s : Profile) := 9 ≤ s.hour ∧ s.hour < 20 ∧ s.stamps = 2 ∧ s.otherDefect = false
def castCount (s : Profile) (d : District) := 21*s.listVotes d + s.personal d + s.blank d
-- §57(7)-(8) “kuid valija tahe on üheselt arusaadav” not an empty paper.
def valid (s : Profile) (d : District) := castCount s d - s.blank d
end RK
