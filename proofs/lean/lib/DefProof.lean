/-
  DefProof: proofs of the frozen claims of DefSpec (17 Dec 2026).
  Shared pieces: tab_spec, Via (Warshall invariant), closure_iff, mem_prod,
  rep_exists (representative grid), exists_valid_iff / forall_valid_iff (one lemma
  that turns every detector into a pointwise fact), exists_max (finite strict order).
-/
import DefSpec

namespace Defaults

/-! ### lists -/

theorem getD_map_range {α : Type} (n : Nat) (g : Nat → α) (d : α) (i : Nat) :
    ((List.range n).map g).getD i d = if i < n then g i else d := by
  by_cases h : i < n <;> simp [List.getD_eq_getElem?_getD, h]

theorem tab_spec (n : Nat) (f : Nat → Nat → Bool) (i j : Nat) :
    tab n f i j = true ↔ i < n ∧ j < n ∧ f i j = true := by
  show (((List.range n).map (fun i => (List.range n).map (fun j => f i j))).getD i []).getD j false = true ↔ _
  rw [getD_map_range]
  by_cases hi : i < n
  · rw [if_pos hi, getD_map_range]
    by_cases hj : j < n
    · simp [hi, hj]
    · simp [hj]
  · simp [hi]

/-! ### paths through a set of intermediate nodes (Warshall invariant) -/

inductive Via (E : Nat → Nat → Prop) (K : Nat → Prop) : Nat → Nat → Prop
  | edge {a b : Nat} : E a b → Via E K a b
  | mid {a k b : Nat} : Via E K a k → K k → Via E K k b → Via E K a b

theorem Via.mono {E : Nat → Nat → Prop} {K K' : Nat → Prop} (h : ∀ x, K x → K' x)
    {a b : Nat} (p : Via E K a b) : Via E K' a b := by
  induction p with
  | edge e => exact .edge e
  | mid _ hk _ ih1 ih2 => exact .mid ih1 (h _ hk) ih2

theorem Via.congr {E : Nat → Nat → Prop} {K K' : Nat → Prop} (h : ∀ x, K x ↔ K' x)
    {a b : Nat} : Via E K a b ↔ Via E K' a b :=
  ⟨Via.mono (fun x => (h x).mp), Via.mono (fun x => (h x).mpr)⟩

theorem Via.step {E : Nat → Nat → Prop} {K : Nat → Prop} {k a b : Nat} :
    Via E (fun x => K x ∨ x = k) a b ↔ Via E K a b ∨ (Via E K a k ∧ Via E K k b) := by
  constructor
  · intro p
    induction p with
    | edge e => exact .inl (.edge e)
    | mid _ hk _ ih1 ih2 =>
      rcases hk with hk | hk
      · rcases ih1 with h1 | ⟨h1, h1'⟩ <;> rcases ih2 with h2 | ⟨h2, h2'⟩
        · exact .inl (.mid h1 hk h2)
        · exact .inr ⟨.mid h1 hk h2, h2'⟩
        · exact .inr ⟨h1, .mid h1' hk h2⟩
        · exact .inr ⟨h1, h2'⟩
      · subst hk
        refine .inr ⟨?_, ?_⟩
        · rcases ih1 with h1 | ⟨h1, _⟩ <;> exact h1
        · rcases ih2 with h2 | ⟨_, h2⟩ <;> exact h2
  · rintro (p | ⟨p1, p2⟩)
    · exact p.mono (fun x hx => .inl hx)
    · exact .mid (p1.mono (fun x hx => .inl hx)) (.inr rfl) (p2.mono (fun x hx => .inl hx))

theorem wstep_spec {n : Nat} {M : Nat → Nat → Bool} {k : Nat} (hk : k < n)
    {E : Nat → Nat → Prop} {K : Nat → Prop}
    (hM : ∀ i j, M i j = true ↔ i < n ∧ j < n ∧ Via E K i j) :
    ∀ i j, wstep n M k i j = true ↔ i < n ∧ j < n ∧ Via E (fun x => K x ∨ x = k) i j := by
  intro i j
  unfold wstep
  rw [tab_spec]
  constructor
  · rintro ⟨hi, hj, h⟩
    refine ⟨hi, hj, Via.step.mpr ?_⟩
    simp only [Bool.or_eq_true, Bool.and_eq_true] at h
    rcases h with h | ⟨h1, h2⟩
    · exact .inl ((hM i j).mp h).2.2
    · exact .inr ⟨((hM i k).mp h1).2.2, ((hM k j).mp h2).2.2⟩
  · rintro ⟨hi, hj, h⟩
    refine ⟨hi, hj, ?_⟩
    simp only [Bool.or_eq_true, Bool.and_eq_true]
    rcases Via.step.mp h with h | ⟨h1, h2⟩
    · exact .inl ((hM i j).mpr ⟨hi, hj, h⟩)
    · exact .inr ⟨(hM i k).mpr ⟨hi, hk, h1⟩, (hM k j).mpr ⟨hk, hj, h2⟩⟩

theorem foldl_spec {n : Nat} {E : Nat → Nat → Prop} : ∀ (ks : List Nat) (M : Nat → Nat → Bool)
    (K : Nat → Prop), (∀ k ∈ ks, k < n) → (∀ i j, M i j = true ↔ i < n ∧ j < n ∧ Via E K i j) →
    ∀ i j, ks.foldl (wstep n) M i j = true ↔ i < n ∧ j < n ∧ Via E (fun x => K x ∨ x ∈ ks) i j
  | [], M, K, _, hM => by
      intro i j
      rw [List.foldl_nil, hM]
      exact and_congr_right (fun _ => and_congr_right (fun _ => Via.congr (fun x => by simp)))
  | k :: ks, M, K, hks, hM => by
      intro i j
      rw [List.foldl_cons]
      have hk : k < n := hks k (by simp)
      rw [foldl_spec ks (wstep n M k) (fun x => K x ∨ x = k)
        (fun x hx => hks x (by simp [hx])) (wstep_spec hk hM) i j]
      exact and_congr_right (fun _ => and_congr_right (fun _ =>
        Via.congr (fun x => by simp only [List.mem_cons, or_assoc])))

theorem closure_spec (n : Nat) (E : List (Nat × Nat)) (i j : Nat) :
    closure n E i j = true ↔
      i < n ∧ j < n ∧ Via (fun a b => (a, b) ∈ E) (fun x => x < n) i j := by
  unfold closure
  have h0 : ∀ i j, tab n (fun i j => decide ((i, j) ∈ E)) i j = true ↔
      i < n ∧ j < n ∧ Via (fun a b => (a, b) ∈ E) (fun _ => False) i j := by
    intro i j
    rw [tab_spec]
    refine and_congr_right (fun _ => and_congr_right (fun _ => ?_))
    simp only [decide_eq_true_eq]
    constructor
    · exact fun e => Via.edge e
    · intro p
      cases p with
      | edge e => exact e
      | mid _ hk _ => exact hk.elim
  rw [foldl_spec (List.range n) _ _ (fun k hk => List.mem_range.mp hk) h0 i j]
  exact and_congr_right (fun _ => and_congr_right (fun _ =>
    Via.congr (fun x => by simp [List.mem_range])))

theorem Act.Beats.lt {A : Act} {a b : Nat} (h : A.Beats a b) : a < A.n ∧ b < A.n := by
  induction h with
  | edge _ ha hb => exact ⟨ha, hb⟩
  | trans _ _ ih1 ih2 => exact ⟨ih1.1, ih2.2⟩

theorem beats_iff_via (A : Act) (a b : Nat) : A.Beats a b ↔
    a < A.n ∧ b < A.n ∧ Via (fun x y => (x, y) ∈ A.prio) (fun x => x < A.n) a b := by
  constructor
  · intro h
    refine ⟨h.lt.1, h.lt.2, ?_⟩
    induction h with
    | edge e _ _ => exact .edge e
    | trans h1 _ ih1 ih2 => exact .mid ih1 h1.lt.2 ih2
  · rintro ⟨ha, hb, p⟩
    induction p with
    | edge e => exact .edge e ha hb
    | mid _ hk _ ih1 ih2 => exact .trans (ih1 ha hk) (ih2 hk hb)

theorem closure_iff (A : Act) (a b : Nat) : A.cl a b = true ↔ A.Beats a b := by
  unfold Act.cl
  rw [closure_spec, beats_iff_via]

theorem claim_closure : Claim_closure := closure_iff

/-! ### the representative grid -/

theorem mem_prod : ∀ (Rs : List (List Int)) (c : List Int),
    c ∈ prod Rs ↔ c.length = Rs.length ∧ ∀ v, v < Rs.length → c.getD v 0 ∈ Rs.getD v []
  | [], c => by cases c <;> simp [prod]
  | R :: Rs, c => by
      simp only [prod, List.mem_flatMap, List.mem_map]
      constructor
      · rintro ⟨x, hx, c', hc', rfl⟩
        have h := (mem_prod Rs c').mp hc'
        refine ⟨by simp [h.1], ?_⟩
        intro v hv
        cases v with
        | zero => simpa using hx
        | succ v => simpa using h.2 v (by simp at hv; omega)
      · intro ⟨hl, hall⟩
        cases c with
        | nil => simp at hl
        | cons x c' =>
          refine ⟨x, by simpa using hall 0 (by simp), c', (mem_prod Rs c').mpr
            ⟨by simpa using hl, fun v hv => by simpa using hall (v + 1) (by simp; omega)⟩, rfl⟩

theorem mem_grid (A : Act) (c : List Int) : c ∈ A.grid ↔
    c.length = A.facts.length ∧ ∀ v, v < A.facts.length → c.getD v 0 ∈ A.reps v := by
  unfold Act.grid
  rw [mem_prod]
  simp only [List.length_map, List.length_range]
  refine and_congr_right (fun _ => ⟨fun h v hv => ?_, fun h v hv => ?_⟩)
  · have := h v hv; rw [getD_map_range, if_pos hv] at this; exact this
  · rw [getD_map_range, if_pos hv]; exact h v hv

theorem grid_sound (A : Act) (c : List Int) (h : c ∈ A.grid) : A.Valid c := by
  rw [mem_grid] at h
  exact ⟨h.1, fun v hv => (List.mem_filter.mp (h.2 v hv)).2⟩

/-- x and y compare the same way with k -/
abbrev SameCmp (x y k : Int) : Prop := (x < k ↔ y < k) ∧ (x = k ↔ y = k)

theorem exists_max_below (K : List Int) (x : Int) (h : ∃ k ∈ K, k < x) :
    ∃ m ∈ K, m < x ∧ ∀ k ∈ K, k < x → k ≤ m := by
  induction K with
  | nil => simp at h
  | cons a K ih =>
    by_cases hK : ∃ k ∈ K, k < x
    · obtain ⟨m, hm, hmx, hmax⟩ := ih hK
      by_cases ha : a < x ∧ m < a
      · refine ⟨a, by simp, ha.1, ?_⟩
        intro k hk hkx
        rcases List.mem_cons.mp hk with hk | hk
        · omega
        · have := hmax k hk hkx; omega
      · refine ⟨m, by simp [hm], hmx, ?_⟩
        intro k hk hkx
        rcases List.mem_cons.mp hk with hk | hk
        · omega
        · exact hmax k hk hkx
    · have ha : a < x := by
        obtain ⟨k, hk, hkx⟩ := h
        rcases List.mem_cons.mp hk with hk | hk
        · omega
        · exact absurd ⟨k, hk, hkx⟩ hK
      refine ⟨a, by simp, ha, ?_⟩
      intro k hk hkx
      rcases List.mem_cons.mp hk with hk | hk
      · omega
      · exact absurd ⟨k, hk, hkx⟩ hK

theorem exists_min (K : List Int) (h : K ≠ []) : ∃ m ∈ K, ∀ k ∈ K, m ≤ k := by
  induction K with
  | nil => exact absurd rfl h
  | cons a K ih =>
    by_cases hK : K = []
    · subst hK
      exact ⟨a, by simp, fun k hk => by simp at hk; omega⟩
    · obtain ⟨m, hm, hmin⟩ := ih hK
      by_cases ha : a ≤ m
      · refine ⟨a, by simp, fun k hk => ?_⟩
        rcases List.mem_cons.mp hk with hk | hk
        · omega
        · have := hmin k hk; omega
      · refine ⟨m, by simp [hm], fun k hk => ?_⟩
        rcases List.mem_cons.mp hk with hk | hk
        · omega
        · exact hmin k hk

theorem okb_iff (f : Fact) (x : Int) : f.okb x = true ↔
    (∀ l, f.lo = some l → l ≤ x) ∧ (∀ h, f.hi = some h → x ≤ h) := by
  obtain ⟨lo, hi⟩ := f
  cases lo <;> cases hi <;> simp [Fact.okb]

theorem mem_cands {K : List Int} {f : Fact} {y : Int} (hy : f.okb y = true)
    (h : (∃ k ∈ K, y = k - 1 ∨ y = k ∨ y = k + 1) ∨ f.lo = some y ∨ f.hi = some y ∨ y = 0) :
    y ∈ (K.flatMap (fun k => [k - 1, k, k + 1]) ++ f.lo.toList ++ f.hi.toList ++ [0]).filter
      f.okb := by
  rw [List.mem_filter]
  refine ⟨?_, hy⟩
  rcases h with ⟨k, hk, h⟩ | h | h | h
  · apply List.mem_append_left; apply List.mem_append_left; apply List.mem_append_left
    exact List.mem_flatMap.mpr ⟨k, hk, by simp; omega⟩
  · apply List.mem_append_left; apply List.mem_append_left; apply List.mem_append_right
    simp [h]
  · apply List.mem_append_left; apply List.mem_append_right
    simp [h]
  · apply List.mem_append_right
    simp [h]

theorem rep_exists (K : List Int) (f : Fact) (x : Int) (hx : f.okb x = true) :
    ∃ y, y ∈ (K.flatMap (fun k => [k - 1, k, k + 1]) ++ f.lo.toList ++ f.hi.toList ++ [0]).filter
      f.okb ∧ ∀ k ∈ K, SameCmp x y k := by
  have hx' := (okb_iff f x).mp hx
  obtain ⟨hlo, hhi⟩ := hx'
  by_cases hxK : x ∈ K
  · exact ⟨x, mem_cands hx (.inl ⟨x, hxK, by omega⟩), fun k _ => ⟨Iff.rfl, Iff.rfl⟩⟩
  have hne : ∀ k ∈ K, k ≠ x := fun k hk hkx => hxK (hkx ▸ hk)
  by_cases hb : ∃ k ∈ K, k < x
  · obtain ⟨m, hm, hmx, hmax⟩ := exists_max_below K x hb
    have same : ∀ y, m < y → y ≤ x → ∀ k ∈ K, SameCmp x y k := by
      intro y hy1 hy2 k hk
      have := hne k hk
      by_cases hkx : k < x
      · have := hmax k hk hkx
        constructor <;> constructor <;> intro <;> omega
      · constructor <;> constructor <;> intro <;> omega
    by_cases hl : ∃ l, f.lo = some l ∧ m + 1 < l
    · obtain ⟨l, hl, hml⟩ := hl
      have hlx := hlo l hl
      refine ⟨l, mem_cands ((okb_iff f l).mpr ⟨fun l' h' => ?_, fun h' hh => ?_⟩) (.inr (.inl hl)),
        same l (by omega) hlx⟩
      · rw [hl] at h'; cases h'; omega
      · have := hhi h' hh; omega
    · refine ⟨m + 1, mem_cands ((okb_iff f (m + 1)).mpr ⟨fun l' h' => ?_, fun h' hh => ?_⟩)
        (.inl ⟨m, hm, by omega⟩), same (m + 1) (by omega) (by omega)⟩
      · have : ¬ (m + 1 < l') := fun h => hl ⟨l', h', h⟩
        omega
      · have := hhi h' hh; omega
  · have hab : ∀ k ∈ K, x < k := fun k hk => by
      have := hne k hk
      have : ¬ k < x := fun h => hb ⟨k, hk, h⟩
      omega
    by_cases hK : K = []
    · subst hK
      have vac : ∀ y, ∀ k ∈ ([] : List Int), SameCmp x y k := fun y k hk => by simp at hk
      by_cases hl : ∃ l, f.lo = some l
      · obtain ⟨l, hl⟩ := hl
        have hlx := hlo l hl
        refine ⟨l, mem_cands ((okb_iff f l).mpr ⟨fun l' h' => ?_, fun h' hh => ?_⟩) (.inr (.inl hl)),
          vac l⟩
        · rw [hl] at h'; cases h'; omega
        · have := hhi h' hh; omega
      · by_cases hh : ∃ h, f.hi = some h
        · obtain ⟨h, hh⟩ := hh
          refine ⟨h, mem_cands ((okb_iff f h).mpr ⟨fun l' h' => (hl ⟨l', h'⟩).elim, fun h' hh' => ?_⟩)
            (.inr (.inr (.inl hh))), vac h⟩
          rw [hh] at hh'; cases hh'; omega
        · exact ⟨0, mem_cands ((okb_iff f 0).mpr ⟨fun l' h' => (hl ⟨l', h'⟩).elim,
            fun h' hh' => (hh ⟨h', hh'⟩).elim⟩) (.inr (.inr (.inr rfl))), vac 0⟩
    · obtain ⟨m, hm, hmin⟩ := exists_min K hK
      have hxm := hab m hm
      have same : ∀ y, x ≤ y → y < m → ∀ k ∈ K, SameCmp x y k := by
        intro y hy1 hy2 k hk
        have := hmin k hk; have := hab k hk
        constructor <;> constructor <;> intro <;> omega
      by_cases hh : ∃ h, f.hi = some h ∧ h < m - 1
      · obtain ⟨h, hh, hmh⟩ := hh
        have hxh := hhi h hh
        refine ⟨h, mem_cands ((okb_iff f h).mpr ⟨fun l' h' => ?_, fun h' hh' => ?_⟩)
          (.inr (.inr (.inl hh))), same h hxh (by omega)⟩
        · have := hlo l' h'; omega
        · rw [hh] at hh'; cases hh'; omega
      · refine ⟨m - 1, mem_cands ((okb_iff f (m - 1)).mpr ⟨fun l' h' => ?_, fun h' hh' => ?_⟩)
          (.inl ⟨m, hm, by omega⟩), same (m - 1) (by omega) (by omega)⟩
        · have := hlo l' h'; omega
        · have : ¬ (h' < m - 1) := fun h => hh ⟨h', hh', h⟩
          have := hhi h' hh'
          omega

theorem cond_same (c c' : List Int) : ∀ φ : Cond,
    (∀ v, ∀ k ∈ φ.consts v, SameCmp (c.getD v 0) (c'.getD v 0) k) → φ.eval c' = φ.eval c
  | .tt, _ => rfl
  | .ff, _ => rfl
  | .atom v op k, h => by
      have hs := h v k (by simp [Cond.consts])
      obtain ⟨h1, h2⟩ := hs
      cases op
      · simp only [Cond.eval, Op.eval, decide_eq_decide]; exact h1.symm
      · simp only [Cond.eval, Op.eval, decide_eq_decide]
        constructor
        · intro hy
          rcases (by omega : c'.getD v 0 < k ∨ c'.getD v 0 = k) with hy | hy
          · have := h1.mpr hy; omega
          · have := h2.mpr hy; omega
        · intro hx
          rcases (by omega : c.getD v 0 < k ∨ c.getD v 0 = k) with hx | hx
          · have := h1.mp hx; omega
          · have := h2.mp hx; omega
      · simp only [Cond.eval, Op.eval, decide_eq_decide]; exact h2.symm
  | .not a, h => by
      simp only [Cond.eval]
      rw [cond_same c c' a (fun v k hk => h v k (by simpa [Cond.consts] using hk))]
  | .and a b, h => by
      simp only [Cond.eval]
      rw [cond_same c c' a (fun v k hk => h v k (by simp [Cond.consts, hk])),
        cond_same c c' b (fun v k hk => h v k (by simp [Cond.consts, hk]))]
  | .or a b, h => by
      simp only [Cond.eval]
      rw [cond_same c c' a (fun v k hk => h v k (by simp [Cond.consts, hk])),
        cond_same c c' b (fun v k hk => h v k (by simp [Cond.consts, hk]))]

theorem rule_default (A : Act) (i : Nat) (h : ¬ i < A.n) : A.rule i = ⟨.ff, 0⟩ := by
  unfold Act.rule
  unfold Act.n at h
  rw [List.getD_eq_getElem?_getD, List.getElem?_eq_none_iff.mpr (by omega)]
  rfl

theorem rule_consts (A : Act) (i v : Nat) (k : Int) (hk : k ∈ (A.rule i).cond.consts v) :
    k ∈ A.consts v := by
  by_cases hi : i < A.n
  · unfold Act.rule at hk
    unfold Act.n at hi
    rw [List.getD_eq_getElem?_getD, List.getElem?_eq_getElem hi] at hk
    simp only [Option.getD_some] at hk
    exact List.mem_flatMap.mpr ⟨_, List.getElem_mem hi, hk⟩
  · rw [rule_default A i hi] at hk
    simp [Cond.consts] at hk

theorem grid_complete (A : Act) (c : List Int) (hc : A.Valid c) :
    ∃ c', c' ∈ A.grid ∧ ∀ i, A.appB c' i = A.appB c i := by
  obtain ⟨hlen, hok⟩ := hc
  have hex : ∀ v, ∃ y, v < A.facts.length →
      (y ∈ A.reps v ∧ ∀ k ∈ A.consts v, SameCmp (c.getD v 0) y k) := by
    intro v
    by_cases hv : v < A.facts.length
    · obtain ⟨y, hy⟩ := rep_exists (A.consts v) (A.fact v) (c.getD v 0) (hok v hv)
      exact ⟨y, fun _ => hy⟩
    · exact ⟨0, fun h => absurd h hv⟩
  refine ⟨(List.range A.facts.length).map (fun v => Classical.choose (hex v)), ?_, ?_⟩
  · rw [mem_grid]
    refine ⟨by simp, fun v hv => ?_⟩
    rw [getD_map_range, if_pos hv]
    exact (Classical.choose_spec (hex v) hv).1
  · intro i
    unfold Act.appB
    apply cond_same
    intro v k hk
    have hkA := rule_consts A i v k hk
    by_cases hv : v < A.facts.length
    · rw [getD_map_range, if_pos hv]
      exact (Classical.choose_spec (hex v) hv).2 k hkA
    · have h1 : c.getD v 0 = 0 := by
        rw [List.getD_eq_getElem?_getD, List.getElem?_eq_none_iff.mpr (by omega)]; rfl
      rw [getD_map_range, if_neg hv, h1]
      exact ⟨Iff.rfl, Iff.rfl⟩

theorem claim_grid : Claim_grid := fun A => ⟨grid_sound A, grid_complete A⟩

/-- the one lemma every detector uses: a property of the rules' applicability holds on some
    valid case iff it holds on some grid case -/
theorem exists_valid_iff (A : Act) (Q : List Int → Bool)
    (hQ : ∀ c c', (∀ i, A.appB c i = A.appB c' i) → Q c = Q c') :
    (∃ c, A.Valid c ∧ Q c = true) ↔ A.grid.any Q = true := by
  rw [List.any_eq_true]
  constructor
  · rintro ⟨c, hc, hq⟩
    obtain ⟨c', hc', hsame⟩ := grid_complete A c hc
    exact ⟨c', hc', by rw [hQ c' c hsame]; exact hq⟩
  · rintro ⟨c, hc, hq⟩
    exact ⟨c, grid_sound A c hc, hq⟩

theorem forall_valid_iff (A : Act) (Q : List Int → Bool)
    (hQ : ∀ c c', (∀ i, A.appB c i = A.appB c' i) → Q c = Q c') :
    (∀ c, A.Valid c → Q c = true) ↔ A.grid.all Q = true := by
  rw [List.all_eq_true]
  constructor
  · intro h c hc
    exact h c (grid_sound A c hc)
  · intro h c hc
    obtain ⟨c', hc', hsame⟩ := grid_complete A c hc
    rw [← hQ c' c hsame]
    exact h c' hc'

/-! ### pointwise facts -/

theorem appB_iff (A : Act) (c : List Int) (i : Nat) : A.Applies c i ↔ A.appB c i = true := by
  unfold Act.Applies Act.appB
  constructor
  · exact fun h => h.2
  · intro h
    refine ⟨?_, h⟩
    by_cases hi : i < A.n
    · exact hi
    · rw [rule_default A i hi] at h
      simp [Cond.eval] at h

theorem winB_iff (A : Act) (c : List Int) (i : Nat) : A.winB A.cl c i = true ↔ A.Wins c i := by
  unfold Act.winB Act.Wins
  rw [Bool.and_eq_true, List.all_eq_true, ← appB_iff]
  refine and_congr_right (fun _ => ⟨fun h j hj hb => ?_, fun h j _ => ?_⟩)
  · have := h j (List.mem_range.mpr hb.lt.1)
    have ha : A.appB c j = true := hj.2
    rw [ha, (closure_iff A j i).mpr hb] at this
    simp at this
  · cases hj : A.appB c j
    · rfl
    · have hnb := h j ((appB_iff A c j).mpr hj)
      have hc : A.cl j i = false := by
        cases hc : A.cl j i
        · rfl
        · exact absurd ((closure_iff A j i).mp hc) hnb
      simp [hc]

theorem winB_congr (A : Act) (cl : Nat → Nat → Bool) (c c' : List Int)
    (h : ∀ i, A.appB c i = A.appB c' i) (i : Nat) : A.winB cl c i = A.winB cl c' i := by
  simp only [Act.winB, h]

/-! ### the evaluator -/

theorem classify_spec (l : List Nat) :
    (classify l = .none ↔ ∀ x, x ∉ l) ∧
    (∀ o, classify l = .one o ↔ (∃ x, x ∈ l) ∧ ∀ x ∈ l, x = o) ∧
    (classify l = .clash ↔ ∃ x y, x ∈ l ∧ y ∈ l ∧ x ≠ y) := by
  cases l with
  | nil => simp [classify]
  | cons a os =>
    simp only [classify]
    split
    · rename_i hall
      rw [List.all_eq_true] at hall
      have hall' : ∀ x ∈ a :: os, x = a := fun x hx => by
        rcases List.mem_cons.mp hx with hx | hx
        · exact hx
        · simpa using hall x hx
      refine ⟨⟨fun h => (by cases h), fun h => absurd (List.mem_cons.mpr (.inl rfl)) (h a)⟩,
        fun o => ⟨fun h => ?_, fun ⟨_, h⟩ => ?_⟩, ⟨fun h => (by cases h), ?_⟩⟩
      · cases h
        exact ⟨⟨a, List.mem_cons.mpr (.inl rfl)⟩, hall'⟩
      · rw [h a (List.mem_cons.mpr (.inl rfl))]
      · rintro ⟨x, y, hx, hy, hxy⟩
        exact absurd ((hall' x hx).trans (hall' y hy).symm) hxy
    · rename_i hall
      have hex : ∃ x ∈ os, x ≠ a := by
        apply Classical.byContradiction
        intro hn
        apply hall
        rw [List.all_eq_true]
        intro x hx
        have : x = a := Classical.byContradiction (fun hxa => hn ⟨x, hx, hxa⟩)
        simp [this]
      obtain ⟨x, hx, hxa⟩ := hex
      refine ⟨⟨fun h => (by cases h), fun h => absurd (List.mem_cons.mpr (.inl rfl)) (h a)⟩,
        fun o => ⟨fun h => (by cases h), fun ⟨_, h⟩ => ?_⟩, ⟨fun _ => ?_, fun _ => rfl⟩⟩
      · exact absurd ((h x (List.mem_cons.mpr (.inr hx))).trans (h a (List.mem_cons.mpr (.inl rfl))).symm) hxa
      · exact ⟨x, a, List.mem_cons.mpr (.inr hx), List.mem_cons.mpr (.inl rfl), hxa⟩

theorem mem_outs (A : Act) (c : List Int) (x : Nat) :
    x ∈ ((List.range A.n).filter (A.winB A.cl c)).map A.Out ↔ ∃ i, A.Wins c i ∧ A.Out i = x := by
  simp only [List.mem_map, List.mem_filter, List.mem_range]
  constructor
  · rintro ⟨i, ⟨_, hw⟩, hx⟩
    exact ⟨i, (winB_iff A c i).mp hw, hx⟩
  · rintro ⟨i, hw, hx⟩
    exact ⟨i, ⟨hw.1.1, (winB_iff A c i).mpr hw⟩, hx⟩

theorem claim_eval : Claim_eval := by
  intro A c
  have hs := classify_spec (((List.range A.n).filter (A.winB A.cl c)).map A.Out)
  have he : A.eval c = classify (((List.range A.n).filter (A.winB A.cl c)).map A.Out) := rfl
  rw [he]
  refine ⟨?_, fun o => ?_, ?_⟩
  · rw [hs.1]
    constructor
    · intro h i hw
      exact h (A.Out i) ((mem_outs A c _).mpr ⟨i, hw, rfl⟩)
    · intro h x hx
      obtain ⟨i, hw, _⟩ := (mem_outs A c x).mp hx
      exact h i hw
  · rw [hs.2.1 o]
    constructor
    · rintro ⟨⟨x, hx⟩, hall⟩
      obtain ⟨i, hw, _⟩ := (mem_outs A c x).mp hx
      exact ⟨⟨i, hw⟩, fun j hj => hall _ ((mem_outs A c _).mpr ⟨j, hj, rfl⟩)⟩
    · rintro ⟨⟨i, hw⟩, hall⟩
      refine ⟨⟨_, (mem_outs A c _).mpr ⟨i, hw, rfl⟩⟩, fun x hx => ?_⟩
      obtain ⟨j, hj, rfl⟩ := (mem_outs A c x).mp hx
      exact hall j hj
  · rw [hs.2.2]
    constructor
    · rintro ⟨x, y, hx, hy, hxy⟩
      obtain ⟨i, hi, rfl⟩ := (mem_outs A c x).mp hx
      obtain ⟨j, hj, rfl⟩ := (mem_outs A c y).mp hy
      exact ⟨i, j, hi, hj, hxy⟩
    · rintro ⟨i, j, hi, hj, hij⟩
      exact ⟨_, _, (mem_outs A c _).mpr ⟨i, hi, rfl⟩, (mem_outs A c _).mpr ⟨j, hj, rfl⟩, hij⟩

/-! ### determinacy -/

/-- a finite nonempty list has a maximal element under an acyclic transitive priority -/
theorem exists_max (A : Act) (hac : ∀ a, ¬ A.Beats a a) :
    ∀ (L : List Nat), L ≠ [] → ∃ m ∈ L, ∀ y ∈ L, ¬ A.Beats y m
  | [], h => absurd rfl h
  | x :: rest, _ => by
      by_cases hr : rest = []
      · subst hr
        refine ⟨x, by simp, fun y hy => ?_⟩
        simp at hy
        subst hy
        exact hac _
      · obtain ⟨m, hm, hmax⟩ := exists_max A hac rest hr
        by_cases hxm : A.Beats x m
        · refine ⟨x, by simp, fun y hy hyx => ?_⟩
          rcases List.mem_cons.mp hy with hy | hy
          · subst hy; exact hac _ hyx
          · exact hmax y hy (.trans hyx hxm)
        · refine ⟨m, by simp [hm], fun y hy => ?_⟩
          rcases List.mem_cons.mp hy with hy | hy
          · subst hy; exact hxm
          · exact hmax y hy

theorem claim_det : Claim_det := by
  intro A c hcyc hnc
  have hac : ∀ a, ¬ A.Beats a a := fun a h => hcyc ⟨a, h⟩
  have hev := claim_eval A c
  refine ⟨?_, fun o => ?_, ?_, ?_⟩
  · rw [hev.1]
    constructor
    · intro h i hi
      have hiL : i ∈ (List.range A.n).filter (A.appB c) :=
        List.mem_filter.mpr ⟨List.mem_range.mpr hi.1, (appB_iff A c i).mp hi⟩
      obtain ⟨m, hm, hmax⟩ := exists_max A hac ((List.range A.n).filter (A.appB c))
        (fun hL => by rw [hL] at hiL; simp at hiL)
      have hmL := List.mem_filter.mp hm
      apply h m
      refine ⟨(appB_iff A c m).mpr hmL.2, fun j hj => hmax j ?_⟩
      exact List.mem_filter.mpr ⟨List.mem_range.mpr hj.1, (appB_iff A c j).mp hj⟩
    · intro h i hw
      exact h i hw.1
  · rw [hev.2.1 o]
    constructor
    · rintro ⟨⟨i, hw⟩, hall⟩
      exact ⟨i, hw, hall i hw⟩
    · rintro ⟨i, hw, ho⟩
      exact ⟨⟨i, hw⟩, fun j hj => (hnc j i hj hw).trans ho⟩
  · rintro o₁ o₂ ⟨i, hi, rfl⟩ ⟨j, hj, rfl⟩
    exact hnc i j hi hj
  · intro h
    obtain ⟨i, j, hi, hj, hij⟩ := hev.2.2.mp h
    exact hij (hnc i j hi hj)

/-! ### detectors -/

theorem claim_cycle : Claim_cycle := by
  intro A
  unfold Act.hasCycle Act.hasCycleWith Act.Cycle
  rw [List.any_eq_true]
  constructor
  · rintro ⟨a, _, h⟩
    exact ⟨a, (closure_iff A a a).mp h⟩
  · rintro ⟨a, h⟩
    exact ⟨a, List.mem_range.mpr h.lt.1, (closure_iff A a a).mpr h⟩

theorem bnot_any_iff (l : List (List Int)) (Q : List Int → Bool) :
    (!(l.any Q)) = true ↔ ¬ (l.any Q = true) := by
  cases l.any Q <;> simp

theorem bnot_or_iff (x y : Bool) : (!x || y) = true ↔ (x = true → y = true) := by
  cases x <;> cases y <;> simp

theorem any_beats_iff (A : Act) (c : List Int) (b : Nat) :
    (List.range A.n).any (fun e => A.appB c e && A.cl e b) = true ↔
      ∃ e, A.Applies c e ∧ A.Beats e b := by
  rw [List.any_eq_true]
  constructor
  · rintro ⟨e, _, h⟩
    rw [Bool.and_eq_true] at h
    exact ⟨e, (appB_iff A c e).mpr h.1, (closure_iff A e b).mp h.2⟩
  · rintro ⟨e, he, hb⟩
    exact ⟨e, List.mem_range.mpr he.1, by
      rw [Bool.and_eq_true]; exact ⟨(appB_iff A c e).mp he, (closure_iff A e b).mpr hb⟩⟩

theorem claim_dead : Claim_dead := by
  intro A e b
  have h := exists_valid_iff A (fun c => A.appB c e && A.appB c b)
    (fun c c' hs => by simp only [hs])
  unfold Act.deadB Act.Dead
  rw [bnot_any_iff]
  apply not_congr
  constructor
  · intro hg
    obtain ⟨c, hc, hq⟩ := h.mpr hg
    have hq' : (A.appB c e && A.appB c b) = true := hq
    rw [Bool.and_eq_true] at hq'
    exact ⟨c, hc, (appB_iff A c e).mpr hq'.1, (appB_iff A c b).mpr hq'.2⟩
  · rintro ⟨c, hc, he, hb⟩
    exact h.mp ⟨c, hc, by
      show (A.appB c e && A.appB c b) = true
      rw [(appB_iff A c e).mp he, (appB_iff A c b).mp hb]; rfl⟩

theorem claim_never : Claim_never := by
  intro A i
  have h := exists_valid_iff A (fun c => A.appB c i) (fun c c' hs => by simp only [hs])
  unfold Act.neverB Act.Never
  rw [Bool.and_eq_true, decide_eq_true_eq, bnot_any_iff]
  refine and_congr_right (fun _ => not_congr ⟨fun hg => ?_, fun ⟨c, hc, hi⟩ =>
    h.mp ⟨c, hc, (appB_iff A c i).mp hi⟩⟩)
  obtain ⟨c, hc, hq⟩ := h.mpr hg
  exact ⟨c, hc, (appB_iff A c i).mpr hq⟩

theorem claim_swallowed : Claim_swallowed := by
  intro A b
  have h1 := exists_valid_iff A (fun c => A.appB c b) (fun c c' hs => by simp only [hs])
  have h2 := forall_valid_iff A
    (fun c => !A.appB c b || (List.range A.n).any (fun e => A.appB c e && A.cl e b))
    (fun c c' hs => by simp only [hs])
  unfold Act.swallowedB Act.swallowedWith Act.Swallowed
  rw [Bool.and_eq_true]
  apply and_congr
  · constructor
    · intro hg
      obtain ⟨c, hc, hq⟩ := h1.mpr hg
      exact ⟨c, hc, (appB_iff A c b).mpr hq⟩
    · rintro ⟨c, hc, hb⟩
      exact h1.mp ⟨c, hc, (appB_iff A c b).mp hb⟩
  · constructor
    · intro hg c hc hb
      have hq : (!A.appB c b || (List.range A.n).any (fun e => A.appB c e && A.cl e b)) = true :=
        h2.mpr hg c hc
      rw [bnot_or_iff, any_beats_iff] at hq
      exact hq ((appB_iff A c b).mp hb)
    · intro hall
      apply h2.mp
      intro c hc
      show (!A.appB c b || (List.range A.n).any (fun e => A.appB c e && A.cl e b)) = true
      rw [bnot_or_iff, any_beats_iff]
      intro hb
      exact hall c hc ((appB_iff A c b).mpr hb)

theorem claim_clash : Claim_clash := by
  intro A i j
  have h := exists_valid_iff A
    (fun c => A.winB A.cl c i && A.winB A.cl c j && A.Out i != A.Out j)
    (fun c c' hs => by simp only [winB_congr A A.cl c c' hs])
  unfold Act.clashB Act.clashWith Act.Clash
  constructor
  · intro hg
    obtain ⟨c, hc, hq⟩ := h.mpr hg
    have hq' : (A.winB A.cl c i && A.winB A.cl c j && A.Out i != A.Out j) = true := hq
    simp only [Bool.and_eq_true, bne_iff_ne, ne_eq] at hq'
    exact ⟨c, hc, (winB_iff A c i).mp hq'.1.1, (winB_iff A c j).mp hq'.1.2, hq'.2⟩
  · rintro ⟨c, hc, hi, hj, hne⟩
    apply h.mp
    refine ⟨c, hc, ?_⟩
    show (A.winB A.cl c i && A.winB A.cl c j && A.Out i != A.Out j) = true
    rw [(winB_iff A c i).mpr hi, (winB_iff A c j).mpr hj]
    simp [hne]

theorem claim_rawClash : Claim_rawClash := by
  intro A i j
  have h := exists_valid_iff A
    (fun c => A.appB c i && A.appB c j && A.Out i != A.Out j && !A.cl i j && !A.cl j i)
    (fun c c' hs => by simp only [hs])
  unfold Act.rawClashB Act.rawClashWith Act.RawClash
  have key : ∀ c, (A.appB c i && A.appB c j && A.Out i != A.Out j && !A.cl i j && !A.cl j i) = true ↔
      A.Applies c i ∧ A.Applies c j ∧ A.Out i ≠ A.Out j ∧ ¬ A.Beats i j ∧ ¬ A.Beats j i := by
    intro c
    rw [appB_iff, appB_iff, ← closure_iff, ← closure_iff]
    cases A.appB c i <;> cases A.appB c j <;> cases A.cl i j <;> cases A.cl j i <;> simp
  constructor
  · intro hg
    obtain ⟨c, hc, hq⟩ := h.mpr hg
    exact ⟨c, hc, (key c).mp hq⟩
  · rintro ⟨c, hc, hr⟩
    exact h.mp ⟨c, hc, (key c).mpr hr⟩

theorem claim_cert : Claim_cert := by
  intro A hcyc hcl c hc
  have hnc : ¬ A.Cycle := fun h => by
    have := (claim_cycle A).mpr h
    rw [hcyc] at this
    cases this
  have hnclash : ∀ i j, A.Wins c i → A.Wins c j → A.Out i = A.Out j := by
    intro i j hi hj
    apply Classical.byContradiction
    intro hne
    have := (claim_clash A i j).mpr ⟨c, hc, hi, hj, hne⟩
    rw [hcl i j] at this
    cases this
  have hd := claim_det A c hnc hnclash
  exact ⟨hd.1, hd.2.1⟩

end Defaults
