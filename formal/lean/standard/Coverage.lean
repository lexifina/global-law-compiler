import Keys
namespace Packed

def cube : Nat → List (List Bool)
  | 0 => [[]]
  | k+1 => (cube k).map (List.cons false) ++ (cube k).map (List.cons true)

theorem cubeSize (k : Nat) : (cube k).length = 2^k := by
  induction k with
  | zero => rfl
  | succ k ih => simp [cube, ih, Nat.pow_succ, Nat.mul_two]

theorem inCube (m : List Bool) (k : Nat) (h : m.length = k) : m ∈ cube k := by
  subst k
  induction m with
  | nil => simp [cube]
  | cons b bs ih =>
    rw [List.length_cons, cube, List.mem_append]
    cases b with
    | false => exact Or.inl (List.mem_map.mpr ⟨bs, ih, rfl⟩)
    | true => exact Or.inr (List.mem_map.mpr ⟨bs, ih, rfl⟩)

-- A missing mask would give one too many distinct elements.
theorem full {n k : Nat} (f : Nat → List Bool) (length : ∀ i, (f i).length = k)
    (injects : ∀ i j, i < j → j < n → f i ≠ f j) (size : n = 2^k)
    (m : List Bool) (hm : m.length = k) : ∃ i, i < n ∧ f i = m := by
  have unique : ((List.range n).map f).Nodup := by
    apply List.pairwise_map.mpr
    apply List.Pairwise.imp_of_mem _ List.pairwise_lt_range
    intro i j _ hj hij
    exact injects i j hij (List.mem_range.mp hj)
  have inside : m :: (List.range n).map f ⊆ cube k := by
    intro b hb
    rcases List.mem_cons.mp hb with eq | ha
    · exact eq.symm ▸ inCube m k hm
    · rcases List.mem_map.mp ha with ⟨i, _, h⟩
      exact h ▸ inCube (f i) k (length i)
  have mem : m ∈ (List.range n).map f := by
    apply Decidable.byContradiction
    intro missing
    have le := (List.nodup_cons.mpr ⟨missing, unique⟩).length_le_of_subset inside
    simp [cubeSize, size] at le
    omega
  simpa using List.mem_map.mp mem

variable {n u s rv rt : Nat} {ps : List Nat} {v t : Column}

def key (s : Nat) (ps : List Nat) (c : Column) (i : Nat) :=
  score c (bit i s) (faces ps i)

theorem monotone (unit : Contains n u (fun _ => 1)) (a : v.room)
    {gap : Nat} (hg : gap ≤ 1) (pass : chain n u (columnPack u s ps v) rv gap) :
    ∀ i j, i < j → j < n → key s ps v i + gap ≤ key s ps v j :=
  ordered unit (fun _ _ => score_small a _ _) (packed unit s ps a) hg pass

theorem seen (strict : ∀ i j, i < j → j < n → key s ps v i + 1 ≤ key s ps v j)
    (size : n = 2^(ps.length+1)) (b : Bool) (m : List Bool) (hm : m.length = ps.length) :
    ∃ i, i < n ∧ bit i s = b ∧ faces ps i = m := by
  let f := fun i => bit i s :: faces ps i
  have inj : ∀ i j, i < j → j < n → f i ≠ f j := by
    intro i j hij hj same
    obtain ⟨h₁,h₂⟩ := List.cons.inj same
    have := strict i j hij hj
    unfold key at this
    rw [h₁, h₂] at this
    omega
  have := full f (by simp [f, faces]) inj size (b::m) (by simp [hm])
  simpa [f] using this
end Packed
