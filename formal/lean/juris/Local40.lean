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
