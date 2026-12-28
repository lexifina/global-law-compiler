-- proof-id: pf-e5ac16cd0098
import Std
namespace Juris

variable {V D : Type}
abbrev Test (V D : Type) := (V → D) → Prop
def localTo (P : Test V D) (S : V → Bool) :=
  ∀ x y, (∀ i, S i = true → x i = y i) → (P x ↔ P y)

/-- A partition must separate the actual variables, including implicit guards. -/
theorem part_pair (p q : Test V D) (s : V → Bool) (hp : localTo p s)
    (hq : localTo q (fun i => !s i)) :
    (∃ z, p z ∧ q z) ↔ (∃ x, p x) ∧ ∃ y, q y := by
  constructor
  · rintro ⟨z,h,k⟩; exact ⟨⟨z,h⟩,z,k⟩
  · rintro ⟨⟨x,h⟩,y,k⟩
    let z := fun v => if s v then x v else y v
    exact ⟨z,(hp x z (by intro i e; simp [z,e])).mp h,
      (hq y z (by intro i e; simp at e; simp [z,e])).mp k⟩

theorem component_core {G : Type} (p : G → Test V D) (owner : V → G)
    (separate : ∀ g x y, (∀ i, owner i = g → x i = y i) → (p g x ↔ p g y)) :
    (¬∃ x, ∀ g, p g x) ↔ ∃ g, ¬∃ x, p g x := by
  constructor
  · intro no; apply Classical.byContradiction; intro h
    have yes : ∀ g, ∃ x, p g x := fun g => Classical.byContradiction (fun k => h ⟨g,k⟩)
    let w := fun g => Classical.choose (yes g)
    let z := fun i => w (owner i) i
    exact no ⟨z,fun g => (separate g (w g) z (by intro i e; simp [z,e])).mp (Classical.choose_spec (yes g))⟩
  · rintro ⟨g,h⟩ ⟨x,k⟩; exact h ⟨x,k g⟩

/-- A negative certificate needs neither the remaining constraints nor a partition. -/
theorem inconsistent_subset (large small : List (Test V D))
    (h : ∀ c ∈ small, c ∈ large) (cert : ¬∃ x, ∀ c ∈ small, c x) :
    ¬∃ x, ∀ c ∈ large, c x := by
  rintro ⟨x,y⟩; exact cert ⟨x,fun c k => y c (h c k)⟩

/-- Consecutive edge differences telescope. A certificate lists a closed walk. -/
inductive BoundPath (edge : V → V → Int → Prop) : V → V → Int → Prop
  | nil (i : V) : BoundPath edge i i 0
  | step {i j k : V} {a b : Int} : edge i j a → BoundPath edge j k b → BoundPath edge i k (a+b)

theorem path_sound {e : V → V → Int → Prop} {i j : V} {b : Int}
    (h : BoundPath e i j b) (x : V → Int) (sat : ∀ a d n, e a d n → x a - x d ≤ n) :
    x i - x j ≤ b := by
  induction h with
  | nil => omega
  | step m _ ih => have := sat _ _ _ m; omega

theorem negative_cycle {e : V → V → Int → Prop} {i : V} {b : Int}
    (h : BoundPath e i i b) (neg : b < 0) : ¬∃ x : V → Int, ∀ a d n, e a d n → x a - x d ≤ n := by
  rintro ⟨x,s⟩; have := path_sound h x s; omega

/-- Signed cycles: a chain with a single input composes to identity or Boolean negation. -/
def follow : List Bool → Bool → Bool
  | [], b => b
  | s::ss, b => if s then !(follow ss b) else follow ss b

theorem complements (ss : List Bool) : follow ss true = !follow ss false := by
  induction ss with
  | nil => rfl
  | cons s ss ih => cases s <;> simp [follow,ih]

theorem ring (ss : List Bool) :
    (follow ss false = true ∧ ¬∃ b, follow ss b = b) ∨
    (follow ss false = false ∧ ∀ b, follow ss b = b) := by
  have e := complements ss
  cases h : follow ss false <;> simp [h] at e <;> simp [e,h]

/-- A constant at the start of a chain of any length: exactly one assignment to all its members satisfies every rule.
(In a ring without a constant there are none or two, `ring`.) -/
theorem anchor_chain (s : Nat → Bool) (fixed : Bool) :
    ∃ x : Nat → Bool, (x 0 = fixed ∧ ∀ n, x (n+1) = if s n then !x n else x n) ∧
      ∀ y : Nat → Bool, (y 0 = fixed ∧ ∀ n, y (n+1) = if s n then !y n else y n) → y = x := by
  let x : Nat → Bool := fun n => Nat.rec fixed (fun n b => if s n then !b else b) n
  refine ⟨x,⟨rfl,fun _ => rfl⟩,fun y ⟨h,k⟩ => funext fun n => ?_⟩
  induction n with
  | zero => exact h
  | succ n ih => rw [k n,ih]

/-- The value at the end of the chain. This is true of every function; the content is in `anchor_chain`. -/
theorem anchor (ss : List Bool) (fixed : Bool) :
    ∃ b, follow ss fixed = b ∧ ∀ c, follow ss fixed = c → c = b := by
  exact ⟨_,rfl,fun _ h => h.symm⟩

def below (x y : V → Prop) := ∀ v, x v → y v
def lower (f : (V → Prop) → V → Prop) (i : V) := ∀ y, below (f y) y → y i

theorem least_closed (f : (V → Prop) → V → Prop)
    (mono : ∀ x y, below x y → below (f x) (f y)) :
    (∀ i, f (lower f) i ↔ lower f i) ∧ ∀ y, below (f y) y → below (lower f) y := by
  have lb : ∀ y, below (f y) y → below (lower f) y := fun y h i hi => hi y h
  have u : below (f (lower f)) (lower f) := fun i hi y h => h i (mono _ _ (lb y h) i hi)
  exact ⟨fun i => ⟨u i,lb _ (mono _ _ u) i⟩,lb⟩
end Juris
