-- proof-id: pf-b21916262b0b
import WllLemmas.ShareGate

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

open WllLemmas.ShareGate WllLemmas.QuotaFloor

namespace RDLNU.GB

/-- Weak gate ("not more than num/den"): `den * v ≤ num * T` for every list gives `den * Σ ≤ length * T`. -/
theorem weak_sum (c T : Nat) : ∀ vs : List Nat, (∀ v ∈ vs, c * v ≤ T) → c * vs.sum ≤ vs.length * T
  | [], _ => by simp
  | v :: vs, h => by
      have h1 := h v (List.mem_cons_self ..)
      have h2 := weak_sum c T vs (fun w hw => h w (List.mem_cons_of_mem _ hw))
      simp only [List.sum_cons, List.length_cons, Nat.mul_add, Nat.add_mul, Nat.one_mul]
      omega

/-- Some poll of n ≥ 1 recipients leaves every one at or below num/den iff den ≤ num * n. -/
theorem weakFail_reachable_iff (num den n : Nat) (hn : 0 < n) :
    (∃ vs : List Nat, vs.length = n ∧ 0 < vs.sum ∧ ∀ v ∈ vs, den * v ≤ num * vs.sum) ↔ den ≤ num * n := by
  constructor
  · rintro ⟨vs, hl, hT, h⟩
    have hb := weak_sum den (num * vs.sum) vs h
    rw [hl, Nat.mul_left_comm n num vs.sum, ← Nat.mul_assoc] at hb
    refine Nat.le_of_not_lt fun hlt => ?_
    have hc : (num * n + 1) * vs.sum ≤ den * vs.sum := Nat.mul_le_mul_right _ hlt
    rw [Nat.add_mul, Nat.one_mul] at hc
    omega
  · intro h
    refine ⟨List.replicate n 1, by simp, ?_, ?_⟩
    · rw [sum_rep]; omega
    · intro v hv
      rw [List.eq_of_mem_replicate hv, sum_rep, Nat.mul_one, Nat.mul_one]
      exact h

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
theorem all_excluded_iff (n : Nat) (hn : 0 < n) :
    (∃ vs : List Nat, vs.length = n ∧ 0 < vs.sum ∧ ∀ v ∈ vs, 100 * v ≤ 5 * vs.sum) ↔ 20 ≤ n := by
  rw [weakFail_reachable_iff 5 100 n hn]; omega

theorem getD_rep (m : Nat) : ∀ (n i : Nat), i < n → (List.replicate n m).getD i 0 = m
  | 0, _, h => absurd h (Nat.not_lt_zero _)
  | _ + 1, 0, _ => rfl
  | n + 1, i + 1, h => getD_rep m n i (Nat.lt_of_succ_lt_succ h)

/-- Equal poll: n recipients with m London votes each. -/
def eqPoll (n m : Nat) : Poll := ⟨List.replicate n m⟩

/-- With 20 or more recipients sharing the London votes equally, every one is at or below 5 per cent. -/
theorem equal_excluded (n m : Nat) (hn : 20 ≤ n) : ∀ i < (eqPoll n m).n, excluded (eqPoll n m) i := by
  intro i hi
  simp only [Poll.n, eqPoll, List.length_replicate] at hi
  simp only [excluded, vote, Poll.V, eqPoll]
  rw [getD_rep m n i hi, sum_rep]
  have : 20 * m ≤ n * m := Nat.mul_le_mul_right m hn
  omega

/-- Main result: in such a poll the eleven London seats of s. 2(2)(b) (or any S > 0) cannot be allocated. -/
theorem cannot_allocate (n m S : Nat) (hn : 20 ≤ n) (hS : 0 < S) : ¬ ∃ ps, Allocation (eqPoll n m) S ps :=
  no_allocation _ S hS (equal_excluded n m hn)

/-- Mutation guard / base case: a recipient above 5 per cent can take every London seat. -/
theorem base (p : Poll) (S i : Nat) (hi : i < p.n) (hg : ¬ excluded p i) : ∃ ps, Allocation p S ps :=
  ⟨[(i, S)], by intro e he; rw [List.mem_singleton.1 he]; exact hi,
   by simpa using award_of_pass (fun i => ¬ excluded p i) i [] S hg⟩

/-- Instance: s. 2(2)(b), eleven London members; 20 parties with 1000 London votes each. -/
example : ¬ ∃ ps, Allocation (eqPoll 20 1000) 11 ps := cannot_allocate 20 1000 11 (by decide) (by decide)

end RDLNU.GB

#print axioms RDLNU.GB.weakFail_reachable_iff
#print axioms RDLNU.GB.no_allocation
#print axioms RDLNU.GB.all_excluded_iff
#print axioms RDLNU.GB.equal_excluded
#print axioms RDLNU.GB.cannot_allocate
#print axioms RDLNU.GB.base
