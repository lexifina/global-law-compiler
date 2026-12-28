import Std
namespace AL
-- Ordinary Assembly only (8 “15 prilli deri në 15 maj”, 9 “një ditë të diel”,
-- “së paku 30 ditësh”, “jo më vonë se 9 muaj”). May Sunday, September term
-- anniversary (Const65 “periudhën zgjedhore më të afërt që i paraprin”).
-- 76 “4 muaj para datës së fillimit”, “brenda 15 ditëve”, “6 muaj përpara”.
structure Schedule where
  mayDay : Nat
  sunday : Bool
  septemberDay : Nat
  noticeMonths : Nat
  decemberDataDay : Nat
  decemberApprovalDay : Nat
  forms : Nat
  party : Nat
  lists : Nat
  reviewHours : Nat
  tallyHours : Nat
  daysAfterAppeals : Nat
-- 71 “100 ditë” 64 “75 ditë” 67 “60 ditë” (days before), 73 “brenda 48 orëve”,
-- 123 “48 orë nga mbërritja e të gjitha tabelave”, 162 “3 ditë nga përfundimi”.
def Schedule.valid (s : Schedule) : Prop :=
  1 ≤ s.mayDay ∧ s.mayDay ≤ 15 ∧ s.sunday = true ∧ 1 ≤ s.septemberDay ∧
  s.septemberDay ≤ 30 ∧ s.mayDay + 30 ≤ 123 + s.septemberDay ∧ s.noticeMonths ≥ 9 ∧
  s.decemberDataDay = 15 ∧ s.decemberDataDay ≤ s.decemberApprovalDay ∧
  s.decemberApprovalDay ≤ s.decemberDataDay + 15 ∧ s.forms ≥ 100 ∧
  s.forms > s.party ∧ s.party ≥ 75 ∧ s.party > s.lists ∧ s.lists ≥ 60 ∧
  s.reviewHours ≤ 48 ∧ s.tallyHours ≤ 48 ∧ s.daysAfterAppeals ≤ 3
-- e.g. calendar of 11 May 2031, prior first sitting 10 September 2027;
-- hypothetical demographics and parties, not the actual election.
def dates : Schedule := ⟨11,true,10,10,15,20,105,90,65,40,24,1⟩
-- 115/2014 1 “qarqe - 12”; 74 “Zona zgjedhore përputhet me territorin e qarkut”.
abbrev County := Fin 12
-- 75 “Numri total i shtetasve ... pjesëtohet me numrin 140”; “duke pjesëtuar
-- numrin e shtetasve ... me numrin mesatar”; Const64 “140 deputetë”.
def people (d : County) := if d.val < 8 then 720000 else 660000
def total := ((List.finRange 12).map people).sum
def seats (d : County) := people d / (total / 140)
-- 75(5) “mandate mbeten pa u shpërndarë”: none, hence no fraction or tie step.
theorem exactDistricts : total = 8400000 ∧ total % 140 = 0 ∧
    ((List.finRange 12).map seats).sum = 140 ∧
    ∀ d, people d % (total / 140) = 0 ∧ (seats d = 11 ∨ seats d = 12) ∧
      750 * 800 ≤ people d := by decide
-- 62 “territori kompakt ... 300 dhe më i madh se 1000”; no special institutions.
-- 44 “listën e vetëm një zone qendre votimi”: unique address (county, centre, row).
abbrev Centre := Fin 750
abbrev Row := Fin 800
abbrev Person := County × Centre × Row
-- Const45 “tetëmbëdhjetë vjeç”; 44 “shtetësinë shqiptare”, “i regjistruar”,
-- “vendbanimin e regjistruar”; 51 “100 vjeç”; Const45 “të paaftë mendërisht”,
-- “dënuar me burgim”; 63/Const69 “pa hequr dorë ... nga detyra”.
structure Resident where
  age : Nat
  citizen : Bool
  civilEntry : Bool
  localAddress : Bool
  incapacity : Bool
  penalHistory : Bool
  publicOffice : Bool
  partyBan : Bool
-- Work in sufficient clean subclass, not claiming that every offence disqualifies.
def clean (r : Resident) : Prop := 18 ≤ r.age ∧ r.age < 100 ∧ r.citizen = true ∧
  r.civilEntry = true ∧ r.localAddress = true ∧ r.incapacity = false ∧
  r.penalHistory = false ∧ r.publicOffice = false ∧ r.partyBan = false
-- ordinary private residents for signers and nominees; reserve other rows for staff
-- (eligible voters, never nominees); rest of population is under 18.
def adult : Resident := ⟨35,true,true,true,false,false,false,false⟩
#print axioms exactDistricts
/-- Control: with 139 seats the same population leaves a remainder, so the division step would not be exact. -/
theorem one_seat_fewer : total % 139 ≠ 0 := by decide
#print axioms one_seat_fewer
end AL
