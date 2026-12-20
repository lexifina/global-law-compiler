import Boundary
namespace Boundary

/- A concrete initial allocation: one winning list of length s with a unique
low personal count `low`, s-1 others in `high`, and k losing singletons `ys`.
Ballot margins, not a legal ballot predicate or a processing order. -/
def rows (s n : Nat) (x : Nat) : List Nat :=
  if n+2 < s then List.replicate (n+2) (x+1) ++ List.replicate (s-(n+3)) x
  else (x+2) :: List.replicate n (x+1)

def Realized (s k v b low : Nat) (high ys : List Nat) :=
  Full s k v [(s,low+high.sum)] ys 0 ∧
  0 < low ∧ high.length+1 = s ∧
  (∀ y ∈ ys, low < y ∧ ∀ z ∈ high, y ≤ z) ∧
  (∀ x ∈ low :: (high ++ ys), x ≤ b) ∧ b ≤ v ∧ v ≤ s*b

private theorem amount (n y : Nat) :
    (List.range' y (n+1)).sum = (n+1)*y + tri n := by
  induction n generalizing y with
  | zero => simp [List.range',tri]
  | succ n ih =>
    change y + (List.range' (y+1) (n+1)).sum = _
    rw [ih, Nat.mul_add, Nat.mul_one, Nat.succ_mul (n+1) y,tri]
    omega

private theorem layout {s n x : Nat} (hs : n+1 < s) :
    (rows s n x).length+1 = s ∧
    (rows s n x).sum + x = s*x + (n+2) ∧
    (∀ z ∈ rows s n x, x ≤ z ∧ z ≤ x + (if n+2 < s then 1 else 2)) := by
  unfold rows
  split
  next h =>
    have add : s = (n+2) + (s-(n+3)) + 1 := by omega
    have e := congrArg (· * x) add
    rw [Nat.succ_mul, Nat.add_mul] at e
    simp only [List.length_append,List.length_replicate,List.sum_append,List.sum_replicate_nat,
      List.mem_append,List.mem_replicate,Nat.mul_add,Nat.mul_one]
    refine ⟨by omega,by omega,?_⟩
    intro z hz; omega
  next h =>
    have e : s*x = n*x + x + x := by rw [show s = n+2 by omega,Nat.succ_mul,Nat.succ_mul]
    simp only [List.length_cons,List.length_replicate,List.sum_cons,List.sum_replicate_nat,
      List.mem_cons,List.mem_replicate,Nat.mul_add,Nat.mul_one]
    refine ⟨by omega,by omega,?_⟩
    intro z hz; omega

def base (s n : Nat) := toll s n / (s-(n+1)) + 1

theorem attain (s n : Nat) (hn : 0 < n) (hs : n+1 < s) :
    let y := base s n
    Realized s (n+1) (least s n) (ballots s (least s n))
      (y-1) (rows s n (y+n)) (List.range' y (n+1)) := by
  let y := base s n
  let x := y+n
  let v := least s n
  let b := ballots s v
  let ys := List.range' y (n+1)
  have sp : 0 < s := by omega
  have yp : 1 < y := by
    apply Nat.succ_lt_succ
    apply (Nat.le_div_iff_mul_le (Nat.sub_pos_of_lt hs)).mpr
    have q := Nat.mul_le_mul_left s hn
    unfold toll
    simp only [Nat.one_mul,Nat.mul_one] at *
    omega
  have half : v < 2*s*y := by
    have lt := (Nat.div_lt_iff_lt_mul (Nat.sub_pos_of_lt hs)).mp
        (show toll s n / (s-(n+1)) < y by exact Nat.lt_succ_self _)
    rw [Nat.mul_comm,Nat.sub_mul] at lt
    change (s+(n+1))*y + toll s n < _
    rw [Nat.mul_assoc, Nat.two_mul,Nat.add_mul]; omega
  have band : ∀ u ∈ ys, y ≤ u ∧ u ≤ x := by
    intro u hu
    obtain ⟨i,p,e⟩ := List.mem_range'.mp hu
    rw [Nat.one_mul] at e; omega
  have exactv : v = s*x+1+ys.sum := by
    change (s+(n+1))*y + (s*n+1+tri n) = s*(y+n)+1+(List.range' y (n+1)).sum
    rw [amount,Nat.add_mul,Nat.mul_add]; omega
  obtain ⟨len,sm,mem⟩ := layout (x:=x) hs
  have bottom : (y-1)+(rows s n x).sum = s*x+1 := by omega
  have cap : v ≤ s*b := by
    have q := (Nat.div_le_iff_le_mul_add_pred sp).mp (show (v+(s-1))/s ≤ b from Nat.le_refl _)
    omega
  have mx : x + (if n+2 < s then 1 else 2) ≤ b := by
    have sm2 : 2*(n+1) ≤ ys.sum := by
      have q := Nat.mul_le_mul_left (n+1) (show 2 ≤ y by omega)
      rw [Nat.mul_comm] at q
      show 2*(n+1) ≤ (List.range' y (n+1)).sum
      rw [amount]; omega
    apply Nat.le_of_not_gt; intro lt
    split at lt
    · have a := Nat.mul_le_mul_left s (show b ≤ x by omega)
      omega
    · have a := Nat.mul_le_mul_left s (show b ≤ x+1 by omega)
      rw [Nat.mul_succ] at a
      omega
  have non : b ≤ v := by
    apply (Nat.div_le_iff_le_mul_add_pred sp).mpr
    have e := Nat.mul_le_mul_right v (show 1 ≤ s by omega)
    rw [Nat.one_mul] at e; omega
  have hi : ∀ z ∈ rows s n x, x ≤ z ∧ z ≤ b :=
    fun z hz => ⟨(mem z hz).1, Nat.le_trans (mem z hz).2 mx⟩
  refine ⟨⟨?_,?_,?_,?_,List.pairwise_lt_range',?_⟩,?_,len,?_,?_,non,cap⟩
  · simp [seats]
  · simp
  · change v = ((y-1)+(rows s n x).sum+0) + ys.sum + 0
    simp only [bottom,exactv,Nat.add_zero]
  · intro w hw
    rw [List.mem_singleton] at hw
    subst w
    refine ⟨sp,fun d _ ld u hu => ?_⟩
    change d*u < (y-1)+(rows s n x).sum
    rw [bottom]
    exact Nat.lt_succ_of_le (Nat.mul_le_mul ld (band u hu).2)
  · exact fun u hu => Nat.lt_of_lt_of_le half (Nat.mul_le_mul_left (2*s) (band u hu).1)
  · change 0 < y-1; omega
  · intro u hu; obtain ⟨l,r⟩ := band u hu
    exact ⟨show y-1 < u by omega, fun z hz => Nat.le_trans r (hi z hz).1⟩
  · intro z hz
    change z ∈ (y-1) :: (rows s n x ++ ys) at hz
    rcases List.mem_cons.mp hz with e|h
    · show z ≤ b; omega
    rcases List.mem_append.mp h with h|h
    · exact (hi z h).2
    · exact Nat.le_trans (band z h).2 (by show x ≤ b; omega)

theorem optimum {s n v b rest : Nat} {ws : List Block} {ys : List Nat}
    (a : Full s (n+1) v ws ys rest) (m : v ≤ s*b) :
    n+1 < s ∧ least s n ≤ v ∧ ballots s (least s n) ≤ b := by
  obtain ⟨pos,low⟩ := bound a
  refine ⟨pos,low,?_⟩
  exact (Nat.div_le_iff_le_mul_add_pred (show 0 < s by omega)).mpr (by omega)

end Boundary
#print axioms Boundary.optimum
#print axioms Boundary.attain
