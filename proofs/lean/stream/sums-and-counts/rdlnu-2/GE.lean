-- proof-id: pf-4d9b71c90827
import WllLemmas.AwardExact

/-!
RDLN-U (19 Dec 2026). Switzerland, canton of Geneva, Constitution of 14 October 2012 (rs/GE A 2 00),
arts. 54 and 81. Art. 81(1): "Le Grand Conseil est composé de 100 députées et députés"; 81(2): elected
"au système proportionnel". Art. 54(1): proportional elections take place in a single circumscription;
54(2): "Les listes qui ont recueilli moins de 7% des suffrages valablement exprimés n'obtiennent aucun
siège." Model: any distribution of the S seats (any quotient, divisor, remainder, tie or lot rule) is a
list of (list, seats) pairs summing to S, positive only for lists with at least 7%.
-/

open WllLemmas.ShareGate WllLemmas.QuotaFloor WllLemmas.AwardExact

namespace RDLNU.GE

/-- A Grand Conseil poll: the suffrages of each list (by index). -/
structure Poll where
  votes : List Nat

def Poll.n (p : Poll) : Nat := p.votes.length
def Poll.V (p : Poll) : Nat := p.votes.sum
def vote (p : Poll) (i : Nat) : Nat := p.votes.getD i 0

/-- Art. 54(2): at least 7% of the suffrages validly cast (7 * V ≤ 100 * votes, exact). -/
def meets (p : Poll) (i : Nat) : Prop := passes 7 100 p.V (vote p i)

/-- Any distribution of S seats respecting art. 54(2). -/
def Repartition (p : Poll) (S : Nat) (ps : List (Nat × Nat)) : Prop :=
  (∀ e ∈ ps, e.1 < p.n) ∧ Award (meets p) ps S

theorem no_repartition (p : Poll) (S : Nat) (hS : 0 < S) (none : ∀ i < p.n, ¬ meets p i) :
    ¬ ∃ ps, Repartition p S ps := by
  rintro ⟨ps, hlt, haw⟩
  exact no_award (meets p) ps S hS (fun e he => none e.1 (hlt e he)) haw

/-- Every list can stay under 7% exactly when 15 or more lists stand. -/
theorem all_below_exact (n : Nat) :
    (∃ vs : List Nat, vs.length = n ∧ 0 < vs.sum ∧ ∀ v ∈ vs, ¬ passes 7 100 vs.sum v) ↔ 15 ≤ n := by
  rw [allFail_iff 7 100 n]; omega

theorem all_below_iff (n : Nat) (_hn : 0 < n) :
    (∃ vs : List Nat, vs.length = n ∧ 0 < vs.sum ∧ ∀ v ∈ vs, ¬ passes 7 100 vs.sum v) ↔ 15 ≤ n := all_below_exact n

theorem getD_rep (m : Nat) : ∀ (n i : Nat), i < n → (List.replicate n m).getD i 0 = m :=
  WllLemmas.AwardExact.getD_rep m

/-- Equal poll: n lists with m suffrages each. -/
def eqPoll (n m : Nat) : Poll := ⟨List.replicate n m⟩

/-- With 15 or more lists sharing the suffrages equally (m ≥ 1), no list reaches 7%. -/
theorem equal_none (n m : Nat) (hn : 15 ≤ n) (hm : 0 < m) : ∀ i < (eqPoll n m).n, ¬ meets (eqPoll n m) i := by
  intro i hi h
  simp only [Poll.n, eqPoll, List.length_replicate] at hi
  simp only [meets, passes, vote, Poll.V, eqPoll] at h
  rw [getD_rep m n i hi, sum_rep] at h
  have hk : 7 * 15 * m ≤ 7 * (n * m) := by
    rw [Nat.mul_assoc]; exact Nat.mul_le_mul_left 7 (Nat.mul_le_mul_right m hn)
  omega

/-- Main result: in such a poll the 100 seats of art. 81(1) (or any S > 0) cannot be distributed. -/
theorem cannot_distribute (n m S : Nat) (hn : 15 ≤ n) (hm : 0 < m) (hS : 0 < S) :
    ¬ ∃ ps, Repartition (eqPoll n m) S ps :=
  no_repartition _ S hS (equal_none n m hn hm)

/-- Mutation guard / base case: a list with at least 7% can take every seat. -/
theorem base (p : Poll) (S i : Nat) (hi : i < p.n) (hg : meets p i) : ∃ ps, Repartition p S ps :=
  ⟨[(i, S)], by intro e he; rw [List.mem_singleton.1 he]; exact hi,
   by simpa using award_of_pass (meets p) i [] S hg⟩

/-- Instance: art. 81(1), 100 seats; 15 lists with 1000 suffrages each. -/
example : ¬ ∃ ps, Repartition (eqPoll 15 1000) 100 ps :=
  cannot_distribute 15 1000 100 (by decide) (by decide) (by decide)

/-- Exact, every poll and every S: S seats can be distributed iff S = 0 or some list has at least 7%. -/
theorem repartition_iff (p : Poll) (S : Nat) : (∃ ps, Repartition p S ps) ↔ S = 0 ∨ ∃ i, i < p.n ∧ meets p i :=
  award_index_iff (meets p) p.n S

/-- Exact on equal polls: possible iff n ≤ 14. The planted fault is the poll one list short of the threshold: the
seats can be distributed. -/
theorem equal_iff (n m S : Nat) (hn : 0 < n) (hm : 0 < m) (hS : 0 < S) :
    (∃ ps, Repartition (eqPoll n m) S ps) ↔ n ≤ 14 := by
  rw [repartition_iff, or_iff_right (Nat.ne_of_gt hS)]
  constructor
  · rintro ⟨i, hi, h⟩
    exact Nat.le_of_not_lt fun hlt => equal_none n m hlt hm i hi h
  · intro h
    refine ⟨0, by simpa [Poll.n, eqPoll] using hn, ?_⟩
    unfold meets
    rw [show (eqPoll n m).V = n * m from sum_rep n m, show vote (eqPoll n m) 0 = m from getD_rep m n 0 hn]
    exact (equal_passes_iff 7 100 n m hm).2 (by omega)

end RDLNU.GE

#print axioms RDLNU.GE.no_repartition
#print axioms RDLNU.GE.all_below_iff
#print axioms RDLNU.GE.equal_none
#print axioms RDLNU.GE.cannot_distribute
#print axioms RDLNU.GE.base
#print axioms RDLNU.GE.repartition_iff
#print axioms RDLNU.GE.equal_iff
