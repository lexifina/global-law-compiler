-- proof-id: pf-d7f57ceef844
/-
EXPLORE-B2. UK Companies Act 2006 s.1159(1) with Sch 6 paras 8(1), 9, 10 read as a fixed-point equation.
R x y : "y is a subsidiary of x" (x ≠ y). The statute's test is
  R x y ↔ limb x y R ∨ ∃ k, k ≠ x ∧ k ≠ y ∧ R x k ∧ R k y
where limb (s.1159(1)(a)-(c), with the attribution of para 8(1)) may itself depend on R.
(1) For ANY limb whatsoever, the relation "every company is a subsidiary of every other" solves the
    equation as soon as there are three companies: the literal greatest reading is total.
(2) The three-company network A=0 holding 30% of B=1 and C=2, B and C holding 25% of each other,
    has exactly two proper readings (no company a subsidiary of itself through a cycle): none, and {B, C ⊂ A}.
-/

/-- In `Fin n` with `3 ≤ n` every pair leaves a third element. -/
theorem exists_third (n : Nat) (h3 : 3 ≤ n) (x y : Fin n) : ∃ k : Fin n, k ≠ x ∧ k ≠ y := by
  have h0 : 0 < n := by omega
  have h1 : 1 < n := by omega
  have h2 : 2 < n := by omega
  by_cases a0 : x.val = 0
  · by_cases b1 : y.val = 1
    · exact ⟨⟨2, h2⟩, fun e => by have := congrArg Fin.val e; simp at this; omega,
                      fun e => by have := congrArg Fin.val e; simp at this; omega⟩
    · exact ⟨⟨1, h1⟩, fun e => by have := congrArg Fin.val e; simp at this; omega,
                      fun e => by have := congrArg Fin.val e; simp at this; omega⟩
  · by_cases b0 : y.val = 0
    · by_cases a1 : x.val = 1
      · exact ⟨⟨2, h2⟩, fun e => by have := congrArg Fin.val e; simp at this; omega,
                        fun e => by have := congrArg Fin.val e; simp at this; omega⟩
      · exact ⟨⟨1, h1⟩, fun e => by have := congrArg Fin.val e; simp at this; omega,
                        fun e => by have := congrArg Fin.val e; simp at this; omega⟩
    · exact ⟨⟨0, h0⟩, fun e => by have := congrArg Fin.val e; simp at this; omega,
                      fun e => by have := congrArg Fin.val e; simp at this; omega⟩

/-- The statutory operator with an arbitrary first limb. -/
def stat (n : Nat) (limb : (Fin n → Fin n → Prop) → Fin n → Fin n → Prop)
    (R : Fin n → Fin n → Prop) (x y : Fin n) : Prop :=
  limb R x y ∨ ∃ k, k ≠ x ∧ k ≠ y ∧ R x k ∧ R k y

/-- (1) The total off-diagonal relation is a reading of every network with three or more companies,
whatever the voting/board/agreement limb says. -/
theorem total_is_reading (n : Nat) (h3 : 3 ≤ n)
    (limb : (Fin n → Fin n → Prop) → Fin n → Fin n → Prop) :
    ∀ x y : Fin n, x ≠ y → ((fun a b : Fin n => a ≠ b) x y ↔ stat n limb (fun a b => a ≠ b) x y) := by
  intro x y hxy
  obtain ⟨k, hkx, hky⟩ := exists_third n h3 x y
  exact ⟨fun _ => Or.inr ⟨k, hkx, hky, fun e => hkx e.symm, hky⟩, fun _ => hxy⟩

/-! (2) The concrete network, percentages as natural numbers. -/
def hold : Fin 3 → Fin 3 → Nat
  | 0, 1 => 30 | 0, 2 => 30 | 1, 2 => 25 | 2, 1 => 25 | _, _ => 0

/-- Off-diagonal pairs, in a fixed order; a relation is a 6-bit mask. -/
def pairs : List (Fin 3 × Fin 3) := [(0,1),(0,2),(1,0),(1,2),(2,0),(2,1)]
def idx : Fin 3 → Fin 3 → Nat
  | 0, 1 => 0 | 0, 2 => 1 | 1, 0 => 2 | 1, 2 => 3 | 2, 0 => 4 | 2, 1 => 5 | _, _ => 6
def mem (m : Nat) (x y : Fin 3) : Bool := x != y && (m >>> idx x y) % 2 == 1
def others (x y : Fin 3) : List (Fin 3) := [0,1,2].filter (fun z => z != x && z != y)

/-- s.1159(1)(a) with para 8(1)+10 (rights of x's subsidiaries count as x's) and para 9 with
paras 8(1)+10 (rights in y held by y's subsidiaries are deducted from y's voting rights). -/
def votes (m : Nat) (x y : Fin 3) : Nat :=
  hold x y + ((others x y).filter (fun z => mem m x z)).foldl (fun s z => s + hold z y) 0
def base (m : Nat) (y : Fin 3) : Nat :=
  100 - ([0,1,2].filter (fun z => z != y && mem m y z)).foldl (fun s z => s + hold z y) 0
def F (m : Nat) (x y : Fin 3) : Bool :=
  decide (2 * votes m x y > base m y) || (others x y).any (fun k => mem m x k && mem m k y)
def isReading (m : Nat) : Bool := pairs.all (fun p => mem m p.1 p.2 == F m p.1 p.2)
def proper (m : Nat) : Bool := pairs.all (fun p => !(mem m p.1 p.2 && mem m p.2 p.1))

/-- Mask 3 = {(0,1),(0,2)}: B and C are subsidiaries of A. -/
theorem exactly_two_proper_readings :
    (List.range 64).filter (fun m => isReading m && proper m) = [0, 3] := by decide

/-- Iterating the operator from the empty relation stops at once: the least reading is "no group". -/
theorem least_reading_empty : pairs.all (fun p => F 0 p.1 p.2 == false) = true := by decide

/-- Every reading at all (proper or not): the total relation is among them. -/
theorem all_readings :
    (List.range 64).filter isReading = [0, 3, 63] := by decide

#print axioms total_is_reading
#print axioms exactly_two_proper_readings
#print axioms all_readings
/-- Exact: the total relation is a reading whatever the first limb says iff the number of companies is not two. With two
companies there is no intermediate one, and a first limb that is never met refuses it. -/
theorem total_is_reading_iff (n : Nat) :
    (∀ limb : (Fin n → Fin n → Prop) → Fin n → Fin n → Prop, ∀ x y : Fin n, x ≠ y →
      ((fun a b : Fin n => a ≠ b) x y ↔ stat n limb (fun a b => a ≠ b) x y)) ↔ n ≠ 2 := by
  constructor
  · rintro h rfl
    rcases (h (fun _ _ _ => False) 0 1 (by decide)).1 (by decide) with q | ⟨k, a, b, _⟩
    · exact q
    · have := k.isLt
      exact b (Fin.ext (by have : k.val ≠ 0 := fun e => a (Fin.ext e); show k.val = 1; omega))
  · intro h limb x y hxy
    refine total_is_reading n ?_ limb x y hxy
    have := x.isLt; have := y.isLt
    have : x.val ≠ y.val := fun e => hxy (Fin.ext e)
    omega
#print axioms total_is_reading_iff
