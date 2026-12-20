import Std

/- Finite positive rule systems. Polarity b specifies which value a step may add. -/
namespace Support
abbrev Mask (n : Nat) := Fin n → Bool
variable {n : Nat}
def Moves (b : Bool) (x y : Mask n) := ∀ i, x i = b → y i = b

theorem reverse {b} {x y : Mask n} (h : Moves b x y) : Moves (!b) y x := by
  intro i hi
  specialize h i
  cases b <;> cases hx : x i <;> simp_all

theorem same {x y : Mask n} (h : Moves true x y) (k : Moves true y x) : x = y := by
  funext i
  specialize h i
  specialize k i
  cases hx : x i <;> cases hy : y i <;> simp_all

structure Positive (n : Nat) where
  op : Mask n → Mask n
  mono : ∀ {x y}, Moves true x y → Moves true (op x) (op y)

namespace Positive
variable (r : Positive n) (b : Bool)

theorem map {x y : Mask n} (h : Moves b x y) : Moves b (r.op x) (r.op y) := by
  cases b
  · exact reverse (b := true) (r.mono (reverse h))
  · exact r.mono h

def seq : Nat → Mask n
  | 0 => fun _ => !b
  | k+1 => r.op (seq k)

theorem step (k : Nat) : Moves b (r.seq b k) (r.seq b (k+1)) := by
  induction k with
  | zero => intro i hi; cases b <;> simp [seq] at hi
  | succ k ih => exact r.map b ih

theorem bound {x} (h : Moves b (r.op x) x) (k) : Moves b (r.seq b k) x := by
  induction k with
  | zero => intro i hi; cases b <;> simp [seq] at hi
  | succ k ih => exact fun i hi => h i (r.map b ih i hi)

private def mass (x : Mask n) : List (Fin n) → Nat
  | [] => 0
  | i :: s => (if x i = b then 1 else 0) + mass x s

private theorem growth {x y : Mask n} (h : Moves b x y) (s : List (Fin n)) :
    mass b x s ≤ mass b y s ∧
    (mass b x s = mass b y s → ∀ i ∈ s, x i = y i) ∧ mass b y s ≤ s.length := by
  induction s with
  | nil => simp [mass]
  | cons i t ih =>
    have a : (if x i = b then 1 else 0 : Nat) ≤ (if y i = b then 1 else 0) := by
      split <;> rename_i hi
      · simp [h i hi]
      · omega
    simp only [mass, List.length_cons]
    refine ⟨by omega, ?_, by split <;> omega⟩
    intro he j hj
    rcases List.mem_cons.mp hj with e|m
    · subst j
      have ab : (if x i = b then 1 else 0 : Nat) = (if y i = b then 1 else 0) := by omega
      clear h ih a he
      cases b <;> cases hx : x i <;> cases hy : y i <;> simp_all
    · exact ih.2.1 (by omega) j m

private theorem advance (k : Nat) :
    r.op (r.seq b k) = r.seq b k ∨ k < mass b (r.seq b (k+1)) (List.finRange n) := by
  have grow := growth b (r.step b k) (List.finRange n)
  by_cases e : mass b (r.seq b k) (List.finRange n) = mass b (r.seq b (k+1)) (List.finRange n)
  · exact .inl (funext fun i => (grow.2.1 e i (List.mem_finRange i)).symm)
  right
  suffices k ≤ mass b (r.seq b k) (List.finRange n) by omega
  induction k with
  | zero => omega
  | succ k ih =>
    have prev : mass b (r.seq b k) (List.finRange n) ≠ mass b (r.seq b (k+1)) (List.finRange n) := by
      intro he
      have eq : r.seq b k = r.seq b (k+1) := funext fun i =>
        (growth b (r.step b k) _).2.1 he i (List.mem_finRange i)
      exact e (congrArg (fun x => mass b (r.op x) (List.finRange n)) eq)
    have u := growth b (r.step b k) (List.finRange n)
    have := ih u prev
    omega

def lo := r.seq true n
def hi := r.seq false n

theorem fixed : r.op (r.seq b n) = r.seq b n := by
  rcases r.advance b n with h|h
  · exact h
  · have u := (growth b (r.step b n) (List.finRange n)).2.2
    rw [List.length_finRange] at u
    omega

theorem least {x} (h : Moves true (r.op x) x) : Moves true r.lo x := r.bound true h n

theorem greatest {x} (h : Moves true x (r.op x)) : Moves true x r.hi :=
  reverse (b := false) (r.bound false (reverse h) n)

def unique := ∀ x y, r.op x = x → r.op y = y → x = y

theorem singular : r.lo = r.hi ↔ r.unique := by
  refine ⟨?_, fun h => h _ _ (r.fixed true) (r.fixed false)⟩
  intro he x y hx hy
  suffices all : ∀ z, r.op z = z → z = r.lo from (all x hx).trans (all y hy).symm
  intro z hz
  apply same
  · rw [he]; apply r.greatest; rw [hz]; exact fun _ => id
  · apply r.least; rw [hz]; exact fun _ => id

def fringe (i : Fin n) := r.hi i && !r.lo i

theorem varying (i : Fin n) : r.fringe i = true ↔
    ∃ x y, r.op x = x ∧ r.op y = y ∧ x i = true ∧ y i = false := by
  simp only [fringe, Bool.and_eq_true, Bool.not_eq_true']
  refine ⟨fun h => ⟨_, _, r.fixed false, r.fixed true, h⟩, ?_⟩
  rintro ⟨x,y,hx,hy,ex,ey⟩
  have up := r.greatest (x := x) (by rw [hx]; exact fun _ => id)
  have dn := reverse (r.least (x := y) (by rw [hy]; exact fun _ => id))
  exact ⟨up i ex, dn i ey⟩
end Positive
end Support
