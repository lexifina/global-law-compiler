import Slates
namespace AL
-- 98 “sipas rendit të përcaktuar në mënyrë të rastësishme nga shorti”:
-- enumerate parties in drawn order. 4 columns x 26 rows, 3 unused cells.
-- 98 “hapësirën e posaçme” separate preference field; 106 “dhe/ose ... shenjën ‘x’”
-- (printed x quoted as “x”). One clear party x; no preference. 117 “vetëm për
-- njërën nga subjektet” vs “nuk është votuar për asnjë”: blanks do not count.
def ballot (p : Party) := (p.val / 26, p.val % 26)
theorem layout (p q : Party) : (ballot p).1 < 4 ∧ (ballot p).2 < 26 ∧
    (ballot p = ballot q → p = q) := by
  simp [ballot, Fin.ext_iff]; omega
-- Each centre's cast papers, indexed by their position among distinct attendees.
-- 97 “një fletë votimi ... duke i shtuar 2 për qind”, 103 “vulën e KQV-së
-- dhe me vulën e kryetarit”; 25 “që dëshiron” no external applications.
structure Poll where
  marked : List Party
  blanks : Nat
  stock : Nat
  officialCoded : Bool
  bothStamps : Bool
  secretSingle : Bool
  openHour : Nat
  closeHour : Nat
  disruptionHours : Nat
  violations : Nat
  disaster : Bool
  irregularBoxes : Nat
  externalApplications : Nat
  timetable : Schedule
  file : Filing
  profile : Resident
-- 11 “7:00 ... 19:00”, 160 “shkelje të ligjit”, “fatkeqësi natyrore”,
-- “nuk ka filluar ... më shumë se pesë orë”; 138 “KUTI TË PARREGULLTA”.
-- Include even negligible violations/disruptive disasters as potential grounds.
def risk (x : Poll) : Prop := x.violations > 0 ∨ x.disaster = true ∨
  x.closeHour ≤ x.openHour ∨ x.disruptionHours > 5 ∨ x.irregularBoxes > 0
-- 161 “kur pavlefshmëria ... ndikon”: relax impact entirely in favour of re-poll.
def turnout (x : Poll) := x.marked.length + x.blanks
def zoneVotes (x : Poll) (p : Party) := 750 * x.marked.count p
def support (x : Poll) (p : Party) := 12 * zoneVotes x p
def validVotes (x : Poll) := 12 * (750 * x.marked.length)
-- One block of like voters replicated across ordinary centres. All the listed
-- rows are local adult citizens. Neither signing nor candidacy binds their vote.
def admissible (x : Poll) : Prop :=
  x.timetable.valid ∧ complete x.file ∧ clean x.profile ∧ (∀ d, room (seats d)) ∧
  300 ≤ 800 ∧ 800 ≤ 1000 ∧ x.stock * 100 = 800 * 102 ∧
  x.officialCoded = true ∧ x.bothStamps = true ∧ x.secretSingle = true ∧
  0 < turnout x ∧ turnout x ≤ 800 ∧ turnout x ≤ x.stock ∧
  x.openHour = 7 ∧ x.closeHour = 19 ∧ x.disruptionHours = 0 ∧
  x.externalApplications = 0 ∧ ¬risk x ∧ ∀ p, zoneVotes x p > 0
-- One attendee per party per centre; everyone else abstains. No blank needed.
def election : Poll := ⟨List.finRange 101,0,816,true,true,true,7,19,0,0,false,0,0,
  dates,papers,adult⟩
theorem tally (p : Party) : election.marked.count p = 1 := by
  have h : (List.finRange 101).Nodup := by decide
  exact h.count_of_mem (List.mem_finRange p)
theorem base : admissible election ∧ validVotes election = 909000 ∧
    ∀ p, support election p = 9000 := by
  have district (d : County) : room (seats d) := by
    rcases (exactDistricts.2.2.2 d).2.1 with h|h <;> rw [h] <;>
      unfold room extent fixed <;> decide
  have positive (p : Party) : zoneVotes election p = 750 := by
    unfold zoneVotes; rw [tally]
  refine ⟨?_, ?_, fun p => by rw [support, positive]⟩
  · have h (p : Party) : zoneVotes election p > 0 := by rw [positive]; decide
    simp only [admissible, district, h, implies_true, and_true]
    simp [election, Schedule.valid, dates, complete, papers, clean, adult, turnout, risk]
  · simp [validVotes, election]
-- 106(3,4) “vetëm për vete”, “pasi kanë votuar të gjithë zgjedhësit”;
-- 36 “7 anëtarë, ku një anëtar ushtron detyrën e sekretarit”.
-- Last seven cast papers from the seven officers, drawn from reserved rows.
def attendee (d : County) (c : Centre) (i : Fin (turnout election)) : Person :=
  (d,c,⟨if i.val < 94 then i.val else 790 + (i.val - 94), by
    have h : i.val < 101 := by simpa [turnout,election] using i.isLt
    split <;> omega⟩)
theorem distinctVotes (d e : County) (c f : Centre) (i j : Fin (turnout election))
    (eq : attendee d c i = attendee e f j) : d=e ∧ c=f ∧ i=j := by
  simp [attendee, Prod.ext_iff, Fin.ext_iff] at eq ⊢
  split at eq <;> split at eq <;> omega
#print axioms distinctVotes
#print axioms layout
#print axioms tally
#print axioms base
end AL
