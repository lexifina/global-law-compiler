import Steps
namespace Juris
theorem weekday_spec (y m d w : Nat) (ok : w < 7) : decide (ordinal y m d % 7 ≠ w) = true ↔
    ¬∃ weeks, ordinal y m d = 7*weeks+w := by
  rw [decide_eq_true_eq]; apply not_congr
  constructor
  · intro e; exact ⟨ordinal y m d / 7,by omega⟩
  · rintro ⟨k,h⟩; omega
end Juris
namespace Transition
open Juris
theorem daysPos (y m : Nat) : 1 ≤ monthDays y m := by
  unfold monthDays
  split <;> split <;> decide

theorem turn (y m : Nat) (pos : 1 ≤ m) :
    ordinal y (m+1) 1 = ordinal y m (monthDays y m) + 1 := by
  obtain ⟨m,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show m ≠ 0 by omega)
  have h := daysPos y (m+1)
  simp only [ordinal,Nat.succ_eq_add_one,Nat.add_sub_cancel,List.range_succ,List.map_append,List.map_cons,
    List.map_nil,List.sum_append,List.sum_cons,List.sum_nil]
  omega

theorem annual (y : Nat) (hy : 0 < y) :
    ordinal (y+1) 1 1 = ordinal y 12 (monthDays y 12) + 1 := by
  have e : ((List.range (12-1)).map (fun i => monthDays y (i+1))).sum =
      (if leap y then 335 else 334) := by
    by_cases h : leap y <;> simp [show List.range (12-1) = [0,1,2,3,4,5,6,7,8,9,10] by rfl,monthDays,h]
  have md : monthDays y 12 = 31 := rfl
  simp only [ordinal,Nat.add_sub_cancel,e,md]
  simp only [show List.range (1-1) = [] by rfl,List.map_nil,List.sum_nil]
  unfold leap
  split <;> omega

theorem inMonth {y m : Nat} (start : ∃ n, Elapsed y m 1 n)
    (d : Nat) (p : 1 ≤ d) (q : d ≤ monthDays y m) : ∃ n, Elapsed y m d n := by
  induction d with
  | zero => omega
  | succ d ih =>
    by_cases z : d = 0
    · subst d; exact start
    · obtain ⟨n,h⟩ := ih (by omega) (by omega)
      exact ⟨_,.day h q⟩

theorem firstOf {y : Nat} (start : ∃ n, Elapsed y 1 1 n)
    (m : Nat) (p : 1 ≤ m) (q : m ≤ 12) : ∃ n, Elapsed y m 1 n := by
  induction m with
  | zero => omega
  | succ m ih =>
    by_cases z : m = 0
    · subst m; exact start
    · obtain ⟨n,h⟩ := inMonth (ih (by omega) (by omega)) _ (daysPos y m) (by omega)
      exact ⟨_,.month h q⟩

theorem yearStart (y : Nat) (p : 0 < y) : ∃ n, Elapsed y 1 1 n := by
  induction y with
  | zero => omega
  | succ y ih =>
    by_cases z : y = 0
    · subst y; exact ⟨_,.epoch⟩
    · obtain ⟨n,h⟩ := inMonth (firstOf (ih (by omega)) 12 (by decide) (by decide)) _ (daysPos y 12) (by omega)
      exact ⟨_,.year h⟩

-- Consolidate the ordinal and day-limit inductions. No upper year bound.
theorem bounds {y m d n : Nat} (p : Elapsed y m d n) :
    0 < y ∧ 0 < m ∧ m ≤ 12 ∧ 1 ≤ d ∧ d ≤ monthDays y m ∧ ordinal y m d = n := by
  induction p with
  | epoch => exact ⟨by decide, by decide, by decide, by decide, daysPos _ _, rfl⟩
  | day p h ih =>
    obtain ⟨hy,hm,cap,hd,_,eq⟩ := ih
    refine ⟨hy,hm,cap,by omega,h,?_⟩
    simp only [ordinal] at eq ⊢; omega
  | month p h ih =>
    obtain ⟨hy,hm,_,_,_,eq⟩ := ih
    exact ⟨hy,by omega,h,by decide,daysPos _ _,by rw [turn _ _ hm,eq]⟩
  | year p ih =>
    obtain ⟨hy,_,_,_,_,eq⟩ := ih
    exact ⟨by omega,by decide,by decide,by decide,daysPos _ _,by rw [annual _ hy,eq]⟩

-- The proleptic arithmetic domain is wider than the format accepted by greg.
def classify (x : Week.Input) : Option Bool :=
  let (y,m,d,_) := x
  if 0 < y ∧ 0 < m ∧ m ≤ 12 ∧ 1 ≤ d ∧ d ≤ monthDays y m
    then some (Week.flag x) else none

theorem calendar (x : Week.Input) (out : Option Bool) :
    classify x = out ↔
    match out with
    | none => ¬∃ n, Elapsed x.1 x.2.1 x.2.2.1 n
    | some b => ∃ n, Elapsed x.1 x.2.1 x.2.2.1 n ∧
        (b = true ↔ ¬∃ k, n = 7*k + x.2.2.2.val) := by
  rcases x with ⟨y,m,d,w⟩
  have eq : ∀ n, Elapsed y m d n → ordinal y m d = n :=
    fun _ p => (bounds p).2.2.2.2.2
  by_cases ok : 0 < y ∧ 0 < m ∧ m ≤ 12 ∧ 1 ≤ d ∧ d ≤ monthDays y m
  · have val : classify (y,m,d,w) = some (Week.flag (y,m,d,w)) := by simp [classify,ok]
    obtain ⟨hy,hm,cap,hd,lim⟩ := ok
    obtain ⟨n,p⟩ := inMonth (firstOf (yearStart y hy) m hm cap) d hd lim
    rw [val]
    cases out with
    | none => exact iff_of_false (by simp) (fun no => no ⟨n,p⟩)
    | some b =>
      have link : Week.flag (y,m,d,w) = true ↔ ¬∃ k, ordinal y m d = 7*k+w.val :=
        weekday_spec y m d w.val w.isLt
      constructor
      · intro e
        exact ⟨_,p,by rw [← Option.some.inj e,← eq _ p]; exact link⟩
      · rintro ⟨r,q,h⟩
        rw [← eq _ q] at h
        exact congrArg some (Bool.eq_iff_iff.mpr (link.trans h.symm))
  · have absent : ∀ n, ¬Elapsed y m d n := by
      intro n p
      obtain ⟨a,b,c,e,f,_⟩ := bounds p
      exact ok ⟨a,b,c,e,f⟩
    cases out <;> simp [classify,ok,absent]
end Transition
