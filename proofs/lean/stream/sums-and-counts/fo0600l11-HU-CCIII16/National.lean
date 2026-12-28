-- proof-id: pf-6d4b36fc630d
import WllLemmas.NoRecipient
namespace National
-- §§3,4 'Százhat', 'megközelítően azonos'; Annex 1 Budapest then counties.
-- Annex 2 'Székhelye', 'Területe': plan.py derives precincts outside seat in annex order
-- and sizes of split noncapital places ('meghaladja ... átlagos számát'). Stable rolls.
def counties := [4,6,4,7,4,5,5,6,3,4,3,2,14,4,6,3,3,4,3]
def districts := 16 + counties.sum
def outside := [72,21,12,12,12,36,24,24,36,12,0,12,12,24,12,24,5,17,103,173,12,5,28,23,22,24,9,17,19,26,5,5,70,81,97,41,53,0,16,21,20,10,22,28,10,34,3,33,74,31,38,0,0,15,40,14,9,26,55,37,13,19,20,22,4,29,40,46,83,2,8,18,26,4,6,15,6,18,3,23,18,17,9,25,76,71,70,0,20,42,87,43,32,16,57,33,11,76,126,24,44,59,86,75,99,81]
-- Ve §§77,78,292 'mintegy hatszáz', 'nem lehet a 78. § szerint kijelölt': two distinct boxes.
def MapOK : Prop := districts = 106 ∧ outside.length = districts ∧
  outside.all (fun x => x+2 ≤ 180 && x+(180-x) == 180) ∧
  [338,343,350,344,328,324,525,340].all (fun x => 180 < x)
-- §§5,7,8,9 'független jelöltként', 'csak egy', 'nemzetiségi listát állíthat':
-- one independent per district plus one nominee of each ordinary registered party;
-- no joint filings, no minority filings or roll entries. Eligible distinct resident adults.
structure Poll where
  k : Nat
  signs : Nat
  names : Nat
  call : Nat
  org : Nat
  sheets : Nat
  direct : Nat
  filing : Nat
  approved : Nat
  localDay : Nat
  due : Nat
  turnout : Nat
  party : Nat
  single : Nat
  winner : Nat
  blankList : Nat
  blankDirect : Nat
-- Ve §§6,119,121,127,132 'hetvenedik és kilencvenedik', 'hatvankilencedik napot követően',
-- 'ötvenedik napon', 'negyedik napon'; days before ordinary lawful Sunday; no appeals.
-- Ve §§252–254 'harminchetedik', 'harminchatodik', 'második napon'; proper declarations,
-- valid checked sheets, no cancellation; §§294,296 after: 'hatodik', 'tizenkilencedik'.
def Dates (p : Poll) : Prop := 70 < p.call ∧ p.call < 90 ∧ p.org < 69 ∧
  p.sheets+8 ≤ p.org ∧ p.sheets ≤ 50 ∧ p.direct < p.sheets ∧ 37 ≤ p.direct ∧
  p.filing+8 ≤ p.direct ∧ 36 ≤ p.filing ∧ p.approved+2 = p.filing ∧
  p.localDay = 6 ∧ p.due = 19
-- §§6,8 'legalább ötszáz', 'legalább tizennégy megyében és a fővárosban',
-- 'legalább hetvenegy', 'legfeljebb háromszor'; all districts incl Budapest.
-- Disjoint signer blocks and names even placing every list candidate in one district.
def Field (p : Poll) : Prop := 0 < p.k ∧ 500 ≤ p.signs ∧
  (p.k+1)*(p.signs+1)+p.k*p.names ≤ 180*600 ∧ 71 ≤ districts ∧
  14 ≤ (counties.filter (· > 0)).length ∧ 93 ≤ p.names ∧ p.names ≤ 3*93
-- §§11–13 'egyfordulós', 'egy pártlistára', 'legtöbb érvényes'; Ve §§186,193,257
-- 'egy egyéni választókerületi szavazólapot és egy pártlistás szavazólapot':
-- same attendees in consecutive single-cross blocks on each paper plus invalid blanks.
-- §19 'egyenlő szavazatszámmal'; Ve §258/A 'száz vagy annál kevesebb' before/after mixing.
def Cast (p : Poll) : Prop := 0 < p.party ∧ 0 < p.single ∧ p.turnout ≤ 600 ∧
  p.k*p.party+p.blankList = p.turnout ∧ p.k*p.single+p.winner+p.blankDirect = p.turnout ∧
  179*p.single+100 < 179*p.winner ∧ 180*p.single+100 < 180*p.winner
def Base (p : Poll) := MapOK ∧ Dates p ∧ Field p ∧ Cast p
def poll : Poll := ⟨21,500,93,80,68,50,45,36,34,6,19,525,25,15,210,0,0⟩
theorem reachable : Base poll := by unfold Base Dates Field Cast MapOK; decide
-- §§14,15,16a 'összes érvényes szavazat', 'mandátumszerzésre jogosult párt':
-- losing fragments added only AFTER qualification; independent surplus has no party.
def raw (p : Poll) := districts * 180 * p.party
def total (p : Poll) := p.k * raw p
def counted (p : Poll) := if 5*total p ≤ 100*raw p then raw p + districts*180*p.single else 0
example : raw poll = 477000 ∧ total poll = 10017000 ∧ counted poll = 0 := by decide
-- §3 'kilencvenhárom'; §16e 'egy adott nemzetiségi lista': none, even if quota zero.
-- §16gb 'míg az összes mandátum kiosztásra nem kerül'; relax all order/tie constraints.
-- §§17,20 'kevesebb jelölt', 'nincs több jelölt': no deletions or exhaustion through 93.
def Full (p : Poll) (a : List (Fin p.k)) : Prop := a.length = 93
-- §16fa 'a 14. § (1) és (2) bekezdése alapján'; §14(1) 'legalább öt százalékát'.
def Gate (p : Poll) (a : List (Fin p.k)) : Prop := ∀ _i ∈ a, 5*total p ≤ 100*raw p
/-- Only one vote for each party is used, no date, signature or name. -/
theorem conflict_any (p : Poll) (votes : 0 < p.party) (many : 20 < p.k) (a : List (Fin p.k))
    (full : Full p a) (gate : Gate p a) : False := by
  have pos : 0 < raw p := Nat.mul_pos (by decide) votes
  have low := Nat.mul_lt_mul_of_pos_right many pos
  unfold Full at full
  apply WllLemmas.NoRecipient.impossible (fun _ => raw p) (total p) 100 5 (raw p)
    (fun _ => Nat.le_refl _) _ a (by omega) gate
  unfold total
  omega
theorem conflict (p : Poll) (ok : Base p) (many : 20 < p.k) (a : List (Fin p.k))
    (full : Full p a) (gate : Gate p a) : False := conflict_any p ok.2.2.2.1 many a full gate
theorem noResult (a : List (Fin poll.k)) : ¬ (Full poll a ∧ Gate poll a) :=
  fun h => conflict poll reachable (by decide) a h.1 h.2
#print axioms reachable
#print axioms conflict
#print axioms noResult
/-- Exact, every poll of this kind, lawful or not: the 93 seats can be given iff there is a party and either there are at
most 20 or none has a vote. -/
theorem full_any_iff (p : Poll) : (∃ a, Full p a ∧ Gate p a) ↔ 0 < p.k ∧ (p.k ≤ 20 ∨ p.party = 0) := by
  constructor
  · rintro ⟨a, f, g⟩
    refine ⟨?_, ?_⟩
    · cases a with
      | nil => cases f
      | cons x _ => exact Nat.lt_of_le_of_lt (Nat.zero_le _) x.isLt
    · by_cases z : p.party = 0
      · exact .inr z
      · exact .inl (Nat.le_of_not_lt fun many => conflict_any p (Nat.pos_of_ne_zero z) many a f g)
  · rintro ⟨k, h⟩
    refine ⟨List.replicate 93 ⟨0, k⟩, List.length_replicate, fun _ _ => ?_⟩
    unfold total
    rcases h with few | z
    · have := Nat.mul_le_mul_right (raw p) few
      omega
    · simp [raw, z]
/-- Exact, every lawful poll of this kind: the 93 seats can be given iff there are at most 20 parties. The planted fault
is one party fewer than in `poll`. -/
theorem full_iff (p : Poll) (ok : Base p) : (∃ a, Full p a ∧ Gate p a) ↔ p.k ≤ 20 := by
  have h1 := ok.2.2.2.1; have h2 := ok.2.2.1.1
  rw [full_any_iff]; omega
end National
#print axioms National.full_iff
