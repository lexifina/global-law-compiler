/-!
WllLemmas.BoardSize. How many people a body can have when the text lists who must sit on it. People are numbers; the
listed people `req` are different persons.
* `board_iff`  : a body of n different people that includes everyone listed exists iff n is at least the number listed.
* `closed_iff` : a body made up of exactly the people listed has n members iff n is the number listed.
The control is the other direction: the body exists at every size from the number listed upwards.
-/
namespace WllLemmas.BoardSize

theorem fresh (l : List Nat) : ∃ x, x ∉ l := by
  refine ⟨l.sum + 1, fun h => ?_⟩
  have : ∀ (l : List Nat) (x : Nat), x ∈ l → x ≤ l.sum := by
    intro l
    induction l with
    | nil => intro x h; simp at h
    | cons a l ih =>
      intro x h
      rw [List.sum_cons]
      rcases List.mem_cons.1 h with rfl | h
      · omega
      · have := ih x h; omega
  have := this l _ h
  omega

theorem board_iff (req : List Nat) (d : req.Nodup) (n : Nat) :
    (∃ board : List Nat, board.Nodup ∧ req ⊆ board ∧ board.length = n) ↔ req.length ≤ n := by
  constructor
  · rintro ⟨board, _, hs, rfl⟩
    exact d.length_le_of_subset hs
  · intro h
    obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le h
    clear h
    induction k with
    | zero => exact ⟨req, d, fun _ h => h, rfl⟩
    | succ k ih =>
      obtain ⟨board, hd, hs, hl⟩ := ih
      obtain ⟨x, hx⟩ := fresh board
      exact ⟨x :: board, List.nodup_cons.2 ⟨hx, hd⟩, fun _ h => List.mem_cons_of_mem _ (hs h), by simp [hl]; omega⟩

theorem closed_iff (req : List Nat) (d : req.Nodup) (n : Nat) :
    (∃ board : List Nat, board.Nodup ∧ board ⊆ req ∧ req ⊆ board ∧ board.length = n) ↔ n = req.length := by
  constructor
  · rintro ⟨board, hd, hb, hr, rfl⟩
    exact Nat.le_antisymm (hd.length_le_of_subset hb) (d.length_le_of_subset hr)
  · rintro rfl
    exact ⟨req, d, fun _ h => h, fun _ h => h, rfl⟩

end WllLemmas.BoardSize
#print axioms WllLemmas.BoardSize.board_iff
#print axioms WllLemmas.BoardSize.closed_iff
