import NatCore
/-!
# Faults of a numbered sequence, stated exactly and decided on its runs

A numbered sequence is written by its maximal runs of consecutive numbers: `runs [(1,4), (4,9)]` is
`1, 2, 3, 4, 4, 5, …, 9`. A fault (a number repeated next to itself, or numbers left out) can only sit at the border
between two runs, so the checkers below read the runs and never the whole sequence. Both are proved sound and
complete for every input (`repeatDefect_iff`, `jumpDefect_iff`); each theorem about one list is an instance.

Encoded: the labels of one list in document order. Not encoded, and to be judged from the text: whether the labels
belong to one list of the law, and whether an omission is meant (a repealed or reserved number).
-/
namespace SeqFaults
open National Juris

/-- `l, l+1, …, l+n`. -/
def up (l : Nat) : Nat → List Nat
  | 0 => [l]
  | n + 1 => l :: up (l + 1) n

/-- The sequence written by its runs `(first, last)`. -/
def runs : List (Nat × Nat) → List Nat
  | [] => []
  | r :: rs => up r.1 (r.2 - r.1) ++ runs rs

/-- The same sequence over the integers (the type of `National.Clean`). -/
def ints (xs : List Nat) : List Int := xs.map Int.ofNat

/-- Neighbours with the position of the first, counted from `i`. -/
def nb (i : Nat) : List Nat → List (Nat × Nat × Nat)
  | a :: b :: t => (i, a, b) :: nb (i + 1) (b :: t)
  | _ => []

/-- The borders between runs: position and number of the last label before, first label after. -/
def borders (i : Nat) : List (Nat × Nat) → List (Nat × Nat × Nat)
  | r :: s :: t => (i + (r.2 - r.1), r.1 + (r.2 - r.1), s.1) :: borders (i + (r.2 - r.1) + 1) (s :: t)
  | _ => []

theorem mem_nb : ∀ (xs : List Nat) (i j a b : Nat),
    (j, a, b) ∈ nb i xs ↔ ∃ k, j = i + k ∧ xs[k]? = some a ∧ xs[k + 1]? = some b
  | [], i, j, a, b => by simp [nb]
  | [x], i, j, a, b => by simp [nb]
  | x :: y :: t, i, j, a, b => by
    rw [nb, List.mem_cons, mem_nb (y :: t)]
    constructor
    · rintro (h | ⟨k, rfl, h1, h2⟩)
      · obtain ⟨rfl, rfl, rfl⟩ := by simpa using h
        exact ⟨0, rfl, rfl, rfl⟩
      · exact ⟨k + 1, by omega, by simpa using h1, by simpa using h2⟩
    · rintro ⟨k, rfl, h1, h2⟩
      cases k with
      | zero => left; simp at h1 h2; simp [h1, h2]
      | succ k => right; exact ⟨k, by omega, by simpa using h1, by simpa using h2⟩

/-- Inside a run nothing happens: a property of neighbours that never holds of `a, a+1` holds only at the border. -/
theorem nb_up (p : Nat → Nat → Bool) (hp : ∀ a, p a (a + 1) = false) (y : Nat) (t : List Nat) :
    ∀ (n l i : Nat), (nb i (up l n ++ y :: t)).filter (fun q => p q.2.1 q.2.2) =
      ((i + n, l + n, y) :: nb (i + n + 1) (y :: t)).filter (fun q => p q.2.1 q.2.2)
  | 0, l, i => rfl
  | n + 1, l, i => by
    have ih := nb_up p hp y t n (l + 1) (i + 1)
    have e : nb i (up l (n + 1) ++ y :: t) = (i, l, l + 1) :: nb (i + 1) (up (l + 1) n ++ y :: t) := by
      cases n <;> rfl
    rw [e, List.filter_cons_of_neg (by simp [hp]), ih,
      show i + 1 + n = i + (n + 1) by omega, show l + 1 + n = l + (n + 1) by omega]

theorem nb_up_nil (p : Nat → Nat → Bool) (hp : ∀ a, p a (a + 1) = false) :
    ∀ (n l i : Nat), (nb i (up l n)).filter (fun q => p q.2.1 q.2.2) = []
  | 0, l, i => rfl
  | n + 1, l, i => by
    have e : nb i (up l (n + 1)) = (i, l, l + 1) :: nb (i + 1) (up (l + 1) n) := by cases n <;> rfl
    rw [e, List.filter_cons_of_neg (by simp [hp]), nb_up_nil p hp n]

theorem runs_cons (r : Nat × Nat) (rs : List (Nat × Nat)) : ∃ t, runs (r :: rs) = r.1 :: t := by
  unfold runs; cases r.2 - r.1 <;> simp [up]

theorem nb_runs (p : Nat → Nat → Bool) (hp : ∀ a, p a (a + 1) = false) : ∀ (R : List (Nat × Nat)) (i : Nat),
    (nb i (runs R)).filter (fun q => p q.2.1 q.2.2) = (borders i R).filter (fun q => p q.2.1 q.2.2)
  | [], i => rfl
  | [r], i => by simpa [runs, borders] using nb_up_nil p hp (r.2 - r.1) r.1 i
  | r :: s :: t, i => by
    obtain ⟨u, hu⟩ := runs_cons s t
    rw [runs, hu, nb_up p hp, borders, List.filter_cons, List.filter_cons, ← hu, nb_runs p hp (s :: t)]

/-- Neighbours of the sequence with a property that consecutive numbers never have: exactly those borders. -/
theorem next_iff (p : Nat → Nat → Bool) (hp : ∀ a, p a (a + 1) = false) (R : List (Nat × Nat)) (i a b : Nat) :
    ((runs R)[i]? = some a ∧ (runs R)[i + 1]? = some b ∧ p a b = true) ↔
      (i, a, b) ∈ (borders 0 R).filter (fun q => p q.2.1 q.2.2) := by
  rw [← nb_runs p hp, List.mem_filter, mem_nb]
  constructor
  · rintro ⟨h1, h2, h3⟩; exact ⟨⟨i, by omega, h1, h2⟩, h3⟩
  · rintro ⟨⟨k, hk, h1, h2⟩, h3⟩
    obtain rfl : i = k := by omega
    exact ⟨h1, h2, h3⟩

theorem split_at {α : Type} {xs : List α} {i : Nat} {a b : α} (h1 : xs[i]? = some a) (h2 : xs[i + 1]? = some b) :
    xs = xs.take i ++ a :: b :: xs.drop (i + 2) := by
  obtain ⟨hi, rfl⟩ := List.getElem?_eq_some_iff.mp h1
  obtain ⟨hj, rfl⟩ := List.getElem?_eq_some_iff.mp h2
  have e1 := List.drop_eq_getElem_cons hi
  have e2 := List.drop_eq_getElem_cons hj
  rw [show i + 2 = i + 1 + 1 from rfl, ← e2, ← e1, List.take_append_drop]

/-- Sorted (weakly, or strictly) exactly when every pair of neighbours is. -/
theorem pairwise_iff_next (r : Nat → Nat → Prop) (tr : ∀ a b c, r a b → r b c → r a c) :
    ∀ xs : List Nat, xs.Pairwise r ↔ ∀ i a b, xs[i]? = some a → xs[i + 1]? = some b → r a b
  | [] => by simp
  | [x] => by simp
  | x :: y :: t => by
    rw [List.pairwise_cons, pairwise_iff_next r tr (y :: t)]
    constructor
    · rintro ⟨h1, h2⟩ i a b ha hb
      cases i with
      | zero => simp at ha hb; subst ha hb; exact h1 _ (by simp)
      | succ i => exact h2 i a b (by simpa using ha) (by simpa using hb)
    · intro h
      have hyt : ∀ i a b, (y :: t)[i]? = some a → (y :: t)[i + 1]? = some b → r a b :=
        fun i a b ha hb => h (i + 1) a b (by simpa using ha) (by simpa using hb)
      refine ⟨?_, hyt⟩
      have hxy : r x y := h 0 x y rfl rfl
      intro z hz
      rcases List.mem_cons.mp hz with rfl | hz
      · exact hxy
      · exact tr _ _ _ hxy (List.rel_of_pairwise_cons ((pairwise_iff_next r tr (y :: t)).mpr hyt) hz)

/-! ### A number given twice in a row -/

/-- The labels never go down, and `L` is exactly the list of places (position from 0, number) where a label is
followed by the same label; there is at least one, and a label occurs once more often than it is listed. -/
structure RepeatDefect (R L : List (Nat × Nat)) : Prop where
  sorted : (runs R).Pairwise (· ≤ ·)
  nonempty : L ≠ []
  exact : ∀ i a, ((runs R)[i]? = some a ∧ (runs R)[i + 1]? = some a) ↔ (i, a) ∈ L
  often : ∀ a ∈ runs R, (runs R).count a = (L.filter (·.2 == a)).length + 1

def reps (R : List (Nat × Nat)) : List (Nat × Nat) :=
  ((borders 0 R).filter (fun q => q.2.1 == q.2.2)).map (fun q => (q.1, q.2.1))

/-- The checker: the borders never go down and those that repeat are, in order, `L`. -/
def chkRepeat (R L : List (Nat × Nat)) : Bool :=
  (borders 0 R).all (fun q => q.2.1 ≤ q.2.2) && (!L.isEmpty && reps R == L)

theorem mem_reps (R : List (Nat × Nat)) (i a : Nat) :
    ((runs R)[i]? = some a ∧ (runs R)[i + 1]? = some a) ↔ (i, a) ∈ reps R := by
  have h := next_iff (fun a b => a == b) (by simp) R i a a
  simp only [beq_self_eq_true, and_true] at h
  rw [h, reps, List.mem_map]
  constructor
  · intro h; exact ⟨_, h, rfl⟩
  · rintro ⟨⟨j, x, y⟩, h, e⟩
    have h' := (List.mem_filter.mp h).2
    simp at h' e; obtain ⟨rfl, rfl⟩ := e; subst h'; exact h

theorem all_le_iff (R : List (Nat × Nat)) :
    (borders 0 R).all (fun q => q.2.1 ≤ q.2.2) = true ↔ (runs R).Pairwise (· ≤ ·) := by
  rw [pairwise_iff_next (· ≤ ·) (fun _ _ _ => Nat.le_trans), List.all_eq_true]
  constructor
  · intro h i a b ha hb
    by_cases hab : a ≤ b
    · exact hab
    · have m := (next_iff (fun a b => decide (b < a)) (by simp) R i a b).mp ⟨ha, hb, by simp; omega⟩
      simpa using h _ (List.mem_filter.mp m).1
  · rintro h ⟨i, a, b⟩ hq
    by_cases hab : a ≤ b
    · simpa using hab
    · have m := (next_iff (fun a b => decide (b < a)) (by simp) R i a b).mpr
        (List.mem_filter.mpr ⟨hq, by simp; omega⟩)
      exact absurd (h i a b m.1 m.2.1) hab

/-- In a sorted list a label occurs once more often than it is followed by itself. -/
theorem count_nb (a : Nat) : ∀ (xs : List Nat) (i : Nat), xs.Pairwise (· ≤ ·) → a ∈ xs →
    xs.count a = ((nb i xs).filter (fun q => q.2.1 == a && q.2.2 == a)).length + 1
  | [], _, _, h => by simp at h
  | [x], _, _, h => by simp at h; subst h; simp [nb]
  | x :: y :: t, i, hs, h => by
    have ih := count_nb a (y :: t) (i + 1) (List.pairwise_cons.mp hs).2
    have hxy : ∀ z ∈ y :: t, x ≤ z := (List.pairwise_cons.mp hs).1
    have hyz : ∀ z ∈ t, y ≤ z := (List.pairwise_cons.mp (List.pairwise_cons.mp hs).2).1
    rw [nb]
    by_cases hx : x = a
    · subst hx
      by_cases hy : y = x
      · subst hy
        rw [List.count_cons_self, ih (by simp), List.filter_cons_of_pos (by simp)]; rfl
      · have hn : x ∉ y :: t := by
          intro hm
          rcases List.mem_cons.mp hm with e | hm
          · exact hy e.symm
          · have := hxy y (by simp); have := hyz x hm; omega
        have hnil : (nb (i + 1) (y :: t)).filter (fun q => q.2.1 == x && q.2.2 == x) = [] := by
          rw [List.filter_eq_nil_iff]
          rintro ⟨j, u, v⟩ hq
          obtain ⟨k, _, h1, _⟩ := (mem_nb _ _ _ _ _).mp hq
          have hu := List.mem_of_getElem? h1
          simp; rintro rfl; exact absurd hu hn
        rw [List.count_cons_self, List.count_eq_zero.mpr hn, List.filter_cons_of_neg (by simp [hy]), hnil]; rfl
    · have hm : a ∈ y :: t := by simpa [Ne.symm hx] using h
      rw [List.count_cons_of_ne hx, ih hm, List.filter_cons_of_neg (by simp [hx])]

theorem count_reps (R : List (Nat × Nat)) (h : (runs R).Pairwise (· ≤ ·)) (a : Nat) (ha : a ∈ runs R) :
    (runs R).count a = ((reps R).filter (·.2 == a)).length + 1 := by
  have key : ∀ l : List (Nat × Nat × Nat), l.filter (fun q => q.2.1 == a && q.2.2 == a) =
      (l.filter (fun q => q.2.1 == q.2.2)).filter (fun q => q.2.1 == a) := by
    intro l; rw [List.filter_filter]; apply List.filter_congr; rintro ⟨i, x, y⟩ _
    rw [Bool.eq_iff_iff]; simp only [Bool.and_eq_true, beq_iff_eq]; omega
  rw [count_nb a _ 0 h ha, key, nb_runs (fun a b => a == b) (by simp), reps, List.filter_map, List.length_map]
  rfl

/-- Sound: an accepted certificate is right, for every sequence. -/
theorem repeatDefect (R L : List (Nat × Nat)) (h : chkRepeat R L = true) : RepeatDefect R L := by
  simp only [chkRepeat, Bool.and_eq_true, beq_iff_eq] at h
  refine ⟨(all_le_iff R).mp h.1, ?_, fun i a => by rw [mem_reps, h.2.2],
    fun a ha => by rw [← h.2.2]; exact count_reps R ((all_le_iff R).mp h.1) a ha⟩
  rintro rfl; simp at h

/-- Complete, up to the order in which the places are listed. -/
theorem repeatDefect_iff (R : List (Nat × Nat)) :
    RepeatDefect R (reps R) ↔ chkRepeat R (reps R) = true := by
  constructor
  · intro h; simp only [chkRepeat, Bool.and_eq_true, beq_iff_eq, and_true]
    exact ⟨(all_le_iff R).mpr h.sorted, by simpa using h.nonempty⟩
  · exact repeatDefect R _

theorem ints_split {xs : List Nat} {i a b : Nat} (h1 : xs[i]? = some a) (h2 : xs[i + 1]? = some b) :
    ∃ l r, ints xs = l ++ (a : Int) :: (b : Int) :: r := by
  refine ⟨ints (xs.take i), ints (xs.drop (i + 2)), ?_⟩
  conv => lhs; rw [split_at h1 h2]
  simp [ints]

/-- What the certificate says in the terms of `NatCore`: the sequence is not clean, for each listed place. -/
theorem RepeatDefect.notClean {R L : List (Nat × Nat)} (h : RepeatDefect R L) {i a : Nat} (hm : (i, a) ∈ L) :
    ¬ Clean (ints (runs R)) ∧ doubled (ints (runs R)) = true ∧
      ∃ l r, ints (runs R) = l ++ (a : Int) :: (a : Int) :: r := by
  obtain ⟨h1, h2⟩ := (h.exact i a).mpr hm
  obtain ⟨l, r, e⟩ := ints_split h1 h2
  refine ⟨fun hc => ?_, (doubled_spec _).mpr ⟨l, _, r, e⟩, l, r, e⟩
  have := hc.1; rw [e] at this
  simp [List.nodup_append] at this

/-- Two different places carry the same label, so the labels do not tell the units apart. -/
theorem RepeatDefect.notNodup {R L : List (Nat × Nat)} (h : RepeatDefect R L) : ¬ (runs R).Nodup := by
  obtain ⟨⟨i, a⟩, hm⟩ := List.exists_mem_of_ne_nil L h.nonempty
  obtain ⟨h1, h2⟩ := (h.exact i a).mpr hm
  intro hn; rw [split_at h1 h2] at hn
  simp [List.nodup_append] at hn

/-! ### Numbers left out -/

/-- The labels strictly increase, and `L` is exactly the list of places (position from 0, label, next label) where
at least one number is left out; there is at least one. -/
structure JumpDefect (R : List (Nat × Nat)) (L : List (Nat × Nat × Nat)) : Prop where
  sorted : (runs R).Pairwise (· < ·)
  nonempty : L ≠ []
  exact : ∀ i a b, ((runs R)[i]? = some a ∧ (runs R)[i + 1]? = some b ∧ a + 1 < b) ↔ (i, a, b) ∈ L

def skips (R : List (Nat × Nat)) : List (Nat × Nat × Nat) :=
  (borders 0 R).filter (fun q => decide (q.2.1 + 1 < q.2.2))

def chkJump (R : List (Nat × Nat)) (L : List (Nat × Nat × Nat)) : Bool :=
  (borders 0 R).all (fun q => q.2.1 < q.2.2) && (!L.isEmpty && skips R == L)

theorem all_lt_iff (R : List (Nat × Nat)) :
    (borders 0 R).all (fun q => q.2.1 < q.2.2) = true ↔ (runs R).Pairwise (· < ·) := by
  rw [pairwise_iff_next (· < ·) (fun _ _ _ => Nat.lt_trans), List.all_eq_true]
  constructor
  · intro h i a b ha hb
    by_cases hab : a < b
    · exact hab
    · have m := (next_iff (fun a b => decide (b ≤ a)) (by simp) R i a b).mp ⟨ha, hb, by simp; omega⟩
      simpa using h _ (List.mem_filter.mp m).1
  · rintro h ⟨i, a, b⟩ hq
    by_cases hab : a < b
    · simpa using hab
    · have m := (next_iff (fun a b => decide (b ≤ a)) (by simp) R i a b).mpr
        (List.mem_filter.mpr ⟨hq, by simp; omega⟩)
      exact absurd (h i a b m.1 m.2.1) hab

theorem mem_skips (R : List (Nat × Nat)) (i a b : Nat) :
    ((runs R)[i]? = some a ∧ (runs R)[i + 1]? = some b ∧ a + 1 < b) ↔ (i, a, b) ∈ skips R := by
  have h := next_iff (fun a b => decide (a + 1 < b)) (by simp) R i a b
  rwa [decide_eq_true_eq] at h

theorem jumpDefect (R : List (Nat × Nat)) (L : List (Nat × Nat × Nat)) (h : chkJump R L = true) : JumpDefect R L := by
  simp only [chkJump, Bool.and_eq_true, beq_iff_eq] at h
  refine ⟨(all_lt_iff R).mp h.1, ?_, fun i a b => by rw [mem_skips, h.2.2]⟩
  rintro rfl; simp at h

theorem jumpDefect_iff (R : List (Nat × Nat)) : JumpDefect R (skips R) ↔ chkJump R (skips R) = true := by
  constructor
  · intro h; simp only [chkJump, Bool.and_eq_true, beq_iff_eq, and_true]
    exact ⟨(all_lt_iff R).mpr h.sorted, by simpa using h.nonempty⟩
  · exact jumpDefect R _

theorem JumpDefect.notClean {R : List (Nat × Nat)} {L : List (Nat × Nat × Nat)} (h : JumpDefect R L) :
    ¬ Clean (ints (runs R)) ∧ jumps (ints (runs R)) = true ∧
      ∃ l a b r, ints (runs R) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b := by
  obtain ⟨⟨i, a, b⟩, hm⟩ := List.exists_mem_of_ne_nil L h.nonempty
  obtain ⟨h1, h2, h3⟩ := (h.exact i a b).mpr hm
  obtain ⟨l, r, e⟩ := ints_split h1 h2
  have w : ∃ l a b r, ints (runs R) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
    ⟨l, a, b, r, e, (a : Int) + 1, by omega, by omega⟩
  exact ⟨fun hc => hc.2 w, (jump_spec _).mpr w, w⟩

/-- The numbers left out, exactly: a number between two labels is missing iff it lies inside a listed gap. -/
theorem JumpDefect.missing {R : List (Nat × Nat)} {L : List (Nat × Nat × Nat)} (h : JumpDefect R L) (z : Nat) :
    (z ∉ runs R ∧ (∃ a ∈ runs R, a < z) ∧ ∃ b ∈ runs R, z < b) ↔ ∃ i a b, (i, a, b) ∈ L ∧ a < z ∧ z < b := by
  have mono : ∀ (i j a b : Nat), (runs R)[i]? = some a → (runs R)[j]? = some b → i < j → a < b := by
    intro i j a b ha hb hij
    obtain ⟨hi, rfl⟩ := List.getElem?_eq_some_iff.mp ha
    obtain ⟨hj, rfl⟩ := List.getElem?_eq_some_iff.mp hb
    exact List.pairwise_iff_getElem.mp h.sorted i j hi hj hij
  constructor
  · rintro ⟨hz, ⟨a, ha, haz⟩, b, hb, hzb⟩
    obtain ⟨i, hi⟩ := List.mem_iff_getElem?.mp ha
    obtain ⟨j, hj⟩ := List.mem_iff_getElem?.mp hb
    -- walk from i to j: at the last label below z the next one is above z
    have key : ∀ (n i a : Nat), (runs R)[i]? = some a → a < z → i + n = j →
        ∃ i a b, (i, a, b) ∈ L ∧ a < z ∧ z < b := by
      intro n
      induction n with
      | zero => intro i a hi haz e; obtain rfl : i = j := by omega
                rw [hi] at hj; cases hj; omega
      | succ n ih =>
        intro i a hi haz e
        obtain ⟨hjl, _⟩ := List.getElem?_eq_some_iff.mp hj
        have hc : (runs R)[i + 1]? = some ((runs R)[i + 1]'(by omega)) := List.getElem?_eq_getElem _
        generalize (runs R)[i + 1]'(by omega) = c at hc
        have hzc : z ≠ c := fun e => hz (e ▸ List.mem_of_getElem? hc)
        by_cases hcz : c < z
        · exact ih (i + 1) c hc hcz (by omega)
        · exact ⟨i, a, c, (h.exact i a c).mp ⟨hi, hc, by omega⟩, haz, by omega⟩
    have hij : i < j := by
      rcases Nat.lt_trichotomy i j with h1 | h1 | h1
      · exact h1
      · subst h1; rw [hi] at hj; cases hj; omega
      · have := mono j i b a hj hi h1; omega
    exact key (j - i) i a hi haz (by omega)
  · rintro ⟨i, a, b, hm, haz, hzb⟩
    obtain ⟨h1, h2, _⟩ := (h.exact i a b).mpr hm
    refine ⟨fun hz => ?_, ⟨a, List.mem_of_getElem? h1, haz⟩, b, List.mem_of_getElem? h2, hzb⟩
    obtain ⟨k, hk⟩ := List.mem_iff_getElem?.mp hz
    rcases Nat.lt_trichotomy k i with h' | h' | h'
    · have := mono k i z a hk h1 h'; omega
    · subst h'; rw [hk] at h1; cases h1; omega
    · rcases Nat.lt_or_ge (i + 1) k with h'' | h''
      · have := mono (i + 1) k b z h2 hk h''; omega
      · obtain rfl : k = i + 1 := by omega
        rw [hk] at h2; cases h2; omega

/-! ### One label carried by two units -/

/-- The label `a` stands at exactly the places `P` (from 0) of the list, and they are at least two. -/
structure TwiceDefect (xs : List Nat) (a : Nat) (P : List Nat) : Prop where
  twice : 2 ≤ P.length
  increasing : P.Pairwise (· < ·)
  exact : ∀ i, xs[i]? = some a ↔ i ∈ P

def places (a : Nat) (i : Nat) : List Nat → List Nat
  | [] => []
  | x :: xs => bif Nat.beq x a then i :: places a (i + 1) xs else places a (i + 1) xs

def chkTwice (xs : List Nat) (a : Nat) (P : List Nat) : Bool := Nat.ble 2 P.length && places a 0 xs == P

theorem mem_places (a : Nat) : ∀ (xs : List Nat) (i j : Nat), j ∈ places a i xs ↔ ∃ k, j = i + k ∧ xs[k]? = some a
  | [], i, j => by simp [places]
  | x :: xs, i, j => by
    have ih := mem_places a xs (i + 1) j
    have step : (∃ k, j = i + k ∧ (x :: xs)[k]? = some a) ↔ (j = i ∧ x = a) ∨ ∃ k, j = i + 1 + k ∧ xs[k]? = some a := by
      constructor
      · rintro ⟨k, rfl, h⟩
        cases k with
        | zero => left; simpa using h
        | succ k => right; exact ⟨k, by omega, by simpa using h⟩
      · rintro (⟨rfl, rfl⟩ | ⟨k, rfl, h⟩)
        · exact ⟨0, rfl, rfl⟩
        · exact ⟨k + 1, by omega, by simpa using h⟩
    rw [step, places]
    cases h : Nat.beq x a
    · have := Nat.ne_of_beq_eq_false h; simp [ih, this]
    · have := Nat.eq_of_beq_eq_true h; simp [ih, this]

theorem places_increasing (a : Nat) : ∀ (xs : List Nat) (i : Nat), (places a i xs).Pairwise (· < ·)
  | [], i => by simp [places]
  | x :: xs, i => by
    rw [places]
    cases Nat.beq x a
    · exact places_increasing a xs (i + 1)
    · refine List.pairwise_cons.mpr ⟨fun j hj => ?_, places_increasing a xs (i + 1)⟩
      obtain ⟨k, rfl, _⟩ := (mem_places a xs (i + 1) j).mp hj; omega

theorem twiceDefect_iff (xs : List Nat) (a : Nat) : TwiceDefect xs a (places a 0 xs) ↔ chkTwice xs a (places a 0 xs) = true := by
  simp only [chkTwice, Bool.and_eq_true, Nat.ble_eq, beq_self_eq_true, and_true]
  refine ⟨fun h => h.twice, fun h => ⟨h, places_increasing a xs 0, fun i => ?_⟩⟩
  rw [mem_places]
  exact ⟨fun h => ⟨i, by omega, h⟩, fun ⟨k, hk, h⟩ => by obtain rfl : i = k := by omega
                                                         exact h⟩

theorem twiceDefect (xs : List Nat) (a : Nat) (P : List Nat) (h : chkTwice xs a P = true) : TwiceDefect xs a P := by
  have e : places a 0 xs = P := by simp only [chkTwice, Bool.and_eq_true, beq_iff_eq] at h; exact h.2
  subst e; exact (twiceDefect_iff xs a).mpr h

theorem TwiceDefect.notNodup {xs : List Nat} {a : Nat} {P : List Nat} (h : TwiceDefect xs a P) : ¬ xs.Nodup := by
  obtain ⟨p, q, t, rfl⟩ : ∃ p q t, P = p :: q :: t := by
    match P, h.twice with
    | p :: q :: t, _ => exact ⟨p, q, t, rfl⟩
  have hpq : p < q := (List.pairwise_cons.mp h.increasing).1 q (by simp)
  obtain ⟨hp, e1⟩ := List.getElem?_eq_some_iff.mp ((h.exact p).mpr (by simp))
  obtain ⟨hq, e2⟩ := List.getElem?_eq_some_iff.mp ((h.exact q).mpr (by simp))
  intro hn
  exact List.pairwise_iff_getElem.mp hn p q hp hq hpq (e1.trans e2.symm)

/-! ### Controls: planted faults that the same checkers refuse -/

/-- For one sequence no two different certificates are accepted: any change to a list of places is refused. -/
theorem chkRepeat_unique {R L L' : List (Nat × Nat)} (h : chkRepeat R L = true) (h' : chkRepeat R L' = true) : L = L' := by
  simp only [chkRepeat, Bool.and_eq_true, beq_iff_eq] at h h'; exact h.2.2.symm.trans h'.2.2
theorem chkJump_unique {R : List (Nat × Nat)} {L L' : List (Nat × Nat × Nat)} (h : chkJump R L = true)
    (h' : chkJump R L' = true) : L = L' := by
  simp only [chkJump, Bool.and_eq_true, beq_iff_eq] at h h'; exact h.2.2.symm.trans h'.2.2

example : runs [(1, 3), (3, 3), (5, 6)] = [1, 2, 3, 3, 5, 6] := by decide
-- a sequence without a fault has no certificate at all
example (L) : ¬ RepeatDefect [(1, 9)] L := fun h => by
  obtain ⟨⟨i, a⟩, hm⟩ := List.exists_mem_of_ne_nil L h.nonempty
  have := (mem_reps _ i a).mp ((h.exact i a).mpr hm); simp [reps, borders] at this
example (L) : ¬ JumpDefect [(1, 9)] L := fun h => by
  obtain ⟨⟨i, a, b⟩, hm⟩ := List.exists_mem_of_ne_nil L h.nonempty
  have := (mem_skips _ i a b).mp ((h.exact i a b).mpr hm); simp [skips, borders] at this
-- a wrong place, a wrong number, a place left out, a list that goes down
example : chkRepeat [(1, 3), (3, 4)] [(1, 3)] = false := by decide
example : chkRepeat [(1, 3), (3, 4)] [(2, 2)] = false := by decide
example : chkRepeat [(1, 3), (3, 3), (3, 4)] [(2, 3)] = false := by decide
example : chkRepeat [(1, 3), (3, 4), (1, 2)] [(2, 3)] = false := by decide
example : chkJump [(1, 3), (5, 6), (9, 9)] [(2, 3, 5)] = false := by decide
example : chkJump [(1, 3), (4, 6)] [(2, 3, 4)] = false := by decide
example : chkTwice [1, 2, 3, 3] 3 [1, 3] = false := by decide
example : chkTwice [1, 2, 3, 4] 3 [2] = false := by decide
example : TwiceDefect [1, 2, 3, 2] 2 [1, 3] := twiceDefect _ _ _ (by decide)

end SeqFaults
