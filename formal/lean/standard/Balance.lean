import Std

/- Arithmetic certificate, independent of SMT. No semantic assertions about votes. -/
namespace Calibrate
abbrev Cut := Int × Int
abbrev Mask := List Bool

def selected : Mask → List Int → Int
  | b :: bs, x :: xs => (if b then x else 0) + selected bs xs
  | _, _ => 0

def Fits (w : List Int) (cuts : List Cut) (scale : Int) (x : List Int) : Prop :=
  x.length = w.length ∧ x.sum = 100 * scale ∧
  ∀ cut ∈ cuts, ∀ m : Mask, m.length = w.length →
    (cut.1 ≤ selected m w ↔ cut.2 * scale ≤ selected m x)

def dot : List Int → List Int → Int
  | a :: as', x :: xs => a*x + dot as' xs
  | _, _ => 0

def addRow (a : Int) : Mask → List Int → List Int
  | b :: bs, y :: ys => ((if b then a else 0) + y) :: addRow a bs ys
  | _, ys => ys

theorem dotAddRow (a : Int) (m : Mask) (y x : List Int) (h : y.length = m.length) :
    dot (addRow a m y) x = a * selected m x + dot y x := by
  induction m generalizing x y with
  | nil => simp [addRow, selected]
  | cons b bs ih =>
    cases y with
    | nil => simp at h
    | cons j js =>
      simp only [List.length_cons, Nat.succ.injEq] at h
      cases x with
      | nil => simp [dot, selected]
      | cons v vs =>
        cases b <;> simp [addRow, dot, selected, ih js vs h, Int.add_mul, Int.mul_add] <;> omega

@[simp] theorem addRowLen (a : Int) (m : Mask) (y : List Int) :
    (addRow a m y).length = y.length := by
  induction m generalizing y with
  | nil => simp [addRow]
  | cons b bs ih => cases y <;> simp [addRow, ih]

theorem dotFlat (k : Int) (x : List Int) :
    dot (List.replicate x.length k) x = k * x.sum := by
  induction x with
  | nil => simp [dot]
  | cons v vs ih => simp [List.replicate_succ, dot, ih, Int.mul_add]

structure Row where
  cut : Cut
  mask : Mask
  n : Nat

def Row.ok (w : List Int) (cuts : List Cut) (r : Row) : Bool :=
  decide (r.cut ∈ cuts ∧ r.mask.length = w.length)

def Row.high (w : List Int) (r : Row) : Bool := decide (r.cut.1 ≤ selected r.mask w)

def Row.coeff (w : List Int) (r : Row) : Int := if r.high w then r.n else -(r.n : Int)
def Row.lower (w : List Int) (s : Int) (r : Row) : Int :=
  (r.n : Int) * (if r.high w then r.cut.2 * s else 1 - r.cut.2 * s)

variable {w : List Int} {cuts : List Cut} {s : Int} {x : List Int}

theorem oneRow (h : Fits w cuts s x) (r : Row) (hr : r.ok w cuts = true) :
    r.lower w s ≤ r.coeff w * selected r.mask x := by
  simp only [Row.ok, decide_eq_true_eq] at hr
  have iff' := h.2.2 r.cut hr.1 r.mask hr.2
  by_cases hit : r.cut.1 ≤ selected r.mask w
  · simp [Row.lower, Row.coeff, Row.high, hit]
    exact Int.mul_le_mul_of_nonneg_left (iff'.mp hit) (Int.natCast_nonneg _)
  · have miss := mt iff'.mpr hit
    simp only [Row.lower, Row.coeff, Row.high, decide_eq_true_eq, ite_eq_right hit, Int.neg_mul]
    rw [← Int.mul_neg]
    exact Int.mul_le_mul_of_nonneg_left (by omega) (Int.natCast_nonneg _)

def columns (w : List Int) : List Row → List Int
  | [] => List.replicate w.length 0
  | r :: rs => addRow (r.coeff w) r.mask (columns w rs)

def floorSum (w : List Int) (s : Int) (rs : List Row) := (rs.map (Row.lower w s)).sum

@[simp] theorem lenColumns (w : List Int) (rs : List Row) :
    (columns w rs).length = w.length := by induction rs <;> simp_all [columns]

theorem sumIneq (h : Fits w cuts s x) (rs : List Row) (good : rs.all (Row.ok w cuts)) :
    floorSum w s rs ≤ dot (columns w rs) x := by
  induction rs with
  | nil => simp [floorSum, columns, ← h.1, dotFlat]
  | cons r rs ih =>
    simp only [List.all_cons, Bool.and_eq_true] at good
    have hm := good.1
    simp only [Row.ok, decide_eq_true_eq] at hm
    rw [columns, dotAddRow _ _ _ _ ((lenColumns _ _).trans hm.2.symm)]
    simpa only [floorSum, List.map_cons, List.sum_cons] using
      Int.add_le_add (oneRow h r good.1) (ih good.2)

def checkDual (w : List Int) (cuts : List Cut) (s k : Int) (rs : List Row) : Bool :=
  rs.all (Row.ok w cuts) &&
  decide (columns w rs = List.replicate w.length k ∧ k * (100*s) < floorSum w s rs)

theorem excludes (rs : List Row) (k : Int) (checked : checkDual w cuts s k rs) :
    ∀ x, ¬ Fits w cuts s x := by
  intro x h
  simp only [checkDual, Bool.and_eq_true, decide_eq_true_eq] at checked
  have bound := sumIneq h rs checked.1
  rw [checked.2.1, ← h.1, dotFlat, h.2.1] at bound
  exact (Int.not_le.mpr checked.2.2) bound

theorem timesSum (j : Int) (x : List Int) :
    (x.map (· * j)).sum = x.sum * j := by
  induction x <;> simp_all [Int.add_mul]

theorem timesSelected (j : Int) (m : Mask) (x : List Int) :
    selected m (x.map (· * j)) = selected m x * j := by
  induction m generalizing x with
  | nil => simp [selected]
  | cons b bs ih => cases x <;> cases b <;> simp [selected, ih, Int.add_mul]

theorem Fits.raise (h : Fits w cuts s x) {j : Int} (hj : 0 < j) :
    Fits w cuts (s*j) (x.map (· * j)) := by
  refine ⟨by rw [List.length_map, h.1], by rw [timesSum, h.2.1, Int.mul_assoc], ?_⟩
  intro c hc m hm
  rw [timesSelected, ← Int.mul_assoc, h.2.2 c hc m hm]
  exact (Int.mul_le_mul_right hj).symm

theorem excludesCoarser {p : Nat} (no : ∀ x, ¬ Fits w cuts (10^p) x) :
    ∀ d : Nat, d ≤ p → ∀ x, ¬ Fits w cuts (10^d) x := by
  intro d hd x h
  have hw := h.raise (j := (10 : Int) ^ (p-d)) (Int.pow_pos (by decide))
  rw [← Int.pow_add, Nat.add_sub_of_le hd] at hw
  exact no _ hw

end Calibrate
