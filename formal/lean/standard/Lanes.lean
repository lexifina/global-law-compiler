import Init
namespace Packed

def B := 2^32

theorem pos : 0 < B := by decide

def digit (i x : Nat) := x / 2^(32*i) % B

def Contains (n x : Nat) (f : Nat → Nat) : Prop := ∀ i, i < n → digit i x = f i

@[simp] theorem digit_zero (x : Nat) : digit 0 x = x % B := by simp [digit]

theorem digit_succ (i x : Nat) : digit (i+1) x = digit i (x / B) := by
  unfold digit B
  rw [Nat.div_div_eq_div_mul, ←Nat.pow_add, Nat.mul_succ, Nat.add_comm 32]

theorem digitbit (i x j : Nat) :
    (digit i x).testBit j = (decide (j < 32) && x.testBit (32*i+j)) := by
  unfold digit B
  rw [Nat.testBit_mod_two_pow, ← Nat.shiftRight_eq_div_pow, Nat.testBit_shiftRight]

@[simp] theorem digit_and (i x y : Nat) : digit i (x &&& y) = digit i x &&& digit i y := by
  apply Nat.eq_of_testBit_eq
  intro j
  simp only [digitbit, Nat.testBit_and]
  cases decide (j < 32) <;> simp

@[simp] theorem digit_or (i x y : Nat) : digit i (x ||| y) = digit i x ||| digit i y := by
  apply Nat.eq_of_testBit_eq
  intro j
  simp only [digitbit, Nat.testBit_or]
  cases decide (j < 32) <;> simp

def prev (n x : Nat) := (x <<< 32) &&& ((1 <<< (32*n))-1)

theorem prevBit (n x i j : Nat) (hi : i < n) :
    (digit i (prev n x)).testBit j = (digit i (x <<< 32)).testBit j := by
  unfold prev
  rw [Nat.shiftLeft_eq 1, Nat.one_mul, Nat.and_two_pow_sub_one_eq_mod, digitbit,
    Nat.testBit_mod_two_pow, digitbit]
  by_cases hj : j < 32
  · simp [hj, show 32*i+j < 32*n by omega]
  · simp [hj]

theorem digPrev (n x i : Nat) (hi : i < n) :
    digit i (prev n x) = if i=0 then 0 else digit (i-1) x := by
  apply Nat.eq_of_testBit_eq
  intro j
  rw [prevBit _ _ _ _ hi, digitbit, Nat.testBit_shiftLeft]
  cases i with
  | zero => by_cases hj : j < 32 <;> simp [hj] <;> omega
  | succ k =>
    simp only [Nat.succ_ne_zero, ↓reduceIte, Nat.add_sub_cancel, digitbit]
    rw [show 32*(k+1)+j-32=32*k+j by omega, decide_eq_true (show 32*(k+1)+j ≥ 32 by omega)]
    simp

theorem digOne (i : Nat) : digit i 1 = if i = 0 then 1 else 0 := by
  cases i with
  | zero => decide
  | succ k =>
    rw [digit_succ, Nat.div_eq_of_lt (show 1 < B by decide)]
    simp [digit]

theorem repunit {n u : Nat} (eq : u = (1 ||| prev n u)) : Contains n u (fun _ => 1) := by
  intro i hi
  induction i with
  | zero => rw [eq, digit_or, digOne, digPrev n u 0 hi]; simp
  | succ i ih => rw [eq, digit_or, digOne, digPrev n u (i+1) hi]; simp [ih (by omega)]

variable {n x y : Nat} {f g : Nat → Nat}

theorem Contains.tail (h : Contains (n+1) x f) : Contains n (x/B) (fun i => f (i+1)) := by
  intro i hi
  rw [← digit_succ]
  exact h _ (by omega)

theorem Contains.head (h : Contains (n+1) x f) : x%B = f 0 := (digit_zero x).symm.trans (h 0 (by omega))

theorem assemble (a b : Nat) {x : Nat} (s : x = a + B*b) (ha : a < B) :
    x % B = a ∧ x / B = b := by
  rw [s, Nat.add_mul_div_left a b pos, Nat.div_eq_of_lt ha, Nat.add_mul_mod_self_left,
    Nat.mod_eq_of_lt ha, Nat.zero_add]
  exact ⟨rfl, rfl⟩

theorem Contains.add (a : Contains n x f) (b : Contains n y g) (small : ∀ i < n, f i + g i < B) :
    Contains n (x+y) (fun i => f i + g i) := by
  induction n generalizing x y f g with
  | zero => intro i hi; omega
  | succ n ih =>
    have decomp : x+y = f 0 + g 0 + B * (x/B+y/B) := by
      rw [← a.head, ← b.head, Nat.mul_add, Nat.add_add_add_comm, Nat.mod_add_div, Nat.mod_add_div]
    have d := assemble _ _ decomp (small 0 (by omega))
    intro i hi
    cases i with
    | zero => exact (digit_zero _).trans d.1
    | succ i =>
      rw [digit_succ, d.2]
      exact ih a.tail b.tail (fun j hj => small (j+1) (by omega)) i (by omega)

theorem Contains.times (a : Contains n x f) (k : Nat) (small : ∀ i < n, k * f i < B) :
    Contains n (k*x) (fun i => k * f i) := by
  induction n generalizing x f with
  | zero => intro i hi; omega
  | succ n ih =>
    have decomp : k*x = k*f 0 + B * (k * (x/B)) := by
      rw [← a.head, Nat.mul_left_comm B, ← Nat.mul_add, Nat.mod_add_div]
    have d := assemble _ _ decomp (small 0 (by omega))
    intro i hi
    cases i with
    | zero => exact (digit_zero _).trans d.1
    | succ i =>
      rw [digit_succ, d.2]
      exact ih a.tail (fun j hj => small (j+1) (by omega)) i (by omega)

end Packed
