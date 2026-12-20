import Chain

namespace Packed

def pick (x u : Nat) := x &&& u

def bit (i x : Nat) := decide (digit i x % 2 = 1)

variable {n u : Nat}

theorem onePlane (hu : Contains n u (fun _ => 1)) (x : Nat) :
    Contains n (pick x u) (fun i => (bit i x).toNat) := by
  intro i hi
  simp only [pick, digit_and, hu i hi, Nat.and_one_is_mod, bit]
  by_cases h : digit i x % 2 = 1
  · simp [h]
  · simp [h]; omega

def value : List Bool → List Nat → Nat
  | b::bs, w::ws => (if b then w else 0) + value bs ws
  | _, _ => 0

theorem value_le (m : List Bool) (ws : List Nat) : value m ws ≤ ws.sum := by
  induction m generalizing ws with
  | nil => simp [value]
  | cons b m ih =>
    cases ws with
    | nil => simp [value]
    | cons w ws => have := ih ws; cases b <;> simp [value] <;> omega

def faces (ps : List Nat) (i : Nat) := ps.map (bit i)

def weighted (g : Nat) : List Nat → List Nat → Nat
  | p::ps, w::ws => w * (p &&& g) + weighted g ps ws
  | _, _ => 0

theorem gated {g : Nat} {f : Nat → Bool} (hg : Contains n g (fun i => (f i).toNat))
    (ps ws : List Nat) (small : ws.sum < B) :
    Contains n (weighted g ps ws) (fun i => if f i then value (faces ps i) ws else 0) := by
  induction ps generalizing ws with
  | nil => simp [weighted, faces, value, Contains, digit]
  | cons p ps ih =>
    cases ws with
    | nil => simp [weighted, faces, value, Contains, digit]
    | cons w ws =>
      simp only [List.sum_cons] at small
      have hm : Contains n (p &&& g) (fun i => if f i then (bit i p).toNat else 0) := by
        intro i hi
        rw [digit_and, hg i hi]
        simp only
        cases f i <;> simp [bit, Nat.and_one_is_mod]
        by_cases h : digit i p % 2 = 1 <;> simp [h] <;> omega
      have ht := hm.times w (by intro i hi; cases f i <;> cases bit i p <;> simp <;> omega)
      have hs := ht.add (ih ws (by omega)) (by
        intro i hi
        have := value_le (faces ps i) ws
        cases f i <;> cases bit i p <;> simp <;> omega)
      intro i hi
      rw [weighted, hs i hi]
      simp only [faces, List.map_cons, value]
      cases f i <;> cases bit i p <;> simp

@[simp] theorem digit_xor (i x y : Nat) : digit i (x ^^^ y) = digit i x ^^^ digit i y := by
  apply Nat.eq_of_testBit_eq
  intro j
  simp only [digitbit, Nat.testBit_xor]
  cases decide (j < 32) <;> simp

theorem opposite (hu : Contains n u (fun _ => 1)) (s : Nat) :
    Contains n ((pick s u) ^^^ u) (fun i => (!bit i s).toNat) := by
  intro i hi
  rw [digit_xor, onePlane hu s i hi, hu i hi]
  simp only
  cases bit i s <;> decide

structure Column where
  left : List Nat
  right : List Nat
  cut : Nat

def Column.room (c : Column) :=
  c.right.sum ≤ c.cut ∧ 2 + 2*(c.left.sum+c.cut) < half

def score (c : Column) (side : Bool) (m : List Bool) : Nat :=
  if side then 2 + 2*value m c.left else 1 + 2*(c.cut-c.right.sum+value m c.right)

theorem score_small {c : Column} (ok : c.room) (side : Bool) (m : List Bool) :
    score c side m < half := by
  have := value_le m c.left
  have := value_le m c.right
  unfold Column.room at ok
  cases side <;> simp [score] <;> omega

def columnPack (u s : Nat) (ps : List Nat) (c : Column) :=
  let l := pick s u
  let r := l ^^^ u
  u + l + 2*(weighted l ps c.left + (c.cut-c.right.sum)*r + weighted r ps c.right)

theorem packed (hu : Contains n u (fun _ => 1)) (s : Nat) (ps : List Nat)
    {c : Column} (ok : c.room) :
    Contains n (columnPack u s ps c) (fun i => score c (bit i s) (faces ps i)) := by
  have hl := onePlane hu s
  have hr := opposite hu s
  have bound : 2 * half = B := by decide
  unfold Column.room at ok
  have l := gated (f := fun i => bit i s) hl ps c.left (by omega)
  have r := gated (f := fun i => !bit i s) hr ps c.right (by omega)
  have b := hr.times (c.cut - c.right.sum) (by intro i _; cases bit i s <;> simp <;> omega)
  have t := l.add b (by
    intro i _; have := value_le (faces ps i) c.left; cases bit i s <;> simp <;> omega)
  have e := t.add r (by
    intro i _; have := value_le (faces ps i) c.left; have := value_le (faces ps i) c.right
    cases bit i s <;> simp <;> omega)
  have doubled := e.times 2 (by
    intro i _; have := value_le (faces ps i) c.left; have := value_le (faces ps i) c.right
    cases bit i s <;> simp <;> omega)
  have a := hu.add hl (by intro i _; cases bit i s <;> simp [B])
  have assembled := a.add doubled (by
    intro i _; have := value_le (faces ps i) c.left; have := value_le (faces ps i) c.right
    cases bit i s <;> simp <;> omega)
  intro i hi
  unfold columnPack
  rw [assembled i hi]
  simp only
  cases bit i s <;> simp [score] <;> omega
end Packed
