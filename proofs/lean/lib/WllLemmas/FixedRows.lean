import Std
namespace WllLemmas.FixedRows
/-- For any assignment agreeing with each published row, its total plus
any unlisted reserve is bounded above iff the published sum plus that
reserve is. Works independently of the ordering of the implementation
and does not require unique quantities. Used by lns-le409-190710. -/
theorem bound {α : Type} (rows : List (α × Nat)) (f : α → Nat)
    (agree : ∀ r ∈ rows, f r.1 = r.2) (extra cap : Nat) :
    (rows.map (fun r => f r.1)).sum + extra ≤ cap ↔
    (rows.map Prod.snd).sum + extra ≤ cap := by
  have h : rows.map (fun r => f r.1) = rows.map Prod.snd :=
    List.map_congr_left agree
  rw [h]
/-- A table whose keys differ can be followed: some assignment agrees with every row. -/
theorem realise {α : Type} [DecidableEq α] : ∀ rows : List (α × Nat), (rows.map Prod.fst).Nodup →
    ∃ f : α → Nat, ∀ r ∈ rows, f r.1 = r.2
  | [], _ => ⟨fun _ => 0, fun _ h => nomatch h⟩
  | (a, n) :: rest, nd => by
    rw [List.map_cons, List.nodup_cons] at nd
    obtain ⟨f, hf⟩ := realise rest nd.2
    refine ⟨fun x => if x = a then n else f x, fun r hr => ?_⟩
    rcases List.mem_cons.1 hr with rfl | hr
    · simp
    · have ne : r.1 ≠ a := fun e => by
        have m := List.mem_map_of_mem (f := Prod.fst) hr
        rw [e] at m; exact nd.1 m
      simp only [ne, if_false]; exact hf r hr
/-- Exact: a total can be met together with every row iff it is the sum of the rows. -/
theorem total_iff {α : Type} [DecidableEq α] (rows : List (α × Nat)) (nd : (rows.map Prod.fst).Nodup) (total : Nat) :
    (∃ f : α → Nat, (∀ r ∈ rows, f r.1 = r.2) ∧ (rows.map (fun r => f r.1)).sum = total) ↔
      total = (rows.map Prod.snd).sum := by
  constructor
  · rintro ⟨f, h, t⟩; rw [← t, List.map_congr_left h]
  · intro t
    obtain ⟨f, h⟩ := realise rows nd
    exact ⟨f, h, by rw [t, List.map_congr_left h]⟩
/-- The same with a reserve outside the rows: the total can be met iff it is at least the sum of the rows. -/
theorem total_with_reserve_iff {α : Type} [DecidableEq α] (rows : List (α × Nat)) (nd : (rows.map Prod.fst).Nodup)
    (total : Nat) :
    (∃ (f : α → Nat) (reserve : Nat), (∀ r ∈ rows, f r.1 = r.2) ∧ (rows.map (fun r => f r.1)).sum + reserve = total) ↔
      (rows.map Prod.snd).sum ≤ total := by
  constructor
  · rintro ⟨f, x, h, t⟩; rw [← t, List.map_congr_left h]; exact Nat.le_add_right _ _
  · intro t
    obtain ⟨f, h⟩ := realise rows nd
    exact ⟨f, total - (rows.map Prod.snd).sum, h, by rw [List.map_congr_left h]; omega⟩
#print axioms total_iff
#print axioms total_with_reserve_iff
end WllLemmas.FixedRows
