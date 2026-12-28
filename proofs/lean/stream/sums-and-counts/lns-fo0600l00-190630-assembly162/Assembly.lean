-- proof-id: pf-61178bd7e8ec
import Voting
import WllLemmas.NoRecipient
import WllLemmas.AwardExact
namespace AL
-- 162(2-4) “përkrah tyre subjektin, të cilit i përket herësi përkatës”,
-- “Renditja vazhdon derisa të renditen aq herës sa është numri i mandateve”.
-- Project every final selected quotient to its owner, including a last-place
-- tie after higher-vote priority or public lot (“përcaktohet me short”).
-- Permit EVERY order, repetition, divisor/rounding and tie choice; impossibility
-- in this superset suffices. No voter-proposed candidate in the subject type.
def full (d : County) (owners : List Party) := owners.length = seats d
-- 162(5) “përfiton një numër mandatesh të barabartë me numrin e herësve”.
def awards (owners : List Party) (won : Party → Nat) := ∀ p, won p = owners.count p
-- 162(1) amended 81:8 “përjashtohen ... partitë politike ose koalicionet që
-- kanë marrë më pak se 1 për qind të votave të vlefshme në shkallë vendi”.
def exclusion (x : Poll) (won : Party → Nat) :=
  ∀ p, 100 * support x p < validVotes x → won p = 0
-- 163 “pas përfundimit ... sipas nenit 162”, 164 “Mandati ... i fituar”:
-- winners and vacancy mechanisms only after the party award. 161 even allows
-- any potential invalidity here as an escape; no such centre in the witness.
def route (x : Poll) (d : County) (owners : List Party) (won : Party → Nat) :=
  risk x ∨ (full d owners ∧ awards owners won ∧ exclusion x won)
theorem noRoute (x : Poll) (ok : admissible x) (cap : Nat)
    (bound : ∀ p, support x p ≤ cap) (small : 100*cap < validVotes x)
    (d : County) (owners : List Party) (won : Party → Nat) : ¬ route x d owners won := by
  intro r
  rcases r with run | ⟨len, counts, gate⟩
  · unfold admissible at ok; simp [run] at ok
  have pos : 0 < owners.length := by
    unfold full at len
    have := (exactDistricts.2.2.2 d).2.1; omega
  apply WllLemmas.NoRecipient.impossible (support x) (validVotes x) 100 1 cap bound
    (by simpa using small) owners pos
  intro p hp
  have c : 0 < owners.count p := List.count_pos_iff.mpr hp
  have g := gate p
  have w := counts p
  omega
theorem collision : admissible election ∧
    ∀ d owners won, ¬ route election d owners won := by
  exact ⟨base.1, noRoute election base.1 9000 (fun p => by rw [base.2.2 p]; decide)
    (by rw [base.2.1]; decide)⟩
#print axioms noRoute
#print axioms collision
/-- Exact, every poll without a ground for a re-run: a county's seats can be awarded iff some party has one per cent. -/
theorem route_iff (x : Poll) (safe : ¬ risk x) (d : County) :
    (∃ owners won, route x d owners won) ↔ ∃ p, validVotes x ≤ 100 * support x p := by
  have pos : 0 < seats d := by have := (exactDistricts.2.2.2 d).2.1; omega
  constructor
  · rintro ⟨owners, won, r⟩
    obtain ⟨len, counts, gate⟩ := r.resolve_left safe
    unfold full at len
    match owners, len with
    | [], len => simp at len; omega
    | p :: rest, _ =>
      refine ⟨p, Nat.le_of_not_lt fun low => ?_⟩
      have a := gate p low
      have b := counts p
      rw [a, List.count_cons_self] at b; omega
  · rintro ⟨p, hp⟩
    refine ⟨List.replicate (seats d) p, fun q => (List.replicate (seats d) p).count q, .inr ⟨by simp [full], fun _ => rfl, ?_⟩⟩
    intro q low
    refine List.count_eq_zero.2 fun m => ?_
    rw [List.eq_of_mem_replicate m] at low; omega
/-- Exact for parties with the same number of votes: they reach one per cent iff there are at most 100 of them. The
planted fault is one party fewer than in `election`. -/
theorem equal_iff (n v : Nat) (hv : 0 < v) : WllLemmas.ShareGate.passes 1 100 (n * v) v ↔ n ≤ 100 := by
  rw [WllLemmas.AwardExact.equal_passes_iff 1 100 n v hv, Nat.one_mul]
end AL
#print axioms AL.equal_iff
#print axioms AL.route_iff
