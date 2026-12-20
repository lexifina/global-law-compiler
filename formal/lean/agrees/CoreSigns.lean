namespace Juris
def follow : List Bool → Bool → Bool
  | [], b => b
  | s::ss, b => if s then !(follow ss b) else follow ss b

theorem complements (ss : List Bool) : follow ss true = !follow ss false := by
  induction ss with
  | nil => rfl
  | cons s ss ih => cases s <;> simp [follow,ih]

end Juris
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

end Transition
#print axioms Juris.follow
#print axioms Juris.complements
#print axioms Transition.chain
#print axioms Transition.line
#print axioms Transition.only
#print axioms Transition.closed
