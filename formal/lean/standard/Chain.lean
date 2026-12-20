import Lanes
namespace Packed

def half := 2^31

def chain (n u x r gap : Nat) : Bool :=
  decide (x = prev n x + gap*u + (r &&& ((half-1)*u)))

variable {n u x gap r : Nat} {f : Nat → Nat}

theorem step (unit : Contains n u (fun _ => 1)) (small : ∀ i < n, f i < half)
    (hx : Contains n x f) (hg : gap ≤ 1) (pass : chain n u x r gap) :
    ∀ i, i+1 < n → f i + gap ≤ f (i+1) := by
  have bound : 2 * half = B := by decide
  have high : 2 ≤ half := by decide
  have hp : Contains n (prev n x) (fun i => if i = 0 then 0 else f (i-1)) := by
    intro i hi
    rw [digPrev _ _ _ hi, hx _ (show i-1 < n by omega)]
  have hb : Contains n (gap*u) (fun _ => gap) := by
    simpa using unit.times gap (by intro; intros; simp; omega)
  have hu : Contains n ((half-1)*u) (fun _ => half-1) := by
    simpa using unit.times (half-1) (by intro; intros; simp; omega)
  let g := fun i => digit i (r &&& ((half-1)*u))
  have gsmall : ∀ i < n, g i < half := by
    intro i hi
    unfold g
    rw [digit_and, hu i hi]
    exact Nat.lt_of_le_of_lt Nat.and_le_right (show half-1 < half by omega)
  have h1 := hp.add hb (by intro i hi; have := small (i-1) (by omega); split <;> omega)
  have h2 := h1.add (g := g) (y := r &&& ((half-1)*u)) (by intro; intros; rfl)
    (by intro i hi; have := small (i-1) (by omega); have := gsmall i hi; split <;> omega)
  unfold chain at pass
  rw [← of_decide_eq_true pass] at h2
  intro i hi
  have e := h2 (i+1) hi
  rw [hx _ hi] at e
  simp at e
  omega

theorem ordered (unit : Contains n u (fun _ => 1)) (small : ∀ i < n, f i < half)
    (hx : Contains n x f) (hg : gap ≤ 1) (pass : chain n u x r gap) :
    ∀ i j, i < j → j < n → f i + gap ≤ f j := by
  intro i j hij hj
  induction j with
  | zero => omega
  | succ j ih =>
    have h := step unit small hx hg pass j hj
    rcases Nat.eq_or_lt_of_le (Nat.le_of_lt_succ hij) with eq|lt
    · exact eq.symm ▸ h
    · have := ih lt (by omega); omega
end Packed
