-- proof-id: pf-79dc218453a4
import Juris
namespace Transition
open Juris

/-- Each step is a revocable or non-revocable copy. Record *every* intermediate
    truth value rather than only the truth of the first clause. -/
inductive Agrees : List Bool → Bool → List Bool → Prop where
 | stop (v) : Agrees [] v [v]
 | step {tail v w seen} (s) (ok : Agrees tail v (w::seen)) :
   Agrees (s::tail) v ((if s then !w else w)::w::seen)

def chain : List Bool → Bool → List Bool
 | [],v => [v]
 | s::ss,v => follow (s::ss) v :: chain ss v

theorem line (ss : List Bool) (v : Bool) :
    ∃ t, chain ss v = follow ss v :: t ∧ Agrees ss v (follow ss v :: t) := by
  induction ss with
  | nil => exact ⟨[],rfl,.stop v⟩
  | cons s ss ih =>
    obtain ⟨t,e,h⟩ := ih
    exact ⟨follow ss v :: t,by rw [chain,e],.step s h⟩

theorem only {ss : List Bool} {v : Bool} {xs : List Bool} (ok : Agrees ss v xs) :
    xs = chain ss v := by
  induction ok with
  | stop => rfl
  | @step ss v w seen s ok ih =>
    obtain ⟨t,e,_⟩ := line ss v
    rw [e] at ih
    obtain ⟨rfl,rfl⟩ := List.cons.inj ih
    rw [chain,e,follow]

/-- A ring requires its last endpoint to be the same as the first. -/
theorem closed (ss : List Bool) (v : Bool) :
    (∃ t, Agrees ss v (v::t)) ↔ follow ss false = false := by
  have cm := complements ss
  have h : follow ss v = v ↔ follow ss false = false := by
    cases v <;> simp [cm]
  rw [← h]
  obtain ⟨t,e,p⟩ := line ss v
  constructor
  · rintro ⟨y,r⟩
    exact (List.cons.inj ((only r).trans e)).1.symm
  · intro f; rw [f] at p; exact ⟨_,p⟩

/- A nested exception with any number of sibling exceptions. An evaluation
    stores actual guard results; their interpretation is outside this machine. -/
mutual
 inductive Node where
 | guard : Bool → Forest → Node
 inductive Forest where
 | empty
 | more : Node → Forest → Forest
end

mutual
 def applyRule : Node → Bool
  | .guard g others => g && !blocks others
 def blocks : Forest → Bool
  | .empty => false
  | .more n rest => applyRule n || blocks rest
end

/-- Stack entries include an accumulator over the current siblings. -/
inductive Ins where
 | openList
 | closeRule : Bool → Ins
 | merge

def execute : List Ins → List Bool → Option (List Bool)
 | [],st => some st
 | .openList::p,st => execute p (false::st)
 | .closeRule g::p,b::st => execute p ((g && !b)::st)
 | .merge::p,b::a::st => execute p ((a || b)::st)
 | _,_ => none

mutual
 def code : Node → List Ins → List Ins
  | .guard g others,p => siblings others (.closeRule g :: p)
 def siblings : Forest → List Ins → List Ins
  | .empty,p => .openList::p
  | .more n rest,p => code n (siblings rest (.merge::p))
end

mutual
 theorem compile (n : Node) (p : List Ins) (st : List Bool) :
    execute (code n p) st = execute p (applyRule n :: st) := by
    cases n with
    | guard g others => rw [code,forest,execute,applyRule]
 theorem forest (ns : Forest) (p : List Ins) (st : List Bool) :
    execute (siblings ns p) st = execute p (blocks ns :: st) := by
    cases ns with
    | empty => rw [siblings,execute,blocks]
    | more n rest => rw [siblings,compile,forest rest,execute,blocks]
end

theorem exactTrace (n : Node) (v : Bool) :
    execute (code n []) [] = some [v] ↔ applyRule n = v := by
  simp [compile,execute]

/- An independent calendar specification: start on day zero and make
   one-day steps. It has no division by leap-year periods and no sums. -/
inductive Elapsed : Nat → Nat → Nat → Nat → Prop where
 | epoch : Elapsed 1 1 1 0
 | day {y m d n} (p : Elapsed y m d n) (h : d < monthDays y m) : Elapsed y m (d+1) (n+1)
 | month {y m n} (p : Elapsed y m (monthDays y m) n) (h : m < 12) : Elapsed y (m+1) 1 (n+1)
 | year {y n} (p : Elapsed y 12 (monthDays y 12) n) : Elapsed (y+1) 1 1 (n+1)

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

/-- The non-leap branch is what is expensive as one `omega` call: it must split on three remainders at once. Here each quotient
is stepped by itself first, and the last step has no division left. -/
theorem annual (y : Nat) (hy : 0 < y) :
    ordinal (y+1) 1 1 = ordinal y 12 (monthDays y 12) + 1 := by
  have e : ((List.range (12-1)).map (fun i => monthDays y (i+1))).sum = 306 + monthDays y 2 := by
    change 31+(monthDays y 2+(31+(30+(31+(30+(31+(31+(30+(31+(30+0)))))))))) = _; omega
  have a : ordinal (y+1) 1 1 = 365*y+(y/4-y/100+y/400) := rfl
  have b : ordinal y 12 (monthDays y 12) = 365*(y-1)+((y-1)/4-(y-1)/100+(y-1)/400)+(306+monthDays y 2)+30 := by
    rw [← e]; rfl
  have h4 : y%4 = 0 ∧ y/4 = (y-1)/4+1 ∨ y%4 ≠ 0 ∧ y/4 = (y-1)/4 := by omega
  have h100 : y%100 = 0 ∧ y/100 = (y-1)/100+1 ∨ y%100 ≠ 0 ∧ y/100 = (y-1)/100 := by omega
  have h400 : y%400 = 0 ∧ y/400 = (y-1)/400+1 ∨ y%400 ≠ 0 ∧ y/400 = (y-1)/400 := by omega
  have k1 : y%100 = 0 → y%4 = 0 := by omega
  have k2 : y%400 = 0 → y%100 = 0 := by omega
  have l1 : (y-1)/100 ≤ (y-1)/4 := by omega
  have m : leap y ∧ monthDays y 2 = 29 ∨ ¬ leap y ∧ monthDays y 2 = 28 := by
    by_cases h : leap y
    · exact .inl ⟨h,ite_eq_left h⟩
    · exact .inr ⟨h,ite_eq_right h⟩
  rw [a,b]; unfold leap at m
  generalize monthDays y 2 = f at *
  generalize y%4 = r4 at *; generalize y%100 = r100 at *; generalize y%400 = r400 at *
  generalize y/4 = q4 at *; generalize y/100 = q100 at *; generalize y/400 = q400 at *
  generalize (y-1)/4 = p4 at *; generalize (y-1)/100 = p100 at *; generalize (y-1)/400 = p400 at *
  clear a b e
  omega

theorem elapsedOrdinal {y m d n : Nat} (p : Elapsed y m d n) :
    1 ≤ y ∧ 1 ≤ m ∧ 1 ≤ d ∧ ordinal y m d = n := by
  induction p with
  | epoch => exact ⟨by decide,by decide,by decide,rfl⟩
  | day p h ih =>
    rcases ih with ⟨a,b,c,e⟩
    refine ⟨a,b,by omega,?_⟩
    simp only [ordinal] at e ⊢; omega
  | month p h ih =>
    rcases ih with ⟨a,b,_,e⟩
    exact ⟨a,by omega,by decide,by rw [turn _ _ b,e]⟩
  | year p ih =>
    rcases ih with ⟨a,_,_,e⟩
    exact ⟨by omega,by decide,by decide,by rw [annual _ a,e]⟩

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

/-- A date that exists in the calendar, of any year from 1 on. -/
def Real (y m d : Nat) : Prop := 0 < y ∧ 1 ≤ m ∧ m ≤ 12 ∧ 1 ≤ d ∧ d ≤ monthDays y m

/-- Exact, every four numbers: the count of days reaches a date after n steps iff the date exists and has number n.
`greg` also asks for a year up to 9999, which is not needed. -/
theorem elapsed_iff (y m d n : Nat) : Elapsed y m d n ↔ Real y m d ∧ ordinal y m d = n := by
  constructor
  · intro h
    have r : m ≤ 12 ∧ d ≤ monthDays y m := by
      induction h with
      | epoch => decide
      | day _ h ih => exact ⟨ih.1,h⟩
      | month _ h ih => exact ⟨h,daysPos _ _⟩
      | year _ ih => exact ⟨by decide,daysPos _ _⟩
    obtain ⟨a,b,c,e⟩ := elapsedOrdinal h
    exact ⟨⟨a,b,r.1,c,r.2⟩,e⟩
  · rintro ⟨⟨a,b,c,e,f⟩,h⟩
    obtain ⟨r,p⟩ := inMonth (firstOf (yearStart y a) m b c) d e f
    rw [← h,(elapsedOrdinal p).2.2.2]; exact p

theorem week_any {y m d w : Nat} (ok : Real y m d) (idx : w < 7) :
    decide (ordinal y m d % 7 ≠ w) = true ↔ ¬ ∃ k, Elapsed y m d (7*k+w) := by
  simp only [elapsed_iff, ok, true_and, weekday_spec y m d w idx]

theorem dayProof {y m d : Nat} (ok : greg y m d) (n : Nat) :
    Elapsed y m d n ↔ ordinal y m d = n :=
  (elapsed_iff y m d n).trans (and_iff_right ⟨ok.1,ok.2.2⟩)

theorem week {y m d w : Nat} (ok : greg y m d) (idx : w < 7) :
    decide (ordinal y m d % 7 ≠ w) = true ↔ ¬ ∃ k, Elapsed y m d (7*k+w) :=
  week_any ⟨ok.1,ok.2.2⟩ idx

end Transition
