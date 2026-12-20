-- proof-id: pf-57e5ab5edfbe
/-!
WllLemmas.BarSum (IMPROVER #19). Lists with votes v and a share bar b (percent of the
common denominator T): a list fails iff 100 * v < b * T. With T > 0, every list failing
forces the bars to sum to more than 100 (all_fail_bars); conversely bars summing to more
than 100 (each positive) admit a poll where every list fails (exists_all_fail_iff).
Exactly at the bar a list passes (strict). Core Lean only.
-/
namespace WllLemmas.BarSum

def fails (T : Nat) (p : Nat × Nat) : Prop := 100 * p.1 < p.2 * T
instance (T : Nat) (p : Nat × Nat) : Decidable (fails T p) := by unfold fails; infer_instance

def votes (xs : List (Nat × Nat)) : Nat := (xs.map Prod.fst).sum
def bars (xs : List (Nat × Nat)) : Nat := (xs.map Prod.snd).sum

theorem sum_bound (T : Nat) : ∀ xs : List (Nat × Nat), (∀ p ∈ xs, fails T p) →
    100 * votes xs + xs.length ≤ bars xs * T
  | [], _ => by simp [votes, bars]
  | p :: ps, h => by
    have h1 : 100 * p.1 < p.2 * T := h p (List.mem_cons_self ..)
    have ih := sum_bound T ps (fun q hq => h q (List.mem_cons_of_mem _ hq))
    simp only [votes, bars, List.map_cons, List.sum_cons, List.length_cons] at ih ⊢
    rw [Nat.add_mul]
    omega

theorem all_fail_bars (xs : List (Nat × Nat)) (pos : 0 < votes xs)
    (h : ∀ p ∈ xs, fails (votes xs) p) : 100 < bars xs := by
  have hb := sum_bound (votes xs) xs h
  have hlen : 0 < xs.length := by
    cases xs with
    | nil => simp [votes] at pos
    | cons _ _ => simp
  have : 100 * votes xs < bars xs * votes xs := by omega
  exact Nat.lt_of_mul_lt_mul_right this

theorem witness_votes : ∀ bs : List Nat, votes (bs.map fun b => (b, b)) = bs.sum
  | [] => rfl
  | b :: bs => by
    have ih := witness_votes bs
    simp only [votes, List.map_cons, List.sum_cons] at ih ⊢
    omega

theorem witness_bars : ∀ bs : List Nat, bars (bs.map fun b => (b, b)) = bs.sum
  | [] => rfl
  | b :: bs => by
    have ih := witness_bars bs
    simp only [bars, List.map_cons, List.sum_cons] at ih ⊢
    omega

theorem exists_all_fail_iff (bs : List Nat) (hpos : ∀ b ∈ bs, 0 < b) :
    (∃ xs : List (Nat × Nat), xs.map Prod.snd = bs ∧ 0 < votes xs ∧
      ∀ p ∈ xs, fails (votes xs) p) ↔ 100 < bs.sum := by
  constructor
  · rintro ⟨xs, hb, pos, h⟩
    have := all_fail_bars xs pos h
    unfold bars at this; rw [hb] at this; exact this
  · intro h
    refine ⟨bs.map fun b => (b, b), ?_, ?_, ?_⟩
    · rw [List.map_map]; exact List.map_id' bs
    · rw [witness_votes]; omega
    · intro p hp
      rw [witness_votes]
      simp only [List.mem_map] at hp
      obtain ⟨b, hb, rfl⟩ := hp
      show 100 * b < b * bs.sum
      rw [Nat.mul_comm 100 b]
      exact Nat.mul_lt_mul_of_pos_left h (hpos b hb)

end WllLemmas.BarSum
#print axioms WllLemmas.BarSum.exists_all_fail_iff
