/-!
WllLemmas.Force. A checked computation repeats work when the kernel substitutes a value it has not yet worked out. These
combinators work a value out once and hand the finished value on; each is equal to plain application, so a fast form of
a function is proved equal to the function itself.
-/
namespace WllLemmas.Force

/-- Work out a number, then go on. -/
noncomputable def nat {α : Sort u} (n : Nat) (k : Nat → α) : α := Nat.casesOn (motive := fun _ => α) n (k 0) (fun m => k (Nat.succ m))
@[simp] theorem nat_eq {α : Sort u} (n : Nat) (k : Nat → α) : nat n k = k n := by cases n <;> rfl

/-- Work out a truth value, then go on. -/
noncomputable def bool {α : Sort u} (b : Bool) (k : Bool → α) : α := Bool.casesOn (motive := fun _ => α) b (k false) (k true)
@[simp] theorem bool_eq {α : Sort u} (b : Bool) (k : Bool → α) : bool b k = k b := by cases b <;> rfl

/-- Work out a pair of numbers, then go on. -/
noncomputable def pair {α : Sort u} (p : Nat × Nat) (k : Nat × Nat → α) : α := nat p.1 fun a => nat p.2 fun b => k (a, b)
@[simp] theorem pair_eq {α : Sort u} (p : Nat × Nat) (k : Nat × Nat → α) : pair p k = k p := by simp [pair]

/-- Work out a list, each member with `f`, then go on. -/
noncomputable def listWith {β α : Type} (f : β → (β → α) → α) (l : List β) : (List β → α) → α :=
  List.rec (motive := fun _ => (List β → α) → α) (fun k => k []) (fun x _ ih k => f x fun y => ih fun ys => k (y :: ys)) l
theorem listWith_eq {β α : Type} (f : β → (β → α) → α) (hf : ∀ x k, f x k = k x) (l : List β) (k : List β → α) :
    listWith f l k = k l := by
  induction l generalizing k with
  | nil => rfl
  | cons x xs ih => exact (hf _ _).trans (ih _)

noncomputable def nats {α : Type} (l : List Nat) (k : List Nat → α) : α := listWith nat l k
@[simp] theorem nats_eq {α : Type} (l : List Nat) (k : List Nat → α) : nats l k = k l := listWith_eq _ nat_eq l k
noncomputable def pairs {α : Type} (l : List (Nat × Nat)) (k : List (Nat × Nat) → α) : α := listWith pair l k
@[simp] theorem pairs_eq {α : Type} (l : List (Nat × Nat)) (k : List (Nat × Nat) → α) : pairs l k = k l :=
  listWith_eq _ pair_eq l k
noncomputable def rows {α : Type} (l : List (List Nat)) (k : List (List Nat) → α) : α := listWith nats l k
@[simp] theorem rows_eq {α : Type} (l : List (List Nat)) (k : List (List Nat) → α) : rows l k = k l :=
  listWith_eq _ nats_eq l k

end WllLemmas.Force
