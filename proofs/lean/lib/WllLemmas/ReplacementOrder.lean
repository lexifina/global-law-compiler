/-!
# Refusing a seat on a council with reserved seats, for any size

German works council elected by single votes (Election Regulation sections 22 and 23(2)): the first `q` seats that the
minority must have go to its members with the most votes, the other seats to whoever has the most votes. Who refuses is
followed by the next person not elected; if the refuser is of the minority and its reserved seats would otherwise be
lost, by the next person of the minority, if one is left.

`slate_refuse`: the council after a refusal is the one a fresh allocation without the refuser gives, for any number of
candidates, seats and reserved seats. `order_irrelevant`: so the order of two refusals never changes who serves, and
`reserved_kept`: the reserved seats are never lost while the minority has candidates left.

Encoded: `l` the candidates in the order of their votes, all different and with at least one vote; `f` true for the minority; `m` seats, `q ≤ m`
of them reserved. Assumed: ties are already broken by lot. Core Lean only.
-/
namespace ReplacementOrder

variable {α : Type} [DecidableEq α] (f : α → Bool)

/-- Section 22 as written: reserved seats first, then the others by votes. -/
def reserved (q : Nat) (l : List α) : List α := (l.filter f).take q
def council (q m : Nat) (l : List α) : List α :=
  reserved f q l ++ (l.filter fun x => decide (x ∉ reserved f q l)).take (m - (reserved f q l).length)

/-- Who comes next: the first in `l` not in `s` who satisfies `p`. -/
def pick (p : α → Bool) (s l : List α) : Option α := l.find? fun y => decide (y ∉ s) && p y
/-- Section 23(2): `x` leaves the council `s`; `l` are all candidates. -/
def refuse (q : Nat) (l s : List α) (x : α) : List α :=
  let keep := s.erase x
  let left := l.erase x
  let need := f x && decide (keep.countP f < q) && left.any fun y => decide (y ∉ keep) && f y
  keep ++ (pick (fun y => !need || f y) keep left).toList

/-- The same council, one candidate at a time: `q` reserved seats and `m` seats are still open. -/
def slate : Nat → Nat → List α → List α
  | _, _, [] => []
  | q, m, x :: l =>
    if f x then if m = 0 then slate q m l else x :: slate (q - 1) (m - 1) l
    else if min q (l.countP f) < m then x :: slate q (m - 1) l else slate q m l

omit [DecidableEq α] in
theorem slate_sublist : ∀ (l : List α) (q m : Nat), (slate f q m l).Sublist l
  | [], _, _ => by simp [slate]
  | x :: l, q, m => by
    rw [slate]; split
    · split
      · exact (slate_sublist l _ _).cons x
      · exact (slate_sublist l _ _).cons_cons x
    · split
      · exact (slate_sublist l _ _).cons_cons x
      · exact (slate_sublist l _ _).cons x

omit [DecidableEq α] in
theorem slate_length : ∀ (l : List α) (q m : Nat), (slate f q m l).length ≤ m
  | [], _, _ => by simp [slate]
  | x :: l, q, m => by
    rw [slate]; split
    · split
      · exact slate_length l _ _
      · have := slate_length l (q - 1) (m - 1); simp only [List.length_cons]; omega
    · split
      · have := slate_length l q (m - 1); simp only [List.length_cons]; omega
      · exact slate_length l _ _

omit [DecidableEq α] in
theorem slate_zero (q : Nat) (l : List α) : slate f q 0 l = [] :=
  List.eq_nil_of_length_eq_zero (Nat.le_zero.mp (slate_length f l q 0))

omit [DecidableEq α] in
/-- With no more seats than the reserved ones that can be filled, only the first of the minority sit. -/
theorem slate_tight : ∀ (l : List α) (q m : Nat), m ≤ min q (l.countP f) → slate f q m l = (l.filter f).take m
  | [], _, _, _ => by simp [slate]
  | x :: l, q, m, h => by
    rw [slate]
    by_cases hx : f x = true
    · simp only [hx, ite_true, List.countP_cons_of_pos] at h ⊢
      by_cases h0 : m = 0
      · subst h0; simp [slate_zero]
      · obtain ⟨k, rfl⟩ := Nat.exists_eq_succ_of_ne_zero h0
        simp only [Nat.succ_ne_zero, ite_false, List.filter_cons_of_pos hx, List.take_succ_cons, Nat.succ_sub_one]
        rw [slate_tight l (q - 1) k (by omega)]
    · have hx' : f x = false := by simpa using hx
      rw [List.countP_cons_of_neg (by simp [hx'])] at h
      simp only [hx', Bool.false_eq_true, ite_false, ite_eq_right (show ¬ min q (l.countP f) < m by omega)]
      rw [slate_tight l q m h, List.filter_cons_of_neg (by simp [hx'])]

omit [DecidableEq α] in
/-- More reserved seats than there are people to take them make no difference. -/
theorem slate_congr : ∀ (l : List α) (q q' m : Nat), l.countP f ≤ q → l.countP f ≤ q' → slate f q m l = slate f q' m l
  | [], _, _, _, _, _ => by simp [slate]
  | x :: l, q, q', m, h, h' => by
    rw [slate, slate]
    by_cases hx : f x = true
    · rw [List.countP_cons_of_pos hx] at h h'
      simp only [hx, ite_true]
      split
      · next h0 => subst h0; simp [slate_zero]
      · rw [slate_congr l (q - 1) (q' - 1) (m - 1) (by omega) (by omega)]
    · have hx' : f x = false := by simpa using hx
      rw [List.countP_cons_of_neg (by simp [hx'])] at h h'
      simp only [hx', Bool.false_eq_true, ite_false, Nat.min_eq_right h, Nat.min_eq_right h']
      rw [slate_congr l q q' m h h', slate_congr l q q' (m - 1) h h']

/-- `t` is `s` and the first person of `l` outside `s` who satisfies `p`. -/
def Adds (p : α → Bool) (l s t : List α) : Prop := ∀ y, y ∈ t ↔ y ∈ s ∨ pick p s l = some y

theorem pick_head {p : α → Bool} {s l : List α} {x : α} (h : x ∉ s) (hp : p x = true) : pick p s (x :: l) = some x := by
  simp [pick, h, hp]
theorem pick_skip {p : α → Bool} {s l : List α} {x : α} (h : x ∈ s ∨ p x = false) : pick p s (x :: l) = pick p s l := by
  rcases h with h | h <;> simp [pick, h]
theorem pick_cons {p : α → Bool} {s l : List α} {x : α} (h : x ∉ l) : pick p (x :: s) l = pick p s l := by
  induction l with
  | nil => rfl
  | cons z l ih =>
    simp only [List.mem_cons, not_or] at h
    have hz : z ≠ x := fun e => h.1 e.symm
    have ih := ih h.2
    simp only [pick, List.find?_cons, List.mem_cons, hz, false_or] at ih ⊢
    rw [ih]
theorem pick_congr {p p' : α → Bool} {s l : List α} (h : ∀ y ∈ l, y ∉ s → p y = p' y) : pick p s l = pick p' s l := by
  induction l with
  | nil => rfl
  | cons z l ih =>
    simp only [pick, List.find?_cons] at ih ⊢
    rw [ih fun y hy => h y (List.mem_cons_of_mem _ hy)]
    by_cases hz : z ∈ s
    · simp [hz]
    · simp [hz, h z (by simp) hz]
theorem adds_cons {p : α → Bool} {l s t : List α} {x : α} (hx : x ∉ l) (h : Adds p l s t) : Adds p (x :: l) (x :: s) (x :: t) := by
  intro y
  rw [pick_skip (Or.inl (by simp)), pick_cons hx, List.mem_cons, List.mem_cons, h y, or_assoc]
theorem adds_skip {p : α → Bool} {l s t : List α} {x : α} (hx : x ∈ s ∨ p x = false) (h : Adds p l s t) : Adds p (x :: l) s t := by
  intro y; rw [pick_skip hx, h y]
theorem adds_head {p : α → Bool} {l s : List α} {x : α} (hs : x ∉ s) (hp : p x = true) : Adds p (x :: l) s (x :: s) := by
  intro y; rw [pick_head hs hp, List.mem_cons]
  constructor
  · rintro (rfl | h) <;> simp_all
  · rintro (h | h)
    · exact Or.inr h
    · exact Or.inl (Option.some.inj h).symm

def anyone : α → Bool := fun _ => true
omit [DecidableEq α] in
theorem notin {l : List α} {x : α} {q m : Nat} (h : x ∉ l) : x ∉ slate f q m l := fun k => h ((slate_sublist f l q m).subset k)

/-- One more open seat goes to the next person, whoever that is. -/
theorem open_seat : ∀ (l : List α) (q m : Nat), l.Nodup → min q (l.countP f) ≤ m →
    Adds anyone l (slate f q m l) (slate f q (m + 1) l)
  | [], _, _, _, _ => by intro y; simp [slate, pick]
  | x :: l, q, m, nd, h => by
    rw [List.nodup_cons] at nd
    by_cases hx : f x = true
    · rw [List.countP_cons_of_pos hx] at h
      by_cases h0 : m = 0
      · subst h0; rw [slate_zero, slate, ite_eq_left hx, ite_eq_right (by omega), Nat.zero_add, Nat.sub_self, slate_zero]
        exact adds_head (by simp) rfl
      · obtain ⟨k, rfl⟩ := Nat.exists_eq_succ_of_ne_zero h0
        rw [slate, ite_eq_left hx, ite_eq_right (by omega), slate, ite_eq_left hx, ite_eq_right (by omega)]
        exact adds_cons nd.1 (open_seat l (q - 1) k nd.2 (by omega))
    · rw [List.countP_cons_of_neg hx] at h
      by_cases c : min q (l.countP f) < m
      · obtain ⟨k, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show m ≠ 0 by omega)
        rw [slate, ite_eq_right hx, ite_eq_left c, slate, ite_eq_right hx, ite_eq_left (by omega)]
        exact adds_cons nd.1 (open_seat l q k nd.2 (by omega))
      · rw [slate, ite_eq_right hx, ite_eq_right c, slate, ite_eq_right hx, ite_eq_left (by omega), Nat.add_sub_cancel]
        exact adds_head (notin f nd.1) rfl

/-- One more seat that is reserved as well: the next of the minority if the reserved seats are not yet full and one is
left, otherwise the next person. -/
def urgent (q : Nat) (s l : List α) : Bool := decide (s.countP f < q) && l.any fun y => decide (y ∉ s) && f y

theorem any_cons_notin {l s : List α} {x : α} (h : x ∉ l) :
    (l.any fun y => decide (y ∉ x :: s) && f y) = l.any fun y => decide (y ∉ s) && f y := by
  induction l with
  | nil => rfl
  | cons z l ih =>
    simp only [List.mem_cons, not_or] at h
    have hz : z ≠ x := fun e => h.1 e.symm
    simp only [List.any_cons, List.mem_cons, hz, false_or] at ih ⊢
    rw [ih h.2]

theorem adds_congr {p p' : α → Bool} {l s t : List α} (h : ∀ y ∈ l, y ∉ s → p y = p' y) : Adds p l s t ↔ Adds p' l s t := by
  simp only [Adds, pick_congr h]

theorem reserved_seat : ∀ (l : List α) (q m : Nat), l.Nodup → min q (l.countP f) ≤ m →
    Adds (fun y => !urgent f (q + 1) (slate f q m l) l || f y) l (slate f q m l) (slate f (q + 1) (m + 1) l)
  | [], _, _, _, _ => by intro y; simp [slate, pick]
  | x :: l, q, m, nd, h => by
    rw [List.nodup_cons] at nd
    by_cases hx : f x = true
    · rw [List.countP_cons_of_pos hx] at h
      by_cases h0 : m = 0
      · subst h0; rw [slate_zero, slate, ite_eq_left hx, ite_eq_right (by omega), Nat.zero_add, Nat.sub_self, slate_zero]
        exact adds_head (by simp) (by simp [hx])
      · obtain ⟨k, rfl⟩ := Nat.exists_eq_succ_of_ne_zero h0
        rw [show slate f q (k + 1) (x :: l) = x :: slate f (q - 1) k l by rw [slate, ite_eq_left hx, ite_eq_right (by omega)]; rfl,
          show slate f (q + 1) (k + 1 + 1) (x :: l) = x :: slate f q (k + 1) l by rw [slate, ite_eq_left hx, ite_eq_right (by omega)]; rfl]
        refine adds_cons nd.1 ?_
        have u : urgent f (q + 1) (x :: slate f (q - 1) k l) (x :: l) = (decide ((slate f (q - 1) k l).countP f < q) &&
            l.any fun y => decide (y ∉ slate f (q - 1) k l) && f y) := by
          have := any_cons_notin f (s := slate f (q - 1) k l) nd.1
          simp only [urgent, List.countP_cons_of_pos hx, List.any_cons, List.mem_cons, true_or, not_true_eq_false, decide_false,
            Bool.false_and, Bool.false_or, Nat.add_lt_add_iff_right] at this ⊢
          rw [this]
        rw [u]
        cases q with
        | zero =>
          refine (adds_congr (p' := anyone) (by intro y _ _; simp [anyone])).mpr ?_
          exact open_seat f l 0 k nd.2 (by omega)
        | succ q => exact reserved_seat l q k nd.2 (by omega)
    · have hx' : f x = false := by simpa using hx
      rw [List.countP_cons_of_neg hx] at h
      by_cases c : min q (l.countP f) < m
      · obtain ⟨k, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show m ≠ 0 by omega)
        rw [show slate f q (k + 1) (x :: l) = x :: slate f q k l by rw [slate, ite_eq_right hx, ite_eq_left c]; rfl,
          show slate f (q + 1) (k + 1 + 1) (x :: l) = x :: slate f (q + 1) (k + 1) l by
            rw [slate, ite_eq_right hx, ite_eq_left (by omega)]; rfl]
        refine adds_cons nd.1 ?_
        have u : urgent f (q + 1) (x :: slate f q k l) (x :: l) = urgent f (q + 1) (slate f q k l) l := by
          have := any_cons_notin f (s := slate f q k l) nd.1
          simp only [urgent, List.countP_cons_of_neg hx, List.any_cons, List.mem_cons, true_or, not_true_eq_false, decide_false,
            Bool.false_and, Bool.false_or] at this ⊢
          rw [this]
        rw [u]; exact reserved_seat l q k nd.2 (by omega)
      · have e : m = min q (l.countP f) := by omega
        have old : slate f q m (x :: l) = slate f q m l := by rw [slate, ite_eq_right hx, ite_eq_right c]
        have tight := slate_tight f l q m (by omega)
        have cnt : (slate f q m l).countP f = m := by
          rw [tight, List.countP_eq_length_filter, List.filter_eq_self.mpr (fun a ha => (List.mem_filter.mp (List.mem_of_mem_take ha)).2),
            List.length_take, ← List.countP_eq_length_filter]; omega
        rw [old]
        have u : urgent f (q + 1) (slate f q m l) (x :: l) = urgent f (q + 1) (slate f q m l) l := by
          simp [urgent, List.any_cons, hx']
        rw [u]
        by_cases d : l.countP f ≤ q
        · -- every member of the minority sits already: the next person is `x`
          have all : slate f q m l = l.filter f := by
            rw [tight, List.take_of_length_le (by rw [← List.countP_eq_length_filter]; omega)]
          have none : urgent f (q + 1) (slate f q m l) l = false := by
            simp only [urgent, Bool.and_eq_false_iff, List.any_eq_false]
            refine Or.inr fun y hy => ?_
            rw [all]; simp only [List.mem_filter, hy, true_and]; cases f y <;> simp
          rw [none, slate, ite_eq_right hx, ite_eq_left (by omega), Nat.add_sub_cancel, slate_congr f l (q + 1) q m (by omega) d]
          exact adds_head (notin f nd.1) (by simp)
        · have some : urgent f (q + 1) (slate f q m l) l = true := by
            simp only [urgent, Bool.and_eq_true, decide_eq_true_eq, List.any_eq_true]
            refine ⟨by omega, ?_⟩
            refine Classical.byContradiction fun n => ?_
            have sub : l.filter f ⊆ slate f q m l := by
              intro y hy; obtain ⟨hy, fy⟩ := List.mem_filter.mp hy
              exact Classical.byContradiction fun k => n ⟨y, hy, k, fy⟩
            have := (nd.2.sublist List.filter_sublist).length_le_of_subset sub
            have := slate_length f l q m
            rw [← List.countP_eq_length_filter] at *; omega
          have ih := reserved_seat l q m nd.2 (by omega)
          rw [slate, ite_eq_right hx, ite_eq_right (by omega)]
          rw [some] at ih ⊢
          exact adds_skip (Or.inr (by simp [hx'])) ih

/-- The rule about a refusal, on the council written one candidate at a time. -/
theorem step_slate : ∀ (l : List α) (q m : Nat) (x : α), l.Nodup → min q (l.countP f) ≤ m → x ∈ slate f q m l →
    Adds (fun y => !(f x && urgent f q ((slate f q m l).erase x) (l.erase x)) || f y) (l.erase x) ((slate f q m l).erase x) (slate f q m (l.erase x))
  | [], _, _, _, _, _, hx => by simp [slate] at hx
  | z :: l, q, m, x, nd, h, hx => by
    have nd' := List.nodup_cons.mp nd
    by_cases zx : z = x
    · subst zx
      rw [List.erase_cons_head]
      by_cases hz : f z = true
      · rw [List.countP_cons_of_pos hz] at h
        have h0 : m ≠ 0 := by rintro rfl; rw [slate_zero] at hx; simp at hx
        obtain ⟨k, rfl⟩ := Nat.exists_eq_succ_of_ne_zero h0
        rw [show slate f q (k + 1) (z :: l) = z :: slate f (q - 1) k l by rw [slate, ite_eq_left hz, ite_eq_right (by omega)]; rfl, List.erase_cons_head]
        cases q with
        | zero =>
          refine (adds_congr (p' := anyone) (by intro y _ _; simp [anyone, urgent])).mpr ?_
          exact open_seat f l 0 k nd'.2 (by omega)
        | succ q => rw [hz, Bool.true_and]; exact reserved_seat f l q k nd'.2 (by omega)
      · have hz' : f z = false := by simpa using hz
        rw [List.countP_cons_of_neg hz] at h
        have c : min q (l.countP f) < m := by
          refine Classical.byContradiction fun c => ?_
          rw [slate, ite_eq_right hz, ite_eq_right c] at hx; exact notin f nd'.1 hx
        obtain ⟨k, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show m ≠ 0 by omega)
        rw [show slate f q (k + 1) (z :: l) = z :: slate f q k l by rw [slate, ite_eq_right hz, ite_eq_left c]; rfl, List.erase_cons_head]
        refine (adds_congr (p' := anyone) (by intro y _ _; simp [anyone, hz'])).mpr ?_
        exact open_seat f l q k nd'.2 (by omega)
    · have ez : (z :: l).erase x = z :: l.erase x := by rw [List.erase_cons_tail]; simpa using zx
      have znot : z ∉ l.erase x := fun k => nd'.1 (List.mem_of_mem_erase k)
      rw [ez]
      -- what `urgent` says once `z` sits as well
      have shift : ∀ (r : Nat) (s : List α), f z = true → urgent f (r + 1) (z :: s) (z :: l.erase x) = urgent f r s (l.erase x) := by
        intro r s hz
        have := any_cons_notin f (s := s) znot
        simp only [urgent, List.countP_cons_of_pos hz, List.any_cons, List.mem_cons, true_or, not_true_eq_false, decide_false,
          Bool.false_and, Bool.false_or, Nat.add_lt_add_iff_right] at this ⊢
        rw [this]
      have shift' : ∀ (r : Nat) (s : List α), ¬ f z = true → urgent f r (z :: s) (z :: l.erase x) = urgent f r s (l.erase x) := by
        intro r s hz
        have := any_cons_notin f (s := s) znot
        simp only [urgent, List.countP_cons_of_neg hz, List.any_cons, List.mem_cons, true_or, not_true_eq_false, decide_false,
          Bool.false_and, Bool.false_or] at this ⊢
        rw [this]
      by_cases hz : f z = true
      · rw [List.countP_cons_of_pos hz] at h
        have h0 : m ≠ 0 := by rintro rfl; rw [slate_zero] at hx; simp at hx
        obtain ⟨k, rfl⟩ := Nat.exists_eq_succ_of_ne_zero h0
        have old : ∀ t, slate f q (k + 1) (z :: t) = z :: slate f (q - 1) k t := by
          intro t; rw [slate, ite_eq_left hz, ite_eq_right (by omega)]; rfl
        rw [old] at hx
        have hx := (List.mem_cons.mp hx).resolve_left (Ne.symm zx)
        rw [old, old, List.erase_cons_tail (by simpa using zx)]
        refine adds_cons znot ?_
        have ih := step_slate l (q - 1) k x nd'.2 (by omega) hx
        cases q with
        | zero => simpa [urgent] using ih
        | succ q => rw [shift _ _ hz]; exact ih
      · have hz' : f z = false := by simpa using hz
        rw [List.countP_cons_of_neg hz] at h
        have cle : (l.erase x).countP f ≤ l.countP f := List.erase_sublist.countP_le
        by_cases c : min q (l.countP f) < m
        · obtain ⟨k, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show m ≠ 0 by omega)
          rw [show slate f q (k + 1) (z :: l) = z :: slate f q k l by rw [slate, ite_eq_right hz, ite_eq_left c]; rfl] at hx ⊢
          have hx := (List.mem_cons.mp hx).resolve_left (Ne.symm zx)
          rw [show slate f q (k + 1) (z :: l.erase x) = z :: slate f q k (l.erase x) by rw [slate, ite_eq_right hz, ite_eq_left (by omega)]; rfl,
            List.erase_cons_tail (by simpa using zx), shift' _ _ hz]
          exact adds_cons znot (step_slate l q k x nd'.2 (by omega) hx)
        · have e : m = min q (l.countP f) := by omega
          rw [show slate f q m (z :: l) = slate f q m l by rw [slate, ite_eq_right hz, ite_eq_right c]] at hx ⊢
          have tight := slate_tight f l q m (by omega)
          have fx : f x = true := by rw [tight] at hx; exact (List.mem_filter.mp (List.mem_of_mem_take hx)).2
          have xl : x ∈ l := (slate_sublist f l q m).subset hx
          have cnt : (l.erase x).countP f = l.countP f - 1 := by
            have := (List.perm_cons_erase xl).countP_eq f; rw [List.countP_cons_of_pos fx] at this; omega
          have q0 : 0 < q := by
            refine Nat.pos_of_ne_zero fun q0 => ?_
            have : m = 0 := by rw [e, q0, Nat.zero_min]
            rw [this, slate_zero] at hx; simp at hx
          have pos : 0 < l.countP f := List.countP_pos_iff.mpr ⟨x, xl, fx⟩
          have u : urgent f q ((slate f q m l).erase x) (z :: l.erase x) = urgent f q ((slate f q m l).erase x) (l.erase x) := by
            simp [urgent, List.any_cons, hz']
          have zs : z ∉ (slate f q m l).erase x := fun k => notin f nd'.1 (List.mem_of_mem_erase k)
          rw [u, fx, Bool.true_and]
          by_cases d : l.countP f ≤ q
          · have all : slate f q m l = l.filter f := by
              rw [tight, List.take_of_length_le (by rw [← List.countP_eq_length_filter]; omega)]
            have eq' : (l.filter f).erase x = (l.erase x).filter f := by rw [List.erase_filter]
            have none : urgent f q ((slate f q m l).erase x) (l.erase x) = false := by
              simp only [urgent, Bool.and_eq_false_iff, List.any_eq_false]
              refine Or.inr fun y hy => ?_
              rw [all, eq']; simp only [List.mem_filter, hy, true_and]; cases f y <;> simp
            have new : slate f q m (z :: l.erase x) = z :: (slate f q m l).erase x := by
              rw [slate, ite_eq_right hz, ite_eq_left (by omega), slate_tight f _ q (m - 1) (by omega), all, eq',
                List.take_of_length_le (by rw [← List.countP_eq_length_filter]; omega)]
            rw [none, new]
            exact adds_head zs (by simp)
          · have some : urgent f q ((slate f q m l).erase x) (l.erase x) = true := by
              have len : ((slate f q m l).erase x).length = (slate f q m l).length - 1 := List.length_erase_of_mem hx
              have le := slate_length f l q m
              have cl : ((slate f q m l).erase x).countP f ≤ ((slate f q m l).erase x).length := List.countP_le_length
              simp only [urgent, Bool.and_eq_true, decide_eq_true_eq, List.any_eq_true]
              refine ⟨by omega, ?_⟩
              refine Classical.byContradiction fun n => ?_
              have sub : (l.erase x).filter f ⊆ (slate f q m l).erase x := by
                intro y hy; obtain ⟨hy, fy⟩ := List.mem_filter.mp hy
                exact Classical.byContradiction fun k => n ⟨y, hy, k, fy⟩
              have := ((nd'.2.sublist List.erase_sublist).sublist List.filter_sublist).length_le_of_subset sub
              rw [← List.countP_eq_length_filter] at this; omega
            have ih := step_slate l q m x nd'.2 (by omega) hx
            rw [fx, Bool.true_and, some] at ih
            rw [some, show slate f q m (z :: l.erase x) = slate f q m (l.erase x) by rw [slate, ite_eq_right hz, ite_eq_right (by omega)]]
            exact adds_skip (Or.inr (by simp [hz'])) ih

/-! ## The rule as the regulation writes it -/

omit [DecidableEq α] in
theorem slate_full : ∀ (l : List α) (q m : Nat), min q (l.countP f) ≤ m → (slate f q m l).length = min m l.length
  | [], _, _, _ => by simp [slate]
  | x :: l, q, m, h => by
    by_cases hx : f x = true
    · rw [List.countP_cons_of_pos hx] at h
      by_cases h0 : m = 0
      · subst h0; simp [slate_zero]
      · rw [slate, ite_eq_left hx, ite_eq_right h0, List.length_cons, slate_full l _ _ (by omega), List.length_cons]; omega
    · rw [List.countP_cons_of_neg hx] at h
      by_cases c : min q (l.countP f) < m
      · rw [slate, ite_eq_right hx, ite_eq_left c, List.length_cons, slate_full l _ _ (by omega), List.length_cons]; omega
      · have := List.countP_le_length (p := f) (l := l)
        rw [slate, ite_eq_right hx, ite_eq_right c, slate_full l _ _ (by omega), List.length_cons]; omega

omit [DecidableEq α] in
theorem mem_reserved {q : Nat} {l : List α} {x : α} (h : x ∈ reserved f q l) : x ∈ l :=
  (List.mem_filter.mp (List.mem_of_mem_take h)).1

theorem filter_cons_notin {l r : List α} {x : α} (h : x ∉ l) :
    (l.filter fun y => decide (y ∉ x :: r)) = l.filter fun y => decide (y ∉ r) := by
  refine List.filter_congr fun y hy => ?_
  have : y ≠ x := fun e => h (e ▸ hy)
  simp [this]

/-- Both ways to fill the seats name the same people. -/
theorem mem_council : ∀ (l : List α) (q m : Nat), l.Nodup → min q (l.countP f) ≤ m → ∀ y, y ∈ council f q m l ↔ y ∈ slate f q m l
  | [], _, _, _, _, y => by simp [council, reserved, slate]
  | x :: l, q, m, nd, h, y => by
    have nd' := List.nodup_cons.mp nd
    by_cases hx : f x = true
    · rw [List.countP_cons_of_pos hx] at h
      by_cases h0 : m = 0
      · have q0 : q = 0 := by omega
        subst h0; subst q0; simp [council, reserved, slate_zero]
      · obtain ⟨k, rfl⟩ := Nat.exists_eq_succ_of_ne_zero h0
        rw [slate, ite_eq_left hx, ite_eq_right h0, List.mem_cons, ← mem_council l _ _ nd'.2 (by omega)]
        cases q with
        | zero => simp [council, reserved, List.filter_cons]
        | succ q =>
          have r : reserved f (q + 1) (x :: l) = x :: reserved f q l := by simp [reserved, List.filter_cons_of_pos hx]
          simp only [council, r, List.filter_cons, List.mem_cons, true_or, not_true_eq_false, decide_false, Bool.false_eq_true,
            ite_false, List.length_cons, List.cons_append, Nat.succ_sub_one, Nat.succ_eq_add_one, Nat.add_sub_add_right]
          have := filter_cons_notin (r := reserved f q l) nd'.1
          simp only [List.mem_cons] at this
          rw [this]
    · rw [List.countP_cons_of_neg hx] at h
      have r : reserved f q (x :: l) = reserved f q l := by simp [reserved, List.filter_cons_of_neg hx]
      have len : (reserved f q l).length = min q (l.countP f) := by rw [reserved, List.length_take, ← List.countP_eq_length_filter]
      have hn : x ∉ reserved f q l := fun k => nd'.1 (mem_reserved f k)
      by_cases c : min q (l.countP f) < m
      · obtain ⟨k, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show m ≠ 0 by omega)
        rw [slate, ite_eq_right hx, ite_eq_left c, List.mem_cons, ← mem_council l _ _ nd'.2 (by omega)]
        have e : k + 1 - min q (l.countP f) = (k - min q (l.countP f)) + 1 := by omega
        simp only [council, r, List.filter_cons, hn, not_false_eq_true, decide_true, ite_true, len, Nat.succ_eq_add_one, e,
          List.take_succ_cons, List.mem_append, List.mem_cons, Nat.add_sub_cancel]
        exact or_left_comm
      · rw [slate, ite_eq_right hx, ite_eq_right c, ← mem_council l _ _ nd'.2 (by omega)]
        have e : m - min q (l.countP f) = 0 := by omega
        simp only [council, r, len, e, List.take_zero]

theorem council_nodup {l : List α} (q m : Nat) (nd : l.Nodup) : (council f q m l).Nodup := by
  rw [council, List.nodup_append]
  refine ⟨(nd.sublist List.filter_sublist).sublist (List.take_sublist ..), (nd.sublist List.filter_sublist).sublist (List.take_sublist ..), ?_⟩
  intro a ha b hb e
  have := (List.mem_filter.mp (List.mem_of_mem_take hb)).2
  subst e; simp [ha] at this

theorem council_perm {l : List α} {q m : Nat} (nd : l.Nodup) (h : q ≤ m) : (council f q m l).Perm (slate f q m l) :=
  (List.perm_ext_iff_of_nodup (council_nodup f q m nd) (nd.sublist (slate_sublist f l q m))).mpr (mem_council f l q m nd (by omega))

theorem mem_refuse (q : Nat) (l s : List α) (x y : α) : y ∈ refuse f q l s x ↔
    y ∈ s.erase x ∨ pick (fun y => !(f x && urgent f q (s.erase x) (l.erase x)) || f y) (s.erase x) (l.erase x) = some y := by
  simp only [refuse, urgent, List.mem_append, Option.mem_toList, Bool.and_assoc]

theorem refuse_perm {q : Nat} {l s s' : List α} {x : α} (h : s.Perm s') (y : α) : y ∈ refuse f q l s x ↔ y ∈ refuse f q l s' x := by
  have e := h.erase x
  have m : ∀ z, z ∈ s.erase x ↔ z ∈ s'.erase x := fun z => e.mem_iff
  rw [mem_refuse, mem_refuse, m]
  simp only [urgent, pick, m, e.countP_eq]

/-- After a refusal the council is the one a fresh allocation without the refuser gives. -/
theorem slate_refuse {l : List α} {q m : Nat} {x : α} (nd : l.Nodup) (h : q ≤ m) (hx : x ∈ council f q m l) (y : α) :
    y ∈ refuse f q l (council f q m l) x ↔ y ∈ council f q m (l.erase x) := by
  have p := council_perm f nd h
  rw [refuse_perm f p, mem_refuse, mem_council f _ _ _ (nd.sublist List.erase_sublist) (by omega)]
  exact (step_slate f l q m x nd (by omega) (p.mem_iff.mp hx) y).symm

theorem refuse_nodup {l : List α} {q m : Nat} {x : α} (nd : l.Nodup) : (refuse f q l (council f q m l) x).Nodup := by
  rw [refuse]
  refine List.nodup_append.mpr ⟨(council_nodup f q m nd).sublist List.erase_sublist, ?_, ?_⟩
  · exact (by intro o; cases o <;> simp : ∀ o : Option α, o.toList.Nodup) _
  · intro a ha b hb e
    subst e
    have := List.find?_some (Option.mem_toList.mp hb)
    simp [ha] at this

/-- Two of the elected refuse one after the other: who serves does not depend on the order. -/
theorem order_irrelevant {l : List α} {q m : Nat} {a b : α} (nd : l.Nodup) (h : q ≤ m) (ha : a ∈ council f q m l)
    (hb : b ∈ council f q m l) (ab : a ≠ b) (y : α) :
    y ∈ refuse f q (l.erase a) (refuse f q l (council f q m l) a) b ↔ y ∈ refuse f q (l.erase b) (refuse f q l (council f q m l) b) a := by
  have one : ∀ {a b : α}, a ∈ council f q m l → b ∈ council f q m l → a ≠ b →
      (y ∈ refuse f q (l.erase a) (refuse f q l (council f q m l) a) b ↔ y ∈ council f q m ((l.erase a).erase b)) := by
    intro a b ha hb ab
    have nda := nd.sublist (List.erase_sublist (a := a))
    have p : (refuse f q l (council f q m l) a).Perm (council f q m (l.erase a)) :=
      (List.perm_ext_iff_of_nodup (refuse_nodup f nd) (council_nodup f q m nda)).mpr (slate_refuse f nd h ha)
    have kept : b ∈ council f q m (l.erase a) := by
      rw [← slate_refuse f nd h ha, mem_refuse]
      exact Or.inl ((List.mem_erase_of_ne (Ne.symm ab)).mpr hb)
    rw [refuse_perm f p, slate_refuse f nda h kept]
  rw [one ha hb ab, one hb ha (Ne.symm ab), List.erase_comm]

/-- No seat stays empty while candidates are left. -/
theorem council_full {l : List α} {q m : Nat} (nd : l.Nodup) (h : q ≤ m) : (council f q m l).length = min m l.length := by
  rw [(council_perm f nd h).length_eq, slate_full f l q m (by omega)]
/-- The minority has at least its reserved seats, or all its candidates if they are fewer. -/
theorem reserved_kept (l : List α) (q m : Nat) : min q (l.countP f) ≤ (council f q m l).countP f := by
  have : (reserved f q l).countP f = min q (l.countP f) := by
    rw [reserved, List.countP_eq_length_filter, List.filter_eq_self.mpr (fun a ha => (List.mem_filter.mp (List.mem_of_mem_take ha)).2),
      List.length_take, ← List.countP_eq_length_filter]
  rw [council, List.countP_append]; omega

/-! ## Witness and control

Seven candidates 0 … 6 in the order of votes, 4 and 6 of the minority, three seats, one reserved. -/
private def g : Nat → Bool := fun i => i == 4 || i == 6
example : council g 1 3 [0, 1, 2, 3, 4, 5, 6] = [4, 0, 1] := by decide
example : refuse g 1 [0, 1, 2, 3, 4, 5, 6] [4, 0, 1] 4 = [0, 1, 6] := by decide
/-- Planted fault: replaced by votes alone, the reserved seat is lost. -/
def careless (l s : List α) (x : α) : List α := s.erase x ++ (pick anyone (s.erase x) (l.erase x)).toList
example : (careless [0, 1, 2, 3, 4, 5, 6] [4, 0, 1] 4).countP g = 0 := by decide
end ReplacementOrder
