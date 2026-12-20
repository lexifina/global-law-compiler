-- proof-id: pf-8a9edb8c0932
import Std
-- IDs include scope. The grouping can be arbitrary. 'present' means operative body supplied.
inductive Tree where
 | leaf (id : Nat) (present : Bool)
 | fork (a b : Tree)

def Tree.live : Tree → List Nat
 | .leaf n b => if b then [n] else []
 | .fork a b => a.live ++ b.live

inductive Has (n : Nat) : Tree → Prop where
 | here : Has n (.leaf n true)
 | left {a b} : Has n a → Has n (.fork a b)
 | right {a b} : Has n b → Has n (.fork a b)

theorem indexOk (t : Tree) (n : Nat) : n ∈ t.live ↔ Has n t := by
 induction t with
 | leaf m b =>
   cases b
   · constructor
     · simp [Tree.live]
     · intro h; cases h
   · simp only [Tree.live,↓reduceIte,List.mem_singleton]
     constructor
     · rintro rfl; exact .here
     · intro h; cases h; rfl
 | fork a b ih jh =>
   rw [Tree.live, List.mem_append, ih, jh]; constructor
   · rintro (h|h); exact .left h; exact .right h
   · intro h; cases h with
     | left h => exact Or.inl h
     | right h => exact Or.inr h

def resolves (t : Tree) (targets : List Nat) : Bool :=
 targets.all (fun n => t.live.contains n)
theorem resolveAll (t : Tree) (xs : List Nat) : resolves t xs = true ↔ ∀ n ∈ xs, Has n t := by
 simp [resolves, List.all_eq_true, indexOk]
#print axioms resolveAll
open Tree
-- 2010 Act; actual references section 35(2), (4). Same ID, different edition as control.
example (t : Tree) (xs : List Nat) : resolves t xs = true ↔ ∀ n ∈ xs, Has n t := resolveAll t xs
open Tree
def labour := fork (leaf 20 true) (leaf 11 false)
example : resolves labour [11] = false := by decide
example : resolves labour [20] = true := by decide
example : resolves (fork (leaf 20 true) (leaf 11 true)) [11] = true := by decide
example : resolves labour [] = true := by decide
example : resolves labour [12] = false := by decide
-- remove body condition
def headings : Tree → List Nat
 | .leaf n _ => [n]
 | .fork a b => headings a ++ headings b
example : (headings labour).contains 11 = true := by decide
