-- proof-id: pf-0ffa8114ddf2
import WllLemmas.ShareGate

/-!
RDLN-S (19 Dec 2026). Slovenia, Zakon o volitvah v državni zbor (ZVDZ), arts. 20, 89a, 90, 92
(wording unchanged through ZVDZ-E, Uradni list RS 12/24). Art. 20: eight units, eleven deputies each.
Art. 90(2): a list that does not meet art. 92(3) gets no mandate in a unit. Art. 92(1)-(2): the mandates
not distributed in the units are distributed nationally, determining how many "od vseh 88 mandatov"
each list would get by d'Hondt; art. 92(3): lists with under 4% of all votes cast for lists nationally
are not considered. Model: any final distribution of all the mandates (both stages) is a list of
(list, mandates) pairs whose mandates sum to the total and are positive only for lists with at least 4%.
-/

open WllLemmas.ShareGate WllLemmas.QuotaFloor

namespace RDLNS.SI

/-- A volilna enota: its mandates and the votes of each list (by index). -/
structure Unit where
  seats : Nat
  votes : List Nat

def vote (u : Unit) (i : Nat) : Nat := u.votes.getD i 0
def Unit.total (u : Unit) : Nat := u.votes.sum

/-- A poll: `n` lists of candidates (lists of the same name count as one list nationally). -/
structure Poll where
  n : Nat
  units : List Unit

def Poll.V (p : Poll) : Nat := (p.units.map Unit.total).sum
def natl (p : Poll) (i : Nat) : Nat := (p.units.map (fun u => vote u i)).sum
def Poll.S (p : Poll) : Nat := (p.units.map Unit.seats).sum

/-- Art. 92(3): at least 4% of all votes cast for lists nationally (4 * V ≤ 100 * votes). -/
def meets (p : Poll) (i : Nat) : Prop := passes 4 100 p.V (natl p i)

/-- A final distribution of all the mandates (arts. 90 and 92). -/
def Razdelitev (p : Poll) (ps : List (Nat × Nat)) : Prop :=
  (∀ e ∈ ps, e.1 < p.n) ∧ Award (meets p) ps p.S

theorem no_distribution (p : Poll) (hS : 0 < p.S) (none : ∀ i < p.n, ¬ meets p i) :
    ¬ ∃ ps, Razdelitev p ps := by
  rintro ⟨ps, hlt, haw⟩
  exact no_award (meets p) ps p.S hS (fun e he => none e.1 (hlt e he)) haw

/-- Every list can stay under 4% exactly when 26 or more lists stand. -/
theorem all_below_iff (n : Nat) (hn : 0 < n) :
    (∃ vs : List Nat, vs.length = n ∧ 0 < vs.sum ∧ ∀ v ∈ vs, ¬ passes 4 100 vs.sum v) ↔ 26 ≤ n := by
  rw [allFail_reachable_iff 4 100 n hn]; omega

theorem getD_rep (m : Nat) : ∀ (n i : Nat), i < n → (List.replicate n m).getD i 0 = m
  | 0, _, h => absurd h (Nat.not_lt_zero _)
  | _ + 1, 0, _ => rfl
  | n + 1, i + 1, h => getD_rep m n i (Nat.lt_of_succ_lt_succ h)

theorem rep_sum (m : Nat) : ∀ n : Nat, (List.replicate n m).sum = n * m
  | 0 => by simp
  | n + 1 => by rw [List.replicate_succ, List.sum_cons, rep_sum m n, Nat.succ_mul]; omega

/-- Equal poll: `n` lists, each with `m` votes in a unit given as `(seats, m)`. -/
def eqUnit (n : Nat) (sm : Nat × Nat) : Unit := ⟨sm.1, List.replicate n sm.2⟩

def eqPoll (n : Nat) (ls : List (Nat × Nat)) : Poll := ⟨n, ls.map (eqUnit n)⟩

theorem eq_V (n : Nat) : ∀ ls : List (Nat × Nat),
    ((ls.map (eqUnit n)).map Unit.total).sum = n * (ls.map Prod.snd).sum
  | [] => by simp
  | sm :: ls => by
      simp only [List.map_cons, List.sum_cons]
      rw [show (eqUnit n sm).total = n * sm.2 from rep_sum sm.2 n, eq_V n ls, Nat.mul_add]

theorem eq_natl (n i : Nat) (hi : i < n) : ∀ ls : List (Nat × Nat),
    ((ls.map (eqUnit n)).map (fun u => vote u i)).sum = (ls.map Prod.snd).sum
  | [] => by simp
  | sm :: ls => by
      simp only [List.map_cons, List.sum_cons]
      rw [show vote (eqUnit n sm) i = sm.2 from getD_rep sm.2 n i hi, eq_natl n i hi ls]

/-- With 26 or more lists sharing the votes equally, no list reaches 4%. -/
theorem equal_none (n : Nat) (hn : 26 ≤ n) (ls : List (Nat × Nat)) (hM : 0 < (ls.map Prod.snd).sum) :
    ∀ i < n, ¬ meets (eqPoll n ls) i := by
  intro i hi h
  simp only [meets, passes, eqPoll, Poll.V, natl] at h
  rw [eq_V, eq_natl n i hi] at h
  have hk : 4 * 26 * (ls.map Prod.snd).sum ≤ 4 * (n * (ls.map Prod.snd).sum) := by
    rw [Nat.mul_assoc]; exact Nat.mul_le_mul_left 4 (Nat.mul_le_mul_right _ hn)
  omega

theorem seats_pos (n : Nat) : ∀ ls : List (Nat × Nat), ls ≠ [] → (∀ sm ∈ ls, 0 < sm.1) →
    0 < ((ls.map (eqUnit n)).map Unit.seats).sum
  | [], h, _ => absurd rfl h
  | sm :: ls, _, h2 => by
      have := h2 sm (List.mem_cons_self ..)
      simp only [List.map_cons, List.sum_cons, eqUnit]
      omega

/-- Main result: in the equal poll with 26 or more lists, the mandates cannot be distributed. -/
theorem cannot_distribute (n : Nat) (hn : 26 ≤ n) (ls : List (Nat × Nat)) (hne : ls ≠ [])
    (hs : ∀ sm ∈ ls, 0 < sm.1) (hM : 0 < (ls.map Prod.snd).sum) :
    ¬ ∃ ps, Razdelitev (eqPoll n ls) ps :=
  no_distribution _ (seats_pos n ls hne hs) (equal_none n hn ls hM)

/-- Mutation guard / base case: a list with at least 4% can take every mandate. -/
theorem base (p : Poll) (i : Nat) (hi : i < p.n) (hg : meets p i) : ∃ ps, Razdelitev p ps :=
  ⟨[(i, p.S)], by intro e he; rw [List.mem_singleton.1 he]; exact hi,
   by simpa using award_of_pass (meets p) i [] p.S hg⟩

/-- Instance: art. 20, eight units of eleven mandates (88); 26 lists with 1000 votes each everywhere. -/
def exLs : List (Nat × Nat) := List.replicate 8 (11, 1000)

example : (exLs.map Prod.fst).sum = 88 := by decide

example : ¬ ∃ ps, Razdelitev (eqPoll 26 exLs) ps :=
  cannot_distribute 26 (by decide) exLs (by decide) (by decide) (by decide)

end RDLNS.SI

#print axioms RDLNS.SI.no_distribution
#print axioms RDLNS.SI.all_below_iff
#print axioms RDLNS.SI.equal_none
#print axioms RDLNS.SI.cannot_distribute
#print axioms RDLNS.SI.base
