-- Count rows, not distinct labels. Half-open; none means no ceiling.
structure Band where
  lo : Nat
  stop : Option Nat

def covers (b : Band) (x : Nat) : Bool :=
  decide (b.lo ≤ x) && match b.stop with
  | none => true
  | some y => decide (x < y)

def count (t : List Band) (x : Nat) := (t.filter (fun b => covers b x)).length

def cuts : List Band → List Nat
  | [] => []
  | b :: t => b.lo :: (b.stop.toList ++ cuts t)

def check (t : List Band) : Bool :=
  (0 :: cuts t).all fun x => count t x == 1

theorem steady (t : List Band) (x : Nat) (h : x+1 ∉ cuts t) :
    count t (x+1) = count t x := by
  induction t with
  | nil => rfl
  | cons b t ih =>
    simp only [cuts, List.mem_cons, List.mem_append, not_or] at h
    have eq : covers b (x+1) = covers b x := by
      obtain ⟨l,s⟩ := b
      have left : (l ≤ x+1) ↔ (l ≤ x) := by simp at h; omega
      cases s <;> simp [covers, left] at h ⊢
      congr 1
      simp only [decide_eq_decide]
      omega
    specialize ih h.2.2
    unfold count at *
    simp only [List.filter_cons, eq]
    split <;> simp [ih]

theorem exactCover (t : List Band) : check t = true ↔ ∀ x, count t x = 1 := by
  simp only [check, List.all_eq_true, beq_iff_eq]
  constructor
  · intro h x
    induction x with
    | zero => exact h 0 (by simp)
    | succ x ih =>
      by_cases m : x+1 ∈ cuts t
      · exact h (x+1) (by simp [m])
      · exact (steady t x m).trans ih
  · exact fun h x _ => h x


set_option maxRecDepth 4096
set_option maxHeartbeats 3000000

-- One added seat per full or partial block, then one if even.
-- d = population beyond the end of the last fixed row.
def adjust (n : Nat) := if n % 2 = 0 then n+1 else n


def t0 : List Band := [⟨0,some 100⟩, ⟨100,some 250⟩, ⟨250,some 1000⟩, ⟨1000,some 2000⟩, ⟨2000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,none⟩]
example : check t0 = true := by decide
def t1 : List Band := [⟨0,some 99⟩, ⟨100,some 250⟩, ⟨250,some 1000⟩, ⟨1000,some 2000⟩, ⟨2000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,none⟩]
example : check t1 = false := by decide
example : count t1 99 = 0 := by decide
def t2 : List Band := [⟨0,some 100⟩, ⟨100,some 251⟩, ⟨250,some 1000⟩, ⟨1000,some 2000⟩, ⟨2000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,none⟩]
example : check t2 = false := by decide
example : count t2 250 = 2 := by decide
def t3 : List Band := [⟨0,some 100⟩, ⟨100,some 250⟩, ⟨250,some 1001⟩, ⟨1000,some 2000⟩, ⟨2000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,none⟩]
example : check t3 = false := by decide
example : count t3 1000 = 2 := by decide
def t4 : List Band := [⟨0,some 100⟩, ⟨100,some 250⟩, ⟨250,some 1000⟩, ⟨1000,some 1999⟩, ⟨2000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,none⟩]
example : check t4 = false := by decide
example : count t4 1999 = 0 := by decide
def t5 : List Band := [⟨0,some 100⟩, ⟨100,some 250⟩, ⟨250,some 1000⟩, ⟨1000,some 2000⟩, ⟨2000,some 5001⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,none⟩]
example : check t5 = false := by decide
example : count t5 5000 = 2 := by decide
def t6 : List Band := [⟨0,some 100⟩, ⟨100,some 250⟩, ⟨250,some 1000⟩, ⟨1000,some 2000⟩, ⟨2000,some 5000⟩, ⟨5000,some 10001⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,none⟩]
example : check t6 = false := by decide
example : count t6 10000 = 2 := by decide
def t7 : List Band := [⟨0,some 100⟩, ⟨100,some 250⟩, ⟨250,some 1000⟩, ⟨1000,some 2000⟩, ⟨2000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 19999⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,none⟩]
example : check t7 = false := by decide
example : count t7 19999 = 0 := by decide
def t8 : List Band := [⟨0,some 100⟩, ⟨100,some 250⟩, ⟨250,some 1000⟩, ⟨1000,some 2000⟩, ⟨2000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50001⟩, ⟨50000,some 100000⟩, ⟨100000,none⟩]
example : check t8 = false := by decide
example : count t8 50000 = 2 := by decide
def t9 : List Band := [⟨0,some 100⟩, ⟨100,some 250⟩, ⟨250,some 1000⟩, ⟨1000,some 2000⟩, ⟨2000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100001⟩, ⟨100000,none⟩]
example : check t9 = false := by decide
example : count t9 100000 = 2 := by decide
def t10 : List Band := [⟨0,some 100⟩, ⟨99,some 250⟩, ⟨250,some 1000⟩, ⟨1000,some 2000⟩, ⟨2000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,none⟩]
example : check t10 = false := by decide
example : count t10 99 = 2 := by decide
def t11 : List Band := [⟨0,some 100⟩, ⟨100,some 250⟩, ⟨251,some 1000⟩, ⟨1000,some 2000⟩, ⟨2000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,none⟩]
example : check t11 = false := by decide
example : count t11 250 = 0 := by decide
def t12 : List Band := [⟨0,some 100⟩, ⟨100,some 250⟩, ⟨250,some 1000⟩, ⟨1001,some 2000⟩, ⟨2000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,none⟩]
example : check t12 = false := by decide
example : count t12 1000 = 0 := by decide
def t13 : List Band := [⟨0,some 100⟩, ⟨100,some 250⟩, ⟨250,some 1000⟩, ⟨1000,some 2000⟩, ⟨2000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,none⟩]
example : check t13 = true := by decide
def t14 : List Band := [⟨0,some 100⟩, ⟨100,some 250⟩, ⟨250,some 1000⟩, ⟨1000,some 2000⟩, ⟨2000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,none⟩]
example : check t14 = true := by decide
def t15 : List Band := [⟨0,some 100⟩, ⟨100,some 250⟩, ⟨250,some 1000⟩, ⟨1000,some 2000⟩, ⟨2000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,none⟩]
example : check t15 = true := by decide
def t16 : List Band := [⟨0,some 100⟩, ⟨100,some 250⟩, ⟨250,some 1000⟩, ⟨1000,some 2000⟩, ⟨2000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,none⟩]
example : check t16 = true := by decide
def t17 : List Band := [⟨0,some 100⟩, ⟨100,some 250⟩, ⟨250,some 1000⟩, ⟨1000,some 2000⟩, ⟨2000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,none⟩]
example : check t17 = true := by decide
def t18 : List Band := [⟨0,some 100⟩, ⟨100,some 250⟩, ⟨250,some 1000⟩, ⟨1000,some 2000⟩, ⟨2000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,none⟩]
example : check t18 = true := by decide
def t19 : List Band := [⟨0,some 100⟩, ⟨100,some 250⟩, ⟨250,some 1000⟩, ⟨1000,some 2000⟩, ⟨2000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,none⟩]
example : check t19 = true := by decide
def t20 : List Band := [⟨0,some 100⟩, ⟨100,some 250⟩, ⟨250,some 1000⟩, ⟨1000,some 2000⟩, ⟨2000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,none⟩]
example : check t20 = true := by decide
def t21 : List Band := [⟨0,some 1500⟩, ⟨1500,some 3000⟩, ⟨3000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,some 400000⟩, ⟨400000,none⟩]
example : check t21 = true := by decide
def t22 : List Band := [⟨0,some 1499⟩, ⟨1500,some 3000⟩, ⟨3000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,some 400000⟩, ⟨400000,none⟩]
example : check t22 = false := by decide
example : count t22 1499 = 0 := by decide
def t23 : List Band := [⟨0,some 1500⟩, ⟨1500,some 3001⟩, ⟨3000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,some 400000⟩, ⟨400000,none⟩]
example : check t23 = false := by decide
example : count t23 3000 = 2 := by decide
def t24 : List Band := [⟨0,some 1500⟩, ⟨1500,some 3000⟩, ⟨3000,some 5001⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,some 400000⟩, ⟨400000,none⟩]
example : check t24 = false := by decide
example : count t24 5000 = 2 := by decide
def t25 : List Band := [⟨0,some 1500⟩, ⟨1500,some 3000⟩, ⟨3000,some 5000⟩, ⟨5000,some 9999⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,some 400000⟩, ⟨400000,none⟩]
example : check t25 = false := by decide
example : count t25 9999 = 0 := by decide
def t26 : List Band := [⟨0,some 1500⟩, ⟨1500,some 3000⟩, ⟨3000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20001⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,some 400000⟩, ⟨400000,none⟩]
example : check t26 = false := by decide
example : count t26 20000 = 2 := by decide
def t27 : List Band := [⟨0,some 1500⟩, ⟨1500,some 3000⟩, ⟨3000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50001⟩, ⟨50000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,some 400000⟩, ⟨400000,none⟩]
example : check t27 = false := by decide
example : count t27 50000 = 2 := by decide
def t28 : List Band := [⟨0,some 1500⟩, ⟨1500,some 3000⟩, ⟨3000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 99999⟩, ⟨100000,some 200000⟩, ⟨200000,some 400000⟩, ⟨400000,none⟩]
example : check t28 = false := by decide
example : count t28 99999 = 0 := by decide
def t29 : List Band := [⟨0,some 1500⟩, ⟨1500,some 3000⟩, ⟨3000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 200001⟩, ⟨200000,some 400000⟩, ⟨400000,none⟩]
example : check t29 = false := by decide
example : count t29 200000 = 2 := by decide
def t30 : List Band := [⟨0,some 1500⟩, ⟨1500,some 3000⟩, ⟨3000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,some 400001⟩, ⟨400000,none⟩]
example : check t30 = false := by decide
example : count t30 400000 = 2 := by decide
def t31 : List Band := [⟨0,some 1500⟩, ⟨1499,some 3000⟩, ⟨3000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,some 400000⟩, ⟨400000,none⟩]
example : check t31 = false := by decide
example : count t31 1499 = 2 := by decide
def t32 : List Band := [⟨0,some 1500⟩, ⟨1500,some 3000⟩, ⟨3001,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,some 400000⟩, ⟨400000,none⟩]
example : check t32 = false := by decide
example : count t32 3000 = 0 := by decide
def t33 : List Band := [⟨0,some 1500⟩, ⟨1500,some 3000⟩, ⟨3000,some 5000⟩, ⟨5001,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,some 400000⟩, ⟨400000,none⟩]
example : check t33 = false := by decide
example : count t33 5000 = 0 := by decide
def t34 : List Band := [⟨0,some 1500⟩, ⟨1500,some 3000⟩, ⟨3000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,some 400000⟩, ⟨400000,none⟩]
example : check t34 = true := by decide
def t35 : List Band := [⟨0,some 1500⟩, ⟨1500,some 3000⟩, ⟨3000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,some 400000⟩, ⟨400000,none⟩]
example : check t35 = true := by decide
def t36 : List Band := [⟨0,some 1500⟩, ⟨1500,some 3000⟩, ⟨3000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,some 400000⟩, ⟨400000,none⟩]
example : check t36 = true := by decide
def t37 : List Band := [⟨0,some 1500⟩, ⟨1500,some 3000⟩, ⟨3000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,some 400000⟩, ⟨400000,none⟩]
example : check t37 = true := by decide
def t38 : List Band := [⟨0,some 1500⟩, ⟨1500,some 3000⟩, ⟨3000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,some 400000⟩, ⟨400000,none⟩]
example : check t38 = true := by decide
def t39 : List Band := [⟨0,some 1500⟩, ⟨1500,some 3000⟩, ⟨3000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,some 400000⟩, ⟨400000,none⟩]
example : check t39 = true := by decide
def t40 : List Band := [⟨0,some 1500⟩, ⟨1500,some 3000⟩, ⟨3000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,some 400000⟩, ⟨400000,none⟩]
example : check t40 = true := by decide
def t41 : List Band := [⟨0,some 1500⟩, ⟨1500,some 3000⟩, ⟨3000,some 5000⟩, ⟨5000,some 10000⟩, ⟨10000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,some 400000⟩, ⟨400000,none⟩]
example : check t41 = true := by decide
def t42 : List Band := [⟨0,some 3000⟩, ⟨3000,some 6000⟩, ⟨6000,some 10000⟩, ⟨10000,some 15000⟩, ⟨15000,some 20000⟩, ⟨20000,some 25000⟩, ⟨25000,some 30000⟩, ⟨30000,some 35000⟩, ⟨35000,some 40000⟩, ⟨40000,some 45000⟩, ⟨45000,some 50000⟩, ⟨50000,some 60000⟩, ⟨60000,some 70000⟩, ⟨70000,some 80000⟩, ⟨80000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,none⟩]
example : check t42 = true := by decide
def t43 : List Band := [⟨0,some 2999⟩, ⟨3000,some 6000⟩, ⟨6000,some 10000⟩, ⟨10000,some 15000⟩, ⟨15000,some 20000⟩, ⟨20000,some 25000⟩, ⟨25000,some 30000⟩, ⟨30000,some 35000⟩, ⟨35000,some 40000⟩, ⟨40000,some 45000⟩, ⟨45000,some 50000⟩, ⟨50000,some 60000⟩, ⟨60000,some 70000⟩, ⟨70000,some 80000⟩, ⟨80000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,none⟩]
example : check t43 = false := by decide
example : count t43 2999 = 0 := by decide
def t44 : List Band := [⟨0,some 3000⟩, ⟨3000,some 6001⟩, ⟨6000,some 10000⟩, ⟨10000,some 15000⟩, ⟨15000,some 20000⟩, ⟨20000,some 25000⟩, ⟨25000,some 30000⟩, ⟨30000,some 35000⟩, ⟨35000,some 40000⟩, ⟨40000,some 45000⟩, ⟨45000,some 50000⟩, ⟨50000,some 60000⟩, ⟨60000,some 70000⟩, ⟨70000,some 80000⟩, ⟨80000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,none⟩]
example : check t44 = false := by decide
example : count t44 6000 = 2 := by decide
def t45 : List Band := [⟨0,some 3000⟩, ⟨3000,some 6000⟩, ⟨6000,some 10001⟩, ⟨10000,some 15000⟩, ⟨15000,some 20000⟩, ⟨20000,some 25000⟩, ⟨25000,some 30000⟩, ⟨30000,some 35000⟩, ⟨35000,some 40000⟩, ⟨40000,some 45000⟩, ⟨45000,some 50000⟩, ⟨50000,some 60000⟩, ⟨60000,some 70000⟩, ⟨70000,some 80000⟩, ⟨80000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,none⟩]
example : check t45 = false := by decide
example : count t45 10000 = 2 := by decide
def t46 : List Band := [⟨0,some 3000⟩, ⟨3000,some 6000⟩, ⟨6000,some 10000⟩, ⟨10000,some 14999⟩, ⟨15000,some 20000⟩, ⟨20000,some 25000⟩, ⟨25000,some 30000⟩, ⟨30000,some 35000⟩, ⟨35000,some 40000⟩, ⟨40000,some 45000⟩, ⟨45000,some 50000⟩, ⟨50000,some 60000⟩, ⟨60000,some 70000⟩, ⟨70000,some 80000⟩, ⟨80000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,none⟩]
example : check t46 = false := by decide
example : count t46 14999 = 0 := by decide
def t47 : List Band := [⟨0,some 3000⟩, ⟨3000,some 6000⟩, ⟨6000,some 10000⟩, ⟨10000,some 15000⟩, ⟨15000,some 20001⟩, ⟨20000,some 25000⟩, ⟨25000,some 30000⟩, ⟨30000,some 35000⟩, ⟨35000,some 40000⟩, ⟨40000,some 45000⟩, ⟨45000,some 50000⟩, ⟨50000,some 60000⟩, ⟨60000,some 70000⟩, ⟨70000,some 80000⟩, ⟨80000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,none⟩]
example : check t47 = false := by decide
example : count t47 20000 = 2 := by decide
def t48 : List Band := [⟨0,some 3000⟩, ⟨3000,some 6000⟩, ⟨6000,some 10000⟩, ⟨10000,some 15000⟩, ⟨15000,some 20000⟩, ⟨20000,some 25001⟩, ⟨25000,some 30000⟩, ⟨30000,some 35000⟩, ⟨35000,some 40000⟩, ⟨40000,some 45000⟩, ⟨45000,some 50000⟩, ⟨50000,some 60000⟩, ⟨60000,some 70000⟩, ⟨70000,some 80000⟩, ⟨80000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,none⟩]
example : check t48 = false := by decide
example : count t48 25000 = 2 := by decide
def t49 : List Band := [⟨0,some 3000⟩, ⟨3000,some 6000⟩, ⟨6000,some 10000⟩, ⟨10000,some 15000⟩, ⟨15000,some 20000⟩, ⟨20000,some 25000⟩, ⟨25000,some 29999⟩, ⟨30000,some 35000⟩, ⟨35000,some 40000⟩, ⟨40000,some 45000⟩, ⟨45000,some 50000⟩, ⟨50000,some 60000⟩, ⟨60000,some 70000⟩, ⟨70000,some 80000⟩, ⟨80000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,none⟩]
example : check t49 = false := by decide
example : count t49 29999 = 0 := by decide
def t50 : List Band := [⟨0,some 3000⟩, ⟨3000,some 6000⟩, ⟨6000,some 10000⟩, ⟨10000,some 15000⟩, ⟨15000,some 20000⟩, ⟨20000,some 25000⟩, ⟨25000,some 30000⟩, ⟨30000,some 35001⟩, ⟨35000,some 40000⟩, ⟨40000,some 45000⟩, ⟨45000,some 50000⟩, ⟨50000,some 60000⟩, ⟨60000,some 70000⟩, ⟨70000,some 80000⟩, ⟨80000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,none⟩]
example : check t50 = false := by decide
example : count t50 35000 = 2 := by decide
def t51 : List Band := [⟨0,some 3000⟩, ⟨3000,some 6000⟩, ⟨6000,some 10000⟩, ⟨10000,some 15000⟩, ⟨15000,some 20000⟩, ⟨20000,some 25000⟩, ⟨25000,some 30000⟩, ⟨30000,some 35000⟩, ⟨35000,some 40001⟩, ⟨40000,some 45000⟩, ⟨45000,some 50000⟩, ⟨50000,some 60000⟩, ⟨60000,some 70000⟩, ⟨70000,some 80000⟩, ⟨80000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,none⟩]
example : check t51 = false := by decide
example : count t51 40000 = 2 := by decide
def t52 : List Band := [⟨0,some 3000⟩, ⟨3000,some 6000⟩, ⟨6000,some 10000⟩, ⟨10000,some 15000⟩, ⟨15000,some 20000⟩, ⟨20000,some 25000⟩, ⟨25000,some 30000⟩, ⟨30000,some 35000⟩, ⟨35000,some 40000⟩, ⟨40000,some 44999⟩, ⟨45000,some 50000⟩, ⟨50000,some 60000⟩, ⟨60000,some 70000⟩, ⟨70000,some 80000⟩, ⟨80000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,none⟩]
example : check t52 = false := by decide
example : count t52 44999 = 0 := by decide
def t53 : List Band := [⟨0,some 3000⟩, ⟨3000,some 6000⟩, ⟨6000,some 10000⟩, ⟨10000,some 15000⟩, ⟨15000,some 20000⟩, ⟨20000,some 25000⟩, ⟨25000,some 30000⟩, ⟨30000,some 35000⟩, ⟨35000,some 40000⟩, ⟨40000,some 45000⟩, ⟨45000,some 50001⟩, ⟨50000,some 60000⟩, ⟨60000,some 70000⟩, ⟨70000,some 80000⟩, ⟨80000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,none⟩]
example : check t53 = false := by decide
example : count t53 50000 = 2 := by decide
def t54 : List Band := [⟨0,some 3000⟩, ⟨3000,some 6000⟩, ⟨6000,some 10000⟩, ⟨10000,some 15000⟩, ⟨15000,some 20000⟩, ⟨20000,some 25000⟩, ⟨25000,some 30000⟩, ⟨30000,some 35000⟩, ⟨35000,some 40000⟩, ⟨40000,some 45000⟩, ⟨45000,some 50000⟩, ⟨50000,some 60001⟩, ⟨60000,some 70000⟩, ⟨70000,some 80000⟩, ⟨80000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,none⟩]
example : check t54 = false := by decide
example : count t54 60000 = 2 := by decide
def t55 : List Band := [⟨0,some 3000⟩, ⟨3000,some 6000⟩, ⟨6000,some 10000⟩, ⟨10000,some 15000⟩, ⟨15000,some 20000⟩, ⟨20000,some 25000⟩, ⟨25000,some 30000⟩, ⟨30000,some 35000⟩, ⟨35000,some 40000⟩, ⟨40000,some 45000⟩, ⟨45000,some 50000⟩, ⟨50000,some 60000⟩, ⟨60000,some 70000⟩, ⟨70000,some 80000⟩, ⟨80000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,none⟩]
example : check t55 = true := by decide
def t56 : List Band := [⟨0,some 3000⟩, ⟨3000,some 6000⟩, ⟨6000,some 10000⟩, ⟨10000,some 15000⟩, ⟨15000,some 20000⟩, ⟨20000,some 25000⟩, ⟨25000,some 30000⟩, ⟨30000,some 35000⟩, ⟨35000,some 40000⟩, ⟨40000,some 45000⟩, ⟨45000,some 50000⟩, ⟨50000,some 60000⟩, ⟨60000,some 70000⟩, ⟨70000,some 80000⟩, ⟨80000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,none⟩]
example : check t56 = true := by decide
def t57 : List Band := [⟨0,some 3000⟩, ⟨3000,some 6000⟩, ⟨6000,some 10000⟩, ⟨10000,some 15000⟩, ⟨15000,some 20000⟩, ⟨20000,some 25000⟩, ⟨25000,some 30000⟩, ⟨30000,some 35000⟩, ⟨35000,some 40000⟩, ⟨40000,some 45000⟩, ⟨45000,some 50000⟩, ⟨50000,some 60000⟩, ⟨60000,some 70000⟩, ⟨70000,some 80000⟩, ⟨80000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,none⟩]
example : check t57 = true := by decide
def t58 : List Band := [⟨0,some 3000⟩, ⟨3000,some 6000⟩, ⟨6000,some 10000⟩, ⟨10000,some 15000⟩, ⟨15000,some 20000⟩, ⟨20000,some 25000⟩, ⟨25000,some 30000⟩, ⟨30000,some 35000⟩, ⟨35000,some 40000⟩, ⟨40000,some 45000⟩, ⟨45000,some 50000⟩, ⟨50000,some 60000⟩, ⟨60000,some 70000⟩, ⟨70000,some 80000⟩, ⟨80000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,none⟩]
example : check t58 = true := by decide
def t59 : List Band := [⟨0,some 3000⟩, ⟨3000,some 6000⟩, ⟨6000,some 10000⟩, ⟨10000,some 15000⟩, ⟨15000,some 20000⟩, ⟨20000,some 25000⟩, ⟨25000,some 30000⟩, ⟨30000,some 35000⟩, ⟨35000,some 40000⟩, ⟨40000,some 45000⟩, ⟨45000,some 50000⟩, ⟨50000,some 60000⟩, ⟨60000,some 70000⟩, ⟨70000,some 80000⟩, ⟨80000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,none⟩]
example : check t59 = true := by decide
def t60 : List Band := [⟨0,some 3000⟩, ⟨3000,some 6000⟩, ⟨6000,some 10000⟩, ⟨10000,some 15000⟩, ⟨15000,some 20000⟩, ⟨20000,some 25000⟩, ⟨25000,some 30000⟩, ⟨30000,some 35000⟩, ⟨35000,some 40000⟩, ⟨40000,some 45000⟩, ⟨45000,some 50000⟩, ⟨50000,some 60000⟩, ⟨60000,some 70000⟩, ⟨70000,some 80000⟩, ⟨80000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,none⟩]
example : check t60 = true := by decide
def t61 : List Band := [⟨0,some 3000⟩, ⟨3000,some 6000⟩, ⟨6000,some 10000⟩, ⟨10000,some 15000⟩, ⟨15000,some 20000⟩, ⟨20000,some 25000⟩, ⟨25000,some 30000⟩, ⟨30000,some 35000⟩, ⟨35000,some 40000⟩, ⟨40000,some 45000⟩, ⟨45000,some 50000⟩, ⟨50000,some 60000⟩, ⟨60000,some 70000⟩, ⟨70000,some 80000⟩, ⟨80000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,none⟩]
example : check t61 = true := by decide
def t62 : List Band := [⟨0,some 3000⟩, ⟨3000,some 6000⟩, ⟨6000,some 10000⟩, ⟨10000,some 15000⟩, ⟨15000,some 20000⟩, ⟨20000,some 25000⟩, ⟨25000,some 30000⟩, ⟨30000,some 35000⟩, ⟨35000,some 40000⟩, ⟨40000,some 45000⟩, ⟨45000,some 50000⟩, ⟨50000,some 60000⟩, ⟨60000,some 70000⟩, ⟨70000,some 80000⟩, ⟨80000,some 100000⟩, ⟨100000,some 200000⟩, ⟨200000,none⟩]
example : check t62 = true := by decide
def t63 : List Band := [⟨0,some 5000⟩, ⟨5000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 250000⟩, ⟨250000,some 500000⟩, ⟨500000,none⟩]
example : check t63 = true := by decide
def t64 : List Band := [⟨0,some 4999⟩, ⟨5000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 250000⟩, ⟨250000,some 500000⟩, ⟨500000,none⟩]
example : check t64 = false := by decide
example : count t64 4999 = 0 := by decide
def t65 : List Band := [⟨0,some 5000⟩, ⟨5000,some 20001⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 250000⟩, ⟨250000,some 500000⟩, ⟨500000,none⟩]
example : check t65 = false := by decide
example : count t65 20000 = 2 := by decide
def t66 : List Band := [⟨0,some 5000⟩, ⟨5000,some 20000⟩, ⟨20000,some 50001⟩, ⟨50000,some 100000⟩, ⟨100000,some 250000⟩, ⟨250000,some 500000⟩, ⟨500000,none⟩]
example : check t66 = false := by decide
example : count t66 50000 = 2 := by decide
def t67 : List Band := [⟨0,some 5000⟩, ⟨5000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 99999⟩, ⟨100000,some 250000⟩, ⟨250000,some 500000⟩, ⟨500000,none⟩]
example : check t67 = false := by decide
example : count t67 99999 = 0 := by decide
def t68 : List Band := [⟨0,some 5000⟩, ⟨5000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 250001⟩, ⟨250000,some 500000⟩, ⟨500000,none⟩]
example : check t68 = false := by decide
example : count t68 250000 = 2 := by decide
def t69 : List Band := [⟨0,some 5000⟩, ⟨5000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 250000⟩, ⟨250000,some 500001⟩, ⟨500000,none⟩]
example : check t69 = false := by decide
example : count t69 500000 = 2 := by decide
def t70 : List Band := [⟨0,some 5000⟩, ⟨4999,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 250000⟩, ⟨250000,some 500000⟩, ⟨500000,none⟩]
example : check t70 = false := by decide
example : count t70 4999 = 2 := by decide
def t71 : List Band := [⟨0,some 5000⟩, ⟨5000,some 20000⟩, ⟨20001,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 250000⟩, ⟨250000,some 500000⟩, ⟨500000,none⟩]
example : check t71 = false := by decide
example : count t71 20000 = 0 := by decide
def t72 : List Band := [⟨0,some 5000⟩, ⟨5000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50001,some 100000⟩, ⟨100000,some 250000⟩, ⟨250000,some 500000⟩, ⟨500000,none⟩]
example : check t72 = false := by decide
example : count t72 50000 = 0 := by decide
def t73 : List Band := [⟨0,some 5000⟩, ⟨5000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨99999,some 250000⟩, ⟨250000,some 500000⟩, ⟨500000,none⟩]
example : check t73 = false := by decide
example : count t73 99999 = 2 := by decide
def t74 : List Band := [⟨0,some 5000⟩, ⟨5000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 250000⟩, ⟨250001,some 500000⟩, ⟨500000,none⟩]
example : check t74 = false := by decide
example : count t74 250000 = 0 := by decide
def t75 : List Band := [⟨0,some 5000⟩, ⟨5000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 250000⟩, ⟨250000,some 500000⟩, ⟨500001,none⟩]
example : check t75 = false := by decide
example : count t75 500000 = 0 := by decide
def t76 : List Band := [⟨0,some 5000⟩, ⟨5000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 250000⟩, ⟨250000,some 500000⟩, ⟨500000,none⟩]
example : check t76 = true := by decide
def t77 : List Band := [⟨0,some 5000⟩, ⟨5000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 250000⟩, ⟨250000,some 500000⟩, ⟨500000,none⟩]
example : check t77 = true := by decide
def t78 : List Band := [⟨0,some 5000⟩, ⟨5000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 250000⟩, ⟨250000,some 500000⟩, ⟨500000,none⟩]
example : check t78 = true := by decide
def t79 : List Band := [⟨0,some 5000⟩, ⟨5000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 250000⟩, ⟨250000,some 500000⟩, ⟨500000,none⟩]
example : check t79 = true := by decide
def t80 : List Band := [⟨0,some 5000⟩, ⟨5000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 250000⟩, ⟨250000,some 500000⟩, ⟨500000,none⟩]
example : check t80 = true := by decide
def t81 : List Band := [⟨0,some 5000⟩, ⟨5000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 250000⟩, ⟨250000,some 500000⟩, ⟨500000,none⟩]
example : check t81 = true := by decide
def t82 : List Band := [⟨0,some 5000⟩, ⟨5000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 250000⟩, ⟨250000,some 500000⟩, ⟨500000,none⟩]
example : check t82 = true := by decide
def t83 : List Band := [⟨0,some 5000⟩, ⟨5000,some 20000⟩, ⟨20000,some 50000⟩, ⟨50000,some 100000⟩, ⟨100000,some 250000⟩, ⟨250000,some 500000⟩, ⟨500000,none⟩]
example : check t83 = true := by decide
def t84 : List Band := [⟨0,some 99⟩, ⟨99,some 499⟩, ⟨499,some 1499⟩, ⟨1499,some 2499⟩, ⟨2499,some 3499⟩, ⟨3499,some 4999⟩, ⟨4999,some 9999⟩, ⟨9999,some 19999⟩, ⟨19999,some 29999⟩, ⟨29999,some 39999⟩, ⟨39999,some 49999⟩, ⟨49999,some 59999⟩, ⟨59999,some 79999⟩, ⟨79999,some 99999⟩, ⟨99999,some 149999⟩, ⟨149999,some 199999⟩, ⟨199999,some 249999⟩, ⟨249999,some 299999⟩, ⟨299999,none⟩]
example : check t84 = true := by decide
def t85 : List Band := [⟨0,some 98⟩, ⟨99,some 499⟩, ⟨499,some 1499⟩, ⟨1499,some 2499⟩, ⟨2499,some 3499⟩, ⟨3499,some 4999⟩, ⟨4999,some 9999⟩, ⟨9999,some 19999⟩, ⟨19999,some 29999⟩, ⟨29999,some 39999⟩, ⟨39999,some 49999⟩, ⟨49999,some 59999⟩, ⟨59999,some 79999⟩, ⟨79999,some 99999⟩, ⟨99999,some 149999⟩, ⟨149999,some 199999⟩, ⟨199999,some 249999⟩, ⟨249999,some 299999⟩, ⟨299999,none⟩]
example : check t85 = false := by decide
example : count t85 98 = 0 := by decide
def t86 : List Band := [⟨0,some 99⟩, ⟨99,some 500⟩, ⟨499,some 1499⟩, ⟨1499,some 2499⟩, ⟨2499,some 3499⟩, ⟨3499,some 4999⟩, ⟨4999,some 9999⟩, ⟨9999,some 19999⟩, ⟨19999,some 29999⟩, ⟨29999,some 39999⟩, ⟨39999,some 49999⟩, ⟨49999,some 59999⟩, ⟨59999,some 79999⟩, ⟨79999,some 99999⟩, ⟨99999,some 149999⟩, ⟨149999,some 199999⟩, ⟨199999,some 249999⟩, ⟨249999,some 299999⟩, ⟨299999,none⟩]
example : check t86 = false := by decide
example : count t86 499 = 2 := by decide
def t87 : List Band := [⟨0,some 99⟩, ⟨99,some 499⟩, ⟨499,some 1500⟩, ⟨1499,some 2499⟩, ⟨2499,some 3499⟩, ⟨3499,some 4999⟩, ⟨4999,some 9999⟩, ⟨9999,some 19999⟩, ⟨19999,some 29999⟩, ⟨29999,some 39999⟩, ⟨39999,some 49999⟩, ⟨49999,some 59999⟩, ⟨59999,some 79999⟩, ⟨79999,some 99999⟩, ⟨99999,some 149999⟩, ⟨149999,some 199999⟩, ⟨199999,some 249999⟩, ⟨249999,some 299999⟩, ⟨299999,none⟩]
example : check t87 = false := by decide
example : count t87 1499 = 2 := by decide
def t88 : List Band := [⟨0,some 99⟩, ⟨99,some 499⟩, ⟨499,some 1499⟩, ⟨1499,some 2498⟩, ⟨2499,some 3499⟩, ⟨3499,some 4999⟩, ⟨4999,some 9999⟩, ⟨9999,some 19999⟩, ⟨19999,some 29999⟩, ⟨29999,some 39999⟩, ⟨39999,some 49999⟩, ⟨49999,some 59999⟩, ⟨59999,some 79999⟩, ⟨79999,some 99999⟩, ⟨99999,some 149999⟩, ⟨149999,some 199999⟩, ⟨199999,some 249999⟩, ⟨249999,some 299999⟩, ⟨299999,none⟩]
example : check t88 = false := by decide
example : count t88 2498 = 0 := by decide
def t89 : List Band := [⟨0,some 99⟩, ⟨99,some 499⟩, ⟨499,some 1499⟩, ⟨1499,some 2499⟩, ⟨2499,some 3500⟩, ⟨3499,some 4999⟩, ⟨4999,some 9999⟩, ⟨9999,some 19999⟩, ⟨19999,some 29999⟩, ⟨29999,some 39999⟩, ⟨39999,some 49999⟩, ⟨49999,some 59999⟩, ⟨59999,some 79999⟩, ⟨79999,some 99999⟩, ⟨99999,some 149999⟩, ⟨149999,some 199999⟩, ⟨199999,some 249999⟩, ⟨249999,some 299999⟩, ⟨299999,none⟩]
example : check t89 = false := by decide
example : count t89 3499 = 2 := by decide
def t90 : List Band := [⟨0,some 99⟩, ⟨99,some 499⟩, ⟨499,some 1499⟩, ⟨1499,some 2499⟩, ⟨2499,some 3499⟩, ⟨3499,some 5000⟩, ⟨4999,some 9999⟩, ⟨9999,some 19999⟩, ⟨19999,some 29999⟩, ⟨29999,some 39999⟩, ⟨39999,some 49999⟩, ⟨49999,some 59999⟩, ⟨59999,some 79999⟩, ⟨79999,some 99999⟩, ⟨99999,some 149999⟩, ⟨149999,some 199999⟩, ⟨199999,some 249999⟩, ⟨249999,some 299999⟩, ⟨299999,none⟩]
example : check t90 = false := by decide
example : count t90 4999 = 2 := by decide
def t91 : List Band := [⟨0,some 99⟩, ⟨99,some 499⟩, ⟨499,some 1499⟩, ⟨1499,some 2499⟩, ⟨2499,some 3499⟩, ⟨3499,some 4999⟩, ⟨4999,some 9998⟩, ⟨9999,some 19999⟩, ⟨19999,some 29999⟩, ⟨29999,some 39999⟩, ⟨39999,some 49999⟩, ⟨49999,some 59999⟩, ⟨59999,some 79999⟩, ⟨79999,some 99999⟩, ⟨99999,some 149999⟩, ⟨149999,some 199999⟩, ⟨199999,some 249999⟩, ⟨249999,some 299999⟩, ⟨299999,none⟩]
example : check t91 = false := by decide
example : count t91 9998 = 0 := by decide
def t92 : List Band := [⟨0,some 99⟩, ⟨99,some 499⟩, ⟨499,some 1499⟩, ⟨1499,some 2499⟩, ⟨2499,some 3499⟩, ⟨3499,some 4999⟩, ⟨4999,some 9999⟩, ⟨9999,some 20000⟩, ⟨19999,some 29999⟩, ⟨29999,some 39999⟩, ⟨39999,some 49999⟩, ⟨49999,some 59999⟩, ⟨59999,some 79999⟩, ⟨79999,some 99999⟩, ⟨99999,some 149999⟩, ⟨149999,some 199999⟩, ⟨199999,some 249999⟩, ⟨249999,some 299999⟩, ⟨299999,none⟩]
example : check t92 = false := by decide
example : count t92 19999 = 2 := by decide
def t93 : List Band := [⟨0,some 99⟩, ⟨99,some 499⟩, ⟨499,some 1499⟩, ⟨1499,some 2499⟩, ⟨2499,some 3499⟩, ⟨3499,some 4999⟩, ⟨4999,some 9999⟩, ⟨9999,some 19999⟩, ⟨19999,some 30000⟩, ⟨29999,some 39999⟩, ⟨39999,some 49999⟩, ⟨49999,some 59999⟩, ⟨59999,some 79999⟩, ⟨79999,some 99999⟩, ⟨99999,some 149999⟩, ⟨149999,some 199999⟩, ⟨199999,some 249999⟩, ⟨249999,some 299999⟩, ⟨299999,none⟩]
example : check t93 = false := by decide
example : count t93 29999 = 2 := by decide
def t94 : List Band := [⟨0,some 99⟩, ⟨99,some 499⟩, ⟨499,some 1499⟩, ⟨1499,some 2499⟩, ⟨2499,some 3499⟩, ⟨3499,some 4999⟩, ⟨4999,some 9999⟩, ⟨9999,some 19999⟩, ⟨19999,some 29999⟩, ⟨29999,some 39998⟩, ⟨39999,some 49999⟩, ⟨49999,some 59999⟩, ⟨59999,some 79999⟩, ⟨79999,some 99999⟩, ⟨99999,some 149999⟩, ⟨149999,some 199999⟩, ⟨199999,some 249999⟩, ⟨249999,some 299999⟩, ⟨299999,none⟩]
example : check t94 = false := by decide
example : count t94 39998 = 0 := by decide
def t95 : List Band := [⟨0,some 99⟩, ⟨99,some 499⟩, ⟨499,some 1499⟩, ⟨1499,some 2499⟩, ⟨2499,some 3499⟩, ⟨3499,some 4999⟩, ⟨4999,some 9999⟩, ⟨9999,some 19999⟩, ⟨19999,some 29999⟩, ⟨29999,some 39999⟩, ⟨39999,some 50000⟩, ⟨49999,some 59999⟩, ⟨59999,some 79999⟩, ⟨79999,some 99999⟩, ⟨99999,some 149999⟩, ⟨149999,some 199999⟩, ⟨199999,some 249999⟩, ⟨249999,some 299999⟩, ⟨299999,none⟩]
example : check t95 = false := by decide
example : count t95 49999 = 2 := by decide
def t96 : List Band := [⟨0,some 99⟩, ⟨99,some 499⟩, ⟨499,some 1499⟩, ⟨1499,some 2499⟩, ⟨2499,some 3499⟩, ⟨3499,some 4999⟩, ⟨4999,some 9999⟩, ⟨9999,some 19999⟩, ⟨19999,some 29999⟩, ⟨29999,some 39999⟩, ⟨39999,some 49999⟩, ⟨49999,some 60000⟩, ⟨59999,some 79999⟩, ⟨79999,some 99999⟩, ⟨99999,some 149999⟩, ⟨149999,some 199999⟩, ⟨199999,some 249999⟩, ⟨249999,some 299999⟩, ⟨299999,none⟩]
example : check t96 = false := by decide
example : count t96 59999 = 2 := by decide
def t97 : List Band := [⟨0,some 99⟩, ⟨99,some 499⟩, ⟨499,some 1499⟩, ⟨1499,some 2499⟩, ⟨2499,some 3499⟩, ⟨3499,some 4999⟩, ⟨4999,some 9999⟩, ⟨9999,some 19999⟩, ⟨19999,some 29999⟩, ⟨29999,some 39999⟩, ⟨39999,some 49999⟩, ⟨49999,some 59999⟩, ⟨59999,some 79999⟩, ⟨79999,some 99999⟩, ⟨99999,some 149999⟩, ⟨149999,some 199999⟩, ⟨199999,some 249999⟩, ⟨249999,some 299999⟩, ⟨299999,none⟩]
example : check t97 = true := by decide
def t98 : List Band := [⟨0,some 99⟩, ⟨99,some 499⟩, ⟨499,some 1499⟩, ⟨1499,some 2499⟩, ⟨2499,some 3499⟩, ⟨3499,some 4999⟩, ⟨4999,some 9999⟩, ⟨9999,some 19999⟩, ⟨19999,some 29999⟩, ⟨29999,some 39999⟩, ⟨39999,some 49999⟩, ⟨49999,some 59999⟩, ⟨59999,some 79999⟩, ⟨79999,some 99999⟩, ⟨99999,some 149999⟩, ⟨149999,some 199999⟩, ⟨199999,some 249999⟩, ⟨249999,some 299999⟩, ⟨299999,none⟩]
example : check t98 = true := by decide
def t99 : List Band := [⟨0,some 99⟩, ⟨99,some 499⟩, ⟨499,some 1499⟩, ⟨1499,some 2499⟩, ⟨2499,some 3499⟩, ⟨3499,some 4999⟩, ⟨4999,some 9999⟩, ⟨9999,some 19999⟩, ⟨19999,some 29999⟩, ⟨29999,some 39999⟩, ⟨39999,some 49999⟩, ⟨49999,some 59999⟩, ⟨59999,some 79999⟩, ⟨79999,some 99999⟩, ⟨99999,some 149999⟩, ⟨149999,some 199999⟩, ⟨199999,some 249999⟩, ⟨249999,some 299999⟩, ⟨299999,none⟩]
example : check t99 = true := by decide
def t100 : List Band := [⟨0,some 99⟩, ⟨99,some 499⟩, ⟨499,some 1499⟩, ⟨1499,some 2499⟩, ⟨2499,some 3499⟩, ⟨3499,some 4999⟩, ⟨4999,some 9999⟩, ⟨9999,some 19999⟩, ⟨19999,some 29999⟩, ⟨29999,some 39999⟩, ⟨39999,some 49999⟩, ⟨49999,some 59999⟩, ⟨59999,some 79999⟩, ⟨79999,some 99999⟩, ⟨99999,some 149999⟩, ⟨149999,some 199999⟩, ⟨199999,some 249999⟩, ⟨249999,some 299999⟩, ⟨299999,none⟩]
example : check t100 = true := by decide
def t101 : List Band := [⟨0,some 99⟩, ⟨99,some 499⟩, ⟨499,some 1499⟩, ⟨1499,some 2499⟩, ⟨2499,some 3499⟩, ⟨3499,some 4999⟩, ⟨4999,some 9999⟩, ⟨9999,some 19999⟩, ⟨19999,some 29999⟩, ⟨29999,some 39999⟩, ⟨39999,some 49999⟩, ⟨49999,some 59999⟩, ⟨59999,some 79999⟩, ⟨79999,some 99999⟩, ⟨99999,some 149999⟩, ⟨149999,some 199999⟩, ⟨199999,some 249999⟩, ⟨249999,some 299999⟩, ⟨299999,none⟩]
example : check t101 = true := by decide
def t102 : List Band := [⟨0,some 99⟩, ⟨99,some 499⟩, ⟨499,some 1499⟩, ⟨1499,some 2499⟩, ⟨2499,some 3499⟩, ⟨3499,some 4999⟩, ⟨4999,some 9999⟩, ⟨9999,some 19999⟩, ⟨19999,some 29999⟩, ⟨29999,some 39999⟩, ⟨39999,some 49999⟩, ⟨49999,some 59999⟩, ⟨59999,some 79999⟩, ⟨79999,some 99999⟩, ⟨99999,some 149999⟩, ⟨149999,some 199999⟩, ⟨199999,some 249999⟩, ⟨249999,some 299999⟩, ⟨299999,none⟩]
example : check t102 = true := by decide
def t103 : List Band := [⟨0,some 99⟩, ⟨99,some 499⟩, ⟨499,some 1499⟩, ⟨1499,some 2499⟩, ⟨2499,some 3499⟩, ⟨3499,some 4999⟩, ⟨4999,some 9999⟩, ⟨9999,some 19999⟩, ⟨19999,some 29999⟩, ⟨29999,some 39999⟩, ⟨39999,some 49999⟩, ⟨49999,some 59999⟩, ⟨59999,some 79999⟩, ⟨79999,some 99999⟩, ⟨99999,some 149999⟩, ⟨149999,some 199999⟩, ⟨199999,some 249999⟩, ⟨249999,some 299999⟩, ⟨299999,none⟩]
example : check t103 = true := by decide
def t104 : List Band := [⟨0,some 99⟩, ⟨99,some 499⟩, ⟨499,some 1499⟩, ⟨1499,some 2499⟩, ⟨2499,some 3499⟩, ⟨3499,some 4999⟩, ⟨4999,some 9999⟩, ⟨9999,some 19999⟩, ⟨19999,some 29999⟩, ⟨29999,some 39999⟩, ⟨39999,some 49999⟩, ⟨49999,some 59999⟩, ⟨59999,some 79999⟩, ⟨79999,some 99999⟩, ⟨99999,some 149999⟩, ⟨149999,some 199999⟩, ⟨199999,some 249999⟩, ⟨249999,some 299999⟩, ⟨299999,none⟩]
example : check t104 = true := by decide
def b105 (k : Nat) : List Band := [⟨0,some 100000⟩, ⟨k-1,some 300000⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000000⟩, ⟨8000001,none⟩]
def r105 : List Band := [⟨0,some 100000⟩, ⟨100000,some 300000⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000000⟩, ⟨8000000,none⟩]
example : ∀ k, count (b105 k) 8000000 = 0 := by intro k; simp [count, b105, covers]
example (k : Nat) : check (b105 k) ≠ true := by
  intro h
  have a := (exactCover _).mp h 8000000
  simp [count, b105, covers] at a
example : check r105 = true := by decide
def b106 (k : Nat) : List Band := [⟨0,some 100001⟩, ⟨k-1,some 300000⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000000⟩, ⟨8000001,none⟩]
def r106 : List Band := [⟨0,some 100001⟩, ⟨100000,some 300000⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000000⟩, ⟨8000000,none⟩]
example : ∀ k, count (b106 k) 8000000 = 0 := by intro k; simp [count, b106, covers]
example (k : Nat) : check (b106 k) ≠ true := by
  intro h
  have a := (exactCover _).mp h 8000000
  simp [count, b106, covers] at a
example : check r106 = false := by decide
def b107 (k : Nat) : List Band := [⟨0,some 100000⟩, ⟨k-1,some 300000⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000000⟩, ⟨8000001,none⟩]
def r107 : List Band := [⟨0,some 100000⟩, ⟨100000,some 300000⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000000⟩, ⟨8000000,none⟩]
example : ∀ k, count (b107 k) 8000000 = 0 := by intro k; simp [count, b107, covers]
example (k : Nat) : check (b107 k) ≠ true := by
  intro h
  have a := (exactCover _).mp h 8000000
  simp [count, b107, covers] at a
example : check r107 = true := by decide
def b108 (k : Nat) : List Band := [⟨0,some 100000⟩, ⟨k-1,some 300001⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000000⟩, ⟨8000001,none⟩]
def r108 : List Band := [⟨0,some 100000⟩, ⟨100000,some 300001⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000000⟩, ⟨8000000,none⟩]
example : ∀ k, count (b108 k) 8000000 = 0 := by intro k; simp [count, b108, covers]
example (k : Nat) : check (b108 k) ≠ true := by
  intro h
  have a := (exactCover _).mp h 100000
  have b := (exactCover _).mp h 300000
  by_cases w : k-1 ≤ 100000
  · have g : k-1 ≤ 300000 := by omega
    simp [count,b108,covers,g] at b
  · simp [count,b108,covers,w] at a
example : check r108 = false := by decide
def b109 (k : Nat) : List Band := [⟨0,some 100000⟩, ⟨k-1,some 300000⟩, ⟨299999,some 500000⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000000⟩, ⟨8000001,none⟩]
def r109 : List Band := [⟨0,some 100000⟩, ⟨100000,some 300000⟩, ⟨299999,some 500000⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000000⟩, ⟨8000000,none⟩]
example : ∀ k, count (b109 k) 8000000 = 0 := by intro k; simp [count, b109, covers]
example (k : Nat) : check (b109 k) ≠ true := by
  intro h
  have a := (exactCover _).mp h 100000
  have b := (exactCover _).mp h 299999
  by_cases w : k-1 ≤ 100000
  · have g : k-1 ≤ 299999 := by omega
    simp [count,b109,covers,g] at b
  · simp [count,b109,covers,w] at a
example : check r109 = false := by decide
def b110 (k : Nat) : List Band := [⟨0,some 100000⟩, ⟨k-1,some 300000⟩, ⟨300000,some 500001⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000000⟩, ⟨8000001,none⟩]
def r110 : List Band := [⟨0,some 100000⟩, ⟨100000,some 300000⟩, ⟨300000,some 500001⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000000⟩, ⟨8000000,none⟩]
example : ∀ k, count (b110 k) 8000000 = 0 := by intro k; simp [count, b110, covers]
example (k : Nat) : check (b110 k) ≠ true := by
  intro h
  have a := (exactCover _).mp h 500000
  simp [count, b110, covers] at a
example : check r110 = false := by decide
def b111 (k : Nat) : List Band := [⟨0,some 100000⟩, ⟨k-1,some 300000⟩, ⟨300000,some 500000⟩, ⟨499999,some 3000000⟩, ⟨3000000,some 8000000⟩, ⟨8000001,none⟩]
def r111 : List Band := [⟨0,some 100000⟩, ⟨100000,some 300000⟩, ⟨300000,some 500000⟩, ⟨499999,some 3000000⟩, ⟨3000000,some 8000000⟩, ⟨8000000,none⟩]
example : ∀ k, count (b111 k) 8000000 = 0 := by intro k; simp [count, b111, covers]
example (k : Nat) : check (b111 k) ≠ true := by
  intro h
  have a := (exactCover _).mp h 499999
  simp [count, b111, covers] at a
example : check r111 = false := by decide
def b112 (k : Nat) : List Band := [⟨0,some 100000⟩, ⟨k-1,some 300000⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000001⟩, ⟨3000000,some 8000000⟩, ⟨8000001,none⟩]
def r112 : List Band := [⟨0,some 100000⟩, ⟨100000,some 300000⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000001⟩, ⟨3000000,some 8000000⟩, ⟨8000000,none⟩]
example : ∀ k, count (b112 k) 8000000 = 0 := by intro k; simp [count, b112, covers]
example (k : Nat) : check (b112 k) ≠ true := by
  intro h
  have a := (exactCover _).mp h 3000000
  simp [count, b112, covers] at a
example : check r112 = false := by decide
def b113 (k : Nat) : List Band := [⟨0,some 100000⟩, ⟨k-1,some 300000⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000000⟩, ⟨2999999,some 8000000⟩, ⟨8000001,none⟩]
def r113 : List Band := [⟨0,some 100000⟩, ⟨100000,some 300000⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000000⟩, ⟨2999999,some 8000000⟩, ⟨8000000,none⟩]
example : ∀ k, count (b113 k) 8000000 = 0 := by intro k; simp [count, b113, covers]
example (k : Nat) : check (b113 k) ≠ true := by
  intro h
  have a := (exactCover _).mp h 2999999
  simp [count, b113, covers] at a
example : check r113 = false := by decide
def b114 (k : Nat) : List Band := [⟨0,some 100000⟩, ⟨k-1,some 300000⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000001⟩, ⟨8000001,none⟩]
def r114 : List Band := [⟨0,some 100000⟩, ⟨100000,some 300000⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000001⟩, ⟨8000000,none⟩]
example : count (b114 100001) 8000000 ≠ 0 := by decide
example : check (b114 100001) = true := by decide
example : check r114 = false := by decide
def b115 (k : Nat) : List Band := [⟨0,some 100000⟩, ⟨k-1,some 300000⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000002⟩, ⟨8000001,none⟩]
def r115 : List Band := [⟨0,some 100000⟩, ⟨100000,some 300000⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000002⟩, ⟨8000000,none⟩]
example : count (b115 100001) 8000000 ≠ 0 := by decide
example (k : Nat) : check (b115 k) ≠ true := by
  intro h
  have a := (exactCover _).mp h 8000001
  simp [count, b115, covers] at a
example : check r115 = false := by decide
def b116 (k : Nat) : List Band := [⟨0,some 100000⟩, ⟨k-1,some 300000⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000003⟩, ⟨8000001,none⟩]
def r116 : List Band := [⟨0,some 100000⟩, ⟨100000,some 300000⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000003⟩, ⟨8000000,none⟩]
example : count (b116 100001) 8000000 ≠ 0 := by decide
example (k : Nat) : check (b116 k) ≠ true := by
  intro h
  have a := (exactCover _).mp h 8000002
  simp [count, b116, covers] at a
example : check r116 = false := by decide
def b117 (k : Nat) : List Band := [⟨0,some 100000⟩, ⟨k-1,some 300000⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000004⟩, ⟨8000001,none⟩]
def r117 : List Band := [⟨0,some 100000⟩, ⟨100000,some 300000⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000004⟩, ⟨8000000,none⟩]
example : count (b117 100001) 8000000 ≠ 0 := by decide
example (k : Nat) : check (b117 k) ≠ true := by
  intro h
  have a := (exactCover _).mp h 8000003
  simp [count, b117, covers] at a
example : check r117 = false := by decide
def b118 (k : Nat) : List Band := [⟨0,some 100000⟩, ⟨k-1,some 300000⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000005⟩, ⟨8000001,none⟩]
def r118 : List Band := [⟨0,some 100000⟩, ⟨100000,some 300000⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000005⟩, ⟨8000000,none⟩]
example : count (b118 100001) 8000000 ≠ 0 := by decide
example (k : Nat) : check (b118 k) ≠ true := by
  intro h
  have a := (exactCover _).mp h 8000004
  simp [count, b118, covers] at a
example : check r118 = false := by decide
def b119 (k : Nat) : List Band := [⟨0,some 100000⟩, ⟨k-1,some 300000⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000006⟩, ⟨8000001,none⟩]
def r119 : List Band := [⟨0,some 100000⟩, ⟨100000,some 300000⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000006⟩, ⟨8000000,none⟩]
example : count (b119 100001) 8000000 ≠ 0 := by decide
example (k : Nat) : check (b119 k) ≠ true := by
  intro h
  have a := (exactCover _).mp h 8000005
  simp [count, b119, covers] at a
example : check r119 = false := by decide
def b120 (k : Nat) : List Band := [⟨0,some 100000⟩, ⟨k-1,some 300000⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000000⟩, ⟨8000000,none⟩]
def r120 : List Band := [⟨0,some 100000⟩, ⟨100000,some 300000⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000000⟩, ⟨7999999,none⟩]
example : count (b120 100001) 8000000 ≠ 0 := by decide
example : check (b120 100001) = true := by decide
example : check r120 = false := by decide
def b121 (k : Nat) : List Band := [⟨0,some 100000⟩, ⟨k-1,some 300000⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000000⟩, ⟨8000002,none⟩]
def r121 : List Band := [⟨0,some 100000⟩, ⟨100000,some 300000⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000000⟩, ⟨8000001,none⟩]
example : ∀ k, count (b121 k) 8000000 = 0 := by intro k; simp [count, b121, covers]
example (k : Nat) : check (b121 k) ≠ true := by
  intro h
  have a := (exactCover _).mp h 8000000
  simp [count, b121, covers] at a
example : check r121 = false := by decide
def b122 (k : Nat) : List Band := [⟨0,some 100000⟩, ⟨k-1,some 300000⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000000⟩, ⟨8000003,none⟩]
def r122 : List Band := [⟨0,some 100000⟩, ⟨100000,some 300000⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000000⟩, ⟨8000002,none⟩]
example : ∀ k, count (b122 k) 8000000 = 0 := by intro k; simp [count, b122, covers]
example (k : Nat) : check (b122 k) ≠ true := by
  intro h
  have a := (exactCover _).mp h 8000000
  simp [count, b122, covers] at a
example : check r122 = false := by decide
def b123 (k : Nat) : List Band := [⟨0,some 100000⟩, ⟨k-1,some 300000⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000000⟩, ⟨8000004,none⟩]
def r123 : List Band := [⟨0,some 100000⟩, ⟨100000,some 300000⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000000⟩, ⟨8000003,none⟩]
example : ∀ k, count (b123 k) 8000000 = 0 := by intro k; simp [count, b123, covers]
example (k : Nat) : check (b123 k) ≠ true := by
  intro h
  have a := (exactCover _).mp h 8000000
  simp [count, b123, covers] at a
example : check r123 = false := by decide
def b124 (k : Nat) : List Band := [⟨0,some 100000⟩, ⟨k-1,some 300000⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000000⟩, ⟨8000005,none⟩]
def r124 : List Band := [⟨0,some 100000⟩, ⟨100000,some 300000⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000000⟩, ⟨8000004,none⟩]
example : ∀ k, count (b124 k) 8000000 = 0 := by intro k; simp [count, b124, covers]
example (k : Nat) : check (b124 k) ≠ true := by
  intro h
  have a := (exactCover _).mp h 8000000
  simp [count, b124, covers] at a
example : check r124 = false := by decide
def b125 (k : Nat) : List Band := [⟨0,some 100000⟩, ⟨k-1,some 300000⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000000⟩, ⟨8000006,none⟩]
def r125 : List Band := [⟨0,some 100000⟩, ⟨100000,some 300000⟩, ⟨300000,some 500000⟩, ⟨500000,some 3000000⟩, ⟨3000000,some 8000000⟩, ⟨8000005,none⟩]
example : ∀ k, count (b125 k) 8000000 = 0 := by intro k; simp [count, b125, covers]
example (k : Nat) : check (b125 k) ≠ true := by
  intro h
  have a := (exactCover _).mp h 8000000
  simp [count, b125, covers] at a
example : check r125 = false := by decide
def a126 (d : Nat) :=
  let n := 25 + (d + 99999)/100000
  if d = 0 then 25 else if n % 2 = 0 then n+1 else n
example : a126 0 = 25 := by decide
example (d : Nat) : a126 d = 25 + 2*((d+199999)/200000) := by unfold a126; dsimp only; repeat' first | omega | split
example (d : Nat) : a126 (d+1) = a126 d + (if d % 200000 = 0 then 2 else 0) := by unfold a126; dsimp only; repeat' first | omega | split
def a127 (d : Nat) :=
  let n := 25 + (d + 99999)/100000
  if d = 0 then 25 else if n % 2 = 0 then n+1 else n
example : a127 0 = 25 := by decide
example (d : Nat) : a127 d = 25 + 2*((d+199999)/200000) := by unfold a127; dsimp only; repeat' first | omega | split
example (d : Nat) : a127 (d+1) = a127 d + (if d % 200000 = 0 then 2 else 0) := by unfold a127; dsimp only; repeat' first | omega | split
def a128 (d : Nat) :=
  let n := 25 + (d + 99999)/100000
  if d = 0 then 25 else if n % 2 = 0 then n+1 else n
example : a128 0 = 25 := by decide
example (d : Nat) : a128 d = 25 + 2*((d+199999)/200000) := by unfold a128; dsimp only; repeat' first | omega | split
example (d : Nat) : a128 (d+1) = a128 d + (if d % 200000 = 0 then 2 else 0) := by unfold a128; dsimp only; repeat' first | omega | split
def a129 (d : Nat) :=
  let n := 25 + (d + 99999)/100000
  if d = 0 then 25 else if n % 2 = 0 then n+1 else n
example : a129 0 = 25 := by decide
example (d : Nat) : a129 d = 25 + 2*((d+199999)/200000) := by unfold a129; dsimp only; repeat' first | omega | split
example (d : Nat) : a129 (d+1) = a129 d + (if d % 200000 = 0 then 2 else 0) := by unfold a129; dsimp only; repeat' first | omega | split
def a130 (d : Nat) :=
  let n := 25 + (d + 99999)/100000
  if d = 0 then 25 else if n % 2 = 0 then n+1 else n
example : a130 0 = 25 := by decide
example (d : Nat) : a130 d = 25 + 2*((d+199999)/200000) := by unfold a130; dsimp only; repeat' first | omega | split
example (d : Nat) : a130 (d+1) = a130 d + (if d % 200000 = 0 then 2 else 0) := by unfold a130; dsimp only; repeat' first | omega | split
def a131 (d : Nat) :=
  let n := 25 + (d + 99999)/100000
  if d = 0 then 25 else if n % 2 = 0 then n+1 else n
example : a131 0 = 25 := by decide
example (d : Nat) : a131 d = 25 + 2*((d+199999)/200000) := by unfold a131; dsimp only; repeat' first | omega | split
example (d : Nat) : a131 (d+1) = a131 d + (if d % 200000 = 0 then 2 else 0) := by unfold a131; dsimp only; repeat' first | omega | split
def a132 (d : Nat) :=
  let n := 25 + (d + 99999)/100000
  if d = 0 then 25 else if n % 2 = 0 then n+1 else n
example : a132 0 = 25 := by decide
example (d : Nat) : a132 d = 25 + 2*((d+199999)/200000) := by unfold a132; dsimp only; repeat' first | omega | split
example (d : Nat) : a132 (d+1) = a132 d + (if d % 200000 = 0 then 2 else 0) := by unfold a132; dsimp only; repeat' first | omega | split
def a133 (d : Nat) :=
  let n := 25 + (d + 99999)/100000
  if d = 0 then 25 else if n % 2 = 0 then n+1 else n
example : a133 0 = 25 := by decide
example (d : Nat) : a133 d = 25 + 2*((d+199999)/200000) := by unfold a133; dsimp only; repeat' first | omega | split
example (d : Nat) : a133 (d+1) = a133 d + (if d % 200000 = 0 then 2 else 0) := by unfold a133; dsimp only; repeat' first | omega | split
def a134 (d : Nat) :=
  let n := 25 + (d + 99999)/100000
  if d = 0 then 25 else if n % 2 = 0 then n+1 else n
example : a134 0 = 25 := by decide
example (d : Nat) : a134 d = 25 + 2*((d+199999)/200000) := by unfold a134; dsimp only; repeat' first | omega | split
example (d : Nat) : a134 (d+1) = a134 d + (if d % 200000 = 0 then 2 else 0) := by unfold a134; dsimp only; repeat' first | omega | split
def a135 (d : Nat) :=
  let n := 26 + (d + 99999)/100000
  if d = 0 then 26 else if n % 2 = 0 then n+1 else n
example : a135 0 = 26 := by decide
example : a135 0 ≠ 25 + 2*((0+199999)/200000) := by decide
example : a135 (0+1) ≠ a135 0 + (if 0 % 200000 = 0 then 2 else 0) := by decide
def a136 (d : Nat) :=
  let n := 27 + (d + 99999)/100000
  if d = 0 then 27 else if n % 2 = 0 then n+1 else n
example : a136 0 = 27 := by decide
example : a136 0 ≠ 25 + 2*((0+199999)/200000) := by decide
example (d : Nat) : a136 (d+1) = a136 d + (if d % 200000 = 0 then 2 else 0) := by unfold a136; dsimp only; repeat' first | omega | split
def a137 (d : Nat) :=
  let n := 24 + (d + 99999)/100000
  if d = 0 then 24 else if n % 2 = 0 then n+1 else n
example : a137 0 = 24 := by decide
example : a137 0 ≠ 25 + 2*((0+199999)/200000) := by decide
example : a137 (0+1) ≠ a137 0 + (if 0 % 200000 = 0 then 2 else 0) := by decide
def a138 (d : Nat) :=
  let n := 23 + (d + 99999)/100000
  if d = 0 then 23 else if n % 2 = 0 then n+1 else n
example : a138 0 = 23 := by decide
example : a138 0 ≠ 25 + 2*((0+199999)/200000) := by decide
example (d : Nat) : a138 (d+1) = a138 d + (if d % 200000 = 0 then 2 else 0) := by unfold a138; dsimp only; repeat' first | omega | split
def a139 (d : Nat) :=
  let n := 29 + (d + 99999)/100000
  if d = 0 then 29 else if n % 2 = 0 then n+1 else n
example : a139 0 = 29 := by decide
example : a139 0 ≠ 25 + 2*((0+199999)/200000) := by decide
example (d : Nat) : a139 (d+1) = a139 d + (if d % 200000 = 0 then 2 else 0) := by unfold a139; dsimp only; repeat' first | omega | split
def a140 (d : Nat) :=
  let n := 25 + (d + 99998)/99999
  if d = 0 then 25 else if n % 2 = 0 then n+1 else n
example : a140 0 = 25 := by decide
example : a140 199999 ≠ 25 + 2*((199999+199999)/200000) := by decide
example : a140 (199998+1) ≠ a140 199998 + (if 199998 % 200000 = 0 then 2 else 0) := by decide
def a141 (d : Nat) :=
  let n := 25 + (d + 100000)/100001
  if d = 0 then 25 else if n % 2 = 0 then n+1 else n
example : a141 0 = 25 := by decide
example : a141 200001 ≠ 25 + 2*((200001+199999)/200000) := by decide
example : a141 (200000+1) ≠ a141 200000 + (if 200000 % 200000 = 0 then 2 else 0) := by decide
def a142 (d : Nat) :=
  let n := 25 + (d + 49999)/50000
  if d = 0 then 25 else if n % 2 = 0 then n+1 else n
example : a142 0 = 25 := by decide
example : a142 100001 ≠ 25 + 2*((100001+199999)/200000) := by decide
example : a142 (100000+1) ≠ a142 100000 + (if 100000 % 200000 = 0 then 2 else 0) := by decide
def a143 (d : Nat) :=
  let n := 25 + (d + 109999)/110000
  if d = 0 then 25 else if n % 2 = 0 then n+1 else n
example : a143 0 = 25 := by decide
example : a143 200001 ≠ 25 + 2*((200001+199999)/200000) := by decide
example : a143 (200000+1) ≠ a143 200000 + (if 200000 % 200000 = 0 then 2 else 0) := by decide
def a144 (d : Nat) :=
  let n := 25 + (d + 199999)/200000
  if d = 0 then 25 else if n % 2 = 0 then n+1 else n
example : a144 0 = 25 := by decide
example : a144 200001 ≠ 25 + 2*((200001+199999)/200000) := by decide
example : a144 (200000+1) ≠ a144 200000 + (if 200000 % 200000 = 0 then 2 else 0) := by decide
def a145 (d : Nat) :=
  let n := 25 + (d + 0)/100000
  if d = 0 then 25 else if n % 2 = 0 then n+1 else n
example : a145 0 = 25 := by decide
example : a145 1 ≠ 25 + 2*((1+199999)/200000) := by decide
example : a145 (0+1) ≠ a145 0 + (if 0 % 200000 = 0 then 2 else 0) := by decide
def a146 (d : Nat) :=
  let n := 25 + (d + 99999)/100000
  if d = 0 then 25 else if n % 2 = 1 then n+1 else n
example : a146 0 = 25 := by decide
example : a146 1 ≠ 25 + 2*((1+199999)/200000) := by decide
example : a146 (0+1) ≠ a146 0 + (if 0 % 200000 = 0 then 2 else 0) := by decide
