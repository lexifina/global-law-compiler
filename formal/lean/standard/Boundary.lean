import Std

/- Arithmetic thresholds for highest-average allocations. A selected list is
recorded by (number of allotted seats, total valid marks). `outside` is any
strictly increasing selection of personal tallies from lists without seats,
not assumed exhaustive. The omitted marks go in `rest`. The comparison is
weakened: all selected quotients beat each chosen *personal* tally, a necessary
consequence of beating every unsuccessful first list quotient. No integrality
or tie inference from real-valued rounding. -/
namespace Boundary

abbrev Block := Nat × Nat
def seats (ws : List Block) := (ws.map Prod.fst).sum
def votes (ws : List Block) := (ws.map Prod.snd).sum

def Ahead (ys : List Nat) (ws : List Block) :=
  ∀ w ∈ ws, 0 < w.1 ∧ ∀ d : Nat, 0 < d → d ≤ w.1 → ∀ x ∈ ys, d*x < w.2

def Full (s k v : Nat) (ws : List Block) (outside : List Nat) (rest : Nat) : Prop :=
  seats ws = s ∧ outside.length = k ∧ v = votes ws + outside.sum + rest ∧
  Ahead outside ws ∧ outside.Pairwise (· < ·) ∧ ∀ x ∈ outside, v < 2*s*x

def tri : Nat → Nat
  | 0 => 0
  | n+1 => tri n + (n+1)

private theorem chain (y : Nat) (ys : List Nat) (h : (y::ys).Pairwise (· < ·)) :
    (∃ x ∈ y::ys, y + ys.length ≤ x) ∧
    (ys.length+1)*y + tri ys.length ≤ (y::ys).sum := by
  induction ys generalizing y with
  | nil => exact ⟨⟨y, by simp⟩,by simp [tri]⟩
  | cons t ts ih =>
    obtain ⟨hh,h'⟩ := List.pairwise_cons.mp h
    obtain ⟨⟨x,hx,lb⟩,sm⟩ := ih t h'
    have e : y+1 ≤ t := hh t (by simp)
    constructor
    · exact ⟨x,List.mem_cons_of_mem _ hx,by simp; omega⟩
    · have m := Nat.mul_le_mul_left (ts.length+1) e
      rw [Nat.mul_add, Nat.mul_one] at m
      rw [List.length_cons, tri, Nat.succ_mul,List.sum_cons]
      omega

private theorem selection (ws : List Block) (ys : List Nat) (x : Nat)
    (a : Ahead ys ws) (h : x ∈ ys) : seats ws * x + ws.length ≤ votes ws := by
  induction ws with
  | nil => simp [seats,votes]
  | cons p ps ih =>
    have d := a p (by simp)
    have m := d.2 p.1 d.1 (by omega) x h
    have l := ih (fun u hu => a u (List.mem_cons_of_mem _ hu))
    change (p.1 + seats ps)*x + (ps.length+1) ≤ p.2 + votes ps
    rw [Nat.add_mul]; omega

def toll (s n : Nat) := s*n + 1 + tri n

def least (s n : Nat) := (s + (n+1)) * (toll s n / (s-(n+1)) + 1) + toll s n

def ballots (s v : Nat) := (v + (s-1)) / s

theorem bound {s n v rest : Nat} {ws : List Block} {ys : List Nat}
    (a : Full s (n+1) v ws ys rest) : n+1 < s ∧ least s n ≤ v := by
  obtain ⟨ss,len,tot,h,c,f⟩ := a
  cases ys with
  | nil => simp at len
  | cons y tail =>
    rw [List.length_cons] at len
    obtain ⟨⟨x,hx,b⟩,sum⟩ := chain y tail c
    have ff := f y (by simp)
    have se := selection ws _ x h hx
    have wn : 0 < ws.length := by
      cases ws with
      | nil => simp [seats] at ss; subst s; simp at ff
      | cons => simp
    have ln : tail.length = n := by omega
    rw [ln] at sum b
    rw [ss] at se
    rw [Nat.mul_assoc, Nat.two_mul] at ff
    have mx := Nat.mul_le_mul_left s b
    rw [Nat.mul_add] at mx
    have low : (s+(n+1))*y + toll s n ≤ v := by
      unfold toll; rw [Nat.add_mul]; omega
    have strict : toll s n < y * (s-(n+1)) := by
      rw [Nat.mul_comm,Nat.sub_mul]
      rw [Nat.add_mul] at low
      omega
    have pos : n+1 < s := by
      apply Nat.lt_of_not_ge; intro q
      rw [Nat.sub_eq_zero_of_le q, Nat.mul_zero] at strict
      omega
    have d := (Nat.div_lt_iff_lt_mul (Nat.sub_pos_of_lt pos)).mpr strict
    exact ⟨pos,Nat.le_trans (Nat.add_le_add_right (Nat.mul_le_mul_left (s+(n+1)) d) _) low⟩
end Boundary
