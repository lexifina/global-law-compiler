import Std

/- Column c lists the positions of its marks among b nonempty rows, in order.
   No nonemptiness condition on columns. Handles empty shapes as well. -/
namespace Wheel

def arc (b offset n : Nat) := (List.range' offset n).map (· % b)

def deal (b offset : Nat) : List Nat → List (List Nat)
  | [] => []
  | n :: ns => arc b offset n :: deal b (offset+n) ns

def Fits (b s : Nat) (xs : List Nat) (cols : List (List Nat)) : Prop :=
  cols.map List.length = xs ∧
  (∀ c ∈ cols, c.Nodup ∧ ∀ i ∈ c, i < b) ∧
  ∀ j < b, 0 < cols.flatten.count j ∧ cols.flatten.count j ≤ s

def Enough (b s : Nat) (xs : List Nat) :=
  (∀ x ∈ xs, x ≤ b) ∧ b ≤ xs.sum ∧ xs.sum ≤ s*b

private theorem join (b o n m : Nat) :
    arc b o n ++ arc b (o+n) m = arc b o (n+m) := by
  have h := @List.range'_append o n m 1
  rw [Nat.one_mul] at h
  unfold arc
  rw [← List.map_append, h]

private theorem fresh {o i b : Nat} (pos : 0 < i) (lt : i < b) :
    o % b ≠ (o+i) % b := by
  rw [← Nat.mod_add_mod]
  have := Nat.mod_lt o (by omega : 0 < b)
  by_cases h : o%b + i < b
  · rw [Nat.mod_eq_of_lt h]; omega
  · rw [Nat.mod_eq_sub_mod (by omega : o%b + i ≥ b),
        Nat.mod_eq_of_lt (by omega : o%b + i - b < b)]; omega

private theorem sparse {b n : Nat} (o : Nat) (h : n ≤ b) :
    (arc b o n).Nodup ∧ ∀ i ∈ arc b o n, i < b := by
  induction n generalizing o with
  | zero => simp [arc]
  | succ n ih =>
    have ht := ih (o+1) (by omega)
    show (o%b :: arc b (o+1) n).Nodup ∧ ∀ i ∈ o%b :: arc b (o+1) n, i < b
    refine ⟨List.nodup_cons.mpr ⟨?_, ht.1⟩, ?_⟩
    · simp only [arc, List.mem_map, List.mem_range']
      rintro ⟨_, ⟨i, hi, rfl⟩, e⟩
      exact fresh (o := o) (b := b) (i := 1+1*i) (by omega) (by omega)
        (by rw [← Nat.add_assoc]; exact e.symm)
    · intro i hi
      rcases List.mem_cons.mp hi with rfl|m
      · exact Nat.mod_lt _ (by omega)
      · exact ht.2 _ m

theorem chain (b o : Nat) (xs : List Nat) :
    (deal b o xs).flatten = arc b o xs.sum := by
  induction xs generalizing o with
  | nil => simp [arc, deal]
  | cons n ns ih => simp only [deal, List.flatten_cons, ih, join, List.sum_cons]

private theorem headCount {b r : Nat} (hr : r ≤ b) (j : Nat) :
    (arc b 0 r).count j = if j < r then 1 else 0 := by
  induction r with
  | zero => simp [arc]
  | succ r ih =>
    specialize ih (by omega)
    unfold arc at *
    rw [List.range'_1_concat, List.map_append, List.count_append, ih]
    simp only [List.map_singleton, Nat.zero_add, Nat.mod_eq_of_lt (by omega : r < b),
      List.count_cons, List.count_nil, beq_iff_eq]; split <;> split <;> split <;> omega

private theorem turn {b j : Nat} (hj : j < b) (n : Nat) :
    (arc b 0 (b+n)).count j = 1 + (arc b 0 n).count j := by
  have shift : arc b b n = arc b 0 n := by
    simp [arc, List.range'_eq_map_range, List.map_map, Function.comp_def]
  rw [← join, Nat.zero_add, shift, List.count_append, headCount (Nat.le_refl _), ite_eq_left hj]

theorem loads {b j : Nat} (hj : j < b) (xs : List Nat) :
    (deal b 0 xs).flatten.count j = xs.sum / b + (if j < xs.sum % b then 1 else 0) := by
  suffices ∀ q r : Nat, r ≤ b → (arc b 0 (r+b*q)).count j = q + (if j < r then 1 else 0) by
    rw [chain]
    have e := this (xs.sum/b) (xs.sum%b) (Nat.le_of_lt (Nat.mod_lt xs.sum (by omega : 0 < b)))
    rw [Nat.mod_add_div] at e; exact e
  intro q r h
  induction q with
  | zero => simp [headCount h]
  | succ q ih =>
    rw [Nat.mul_succ, ← Nat.add_assoc, Nat.add_comm _ b, turn hj, ih]; omega

theorem construct {b s : Nat} {xs : List Nat} (h : Enough b s xs) :
    Fits b s xs (deal b 0 xs) := by
  obtain ⟨ub, lo, hi⟩ := h
  refine ⟨?_, ?_, ?_⟩
  · suffices ∀ o, (deal b o xs).map List.length = xs from this _
    clear ub lo hi
    induction xs with
    | nil => simp [deal]
    | cons n ns ih => simp [deal, arc, ih]
  · clear lo hi
    suffices ∀ o, ∀ c ∈ deal b o xs, c.Nodup ∧ ∀ i ∈ c, i < b from this _
    induction xs with
    | nil => simp [deal]
    | cons n ns ih =>
      intro o c hc
      rw [deal, List.mem_cons] at hc
      rcases hc with rfl | hm
      · exact sparse _ (ub n (by simp))
      · exact ih (fun x hx => ub x (by simp [hx])) _ _ hm
  · intro j hj
    rw [loads hj]
    have bp : 0 < b := by omega
    have ha := Nat.mod_add_div xs.sum b
    rw [Nat.mul_comm] at ha
    have h1 := (Nat.le_div_iff_mul_le bp).mpr (by simpa using lo : 1*b ≤ xs.sum)
    have h2 := (Nat.mul_le_mul_right_iff bp).mp (by omega : xs.sum / b * b ≤ s*b)
    split
    · have := (Nat.mul_lt_mul_right bp).mp (by omega : xs.sum / b * b < s*b); omega
    · omega

private def weight (js : List Nat) (marks : List Nat) := (js.map (fun j => marks.count j)).sum

private theorem add (js : List Nat) (x : Nat) (ms : List Nat) :
    weight js (x::ms) = weight js ms + js.count x := by
  induction js with
  | nil => simp [weight]
  | cons j js ih =>
    unfold weight at *
    rw [List.map_cons, List.sum_cons, ih, List.map_cons, List.sum_cons, List.count_cons, List.count_cons]
    simp only [beq_iff_eq]; split <;> split <;> omega

private theorem total {b s : Nat} {ms : List Nat} (space : ∀ i ∈ ms, i < b)
    (load : ∀ j < b, 0 < ms.count j ∧ ms.count j ≤ s) :
    b ≤ ms.length ∧ ms.length ≤ s*b := by
  have eq : weight (List.range b) ms = ms.length := by
    clear load
    induction ms with
    | nil =>
      clear space
      induction b with
      | zero => simp [weight]
      | succ b ih => unfold weight at *; rw [List.range_succ, List.map_append, List.sum_append, ih]; simp
    | cons x ms ih =>
      have hx := space x (by simp)
      have hh := headCount (Nat.le_refl b) x
      have e : arc b 0 b = List.range b := by
        simp only [arc, List.range'_eq_map_range, List.map_map, Function.comp_def, Nat.zero_add]
        conv => rhs; rw [← List.map_id (List.range b)]
        apply List.map_congr_left; exact fun a ha => Nat.mod_eq_of_lt (List.mem_range.mp ha)
      rw [e, ite_eq_left hx] at hh
      rw [add, ih (fun i hi => space i (by simp [hi])), hh, List.length_cons]
  rw [← eq]
  suffices ∀ k ≤ b, k ≤ weight (List.range k) ms ∧ weight (List.range k) ms ≤ s*k from this _ (Nat.le_refl _)
  intro k
  induction k with
  | zero => simp [weight]
  | succ k ih =>
    intro hk
    specialize ih (by omega)
    have := load k hk
    unfold weight at *
    rw [List.range_succ, List.map_append, List.sum_append, List.map_singleton, List.sum_singleton, Nat.mul_succ]; omega

theorem exactFit (b s : Nat) (xs : List Nat) :
    (∃ cs, Fits b s xs cs) ↔ Enough b s xs := by
  constructor
  · rintro ⟨cs, rfl, hs, cap⟩
    have all : ∀ i ∈ cs.flatten, i < b := by
      intro i hi
      obtain ⟨c,hc,h⟩ := List.mem_flatten.mp hi
      exact (hs c hc).2 i h
    have t := total all cap
    rw [List.length_flatten] at t
    refine ⟨?_, t⟩
    intro x hx
    obtain ⟨c, hc, rfl⟩ := List.mem_map.mp hx
    have r : c ⊆ List.range b := fun {i} hi => List.mem_range.mpr ((hs c hc).2 i hi)
    simpa using (hs c hc).1.length_le_of_subset r
  · exact fun h => ⟨_, construct h⟩

#print axioms loads
#print axioms construct
#print axioms exactFit
end Wheel
