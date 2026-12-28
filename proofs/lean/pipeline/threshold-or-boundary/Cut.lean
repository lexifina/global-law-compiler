-- proof-id: pf-05ac20e2ca6a
import Std
namespace Schedule

/-- Local coordinates within row. A charge is in whole minor units, with
    an optional extra round inside the factor, then the final division. -/
structure Link where
  base : Nat
  slope : Nat
  weight : Nat
  inner : Nat
  denom : Nat
  add : Nat

def factor (r : Link) (x y : Nat) : Nat :=
  r.base + (r.slope * x + r.weight * y) / r.inner

def step (r : Link) (x y u : Nat) : Nat :=
  (u * factor r x y) / r.denom + r.add

def bill (rs : List Link) (x y u : Nat) : Nat :=
  match rs with
  | [] => u
  | r::tail => bill tail x y (step r x y u)

/-- In particular, rounding does not break monotonicity. On input require
    actual positive denominators (Nat.div is total even off that domain). -/
theorem rising (rs : List Link) (y : Nat) {x x' u u' : Nat}
    (hx : x ≤ x') (hu : u ≤ u') : bill rs x y u ≤ bill rs x' y u' := by
  induction rs generalizing u u' with
  | nil => exact hu
  | cons r tail ih =>
    apply ih
    unfold step factor
    exact Nat.add_le_add_right (Nat.div_le_div_right (Nat.mul_le_mul hu
      (Nat.add_le_add_left (Nat.div_le_div_right
        (Nat.add_le_add_right (Nat.mul_le_mul_left _ hx) _)) _))) _

/-- Selectors assign the row and its first input. The tables can differ across
    classes but the selector is fixed for these two consecutive inputs. -/
structure Row where
  start : Nat
  links : List Link

def fee (atRow : Nat → Row) (x y : Nat) : Nat :=
  bill (atRow x).links (x - (atRow x).start) y x

theorem inRow {atRow : Nat → Row} (y : Nat) {x z : Nat} (h : x ≤ z)
    (s : atRow x = atRow z) : fee atRow x y ≤ fee atRow z y := by
  unfold fee; rw [s]; exact rising _ _ (Nat.sub_le_sub_right h _) h

/-- An iff on the entire bounded box, including both last and first inputs at
    every change of row, not just a sufficient test. -/
theorem joins (p : Nat → Row) (limit classes : Nat) :
    (∃ x y, x < limit ∧ y ≤ classes ∧ fee p (x+1) y < fee p x y) ↔
    (∃ x y, x < limit ∧ y ≤ classes ∧ p x ≠ p (x+1) ∧ fee p (x+1) y < fee p x y) := by
  constructor
  · rintro ⟨x,y,h,k,t⟩
    exact ⟨x,y,h,k,fun he => Nat.not_lt_of_le (inRow y (Nat.le_succ x) he) t,t⟩
  · rintro ⟨x,y,h,k,_,t⟩; exact ⟨x,y,h,k,t⟩

/-- An absence certificate for a target on a monotone interval. q is the
    proposed first input with value above the target, or the sentinel hi+1. -/
def gap (f : Nat → Nat) (lo hi target q : Nat) :=
  lo ≤ q ∧ q ≤ hi+1 ∧ (q = lo ∨ f (q-1) < target) ∧ (q = hi+1 ∨ target < f q)

theorem absent {f : Nat → Nat} {lo hi t q : Nat}
    (mon : ∀ i j, lo ≤ i → i ≤ j → j ≤ hi → f i ≤ f j)
    (cert : gap f lo hi t q) : ∀ z, lo ≤ z → z ≤ hi → f z ≠ t := by
  rintro z l h e
  obtain ⟨a,b,c,d⟩ := cert
  rcases Nat.lt_or_ge z q with small | large
  · have h1 := mon z (q-1) l (by omega) (by omega); omega
  · have h1 := mon q z a large h; omega

end Schedule
#print axioms Schedule.rising
#print axioms Schedule.inRow
#print axioms Schedule.joins
#print axioms Schedule.absent

namespace Schedule
/-- Existence of the short certificate. This direction needs no monotonicity:
    take the first value above t, or the sentinel. Checking one has content
    only WITH monotonicity, as used in absent. -/
theorem certExists {f : Nat → Nat} {lo hi t : Nat} (h : lo ≤ hi)
    (n : ∀ z, lo ≤ z → z ≤ hi → f z ≠ t) : ∃ q, gap f lo hi t q := by
  induction hi with
  | zero =>
    have e := n 0 (by omega) (by omega)
    by_cases a : f 0 < t
    · exact ⟨1,by unfold gap; simp; omega⟩
    · exact ⟨0,by unfold gap; simp; omega⟩
  | succ i ih =>
    have e := n (i+1) h (by omega)
    by_cases a : f (i+1) < t
    · exact ⟨i+2, by unfold gap; simp; omega⟩
    by_cases b : lo ≤ i
    · obtain ⟨q,hh⟩ := ih b (fun z j k => n z j (by omega))
      refine ⟨q,?_⟩; unfold gap at hh ⊢
      by_cases c : q = i+1
      · subst q; omega
      · omega
    · exact ⟨i+1,by unfold gap; omega⟩

theorem exactGap {f : Nat → Nat} {lo hi t : Nat} (h : lo ≤ hi)
    (m : ∀ i j, lo ≤ i → i ≤ j → j ≤ hi → f i ≤ f j) :
    (∀ z, lo ≤ z → z ≤ hi → f z ≠ t) ↔ ∃ q, gap f lo hi t q := by
  exact ⟨certExists h, fun ⟨_,w⟩ => absent m w⟩

/-- Without the hypothesis `lo ≤ hi`: a certificate exists iff the interval is not malformed (at worst empty) and no value in it
is the target. -/
theorem gap_iff {f : Nat → Nat} {lo hi t : Nat}
    (m : ∀ i j, lo ≤ i → i ≤ j → j ≤ hi → f i ≤ f j) :
    (∃ q, gap f lo hi t q) ↔ lo ≤ hi + 1 ∧ ∀ z, lo ≤ z → z ≤ hi → f z ≠ t := by
  constructor
  · rintro ⟨q,w⟩; exact ⟨Nat.le_trans w.1 w.2.1,absent m w⟩
  · rintro ⟨h,n⟩
    rcases Nat.lt_or_ge hi lo with e | e
    · have : lo = hi + 1 := by omega
      exact ⟨lo,Nat.le_refl _,h,.inl rfl,.inl this⟩
    · exact certExists e n

/-- The fixed-class condition is substantive. Both endpoint conditions
    can even be satisfied at a drop inside a nonmonotone vector. -/
theorem nonMonotone : ∃ f : Nat → Nat, gap f 0 2 3 1 ∧ f 2 = 3 := by
  exact ⟨fun i => if i = 2 then 3 else i*5,by unfold gap; decide⟩

private def pair (x : Nat) : Row :=
  if x = 0 then ⟨0,[⟨1,0,0,1,1,7⟩]⟩ else ⟨1,[]⟩

theorem cross : fee pair 1 0 < fee pair 0 0 := by decide
end Schedule
#print axioms Schedule.certExists
#print axioms Schedule.exactGap
#print axioms Schedule.gap_iff
#print axioms Schedule.nonMonotone
#print axioms Schedule.cross
