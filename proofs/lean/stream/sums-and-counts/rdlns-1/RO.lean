-- proof-id: pf-3c0dfa58635b
import WllLemmas.AwardExact

/-!
RDLN-S (19 Dec 2026). Romania, Legea nr. 208/2015, art. 94 (Senate; in force since 27 Jul 2015, unchanged).
94(2)(a): the threshold is 5% of the valid votes nationally, or 20% of the valid votes in at least
4 circumscriptions; 94(2)(b) raises the 5% for alliances (8-10%). 94(3): the threshold is the whole
number of the product, not rounded. 94(5): mandates go only to competitors that met the threshold
(and to independents reaching the coefficient; this poll has none). 94(6)(e)-(7): every mandate not
attributed in a circumscription is sent to the Biroul Electoral Central and divided there among the
competitors meeting alin. (2) only. Anexa nr. 1 gives every circumscription at least 2 senators (136).
Model: any final attribution of all mandates (both stages) is a list of (competitor, mandates) whose
mandates sum to the total and are positive only for competitors meeting the threshold. Each reading
of the threshold is covered by taking the most permissive one (whole-number threshold, and the 20%
alternative read either per circumscription or pooled over any 4 or more different circumscriptions).
The impossibility results are proved for a wider reading still (`meetsWide`: a circumscription may be counted more
than once in the pool) and follow for this one.
-/

open WllLemmas.ShareGate WllLemmas.QuotaFloor WllLemmas.AwardExact

namespace RDLNS.RO

/-- A circumscription: its Senate mandates (anexa nr. 1) and the valid votes of each list (by index). -/
structure Circ where
  seats : Nat
  votes : List Nat

def vote (c : Circ) (i : Nat) : Nat := c.votes.getD i 0
def Circ.total (c : Circ) : Nat := c.votes.sum

/-- A poll: `n` lists (parties, alliances, minority organisations), no independent candidates.
`pct i` is the national percentage that applies to list `i`: 5, or more for an alliance. -/
structure Poll where
  n : Nat
  circ : List Circ
  pct : Nat → Nat
  pct_ge : ∀ i, 5 ≤ pct i

def Poll.V (p : Poll) : Nat := (p.circ.map Circ.total).sum
def natl (p : Poll) (i : Nat) : Nat := (p.circ.map (fun c => vote c i)).sum
def Poll.S (p : Poll) : Nat := (p.circ.map Circ.seats).sum

/-- Number of circumscriptions in which list `i` has at least the (whole-number) 20% threshold. -/
def strongCount (i : Nat) : List Circ → Nat
  | [] => 0
  | c :: cs => (if 20 * c.total / 100 ≤ vote c i then 1 else 0) + strongCount i cs

/-- 20% read pooled: some 4 or more circumscriptions together. -/
def pooledWide (p : Poll) (i : Nat) : Prop :=
  ∃ cs : List Circ, 4 ≤ cs.length ∧ (∀ c ∈ cs, c ∈ p.circ) ∧
    20 * (cs.map Circ.total).sum / 100 ≤ (cs.map (fun c => vote c i)).sum

/-- As the law has it, the "at least 4 circumscriptions" are different ones: `cs` picks each entry of the poll at most once
(two circumscriptions with the same figures stay two). -/
def pooled (p : Poll) (i : Nat) : Prop :=
  ∃ cs : List Circ, 4 ≤ cs.length ∧ cs.Sublist p.circ ∧
    20 * (cs.map Circ.total).sum / 100 ≤ (cs.map (fun c => vote c i)).sum

/-- Art. 94(2)-(3), most permissive reading. -/
def meets (p : Poll) (i : Nat) : Prop :=
  p.pct i * p.V / 100 ≤ natl p i ∨ 4 ≤ strongCount i p.circ ∨ pooled p i

/-- The wider reading, with repetition in the pool. -/
def meetsWide (p : Poll) (i : Nat) : Prop :=
  p.pct i * p.V / 100 ≤ natl p i ∨ 4 ≤ strongCount i p.circ ∨ pooledWide p i

theorem meets_wide {p : Poll} {i : Nat} (h : meets p i) : meetsWide p i :=
  h.imp_right fun h => h.imp_right fun ⟨cs, l, s, g⟩ => ⟨cs, l, fun _ m => s.subset m, g⟩

/-- The repetition does widen the reading: with one strong and four weak circumscriptions, only the wide pool lets list 0 in. -/
theorem wide_is_wider : ∃ p : Poll, meetsWide p 0 ∧ ¬ meets p 0 := by
  refine ⟨⟨2, [⟨2, [100, 0]⟩, ⟨2, [0, 1000]⟩, ⟨2, [0, 1000]⟩, ⟨2, [0, 1000]⟩, ⟨2, [0, 1000]⟩], fun _ => 5, fun _ => Nat.le_refl 5⟩,
    .inr (.inr ⟨List.replicate 4 ⟨2, [100, 0]⟩, by decide, fun c m => by rw [List.eq_of_mem_replicate m]; exact List.mem_cons_self, by decide⟩), ?_⟩
  rintro (h | h | ⟨cs, l, s, g⟩)
  · exact absurd h (by decide)
  · exact absurd h (by decide)
  · cases s <;> rename_i s <;> cases s <;> rename_i s <;> cases s <;> rename_i s <;> cases s <;> rename_i s <;> cases s <;>
      rename_i s <;> cases s <;> first | exact absurd l (by decide) | exact absurd g (by decide)

/-- A final attribution of all the mandates (art. 94(5)-(7)). -/
def Atribuire (p : Poll) (ps : List (Nat × Nat)) : Prop :=
  (∀ e ∈ ps, e.1 < p.n) ∧ Award (meets p) ps p.S

/-- If no list meets the threshold, the mandates cannot be attributed. -/
theorem no_distribution (p : Poll) (hS : 0 < p.S) (none : ∀ i < p.n, ¬ meets p i) :
    ¬ ∃ ps, Atribuire p ps := by
  rintro ⟨ps, hlt, haw⟩
  exact no_award (meets p) ps p.S hS (fun e he => none e.1 (hlt e he)) haw

/-- The national 5% part alone can leave every list below it exactly when 21 or more lists stand. -/
theorem all_below_exact (n : Nat) :
    (∃ vs : List Nat, vs.length = n ∧ 0 < vs.sum ∧ ∀ v ∈ vs, ¬ passes 5 100 vs.sum v) ↔ 21 ≤ n := by
  rw [allFail_iff 5 100 n]; omega

theorem all_below_iff (n : Nat) (_hn : 0 < n) :
    (∃ vs : List Nat, vs.length = n ∧ 0 < vs.sum ∧ ∀ v ∈ vs, ¬ passes 5 100 vs.sum v) ↔ 21 ≤ n := all_below_exact n

/-! Equal poll: `n` lists, each with `m` votes in a circumscription with `(seats, m)`. -/

theorem getD_rep (m : Nat) : ∀ (n i : Nat), i < n → (List.replicate n m).getD i 0 = m :=
  WllLemmas.AwardExact.getD_rep m

theorem rep_sum (m : Nat) : ∀ n : Nat, (List.replicate n m).sum = n * m := fun n => sum_rep n m

def eqCirc (n : Nat) (sm : Nat × Nat) : Circ := ⟨sm.1, List.replicate n sm.2⟩

def eqPoll (n : Nat) (ls : List (Nat × Nat)) (pct : Nat → Nat) (h : ∀ i, 5 ≤ pct i) : Poll :=
  ⟨n, ls.map (eqCirc n), pct, h⟩

theorem eq_total (n : Nat) (sm : Nat × Nat) : (eqCirc n sm).total = n * sm.2 := rep_sum sm.2 n

theorem eq_vote (n i : Nat) (hi : i < n) (sm : Nat × Nat) : vote (eqCirc n sm) i = sm.2 :=
  getD_rep sm.2 n i hi

theorem eq_V (n : Nat) : ∀ ls : List (Nat × Nat),
    ((ls.map (eqCirc n)).map Circ.total).sum = n * (ls.map Prod.snd).sum
  | [] => by simp
  | sm :: ls => by
      simp only [List.map_cons, List.sum_cons]
      rw [eq_total, eq_V n ls, Nat.mul_add]

theorem eq_natl (n i : Nat) (hi : i < n) : ∀ ls : List (Nat × Nat),
    ((ls.map (eqCirc n)).map (fun c => vote c i)).sum = (ls.map Prod.snd).sum
  | [] => by simp
  | sm :: ls => by
      simp only [List.map_cons, List.sum_cons]
      rw [eq_vote n i hi, eq_natl n i hi ls]

/-- Any circumscriptions drawn from the equal poll: their total is `n` times the list's votes there. -/
theorem pooled_eq (n i : Nat) (hi : i < n) (ls : List (Nat × Nat)) (hm : ∀ sm ∈ ls, 0 < sm.2) :
    ∀ cs : List Circ, (∀ c ∈ cs, c ∈ ls.map (eqCirc n)) →
      (cs.map Circ.total).sum = n * (cs.map (fun c => vote c i)).sum ∧
      cs.length ≤ (cs.map (fun c => vote c i)).sum
  | [], _ => by simp
  | c :: cs, h => by
      obtain ⟨sm, hsm, rfl⟩ := List.mem_map.1 (h c (List.mem_cons_self ..))
      have ih := pooled_eq n i hi ls hm cs (fun d hd => h d (List.mem_cons_of_mem _ hd))
      have h1 := hm sm hsm
      simp only [List.map_cons, List.sum_cons, List.length_cons]
      rw [eq_total, eq_vote n i hi]
      constructor
      · rw [ih.1, Nat.mul_add]
      · have := ih.2; omega

/-- The same for every index: one number x plays the part of the list's votes there. -/
theorem pooled_le (n i : Nat) (ls : List (Nat × Nat)) (hm : ∀ sm ∈ ls, 0 < sm.2) :
    ∀ cs : List Circ, (∀ c ∈ cs, c ∈ ls.map (eqCirc n)) → ∃ x, (cs.map Circ.total).sum = n * x ∧
      (cs.map (fun c => vote c i)).sum ≤ x ∧ cs.length ≤ x
  | [], _ => ⟨0, by simp⟩
  | c :: cs, h => by
      obtain ⟨sm, hsm, rfl⟩ := List.mem_map.1 (h c (List.mem_cons_self ..))
      obtain ⟨x, h1, h2, h3⟩ := pooled_le n i ls hm cs (fun d hd => h d (List.mem_cons_of_mem _ hd))
      have h4 := hm sm hsm
      have h5 : vote (eqCirc n sm) i ≤ sm.2 := getD_rep_le sm.2 n i
      refine ⟨sm.2 + x, ?_, ?_, ?_⟩
      · simp only [List.map_cons, List.sum_cons]; rw [eq_total, h1, Nat.mul_add]
      · simp only [List.map_cons, List.sum_cons]; omega
      · simp only [List.length_cons]; omega

theorem natl_le (n i : Nat) : ∀ ls : List (Nat × Nat),
    ((ls.map (eqCirc n)).map (fun c => vote c i)).sum ≤ (ls.map Prod.snd).sum
  | [] => by simp
  | sm :: ls => by
      simp only [List.map_cons, List.sum_cons]
      exact Nat.add_le_add (getD_rep_le sm.2 n i) (natl_le n i ls)

/-- Ten lists are enough here: with votes everywhere, no list of an equal poll reaches 20% (rounded down) anywhere. With nine
lists and one vote each it does. -/
theorem strong_zero_ten (n i : Nat) (hn : 10 ≤ n) (ls : List (Nat × Nat))
    (hm : ∀ sm ∈ ls, 0 < sm.2) : strongCount i (ls.map (eqCirc n)) = 0 := by
  induction ls with
  | nil => rfl
  | cons sm ls ih =>
      have h1 := hm sm (List.mem_cons_self ..)
      have ih' := ih (fun s hs => hm s (List.mem_cons_of_mem _ hs))
      have hlt : ¬ 20 * (eqCirc n sm).total / 100 ≤ vote (eqCirc n sm) i := by
        have h5 : vote (eqCirc n sm) i ≤ sm.2 := getD_rep_le sm.2 n i
        rw [eq_total]
        have hk : 20 * 10 * sm.2 ≤ 20 * (n * sm.2) := by
          rw [Nat.mul_assoc]; exact Nat.mul_le_mul_left 20 (Nat.mul_le_mul_right sm.2 hn)
        have : sm.2 + 1 ≤ 20 * (n * sm.2) / 100 := (Nat.le_div_iff_mul_le (by decide)).2 (by omega)
        omega
      simp only [List.map_cons, strongCount, hlt, ↓reduceIte, ih']

theorem strong_zero_nine : strongCount 0 ([(2, 1)].map (eqCirc 9)) = 1 := by decide
theorem strong_zero_any (n i : Nat) (hn : 21 ≤ n) (ls : List (Nat × Nat))
    (hm : ∀ sm ∈ ls, 0 < sm.2) : strongCount i (ls.map (eqCirc n)) = 0 := strong_zero_ten n i (by omega) ls hm
theorem strong_zero (n i : Nat) (_hi : i < n) (hn : 21 ≤ n) (ls : List (Nat × Nat))
    (hm : ∀ sm ∈ ls, 0 < sm.2) : strongCount i (ls.map (eqCirc n)) = 0 := strong_zero_any n i hn ls hm

/-- The equal poll: with 21 or more lists, votes in every circumscription and at least 20 votes per
list nationally, no list meets the threshold under any reading. -/
theorem equal_none_wide (n : Nat) (hn : 21 ≤ n) (ls : List (Nat × Nat)) (hm : ∀ sm ∈ ls, 0 < sm.2)
    (hM : 20 ≤ (ls.map Prod.snd).sum) (pct : Nat → Nat) (h : ∀ i, 5 ≤ pct i) (i : Nat) :
    ¬ meetsWide (eqPoll n ls pct h) i := by
  intro hmeet
  rcases hmeet with hnat | hstr | ⟨cs, hlen, hcs, hge⟩
  · -- national part
    simp only [eqPoll, Poll.V, natl] at hnat
    rw [eq_V] at hnat
    have := natl_le n i ls
    have hp := h i
    have hk : 5 * 21 * (ls.map Prod.snd).sum ≤ pct i * (n * (ls.map Prod.snd).sum) := by
      rw [← Nat.mul_assoc]; exact Nat.mul_le_mul_right _ (Nat.mul_le_mul hp hn)
    have : (ls.map Prod.snd).sum + 1 ≤ pct i * (n * (ls.map Prod.snd).sum) / 100 :=
      (Nat.le_div_iff_mul_le (by decide)).2 (by omega)
    omega
  · simp only [eqPoll] at hstr
    rw [strong_zero_any n i hn ls hm] at hstr
    omega
  · simp only [eqPoll] at hcs
    obtain ⟨x, htot, hle, hlen'⟩ := pooled_le n i ls hm cs hcs
    rw [htot] at hge
    have hk : 20 * 21 * x ≤ 20 * (n * x) := by
      rw [Nat.mul_assoc]; exact Nat.mul_le_mul_left 20 (Nat.mul_le_mul_right _ hn)
    have : x + 1 ≤
        20 * (n * x) / 100 :=
      (Nat.le_div_iff_mul_le (by decide)).2 (by omega)
    omega

theorem equal_none_any (n : Nat) (hn : 21 ≤ n) (ls : List (Nat × Nat)) (hm : ∀ sm ∈ ls, 0 < sm.2)
    (hM : 20 ≤ (ls.map Prod.snd).sum) (pct : Nat → Nat) (h : ∀ i, 5 ≤ pct i) (i : Nat) :
    ¬ meets (eqPoll n ls pct h) i := fun g => equal_none_wide n hn ls hm hM pct h i (meets_wide g)
theorem equal_none (n : Nat) (hn : 21 ≤ n) (ls : List (Nat × Nat)) (hm : ∀ sm ∈ ls, 0 < sm.2)
    (hM : 20 ≤ (ls.map Prod.snd).sum) (pct : Nat → Nat) (h : ∀ i, 5 ≤ pct i) :
    ∀ i < n, ¬ meets (eqPoll n ls pct h) i := fun i _ => equal_none_any n hn ls hm hM pct h i

theorem seats_pos_any : ∀ ls : List (Nat × Nat), ls ≠ [] → (∀ sm ∈ ls, 0 < sm.1) →
    0 < ((ls.map (eqCirc n)).map Circ.seats).sum
  | [], h, _ => absurd rfl h
  | sm :: ls, _, h2 => by
      have := h2 sm (List.mem_cons_self ..)
      simp only [List.map_cons, List.sum_cons, eqCirc]
      omega

theorem seats_pos (ls : List (Nat × Nat)) (h : ls ≠ []) (h2 : ∀ sm ∈ ls, 2 ≤ sm.1) :
    0 < ((ls.map (eqCirc n)).map Circ.seats).sum := seats_pos_any ls h fun sm m => Nat.lt_of_lt_of_le (by decide) (h2 sm m)
/-- Main result: in the equal poll (21 or more lists, no independents), with every circumscription
holding at least 2 mandates (anexa nr. 1, art. 5(5)), the mandates cannot be attributed. -/
theorem cannot_distribute (n : Nat) (hn : 21 ≤ n) (ls : List (Nat × Nat)) (hne : ls ≠ [])
    (hs : ∀ sm ∈ ls, 2 ≤ sm.1) (hm : ∀ sm ∈ ls, 0 < sm.2) (hM : 20 ≤ (ls.map Prod.snd).sum)
    (pct : Nat → Nat) (h : ∀ i, 5 ≤ pct i) :
    ¬ ∃ ps, Atribuire (eqPoll n ls pct h) ps :=
  no_distribution _ (seats_pos ls hne hs) (equal_none n hn ls hm hM pct h)

/-- On the wider reading of the pool too. -/
theorem cannot_distribute_wide (n : Nat) (hn : 21 ≤ n) (ls : List (Nat × Nat)) (hm : ∀ sm ∈ ls, 0 < sm.2)
    (hM : 20 ≤ (ls.map Prod.snd).sum) (pct : Nat → Nat) (h : ∀ i, 5 ≤ pct i) (hS : 0 < (eqPoll n ls pct h).S) :
    ¬ ∃ ps : List (Nat × Nat), Award (meetsWide (eqPoll n ls pct h)) ps (eqPoll n ls pct h).S := fun ⟨ps, haw⟩ =>
  no_award _ ps _ hS (fun e _ => equal_none_wide n hn ls hm hM pct h e.1) haw

/-- The same for any circumscriptions, with or without a minimum of seats, that have a mandate between them. -/
theorem cannot_distribute_any (n : Nat) (hn : 21 ≤ n) (ls : List (Nat × Nat)) (hm : ∀ sm ∈ ls, 0 < sm.2)
    (hM : 20 ≤ (ls.map Prod.snd).sum) (pct : Nat → Nat) (h : ∀ i, 5 ≤ pct i) (hS : 0 < (eqPoll n ls pct h).S) :
    ¬ ∃ ps, Atribuire (eqPoll n ls pct h) ps :=
  no_distribution _ hS (equal_none n hn ls hm hM pct h)

/-- Mutation guard / base case: a list that meets the threshold can take every mandate. -/
theorem base (p : Poll) (i : Nat) (hi : i < p.n) (hg : meets p i) : ∃ ps, Atribuire p ps :=
  ⟨[(i, p.S)], by intro e he; rw [List.mem_singleton.1 he]; exact hi,
   by simpa using award_of_pass (meets p) i [] p.S hg⟩

/-- Instance: anexa nr. 1 Senate mandates (official consolidated form 08.10.2024, circumscriptions
1-43), 21 lists with 1000 votes each in every circumscription. -/
def senat : List Nat :=
  [2, 3, 4, 4, 4, 2, 3, 4, 2, 3, 2, 2, 4, 5, 2, 3, 4, 4, 2, 2, 2, 3, 2, 5, 2, 3, 2, 4, 3, 3, 5, 2,
   2, 3, 4, 2, 4, 2, 3, 2, 2, 13, 2]

def exLs : List (Nat × Nat) := senat.map (fun s => (s, 1000))

example : senat.length = 43 := by decide
example : senat.sum = 136 := by decide

example : ¬ ∃ ps, Atribuire (eqPoll 21 exLs (fun _ => 5) (fun _ => Nat.le_refl 5)) ps :=
  cannot_distribute 21 (by decide) exLs (by decide) (by decide) (by decide) (by decide) _ _

/-- Exact, every poll: the mandates can be attributed iff there are none or some list meets the threshold. -/
theorem atribuire_iff (p : Poll) : (∃ ps, Atribuire p ps) ↔ p.S = 0 ∨ ∃ i, i < p.n ∧ meets p i :=
  award_index_iff (meets p) p.n p.S

/-- Exact on equal polls of single parties (5% each): possible iff n ≤ 20. The planted fault is the poll one list
short of the threshold: the mandates can be attributed. -/
theorem equal_iff (n : Nat) (hn : 0 < n) (ls : List (Nat × Nat)) (hne : ls ≠ [])
    (hs : ∀ sm ∈ ls, 2 ≤ sm.1) (hm : ∀ sm ∈ ls, 0 < sm.2) (hM : 20 ≤ (ls.map Prod.snd).sum) :
    (∃ ps, Atribuire (eqPoll n ls (fun _ => 5) (fun _ => Nat.le_refl 5)) ps) ↔ n ≤ 20 := by
  refine ⟨fun hex => Nat.le_of_not_lt fun hlt => cannot_distribute n hlt ls hne hs hm hM _ _ hex, fun h => ?_⟩
  refine (atribuire_iff _).2 (Or.inr ⟨0, hn, Or.inl ?_⟩)
  rw [show (eqPoll n ls (fun _ => 5) (fun _ => Nat.le_refl 5)).V = n * (ls.map Prod.snd).sum from eq_V n ls,
    show natl (eqPoll n ls (fun _ => 5) (fun _ => Nat.le_refl 5)) 0 = (ls.map Prod.snd).sum from eq_natl n 0 hn ls]
  have : n * (ls.map Prod.snd).sum ≤ 20 * (ls.map Prod.snd).sum := Nat.mul_le_mul_right _ h
  show 5 * (n * (ls.map Prod.snd).sum) / 100 ≤ _
  omega

/-- Exact on equal polls with votes in every circumscription, whatever the seats: possible iff there are no mandates or
at most 20 lists. -/
theorem equal_exact (n : Nat) (hn : 0 < n) (ls : List (Nat × Nat)) (hm : ∀ sm ∈ ls, 0 < sm.2)
    (hM : 20 ≤ (ls.map Prod.snd).sum) :
    (∃ ps, Atribuire (eqPoll n ls (fun _ => 5) (fun _ => Nat.le_refl 5)) ps) ↔
      (eqPoll n ls (fun _ => 5) (fun _ => Nat.le_refl 5)).S = 0 ∨ n ≤ 20 := by
  rw [atribuire_iff]
  refine or_congr_right ⟨fun ⟨i, _, h⟩ => Nat.le_of_not_lt fun hlt => equal_none_any n hlt ls hm hM _ _ i h,
    fun h => ⟨0, hn, Or.inl ?_⟩⟩
  rw [show (eqPoll n ls (fun _ => 5) (fun _ => Nat.le_refl 5)).V = n * (ls.map Prod.snd).sum from eq_V n ls,
    show natl (eqPoll n ls (fun _ => 5) (fun _ => Nat.le_refl 5)) 0 = (ls.map Prod.snd).sum from eq_natl n 0 hn ls]
  have : n * (ls.map Prod.snd).sum ≤ 20 * (ls.map Prod.snd).sum := Nat.mul_le_mul_right _ h
  show 5 * (n * (ls.map Prod.snd).sum) / 100 ≤ _
  omega

end RDLNS.RO

#print axioms RDLNS.RO.no_distribution
#print axioms RDLNS.RO.all_below_iff
#print axioms RDLNS.RO.equal_none
#print axioms RDLNS.RO.cannot_distribute
#print axioms RDLNS.RO.base
#print axioms RDLNS.RO.atribuire_iff
#print axioms RDLNS.RO.equal_iff
