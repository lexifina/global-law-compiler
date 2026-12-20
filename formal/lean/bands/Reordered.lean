import Bridge
namespace Shared

/-- Interval where a prescribed decision holds, possibly inverted. -/
def window (s : Side) (yes : Bool) : Int × Int :=
  if yes then (s.low, min s.high (cut s))
  else (max s.low (cut s + 1), s.high)

/-- Inclusive bounds for one of the four joint outcomes. -/
def band (a b : Side) (p q : Bool) : Option (Int × Int) :=
  let u := window a p
  let v := window b q
  let low := max v.1 u.1
  let high := min v.2 u.2
  if a.key == b.key && low ≤ high then some (low, high) else none

-- Complete graph, including absence; nonempty bounds rule out a false certificate
-- consisting of a reversed interval for an empty region.
theorem band_exact (a b : Side) (p q : Bool) (out : Option (Int × Int)) :
    band a b p q = out ↔
    let atYear := fun k x => applicable a k x ∧ applicable b k x ∧
      (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)
    match out with
    | none => ¬ ∃ k x, atYear k x
    | some (l,h) => l ≤ h ∧ ∀ k x, atYear k x ↔ k = a.key ∧ l ≤ x ∧ x ≤ h := by
  let lo := max (window a p).1 (window b q).1
  let hi := min (window a p).2 (window b q).2
  have point (k : Nat) (x : Int) :
      (applicable a k x ∧ applicable b k x ∧ (admits a x ↔ p = true) ∧ (admits b x ↔ q = true)) ↔
      a.key = b.key ∧ k = a.key ∧ lo ≤ x ∧ x ≤ hi := by
    cases p <;> cases q <;> simp [applicable,years,lo,hi,window] <;> omega
  cases out with
  | none =>
    simp only [point,band, Int.max_comm (window b q).1 (window a p).1, Int.min_comm (window b q).2 (window a p).2, Bool.and_eq_true, beq_iff_eq, decide_eq_true_eq]
    split
    · rename_i h
      exact iff_of_false (by simp) (fun no => no ⟨a.key,lo,h.1,rfl,Int.le_refl _,h.2⟩)
    · rename_i h
      exact iff_of_true rfl (by rintro ⟨_,_,hk,_,l,u⟩; exact h ⟨hk,Int.le_trans l u⟩)
  | some z =>
    obtain ⟨l,h⟩ := z
    simp only [point,band, Int.max_comm (window b q).1 (window a p).1, Int.min_comm (window b q).2 (window a p).2, Bool.and_eq_true, beq_iff_eq, decide_eq_true_eq]
    constructor
    · split
      · rename_i e
        intro eq
        obtain ⟨rfl,rfl⟩ := Prod.mk.inj (Option.some.inj eq)
        exact ⟨e.2,fun _ _ => and_iff_right e.1⟩
      · simp
    · rintro ⟨ok,range⟩
      obtain ⟨key,_,ll,lh⟩ := (range a.key l).mpr ⟨rfl,Int.le_refl _,ok⟩
      obtain ⟨_,_,_,hh⟩ := (range a.key h).mpr ⟨rfl,ok,Int.le_refl _⟩
      have valid : lo ≤ hi := Int.le_trans ll lh
      have le := ((range a.key lo).mp ⟨key,rfl,Int.le_refl _,valid⟩).2.1
      have ge := ((range a.key hi).mp ⟨key,rfl,valid,Int.le_refl _⟩).2.2
      split
      · exact congrArg some (Prod.ext (Int.le_antisymm ll le) (Int.le_antisymm ge hh))
      · exact False.elim (by apply ‹¬ _›; exact ⟨key,valid⟩)
end Shared
