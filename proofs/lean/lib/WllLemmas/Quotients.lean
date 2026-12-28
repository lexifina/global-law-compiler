import WllLemmas.DivisorZero
/-!
WllLemmas.Quotients. Seats that go to the largest quotients.
* `max_exists`    : a non-empty list has a greatest member under any relation that is total and transitive on it.
* `top_exists`    : if at least k different cells are on the table, k different cells can be chosen so that no cell left
                    out ranks above a chosen one (ties in any order). This is the existence of a table award.
* `webster_iff`   : the divisor method with standard rounding (a half either way) can use up S > 0 seats exactly when
                    some entry has a positive count. Any number of entries.
-/
namespace WllLemmas.Quotients
open WllLemmas.DivisorZero

theorem max_exists {α : Type} (le : α → α → Prop) : ∀ L : List α, L ≠ [] →
    (∀ a ∈ L, ∀ b ∈ L, le a b ∨ le b a) → (∀ a ∈ L, ∀ b ∈ L, ∀ c ∈ L, le a b → le b c → le a c) →
    ∃ m ∈ L, ∀ x ∈ L, le x m
  | [], h, _, _ => absurd rfl h
  | [a], _, tot, _ => ⟨a, by simp, fun x hx => by
      rw [List.mem_singleton.1 hx]; exact (tot a (by simp) a (by simp)).elim id id⟩
  | a :: b :: l, _, tot, tr => by
    obtain ⟨m, hm, hmax⟩ := max_exists le (b :: l) (by simp)
      (fun x hx y hy => tot x (List.mem_cons_of_mem _ hx) y (List.mem_cons_of_mem _ hy))
      (fun x hx y hy z hz => tr x (List.mem_cons_of_mem _ hx) y (List.mem_cons_of_mem _ hy) z (List.mem_cons_of_mem _ hz))
    have hm' := List.mem_cons_of_mem a hm
    have ha : a ∈ a :: b :: l := List.mem_cons_self ..
    rcases tot a ha m hm' with h | h
    · exact ⟨m, hm', fun x hx => (List.mem_cons.1 hx).elim (fun e => e ▸ h) (hmax x)⟩
    · refine ⟨a, ha, fun x hx => (List.mem_cons.1 hx).elim (fun e => ?_) (fun hx' => ?_)⟩
      · rw [e]; exact (tot a ha a ha).elim id id
      · exact tr x hx m hm' a ha (hmax x hx') h

theorem top_exists {α : Type} [DecidableEq α] (le : α → α → Prop) : ∀ (k : Nat) (L ds : List α),
    (∀ a ∈ L, ∀ b ∈ L, le a b ∨ le b a) → (∀ a ∈ L, ∀ b ∈ L, ∀ c ∈ L, le a b → le b c → le a c) →
    ds.Nodup → (∀ d ∈ ds, d ∈ L) → k ≤ ds.length →
    ∃ cs : List α, cs.length = k ∧ cs.Nodup ∧ (∀ c ∈ cs, c ∈ L) ∧ ∀ c ∈ cs, ∀ c' ∈ L, c' ∉ cs → le c' c
  | 0, _, _, _, _, _, _, _ => ⟨[], rfl, List.nodup_nil, by simp, by simp⟩
  | k + 1, L, ds, tot, tr, nd, sub, hk => by
    have hne : L ≠ [] := by
      rintro rfl
      cases ds with
      | nil => simp at hk
      | cons d _ => exact absurd (sub d (List.mem_cons_self ..)) (List.not_mem_nil)
    obtain ⟨m, hm, hmax⟩ := max_exists le L hne tot tr
    have mem : ∀ x, x ∈ L.filter (fun y => decide (y ≠ m)) ↔ x ∈ L ∧ x ≠ m := fun x => by simp
    have hlen : k ≤ (ds.erase m).length := by
      have := @List.length_erase α _ _ m ds
      split at this <;> omega
    obtain ⟨cs, hl, hnd, hin, htop⟩ := top_exists le k (L.filter (fun y => decide (y ≠ m))) (ds.erase m)
      (fun a ha b hb => tot a ((mem a).1 ha).1 b ((mem b).1 hb).1)
      (fun a ha b hb c hc => tr a ((mem a).1 ha).1 b ((mem b).1 hb).1 c ((mem c).1 hc).1)
      (nd.erase m) (fun d hd => (mem d).2 ⟨sub d (List.mem_of_mem_erase hd), fun e => by
        subst e; exact absurd hd (List.Nodup.not_mem_erase nd)⟩) hlen
    refine ⟨m :: cs, by simp [hl], List.nodup_cons.2 ⟨fun h => ((mem m).1 (hin m h)).2 rfl, hnd⟩, ?_, ?_⟩
    · intro c hc
      rcases List.mem_cons.1 hc with rfl | hc
      · exact hm
      · exact ((mem c).1 (hin c hc)).1
    · intro c hc c' hc' hn
      rw [List.mem_cons, not_or] at hn
      rcases List.mem_cons.1 hc with rfl | hc
      · exact hmax c' hc'
      · exact htop c hc c' ((mem c').2 ⟨hc', hn.1⟩) hn.2

/-- a/x ≤ b/y and b/y ≤ d/z give a/x ≤ d/z (cross-multiplied, y > 0). -/
theorem ratio_trans {a x b y d z : Nat} (hy : 0 < y) (h1 : a * y ≤ b * x) (h2 : b * z ≤ d * y) : a * z ≤ d * x := by
  apply Nat.le_of_mul_le_mul_right _ hy
  calc a * z * y = a * y * z := Nat.mul_right_comm ..
    _ ≤ b * x * z := Nat.mul_le_mul_right z h1
    _ = b * z * x := Nat.mul_right_comm ..
    _ ≤ d * y * x := Nat.mul_le_mul_right x h2
    _ = d * x * y := Nat.mul_right_comm ..

/-- The entry next in line: greatest count / (2 * seats + 1). -/
theorem next_in_line {α : Type} (c : α → Nat) (ps : List (α × Nat)) (hne : ps ≠ []) :
    ∃ k ∈ ps, ∀ f ∈ ps, c f.1 * (2 * k.2 + 1) ≤ c k.1 * (2 * f.2 + 1) :=
  max_exists (fun e f => c e.1 * (2 * f.2 + 1) ≤ c f.1 * (2 * e.2 + 1)) ps hne
    (fun _ _ _ _ => Nat.le_total ..) (fun _ _ _ _ _ _ h1 h2 => ratio_trans (Nat.succ_pos _) h1 h2)

/-- Seats handed out one at a time to the entry next in line: no entry has a seat another entry had a better claim to. -/
theorem fair_exists {α : Type} (c : α → Nat) (L : List α) (hL : L ≠ []) : ∀ S : Nat, ∃ ps : List (α × Nat),
    ps.map Prod.fst = L ∧ (ps.map Prod.snd).sum = S ∧
      ∀ e ∈ ps, ∀ f ∈ ps, 2 * e.2 * c f.1 ≤ (2 * f.2 + 1) * c e.1 + c f.1
  | 0 => ⟨L.map (fun a => (a, 0)), by simp [Function.comp_def], by
      apply sum_snd_zero; intro e he; obtain ⟨a, _, rfl⟩ := List.mem_map.1 he; rfl, by
      intro e he f _; obtain ⟨a, _, rfl⟩ := List.mem_map.1 he; simp⟩
  | S + 1 => by
    obtain ⟨ps, hmap, hsum, hfair⟩ := fair_exists c L hL S
    have hne : ps ≠ [] := by rintro rfl; exact hL hmap.symm
    obtain ⟨k, hk, hmax⟩ := next_in_line c ps hne
    obtain ⟨s, t, rfl⟩ := List.append_of_mem hk
    refine ⟨s ++ (k.1, k.2 + 1) :: t, by simpa using hmap, ?_, ?_⟩
    · simp only [List.map_append, List.map_cons, List.sum_append, List.sum_cons] at hsum ⊢; omega
    · have old : ∀ e, e ∈ s ++ (k.1, k.2 + 1) :: t → e = (k.1, k.2 + 1) ∨ e ∈ s ++ k :: t := by
        intro e he
        simp only [List.mem_append, List.mem_cons] at he ⊢
        rcases he with h | h | h
        · exact .inr (.inl h)
        · exact .inl h
        · exact .inr (.inr (.inr h))
      intro e he f hf
      rcases old e he with rfl | he' <;> rcases old f hf with rfl | hf'
      · simp only [Nat.mul_add, Nat.add_mul]; omega
      · have h := hmax f hf'
        rw [Nat.mul_comm (c f.1), Nat.mul_comm (c k.1)] at h
        simp only [Nat.mul_add, Nat.add_mul] at h ⊢
        omega
      · have h := hfair e he' k hk
        simp only [Nat.mul_add, Nat.add_mul] at h ⊢
        omega
      · exact hfair e he' f hf'

/-- Exact, any entries and any S > 0: some divisor P/Q uses up the S seats iff some entry has a positive count. -/
theorem webster_iff {α : Type} (c : α → Nat) (L : List α) (S : Nat) (hS : 0 < S) :
    (∃ ps : List (α × Nat), ps.map Prod.fst = L ∧ (ps.map Prod.snd).sum = S ∧
      ∃ P Q : Nat, 0 < P ∧ 0 < Q ∧ ∀ e ∈ ps, websterOk P Q (c e.1) e.2) ↔ ∃ a ∈ L, 0 < c a := by
  constructor
  · rintro ⟨ps, hmap, hsum, P, Q, hP, _, hall⟩
    apply Classical.byContradiction
    intro hn
    have h0 : ∀ e ∈ ps, e.2 = 0 := by
      intro e he
      have hc : c e.1 = 0 := Nat.eq_zero_of_not_pos fun h => hn ⟨e.1, by
        rw [← hmap]; exact List.mem_map.2 ⟨e, he, rfl⟩, h⟩
      have := hall e he
      rw [hc] at this
      exact webster_zero hP this
    have := sum_snd_zero ps h0
    omega
  · rintro ⟨a, ha, hc⟩
    have hL : L ≠ [] := by rintro rfl; exact absurd ha (List.not_mem_nil)
    obtain ⟨ps, hmap, hsum, hfair⟩ := fair_exists c L hL S
    have hne : ps ≠ [] := by rintro rfl; exact hL hmap.symm
    obtain ⟨k, hk, hmax⟩ := next_in_line c ps hne
    have hk0 : 0 < c k.1 := by
      rw [← hmap] at ha
      obtain ⟨e, he, rfl⟩ := List.mem_map.1 ha
      have h := hmax e he
      apply Nat.pos_of_ne_zero
      intro h0
      rw [h0, Nat.zero_mul] at h
      exact absurd (Nat.mul_pos hc (Nat.succ_pos (2 * k.2))) (Nat.not_lt.2 h)
    refine ⟨ps, hmap, hsum, 2 * c k.1, 2 * k.2 + 1, by omega, by omega, fun e he => ⟨?_, ?_⟩⟩
    · have h := hfair e he k hk
      have h1 : 2 * e.2 * (2 * c k.1) = 2 * (2 * e.2 * c k.1) := Nat.mul_left_comm ..
      have h2 : 2 * c e.1 * (2 * k.2 + 1) = 2 * ((2 * k.2 + 1) * c e.1) := by
        rw [Nat.mul_assoc, Nat.mul_comm (c e.1)]
      omega
    · have h := hmax e he
      have h1 : 2 * c e.1 * (2 * k.2 + 1) = 2 * (c e.1 * (2 * k.2 + 1)) := Nat.mul_assoc ..
      have h2 : (2 * e.2 + 1) * (2 * c k.1) = 2 * (c k.1 * (2 * e.2 + 1)) := by
        rw [Nat.mul_left_comm, Nat.mul_comm (2 * e.2 + 1)]
      omega

end WllLemmas.Quotients
#print axioms WllLemmas.Quotients.top_exists
#print axioms WllLemmas.Quotients.webster_iff
