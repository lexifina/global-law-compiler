-- proof-id: pf-b21916262b0b
import WllLemmas.AwardExact
import WllLemmas.WeakGate

/-!
RDLN-U (19 Dec 2026). United Kingdom, Greater London Authority Act 1999, s. 2(2) and Schedule 2,
paras 6-8 (London members of the London Assembly). s. 2(2): the Assembly "shall consist of twenty five
members", eleven of them London members. Sch. 2 para 7(1): a registered party or individual candidate whose
London votes are "not more than 5 per cent" of all London votes gets none of the London seats, and para 7(2)
leaves it out of account in para 8, which allocates every London seat to the party or candidate with the
highest London figure. Model: any allocation of S London seats (any order, recalculation, tie, lot, list
exhaustion or disregarded candidate) is a list of (recipient, seats) pairs summing to S, positive only for
recipients above 5 per cent.
-/

open WllLemmas.ShareGate WllLemmas.QuotaFloor WllLemmas.AwardExact

namespace RDLNU.GB

/-- Weak gate ("not more than num/den"): `den * v ≤ num * T` for every list gives `den * Σ ≤ length * T`. -/
theorem weak_sum (c T : Nat) : ∀ vs : List Nat, (∀ v ∈ vs, c * v ≤ T) → c * vs.sum ≤ vs.length * T :=
  WllLemmas.WeakGate.weak_sum c T

/-- Some poll of n ≥ 1 recipients leaves every one at or below num/den iff den ≤ num * n. -/
theorem weakFail_reachable_iff (num den n : Nat) (hn : 0 < n) :
    (∃ vs : List Nat, vs.length = n ∧ 0 < vs.sum ∧ ∀ v ∈ vs, den * v ≤ num * vs.sum) ↔ den ≤ num * n :=
  WllLemmas.WeakGate.weakFail_reachable_iff num den n hn

/-- A London poll: the London votes of each registered party and individual candidate (by index). -/
structure Poll where
  votes : List Nat

def Poll.n (p : Poll) : Nat := p.votes.length
def Poll.V (p : Poll) : Nat := p.votes.sum
def vote (p : Poll) (i : Nat) : Nat := p.votes.getD i 0

/-- Sch. 2 para 7(1): London votes not more than 5 per cent of all London votes polled. -/
def excluded (p : Poll) (i : Nat) : Prop := 100 * vote p i ≤ 5 * p.V

/-- Any allocation of S London seats under para 8 respecting para 7. -/
def Allocation (p : Poll) (S : Nat) (ps : List (Nat × Nat)) : Prop :=
  (∀ e ∈ ps, e.1 < p.n) ∧ Award (fun i => ¬ excluded p i) ps S

theorem no_allocation (p : Poll) (S : Nat) (hS : 0 < S) (none : ∀ i < p.n, excluded p i) :
    ¬ ∃ ps, Allocation p S ps := by
  rintro ⟨ps, hlt, haw⟩
  exact no_award _ ps S hS (fun e he hne => hne (none e.1 (hlt e he))) haw

/-- Every recipient can be at or below 5 per cent exactly when 20 or more stand. -/
theorem all_excluded_exact (n : Nat) :
    (∃ vs : List Nat, vs.length = n ∧ 0 < vs.sum ∧ ∀ v ∈ vs, 100 * v ≤ 5 * vs.sum) ↔ 20 ≤ n := by
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · constructor
    · rintro ⟨vs, hl, hT, _⟩; rw [List.length_eq_zero_iff.1 hl] at hT; cases hT
    · intro h; omega
  · rw [weakFail_reachable_iff 5 100 n hn]; omega

theorem all_excluded_iff (n : Nat) (_hn : 0 < n) :
    (∃ vs : List Nat, vs.length = n ∧ 0 < vs.sum ∧ ∀ v ∈ vs, 100 * v ≤ 5 * vs.sum) ↔ 20 ≤ n := all_excluded_exact n

theorem getD_rep (m : Nat) : ∀ (n i : Nat), i < n → (List.replicate n m).getD i 0 = m :=
  WllLemmas.AwardExact.getD_rep m

/-- Equal poll: n recipients with m London votes each. -/
def eqPoll (n m : Nat) : Poll := ⟨List.replicate n m⟩

/-- With 20 or more recipients sharing the London votes equally, every one is at or below 5 per cent. -/
theorem equal_excluded_any (n m : Nat) (hn : 20 ≤ n) (i : Nat) : excluded (eqPoll n m) i := by
  simp only [excluded, vote, Poll.V, eqPoll]
  rw [sum_rep]
  have := getD_rep_le m n i
  have : 20 * m ≤ n * m := Nat.mul_le_mul_right m hn
  omega

theorem equal_excluded (n m : Nat) (hn : 20 ≤ n) : ∀ i < (eqPoll n m).n, excluded (eqPoll n m) i :=
  fun i _ => equal_excluded_any n m hn i

/-- Main result: in such a poll the eleven London seats of s. 2(2)(b) (or any S > 0) cannot be allocated. -/
theorem cannot_allocate (n m S : Nat) (hn : 20 ≤ n) (hS : 0 < S) : ¬ ∃ ps, Allocation (eqPoll n m) S ps :=
  no_allocation _ S hS (equal_excluded n m hn)

/-- Mutation guard / base case: a recipient above 5 per cent can take every London seat. -/
theorem base_any (p : Poll) (S i : Nat) (hg : ¬ excluded p i) : ∃ ps, Allocation p S ps :=
  have hi : i < p.n := Nat.lt_of_not_le fun l =>
    hg (by unfold excluded vote; rw [List.getD_eq_getElem?_getD, List.getElem?_eq_none l]; exact Nat.zero_le _)
  ⟨[(i, S)], by intro e he; rw [List.mem_singleton.1 he]; exact hi,
   by simpa using award_of_pass (fun i => ¬ excluded p i) i [] S hg⟩
theorem base (p : Poll) (S i : Nat) (_hi : i < p.n) (hg : ¬ excluded p i) : ∃ ps, Allocation p S ps :=
  base_any p S i hg

/-- Instance: s. 2(2)(b), eleven London members; 20 parties with 1000 London votes each. -/
example : ¬ ∃ ps, Allocation (eqPoll 20 1000) 11 ps := cannot_allocate 20 1000 11 (by decide) (by decide)

/-- Exact, every poll and every S: S seats can be allocated iff S = 0 or some recipient is above 5 per cent. -/
theorem allocation_iff (p : Poll) (S : Nat) : (∃ ps, Allocation p S ps) ↔ S = 0 ∨ ∃ i, i < p.n ∧ ¬ excluded p i :=
  award_index_iff (fun i => ¬ excluded p i) p.n S

/-- Exact on equal polls: possible iff n ≤ 19. The planted fault is the poll one recipient short of the threshold:
the seats can be allocated. -/
theorem equal_iff (n m S : Nat) (hn : 0 < n) (hm : 0 < m) (hS : 0 < S) :
    (∃ ps, Allocation (eqPoll n m) S ps) ↔ n ≤ 19 := by
  rw [allocation_iff, or_iff_right (Nat.ne_of_gt hS)]
  constructor
  · rintro ⟨i, hi, h⟩
    exact Nat.le_of_not_lt fun hlt => h (equal_excluded n m hlt i hi)
  · intro h
    refine ⟨0, by simpa [Poll.n, eqPoll] using hn, ?_⟩
    unfold excluded
    rw [show (eqPoll n m).V = n * m from sum_rep n m, show vote (eqPoll n m) 0 = m from getD_rep m n 0 hn]
    have : n * m ≤ 19 * m := Nat.mul_le_mul_right m h
    omega

end RDLNU.GB

#print axioms RDLNU.GB.weakFail_reachable_iff
#print axioms RDLNU.GB.no_allocation
#print axioms RDLNU.GB.all_excluded_iff
#print axioms RDLNU.GB.equal_excluded
#print axioms RDLNU.GB.cannot_allocate
#print axioms RDLNU.GB.base
#print axioms RDLNU.GB.allocation_iff
#print axioms RDLNU.GB.equal_iff
