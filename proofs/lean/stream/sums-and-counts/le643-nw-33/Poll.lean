import Filings
namespace Land
open State
-- N §24/S §29 “die Namen der ersten fünf”; orders §29 “übersichtlich” / §39
-- “mindestens 21 x 29,7 cm”. Each party is its alphabetical row; only two have
-- an entry on the district side. N §15 “2500 Einwohner”.
abbrev Party := Fin 60
structure Poll where
  f : Filing
  -- N §7 “8 bis 18 Uhr”, S §16 “8.00 Uhr und 18.00 Uhr”.
  earliest : Nat
  latest : Nat
  -- N §30 / S §38 “nicht amtlich”, “einen Zusatz”, “den Willen”.
  unofficialOrWrongDistrict : Nat
  ambiguousOrExtra : Nat
  widthMM : Nat
  heightMM : Nat
  residentsPerPrecinct : Nat
  left : Nat
  right : Nat
  stay : Nat
  missed : Nat
  deaths : Nat
  invalidations : Nat
  departures : Nat
-- N §§26,30 / S §§4,34,38 “zwei Stimmen”, “keine Kennzeichnung”.
-- Per (district,list) block: left copies of (first nominee,list), right copies
-- of (other nominee,list), stay nonvoters. No partial or blank paper in this type.
def perList (p : Poll) := p.left + p.right
def votes (s : State) (p : Poll) (_a : Party) := districts s * perList p
def valid (s : State) (p : Poll) := 60 * (districts s * perList p)
-- N §§36–39 / S §§42–43,47 “Nachwahl”, “Wiederholungswahl”: all districts poll,
-- no death, departure, ban or invalidation. 120 mixed precincts (150 participating voters each).
def regular (s : State) (p : Poll) := admitted s p.f && decide (
  p.earliest ≥ 8 ∧ p.earliest ≤ p.latest ∧ p.latest < 18 ∧
  p.unofficialOrWrongDistrict + p.ambiguousOrExtra = 0 ∧ p.f.rows = 60 ∧ p.widthMM ≥ 600 ∧ p.heightMM ≥ 50 + 20*p.f.rows ∧
  150 ≤ p.residentsPerPrecinct ∧ p.residentsPerPrecinct ≤ 2500 ∧
  perList p + p.stay = 300 ∧ 0 < p.right ∧ p.right < p.left ∧
  p.missed + p.deaths + p.invalidations + p.departures = 0)
-- N §32 “die meisten Stimmen”; S §5 “die meisten Stimmen”. District d has
-- party d mod 60 and the next cyclic party only. No duplicate nomination.
def first (d : Nat) : Party := ⟨d%60, Nat.mod_lt _ (by decide)⟩
def other (d : Nat) : Party := first (d+1)
theorem separate (d : Nat) : first d ≠ other d := by
  intro h
  have := congrArg Fin.val h
  simp [other, first] at this
  omega
-- Each of 60 blocks contributes left or right first marks; strict winner avoids lots.
def winner (p : Poll) (d : Nat) (a : Party) :=
  (a = first d ∧ 60*p.right < 60*p.left) ∨ (a = other d ∧ 60*p.left < 60*p.right)
/-- More first marks on the left than on the right are enough. -/
theorem plurality_any {p : Poll} (h : p.right < p.left) (d : Nat) (a : Party) :
    winner p d a ↔ a = first d := by
  unfold winner
  have l : 60*p.right < 60*p.left := by omega
  simp [l, Nat.not_lt_of_ge (Nat.le_of_lt l)]
theorem plurality {s p} (h : regular s p = true) (d : Nat) (a : Party) :
    winner p d a ↔ a = first d := plurality_any (by simp [regular] at h; omega) d a
-- N §33(2) “Gesamtzahl der Zweitstimmen”; S §6(1) “gültigen Listenstimmen”.
-- No first vote for any candidate lacking a corresponding list.
theorem positive {s p} (h : regular s p = true) : 0 < districts s * perList p := by
  simp [regular] at h
  apply Nat.mul_pos
  · cases s <;> decide
  · unfold perList; omega
-- Concrete ordinary election, before any seat calculation.
def election : Poll := ⟨filed,8,17,0,0,650,1300,1200,200,100,0,0,0,0,0⟩
theorem base (s : State) : regular s election = true := by cases s <;> decide
theorem contested (s : State) (d : Fin (districts s)) :
    first d ≠ other d ∧ winner election d (first d) ∧
    ∀ a : Party, 0 < votes s election a :=
  ⟨separate _, (plurality (base s) _ _).mpr rfl, fun _ => positive (base s)⟩
/-- Control: with as many second marks as first ones the poll is refused, and nobody wins a district. -/
theorem tie_control (s : State) : regular s { election with left := 150, right := 150 } = false ∧
    ∀ d a, ¬ winner { election with left := 150, right := 150 } d a := by
  refine ⟨by cases s <;> decide, fun d a => ?_⟩
  simp [winner]
end Land
#print axioms Land.base
#print axioms Land.contested
#print axioms Land.tie_control
