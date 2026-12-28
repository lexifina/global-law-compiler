/-
  Deadlines.Proof  (17 Dec 2026): `claim : Claim check checkProc`,
  the frozen claim of Spec.lean (sha256 732df43c...) for the checker of Check.lean.
-/
import Deadlines.Check

namespace Deadlines

/-! ## Walks of original constraints (positions in S), with their total allowance -/
def Walk (S : List Con) : Nat → List Nat → Nat → Int → Prop
  | _, [], _, _ => False
  | u, [i], x, w => ∃ c, S[i]? = some c ∧ c.src = u ∧ c.dst = x ∧ allowance c = w
  | u, i :: j :: r, x, w => ∃ c, S[i]? = some c ∧ c.src = u ∧ Walk S c.dst (j :: r) x (w - allowance c)

theorem walk_append (S : List Con) : ∀ (p q : List Nat) {u v x : Nat} {w1 w2 : Int},
    Walk S u p v w1 → Walk S v q x w2 → Walk S u (p ++ q) x (w1 + w2)
  | [], _, _, _, _, _, _, h, _ => h.elim
  | [_], [], _, _, _, _, _, _, h2 => h2.elim
  | [i], j :: r, u, v, x, w1, w2, h1, h2 => by
      obtain ⟨c, hc, hs, hd, ha⟩ := h1
      show ∃ c, S[i]? = some c ∧ c.src = u ∧ Walk S c.dst (j :: r) x (w1 + w2 - allowance c)
      refine ⟨c, hc, hs, ?_⟩
      have e : w1 + w2 - allowance c = w2 := by omega
      rw [e, hd]; exact h2
  | i :: j :: r, q, u, v, x, w1, w2, h1, h2 => by
      obtain ⟨c, hc, hs, hw⟩ := h1
      have ih := walk_append S (j :: r) q hw h2
      show ∃ c, S[i]? = some c ∧ c.src = u ∧ Walk S c.dst (j :: (r ++ q)) x (w1 + w2 - allowance c)
      refine ⟨c, hc, hs, ?_⟩
      have e : w1 + w2 - allowance c = w1 - allowance c + w2 := by omega
      rw [e]; exact ih

theorem holds_le {t : Nat → Int} {c : Con} (h : holds t c) : t c.dst - t c.src ≤ allowance c := by
  unfold holds at h; unfold allowance
  cases hs : c.strict <;> simp [hs] at h ⊢ <;> omega

theorem holds_of_le {t : Nat → Int} {c : Con} (h : t c.dst - t c.src ≤ allowance c) : holds t c := by
  unfold holds; unfold allowance at h
  cases hs : c.strict <;> simp [hs] at h ⊢ <;> omega

theorem walk_le (S : List Con) (t : Nat → Int) : ∀ (p : List Nat) {u x : Nat} {w : Int},
    Walk S u p x w → (∀ i ∈ p, ∀ c, S[i]? = some c → holds t c) → t x - t u ≤ w
  | [], _, _, _, h, _ => h.elim
  | [i], u, x, w, h, hall => by
      obtain ⟨c, hc, hs, hd, ha⟩ := h
      have := holds_le (hall i (by simp) c hc)
      subst hs hd; omega
  | i :: j :: r, u, x, w, h, hall => by
      obtain ⟨c, hc, hs, hw⟩ := h
      have h1 := holds_le (hall i (by simp) c hc)
      have h2 := walk_le S t (j :: r) hw (fun k hk => hall k (List.mem_cons_of_mem _ hk))
      subst hs; omega

theorem pick_cons {S : List Con} {i : Nat} {is : List Nat} {cs : List Con} :
    pick S (i :: is) = some cs ↔ ∃ c cs', S[i]? = some c ∧ pick S is = some cs' ∧ cs = c :: cs' := by
  simp only [pick]
  cases h1 : S[i]? with
  | none => simp
  | some c =>
    cases h2 : pick S is with
    | none => simp
    | some cs' =>
      simp only [Option.some.injEq]
      constructor
      · intro h; exact ⟨c, cs', rfl, rfl, h.symm⟩
      · rintro ⟨c1, cs1, e1, e2, e3⟩; cases e1; cases e2; exact e3.symm

/-- a walk is read off as the plain chain of its constraints -/
theorem chain_of_walk (S : List Con) : ∀ (p : List Nat) {u x : Nat} {w : Int}, Walk S u p x w →
    ∃ cs, pick S p = some cs ∧ Linked cs ∧
      (∃ a z, cs.head? = some a ∧ cs.getLast? = some z ∧ a.src = u ∧ z.dst = x) ∧ total cs = w
  | [], _, _, _, h => h.elim
  | [i], u, x, w, h => by
      obtain ⟨c, hc, hs, hd, ha⟩ := h
      refine ⟨[c], ?_, trivial, ⟨c, c, rfl, rfl, hs, hd⟩, ?_⟩
      · exact pick_cons.mpr ⟨c, [], hc, rfl, rfl⟩
      · simp [total, ha]
  | i :: j :: r, u, x, w, h => by
      obtain ⟨c, hc, hs, hw⟩ := h
      obtain ⟨cs, hp, hl, ⟨a, z, ha, hz, has, hzd⟩, ht⟩ := chain_of_walk S (j :: r) hw
      cases cs with
      | nil => simp at ha
      | cons b rest =>
        simp only [List.head?_cons, Option.some.injEq] at ha
        subst ha
        refine ⟨c :: b :: rest, pick_cons.mpr ⟨c, b :: rest, hc, hp, rfl⟩, ⟨has.symm, hl⟩,
          ⟨c, z, rfl, ?_, hs, hzd⟩, ?_⟩
        · rw [List.getLast?_cons_cons]; exact hz
        · simp only [total] at ht ⊢; omega

/-- and the plain chain is a walk -/
theorem walk_of_chain (S : List Con) : ∀ (p : List Nat) (cs : List Con) (a z : Con),
    pick S p = some cs → Linked cs → cs.head? = some a → cs.getLast? = some z →
    Walk S a.src p z.dst (total cs)
  | [], cs, a, z, hp, _, ha, _ => by
      simp [pick] at hp; subst hp; simp at ha
  | [i], cs, a, z, hp, _, ha, hz => by
      obtain ⟨c, cs', hc, hp', e⟩ := pick_cons.mp hp
      simp [pick] at hp'; subst hp'; subst e
      simp at ha hz; subst ha; subst hz
      exact ⟨c, hc, rfl, rfl, by simp [total]⟩
  | i :: j :: r, cs, a, z, hp, hl, ha, hz => by
      obtain ⟨c, cs', hc, hp', e⟩ := pick_cons.mp hp
      subst e
      obtain ⟨c2, cs2, _, _, e2⟩ := pick_cons.mp hp'
      subst e2
      simp only [List.head?_cons, Option.some.injEq] at ha
      subst ha
      obtain ⟨hlink, hl'⟩ := hl
      rw [List.getLast?_cons_cons] at hz
      have ih := walk_of_chain S (j :: r) (c2 :: cs2) c2 z hp' hl' rfl hz
      refine ⟨c, hc, rfl, ?_⟩
      rw [hlink]
      have e : total (c :: c2 :: cs2) - allowance c = total (c2 :: cs2) := by
        simp only [total]; omega
      rw [e]; exact ih

/-- the constraints of a clash cannot all hold, whatever the days -/
theorem clash_local (S : List Con) (cyc : List Nat) (h : IsClash S cyc) (t : Nat → Int) :
    ¬ ∀ i ∈ cyc, ∀ c, S[i]? = some c → holds t c := by
  intro hall
  obtain ⟨cs, hp, hl, ⟨a, z, ha, hz, hza⟩, hneg⟩ := h
  have hw := walk_of_chain S cyc cs a z hp hl ha hz
  have := walk_le S t cyc hw hall
  rw [hza] at this; omega

theorem clashInfeasible : ClashInfeasible := by
  intro S cyc h ⟨t, ht⟩
  exact clash_local S cyc h t (fun i _ c hc => ht c (List.mem_of_getElem? hc))

/-! ## The elimination invariant -/
def Good (S : List Con) (vs : List Nat) (A : List Arc) : Prop :=
  ∀ a ∈ A, Walk S a.src a.why a.dst a.w ∧ a.src ∈ vs ∧ a.dst ∈ vs

def ArcOk (t : Nat → Int) (a : Arc) : Prop := t a.dst - t a.src ≤ a.w

theorem good_elim {S : List Con} {v : Nat} {vs : List Nat} {A : List Arc}
    (hg : Good S (v :: vs) A) : Good S vs (elim v A) := by
  intro b hb
  rcases List.mem_append.mp hb with hr | hj
  · have ⟨ha, hc⟩ := List.mem_filter.mp hr
    simp at hc
    obtain ⟨hw, hs, hd⟩ := hg b ha
    refine ⟨hw, ?_, ?_⟩
    · rcases List.mem_cons.mp hs with e | e
      · exact absurd e hc.1
      · exact e
    · rcases List.mem_cons.mp hd with e | e
      · exact absurd e hc.2
      · exact e
  · obtain ⟨a, ha, hm⟩ := List.mem_flatMap.mp hj
    obtain ⟨c, hc, e⟩ := List.mem_map.mp hm
    subst e
    have ⟨ha', ha2⟩ := List.mem_filter.mp ha
    have ⟨hc', hc2⟩ := List.mem_filter.mp hc
    simp at ha2 hc2
    obtain ⟨hwa, hsa, _⟩ := hg a ha'
    obtain ⟨hwc, _, hdc⟩ := hg c hc'
    refine ⟨?_, ?_, ?_⟩
    · show Walk S a.src (a.why ++ c.why) c.dst (a.w + c.w)
      rw [ha2.1] at hwa; rw [hc2.1] at hwc
      exact walk_append S _ _ hwa hwc
    · show a.src ∈ vs
      rcases List.mem_cons.mp hsa with e | e
      · exact absurd e ha2.2
      · exact e
    · show c.dst ∈ vs
      rcases List.mem_cons.mp hdc with e | e
      · exact absurd e hc2.2
      · exact e

theorem lo1_le_m : ∀ (m : Int) (l : List Int), lo1 m l ≤ m
  | _, [] => Int.le_refl _
  | m, x :: xs => by
      have := lo1_le_m (min m x) xs
      simp only [lo1]; omega

theorem lo1_le : ∀ (m : Int) (l : List Int), ∀ y ∈ l, lo1 m l ≤ y
  | _, [], _, h => by simp at h
  | m, x :: xs, y, h => by
      simp only [lo1]
      rcases List.mem_cons.mp h with e | e
      · have := lo1_le_m (min m x) xs; subst e; omega
      · exact lo1_le (min m x) xs y e

theorem lo1_mem : ∀ (m : Int) (l : List Int), lo1 m l = m ∨ lo1 m l ∈ l
  | _, [] => Or.inl rfl
  | m, x :: xs => by
      simp only [lo1]
      rcases lo1_mem (min m x) xs with e | e
      · rw [e]
        by_cases hmx : m ≤ x
        · left; omega
        · right; have : min m x = x := by omega
          rw [this]; exact List.mem_cons_self
      · right; exact List.mem_cons_of_mem _ e

theorem hi1_ge_m : ∀ (m : Int) (l : List Int), m ≤ hi1 m l
  | _, [] => Int.le_refl _
  | m, x :: xs => by
      have := hi1_ge_m (max m x) xs
      simp only [hi1]; omega

theorem hi1_ge : ∀ (m : Int) (l : List Int), ∀ y ∈ l, y ≤ hi1 m l
  | _, [], _, h => by simp at h
  | m, x :: xs, y, h => by
      simp only [hi1]
      rcases List.mem_cons.mp h with e | e
      · have := hi1_ge_m (max m x) xs; subst e; omega
      · exact hi1_ge (max m x) xs y e

theorem val_le_in {v : Nat} {A : List Arc} {t : Nat → Int} {a : Arc} (ha : a ∈ ins v A) :
    valFor v A t ≤ t a.src + a.w := by
  have hm : t a.src + a.w ∈ (ins v A).map (fun a => t a.src + a.w) := List.mem_map.mpr ⟨a, ha, rfl⟩
  unfold valFor
  split
  · next u us hU =>
      rw [hU] at hm
      rcases List.mem_cons.mp hm with e | e
      · rw [← e]; exact lo1_le_m _ _
      · exact lo1_le u us _ e
  · next hU => rw [hU] at hm; simp at hm

theorem val_ge_out {v : Nat} {A : List Arc} {t : Nat → Int} {a : Arc}
    (h : ∀ b ∈ elim v A, ArcOk t b) (hao : a ∈ outs v A) :
    t a.dst - a.w ≤ valFor v A t := by
  unfold valFor
  split
  · next u us hU =>
      have hm : lo1 u us ∈ (ins v A).map (fun a => t a.src + a.w) := by
        rw [hU]
        rcases lo1_mem u us with e | e
        · rw [e]; exact List.mem_cons_self
        · exact List.mem_cons_of_mem _ e
      obtain ⟨a0, ha0, he⟩ := List.mem_map.mp hm
      have hj : joinArc a0 a ∈ elim v A :=
        List.mem_append.mpr (Or.inr (List.mem_flatMap.mpr ⟨a0, ha0, List.mem_map.mpr ⟨a, hao, rfl⟩⟩))
      have := h _ hj
      simp only [ArcOk, joinArc] at this
      rw [← he]; omega
  · next hU =>
      have hm : t a.dst - a.w ∈ (outs v A).map (fun b => t b.dst - b.w) := List.mem_map.mpr ⟨a, hao, rfl⟩
      split
      · next l ls hL =>
          rw [hL] at hm
          rcases List.mem_cons.mp hm with e | e
          · rw [← e]; exact hi1_ge_m _ _
          · exact hi1_ge l ls _ e
      · next hL => rw [hL] at hm; simp at hm

theorem extend (v : Nat) (A : List Arc) (t : Nat → Int)
    (hnb : ∀ a ∈ A, ¬ badLoop v a = true) (h : ∀ b ∈ elim v A, ArcOk t b) :
    ∀ a ∈ A, ArcOk (fun x => if x = v then valFor v A t else t x) a := by
  intro a ha
  unfold ArcOk
  by_cases hs : a.src = v <;> by_cases hd : a.dst = v
  · have := hnb a ha
    simp [badLoop, hs, hd] at this
    simp [hs, hd]; omega
  · have hao : a ∈ outs v A := List.mem_filter.mpr ⟨ha, by simp [hs, hd]⟩
    have := val_ge_out h hao
    simp [hs, hd]; omega
  · have hai : a ∈ ins v A := List.mem_filter.mpr ⟨ha, by simp [hs, hd]⟩
    have := val_le_in (t := t) hai
    simp [hs, hd]; omega
  · have har : a ∈ elim v A := List.mem_append.mpr (Or.inl (List.mem_filter.mpr ⟨ha, by simp [hs, hd]⟩))
    have := h a har
    simp only [ArcOk] at this
    simp [hs, hd]; omega

/-! ## Pruning keeps a subset and dominates every dropped arc -/
theorem insertArc_sub (a : Arc) : ∀ (L : List Arc), ∀ x ∈ insertArc a L, x = a ∨ x ∈ L
  | [], x, h => by simp [insertArc] at h; exact Or.inl h
  | b :: bs, x, h => by
      simp only [insertArc] at h
      split at h
      · exact Or.inr h
      · split at h
        · rcases insertArc_sub a bs x h with e | e
          · exact Or.inl e
          · exact Or.inr (List.mem_cons_of_mem _ e)
        · rcases List.mem_cons.mp h with e | e
          · exact Or.inr (e ▸ List.mem_cons_self)
          · rcases insertArc_sub a bs x e with e2 | e2
            · exact Or.inl e2
            · exact Or.inr (List.mem_cons_of_mem _ e2)

def Dom (x y : Arc) : Prop := x.src = y.src ∧ x.dst = y.dst ∧ x.w ≤ y.w

theorem better_dom {a b : Arc} (h : better a b = true) : Dom a b := by
  simp [better] at h; exact ⟨h.1.1, h.1.2, h.2⟩

theorem insertArc_dom (a : Arc) : ∀ (L : List Arc), ∀ y ∈ a :: L, ∃ x ∈ insertArc a L, Dom x y
  | [], y, h => by
      simp at h; subst h; exact ⟨y, by simp [insertArc], rfl, rfl, Int.le_refl _⟩
  | b :: bs, y, h => by
      simp only [insertArc]
      split
      · next hb =>
          rcases List.mem_cons.mp h with e | e
          · subst e; exact ⟨b, List.mem_cons_self, better_dom hb⟩
          · exact ⟨y, e, rfl, rfl, Int.le_refl _⟩
      · split
        · next _ hab =>
            have ih := insertArc_dom a bs
            rcases List.mem_cons.mp h with e | e
            · exact ih y (e ▸ List.mem_cons_self)
            · rcases List.mem_cons.mp e with e2 | e2
              · obtain ⟨x, hx, d1, d2, d3⟩ := ih a List.mem_cons_self
                obtain ⟨f1, f2, f3⟩ := better_dom hab
                subst e2
                exact ⟨x, hx, d1.trans f1, d2.trans f2, Int.le_trans d3 f3⟩
              · exact ih y (List.mem_cons_of_mem _ e2)
        · have ih := insertArc_dom a bs
          rcases List.mem_cons.mp h with e | e
          · obtain ⟨x, hx, hd⟩ := ih y (e ▸ List.mem_cons_self)
            exact ⟨x, List.mem_cons_of_mem _ hx, hd⟩
          · rcases List.mem_cons.mp e with e2 | e2
            · subst e2; exact ⟨y, List.mem_cons_self, rfl, rfl, Int.le_refl _⟩
            · obtain ⟨x, hx, hd⟩ := ih y (List.mem_cons_of_mem _ e2)
              exact ⟨x, List.mem_cons_of_mem _ hx, hd⟩

theorem prune_sub : ∀ (A : List Arc), ∀ x ∈ prune A, x ∈ A
  | [], x, h => by simp [prune] at h
  | a :: as, x, h => by
      simp only [prune, List.foldr_cons] at h
      rcases insertArc_sub a _ x h with e | e
      · exact e ▸ List.mem_cons_self
      · exact List.mem_cons_of_mem _ (prune_sub as x e)

theorem prune_dom : ∀ (A : List Arc), ∀ y ∈ A, ∃ x ∈ prune A, Dom x y
  | [], y, h => by simp at h
  | a :: as, y, h => by
      simp only [prune, List.foldr_cons]
      rcases List.mem_cons.mp h with e | e
      · exact insertArc_dom a _ y (e ▸ List.mem_cons_self)
      · obtain ⟨x, hx, d1, d2, d3⟩ := prune_dom as y e
        obtain ⟨z, hz, f1, f2, f3⟩ := insertArc_dom a (as.foldr insertArc []) x (List.mem_cons_of_mem _ hx)
        exact ⟨z, hz, f1.trans d1, f2.trans d2, Int.le_trans f3 d3⟩

theorem good_prune {S : List Con} {vs : List Nat} {A : List Arc} (hg : Good S vs A) : Good S vs (prune A) :=
  fun a ha => hg a (prune_sub A a ha)

theorem ok_of_prune {t : Nat → Int} {A : List Arc} (h : ∀ b ∈ prune A, ArcOk t b) : ∀ b ∈ A, ArcOk t b := by
  intro b hb
  obtain ⟨x, hx, d1, d2, d3⟩ := prune_dom A b hb
  have := h x hx; simp only [ArcOk] at this ⊢; rw [← d1, ← d2]; omega

theorem run_clash (S : List Con) : ∀ (vs : List Nat) (A : List Arc) (cyc : List Nat),
    Good S vs A → run vs A = .inl cyc → IsClash S cyc
  | [], _, _, _, h => by simp [run] at h
  | v :: vs, A, cyc, hg, h => by
      unfold run at h
      cases hf : A.find? (badLoop v) with
      | some a =>
          rw [hf] at h; simp at h
          subst h
          have ha := List.mem_of_find?_eq_some hf
          have hb := List.find?_some hf
          simp [badLoop] at hb
          obtain ⟨hw, _, _⟩ := hg a ha
          obtain ⟨cs, hp, hl, ⟨x, z, hx, hz, hxs, hzd⟩, ht⟩ := chain_of_walk S a.why hw
          refine ⟨cs, hp, hl, ⟨x, z, hx, hz, ?_⟩, ?_⟩
          · rw [hxs, hzd, hb.1.1, hb.1.2]
          · omega
      | none =>
          rw [hf] at h
          cases hr : run vs (prune (elim v A)) with
          | inl c =>
              rw [hr] at h; simp at h; subst h
              exact run_clash S vs (prune (elim v A)) c (good_prune (good_elim hg)) hr
          | inr t => rw [hr] at h; simp at h

theorem run_sched (S : List Con) : ∀ (vs : List Nat) (A : List Arc) (t : Nat → Int),
    Good S vs A → run vs A = .inr t → ∀ a ∈ A, ArcOk t a
  | [], _, _, hg, _ => by
      intro a ha; exact absurd (hg a ha).2.1 (by simp)
  | v :: vs, A, t, hg, h => by
      unfold run at h
      cases hf : A.find? (badLoop v) with
      | some a => rw [hf] at h; simp at h
      | none =>
          rw [hf] at h
          cases hr : run vs (prune (elim v A)) with
          | inl c => rw [hr] at h; simp at h
          | inr t0 =>
              rw [hr] at h; simp at h; subst h
              have ih := ok_of_prune (run_sched S vs (prune (elim v A)) t0 (good_prune (good_elim hg)) hr)
              have hnb : ∀ a ∈ A, ¬ badLoop v a = true := by
                intro a ha; exact List.find?_eq_none.mp hf a ha
              exact extend v A t0 hnb ih

/-! ## From constraints to arcs and back -/
theorem lt_nEvents : ∀ (S : List Con), ∀ c ∈ S, c.src < nEvents S ∧ c.dst < nEvents S
  | [], _, h => by simp at h
  | d :: ds, c, h => by
      simp only [nEvents]
      rcases List.mem_cons.mp h with e | e
      · subst e; omega
      · have := lt_nEvents ds c e; omega

theorem good_from (S : List Con) (n : Nat) : ∀ (k : Nat) (L : List Con),
    (∀ j c, L[j]? = some c → S[k + j]? = some c) → (∀ c ∈ L, c.src < n ∧ c.dst < n) →
    Good S (List.range n) (arcsFrom k L)
  | _, [], _, _ => by intro a ha; simp [arcsFrom] at ha
  | k, c :: cs, hS, hn => by
      intro a ha
      simp only [arcsFrom, List.mem_cons] at ha
      rcases ha with e | e
      · subst e
        have := hn c List.mem_cons_self
        refine ⟨⟨c, by simpa using hS 0 c rfl, rfl, rfl, rfl⟩, ?_, ?_⟩
        · simp; omega
        · simp; omega
      · refine good_from S n (k + 1) cs ?_ (fun d hd => hn d (List.mem_cons_of_mem _ hd)) a e
        intro j d hd
        have := hS (j + 1) d (by simpa using hd)
        rwa [show k + (j + 1) = k + 1 + j by omega] at this

theorem arc_of_con : ∀ (k : Nat) (L : List Con), ∀ c ∈ L,
    ∃ a ∈ arcsFrom k L, a.src = c.src ∧ a.dst = c.dst ∧ a.w = allowance c
  | _, [], _, h => by simp at h
  | k, d :: ds, c, h => by
      rcases List.mem_cons.mp h with e | e
      · subst e; exact ⟨_, List.mem_cons_self, rfl, rfl, rfl⟩
      · obtain ⟨a, ha, h1⟩ := arc_of_con (k + 1) ds c e
        exact ⟨a, List.mem_cons_of_mem _ ha, h1⟩

theorem good_init (S : List Con) : Good S (List.range (nEvents S)) (arcsFrom 0 S) :=
  good_from S _ 0 S (fun j c h => by simpa using h) (lt_nEvents S)

theorem dayOf_range {n i : Nat} {t : Nat → Int} (h : i < n) :
    dayOf ((List.range n).map t) i = t i := by
  simp [dayOf, List.getD_eq_getElem?_getD, h]

theorem soundSchedule : SoundSchedule check := by
  intro S s h c hc
  unfold check at h
  split at h
  · simp at h
  · next t hr =>
      simp only [Verdict.schedule.injEq] at h
      subst h
      obtain ⟨a, ha, hs, hd, hw⟩ := arc_of_con 0 S c hc
      have hok := run_sched S _ _ t (good_init S) hr a ha
      have hb := lt_nEvents S c hc
      simp only [ArcOk] at hok
      apply holds_of_le
      rw [dayOf_range hb.1, dayOf_range hb.2]
      rw [← hs, ← hd, ← hw]; exact hok

theorem soundClash : SoundClash check := by
  intro S cyc h
  unfold check at h
  split at h
  · next c hr =>
      simp only [Verdict.clash.injEq] at h
      subst h
      exact run_clash S _ _ c (good_init S) hr
  · simp at h

theorem decides : Decides check := by
  intro S
  constructor
  · intro hf
    cases hc : check S with
    | schedule s => exact ⟨s, rfl⟩
    | clash cyc => exact absurd hf (clashInfeasible S cyc (soundClash S cyc hc))
  · rintro ⟨s, hs⟩
    exact ⟨dayOf s, soundSchedule S s hs⟩

theorem exact : Exact := by
  intro S
  constructor
  · rintro hf ⟨cyc, hc⟩; exact clashInfeasible S cyc hc hf
  · intro hn
    cases hc : check S with
    | schedule s => exact ⟨dayOf s, soundSchedule S s hc⟩
    | clash cyc => exact absurd ⟨cyc, soundClash S cyc hc⟩ hn

/-! ## Procedures -/
theorem consOf_iff (t : Nat → Int) (p : Period) :
    PeriodHolds t p ↔ ∀ c ∈ consOf p, holds t c := by
  rcases p with ⟨f, s, lo, hi⟩
  rcases lo with _ | ⟨d1, _ | _⟩ <;> rcases hi with _ | ⟨d2, _ | _⟩ <;>
    simp [PeriodHolds, consOf, meetsLow, meetsHigh, holds] <;> omega

theorem mem_flat : ∀ (k0 : Nat) (L : List Period) (c : Con) (k : Nat), (c, k) ∈ flat k0 L →
    ∃ j p, k = k0 + j ∧ L[j]? = some p ∧ c ∈ consOf p
  | _, [], _, _, h => by simp [flat] at h
  | k0, p :: ps, c, k, h => by
      simp only [flat, List.mem_append, List.mem_map, Prod.mk.injEq] at h
      rcases h with ⟨c', hc', e1, e2⟩ | h
      · subst e1; subst e2; exact ⟨0, p, by omega, rfl, hc'⟩
      · obtain ⟨j, q, e, hq, hc⟩ := mem_flat (k0 + 1) ps c k h
        exact ⟨j + 1, q, by omega, by simpa using hq, hc⟩

theorem flat_mem : ∀ (k0 : Nat) (L : List Period) (p : Period) (c : Con), p ∈ L → c ∈ consOf p →
    ∃ k, (c, k) ∈ flat k0 L
  | _, [], _, _, h, _ => by simp at h
  | k0, q :: qs, p, c, h, hc => by
      rcases List.mem_cons.mp h with e | e
      · subst e; exact ⟨k0, List.mem_append.mpr (Or.inl (List.mem_map.mpr ⟨c, hc, rfl⟩))⟩
      · obtain ⟨k, hk⟩ := flat_mem (k0 + 1) qs p c e hc
        exact ⟨k, List.mem_append.mpr (Or.inr hk)⟩

theorem mem_dedup : ∀ (l : List Nat) (x : Nat), x ∈ dedup l ↔ x ∈ l
  | [], _ => by simp [dedup]
  | y :: ys, x => by
      have ih := mem_dedup ys x
      simp only [dedup]
      split
      · next hy =>
          rw [ih]; constructor
          · exact List.mem_cons_of_mem _
          · intro h; rcases List.mem_cons.mp h with e | e
            · subst e; exact (mem_dedup ys x).mp hy
            · exact e
      · rw [List.mem_cons, List.mem_cons, ih]

theorem pick_some : ∀ (S : List Con) (cyc : List Nat) (cs : List Con), pick S cyc = some cs →
    ∀ j ∈ cyc, ∃ c, S[j]? = some c
  | _, [], _, _, j, hj => by simp at hj
  | S, i :: is, cs, h, j, hj => by
      obtain ⟨c, cs', hc, hp, _⟩ := pick_cons.mp h
      rcases List.mem_cons.mp hj with e | e
      · subst e; exact ⟨c, hc⟩
      · exact pick_some S is cs' hp j e

theorem owner_of (F : List (Con × Nat)) (j : Nat) (c : Con) (h : (F.map Prod.fst)[j]? = some c) :
    (c, ((F[j]?).map Prod.snd).getD 0) ∈ F := by
  rw [List.getElem?_map] at h
  cases hF : F[j]? with
  | none => rw [hF] at h; simp at h
  | some x =>
      rw [hF] at h; simp at h
      have := List.mem_of_getElem? hF
      simp only [Option.map_some, Option.getD_some]
      rw [← h]; exact this

theorem procSound : ProcSound checkProc := by
  constructor
  · intro P s h p hp
    unfold checkProc at h
    split at h
    · next s0 hs0 =>
        simp only [Verdict.schedule.injEq] at h
        subst h
        have hall := soundSchedule _ _ hs0
        apply (consOf_iff _ p).mpr
        intro c hc
        obtain ⟨k, hk⟩ := flat_mem 0 P p c hp hc
        exact hall c (List.mem_map.mpr ⟨(c, k), hk, rfl⟩)
    · simp at h
  · intro P ps h
    unfold checkProc at h
    split at h
    · simp at h
    · next cyc hcl =>
        simp only [Verdict.clash.injEq] at h
        subst h
        have hc := soundClash _ _ hcl
        have hcs : ∀ j ∈ cyc, ∃ c, ((flat 0 P).map Prod.fst)[j]? = some c := by
          obtain ⟨cs, hp, _⟩ := hc; exact pick_some _ cyc cs hp
        constructor
        · intro i hi
          simp only [owners, mem_dedup, List.mem_map] at hi
          obtain ⟨j, hj, e⟩ := hi
          obtain ⟨c, hcj⟩ := hcs j hj
          have hm := owner_of _ j c hcj
          rw [e] at hm
          obtain ⟨j', p, e', hp, _⟩ := mem_flat 0 P c i hm
          have := (List.getElem?_eq_some_iff.mp hp).1
          omega
        · rintro ⟨t, ht⟩
          apply clash_local _ cyc hc t
          intro j hj c hcj
          have hm := owner_of _ j c hcj
          obtain ⟨j', p, e', hp, hcp⟩ := mem_flat 0 P c _ hm
          have hi : ((((flat 0 P)[j]?).map Prod.snd).getD 0) ∈ owners (flat 0 P) cyc := by
            simp only [owners, mem_dedup]
            exact List.mem_map.mpr ⟨j, hj, rfl⟩
          have hP := ht _ hi p (by rw [e']; simpa using hp)
          exact (consOf_iff t p).mp hP c hcp

theorem procDecides : ProcDecides checkProc := by
  intro P
  constructor
  · rintro ⟨t, ht⟩
    have hf : Feasible ((flat 0 P).map Prod.fst) := by
      refine ⟨t, ?_⟩
      intro c hc
      obtain ⟨⟨c', k⟩, hm, e⟩ := List.mem_map.mp hc
      simp at e; subst e
      obtain ⟨j, p, _, hp, hcp⟩ := mem_flat 0 P c' k hm
      exact (consOf_iff t p).mp (ht p (List.mem_of_getElem? hp)) c' hcp
    obtain ⟨s, hs⟩ := (decides _).mp hf
    exact ⟨s, by unfold checkProc; rw [hs]⟩
  · rintro ⟨s, hs⟩
    exact ⟨dayOf s, procSound.1 P s hs⟩

theorem claim : Claim check checkProc :=
  ⟨soundSchedule, soundClash, clashInfeasible, exact, decides, procSound, procDecides⟩

end Deadlines
