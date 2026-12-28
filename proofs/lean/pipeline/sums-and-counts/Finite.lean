-- proof-id: pf-e17f63c7cc4d
import Std
namespace Juris
variable {A : Type} [DecidableEq A]

def absent (a : A) (xs : List A) := !decide (a ∈ xs)

theorem absent_spec (a : A) (xs : List A) : absent a xs = true ↔ ¬ ∃ b ∈ xs, b = a := by
  simp [absent]

def omitted (held required : List A) := required.any (absent · held)

theorem omitted_spec (held required : List A) : omitted held required = true ↔
    ∃ a, a ∈ required ∧ a ∉ held := by simp [omitted,absent]

def listsDiffer (left right : List A) := omitted left right || omitted right left

theorem lists_spec (left right : List A) : listsDiffer left right = true ↔
    ¬∀ a, a ∈ left ↔ a ∈ right := by
  simp only [listsDiffer,Bool.or_eq_true,omitted_spec]; grind

/-- The singleton key of a ray of ages suffices without an upper cut-off.
    This needs both rays to be closed upwards on the whole common universe. -/
theorem ages_spec (a b : Nat) : listsDiffer [a] [b] = true ↔
    ¬∀ age : Nat, a ≤ age ↔ b ≤ age := by
  rw [lists_spec]; simp only [List.mem_singleton]
  apply not_congr; constructor
  · intro e; have := (e a).mp rfl; simp [this]
  · intro e x; have := (e a).mp (by omega); have := (e b).mpr (by omega); omega

/-- The right side describes an actual integer witness to excess at the stated resolution. -/
theorem limit_spec (permission ceiling : Int) : decide (ceiling < permission) = true ↔
    ∃ x, x ≤ permission ∧ ceiling < x := by
  rw [decide_eq_true_eq]; constructor
  · intro e; exact ⟨permission,by omega,e⟩
  · rintro ⟨x,l,h⟩; omega

theorem floor_spec (permission minimum : Int) : decide (permission < minimum) = true ↔
    ∃ x, permission ≤ x ∧ x < minimum := by
  rw [decide_eq_true_eq]; constructor
  · intro e; exact ⟨permission,by omega,e⟩
  · rintro ⟨x,l,h⟩; omega

theorem out_spec (t a b : Int) : decide (t < a ∨ t > b) = true ↔ ¬ (a ≤ t ∧ t ≤ b) := by
  rw [decide_eq_true_eq]; omega

theorem void_spec (n : Nat) : decide (n = 0) = true ↔ ¬ ∃ i : Nat, i < n := by
  rw [decide_eq_true_eq]; constructor
  · rintro h ⟨i,l⟩; omega
  · intro h; apply Classical.byContradiction; intro hn; exact h ⟨0,by omega⟩

theorem year_spec (digits : List Nat) : decide (digits.length ≠ 4) = true ↔
    ¬∃ a b c d, digits = [a,b,c,d] := by
  rw [decide_eq_true_eq]; apply not_congr
  constructor
  · rcases digits with _|⟨a,_|⟨b,_|⟨c,_|⟨d,_|tail⟩⟩⟩⟩ <;> simp
  · rintro ⟨a,b,c,d,rfl⟩; rfl

def tally (n : Int) (xs : List Int) := xs.foldl (· + ·) n

theorem tally_spec (n : Int) (xs : List Int) : tally n xs = n + xs.sum := by
  induction xs generalizing n with
  | nil => simp [tally]
  | cons x xs ih =>
    change tally (n + x) xs = _
    rw [ih,List.sum_cons,Int.add_assoc]

theorem sum_spec (total : Int) (items : List Int) : decide (tally 0 items ≠ total) = true ↔
    total ≠ items.sum := by simp [tally_spec,ne_comm]

/-- An exact rational recurrence with a positive fixed denominator. No rounding. -/
def accrues (p i d : Int) : Nat → Int × Int
  | 0 => (p,1)
  | n+1 => let r := accrues p i d n; (r.1*i,r.2*d)

theorem accrues_pow (p i d : Int) (n : Nat) : accrues p i d n = (p*i^n,d^n) := by
  induction n with
  | zero => simp [accrues]
  | succ n ih => simp [accrues,ih,Int.pow_succ,Int.mul_assoc]

theorem product_spec (p i d : Int) (n : Nat) (t : Int) : decide (p*i^n ≠ t*d^n) = true ↔
    ¬∃ a b, accrues p i d n = (a,b) ∧ a = t*b := by simp [accrues_pow]

theorem neither_spec (a b : Nat) : decide (a+b = 0) = true ↔ a = 0 ∧ b = 0 := by
  rw [decide_eq_true_eq]; omega

theorem both_spec (a b : Nat) : decide ([a,b].all (· == 1) = true) = true ↔ a = 1 ∧ b = 1 := by
  simp
end Juris

/-! Controls: a limit is not exceeded by an equal value: the check with `≤` in place of `<` fails the specification. -/
example : ¬ (decide ((5:Int) ≤ 5) = true ↔ ∃ x : Int, x ≤ 5 ∧ 5 < x) := by
  intro h; obtain ⟨x, a, b⟩ := h.1 rfl; omega
example : Juris.omitted [1,2] [1,3] = true ∧ Juris.omitted [1,2,3] [1,3] = false := by decide
