/-!
WllLemmas.Distinct (RDLN-I, le421-1r). Members of a roster are the distinct holders of its listed
posts. For ANY assignment of holders to pairwise-different posts: the member count never exceeds the
number of posts, equals it when no one holds two posts, and falls below it only if some person holds
two different posts. Standard axioms only, no sorry.
-/
namespace WllLemmas.Distinct

variable {α β : Type} [DecidableEq α]

/-- The distinct entries of a list (later occurrence kept). -/
def distinct : List α → List α
  | [] => []
  | x :: xs => if x ∈ xs then distinct xs else x :: distinct xs

theorem mem_distinct (l : List α) (y : α) : y ∈ distinct l ↔ y ∈ l := by
  induction l with
  | nil => simp [distinct]
  | cons x xs ih =>
    by_cases h : x ∈ xs
    · simp only [distinct, h, ite_true, ih, List.mem_cons]
      constructor
      · exact fun hy => Or.inr hy
      · rintro (rfl | hy)
        · exact h
        · exact hy
    · simp [distinct, h, ih]

theorem length_distinct_le (l : List α) : (distinct l).length ≤ l.length := by
  induction l with
  | nil => simp [distinct]
  | cons x xs ih =>
    by_cases h : x ∈ xs
    · simp only [distinct, h, ite_true, List.length_cons]; omega
    · simp only [distinct, h, ite_false, List.length_cons]; omega

/-- No repeated entry: every entry is kept. -/
theorem length_distinct_of_pairwise (l : List α) (hl : l.Pairwise (· ≠ ·)) :
    (distinct l).length = l.length := by
  induction l with
  | nil => simp [distinct]
  | cons x xs ih =>
    rw [List.pairwise_cons] at hl
    have h : x ∉ xs := fun hx => hl.1 x hx rfl
    simp only [distinct, h, ite_false, List.length_cons, ih hl.2]

theorem nodup_distinct (l : List α) : (distinct l).Nodup := by
  induction l with
  | nil => simp [distinct]
  | cons x xs ih =>
    by_cases h : x ∈ xs
    · simpa only [distinct, h, ite_true] using ih
    · simp only [distinct, h, ite_false]
      exact List.nodup_cons.2 ⟨fun m => h ((mem_distinct xs x).1 m), ih⟩

/-- Exact: n different people can be drawn from a list of post holders iff the list names at least n different people. -/
theorem board_iff (l : List α) (n : Nat) :
    (∃ board : List α, board.Nodup ∧ board.length = n ∧ ∀ p ∈ board, p ∈ l) ↔ n ≤ (distinct l).length := by
  constructor
  · rintro ⟨board, nd, rfl, sub⟩
    exact List.Nodup.length_le_of_subset nd fun p hp => (mem_distinct l p).2 (sub p hp)
  · intro h
    refine ⟨(distinct l).take n, (nodup_distinct l).sublist (List.take_sublist _ _), ?_,
      fun p hp => (mem_distinct l p).1 (List.mem_of_mem_take hp)⟩
    rw [List.length_take]; exact Nat.min_eq_left h

/-- Members of a roster: distinct holders of the listed posts. -/
def members (posts : List β) (holder : β → α) : List α := distinct (posts.map holder)

/-- Separate holders for the listed posts: as many members as posts. -/
theorem members_of_separate_listed (posts : List β) (hp : posts.Pairwise (· ≠ ·)) (holder : β → α)
    (sep : ∀ p ∈ posts, ∀ q ∈ posts, p ≠ q → holder p ≠ holder q) :
    (members posts holder).length = posts.length := by
  unfold members
  rw [length_distinct_of_pairwise _ (List.pairwise_map.2 (hp.imp_of_mem (fun a b h => sep _ a _ b h))),
    List.length_map]

theorem members_of_separate (posts : List β) (hp : posts.Pairwise (· ≠ ·)) (holder : β → α)
    (sep : ∀ p q, p ≠ q → holder p ≠ holder q) :
    (members posts holder).length = posts.length :=
  members_of_separate_listed posts hp holder fun p _ q _ => sep p q

/-- Fewer members than listed posts only if one person holds two different listed posts. -/
theorem shared_of_fewer (posts : List β) (hp : posts.Pairwise (· ≠ ·)) (holder : β → α)
    (fewer : (members posts holder).length < posts.length) :
    ∃ p ∈ posts, ∃ q ∈ posts, p ≠ q ∧ holder p = holder q := by
  apply Classical.byContradiction
  intro hne
  have sep : (posts.map holder).Pairwise (· ≠ ·) := by
    apply List.pairwise_map.2
    apply hp.imp_of_mem
    intro a b ha hb hab he
    exact hne ⟨a, ha, b, hb, hab, he⟩
  have := length_distinct_of_pairwise _ sep
  unfold members at fewer
  rw [this, List.length_map] at fewer
  exact Nat.lt_irrefl _ fewer

end WllLemmas.Distinct
