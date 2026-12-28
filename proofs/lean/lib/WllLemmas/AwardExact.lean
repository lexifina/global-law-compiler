import WllLemmas.ShareGate
/-!
WllLemmas.AwardExact. When seats that only recipients past a gate may take can all be awarded.
* `award_iff`       : recipients drawn from any class P: an award of S seats exists iff S = 0 or some member of P passes.
* `award_map_iff`   : the same for a fixed list of recipients, each given a count.
* `award_index_iff` : the same for recipients numbered below n.
* `equal_passes_iff`: n recipients with the same c > 0 votes each reach num/den iff num * n ≤ den.
* `getD_rep`        : reading position i of a constant list.
The control is the other direction of each equivalence: one recipient past the gate makes the award possible.
-/
namespace WllLemmas.AwardExact
open WllLemmas.ShareGate WllLemmas.QuotaFloor

theorem award_iff {α : Type} (P gate : α → Prop) (S : Nat) :
    (∃ ps : List (α × Nat), (∀ e ∈ ps, P e.1) ∧ Award gate ps S) ↔ S = 0 ∨ ∃ a, P a ∧ gate a := by
  constructor
  · rintro ⟨ps, hP, haw⟩
    refine (Nat.eq_zero_or_pos S).imp_right fun hS => Classical.byContradiction fun hno => ?_
    exact no_award gate ps S hS (fun e he hg => hno ⟨e.1, hP e he, hg⟩) haw
  · rintro (rfl | ⟨a, ha, hg⟩)
    · exact ⟨[], by simp, by simp [Award]⟩
    · exact ⟨[(a, S)], by simpa using ha, by simpa using award_of_pass gate a [] S hg⟩

theorem award_map_iff {α : Type} (gate : α → Prop) (xs : List α) (S : Nat) :
    (∃ ps : List (α × Nat), ps.map Prod.fst = xs ∧ Award gate ps S) ↔ S = 0 ∨ ∃ x ∈ xs, gate x := by
  constructor
  · rintro ⟨ps, rfl, haw⟩
    refine ((award_iff (fun a => a ∈ ps.map Prod.fst) gate S).1 ⟨ps, fun e he => List.mem_map_of_mem he, haw⟩).imp_right ?_
    exact fun h => h
  · rintro (rfl | ⟨x, hx, hg⟩)
    · refine ⟨xs.map (fun w => (w, 0)), fst_pad xs, seats_zero _ ?_, ?_⟩ <;>
        · intro e he
          obtain ⟨w, _, rfl⟩ := List.mem_map.1 he
          simp
    · obtain ⟨as, bs, rfl⟩ := List.append_of_mem hx
      obtain ⟨hs, hz⟩ := award_of_pass gate x (as ++ bs) S hg
      refine ⟨as.map (fun w => (w, 0)) ++ (x, S) :: bs.map (fun w => (w, 0)), ?_, ?_, ?_⟩
      · rw [List.map_append, List.map_cons, fst_pad, fst_pad]
      · simp only [List.map_append, List.map_cons, List.sum_append, List.sum_cons] at hs ⊢
        omega
      · intro e he
        apply hz e
        simp only [List.mem_append, List.mem_cons, List.map_append] at he ⊢
        rcases he with h | h | h
        · exact .inr (.inl h)
        · exact .inl h
        · exact .inr (.inr h)

theorem award_index_iff (gate : Nat → Prop) (n S : Nat) :
    (∃ ps : List (Nat × Nat), (∀ e ∈ ps, e.1 < n) ∧ Award gate ps S) ↔ S = 0 ∨ ∃ i, i < n ∧ gate i :=
  award_iff (· < n) gate S

theorem equal_passes_iff (num den n c : Nat) (hc : 0 < c) : passes num den (n * c) c ↔ num * n ≤ den := by
  unfold passes
  rw [← Nat.mul_assoc, Nat.mul_comm c den]
  exact Nat.mul_le_mul_right_iff hc

theorem getD_rep (m : Nat) : ∀ (n i : Nat), i < n → (List.replicate n m).getD i 0 = m
  | 0, _, h => absurd h (Nat.not_lt_zero _)
  | _ + 1, 0, _ => rfl
  | n + 1, i + 1, h => getD_rep m n i (Nat.lt_of_succ_lt_succ h)

/-- The same for every position: at most the constant, and 0 past the end. -/
theorem getD_rep_le (m : Nat) : ∀ n i : Nat, (List.replicate n m).getD i 0 ≤ m
  | 0, _ => by simp
  | _ + 1, 0 => Nat.le_refl _
  | n + 1, i + 1 => getD_rep_le m n i

/-- Equal shares with no condition on the votes: with no votes at all everyone reaches every share. -/
theorem equal_passes_exact (num den n c : Nat) : passes num den (n * c) c ↔ c = 0 ∨ num * n ≤ den := by
  rcases Nat.eq_zero_or_pos c with rfl | hc
  · simp [passes]
  · rw [equal_passes_iff num den n c hc]; omega

end WllLemmas.AwardExact
#print axioms WllLemmas.AwardExact.award_iff
#print axioms WllLemmas.AwardExact.award_map_iff
#print axioms WllLemmas.AwardExact.equal_passes_iff
