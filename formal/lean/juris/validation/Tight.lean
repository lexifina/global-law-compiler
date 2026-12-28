import FMA
import Juris

/-! Converses of the one-way lemmas under the certificate checks and the bound checks, and small counterexamples where
the converse is false. Nothing here is about a law. glc-prov: method -/

namespace Tight
open Juris

/- Intervals. -/

theorem left_shift_iff (lo x : Int) (ps : List Band) (h : lo ≤ x) :
    (∀ p ∈ ps, ¬ hit p x) ↔ ∃ y, lo ≤ y ∧ y ≤ x ∧ (y = lo ∨ ∃ p ∈ ps, y = p.2 + 1) ∧
      ∀ p ∈ ps, ∀ z, y ≤ z → z ≤ x → ¬ hit p z :=
  ⟨left_shift lo x ps h, fun ⟨_, _, b, _, k⟩ p m => k p m x b (Int.le_refl x)⟩

/- Clauses and rules. -/

theorem from_state_iff (cs : Clauses) :
    (∃ v : State, (cs.all fun c => c.any fun l => decide (v l.1 = l.2)) = true) ↔ ∃ w, holds cs w := by
  refine ⟨fun ⟨v, p⟩ => from_state cs v p, fun ⟨w, h⟩ => ⟨w, ?_⟩⟩
  simp only [List.all_eq_true, List.any_eq_true, decide_eq_true_eq]
  exact h

theorem representative_iff (rs : List Rule) (v : State) :
    fixes rs v ↔ ∃ w ∈ models rs, ∀ i ∈ support rs, w i = v i := by
  refine ⟨representative rs v, fun ⟨w, m, e⟩ => ?_⟩
  refine fixed_local rs w v (fun i h => (e i h).symm) ?_
  simp only [models, List.mem_filter, List.all_eq_true, decide_eq_true_eq] at m
  exact m.2

/-- A trail with a true literal need not come from hints: the empty hint list proves nothing. -/
theorem rup_needed : ∃ (db : DB) (v : State) (trail : List Lit), known db v ∧ (∃ l ∈ trail, v l.1 = l.2) ∧
    rup db trail [] = false :=
  ⟨#[], fun _ => true, [(0, true)], by simp [known], ⟨_, List.mem_singleton.mpr rfl, rfl⟩, by simp [rup]⟩

/- Parts and walks. -/

theorem inconsistent_needed : ∃ large small : List (Test Unit Bool),
    (∀ c ∈ small, c ∈ large) ∧ (¬ ∃ x, ∀ c ∈ large, c x) ∧ ∃ x, ∀ c ∈ small, c x :=
  ⟨[fun _ => False], [], by simp, by simp, ⟨fun _ => true, by simp⟩⟩

theorem extend_needed : ∃ (a b i j : Int) (es : Links), Walk ((a,b)::es) i j ∧ ¬ Walk es i j :=
  ⟨0, 1, 0, 1, [], .more (List.mem_singleton.mpr rfl) (.stay 1), fun h => by
    cases h with
    | more e _ => cases e⟩

/-- A negative sum does not by itself come from listed edges: an empty list of steps proves nothing. -/
theorem sum_needed : ∃ (es : List Edge) (x : Times) (i j z : Int),
    (∀ p ∈ es, onTime x p) ∧ x i - x j + z < 0 ∧ addCost es.toArray j i z [] = false :=
  ⟨[], fun i => i, 0, 1, 0, by simp, by decide, by decide⟩

/- Bounds on single variables. -/
open Compose

theorem meet_iff (a : Env) (xs ys : DNF) : Realized a (meet xs ys) ↔ Realized a xs ∧ Realized a ys := by
  refine ⟨?_, fun h => meet_ok a xs ys h.1 h.2⟩
  rintro ⟨z, hz, k⟩
  obtain ⟨x, hx, h⟩ := List.mem_flatMap.mp hz
  obtain ⟨y, hy, rfl⟩ := List.mem_map.mp h
  exact ⟨⟨x, hx, fun b m => k b (List.mem_append_left _ m)⟩, ⟨y, hy, fun b m => k b (List.mem_append_right _ m)⟩⟩

/-- Except where the comparison is dropped, the bound says exactly what the signed comparison says. -/
theorem cut_iff (a : Env) (s : Bool) (x y : Term) (kept : cut s x y ≠ .pass) :
    (cut s x y).holds a ↔ Signed s (x.eval a ≤ y.eval a) := by
  refine ⟨?_, cut_ok a s x y⟩
  revert kept; unfold cut
  split <;> cases s <;> simp [Signed, Bound.holds, Term.eval] <;> omega

/-- And where it is dropped something is lost. -/
theorem cut_needed : ∃ (a : Env) (x y : Term), (cut true x y).holds a ∧ ¬ Signed true (x.eval a ≤ y.eval a) :=
  ⟨⟨fun _ => 0, fun _ => true⟩, .lit 1, .lit 0, trivial, by simp [Signed, Term.eval]⟩

private theorem floor_free : ∀ C : List Int, ∃ v, ∀ c ∈ C, v ≤ c
  | [] => ⟨0, by simp⟩
  | c :: C => by
    obtain ⟨v, h⟩ := floor_free C
    refine ⟨min v c, fun d m => ?_⟩
    rcases List.mem_cons.mp m with rfl | m
    · exact Int.min_le_right _ _
    · exact Int.le_trans (Int.min_le_left _ _) (h d m)

/-- One number meets all floors and ceilings exactly when no floor is over a ceiling. -/
theorem one_number (L C : List Int) : (∃ v, (∀ l ∈ L, l ≤ v) ∧ ∀ c ∈ C, v ≤ c) ↔ ∀ l ∈ L, ∀ c ∈ C, l ≤ c := by
  refine ⟨fun ⟨v, a, b⟩ l m c n => Int.le_trans (a l m) (b c n), ?_⟩
  induction L with
  | nil => intro _; obtain ⟨v, h⟩ := floor_free C; exact ⟨v, by simp, h⟩
  | cons l L ih =>
    intro h
    obtain ⟨v, a, b⟩ := ih fun k m => h k (List.mem_cons_of_mem _ m)
    refine ⟨max v l, fun k m => ?_, fun c n => ?_⟩
    · rcases List.mem_cons.mp m with rfl | m
      · exact Int.le_max_right _ _
      · exact Int.le_trans (a k m) (Int.le_max_left _ _)
    · exact Int.max_le.mpr ⟨b c n, h l (List.mem_cons_self) c n⟩

/-- A list of bounds can be met exactly when no two of them clash: looking at pairs is enough. -/
theorem no_clash_iff (xs : List Bound) :
    (∃ a : Env, ∀ b ∈ xs, b.holds a) ↔ ∀ b ∈ xs, ∀ d ∈ xs, b.clash d = false := by
  refine ⟨fun ⟨a, h⟩ b m d n => b.compat a d (h b m) (h d n), fun h => ?_⟩
  have pick : ∀ k : Nat, ∃ v : Int, (∀ n, Bound.floor k n ∈ xs → n ≤ v) ∧ ∀ n, Bound.ceil k n ∈ xs → v ≤ n := by
    intro k
    have := (one_number (xs.filterMap fun b => match b with | .floor i n => if i = k then some n else none | _ => none)
      (xs.filterMap fun b => match b with | .ceil i n => if i = k then some n else none | _ => none)).mpr (by
        intro l hl c hc
        obtain ⟨b, mb, eb⟩ := List.mem_filterMap.mp hl
        obtain ⟨d, md, ed⟩ := List.mem_filterMap.mp hc
        have := h b mb d md
        cases b <;> cases d <;> simp_all [Bound.clash])
    obtain ⟨v, p, q⟩ := this
    exact ⟨v, fun n m => p n (List.mem_filterMap.mpr ⟨_, m, by simp⟩), fun n m => q n (List.mem_filterMap.mpr ⟨_, m, by simp⟩)⟩
  classical
  refine ⟨⟨fun k => Classical.choose (pick k), fun k => decide (Bound.yes k ∈ xs)⟩, fun b m => ?_⟩
  cases b with
  | yes k => simpa [Bound.holds] using m
  | no k =>
    simp only [Bound.holds, decide_eq_false_iff_not]
    intro y; have := h _ y _ m; simp [Bound.clash] at this
  | floor k n => exact (Classical.choose_spec (pick k)).1 n m
  | ceil k n => exact (Classical.choose_spec (pick k)).2 n m
  | pass => trivial

/-- So the test inside `check` is complete on the expanded form: it accepts exactly the forms nobody can meet. -/
theorem check_iff (g : Guard) : check g = true ↔ ¬ ∃ a, Realized a (g.compile.expand true) := by
  simp only [check, List.all_eq_true, List.any_eq_true]
  constructor
  · rintro h ⟨a, x, m, k⟩
    obtain ⟨b, hb, d, hd, e⟩ := h x m
    rw [b.compat a d (k b hb) (k d hd)] at e; cases e
  · intro h x m
    apply Classical.byContradiction; intro no
    apply h
    obtain ⟨a, k⟩ := (no_clash_iff x).mpr fun b hb d hd => by
      cases e : b.clash d with
      | false => rfl
      | true => exact absurd ⟨b, hb, d, hd, e⟩ no
    exact ⟨a, x, m, k⟩

/-- What the expansion drops is the only loss: twice a number is never one, and `check` does not say so. -/
theorem certificate_needed : ∃ g : Guard, (∀ a c, ¬ g.holds a c) ∧ check g = false :=
  ⟨.eq (.mul 2 (.var 0)) (.lit 1), fun a c h => by simp only [Guard.holds, Term.eval] at h; omega, by decide⟩

/-- Equal values do not show that the variables agree. -/
theorem locality_needed : ∃ (a b : Env) (t : Term), t.eval a = t.eval b ∧ ¬ Agree a b t.support :=
  ⟨⟨fun _ => 0, fun _ => true⟩, ⟨fun _ => 1, fun _ => true⟩, .mul 0 (.var 0), by simp [Term.eval], fun h => by
    have := (h 0 (by simp [Term.support])).1; cases this⟩

/-- Conditions that share a variable cannot be dropped, even when each side can be met. -/
theorem slice_needed : ∃ (c : Nat → Prop) (kept dropped : List Formula), (∃ b, ∀ f ∈ dropped, f.sat b c) ∧
    (∃ a, ∀ f ∈ kept, f.sat a c) ∧ ¬ ∃ a, ∀ f ∈ kept ++ dropped, f.sat a c :=
  ⟨fun _ => True, [.bit 0], [.neg (.bit 0)], ⟨⟨fun _ => 0, fun _ => false⟩, by simp [Formula.sat]⟩,
    ⟨⟨fun _ => 0, fun _ => true⟩, by simp [Formula.sat]⟩, by simp [Formula.sat]⟩

end Tight
