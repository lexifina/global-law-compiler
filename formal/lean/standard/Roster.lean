import Cut

namespace Roster
open Trade

/- Each position (not each distinct value) represents one member. No fixed
   length, share bound, cell pattern, order or supplied aggregate counters. -/
structure Row where
  shares : Nat
  p : Bool
  q : Bool
  r : Bool
  t : Bool
  deriving Repr

abbrev Table := List Row
abbrev Pick := Row → Bool
open Row

def equalUse (a : Row) :=
  (a.p.toNat + a.q.toNat == a.r.toNat + a.t.toNat)

def valid (a : Row) := decide (0 < a.shares) && equalUse a

def total (xs : Table) := (xs.map shares).sum

def voice (xs : Table) := (xs.map (fun x => x.shares + 177)).sum

def accept (xs : Table) (f : Pick) :=
  decide (3*voice (xs.filter f) ≥ 2*voice xs) &&
  decide (100*total (xs.filter f) ≥ 55*total xs)

def test (xs : Table) :=
  xs.all valid && accept xs p && accept xs q && !accept xs r && !accept xs t

def A (x : Row) := x.p && !x.q && x.r && !x.t
def B (x : Row) := x.q && !x.p && x.r && !x.t
def C (x : Row) := x.p && !x.q && x.t && !x.r
def D (x : Row) := x.q && !x.p && x.t && !x.r
def I (x : Row) := x.p && x.q && x.r && x.t
def O (x : Row) := !x.p && !x.q && !x.r && !x.t

private theorem classify (x : Row) (h : valid x) :
    (x.p ∧ ¬x.q ∧ x.r ∧ ¬x.t) ∨ (¬x.p ∧ x.q ∧ x.r ∧ ¬x.t) ∨
    (x.p ∧ ¬x.q ∧ ¬x.r ∧ x.t) ∨ (¬x.p ∧ x.q ∧ ¬x.r ∧ x.t) ∨
    (x.p ∧ x.q ∧ x.r ∧ x.t) ∨ (¬x.p ∧ ¬x.q ∧ ¬x.r ∧ ¬x.t) := by
  obtain ⟨n, a,b,c,d⟩ := x
  cases a <;> cases b <;> cases c <;> cases d <;> simp_all [valid, equalUse, Bool.toNat]

structure Split (u p q r t a b c d i o : Nat) : Prop where
  whole : u = a+b+c+d+i+o
  first : p = a+c+i
  second : q = b+d+i
  third : r = a+b+i
  last : t = c+d+i

def val (w : Row → Nat) (xs : Table) := (xs.map w).sum
def sumAt (w : Row → Nat) (xs : Table) (f : Pick) := val w (xs.filter f)

private theorem step (w : Row → Nat) (z : Row) (xs : Table) (f : Pick) :
    sumAt w (z::xs) f = (if f z then w z else 0) + sumAt w xs f := by
  by_cases h : f z <;> simp [sumAt, val, h]

theorem reduce (w : Row → Nat) {xs : Table} (ok : xs.all valid) :
    let g := sumAt w xs
    Split (val w xs) (g p) (g q) (g r) (g t) (g A) (g B) (g C) (g D) (g I) (g O) := by
  induction xs with
  | nil => constructor <;> rfl
  | cons z xs ih =>
    simp only [List.all_cons, Bool.and_eq_true] at ok
    obtain ⟨a,b,c,d,e⟩ := ih ok.2
    change Split (w z + val w xs) _ _ _ _ _ _ _ _ _ _
    simp only [step]
    rcases classify z ok.1 with h|h|h|h|h|h <;>
      obtain ⟨h1,h2,h3,h4⟩ := h <;>
      simp [A,B,C,D,I,O,h1,h2,h3,h4] <;>
      constructor <;> omega

private theorem pay (xs : Table) : voice xs = total xs + 177*xs.length := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    change x.shares+177+voice xs = (x.shares+total xs) + 177*(xs.length+1)
    rw [Nat.mul_succ, ih]; omega

private theorem full {xs : Table} (h : xs.all valid) (f : Pick) :
    (xs.filter f).length ≤ total (xs.filter f) := by
  induction xs with
  | nil => exact Nat.le_refl _
  | cons z zs ih =>
    simp only [List.all_cons, Bool.and_eq_true, valid, decide_eq_true_eq] at h
    specialize ih h.2
    by_cases e : f z
    · rw [List.filter_cons_of_pos e]
      change (zs.filter f).length+1 ≤ z.shares+total (zs.filter f)
      omega
    · simpa [e] using ih

def cell {xs : Table} (h : xs.all valid) (f : Pick) : Cell :=
  ⟨(xs.filter f).length, total (xs.filter f), full h f, by
    intro l; rw [List.length_eq_zero_iff.mp l]; rfl⟩

private theorem ones (xs : Table) : val (fun _ => 1) xs = xs.length := by
  induction xs with
  | nil => rfl
  | cons x xs ih => change 1 + val _ xs = xs.length+1; omega

private theorem size {xs : Table} (ok : xs.all valid) :
    let n := fun f => (cell ok f).n
    xs.length = n A+n B+n C+n D+n I+n O := by
  have h := (reduce (fun _ => 1) ok).whole
  simp only [sumAt, ones] at h
  exact h

private theorem depth {xs : Table} (ok : xs.all valid) :
    let u := fun f => (cell ok f).s
    total xs = u A+u B+u C+u D+u I+u O := (reduce shares ok).whole

private theorem balance {xs : Table} (ok : xs.all valid) :
    let y := fun f => (cell ok f).power
    let g := fun f => voice (xs.filter f)
    Split (voice xs) (g p) (g q) (g r) (g t) (y A) (y B) (y C) (y D) (y I) (y O) := by
  simp only [Cell.power, cell, ← pay]
  exact reduce (fun a => a.shares+177) ok

theorem fold {xs : Table} (ok : xs.all valid) :
    let g := cell ok
    test xs ↔ hit (g A) (g B) (g C) (g D) (g I) (g O) := by
  have pow := balance ok
  have sub : let u := fun f => (cell ok f).s
             let g := fun f => total (xs.filter f)
             Split (total xs) (g p) (g q) (g r) (g t) (u A) (u B) (u C) (u D) (u I) (u O) :=
    reduce shares ok
  obtain ⟨v, v1, v2, v3, v4⟩ := pow
  obtain ⟨h, h1, h2, h3, h4⟩ := sub
  have bridge : ∀ a b : Nat, (100*a ≥ 55*b) ↔ a*20 ≥ b*11 := by intros; omega
  simp only [test, accept, ok, hit, met, bridge, true_and, and_assoc, Bool.and_eq_true, Bool.not_eq_true',
    Bool.and_eq_false_iff, decide_eq_false_iff_not, decide_eq_true_eq,
    v, v1, v2, v3, v4, h, h1, h2, h3, h4]
  simp only [Nat.mul_comm 3, Nat.mul_comm 2]
  grind only

theorem floor {xs : Table} (h : test xs) : Sharp xs.length (total xs) := by
  have ok := h
  simp only [test, Bool.and_eq_true] at ok
  have u := ok.1.1.1.1
  rw [size u, depth u]; exact bounds ((fold u).mp h)

#print axioms fold
#print axioms floor
end Roster
