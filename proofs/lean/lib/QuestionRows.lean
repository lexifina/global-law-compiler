/-!
# What the recorded solver questions decide, in general

`proofs/z3/questions` holds many rows that put one fixed pair, one fixed list or one small circle to the solver.
Each theorem here states what the test of such a family means for EVERY pair, list or circle; a row is an instance
(`QuestionInstances` in `pipeline/general-lemma-or-test`). Encoded: numbers and names as they stand in the row.
Not encoded: where the numbers come from, or that a yes is a fault of a law.
-/
namespace QuestionRows

/-! ## Two numbers (`detect`, and the one-pair `single` rows) -/

def same (x y : Int) : Bool := decide (x = y)
/-- `x` names an existing item of a list of `y` items. -/
def bounded (x y : Int) : Bool := decide (1 ≤ x ∧ x ≤ y)
def future (x y : Int) : Bool := decide (y ≤ x)

theorem same_iff (x y : Int) : same x y = true ↔ x = y := by simp [same]
theorem unique_iff (x y : Int) : same x y = false ↔ x ≠ y := by simp [same]
/-- The number names an item exactly when some place of the list has it. -/
theorem bounded_iff (x : Int) (n : Nat) : bounded x n = true ↔ ∃ i, i < n ∧ x = (i : Int) + 1 := by
  simp only [bounded, decide_eq_true_eq]
  exact ⟨fun h => ⟨(x - 1).toNat, by omega, by omega⟩, fun ⟨i, h, e⟩ => by omega⟩
/-- Not before the day `y`: every day up to `x` that counts from `y` on includes `y` itself. -/
theorem future_iff (x y : Int) : future x y = true ↔ ∃ k : Nat, x = y + k := by
  simp only [future, decide_eq_true_eq]
  exact ⟨fun h => ⟨(x - y).toNat, by omega⟩, fun ⟨k, h⟩ => by omega⟩

/-! ## Lists of labels -/

variable {α : Type} [DecidableEq α]

def dup : List α → Bool
  | [] => false
  | a :: l => decide (a ∈ l) || dup l
/-- Some label stands at two different places. -/
theorem dup_iff : ∀ l : List α, dup l = true ↔ ∃ p q r : List α, ∃ a, l = p ++ a :: q ++ a :: r
  | [] => by simp [dup]
  | a :: l => by
    rw [dup, Bool.or_eq_true, decide_eq_true_eq, dup_iff l]
    constructor
    · rintro (h | ⟨p, q, r, b, e⟩)
      · obtain ⟨q, r, e⟩ := List.append_of_mem h
        exact ⟨[], q, r, a, by simp [e]⟩
      · exact ⟨a :: p, q, r, b, by simp [e]⟩
    · rintro ⟨p, q, r, b, e⟩
      cases p with
      | nil => simp at e; exact Or.inl (by simp [e.1, e.2])
      | cons x p => simp at e; exact Or.inr ⟨p, q, r, b, by simp [e.2]⟩

/-- A property of two neighbours holds somewhere in the list. -/
def next (p : α → α → Bool) : List α → Bool
  | a :: b :: l => p a b || next p (b :: l)
  | _ => false
omit [DecidableEq α] in
theorem next_iff (p : α → α → Bool) : ∀ l : List α, next p l = true ↔ ∃ s t a b, l = s ++ a :: b :: t ∧ p a b = true
  | [] => by simp [next]
  | [a] => by
    simp only [next, Bool.false_eq_true, false_iff]
    rintro ⟨s, t, x, y, e, -⟩
    have := congrArg List.length e; simp at this; omega
  | a :: b :: l => by
    rw [next, Bool.or_eq_true, next_iff p (b :: l)]
    constructor
    · rintro (h | ⟨s, t, x, y, e, h⟩)
      · exact ⟨[], l, a, b, rfl, h⟩
      · exact ⟨a :: s, t, x, y, by simp [e], h⟩
    · rintro ⟨s, t, x, y, e, h⟩
      cases s with
      | nil => simp at e; exact Or.inl (by rw [e.1, e.2.1]; exact h)
      | cons z s => simp at e; exact Or.inr ⟨s, t, x, y, by simpa using e.2, h⟩

/-- A word written twice in a row. -/
def repeated : List α → Bool := next (fun a b => decide (a = b))
theorem repeated_iff (l : List α) : repeated l = true ↔ ∃ s t a, l = s ++ a :: a :: t := by
  rw [repeated, next_iff]
  constructor
  · rintro ⟨s, t, a, b, e, h⟩; obtain rfl := of_decide_eq_true h; exact ⟨s, t, a, e⟩
  · rintro ⟨s, t, a, e⟩; exact ⟨s, t, a, a, e, by simp⟩
/-- A number left out between two neighbours. -/
def skips : List Int → Bool := next (fun a b => decide (a + 1 < b))
theorem skips_iff (l : List Int) : skips l = true ↔ ∃ s t a b z, l = s ++ a :: b :: t ∧ a < z ∧ z < b := by
  rw [skips, next_iff]
  constructor
  · rintro ⟨s, t, a, b, e, h⟩; have := of_decide_eq_true h; exact ⟨s, t, a, b, a + 1, e, by omega, by omega⟩
  · rintro ⟨s, t, a, b, z, e, h1, h2⟩; exact ⟨s, t, a, b, e, decide_eq_true (by omega)⟩

/-- `b` is `a` with one entry put in. -/
def omits : List α → List α → Bool
  | _, [] => false
  | a, x :: b => decide (a = b) || match a with
    | [] => false
    | y :: a => decide (y = x) && omits a b
theorem omits_iff : ∀ a b : List α, omits a b = true ↔ ∃ s x t, b = s ++ x :: t ∧ a = s ++ t
  | a, [] => by
    simp only [omits, Bool.false_eq_true, false_iff]
    rintro ⟨s, x, t, e, -⟩; cases s <;> simp at e
  | [], x :: b => by
    simp only [omits, Bool.or_false, decide_eq_true_eq]
    constructor
    · rintro rfl; exact ⟨[], x, [], rfl, rfl⟩
    · rintro ⟨s, y, t, e, h⟩; have h' := h.symm; rw [List.append_eq_nil_iff] at h'; simp [h'.1, h'.2] at e; exact e.2.symm
  | y :: a, x :: b => by
    simp only [omits, Bool.or_eq_true, Bool.and_eq_true, decide_eq_true_eq, omits_iff a b]
    constructor
    · rintro (rfl | ⟨rfl, s, z, t, e, h⟩)
      · exact ⟨[], x, y :: a, rfl, rfl⟩
      · exact ⟨y :: s, z, t, by simp [e], by simp [h]⟩
    · rintro ⟨s, z, t, e, h⟩
      cases s with
      | nil => simp at e h; exact Or.inl (by rw [e.2, h])
      | cons w s => simp at e h; exact Or.inr ⟨by rw [h.1, e.1], s, z, t, e.2, h.2⟩

def absent (a b : List α) : Bool := a.any fun x => decide (x ∉ b)
theorem absent_iff (a b : List α) : absent a b = true ↔ ∃ x, x ∈ a ∧ x ∉ b := by simp [absent]
/-- The two lists do not hold the same entries. -/
def differ (a b : List α) : Bool := absent a b || absent b a
theorem differ_iff (a b : List α) : differ a b = true ↔ ¬ ∀ x, x ∈ a ↔ x ∈ b := by
  rw [differ, Bool.or_eq_true, absent_iff, absent_iff]
  constructor
  · rintro (⟨x, h, k⟩ | ⟨x, h, k⟩) e
    · exact k ((e x).mp h)
    · exact k ((e x).mpr h)
  · intro h
    refine Classical.byContradiction fun n => h fun x => ⟨fun hx => ?_, fun hx => ?_⟩
    · exact Classical.byContradiction fun k => n (Or.inl ⟨x, hx, k⟩)
    · exact Classical.byContradiction fun k => n (Or.inr ⟨x, hx, k⟩)

/-! ## Brackets (`true` opens, `false` closes) -/

/-- Well nested. -/
inductive Nested : List Bool → Prop
  | nil : Nested []
  | wrap {l r} : Nested l → Nested r → Nested (true :: l ++ false :: r)

/-- `d` brackets are open; none may close too early and none may stay open. -/
def closes : Nat → List Bool → Bool
  | d, [] => d == 0
  | d, true :: l => closes (d + 1) l
  | 0, false :: _ => false
  | d + 1, false :: l => closes d l

theorem closes_append {l : List Bool} (h : Nested l) : ∀ (d : Nat) (r : List Bool), closes d (l ++ r) = closes d r := by
  induction h with
  | nil => intro d r; rfl
  | @wrap l r _ _ hl hr =>
    intro d s
    show closes (d + 1) ((l ++ false :: r) ++ s) = _
    rw [List.append_assoc, hl]
    exact hr d s

theorem split_open : ∀ (n : Nat) (l : List Bool), l.length ≤ n → ∀ d, closes (d + 1) l = true →
    ∃ p r, l = p ++ false :: r ∧ Nested p ∧ closes d r = true
  | 0, l, h, d, c => by
    have : l = [] := List.eq_nil_of_length_eq_zero (by omega)
    subst this; simp [closes] at c
  | n + 1, [], _, d, c => by simp [closes] at c
  | n + 1, false :: l, _, d, c => ⟨[], l, rfl, .nil, c⟩
  | n + 1, true :: l, h, d, c => by
    simp at h
    obtain ⟨p, r, e, np, cr⟩ := split_open n l h (d + 1) c
    have hr : r.length ≤ n := by rw [e] at h; simp at h; omega
    obtain ⟨q, s, e', nq, cs⟩ := split_open n r hr d cr
    exact ⟨true :: p ++ false :: q, s, by simp [e, e'], .wrap np nq, cs⟩

theorem nested_iff (l : List Bool) : closes 0 l = true ↔ Nested l := by
  constructor
  · suffices ∀ n (l : List Bool), l.length ≤ n → closes 0 l = true → Nested l from this _ l (Nat.le_refl _)
    intro n
    induction n with
    | zero => intro l h _; rw [List.eq_nil_of_length_eq_zero (Nat.le_zero.mp h)]; exact .nil
    | succ n ih =>
      intro l h c
      match l, h, c with
      | [], _, _ => exact .nil
      | true :: l, h, c =>
        simp at h
        obtain ⟨p, r, e, np, cr⟩ := split_open n l h 0 c
        subst e
        exact .wrap np (ih r (by simp at h; omega) cr)
  · intro h; have := closes_append h 0 []; simpa [closes] using this

/-! ## Rows with a lower and an upper end -/

abbrev Range := Int × Int
def has (r : Range) (v : Int) : Prop := r.1 ≤ v ∧ v ≤ r.2
instance (r : Range) (v : Int) : Decidable (has r v) := inferInstanceAs (Decidable (_ ∧ _))
def hits (rs : List Range) (v : Int) : Bool := rs.any fun r => decide (has r v)
theorem hits_iff (rs : List Range) (v : Int) : hits rs v = true ↔ ∃ r ∈ rs, has r v := by simp [hits]

/-- Some value from `lo` to `hi` lies in no row. Only `lo` and the values just past a row need a look. -/
def gap (lo hi : Int) (rs : List Range) : Bool :=
  (lo :: rs.map fun r => r.2 + 1).any fun v => decide (lo ≤ v ∧ v ≤ hi) && !hits rs v
theorem gap_iff (lo hi : Int) (rs : List Range) :
    gap lo hi rs = true ↔ ∃ v, lo ≤ v ∧ v ≤ hi ∧ ∀ r ∈ rs, ¬ has r v := by
  have key : ∀ v, hits rs v = false ↔ ∀ r ∈ rs, ¬ has r v := by
    intro v; rw [← Bool.not_eq_true, hits_iff]; simp
  constructor
  · intro h
    simp only [gap, List.any_eq_true, Bool.and_eq_true, decide_eq_true_eq, Bool.not_eq_true'] at h
    obtain ⟨v, -, ⟨h1, h2⟩, h3⟩ := h
    exact ⟨v, h1, h2, (key v).mp h3⟩
  · rintro ⟨v, h1, h2, h3⟩
    -- the least missing value does it: walk down from `v`
    suffices ∀ n : Nat, ∀ v, v - lo ≤ n → lo ≤ v → v ≤ hi → (∀ r ∈ rs, ¬ has r v) → gap lo hi rs = true from
      this (v - lo).toNat v (by omega) h1 h2 h3
    intro n
    induction n with
    | zero =>
      intro v hn h1 h2 h3
      have : v = lo := by omega
      subst this
      simp only [gap, List.any_eq_true]
      exact ⟨v, by simp, by simp [h2, (key v).mpr h3]⟩
    | succ n ih =>
      intro v hn h1 h2 h3
      by_cases e : v = lo
      · subst e; simp only [gap, List.any_eq_true]; exact ⟨v, by simp, by simp [h2, (key v).mpr h3]⟩
      by_cases c : hits rs (v - 1) = true
      · obtain ⟨r, hr, a, b⟩ := (hits_iff ..).mp c
        have e : r.2 + 1 = v := by
          have := h3 r hr; simp only [has, Classical.not_and_iff_not_or_not] at this; omega
        simp only [gap, List.any_eq_true]
        refine ⟨v, List.mem_cons_of_mem _ (List.mem_map.mpr ⟨r, hr, e⟩), by simp [h1, h2, (key v).mpr h3]⟩
      · exact ih (v - 1) (by omega) (by omega) (by omega) ((key _).mp (by simpa using c))

def meet (a b : Range) : Bool := decide (a.1 ≤ a.2 ∧ b.1 ≤ b.2 ∧ a.1 ≤ b.2 ∧ b.1 ≤ a.2)
theorem meet_iff (a b : Range) : meet a b = true ↔ ∃ v, has a v ∧ has b v := by
  simp only [meet, decide_eq_true_eq, has]
  constructor
  · intro h; by_cases c : a.1 ≤ b.1
    · exact ⟨b.1, by omega⟩
    · exact ⟨a.1, by omega⟩
  · rintro ⟨v, h⟩; omega
/-- Two rows of the table share a value. -/
def overlap : List Range → Bool
  | [] => false
  | a :: l => l.any (meet a) || overlap l
theorem overlap_iff : ∀ l : List Range, overlap l = true ↔ ∃ p q r a b v, l = p ++ a :: q ++ b :: r ∧ has a v ∧ has b v
  | [] => by simp [overlap]
  | a :: l => by
    rw [overlap, Bool.or_eq_true, List.any_eq_true, overlap_iff l]
    constructor
    · rintro (⟨b, hb, h⟩ | ⟨p, q, r, x, y, v, e, h⟩)
      · obtain ⟨q, r, e⟩ := List.append_of_mem hb
        obtain ⟨v, h⟩ := (meet_iff ..).mp h
        exact ⟨[], q, r, a, b, v, by simp [e], h⟩
      · exact ⟨a :: p, q, r, x, y, v, by simp [e], h⟩
    · rintro ⟨p, q, r, x, y, v, e, h⟩
      cases p with
      | nil => simp at e; exact Or.inl ⟨y, by simp [e.2], (meet_iff ..).mpr ⟨v, by rw [e.1]; exact h⟩⟩
      | cons z p => simp at e; exact Or.inr ⟨p, q, r, x, y, v, by simp [e.2], h⟩

/-- No value meets every row: some lower end is above some upper end (one row against itself included). -/
def clash (l : List Range) : Bool := l.any fun a => l.any fun b => decide (b.2 < a.1)
theorem clash_iff : ∀ l : List Range, clash l = true ↔ ¬ ∃ v, ∀ r ∈ l, has r v := by
  intro l
  constructor
  · intro h
    simp only [clash, List.any_eq_true, decide_eq_true_eq] at h
    obtain ⟨a, ha, b, hb, c⟩ := h
    rintro ⟨v, hv⟩
    have h1 := (hv a ha).1; have h2 := (hv b hb).2; omega
  · intro h
    refine Classical.byContradiction fun n => h ?_
    have n : ∀ a ∈ l, ∀ b ∈ l, a.1 ≤ b.2 := by
      intro a ha b hb
      refine Int.not_lt.mp fun c => n ?_
      simp only [clash, List.any_eq_true, decide_eq_true_eq]
      exact ⟨a, ha, b, hb, c⟩
    -- the highest lower end meets every row
    suffices ∀ m : List Range, m ≠ [] → ∃ a ∈ m, ∀ b ∈ m, b.1 ≤ a.1 by
      cases l with
      | nil => exact ⟨0, by simp⟩
      | cons x l =>
        obtain ⟨a, ha, top⟩ := this (x :: l) (by simp)
        exact ⟨a.1, fun r hr => ⟨top r hr, n a ha r hr⟩⟩
    intro m
    induction m with
    | nil => intro h; exact absurd rfl h
    | cons x m ih =>
      intro _
      cases m with
      | nil => exact ⟨x, by simp, by simp⟩
      | cons y m =>
        obtain ⟨a, ha, top⟩ := ih (by simp)
        by_cases c : a.1 ≤ x.1
        · refine ⟨x, by simp, fun b hb => ?_⟩
          rcases List.mem_cons.mp hb with rfl | hb
          · exact Int.le_refl _
          · exact Int.le_trans (top b hb) c
        · refine ⟨a, List.mem_cons_of_mem _ ha, fun b hb => ?_⟩
          rcases List.mem_cons.mp hb with rfl | hb
          · omega
          · exact top b hb

/-- Reasons with a strength and a side: the strongest reasons point both ways. -/
def tie (c : List (Int × Int)) : Bool :=
  c.any fun a => c.any fun b => decide (a.1 = b.1 ∧ a.2 ≠ b.2) && c.all fun r => decide (r.1 ≤ a.1)
theorem tie_iff (c : List (Int × Int)) : tie c = true ↔ ∃ n x y, x ≠ y ∧ (n, x) ∈ c ∧ (n, y) ∈ c ∧ ∀ r ∈ c, r.1 ≤ n := by
  simp only [tie, List.any_eq_true, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true]
  constructor
  · rintro ⟨⟨n, x⟩, ha, ⟨k, y⟩, hb, ⟨e, d⟩, top⟩
    simp only at e d; subst e; exact ⟨n, x, y, d, ha, hb, top⟩
  · rintro ⟨n, x, y, d, ha, hb, top⟩; exact ⟨(n, x), ha, (n, y), hb, ⟨rfl, d⟩, top⟩

/-! ## Circles of any length

A step answers yes, or no, for an outside reason; otherwise it passes the answer on, or turns it round. The circle
hands its result back to its start: an answer fits when it reproduces itself. -/

inductive Step | yes | no | copy | turn
  deriving DecidableEq
def Step.go : Step → Bool → Bool
  | .yes, _ => true
  | .no, _ => false
  | .copy, v => v
  | .turn, v => !v
def run (c : List Step) (v : Bool) : Bool := c.foldl (fun v s => s.go v) v
def Settled (c : List Step) : Prop := ∃ v, run c v = v ∧ ∀ w, run c w = w → w = v
/-- Some step has an outside reason. -/
def anchored (c : List Step) : Bool := c.any fun s => decide (s = .yes ∨ s = .no)

theorem run_cons (s : Step) (c : List Step) (v : Bool) : run (s :: c) v = run c (s.go v) := rfl
theorem run_anchored : ∀ c : List Step, anchored c = true → run c false = run c true
  | [], h => by simp [anchored] at h
  | s :: c, h => by
    rw [run_cons, run_cons]
    cases s with
    | yes => rfl
    | no => rfl
    | copy => exact run_anchored c (by simpa [anchored] using h)
    | turn => exact (run_anchored c (by simpa [anchored] using h)).symm
theorem run_free : ∀ c : List Step, anchored c = false → ∀ v, run c v = (v ^^ decide (c.count .turn % 2 = 1))
  | [], _, v => by simp [run]
  | s :: c, h, v => by
    have hc : anchored c = false := by simp only [anchored, List.any_cons, Bool.or_eq_false_iff] at h; exact h.2
    rw [run_cons, run_free c hc]
    cases s with
    | yes => simp [anchored] at h
    | no => simp [anchored] at h
    | copy => simp [Step.go]
    | turn =>
      simp only [Step.go, List.count_cons, beq_self_eq_true, ite_true]
      rcases Nat.mod_two_eq_zero_or_one (c.count .turn) with e | e
      · have e' : (c.count .turn + 1) % 2 = 1 := by omega
        cases v <;> simp [e, e']
      · have e' : (c.count .turn + 1) % 2 = 0 := by omega
        cases v <;> simp [e, e']

/-- A circle of any length settles exactly when some step has an outside reason. -/
theorem settled_iff (c : List Step) : Settled c ↔ anchored c = true := by
  constructor
  · rintro ⟨v, hv, only⟩
    refine Classical.byContradiction fun n => ?_
    have f := run_free c (by simpa using n)
    by_cases t : c.count .turn % 2 = 1
    · rw [f] at hv; cases v <;> simp [t] at hv
    · have := only (!v) (by rw [f]; simp [t])
      cases v <;> simp at this
  · intro h
    have e := run_anchored c h
    refine ⟨run c true, ?_, fun w hw => ?_⟩
    · cases hr : run c true with
      | true => exact hr
      | false => rw [e, hr]
    · cases w with
      | true => exact hw.symm
      | false => rw [← e]; exact hw.symm
/-- Without one, both answers fit when the answer is turned round an even number of times, and none when odd. -/
theorem free_both_iff (c : List Step) (h : anchored c = false) : (∀ v, run c v = v) ↔ c.count .turn % 2 = 0 := by
  constructor
  · intro k; have := k true; rw [run_free c h] at this
    rcases Nat.mod_two_eq_zero_or_one (c.count .turn) with e | e
    · exact e
    · simp [e] at this
  · intro e v; rw [run_free c h]; simp [e]
theorem free_none_iff (c : List Step) (h : anchored c = false) : (∀ v, run c v ≠ v) ↔ c.count .turn % 2 = 1 := by
  constructor
  · intro k; have := k true; rw [run_free c h] at this
    rcases Nat.mod_two_eq_zero_or_one (c.count .turn) with e | e
    · simp [e] at this
    · exact e
  · intro e v; rw [run_free c h]; cases v <;> simp [e]

/-! ## Links (`many:reach`, `single:reach`) -/

inductive Reaches (e : List (Nat × Nat)) (a : Nat) : Nat → Prop
  | refl : Reaches e a a
  | step {b c} : Reaches e a b → (b, c) ∈ e → Reaches e a c
/-- A written path that uses only given links. -/
def path (e : List (Nat × Nat)) : Nat → List Nat → Nat → Bool
  | a, [], b => decide (a = b)
  | a, c :: l, b => decide ((a, c) ∈ e) && path e c l b
theorem path_sound (e : List (Nat × Nat)) (a : Nat) : ∀ (l : List Nat) (x b : Nat), Reaches e a x → path e x l b = true → Reaches e a b
  | [], x, b, h, p => by simp [path] at p; exact p ▸ h
  | c :: l, x, b, h, p => by
    simp only [path, Bool.and_eq_true, decide_eq_true_eq] at p
    exact path_sound e a l c b (h.step p.1) p.2
/-- A set that holds the start, not the goal, and that no link leaves. -/
def closed (e : List (Nat × Nat)) (a b : Nat) (s : List Nat) : Bool :=
  decide (a ∈ s) && decide (b ∉ s) && e.all fun k => decide (k.1 ∈ s → k.2 ∈ s)
theorem closed_sound (e : List (Nat × Nat)) (a b : Nat) (s : List Nat) (h : closed e a b s = true) : ¬ Reaches e a b := by
  simp only [closed, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true] at h
  obtain ⟨⟨ha, hb⟩, hc⟩ := h
  intro r
  refine hb ?_
  clear hb
  induction r with
  | refl => exact ha
  | step _ k ih => exact hc _ k ih
theorem path_snoc (e : List (Nat × Nat)) {x c : Nat} (k : (x, c) ∈ e) : ∀ (l : List Nat) (a : Nat),
    path e a l x = true → path e a (l ++ [c]) c = true
  | [], a, h => by simp only [path, decide_eq_true_eq] at h; subst h; simp [path, k]
  | y :: l, a, h => by
    simp only [path, Bool.and_eq_true, List.cons_append] at h ⊢
    exact ⟨h.1, path_snoc e k l y h.2⟩
/-- Every reachable goal has such a path. -/
theorem path_iff (e : List (Nat × Nat)) (a b : Nat) : Reaches e a b ↔ ∃ l, path e a l b = true := by
  constructor
  · intro r
    induction r with
    | refl => exact ⟨[], by simp [path]⟩
    | step _ k ih => obtain ⟨l, h⟩ := ih; exact ⟨_, path_snoc e k l a h⟩
  · rintro ⟨l, h⟩; exact path_sound e a l a b .refl h

/-- One place more than there are items to fill it: impossible for every size (`bench:inject`, `bench:blocks`). -/
theorem too_many (k : Nat) (f : Nat → Nat) (into : ∀ i, i < k + 1 → f i < k) : ∃ i j, i < j ∧ j < k + 1 ∧ f i = f j := by
  refine Classical.byContradiction fun n => ?_
  have inj : ∀ i j, i < j → j < k + 1 → f i ≠ f j := fun i j a b c => n ⟨i, j, a, b, c⟩
  have : ((List.range (k + 1)).map f).Nodup := by
    rw [List.nodup_iff_pairwise_ne, List.pairwise_map]
    exact List.pairwise_lt_range.imp_of_mem fun {a b} _ hb hab => inj a b hab (List.mem_range.mp hb)
  have sub : (List.range (k + 1)).map f ⊆ List.range k := by
    intro x hx; obtain ⟨i, hi, rfl⟩ := List.mem_map.mp hx
    exact List.mem_range.mpr (into i (List.mem_range.mp hi))
  have := this.length_le_of_subset sub
  simp only [List.length_map, List.length_range] at this
  omega
end QuestionRows
