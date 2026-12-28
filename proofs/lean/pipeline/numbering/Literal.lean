-- proof-id: pf-ba3abca734e9
import Std
namespace Juris
variable {A : Type} [DecidableEq A]

def dupTest : List A → Bool
  | [] => false
  | a::xs => decide (a ∈ xs) || dupTest xs

theorem duplicate_spec (xs : List A) : dupTest xs = true ↔ ¬xs.Nodup := by
  induction xs with
  | nil => simp [dupTest]
  | cons a xs ih => simp only [dupTest,List.nodup_cons,Bool.or_eq_true,decide_eq_true_eq,ih]; grind

/-- The lists are ordered. A jump is positive, not an arbitrary missing integer. -/
def adj (p : A → A → Bool) : List A → Bool
  | a::b::xs => p a b || adj p (b::xs)
  | _ => false

omit [DecidableEq A] in
theorem adjacent_spec (p : A → A → Bool) (xs : List A) :
    adj p xs = true ↔ ∃ l a b r, xs = l ++ a :: b :: r ∧ p a b = true := by
  induction xs with
  | nil => simp [adj]
  | cons x xs ih =>
    constructor
    · intro h
      cases xs with
      | nil => simp [adj] at h
      | cons y ys =>
        rw [adj, Bool.or_eq_true, ih] at h
        rcases h with h | ⟨l,a,b,r,e,h⟩
        · exact ⟨[],x,y,ys,rfl,h⟩
        · exact ⟨x::l,a,b,r,by simp [e],h⟩
    · rintro ⟨l,a,b,r,e,h⟩
      cases l with
      | nil => simp at e; rcases e with ⟨rfl,rfl⟩; simp [adj,h]
      | cons z zs =>
        simp at e; have k := ih.mpr ⟨zs,a,b,r,e.2,h⟩
        cases xs with
        | nil => simp [adj] at k
        | cons y ys => rw [adj,Bool.or_eq_true]; exact Or.inr k

def jumps (xs : List Int) := adj (fun a b => decide (b > a + 1)) xs
def doubled (xs : List A) := adj (fun a b => decide (a = b)) xs

theorem jump_spec (xs : List Int) : jumps xs = true ↔
    ∃ l a b r, xs = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b := by
  have h (a b : Int) : b > a + 1 ↔ ∃ z, a < z ∧ z < b := by
    constructor
    · intro g; exact ⟨a+1,by omega,g⟩
    · rintro ⟨z,g,j⟩; omega
  simp only [jumps, adjacent_spec, decide_eq_true_eq,h]

theorem doubled_spec (xs : List A) : doubled xs = true ↔ ∃ l a r, xs = l ++ a :: a :: r := by
  simp only [doubled,adjacent_spec, decide_eq_true_eq]; grind

def dropOne : List A → List A → Bool
  | _, [] => false
  | [], _::ys => decide (ys = [])
  | x::xs, y::ys => decide (x::xs = ys) || (decide (x=y) && dropOne xs ys)

theorem omission_spec (xs ys : List A) : dropOne xs ys = true ↔
    ∃ l a r, xs = l ++ r ∧ ys = l ++ a :: r := by
  induction ys generalizing xs with
  | nil => cases xs <;> simp [dropOne]
  | cons y ys ih =>
    constructor
    · intro h
      cases xs with
      | nil => simp [dropOne] at h; exact ⟨[],y,[],rfl,by simp [h]⟩
      | cons x xs =>
        simp only [dropOne,Bool.or_eq_true,Bool.and_eq_true,decide_eq_true_eq,ih] at h
        rcases h with h | ⟨rfl,l,a,r,e,g⟩
        · exact ⟨[],y,ys,h,rfl⟩
        · exact ⟨x::l,a,r,by simp [e],by simp [g]⟩
    · rintro ⟨l,a,r,e,g⟩
      cases l with
      | nil => simp at e g; subst r; cases xs <;> simp [dropOne,g]
      | cons z l =>
        simp at g; subst xs; rw [List.cons_append,dropOne]
        simp [g.1,ih _ |>.mpr ⟨l,a,r,rfl,g.2⟩]

def pairDiff (a b : A) := !decide (a = b)

theorem compare_spec (a b : A) : pairDiff a b = true ↔ ¬∃ x, x=a ∧ x=b := by simp [pairDiff]

def leap (y : Nat) : Prop := y%400 = 0 ∨ (y%4 = 0 ∧ y%100 ≠ 0)
instance (y) : Decidable (leap y) := by unfold leap; infer_instance

def monthDays (y m : Nat) := if m = 2 then (if leap y then 29 else 28)
  else if m ∈ [4,6,9,11] then 30 else 31

def greg (y m d : Nat) : Prop := 0 < y ∧ y ≤ 9999 ∧ 0 < m ∧ m ≤ 12 ∧ 1 ≤ d ∧ d ≤ monthDays y m

def badDate (y m d : Nat) : Bool := decide (y = 0 ∨ y > 9999 ∨ m = 0 ∨ m > 12 ∨ d = 0 ∨ monthDays y m < d)

theorem calendar_spec (y m d : Nat) : badDate y m d = true ↔ ¬greg y m d := by
  simp only [badDate,decide_eq_true_eq,greg]; omega
end Juris

/-! Controls: a gap of one is no jump, the century rule is applied, and two missing members are not one. -/
example : Juris.jumps [1,3] = true ∧ Juris.jumps [1,2,3] = false := by decide
example : Juris.badDate 1900 2 29 = true ∧ Juris.badDate 2000 2 29 = false := by decide
example : Juris.dropOne [1,3] [1,2,3] = true ∧ Juris.dropOne [1,4] [1,2,3,4] = false := by decide
