import Juris.Certificate
open Juris
namespace Slice40

def refs (ss : List ProofStep) := ss.flatMap Prod.snd

def agree (slots : List Nat) (a b : DB) :=
 a.size = b.size ∧ ∀ i ∈ slots, a[i]? = b[i]?

private theorem sameHint (a b : DB) (hs : List Nat) (e : agree hs a b) (t : List Lit) :
    rup a t hs = rup b t hs := by
 induction hs generalizing t with
 | nil => rfl
 | cons i hs ih =>
    have r := ih ⟨e.1, fun j hj => e.2 j (List.mem_cons_of_mem _ hj)⟩
    rw [rup, rup, e.2 i (by simp)]
    split
    · rfl
    · split <;> first | rfl | apply r

theorem transport (ss : List ProofStep) (a b : DB) (e : agree (refs ss) a b) :
    replay a ss = replay b ss := by
 induction ss generalizing a b with
 | nil => rfl
 | cons ch ss ih =>
    obtain ⟨c,h⟩ := ch
    have s : agree h a b := ⟨e.1, fun i hi => e.2 i (by simp [refs,hi])⟩
    have t : agree (refs ss) (a.push c) (b.push c) := by
      constructor
      · simp [e.1]
      intro i hi
      have q := e.2 i (by simp only [refs,List.flatMap_cons,List.mem_append]; exact Or.inr hi)
      simp only [Array.getElem?_push,e.1,q]
    rw [replay,replay,sameHint a b h s c,ih _ _ t]

-- No model hypothesis. Even if the unreferenced clauses are all waived,
-- every valuation must violate a referenced clause of the *input*.
theorem localize (ss : List ProofStep) (a : DB) (h : replay a ss = true) :
    ∀ v : State, ∃ i ∈ refs ss, ∃ c, a[i]? = some c ∧ ∀ l ∈ c, v l.1 ≠ l.2 := by
 intro v
 classical
 apply Classical.byContradiction; intro bad
 let f : Fin a.size → List Lit := fun i => if i.val ∈ refs ss then a[i.val] else [(0,v 0)]
 let b := Array.ofFn f
 have e : agree (refs ss) a b := by
   refine ⟨by simp [b], ?_⟩
   intro i hi
   by_cases s : i < a.size
   · simp [b,s,f,hi]
   · rw [Array.getElem?_eq_none (Nat.le_of_not_gt s)]
     simp [b,s]
 rw [transport ss a b e] at h
 apply replay_spec b ss h v
 intro c hc
 obtain ⟨i,hi,eq⟩ := Array.mem_iff_getElem.mp hc
 have s : i < a.size := by simpa [b] using hi
 have ce : f ⟨i,s⟩ = c := by simpa [b] using eq
 rw [← ce]
 by_cases d : i ∈ refs ss
 · simp only [f, d, ite_true]
   apply Classical.byContradiction; intro none
   exact bad ⟨i,d,a[i],Array.getElem?_eq_getElem s,fun l hl p => none ⟨l,hl,p⟩⟩
 · simp [f,d]
#print axioms localize
#print axioms transport
end Slice40

open Slice40
set_option maxRecDepth 4096
def a0 : DB := #[[(0,true),(1,true),(2,true),(3,true)],[(0,true),(1,true)],[(0,true),(2,true)],[(2,true),(3,true)],[(1,true),(3,true)],[(1,true),(2,true)],[(0,false),(1,false)],[(0,false),(2,false)],[(0,false),(3,false)],[(1,false),(2,false)],[(1,false),(3,false)],[(2,false),(3,false)]]
def ss0 : List ProofStep := [([(0,true)],[1,2,9]),([(0,false)],[6,4,5,7]),([],[12,6,4,5,7])]
example : ∀ v : State, ∃ i ∈ refs ss0, ∃ c, a0[i]? = some c ∧ ∀ l ∈ c, v l.1 ≠ l.2 :=
 localize ss0 a0 (by decide +kernel)
#eval replay #[[(0,true),(1,true),(2,true),(3,true)],[(0,true),(1,true)],[(0,true),(2,true)],[(2,true),(3,true)],[(1,true),(3,true)],[(1,true),(2,true)],[(0,false),(1,false)],[(0,false),(2,false)],[(0,false),(3,false)],[(1,false),(2,false)],[(1,false),(3,false)],[(2,false),(3,false)]] [([(0,true)],[1,2,9]),([(0,false)],[6,4,5,7]),([],[12,6,4,5,7])]
#eval replay #[[(4,true),(4,false)],[(0,true),(1,true)],[(0,true),(2,true)],[(4,true),(4,false)],[(1,true),(3,true)],[(1,true),(2,true)],[(0,false),(1,false)],[(0,false),(2,false)],[(4,true),(4,false)],[(1,false),(2,false)],[(4,true),(4,false)],[(4,true),(4,false)]] [([(0,true)],[1,2,9]),([(0,false)],[6,4,5,7]),([],[12,6,4,5,7])]
#eval replay #[[(0,true),(1,true),(2,true),(3,true)],[(0,true),(1,true)],[(0,true),(2,true)],[(2,true),(3,true)],[(1,true),(3,true)],[(1,true),(2,true)],[(0,false),(1,false)],[(0,false),(2,false)],[(0,false),(3,false)],[(1,false),(2,false)],[(1,false),(3,false)],[(2,false),(3,false)]] []
#eval replay #[[(0,true),(1,true),(2,true),(3,true)],[(0,true),(1,true)],[(0,true),(2,true)],[(2,true),(3,true)],[(1,true),(3,true)],[(1,true),(2,true)],[(0,false),(1,false)],[(0,false),(2,false)],[(0,false),(3,false)],[(1,false),(2,false)],[(1,false),(3,false)],[(2,false),(3,false)]] [([],[12])]
#eval replay #[[(4,true),(4,false)],[(4,true),(4,false)],[(0,true),(2,true)],[(4,true),(4,false)],[(1,true),(3,true)],[(1,true),(2,true)],[(0,false),(1,false)],[(0,false),(2,false)],[(4,true),(4,false)],[(1,false),(2,false)],[(4,true),(4,false)],[(4,true),(4,false)]] [([(0,true)],[1,2,9]),([(0,false)],[6,4,5,7]),([],[12,6,4,5,7])]
#eval replay #[[(4,true),(4,false)],[(0,true),(1,true)],[(4,true),(4,false)],[(4,true),(4,false)],[(1,true),(3,true)],[(1,true),(2,true)],[(0,false),(1,false)],[(0,false),(2,false)],[(4,true),(4,false)],[(1,false),(2,false)],[(4,true),(4,false)],[(4,true),(4,false)]] [([(0,true)],[1,2,9]),([(0,false)],[6,4,5,7]),([],[12,6,4,5,7])]
#eval replay #[[(4,true),(4,false)],[(0,true),(1,true)],[(0,true),(2,true)],[(4,true),(4,false)],[(1,true),(3,true)],[(4,true),(4,false)],[(0,false),(1,false)],[(0,false),(2,false)],[(4,true),(4,false)],[(1,false),(2,false)],[(4,true),(4,false)],[(4,true),(4,false)]] [([(0,true)],[1,2,9]),([(0,false)],[6,4,5,7]),([],[12,6,4,5,7])]
#eval replay #[[(4,true),(4,false)],[(0,true),(1,true)],[(0,true),(2,true)],[(4,true),(4,false)],[(1,true),(3,true)],[(1,true),(2,true)],[(4,true),(4,false)],[(0,false),(2,false)],[(4,true),(4,false)],[(1,false),(2,false)],[(4,true),(4,false)],[(4,true),(4,false)]] [([(0,true)],[1,2,9]),([(0,false)],[6,4,5,7]),([],[12,6,4,5,7])]
#eval replay #[[(4,true),(4,false)],[(0,true),(1,true)],[(0,true),(2,true)],[(4,true),(4,false)],[(1,true),(3,true)],[(1,true),(2,true)],[(0,false),(1,false)],[(4,true),(4,false)],[(4,true),(4,false)],[(1,false),(2,false)],[(4,true),(4,false)],[(4,true),(4,false)]] [([(0,true)],[1,2,9]),([(0,false)],[6,4,5,7]),([],[12,6,4,5,7])]
#eval replay #[[(4,true),(4,false)],[(0,true),(1,true)],[(0,true),(2,true)],[(4,true),(4,false)],[(1,true),(3,true)],[(1,true),(2,true)],[(0,false),(1,false)],[(0,false),(2,false)],[(4,true),(4,false)],[(4,true),(4,false)],[(4,true),(4,false)],[(4,true),(4,false)]] [([(0,true)],[1,2,9]),([(0,false)],[6,4,5,7]),([],[12,6,4,5,7])]
def a1 : DB := #[[(0,true)],[(0,false)]]
def ss1 : List ProofStep := [([],[0,1])]
example : ∀ v : State, ∃ i ∈ refs ss1, ∃ c, a1[i]? = some c ∧ ∀ l ∈ c, v l.1 ≠ l.2 :=
 localize ss1 a1 (by decide +kernel)
#eval replay #[[(0,true)],[(0,false)]] [([],[0,1])]
#eval replay #[[(0,true)],[(0,false)]] [([],[0,1])]
#eval replay #[[(0,true)],[(0,false)]] []
#eval replay #[[(0,true)],[(0,false)]] [([],[2])]
#eval replay #[[(1,true),(1,false)],[(0,false)]] [([],[0,1])]
#eval replay #[[(0,true)],[(1,true),(1,false)]] [([],[0,1])]
def a2 : DB := #[[(0,true)],[(0,false)]]
def ss2 : List ProofStep := [([],[0,1])]
example : ∀ v : State, ∃ i ∈ refs ss2, ∃ c, a2[i]? = some c ∧ ∀ l ∈ c, v l.1 ≠ l.2 :=
 localize ss2 a2 (by decide +kernel)
#eval replay #[[(0,true)],[(0,false)]] [([],[0,1])]
#eval replay #[[(0,true)],[(0,false)]] [([],[0,1])]
#eval replay #[[(0,true)],[(0,false)]] []
#eval replay #[[(0,true)],[(0,false)]] [([],[2])]
#eval replay #[[(1,true),(1,false)],[(0,false)]] [([],[0,1])]
#eval replay #[[(0,true)],[(1,true),(1,false)]] [([],[0,1])]
def a3 : DB := #[[(0,true),(1,true),(2,true)],[(1,true)],[(1,true),(2,true)],[(2,true)],[(0,true),(2,true)],[(0,true)],[(0,true),(1,true)],[(2,true)],[(1,true),(2,true)],[(1,true)],[(0,false),(1,false),(2,false)]]
def ss3 : List ProofStep := [([],[1,3,5,10])]
example : ∀ v : State, ∃ i ∈ refs ss3, ∃ c, a3[i]? = some c ∧ ∀ l ∈ c, v l.1 ≠ l.2 :=
 localize ss3 a3 (by decide +kernel)
#eval replay #[[(0,true),(1,true),(2,true)],[(1,true)],[(1,true),(2,true)],[(2,true)],[(0,true),(2,true)],[(0,true)],[(0,true),(1,true)],[(2,true)],[(1,true),(2,true)],[(1,true)],[(0,false),(1,false),(2,false)]] [([],[1,3,5,10])]
#eval replay #[[(3,true),(3,false)],[(1,true)],[(3,true),(3,false)],[(2,true)],[(3,true),(3,false)],[(0,true)],[(3,true),(3,false)],[(3,true),(3,false)],[(3,true),(3,false)],[(3,true),(3,false)],[(0,false),(1,false),(2,false)]] [([],[1,3,5,10])]
#eval replay #[[(0,true),(1,true),(2,true)],[(1,true)],[(1,true),(2,true)],[(2,true)],[(0,true),(2,true)],[(0,true)],[(0,true),(1,true)],[(2,true)],[(1,true),(2,true)],[(1,true)],[(0,false),(1,false),(2,false)]] []
#eval replay #[[(0,true),(1,true),(2,true)],[(1,true)],[(1,true),(2,true)],[(2,true)],[(0,true),(2,true)],[(0,true)],[(0,true),(1,true)],[(2,true)],[(1,true),(2,true)],[(1,true)],[(0,false),(1,false),(2,false)]] [([],[11])]
#eval replay #[[(3,true),(3,false)],[(3,true),(3,false)],[(3,true),(3,false)],[(2,true)],[(3,true),(3,false)],[(0,true)],[(3,true),(3,false)],[(3,true),(3,false)],[(3,true),(3,false)],[(3,true),(3,false)],[(0,false),(1,false),(2,false)]] [([],[1,3,5,10])]
#eval replay #[[(3,true),(3,false)],[(1,true)],[(3,true),(3,false)],[(3,true),(3,false)],[(3,true),(3,false)],[(0,true)],[(3,true),(3,false)],[(3,true),(3,false)],[(3,true),(3,false)],[(3,true),(3,false)],[(0,false),(1,false),(2,false)]] [([],[1,3,5,10])]
#eval replay #[[(3,true),(3,false)],[(1,true)],[(3,true),(3,false)],[(2,true)],[(3,true),(3,false)],[(3,true),(3,false)],[(3,true),(3,false)],[(3,true),(3,false)],[(3,true),(3,false)],[(3,true),(3,false)],[(0,false),(1,false),(2,false)]] [([],[1,3,5,10])]
#eval replay #[[(3,true),(3,false)],[(1,true)],[(3,true),(3,false)],[(2,true)],[(3,true),(3,false)],[(0,true)],[(3,true),(3,false)],[(3,true),(3,false)],[(3,true),(3,false)],[(3,true),(3,false)],[(3,true),(3,false)]] [([],[1,3,5,10])]
def a4 : DB := #[[(0,true),(1,true),(2,true),(3,true),(4,true)],[(1,true)],[(3,true)],[(3,true),(4,true)],[(1,true),(4,true)],[(0,true),(1,true),(3,true)],[(0,true),(2,true)],[(1,true),(3,true),(4,true)],[(4,true)],[(1,true),(3,true)],[(0,true),(2,true),(3,true),(4,true)],[(0,true),(1,true),(2,true),(4,true)],[(0,true),(1,true),(2,true)],[(0,true),(2,true),(3,true)],[(2,true),(4,true)],[(1,true),(3,true),(4,true)],[(0,true),(2,true)],[(0,true),(1,true),(2,true),(3,true)],[(0,true),(2,true),(4,true)],[(1,true),(3,true)],[(1,true),(3,true),(4,true)],[(4,true)],[(0,true),(3,true)],[(0,true),(1,true),(2,true)],[(3,true),(4,true)],[(1,true),(4,true)],[(3,true)],[(4,true)],[(1,true),(3,true),(4,true)],[(0,true),(1,true)],[(0,true),(2,true),(3,true)],[(1,true),(4,true)],[(3,true),(4,true)],[(1,true)],[(1,true),(3,true)],[(0,true),(1,true),(4,true)],[(0,true),(2,true),(3,true),(4,true)],[(1,true)],[(3,true)],[(1,true),(4,true)],[(0,true),(3,true),(4,true)],[(0,true),(1,true),(2,true),(4,true)],[(3,true)],[(1,true)],[(3,true),(4,true)],[(1,true),(2,true),(3,true)],[(0,true),(4,true)],[(0,true),(1,true),(3,true),(4,true)],[(0,true)],[(0,true),(1,true),(2,true),(3,true),(4,true)],[(0,true),(2,true),(4,true)],[(0,true),(1,true),(2,true),(3,true)],[(1,true),(3,true)],[(4,true)],[(1,true),(3,true),(4,true)],[(0,false),(1,false),(2,false),(3,false)],[(0,false),(1,false),(2,false),(4,false)],[(0,false),(1,false),(3,false),(4,false)],[(0,false),(2,false),(3,false),(4,false)],[(1,false),(2,false),(3,false),(4,false)]]
def ss4 : List ProofStep := [([],[1,2,8,48,55,57])]
example : ∀ v : State, ∃ i ∈ refs ss4, ∃ c, a4[i]? = some c ∧ ∀ l ∈ c, v l.1 ≠ l.2 :=
 localize ss4 a4 (by decide +kernel)
#eval replay #[[(0,true),(1,true),(2,true),(3,true),(4,true)],[(1,true)],[(3,true)],[(3,true),(4,true)],[(1,true),(4,true)],[(0,true),(1,true),(3,true)],[(0,true),(2,true)],[(1,true),(3,true),(4,true)],[(4,true)],[(1,true),(3,true)],[(0,true),(2,true),(3,true),(4,true)],[(0,true),(1,true),(2,true),(4,true)],[(0,true),(1,true),(2,true)],[(0,true),(2,true),(3,true)],[(2,true),(4,true)],[(1,true),(3,true),(4,true)],[(0,true),(2,true)],[(0,true),(1,true),(2,true),(3,true)],[(0,true),(2,true),(4,true)],[(1,true),(3,true)],[(1,true),(3,true),(4,true)],[(4,true)],[(0,true),(3,true)],[(0,true),(1,true),(2,true)],[(3,true),(4,true)],[(1,true),(4,true)],[(3,true)],[(4,true)],[(1,true),(3,true),(4,true)],[(0,true),(1,true)],[(0,true),(2,true),(3,true)],[(1,true),(4,true)],[(3,true),(4,true)],[(1,true)],[(1,true),(3,true)],[(0,true),(1,true),(4,true)],[(0,true),(2,true),(3,true),(4,true)],[(1,true)],[(3,true)],[(1,true),(4,true)],[(0,true),(3,true),(4,true)],[(0,true),(1,true),(2,true),(4,true)],[(3,true)],[(1,true)],[(3,true),(4,true)],[(1,true),(2,true),(3,true)],[(0,true),(4,true)],[(0,true),(1,true),(3,true),(4,true)],[(0,true)],[(0,true),(1,true),(2,true),(3,true),(4,true)],[(0,true),(2,true),(4,true)],[(0,true),(1,true),(2,true),(3,true)],[(1,true),(3,true)],[(4,true)],[(1,true),(3,true),(4,true)],[(0,false),(1,false),(2,false),(3,false)],[(0,false),(1,false),(2,false),(4,false)],[(0,false),(1,false),(3,false),(4,false)],[(0,false),(2,false),(3,false),(4,false)],[(1,false),(2,false),(3,false),(4,false)]] [([],[1,2,8,48,55,57])]
#eval replay #[[(5,true),(5,false)],[(1,true)],[(3,true)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(4,true)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(0,true)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(0,false),(1,false),(2,false),(3,false)],[(5,true),(5,false)],[(0,false),(1,false),(3,false),(4,false)],[(5,true),(5,false)],[(5,true),(5,false)]] [([],[1,2,8,48,55,57])]
#eval replay #[[(0,true),(1,true),(2,true),(3,true),(4,true)],[(1,true)],[(3,true)],[(3,true),(4,true)],[(1,true),(4,true)],[(0,true),(1,true),(3,true)],[(0,true),(2,true)],[(1,true),(3,true),(4,true)],[(4,true)],[(1,true),(3,true)],[(0,true),(2,true),(3,true),(4,true)],[(0,true),(1,true),(2,true),(4,true)],[(0,true),(1,true),(2,true)],[(0,true),(2,true),(3,true)],[(2,true),(4,true)],[(1,true),(3,true),(4,true)],[(0,true),(2,true)],[(0,true),(1,true),(2,true),(3,true)],[(0,true),(2,true),(4,true)],[(1,true),(3,true)],[(1,true),(3,true),(4,true)],[(4,true)],[(0,true),(3,true)],[(0,true),(1,true),(2,true)],[(3,true),(4,true)],[(1,true),(4,true)],[(3,true)],[(4,true)],[(1,true),(3,true),(4,true)],[(0,true),(1,true)],[(0,true),(2,true),(3,true)],[(1,true),(4,true)],[(3,true),(4,true)],[(1,true)],[(1,true),(3,true)],[(0,true),(1,true),(4,true)],[(0,true),(2,true),(3,true),(4,true)],[(1,true)],[(3,true)],[(1,true),(4,true)],[(0,true),(3,true),(4,true)],[(0,true),(1,true),(2,true),(4,true)],[(3,true)],[(1,true)],[(3,true),(4,true)],[(1,true),(2,true),(3,true)],[(0,true),(4,true)],[(0,true),(1,true),(3,true),(4,true)],[(0,true)],[(0,true),(1,true),(2,true),(3,true),(4,true)],[(0,true),(2,true),(4,true)],[(0,true),(1,true),(2,true),(3,true)],[(1,true),(3,true)],[(4,true)],[(1,true),(3,true),(4,true)],[(0,false),(1,false),(2,false),(3,false)],[(0,false),(1,false),(2,false),(4,false)],[(0,false),(1,false),(3,false),(4,false)],[(0,false),(2,false),(3,false),(4,false)],[(1,false),(2,false),(3,false),(4,false)]] []
#eval replay #[[(0,true),(1,true),(2,true),(3,true),(4,true)],[(1,true)],[(3,true)],[(3,true),(4,true)],[(1,true),(4,true)],[(0,true),(1,true),(3,true)],[(0,true),(2,true)],[(1,true),(3,true),(4,true)],[(4,true)],[(1,true),(3,true)],[(0,true),(2,true),(3,true),(4,true)],[(0,true),(1,true),(2,true),(4,true)],[(0,true),(1,true),(2,true)],[(0,true),(2,true),(3,true)],[(2,true),(4,true)],[(1,true),(3,true),(4,true)],[(0,true),(2,true)],[(0,true),(1,true),(2,true),(3,true)],[(0,true),(2,true),(4,true)],[(1,true),(3,true)],[(1,true),(3,true),(4,true)],[(4,true)],[(0,true),(3,true)],[(0,true),(1,true),(2,true)],[(3,true),(4,true)],[(1,true),(4,true)],[(3,true)],[(4,true)],[(1,true),(3,true),(4,true)],[(0,true),(1,true)],[(0,true),(2,true),(3,true)],[(1,true),(4,true)],[(3,true),(4,true)],[(1,true)],[(1,true),(3,true)],[(0,true),(1,true),(4,true)],[(0,true),(2,true),(3,true),(4,true)],[(1,true)],[(3,true)],[(1,true),(4,true)],[(0,true),(3,true),(4,true)],[(0,true),(1,true),(2,true),(4,true)],[(3,true)],[(1,true)],[(3,true),(4,true)],[(1,true),(2,true),(3,true)],[(0,true),(4,true)],[(0,true),(1,true),(3,true),(4,true)],[(0,true)],[(0,true),(1,true),(2,true),(3,true),(4,true)],[(0,true),(2,true),(4,true)],[(0,true),(1,true),(2,true),(3,true)],[(1,true),(3,true)],[(4,true)],[(1,true),(3,true),(4,true)],[(0,false),(1,false),(2,false),(3,false)],[(0,false),(1,false),(2,false),(4,false)],[(0,false),(1,false),(3,false),(4,false)],[(0,false),(2,false),(3,false),(4,false)],[(1,false),(2,false),(3,false),(4,false)]] [([],[60])]
#eval replay #[[(5,true),(5,false)],[(5,true),(5,false)],[(3,true)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(4,true)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(0,true)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(0,false),(1,false),(2,false),(3,false)],[(5,true),(5,false)],[(0,false),(1,false),(3,false),(4,false)],[(5,true),(5,false)],[(5,true),(5,false)]] [([],[1,2,8,48,55,57])]
#eval replay #[[(5,true),(5,false)],[(1,true)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(4,true)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(0,true)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(0,false),(1,false),(2,false),(3,false)],[(5,true),(5,false)],[(0,false),(1,false),(3,false),(4,false)],[(5,true),(5,false)],[(5,true),(5,false)]] [([],[1,2,8,48,55,57])]
#eval replay #[[(5,true),(5,false)],[(1,true)],[(3,true)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(0,true)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(0,false),(1,false),(2,false),(3,false)],[(5,true),(5,false)],[(0,false),(1,false),(3,false),(4,false)],[(5,true),(5,false)],[(5,true),(5,false)]] [([],[1,2,8,48,55,57])]
#eval replay #[[(5,true),(5,false)],[(1,true)],[(3,true)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(4,true)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(0,false),(1,false),(2,false),(3,false)],[(5,true),(5,false)],[(0,false),(1,false),(3,false),(4,false)],[(5,true),(5,false)],[(5,true),(5,false)]] [([],[1,2,8,48,55,57])]
#eval replay #[[(5,true),(5,false)],[(1,true)],[(3,true)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(4,true)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(0,true)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(0,false),(1,false),(2,false),(3,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)],[(5,true),(5,false)]] [([],[1,2,8,48,55,57])]
