/-
  VProof: `check` keeps the frozen promise `Correct` (VClaim.lean), for every schema and every two
  conditions of the language. Proved once; every pair of language versions is an instance.
-/
import VClaim
import VCheck
namespace Versions

/-! ## Lexicographic order -/

theorem lexLeB_iff : ∀ v w : Input, lexLeB v w = true ↔ LexLe v w
  | [], _ => by simp [lexLeB, LexLe]
  | _ :: _, [] => by simp [lexLeB, LexLe]
  | a :: v, b :: w => by simp [lexLeB, LexLe, lexLeB_iff v w]

theorem lexLe_refl : ∀ v : Input, LexLe v v
  | [] => by simp [LexLe]
  | a :: v => by simp only [LexLe]; exact Or.inr ⟨by trivial, lexLe_refl v⟩

theorem lexLe_trans : ∀ u v w : Input, LexLe u v → LexLe v w → LexLe u w
  | [], _, _, _, _ => by simp [LexLe]
  | _ :: _, [], _, h, _ => by simp [LexLe] at h
  | _ :: _, _ :: _, [], _, h => by simp [LexLe] at h
  | a :: u, b :: v, c :: w, h1, h2 => by
      simp only [LexLe] at h1 h2 ⊢
      rcases h1 with h1 | ⟨rfl, h1⟩ <;> rcases h2 with h2 | ⟨rfl, h2⟩
      · exact Or.inl (by omega)
      · exact Or.inl h1
      · exact Or.inl h2
      · exact Or.inr ⟨rfl, lexLe_trans u v w h1 h2⟩

theorem lexLe_total : ∀ v w : Input, LexLe v w ∨ LexLe w v
  | [], _ => Or.inl (by simp [LexLe])
  | _ :: _, [] => Or.inr (by simp [LexLe])
  | a :: v, b :: w => by
      simp only [LexLe]
      by_cases hab : a < b
      · exact Or.inl (Or.inl hab)
      · by_cases hba : b < a
        · exact Or.inr (Or.inl hba)
        · have e : a = b := by omega
          subst e
          rcases lexLe_total v w with h | h
          · exact Or.inl (Or.inr ⟨rfl, h⟩)
          · exact Or.inr (Or.inr ⟨rfl, h⟩)

/-! ## The running minimum -/

theorem pickMin_spec (o : Option Input) (x : Input) :
    ∃ p, pickMin o x = some p ∧ (p = x ∨ o = some p) ∧ LexLe p x ∧
      ∀ m, o = some m → LexLe p m := by
  cases o with
  | none => exact ⟨x, rfl, Or.inl rfl, lexLe_refl x, by simp⟩
  | some m =>
    by_cases h : lexLeB m x = true
    · refine ⟨m, by simp [pickMin, h], Or.inr rfl, (lexLeB_iff m x).mp h, ?_⟩
      intro m' hm'
      obtain rfl := Option.some.inj hm'
      exact lexLe_refl _
    · have h' : lexLeB m x = false := by simpa using h
      refine ⟨x, by simp [pickMin, h'], Or.inl rfl, lexLe_refl x, ?_⟩
      intro m' hm'
      obtain rfl := Option.some.inj hm'
      rcases lexLe_total m x with h1 | h1
      · exact absurd ((lexLeB_iff m x).mpr h1) h
      · exact h1

theorem foldl_pickMin_spec : ∀ (l : List Input) (o : Option Input) (r : Input),
    l.foldl pickMin o = some r →
    (r ∈ l ∨ o = some r) ∧ (∀ x ∈ l, LexLe r x) ∧ (∀ m, o = some m → LexLe r m)
  | [], o, r, h => by
      simp only [List.foldl_nil] at h
      subst h
      refine ⟨Or.inr rfl, by simp, ?_⟩
      intro m hm
      obtain rfl := Option.some.inj hm
      exact lexLe_refl _
  | x :: l, o, r, h => by
      simp only [List.foldl_cons] at h
      obtain ⟨p, hp, hpx, hle, hlm⟩ := pickMin_spec o x
      rw [hp] at h
      obtain ⟨h1, h2, h3⟩ := foldl_pickMin_spec l (some p) r h
      have hrp : LexLe r p := h3 p rfl
      refine ⟨?_, ?_, ?_⟩
      · rcases h1 with h1 | h1
        · exact Or.inl (List.mem_cons_of_mem _ h1)
        · obtain rfl := Option.some.inj h1
          rcases hpx with rfl | hpx
          · exact Or.inl (by simp)
          · exact Or.inr hpx
      · intro y hy
        rcases List.mem_cons.mp hy with rfl | hy
        · exact lexLe_trans _ _ _ hrp hle
        · exact h2 y hy
      · intro m hm
        exact lexLe_trans _ _ _ hrp (hlm m hm)

theorem foldl_pickMin_ne_none : ∀ (l : List Input) (o : Option Input),
    o ≠ none → l.foldl pickMin o ≠ none
  | [], _, h => by simpa using h
  | x :: l, o, _ => by
      simp only [List.foldl_cons]
      obtain ⟨p, hp, -⟩ := pickMin_spec o x
      rw [hp]
      exact foldl_pickMin_ne_none l (some p) (by simp)

theorem foldl_pickMin_none (l : List Input) : l.foldl pickMin none = none ↔ l = [] := by
  cases l with
  | nil => simp
  | cons x l =>
    simp only [List.foldl_cons, reduceCtorEq, iff_false]
    obtain ⟨p, hp, -⟩ := pickMin_spec none x
    rw [hp]
    exact foldl_pickMin_ne_none l (some p) (by simp)

/-! ## Domains, candidates and the grid -/

theorem ok_iff (d : Dom) (a : Int) :
    d.ok a = true ↔ d.lo ≤ a ∧ ∀ h, d.hi = some h → a ≤ h := by
  cases hh : d.hi <;> simp [Dom.ok, hh]

theorem mem_uniq : ∀ (l : List Int) (a : Int), a ∈ uniq l ↔ a ∈ l
  | [], a => by simp [uniq]
  | b :: l, a => by
      have ih := mem_uniq l
      by_cases hb : b ∈ uniq l
      · simp only [uniq, hb, if_true, List.mem_cons]
        constructor
        · intro h; exact Or.inr ((ih a).mp h)
        · rintro (rfl | h)
          · exact hb
          · exact (ih a).mpr h
      · simp only [uniq, hb, if_false, List.mem_cons, ih]

theorem mem_cands (d : Dom) (cs : List Int) (a : Int) :
    a ∈ cands d cs ↔ (a = d.lo ∨ a ∈ cs) ∧ d.ok a = true := by
  simp [cands, List.mem_filter, mem_uniq]

theorem cut_mem {ps : List (Nat × Int)} {x : Nat} {k : Int} (h : (x, k) ∈ ps) :
    k ∈ cuts ps x ∧ k + 1 ∈ cuts ps x := by
  constructor <;> (simp only [cuts, List.mem_flatMap]; exact ⟨(x, k), h, by simp⟩)

/-- membership in the grid, fact by fact -/
def InGrid (ps : List (Nat × Int)) : Nat → Schema → Input → Prop
  | _, [], [] => True
  | _, [], _ :: _ => False
  | _, _ :: _, [] => False
  | i, d :: s, a :: w => a ∈ cands d (cuts ps i) ∧ InGrid ps (i + 1) s w

theorem mem_grid (ps : List (Nat × Int)) :
    ∀ (s : Schema) (i : Nat) (w : Input), w ∈ grid ps i s ↔ InGrid ps i s w
  | [], _, [] => by simp [grid, InGrid]
  | [], _, _ :: _ => by simp [grid, InGrid]
  | _ :: _, _, [] => by simp [grid, InGrid]
  | d :: s, i, a :: w => by
      simp only [grid, List.mem_flatMap, List.mem_map, InGrid, mem_grid ps s (i + 1)]
      constructor
      · rintro ⟨b, hb, u, hu, he⟩
        injection he with h1 h2
        subst h1; subst h2
        exact ⟨hb, hu⟩
      · rintro ⟨ha, hw⟩
        exact ⟨a, ha, w, hw, rfl⟩

theorem inGrid_valid (ps : List (Nat × Int)) :
    ∀ (s : Schema) (i : Nat) (w : Input), InGrid ps i s w → Valid s w
  | [], _, [], _ => by simp [Valid]
  | [], _, _ :: _, h => by simp [InGrid] at h
  | _ :: _, _, [], h => by simp [InGrid] at h
  | d :: s, i, a :: w, h => by
      simp only [InGrid] at h
      simp only [Valid]
      exact ⟨((mem_cands _ _ _).mp h.1).2, inGrid_valid ps s (i + 1) w h.2⟩

/-! ## Snapping an input down to the grid -/

/-- the largest cut in `cs` that is at most `a`, or `m` if none is larger than `m` -/
def snapA (cs : List Int) (a m : Int) : Int :=
  cs.foldl (fun m c => if c ≤ a ∧ m < c then c else m) m

theorem snapA_spec (a : Int) : ∀ (cs : List Int) (m : Int), m ≤ a →
    m ≤ snapA cs a m ∧ snapA cs a m ≤ a ∧ (snapA cs a m = m ∨ snapA cs a m ∈ cs) ∧
      ∀ c ∈ cs, c ≤ a → c ≤ snapA cs a m
  | [], m, hm => by simp [snapA, hm]
  | c :: cs, m, hm => by
      have step : snapA (c :: cs) a m = snapA cs a (if c ≤ a ∧ m < c then c else m) := rfl
      rw [step]
      generalize hm' : (if c ≤ a ∧ m < c then c else m) = m'
      have p1 : m ≤ m' ∧ m' ≤ a ∧ (m' = m ∨ m' = c) ∧ (c ≤ a → c ≤ m') := by
        subst hm'
        by_cases hc : c ≤ a ∧ m < c
        · rw [if_pos hc]; omega
        · rw [if_neg hc]; omega
      obtain ⟨q1, q2, q3, q4⟩ := p1
      obtain ⟨i1, i2, i3, i4⟩ := snapA_spec a cs m' q2
      refine ⟨by omega, i2, ?_, ?_⟩
      · rcases i3 with h | h
        · rcases q3 with h' | h'
          · exact Or.inl (h.trans h')
          · exact Or.inr (by rw [h, h']; simp)
        · exact Or.inr (List.mem_cons_of_mem _ h)
      · intro c' hc' hca
        rcases List.mem_cons.mp hc' with rfl | hc'
        · exact Int.le_trans (q4 hca) i1
        · exact i4 c' hc' hca

/-- each value moved down to the largest candidate below it -/
def snap (ps : List (Nat × Int)) : Nat → Schema → Input → Input
  | _, [], _ => []
  | _, _ :: _, [] => []
  | i, d :: s, a :: v => snapA (cuts ps i) a d.lo :: snap ps (i + 1) s v

/-- two inputs on the same side of every threshold in `ps`, fact by fact -/
def Close (ps : List (Nat × Int)) : Nat → Input → Input → Prop
  | _, [], [] => True
  | _, [], _ :: _ => False
  | _, _ :: _, [] => False
  | i, a :: v, b :: u =>
      (∀ k, (i, k) ∈ ps → (a < k ↔ b < k) ∧ (a ≤ k ↔ b ≤ k)) ∧ Close ps (i + 1) v u

theorem snap_props (ps : List (Nat × Int)) : ∀ (s : Schema) (i : Nat) (v : Input), Valid s v →
    Close ps i v (snap ps i s v) ∧ InGrid ps i s (snap ps i s v) ∧ LexLe (snap ps i s v) v
  | [], _, [], _ => by simp [snap, Close, InGrid, LexLe]
  | [], _, _ :: _, h => by simp [Valid] at h
  | _ :: _, _, [], h => by simp [Valid] at h
  | d :: s, i, a :: v, h => by
      simp only [Valid] at h
      obtain ⟨hd, hv⟩ := h
      obtain ⟨c1, c2, c3⟩ := snap_props ps s (i + 1) v hv
      have hok := (ok_iff d a).mp hd
      obtain ⟨r1, r2, r3, r4⟩ := snapA_spec a (cuts ps i) d.lo hok.1
      simp only [snap, Close, InGrid, LexLe]
      generalize snapA (cuts ps i) a d.lo = r at r1 r2 r3 r4 ⊢
      refine ⟨⟨?_, c1⟩, ⟨?_, c2⟩, ?_⟩
      · intro k hk
        obtain ⟨k1, k2⟩ := cut_mem hk
        have e1 := r4 k k1
        have e2 := r4 (k + 1) k2
        constructor
        · constructor
          · intro h; omega
          · intro h; by_cases h' : k ≤ a
            · have := e1 h'; omega
            · omega
        · constructor
          · intro h; omega
          · intro h; by_cases h' : k + 1 ≤ a
            · have := e2 h'; omega
            · omega
      · rw [mem_cands]
        refine ⟨?_, (ok_iff d r).mpr ⟨r1, fun h hh => Int.le_trans r2 (hok.2 h hh)⟩⟩
        rcases r3 with h | h
        · exact Or.inl h
        · exact Or.inr h
      · by_cases hra : r < a
        · exact Or.inl hra
        · exact Or.inr ⟨by omega, c3⟩

theorem close_at (ps : List (Nat × Int)) : ∀ (i : Nat) (v u : Input), Close ps i v u →
    ∀ x k, (i + x, k) ∈ ps → (v.at x < k ↔ u.at x < k) ∧ (v.at x ≤ k ↔ u.at x ≤ k)
  | _, [], [], _, _, _, _ => by simp [Input.at]
  | _, [], _ :: _, h, _, _, _ => by simp [Close] at h
  | _, _ :: _, [], h, _, _, _ => by simp [Close] at h
  | i, a :: v, b :: u, h, x, k, hk => by
      simp only [Close] at h
      cases x with
      | zero => simpa [Input.at] using h.1 k (by simpa using hk)
      | succ x =>
          have := close_at ps (i + 1) v u h.2 x k (by rw [Nat.add_assoc, Nat.add_comm 1 x]; exact hk)
          simpa [Input.at] using this

/-- inputs on the same side of every threshold give every condition the same answer -/
theorem eval_close (ps : List (Nat × Int)) (v u : Input)
    (H : ∀ x k, (x, k) ∈ ps → (v.at x < k ↔ u.at x < k) ∧ (v.at x ≤ k ↔ u.at x ≤ k)) :
    ∀ c : Cond, (∀ p ∈ keys c, p ∈ ps) → eval v c = eval u c
  | .tt, _ => rfl
  | .ff, _ => rfl
  | .cmp x op k, hk => by
      have h := H x k (hk (x, k) (by simp [keys]))
      cases op <;> simp only [eval, Op.holds] <;> rw [Bool.eq_iff_iff] <;> simp <;> omega
  | .between x lo li hi hi', hk => by
      have h1 := H x lo (hk (x, lo) (by simp [keys]))
      have h2 := H x hi (hk (x, hi) (by simp [keys]))
      simp only [eval]
      cases li <;> cases hi' <;> simp only [Bool.false_eq_true, if_false, if_true] <;>
        rw [Bool.eq_iff_iff] <;> simp <;> omega
  | .incl x ks, hk => by
      have h : ∀ k ∈ ks, (v.at x = k ↔ u.at x = k) := by
        intro k hk'
        have := H x k (hk (x, k) (by simp [keys]; exact hk'))
        omega
      simp only [eval]
      rw [Bool.eq_iff_iff]
      simp only [decide_eq_true_eq]
      constructor
      · intro ha; have := (h _ ha).mp rfl; rw [this]; exact ha
      · intro hb; have := (h _ hb).mpr rfl; rw [this]; exact hb
  | .excl x ks, hk => by
      have h : ∀ k ∈ ks, (v.at x = k ↔ u.at x = k) := by
        intro k hk'
        have := H x k (hk (x, k) (by simp [keys]; exact hk'))
        omega
      simp only [eval]
      rw [Bool.eq_iff_iff]
      simp only [Bool.not_eq_true', decide_eq_false_iff_not]
      constructor
      · intro ha hb; exact ha (by have := (h _ hb).mpr rfl; rw [this]; exact hb)
      · intro hb ha; exact hb (by have := (h _ ha).mp rfl; rw [this]; exact ha)
  | .and a b, hk => by
      simp only [eval]
      rw [eval_close ps v u H a (fun p hp => hk p (by simp [keys, hp])),
          eval_close ps v u H b (fun p hp => hk p (by simp [keys, hp]))]
  | .or a b, hk => by
      simp only [eval]
      rw [eval_close ps v u H a (fun p hp => hk p (by simp [keys, hp])),
          eval_close ps v u H b (fun p hp => hk p (by simp [keys, hp]))]
  | .not a, hk => by
      simp only [eval]
      rw [eval_close ps v u H a (fun p hp => hk p (by simp [keys, hp]))]
  | .unless a b, hk => by
      simp only [eval]
      rw [eval_close ps v u H a (fun p hp => hk p (by simp [keys, hp])),
          eval_close ps v u H b (fun p hp => hk p (by simp [keys, hp]))]

/-! ## The theorem -/

theorem check_correct : Correct check := by
  intro s c₁ c₂
  -- the separating grid points
  generalize hps : keys c₁ ++ keys c₂ = ps
  have hc : check s c₁ c₂ =
      ((grid ps 0 s).filter fun w => eval w c₁ != eval w c₂).foldl pickMin none := by
    rw [← hps]; rfl
  generalize hL : (grid ps 0 s).filter (fun w => eval w c₁ != eval w c₂) = L at hc
  have memL : ∀ w, w ∈ L ↔ InGrid ps 0 s w ∧ eval w c₁ ≠ eval w c₂ := by
    intro w; rw [← hL, List.mem_filter, mem_grid]; simp
  have k1 : ∀ p ∈ keys c₁, p ∈ ps := fun p hp => by rw [← hps]; simp [hp]
  have k2 : ∀ p ∈ keys c₂, p ∈ ps := fun p hp => by rw [← hps]; simp [hp]
  -- every separating input snaps down to a separating grid point below it
  have down : ∀ v, Separates s c₁ c₂ v → snap ps 0 s v ∈ L ∧ LexLe (snap ps 0 s v) v := by
    intro v ⟨hv, hne⟩
    obtain ⟨cl, gr, le⟩ := snap_props ps s 0 v hv
    have H := fun x k (hk : (x, k) ∈ ps) => close_at ps 0 v _ cl x k (by simpa using hk)
    refine ⟨(memL _).mpr ⟨gr, ?_⟩, le⟩
    rw [← eval_close ps v _ H c₁ k1, ← eval_close ps v _ H c₂ k2]
    exact hne
  have up : ∀ w, w ∈ L → Separates s c₁ c₂ w := by
    intro w hw
    obtain ⟨g, hne⟩ := (memL w).mp hw
    exact ⟨inGrid_valid ps s 0 w g, hne⟩
  refine ⟨?_, ?_⟩
  · rw [hc, foldl_pickMin_none]
    constructor
    · intro hnil v hv
      apply Classical.byContradiction
      intro hne
      have := (down v ⟨hv, hne⟩).1
      rw [hnil] at this
      simp at this
    · intro hag
      cases L with
      | nil => rfl
      | cons w L =>
        obtain ⟨hv, hne⟩ := up w (by simp)
        exact absurd (hag w hv) hne
  · intro w hw
    rw [hc] at hw
    obtain ⟨h1, h2, -⟩ := foldl_pickMin_spec L none w hw
    have hwL : w ∈ L := by
      rcases h1 with h1 | h1
      · exact h1
      · simp at h1
    refine ⟨up w hwL, ?_⟩
    intro v hv
    obtain ⟨hs, hle⟩ := down v hv
    exact lexLe_trans _ _ _ (h2 _ hs) hle

end Versions
