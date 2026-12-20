import Close
namespace Support.Positive
variable {n : Nat} (r : Positive n) (b : Bool)

/- Locally checkable certificate of an extremum: every asserted bit has a rank.
   Inspect only strictly smaller ranks. The opposite bits need an ordinary update
   check. No ordering or distinctness of equal-stage changes is required. -/
def earlier (x : Mask n) (a : Fin n → Nat) (t : Nat) : Mask n :=
  fun i => if a i < t then x i else !b

def ranked (x : Mask n) (a : Fin n → Nat) :=
  (Moves b (r.op x) x) ∧ ∀ i, x i = b → r.op (earlier b x a (a i)) i = b

def validate (x : Mask n) (a : Fin n → Nat) :=
  (List.finRange n).all fun i =>
    if x i = b then (r.op (earlier b x a (a i)) i == b) else (r.op x i != b)

theorem validator (x a) : r.validate b x a = true ↔ r.ranked b x a := by
  simp only [validate, List.all_eq_true, List.mem_finRange, true_implies, ranked]
  constructor
  · intro h
    constructor
    · intro i hi
      specialize h i
      by_cases hi' : x i = b
      · exact hi'
      · simp [hi',hi] at h
    · intro i hi; simpa [hi] using h i
  · rintro ⟨h,k⟩ i
    split <;> rename_i hi
    · simpa using k i hi
    · simp [show r.op x i ≠ b from fun e => hi (h i e)]

theorem certified {x a} (h : r.ranked b x a) : x = r.seq b n := by
  have lower := r.bound b h.1 n
  have upper : ∀ m i, a i < m → x i = b → r.seq b n i = b := by
    intro m
    induction m with
    | zero => intro i hi; omega
    | succ m ih =>
      intro i hi e
      have u : Moves b (earlier b x a (a i)) (r.seq b n) := by
        intro j hj
        unfold earlier at hj
        split at hj <;> rename_i hj'
        · exact ih j (by omega) hj
        · cases b <;> simp at hj
      rw [← r.fixed b]
      exact r.map b u i (h.2 i e)
  funext i
  have hu := upper (a i + 1) i (by omega)
  specialize lower i
  generalize r.seq b n i = c at *
  cases b <;> cases e : x i <;> cases c <;> simp_all

/- A bounded rank by first derivation time (zero-indexed updates). -/
private theorem reaches {i : Fin n} {k : Nat} (e : r.seq b k i = b) :
    ∃ j, j < k ∧ r.seq b (j+1) i = b ∧ (∀ t ≤ j, r.seq b t i ≠ b) := by
  induction k with
  | zero => cases b <;> simp [seq] at e
  | succ k ih =>
    by_cases h : r.seq b k i = b
    · obtain ⟨j,jk,u,v⟩ := ih h
      exact ⟨j,by omega,u,v⟩
    refine ⟨k,by omega,e,?_⟩
    intro t ht et
    apply h
    obtain ⟨d,rfl⟩ := Nat.exists_eq_add_of_le ht
    clear h ih e ht
    induction d with
    | zero => exact et
    | succ d ih => exact r.step b (t+d) i ih

theorem exactRanks (x : Mask n) : x = r.seq b n ↔
    ∃ a : Fin n → Nat, (∀ i, a i < n) ∧ r.validate b x a = true := by
  refine ⟨?_, ?_⟩
  · rintro rfl
    have prepare : ∀ i, ∃ j, j < n ∧ (r.seq b n i = b →
        r.seq b (j+1) i = b ∧ (∀ t ≤ j, r.seq b t i ≠ b)) := by
      intro i
      by_cases h : r.seq b n i = b
      · obtain ⟨j,u,v,w⟩ := r.reaches b h; exact ⟨j,u,fun _ => ⟨v,w⟩⟩
      · exact ⟨i.val, i.isLt, fun e => False.elim (h e)⟩
    let a i := Classical.choose (prepare i)
    have aux (i) := Classical.choose_spec (prepare i)
    refine ⟨a,fun i => (aux i).1, (r.validator b _ _).mpr ⟨?_,?_⟩⟩
    · rw [r.fixed b]; exact fun _ => id
    · intro i e
      apply r.map b (x := r.seq b (a i)) _ i ((aux i).2 e).1
      intro j hj
      have ej : r.seq b n j = b := r.bound b (x := r.seq b n)
        (by rw [r.fixed b]; exact fun _ => id) _ j hj
      have hlt : a j < a i := Nat.lt_of_not_ge (fun h => ((aux j).2 ej).2 (a i) h hj)
      simp [earlier,hlt,ej]
  · rintro ⟨a,_,h⟩
    exact r.certified b ((r.validator b x a).mp h)
end Support.Positive
