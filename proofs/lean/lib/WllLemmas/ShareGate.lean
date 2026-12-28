import WllLemmas.QuotaFloor
/-!
WllLemmas.ShareGate (RDLN-P, 19 Dec 2026). A vote-share gate ("lists with less than num/den of the
valid votes are not taken into account") placed in front of a rule that must award S > 0 seats.
* `passes num den V v`      : v/V ≥ num/den, compared exactly (num*V ≤ v*den), no rounding.
* `allFail_reachable_iff`   : with no other valid votes, some poll of n lists (positive total) leaves
                              every list below the gate iff den < num*n (pigeonhole, QuotaFloor.sum_bound).
* `Award gate ps S`         : seat counts (paired with any recipient data) summing to S, positive only
                              where `gate` holds; covers every quotient table, divisor, tie and lot.
* `no_award`                : every recipient fails the gate and S > 0 ⇒ no award.
* `award_of_pass`           : mutation guard: one passing recipient ⇒ an award exists.
Core Lean 4.35.0, no Mathlib.
-/
namespace WllLemmas.ShareGate
open WllLemmas.QuotaFloor

/-- v of V valid votes reaches the share num/den (exact comparison). -/
def passes (num den V v : Nat) : Prop := num * V ≤ v * den

/-- Some poll of n lists, all votes on lists, leaves every list below num/den iff den < num*n. -/
theorem allFail_iff (num den n : Nat) :
    (∃ vs : List Nat, vs.length = n ∧ 0 < vs.sum ∧ ∀ v ∈ vs, ¬ passes num den vs.sum v)
      ↔ den < num * n := by
  constructor
  · rintro ⟨vs, hl, hT, h⟩
    have h' : ∀ v ∈ vs, v * den < num * vs.sum := fun v hv => Nat.lt_of_not_le (h v hv)
    have hb := sum_bound den (num * vs.sum) vs h'
    have hn : 0 < n := by subst hl; cases vs <;> simp_all
    rw [hl] at hb
    have e : n * (num * vs.sum) = vs.sum * (num * n) := by
      rw [Nat.mul_comm n (num * vs.sum), Nat.mul_comm num vs.sum, Nat.mul_assoc]
    rw [e] at hb
    have hlt : vs.sum * den < vs.sum * (num * n) := by omega
    exact Nat.lt_of_not_le fun hle => Nat.not_le_of_gt hlt (Nat.mul_le_mul_left vs.sum hle)
  · intro h
    have hn : 0 < n := Nat.pos_of_ne_zero (by rintro rfl; simp at h)
    refine ⟨List.replicate n 1, by simp, ?_, ?_⟩
    · rw [sum_rep]; omega
    · intro v hv
      rw [List.eq_of_mem_replicate hv, sum_rep]
      show ¬ num * (n * 1) ≤ 1 * den
      rw [Nat.mul_one, Nat.one_mul]
      exact Nat.not_le_of_gt h

theorem allFail_reachable_iff (num den n : Nat) (_hn : 0 < n) :
    (∃ vs : List Nat, vs.length = n ∧ 0 < vs.sum ∧ ∀ v ∈ vs, ¬ passes num den vs.sum v)
      ↔ den < num * n := allFail_iff num den n

/-- An award: one seat count per recipient, using up S, positive only where the gate holds. -/
def Award {α : Type} (gate : α → Prop) (ps : List (α × Nat)) (S : Nat) : Prop :=
  (ps.map Prod.snd).sum = S ∧ ∀ e ∈ ps, 0 < e.2 → gate e.1

theorem seats_zero {α : Type} : ∀ (ps : List (α × Nat)), (∀ e ∈ ps, e.2 = 0) → (ps.map Prod.snd).sum = 0
  | [], _ => rfl
  | e :: ps, h => by
    simp only [List.map_cons, List.sum_cons]
    rw [h e (by simp), seats_zero ps (fun q hq => h q (List.mem_cons_of_mem _ hq))]

/-- Every recipient fails the gate and S > 0 seats must be used up: no award exists. -/
theorem no_award {α : Type} (gate : α → Prop) (ps : List (α × Nat)) (S : Nat) (hS : 0 < S)
    (hall : ∀ e ∈ ps, ¬ gate e.1) : ¬ Award gate ps S := by
  rintro ⟨hsum, hgate⟩
  have hz : ∀ e ∈ ps, e.2 = 0 := fun e he =>
    Nat.eq_zero_of_not_pos (fun hpos => hall e he (hgate e he hpos))
  rw [seats_zero ps hz] at hsum
  omega

theorem fst_pad {α : Type} : ∀ rest : List α, (rest.map (fun w => (w, 0))).map Prod.fst = rest
  | [] => rfl
  | a :: r => by simp only [List.map_cons]; rw [fst_pad r]

/-- Mutation guard: if the first recipient passes, all S seats can go to it. -/
theorem award_of_pass {α : Type} (gate : α → Prop) (a : α) (rest : List α) (S : Nat) (h : gate a) :
    Award gate ((a, S) :: rest.map (fun w => (w, 0))) S := by
  refine ⟨?_, ?_⟩
  · have hz := seats_zero (rest.map (fun w => (w, 0))) (by
      intro e he
      obtain ⟨w, _, rfl⟩ := List.mem_map.1 he
      rfl)
    simp only [List.map_cons, List.sum_cons]
    rw [hz, Nat.add_zero]
  · intro e he hpos
    rcases List.mem_cons.1 he with rfl | he'
    · exact h
    · obtain ⟨w, _, rfl⟩ := List.mem_map.1 he'
      exact absurd hpos (Nat.lt_irrefl 0)

end WllLemmas.ShareGate
#print axioms WllLemmas.ShareGate.allFail_reachable_iff
#print axioms WllLemmas.ShareGate.no_award
#print axioms WllLemmas.ShareGate.award_of_pass
