/-!
# Refusing a seat on a council elected by lists, for any size

German works council elected by lists (Election Regulation section 17(2) with 15(5) nos. 2 to 5): who refuses is followed by
the next free person of the same list; if the refuser is of the minority and its `q` reserved seats would otherwise be lost,
by the next free person of the minority on that list, or else on another list; if the minority has nobody left, the seat
stays with the list. The regulation says "in der Reihenfolge nach ihr". Two readings: the search goes further down the list
only (`again = false`), or it starts again at the top when nobody follows (`again = true`).

`c` are the people elected, `gone` those who have refused, `own k` the names of the list of `k` in their order, `others k`
the names of the other lists in whatever order they are asked. Any number of lists, names, seats, reserved seats, refusals.

* `filled_again`: starting again at the top, a seat is filled exactly when a free name stands on the list or a reserved
  seat can be kept from another one. `full_again`: so with `m` seats and `r` refusals nobody is missing if each list has
  `m + r` names; twice as many names as seats (section 6(2)) are enough for `m` refusals.
* `filled_down`: further down only, a seat is filled exactly when a suitable name follows; `empty_at_every_size`: for every
  number `s` of seats an election by the rules leaves a seat empty while `s` free names stand on the list.
* `down_plain`: that takes a correction for the reserved seats; without one, both readings give the next name until the list ends.
* `reserved_kept`: on either reading a filled seat keeps the reserved seats while the minority has a free name.
* `order_matters`: unlike in the election by single votes, the order of two refusals can change who serves.
-/

namespace ListReplacement

variable {α : Type} [DecidableEq α]

/-- The names that stand after `k`. -/
def after (names : List α) (k : α) : List α := (names.dropWhile (· != k)).drop 1

/-- Neither elected nor out. -/
def free (c gone : List α) (x : α) : Bool := !c.contains x && !gone.contains x

/-- The reserved seats would be lost, and the minority has a free name. -/
def need (minor : α → Bool) (q : Nat) (names : List α) (c gone : List α) (k : α) : Bool :=
  decide ((c.erase k).countP minor < q) && names.any fun x => free c gone x && minor x

/-- Who follows the refuser `k`. -/
def next (minor : α → Bool) (q : Nat) (own others : List α) (again : Bool) (c gone : List α) (k : α) : Option α :=
  let n := need minor q (own ++ others) c gone k
  let e := fun x => free c gone x && (!n || minor x)
  ((after own k).find? e).or ((if n then others.find? e else none).or (if again then own.find? e else none))

/-- The council after `k` has refused. -/
def refuse (minor : α → Bool) (q : Nat) (own others : List α) (again : Bool) (c gone : List α) (k : α) : List α :=
  c.erase k ++ (next minor q own others again c gone k).toList

theorem mem_after {names : List α} {k x : α} (h : x ∈ after names k) : x ∈ names :=
  (List.dropWhile_suffix _).subset (List.mem_of_mem_drop h)

theorem free_iff {c gone : List α} {x : α} : free c gone x = true ↔ x ∉ c ∧ x ∉ gone := by
  simp [free]

/-- Further down only: filled exactly when a suitable name follows, or a reserved seat can be kept from another list. -/
theorem filled_down (minor : α → Bool) (q : Nat) (own others c gone : List α) (k : α) :
    (next minor q own others false c gone k).isSome = true ↔
      if need minor q (own ++ others) c gone k then
        (∃ x ∈ after own k ++ others, x ∉ c ∧ x ∉ gone ∧ minor x = true)
      else ∃ x ∈ after own k, x ∉ c ∧ x ∉ gone := by
  cases hn : need minor q (own ++ others) c gone k <;>
    simp [next, hn, free, or_and_right, exists_or, and_assoc]

/-- Starting again at the top: filled exactly when a free name stands on the list or a reserved seat is at stake. -/
theorem filled_again (minor : α → Bool) (q : Nat) (own others c gone : List α) (k : α) :
    (next minor q own others true c gone k).isSome = true ↔
      need minor q (own ++ others) c gone k = true ∨ ∃ x ∈ own, x ∉ c ∧ x ∉ gone := by
  cases hn : need minor q (own ++ others) c gone k
  · simp only [next, hn, free]
    simp
    intro x hx h1 h2
    exact ⟨x, mem_after hx, h1, h2⟩
  · have h := hn
    simp only [need, Bool.and_eq_true, List.any_eq_true, List.mem_append] at h
    obtain ⟨_, x, hx, hf⟩ := h
    simp only [next, hn, true_or, iff_true, ite_true, Option.isSome_or, Bool.or_eq_true, List.find?_isSome]
    rcases hx with hx | hx
    · exact Or.inr (Or.inr ⟨x, hx, by simpa using hf⟩)
    · exact Or.inr (Or.inl ⟨x, hx, by simpa using hf⟩)

/-- Whoever follows was free, stands on one of the lists, and is of the minority where that is needed. -/
theorem next_spec {minor : α → Bool} {q : Nat} {own others c gone : List α} {again : Bool} {k x : α}
    (h : next minor q own others again c gone k = some x) :
    x ∈ own ++ others ∧ x ∉ c ∧ x ∉ gone ∧ (need minor q (own ++ others) c gone k = true → minor x = true) := by
  have key : ∀ l : List α, (∀ y ∈ l, y ∈ own ++ others) →
      l.find? (fun x => free c gone x && (!need minor q (own ++ others) c gone k || minor x)) = some x →
      x ∈ own ++ others ∧ x ∉ c ∧ x ∉ gone ∧ (need minor q (own ++ others) c gone k = true → minor x = true) := by
    intro l hl hx
    have h1 := List.find?_some hx
    have h2 := hl x (List.mem_of_find?_eq_some hx)
    rw [Bool.and_eq_true, free_iff] at h1
    refine ⟨h2, h1.1.1, h1.1.2, fun hn => ?_⟩
    simpa [hn] using h1.2
  simp only [next, Option.or_eq_some_iff] at h
  rcases h with h | ⟨_, h | ⟨_, h⟩⟩
  · exact key _ (fun y hy => List.mem_append_left _ (mem_after hy)) h
  · split at h
    · exact key _ (fun y hy => List.mem_append_right _ hy) h
    · simp at h
  · split at h
    · exact key _ (fun y hy => List.mem_append_left _ hy) h
    · simp at h

/-- A refusal costs a seat exactly when nobody follows. -/
theorem length_refuse {minor : α → Bool} {q : Nat} {own others c gone : List α} {again : Bool} {k : α} (hk : k ∈ c) :
    (refuse minor q own others again c gone k).length = c.length ↔
      (next minor q own others again c gone k).isSome = true := by
  have h1 := List.length_erase_of_mem hk
  have h2 := List.length_pos_of_mem hk
  cases h : next minor q own others again c gone k <;> simp [refuse, h, h1] <;> omega

/-- Nobody sits twice, and who has refused does not come back. -/
theorem refuse_ok {minor : α → Bool} {q : Nat} {own others c gone : List α} {again : Bool} {k : α}
    (hc : c.Nodup) (hg : ∀ x ∈ c, x ∉ gone) (hk : k ∈ c) :
    (refuse minor q own others again c gone k).Nodup ∧
      ∀ x ∈ refuse minor q own others again c gone k, x ∉ k :: gone := by
  have h0 : ∀ x ∈ c.erase k, x ∉ k :: gone := by
    intro x hx
    rw [hc.mem_erase_iff] at hx
    simp [hx.1, hg x hx.2]
  cases h : next minor q own others again c gone k with
  | none => simpa [refuse, h] using ⟨hc.erase k, fun x hx => by simpa using h0 x hx⟩
  | some y =>
    obtain ⟨_, h1, h2, _⟩ := next_spec h
    have hyk : y ≠ k := fun e => h1 (e ▸ hk)
    simp only [refuse, h, Option.toList_some]
    constructor
    · rw [List.nodup_append]
      exact ⟨hc.erase k, by simp, by
        intro a ha b hb; simp only [List.mem_singleton] at hb; subst hb
        exact fun e => h1 (e ▸ List.mem_of_mem_erase ha)⟩
    · intro x hx
      rcases List.mem_append.1 hx with hx | hx
      · exact h0 x hx
      · simp only [List.mem_singleton] at hx; subst hx; simp [hyk, h2]

/-- On either reading, if the seat is filled, the reserved seats survive as long as the minority has a free name. -/
theorem reserved_kept {minor : α → Bool} {q : Nat} {own others c gone : List α} {again : Bool} {k : α}
    (hq : q ≤ c.countP minor) (hk : k ∈ c) (hf : (next minor q own others again c gone k).isSome = true)
    (hm : ∃ x ∈ own ++ others, x ∉ c ∧ x ∉ gone ∧ minor x = true) :
    q ≤ (refuse minor q own others again c gone k).countP minor := by
  obtain ⟨y, hy⟩ := Option.isSome_iff_exists.1 hf
  have hs := next_spec hy
  simp only [refuse, hy, Option.toList_some, List.countP_append]
  by_cases h : (c.erase k).countP minor < q
  · have hn : need minor q (own ++ others) c gone k = true := by
      obtain ⟨x, h1, h2, h3, h4⟩ := hm
      simp only [need, Bool.and_eq_true, decide_eq_true_eq, List.any_eq_true]
      exact ⟨h, x, h1, free_iff.2 ⟨h2, h3⟩, h4⟩
    have h1 : ([y].countP minor) = 1 := by simp [hs.2.2.2 hn]
    have h2 : c.countP minor ≤ (c.erase k).countP minor + 1 := by
      have := (List.perm_cons_erase hk).countP_eq minor
      rw [this, List.countP_cons]; split <;> omega
    omega
  · omega

/-- A list without repetitions that lies inside another is not longer. -/
theorem length_le_of_subset : ∀ {a b : List α}, a.Nodup → (∀ x ∈ a, x ∈ b) → a.length ≤ b.length
  | [], _, _, _ => by simp
  | x :: a, b, hn, hs => by
    rw [List.nodup_cons] at hn
    have hx : x ∈ b := hs x (by simp)
    have h := length_le_of_subset (b := b.erase x) hn.2 (fun y hy =>
      (List.mem_erase_of_ne (by intro e; subst e; exact hn.1 hy)).2 (hs y (by simp [hy])))
    have h1 := List.length_erase_of_mem hx
    have h2 := List.length_pos_of_mem hx
    simp only [List.length_cons]; omega

/-- Several refusals one after the other. -/
def run (minor : α → Bool) (q : Nat) (own others : α → List α) (again : Bool) : List α → List α → List α → List α
  | c, _, [] => c
  | c, gone, k :: ks => run minor q own others again (refuse minor q (own k) (others k) again c gone k) (k :: gone) ks

/-- Each one refuses while he holds a seat. -/
def serving (minor : α → Bool) (q : Nat) (own others : α → List α) (again : Bool) : List α → List α → List α → Prop
  | _, _, [] => True
  | c, gone, k :: ks =>
    k ∈ c ∧ serving minor q own others again (refuse minor q (own k) (others k) again c gone k) (k :: gone) ks

/-- Starting again at the top: with `m` seats, `g` earlier and `r` further refusals, every seat stays filled if the list of
each refuser has at least `m + g + r` names. -/
theorem full_again (minor : α → Bool) (q : Nat) (own others : α → List α) : ∀ (ks c gone : List α), c.Nodup →
    (∀ x ∈ c, x ∉ gone) → (∀ k ∈ ks, (own k).Nodup ∧ c.length + gone.length + ks.length ≤ (own k).length) →
    serving minor q own others true c gone ks → (run minor q own others true c gone ks).length = c.length
  | [], _, _, _, _, _, _ => rfl
  | k :: ks, c, gone, hc, hg, hl, hs => by
    obtain ⟨hk, hs⟩ := hs
    have hfree : ∃ x ∈ own k, x ∉ c ∧ x ∉ gone := by
      by_cases h : ∃ x ∈ own k, x ∉ c ∧ x ∉ gone
      · exact h
      · exfalso
        have hsub : ∀ x ∈ own k, x ∈ c ++ gone := by
          intro x hx
          by_cases h1 : x ∈ c
          · simp [h1]
          · by_cases h2 : x ∈ gone
            · simp [h2]
            · exact absurd ⟨x, hx, h1, h2⟩ h
        have h1 := length_le_of_subset (hl k (by simp)).1 hsub
        have h2 := (hl k (by simp)).2
        simp only [List.length_append, List.length_cons] at h1 h2; omega
    have hlen := (length_refuse (minor := minor) (q := q) (own := own k) (others := others k) (gone := gone)
      (again := true) hk).2 ((filled_again ..).2 (Or.inr hfree))
    have ⟨h1, h2⟩ := refuse_ok (minor := minor) (q := q) (own := own k) (others := others k) (again := true) hc hg hk
    have h := full_again minor q own others ks _ (k :: gone) h1 h2 (fun j hj => by
      have := hl j (by simp [hj])
      refine ⟨this.1, ?_⟩
      simp only [hlen, List.length_cons] at this ⊢; omega) hs
    rw [run, h, hlen]

/-- Twice as many names as seats, as section 6(2) asks: up to as many refusals as there are seats leave none empty. -/
theorem full_again_double (minor : α → Bool) (q : Nat) (own others : α → List α) (ks c : List α) (hc : c.Nodup)
    (hd : ∀ k ∈ ks, (own k).Nodup ∧ 2 * c.length ≤ (own k).length) (hr : ks.length ≤ c.length)
    (hs : serving minor q own others true c [] ks) : (run minor q own others true c [] ks).length = c.length :=
  full_again minor q own others ks c [] hc (by simp) (fun k hk => ⟨(hd k hk).1, by have := (hd k hk).2; simp; omega⟩) hs

theorem after_append {a b : List α} {k : α} (h : k ∉ a) : after (a ++ k :: b) k = b := by
  have h1 : (a ++ k :: b).dropWhile (· != k) = k :: b := by
    induction a with
    | nil => simp
    | cons x a ih =>
      have hx : x ≠ k := fun e => h (by simp [e])
      simp only [List.cons_append, List.dropWhile_cons, bne_iff_ne, ne_eq, hx, not_false_eq_true, ite_true]
      exact ih (fun e => h (by simp [e]))
  simp [after, h1]

/-- Without a correction for the reserved seats the elected and the refusers of a list are its first names. Then both readings
name the next one, `y`, and the same holds again after it. -/
theorem down_plain {minor : α → Bool} {q : Nat} {others c gone a b r : List α} {k y : α} (again : Bool)
    (hd : (a ++ k :: b ++ y :: r).Nodup) (hin : ∀ x ∈ a ++ k :: b, x ∈ c ∨ x ∈ gone) (hy : y ∉ c ∧ y ∉ gone)
    (hn : need minor q ((a ++ k :: b ++ y :: r) ++ others) c gone k = false) :
    next minor q (a ++ k :: b ++ y :: r) others again c gone k = some y := by
  have hka : k ∉ a := by
    simp only [List.append_assoc, List.cons_append, List.nodup_append] at hd
    exact fun h => hd.2.2 k h k (by simp) rfl
  have h1 : after (a ++ k :: b ++ y :: r) k = b ++ y :: r := by
    rw [List.append_assoc, List.cons_append]; exact after_append hka
  have h2 : b.find? (fun x => free c gone x && (!false || minor x)) = none := by
    rw [List.find?_eq_none]
    intro x hx
    have := hin x (by simp [hx])
    simp only [Bool.not_false, Bool.true_or, Bool.and_true, free_iff]
    intro h; exact this.elim h.1 h.2
  have h3 : free c gone y = true := free_iff.2 hy
  simp only [next, hn, h1, List.find?_append, h2, Option.none_or, List.find?_cons]
  simp [h3]

/-- The election at every size: one list wins all `s + 1` seats and has twice as many names; the only person of the
minority stands last. Section 15(5) no. 1 puts him in the place of the last winner. -/
def elected (s : Nat) : List Nat := List.range s ++ [2 * s + 1]

/-- He refuses. Further down nobody follows, so a seat stays empty, although every name from `s` to `2 s` is free: `s + 1` of
them. Starting again at the top the seat goes back to the last winner, `s`. -/
theorem empty_at_every_size (s : Nat) :
    let minor := fun x => x == 2 * s + 1
    let names := List.range (2 * s + 2)
    (elected s).length = s + 1 ∧ 2 * (elected s).length ≤ names.length ∧
    (refuse minor 1 names [] false (elected s) [] (2 * s + 1)).length = s ∧
    (∀ x, x ∈ names ∧ x ∉ elected s ↔ s ≤ x ∧ x ≤ 2 * s) ∧
    refuse minor 1 names [] true (elected s) [] (2 * s + 1) = List.range (s + 1) := by
  intro minor names
  have hlast : after names (2 * s + 1) = [] := by
    have : names = List.range (2 * s + 1) ++ (2 * s + 1) :: [] := List.range_succ
    rw [this]; exact after_append (by simp)
  have hneed : need minor 1 (names ++ []) (elected s) [] (2 * s + 1) = false := by
    simp only [need, Bool.and_eq_false_iff]; right
    rw [List.any_eq_false]
    intro x _
    simp only [Bool.and_eq_true, free_iff, not_and, minor, beq_iff_eq]
    intro h e; exact h.1 (by simp [elected, e])
  have her : (elected s).erase (2 * s + 1) = List.range s := by
    rw [elected, List.erase_append_right _ (by simp; omega)]; simp
  have hmem : ∀ x, x ∈ names ∧ x ∉ elected s ↔ s ≤ x ∧ x ≤ 2 * s := by
    intro x; simp only [names, elected, List.mem_range, List.mem_append, List.mem_singleton]; omega
  have htop : names.find? (fun x => free (elected s) [] x && (!false || minor x)) = some s := by
    have hsplit : names = List.range s ++ s :: (List.range' (s + 1) (s + 1)) := by
      apply List.ext_getElem
      · simp [names]; omega
      · intro i h1 h2
        simp only [names, List.getElem_range, List.getElem_append, List.length_range, List.getElem_cons, List.getElem_range']
        split
        · rfl
        · split <;> omega
    rw [hsplit, List.find?_append]
    have h1 : (List.range s).find? (fun x => free (elected s) [] x && (!false || minor x)) = none := by
      rw [List.find?_eq_none]; intro x hx; simp [free, elected, List.mem_range.1 hx]
    rw [h1, Option.none_or, List.find?_cons_of_pos]
    have : s ≠ 2 * s + 1 := by omega
    simp [free, elected, this]
  refine ⟨by simp [elected], by simp [elected, names]; omega, ?_, hmem, ?_⟩
  · simp [refuse, next, hlast, her]
  · simp only [refuse, next, hneed, hlast, her, htop]
    simp [List.range_succ]

/-- What section 15(5) no. 1 makes of the first `s + 1` names is `elected s`: the last winner gives way to the first person of
the minority who follows on the list. -/
theorem elected_by_rule (s : Nat) :
    elected s = (List.range (s + 1)).dropLast ++ ((after (List.range (2 * s + 2)) s).find? (· == 2 * s + 1)).toList := by
  have h : (after (List.range (2 * s + 2)) s).find? (· == 2 * s + 1) = some (2 * s + 1) := by
    have hm : 2 * s + 1 ∈ after (List.range (2 * s + 2)) s := by
      have h1 : List.range (2 * s + 2) = List.range s ++ s :: List.range' (s + 1) (s + 1) := by
        apply List.ext_getElem
        · simp; omega
        · intro i h1 h2
          simp only [List.getElem_range, List.getElem_append, List.length_range, List.getElem_cons, List.getElem_range']
          split
          · rfl
          · split <;> omega
      rw [h1, after_append (by simp), List.mem_range'_1]; omega
    cases h : (after (List.range (2 * s + 2)) s).find? (· == 2 * s + 1) with
    | none => rw [List.find?_eq_none] at h; exact absurd (by simp) (h _ hm)
    | some x => have := List.find?_some h; simp at this; rw [this]
  rw [h]; simp [elected, List.range_succ]

/-- Seven seats, one reserved, two lists of 14 names, 0 to 13 and 20 to 33. Elected: 0 to 3 and 20 to 22; the minority are 0 and
23. If 0 refuses first, his seat goes to 23 and that of 22 to 24; if 22 refuses first, 23 follows him and 4 follows 0. On either
reading all seats are filled either way, and other people serve. -/
theorem order_matters : ∀ again : Bool,
    let minor := fun x => x == 0 || x == 23
    let left := List.range 14
    let right := List.range' 20 14
    let own := fun k => if k < 20 then left else right
    let others := fun k => if k < 20 then right else left
    let first := run minor 1 own others again [0, 1, 2, 3, 20, 21, 22] [] [0, 22]
    let second := run minor 1 own others again [0, 1, 2, 3, 20, 21, 22] [] [22, 0]
    first = [1, 2, 3, 20, 21, 23, 24] ∧ second = [1, 2, 3, 20, 21, 23, 4] := by
  decide

end ListReplacement
