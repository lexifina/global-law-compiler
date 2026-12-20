-- proof-id: pf-2d18293549f8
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
def nowIE := fork (leaf 33 true) (fork (leaf 35 true) (leaf 36 false))
example : resolves nowIE [33] = true := by decide
example : resolves nowIE [33,36] = false := by decide
example : resolves (fork (leaf 33 true) (fork (leaf 35 true) (leaf 36 true))) [33,36] = true := by decide
-- Missing and mixed duplicate status are different.
example : resolves nowIE [999] = false := by decide
example : resolves (fork nowIE (leaf 36 true)) [36] = true := by decide
-- Batch: one test per distinct suspect target and first live control per matching document.
example : resolves (leaf 34 true) [34] = true := by decide
example : resolves (leaf 418 true) [418] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 28 true) [28] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 56 true) [56] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 29 true) [29] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 54 true) [54] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 22 true) [22] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 18 true) [18] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 19 true) [19] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 56 true) [56] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 152 true) [152] = true := by decide
example : resolves (leaf 19 true) [19] = true := by decide
example : resolves (leaf 39 true) [39] = true := by decide
example : resolves (leaf 26 true) [26] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 12 true) [12] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 22 true) [22] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 53 true) [53] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 28 true) [28] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 61 true) [61] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 12 true) [12] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 25 true) [25] = true := by decide
example : resolves (leaf 17 true) [17] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 24 true) [24] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 26 true) [26] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 12 true) [12] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 12 true) [12] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 63 true) [63] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 32 true) [32] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 25 true) [25] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 25 true) [25] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 34 true) [34] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 24 true) [24] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 26 true) [26] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 30 true) [30] = true := by decide
example : resolves (leaf 24 true) [24] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 12 true) [12] = true := by decide
example : resolves (leaf 12 true) [12] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 26 true) [26] = true := by decide
example : resolves (leaf 39 true) [39] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 35 true) [35] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 12 true) [12] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 31 true) [31] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 12 true) [12] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 25 true) [25] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
-- ie 9c959b4186b93a
example : resolves (fork (fork (leaf 16 false) (fork (leaf 31 false) (leaf 45 false))) (fork (fork (leaf 49 false) (leaf 50 false)) (fork (leaf 51 false) (leaf 22 true)))) [16] = false := by decide
example : resolves (fork (fork (leaf 16 false) (fork (leaf 31 false) (leaf 45 false))) (fork (fork (leaf 49 false) (leaf 50 false)) (fork (leaf 51 false) (leaf 22 true)))) [31] = false := by decide
example : resolves (fork (fork (leaf 16 false) (fork (leaf 31 false) (leaf 45 false))) (fork (fork (leaf 49 false) (leaf 50 false)) (fork (leaf 51 false) (leaf 22 true)))) [45] = false := by decide
example : resolves (fork (fork (leaf 16 false) (fork (leaf 31 false) (leaf 45 false))) (fork (fork (leaf 49 false) (leaf 50 false)) (fork (leaf 51 false) (leaf 22 true)))) [49] = false := by decide
example : resolves (fork (fork (leaf 16 false) (fork (leaf 31 false) (leaf 45 false))) (fork (fork (leaf 49 false) (leaf 50 false)) (fork (leaf 51 false) (leaf 22 true)))) [50] = false := by decide
example : resolves (fork (fork (leaf 16 false) (fork (leaf 31 false) (leaf 45 false))) (fork (fork (leaf 49 false) (leaf 50 false)) (fork (leaf 51 false) (leaf 22 true)))) [51] = false := by decide
example : resolves (fork (fork (leaf 16 false) (fork (leaf 31 false) (leaf 45 false))) (fork (fork (leaf 49 false) (leaf 50 false)) (fork (leaf 51 false) (leaf 22 true)))) [22] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 18 true) [18] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 12 true) [12] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 18 true) [18] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 17 true) [17] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 39 true) [39] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 20 true) [20] = true := by decide
-- ie 2a739b54eaebb8
example : resolves (fork (leaf 11 false) (leaf 59 true)) [11] = false := by decide
example : resolves (fork (leaf 11 false) (leaf 59 true)) [59] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
-- ie 856aa749d3701b
example : resolves (fork (fork (leaf 10 false) (leaf 28 false)) (fork (leaf 73 false) (leaf 29 true))) [10] = false := by decide
example : resolves (fork (fork (leaf 10 false) (leaf 28 false)) (fork (leaf 73 false) (leaf 29 true))) [28] = false := by decide
example : resolves (fork (fork (leaf 10 false) (leaf 28 false)) (fork (leaf 73 false) (leaf 29 true))) [73] = false := by decide
example : resolves (fork (fork (leaf 10 false) (leaf 28 false)) (fork (leaf 73 false) (leaf 29 true))) [29] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 34 true) [34] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 12 true) [12] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 19 true) [19] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
-- ie 067617ac9a1be4
example : resolves (fork (leaf 11 false) (leaf 4 true)) [11] = false := by decide
example : resolves (fork (leaf 11 false) (leaf 4 true)) [4] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 23 true) [23] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
-- ie f1f97347a5e3d5
example : resolves (fork (fork (leaf 6 false) (fork (leaf 17 false) (leaf 32 false))) (fork (leaf 45 false) (fork (leaf 46 false) (leaf 5 true)))) [6] = false := by decide
example : resolves (fork (fork (leaf 6 false) (fork (leaf 17 false) (leaf 32 false))) (fork (leaf 45 false) (fork (leaf 46 false) (leaf 5 true)))) [17] = false := by decide
example : resolves (fork (fork (leaf 6 false) (fork (leaf 17 false) (leaf 32 false))) (fork (leaf 45 false) (fork (leaf 46 false) (leaf 5 true)))) [32] = false := by decide
example : resolves (fork (fork (leaf 6 false) (fork (leaf 17 false) (leaf 32 false))) (fork (leaf 45 false) (fork (leaf 46 false) (leaf 5 true)))) [45] = false := by decide
example : resolves (fork (fork (leaf 6 false) (fork (leaf 17 false) (leaf 32 false))) (fork (leaf 45 false) (fork (leaf 46 false) (leaf 5 true)))) [46] = false := by decide
example : resolves (fork (fork (leaf 6 false) (fork (leaf 17 false) (leaf 32 false))) (fork (leaf 45 false) (fork (leaf 46 false) (leaf 5 true)))) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 16 true) [16] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
-- ie 29772996d69800
example : resolves (fork (leaf 296 false) (leaf 4 true)) [296] = false := by decide
example : resolves (fork (leaf 296 false) (leaf 4 true)) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 12 true) [12] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 44 true) [44] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 127 true) [127] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 24 true) [24] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 19 true) [19] = true := by decide
example : resolves (leaf 20 true) [20] = true := by decide
-- ie 3d7ebf40907dd4
example : resolves (fork (leaf 9 false) (leaf 21 true)) [9] = false := by decide
example : resolves (fork (leaf 9 false) (leaf 21 true)) [21] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 20 true) [20] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
-- ie 361a730cd80054
example : resolves (fork (leaf 45 false) (fork (leaf 46 false) (leaf 3 true))) [45] = false := by decide
example : resolves (fork (leaf 45 false) (fork (leaf 46 false) (leaf 3 true))) [46] = false := by decide
example : resolves (fork (leaf 45 false) (fork (leaf 46 false) (leaf 3 true))) [3] = true := by decide
example : resolves (leaf 15 true) [15] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 24 true) [24] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
-- ie 8dc27859fe12ea
example : resolves (fork (fork (fork (leaf 24 false) (leaf 27 false)) (fork (leaf 34 false) (fork (leaf 61 false) (leaf 79 false)))) (fork (fork (leaf 90 false) (leaf 192 false)) (fork (leaf 194 false) (fork (leaf 220 false) (leaf 16 true))))) [24] = false := by decide
example : resolves (fork (fork (fork (leaf 24 false) (leaf 27 false)) (fork (leaf 34 false) (fork (leaf 61 false) (leaf 79 false)))) (fork (fork (leaf 90 false) (leaf 192 false)) (fork (leaf 194 false) (fork (leaf 220 false) (leaf 16 true))))) [27] = false := by decide
example : resolves (fork (fork (fork (leaf 24 false) (leaf 27 false)) (fork (leaf 34 false) (fork (leaf 61 false) (leaf 79 false)))) (fork (fork (leaf 90 false) (leaf 192 false)) (fork (leaf 194 false) (fork (leaf 220 false) (leaf 16 true))))) [34] = false := by decide
example : resolves (fork (fork (fork (leaf 24 false) (leaf 27 false)) (fork (leaf 34 false) (fork (leaf 61 false) (leaf 79 false)))) (fork (fork (leaf 90 false) (leaf 192 false)) (fork (leaf 194 false) (fork (leaf 220 false) (leaf 16 true))))) [61] = false := by decide
example : resolves (fork (fork (fork (leaf 24 false) (leaf 27 false)) (fork (leaf 34 false) (fork (leaf 61 false) (leaf 79 false)))) (fork (fork (leaf 90 false) (leaf 192 false)) (fork (leaf 194 false) (fork (leaf 220 false) (leaf 16 true))))) [79] = false := by decide
example : resolves (fork (fork (fork (leaf 24 false) (leaf 27 false)) (fork (leaf 34 false) (fork (leaf 61 false) (leaf 79 false)))) (fork (fork (leaf 90 false) (leaf 192 false)) (fork (leaf 194 false) (fork (leaf 220 false) (leaf 16 true))))) [90] = false := by decide
example : resolves (fork (fork (fork (leaf 24 false) (leaf 27 false)) (fork (leaf 34 false) (fork (leaf 61 false) (leaf 79 false)))) (fork (fork (leaf 90 false) (leaf 192 false)) (fork (leaf 194 false) (fork (leaf 220 false) (leaf 16 true))))) [192] = false := by decide
example : resolves (fork (fork (fork (leaf 24 false) (leaf 27 false)) (fork (leaf 34 false) (fork (leaf 61 false) (leaf 79 false)))) (fork (fork (leaf 90 false) (leaf 192 false)) (fork (leaf 194 false) (fork (leaf 220 false) (leaf 16 true))))) [194] = false := by decide
example : resolves (fork (fork (fork (leaf 24 false) (leaf 27 false)) (fork (leaf 34 false) (fork (leaf 61 false) (leaf 79 false)))) (fork (fork (leaf 90 false) (leaf 192 false)) (fork (leaf 194 false) (fork (leaf 220 false) (leaf 16 true))))) [220] = false := by decide
example : resolves (fork (fork (fork (leaf 24 false) (leaf 27 false)) (fork (leaf 34 false) (fork (leaf 61 false) (leaf 79 false)))) (fork (fork (leaf 90 false) (leaf 192 false)) (fork (leaf 194 false) (fork (leaf 220 false) (leaf 16 true))))) [16] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 26 true) [26] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 24 true) [24] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 31 true) [31] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 12 true) [12] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 30 true) [30] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 52 true) [52] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 20 true) [20] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
-- ie 098f7a8f0b8d6f
example : resolves (fork (fork (fork (leaf 44 false) (leaf 45 false)) (fork (leaf 46 false) (fork (leaf 49 false) (leaf 84 false)))) (fork (fork (leaf 86 false) (leaf 88 false)) (fork (leaf 90 false) (fork (leaf 103 false) (leaf 15 true))))) [44] = false := by decide
example : resolves (fork (fork (fork (leaf 44 false) (leaf 45 false)) (fork (leaf 46 false) (fork (leaf 49 false) (leaf 84 false)))) (fork (fork (leaf 86 false) (leaf 88 false)) (fork (leaf 90 false) (fork (leaf 103 false) (leaf 15 true))))) [45] = false := by decide
example : resolves (fork (fork (fork (leaf 44 false) (leaf 45 false)) (fork (leaf 46 false) (fork (leaf 49 false) (leaf 84 false)))) (fork (fork (leaf 86 false) (leaf 88 false)) (fork (leaf 90 false) (fork (leaf 103 false) (leaf 15 true))))) [46] = false := by decide
example : resolves (fork (fork (fork (leaf 44 false) (leaf 45 false)) (fork (leaf 46 false) (fork (leaf 49 false) (leaf 84 false)))) (fork (fork (leaf 86 false) (leaf 88 false)) (fork (leaf 90 false) (fork (leaf 103 false) (leaf 15 true))))) [49] = false := by decide
example : resolves (fork (fork (fork (leaf 44 false) (leaf 45 false)) (fork (leaf 46 false) (fork (leaf 49 false) (leaf 84 false)))) (fork (fork (leaf 86 false) (leaf 88 false)) (fork (leaf 90 false) (fork (leaf 103 false) (leaf 15 true))))) [84] = false := by decide
example : resolves (fork (fork (fork (leaf 44 false) (leaf 45 false)) (fork (leaf 46 false) (fork (leaf 49 false) (leaf 84 false)))) (fork (fork (leaf 86 false) (leaf 88 false)) (fork (leaf 90 false) (fork (leaf 103 false) (leaf 15 true))))) [86] = false := by decide
example : resolves (fork (fork (fork (leaf 44 false) (leaf 45 false)) (fork (leaf 46 false) (fork (leaf 49 false) (leaf 84 false)))) (fork (fork (leaf 86 false) (leaf 88 false)) (fork (leaf 90 false) (fork (leaf 103 false) (leaf 15 true))))) [88] = false := by decide
example : resolves (fork (fork (fork (leaf 44 false) (leaf 45 false)) (fork (leaf 46 false) (fork (leaf 49 false) (leaf 84 false)))) (fork (fork (leaf 86 false) (leaf 88 false)) (fork (leaf 90 false) (fork (leaf 103 false) (leaf 15 true))))) [90] = false := by decide
example : resolves (fork (fork (fork (leaf 44 false) (leaf 45 false)) (fork (leaf 46 false) (fork (leaf 49 false) (leaf 84 false)))) (fork (fork (leaf 86 false) (leaf 88 false)) (fork (leaf 90 false) (fork (leaf 103 false) (leaf 15 true))))) [103] = false := by decide
example : resolves (fork (fork (fork (leaf 44 false) (leaf 45 false)) (fork (leaf 46 false) (fork (leaf 49 false) (leaf 84 false)))) (fork (fork (leaf 86 false) (leaf 88 false)) (fork (leaf 90 false) (fork (leaf 103 false) (leaf 15 true))))) [15] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
-- ie 7d576243435e9a
example : resolves (fork (fork (leaf 4 false) (leaf 16 false)) (fork (leaf 23 false) (leaf 1 true))) [4] = false := by decide
example : resolves (fork (fork (leaf 4 false) (leaf 16 false)) (fork (leaf 23 false) (leaf 1 true))) [16] = false := by decide
example : resolves (fork (fork (leaf 4 false) (leaf 16 false)) (fork (leaf 23 false) (leaf 1 true))) [23] = false := by decide
example : resolves (fork (fork (leaf 4 false) (leaf 16 false)) (fork (leaf 23 false) (leaf 1 true))) [1] = true := by decide
example : resolves (leaf 27 true) [27] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 18 true) [18] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 20 true) [20] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 92 true) [92] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
-- ie b02f68c145b00d
example : resolves (fork (leaf 28 false) (leaf 7 true)) [28] = false := by decide
example : resolves (fork (leaf 28 false) (leaf 7 true)) [7] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 28 true) [28] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 18 true) [18] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 18 true) [18] = true := by decide
example : resolves (leaf 55 true) [55] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
-- ie 6198aa951688de
example : resolves (fork (fork (fork (fork (leaf 8 false) (leaf 16 false)) (fork (leaf 17 false) (leaf 24 false))) (fork (fork (leaf 25 false) (leaf 27 false)) (fork (leaf 29 false) (fork (leaf 33 false) (leaf 39 false))))) (fork (fork (fork (leaf 44 false) (leaf 55 false)) (fork (leaf 56 false) (leaf 60 false))) (fork (fork (leaf 70 false) (leaf 85 false)) (fork (leaf 110 false) (fork (leaf 114 false) (leaf 86 true)))))) [8] = false := by decide
example : resolves (fork (fork (fork (fork (leaf 8 false) (leaf 16 false)) (fork (leaf 17 false) (leaf 24 false))) (fork (fork (leaf 25 false) (leaf 27 false)) (fork (leaf 29 false) (fork (leaf 33 false) (leaf 39 false))))) (fork (fork (fork (leaf 44 false) (leaf 55 false)) (fork (leaf 56 false) (leaf 60 false))) (fork (fork (leaf 70 false) (leaf 85 false)) (fork (leaf 110 false) (fork (leaf 114 false) (leaf 86 true)))))) [16] = false := by decide
example : resolves (fork (fork (fork (fork (leaf 8 false) (leaf 16 false)) (fork (leaf 17 false) (leaf 24 false))) (fork (fork (leaf 25 false) (leaf 27 false)) (fork (leaf 29 false) (fork (leaf 33 false) (leaf 39 false))))) (fork (fork (fork (leaf 44 false) (leaf 55 false)) (fork (leaf 56 false) (leaf 60 false))) (fork (fork (leaf 70 false) (leaf 85 false)) (fork (leaf 110 false) (fork (leaf 114 false) (leaf 86 true)))))) [17] = false := by decide
example : resolves (fork (fork (fork (fork (leaf 8 false) (leaf 16 false)) (fork (leaf 17 false) (leaf 24 false))) (fork (fork (leaf 25 false) (leaf 27 false)) (fork (leaf 29 false) (fork (leaf 33 false) (leaf 39 false))))) (fork (fork (fork (leaf 44 false) (leaf 55 false)) (fork (leaf 56 false) (leaf 60 false))) (fork (fork (leaf 70 false) (leaf 85 false)) (fork (leaf 110 false) (fork (leaf 114 false) (leaf 86 true)))))) [24] = false := by decide
example : resolves (fork (fork (fork (fork (leaf 8 false) (leaf 16 false)) (fork (leaf 17 false) (leaf 24 false))) (fork (fork (leaf 25 false) (leaf 27 false)) (fork (leaf 29 false) (fork (leaf 33 false) (leaf 39 false))))) (fork (fork (fork (leaf 44 false) (leaf 55 false)) (fork (leaf 56 false) (leaf 60 false))) (fork (fork (leaf 70 false) (leaf 85 false)) (fork (leaf 110 false) (fork (leaf 114 false) (leaf 86 true)))))) [25] = false := by decide
example : resolves (fork (fork (fork (fork (leaf 8 false) (leaf 16 false)) (fork (leaf 17 false) (leaf 24 false))) (fork (fork (leaf 25 false) (leaf 27 false)) (fork (leaf 29 false) (fork (leaf 33 false) (leaf 39 false))))) (fork (fork (fork (leaf 44 false) (leaf 55 false)) (fork (leaf 56 false) (leaf 60 false))) (fork (fork (leaf 70 false) (leaf 85 false)) (fork (leaf 110 false) (fork (leaf 114 false) (leaf 86 true)))))) [27] = false := by decide
example : resolves (fork (fork (fork (fork (leaf 8 false) (leaf 16 false)) (fork (leaf 17 false) (leaf 24 false))) (fork (fork (leaf 25 false) (leaf 27 false)) (fork (leaf 29 false) (fork (leaf 33 false) (leaf 39 false))))) (fork (fork (fork (leaf 44 false) (leaf 55 false)) (fork (leaf 56 false) (leaf 60 false))) (fork (fork (leaf 70 false) (leaf 85 false)) (fork (leaf 110 false) (fork (leaf 114 false) (leaf 86 true)))))) [29] = false := by decide
example : resolves (fork (fork (fork (fork (leaf 8 false) (leaf 16 false)) (fork (leaf 17 false) (leaf 24 false))) (fork (fork (leaf 25 false) (leaf 27 false)) (fork (leaf 29 false) (fork (leaf 33 false) (leaf 39 false))))) (fork (fork (fork (leaf 44 false) (leaf 55 false)) (fork (leaf 56 false) (leaf 60 false))) (fork (fork (leaf 70 false) (leaf 85 false)) (fork (leaf 110 false) (fork (leaf 114 false) (leaf 86 true)))))) [33] = false := by decide
example : resolves (fork (fork (fork (fork (leaf 8 false) (leaf 16 false)) (fork (leaf 17 false) (leaf 24 false))) (fork (fork (leaf 25 false) (leaf 27 false)) (fork (leaf 29 false) (fork (leaf 33 false) (leaf 39 false))))) (fork (fork (fork (leaf 44 false) (leaf 55 false)) (fork (leaf 56 false) (leaf 60 false))) (fork (fork (leaf 70 false) (leaf 85 false)) (fork (leaf 110 false) (fork (leaf 114 false) (leaf 86 true)))))) [39] = false := by decide
example : resolves (fork (fork (fork (fork (leaf 8 false) (leaf 16 false)) (fork (leaf 17 false) (leaf 24 false))) (fork (fork (leaf 25 false) (leaf 27 false)) (fork (leaf 29 false) (fork (leaf 33 false) (leaf 39 false))))) (fork (fork (fork (leaf 44 false) (leaf 55 false)) (fork (leaf 56 false) (leaf 60 false))) (fork (fork (leaf 70 false) (leaf 85 false)) (fork (leaf 110 false) (fork (leaf 114 false) (leaf 86 true)))))) [44] = false := by decide
example : resolves (fork (fork (fork (fork (leaf 8 false) (leaf 16 false)) (fork (leaf 17 false) (leaf 24 false))) (fork (fork (leaf 25 false) (leaf 27 false)) (fork (leaf 29 false) (fork (leaf 33 false) (leaf 39 false))))) (fork (fork (fork (leaf 44 false) (leaf 55 false)) (fork (leaf 56 false) (leaf 60 false))) (fork (fork (leaf 70 false) (leaf 85 false)) (fork (leaf 110 false) (fork (leaf 114 false) (leaf 86 true)))))) [55] = false := by decide
example : resolves (fork (fork (fork (fork (leaf 8 false) (leaf 16 false)) (fork (leaf 17 false) (leaf 24 false))) (fork (fork (leaf 25 false) (leaf 27 false)) (fork (leaf 29 false) (fork (leaf 33 false) (leaf 39 false))))) (fork (fork (fork (leaf 44 false) (leaf 55 false)) (fork (leaf 56 false) (leaf 60 false))) (fork (fork (leaf 70 false) (leaf 85 false)) (fork (leaf 110 false) (fork (leaf 114 false) (leaf 86 true)))))) [56] = false := by decide
example : resolves (fork (fork (fork (fork (leaf 8 false) (leaf 16 false)) (fork (leaf 17 false) (leaf 24 false))) (fork (fork (leaf 25 false) (leaf 27 false)) (fork (leaf 29 false) (fork (leaf 33 false) (leaf 39 false))))) (fork (fork (fork (leaf 44 false) (leaf 55 false)) (fork (leaf 56 false) (leaf 60 false))) (fork (fork (leaf 70 false) (leaf 85 false)) (fork (leaf 110 false) (fork (leaf 114 false) (leaf 86 true)))))) [60] = false := by decide
example : resolves (fork (fork (fork (fork (leaf 8 false) (leaf 16 false)) (fork (leaf 17 false) (leaf 24 false))) (fork (fork (leaf 25 false) (leaf 27 false)) (fork (leaf 29 false) (fork (leaf 33 false) (leaf 39 false))))) (fork (fork (fork (leaf 44 false) (leaf 55 false)) (fork (leaf 56 false) (leaf 60 false))) (fork (fork (leaf 70 false) (leaf 85 false)) (fork (leaf 110 false) (fork (leaf 114 false) (leaf 86 true)))))) [70] = false := by decide
example : resolves (fork (fork (fork (fork (leaf 8 false) (leaf 16 false)) (fork (leaf 17 false) (leaf 24 false))) (fork (fork (leaf 25 false) (leaf 27 false)) (fork (leaf 29 false) (fork (leaf 33 false) (leaf 39 false))))) (fork (fork (fork (leaf 44 false) (leaf 55 false)) (fork (leaf 56 false) (leaf 60 false))) (fork (fork (leaf 70 false) (leaf 85 false)) (fork (leaf 110 false) (fork (leaf 114 false) (leaf 86 true)))))) [85] = false := by decide
example : resolves (fork (fork (fork (fork (leaf 8 false) (leaf 16 false)) (fork (leaf 17 false) (leaf 24 false))) (fork (fork (leaf 25 false) (leaf 27 false)) (fork (leaf 29 false) (fork (leaf 33 false) (leaf 39 false))))) (fork (fork (fork (leaf 44 false) (leaf 55 false)) (fork (leaf 56 false) (leaf 60 false))) (fork (fork (leaf 70 false) (leaf 85 false)) (fork (leaf 110 false) (fork (leaf 114 false) (leaf 86 true)))))) [110] = false := by decide
example : resolves (fork (fork (fork (fork (leaf 8 false) (leaf 16 false)) (fork (leaf 17 false) (leaf 24 false))) (fork (fork (leaf 25 false) (leaf 27 false)) (fork (leaf 29 false) (fork (leaf 33 false) (leaf 39 false))))) (fork (fork (fork (leaf 44 false) (leaf 55 false)) (fork (leaf 56 false) (leaf 60 false))) (fork (fork (leaf 70 false) (leaf 85 false)) (fork (leaf 110 false) (fork (leaf 114 false) (leaf 86 true)))))) [114] = false := by decide
example : resolves (fork (fork (fork (fork (leaf 8 false) (leaf 16 false)) (fork (leaf 17 false) (leaf 24 false))) (fork (fork (leaf 25 false) (leaf 27 false)) (fork (leaf 29 false) (fork (leaf 33 false) (leaf 39 false))))) (fork (fork (fork (leaf 44 false) (leaf 55 false)) (fork (leaf 56 false) (leaf 60 false))) (fork (fork (leaf 70 false) (leaf 85 false)) (fork (leaf 110 false) (fork (leaf 114 false) (leaf 86 true)))))) [86] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
-- ie de9bc66a71e331
example : resolves (fork (leaf 6 false) (fork (leaf 7 false) (leaf 3 true))) [6] = false := by decide
example : resolves (fork (leaf 6 false) (fork (leaf 7 false) (leaf 3 true))) [7] = false := by decide
example : resolves (fork (leaf 6 false) (fork (leaf 7 false) (leaf 3 true))) [3] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 16 true) [16] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
-- ie 380c19f4d65a70
example : resolves (fork (fork (leaf 8 false) (fork (leaf 11 false) (leaf 13 false))) (fork (leaf 21 false) (fork (leaf 24 false) (leaf 3 true)))) [8] = false := by decide
example : resolves (fork (fork (leaf 8 false) (fork (leaf 11 false) (leaf 13 false))) (fork (leaf 21 false) (fork (leaf 24 false) (leaf 3 true)))) [11] = false := by decide
example : resolves (fork (fork (leaf 8 false) (fork (leaf 11 false) (leaf 13 false))) (fork (leaf 21 false) (fork (leaf 24 false) (leaf 3 true)))) [13] = false := by decide
example : resolves (fork (fork (leaf 8 false) (fork (leaf 11 false) (leaf 13 false))) (fork (leaf 21 false) (fork (leaf 24 false) (leaf 3 true)))) [21] = false := by decide
example : resolves (fork (fork (leaf 8 false) (fork (leaf 11 false) (leaf 13 false))) (fork (leaf 21 false) (fork (leaf 24 false) (leaf 3 true)))) [24] = false := by decide
example : resolves (fork (fork (leaf 8 false) (fork (leaf 11 false) (leaf 13 false))) (fork (leaf 21 false) (fork (leaf 24 false) (leaf 3 true)))) [3] = true := by decide
example : resolves (leaf 17 true) [17] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 12 true) [12] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
-- ie fc46312305b763
example : resolves (fork (fork (leaf 29 false) (leaf 30 false)) (fork (leaf 35 false) (leaf 11 true))) [29] = false := by decide
example : resolves (fork (fork (leaf 29 false) (leaf 30 false)) (fork (leaf 35 false) (leaf 11 true))) [30] = false := by decide
example : resolves (fork (fork (leaf 29 false) (leaf 30 false)) (fork (leaf 35 false) (leaf 11 true))) [35] = false := by decide
example : resolves (fork (fork (leaf 29 false) (leaf 30 false)) (fork (leaf 35 false) (leaf 11 true))) [11] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 24 true) [24] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 15 true) [15] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
-- ie 1ec409e92f951b
example : resolves (fork (fork (leaf 12 false) (leaf 13 false)) (fork (leaf 14 false) (fork (leaf 42 false) (leaf 38 true)))) [12] = false := by decide
example : resolves (fork (fork (leaf 12 false) (leaf 13 false)) (fork (leaf 14 false) (fork (leaf 42 false) (leaf 38 true)))) [13] = false := by decide
example : resolves (fork (fork (leaf 12 false) (leaf 13 false)) (fork (leaf 14 false) (fork (leaf 42 false) (leaf 38 true)))) [14] = false := by decide
example : resolves (fork (fork (leaf 12 false) (leaf 13 false)) (fork (leaf 14 false) (fork (leaf 42 false) (leaf 38 true)))) [42] = false := by decide
example : resolves (fork (fork (leaf 12 false) (leaf 13 false)) (fork (leaf 14 false) (fork (leaf 42 false) (leaf 38 true)))) [38] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 27 true) [27] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 20 true) [20] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 20 true) [20] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 19 true) [19] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 16 true) [16] = true := by decide
example : resolves (leaf 17 true) [17] = true := by decide
-- ie 5520c45e0c8917
example : resolves (fork (leaf 13 false) (leaf 14 true)) [13] = false := by decide
example : resolves (fork (leaf 13 false) (leaf 14 true)) [14] = true := by decide
example : resolves (leaf 12 true) [12] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
-- ie a3a3e1fe40619c
example : resolves (fork (leaf 9 false) (leaf 7 true)) [9] = false := by decide
example : resolves (fork (leaf 9 false) (leaf 7 true)) [7] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 34 true) [34] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 19 true) [19] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 23 true) [23] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 15 true) [15] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 12 true) [12] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 16 true) [16] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
-- ie ff70342c2c3859
example : resolves (fork (leaf 15 false) (fork (leaf 19 false) (leaf 18 true))) [15] = false := by decide
example : resolves (fork (leaf 15 false) (fork (leaf 19 false) (leaf 18 true))) [19] = false := by decide
example : resolves (fork (leaf 15 false) (fork (leaf 19 false) (leaf 18 true))) [18] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
-- ie 8545b13267ff13
example : resolves (fork (leaf 24 false) (leaf 5 true)) [24] = false := by decide
example : resolves (fork (leaf 24 false) (leaf 5 true)) [5] = true := by decide
-- ie bde34ad8e9c841
example : resolves (fork (leaf 13 false) (leaf 3 true)) [13] = false := by decide
example : resolves (fork (leaf 13 false) (leaf 3 true)) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
-- ie 2a4fc0aba55ff7
example : resolves (fork (fork (leaf 3 false) (fork (leaf 14 false) (leaf 34 false))) (fork (leaf 53 false) (fork (leaf 55 false) (leaf 13 true)))) [3] = false := by decide
example : resolves (fork (fork (leaf 3 false) (fork (leaf 14 false) (leaf 34 false))) (fork (leaf 53 false) (fork (leaf 55 false) (leaf 13 true)))) [14] = false := by decide
example : resolves (fork (fork (leaf 3 false) (fork (leaf 14 false) (leaf 34 false))) (fork (leaf 53 false) (fork (leaf 55 false) (leaf 13 true)))) [34] = false := by decide
example : resolves (fork (fork (leaf 3 false) (fork (leaf 14 false) (leaf 34 false))) (fork (leaf 53 false) (fork (leaf 55 false) (leaf 13 true)))) [53] = false := by decide
example : resolves (fork (fork (leaf 3 false) (fork (leaf 14 false) (leaf 34 false))) (fork (leaf 53 false) (fork (leaf 55 false) (leaf 13 true)))) [55] = false := by decide
example : resolves (fork (fork (leaf 3 false) (fork (leaf 14 false) (leaf 34 false))) (fork (leaf 53 false) (fork (leaf 55 false) (leaf 13 true)))) [13] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 20 true) [20] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 16 true) [16] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
-- ie 09e71f082d599c
example : resolves (fork (leaf 10 false) (leaf 3 true)) [10] = false := by decide
example : resolves (fork (leaf 10 false) (leaf 3 true)) [3] = true := by decide
example : resolves (leaf 20 true) [20] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 15 true) [15] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 17 true) [17] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
-- ie 20a290cbd2f984
example : resolves (fork (leaf 2 false) (leaf 4 true)) [2] = false := by decide
example : resolves (fork (leaf 2 false) (leaf 4 true)) [4] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 12 true) [12] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 20 true) [20] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
-- ie 8c68babb4bfb3c
example : resolves (fork (leaf 40 false) (leaf 3 true)) [40] = false := by decide
example : resolves (fork (leaf 40 false) (leaf 3 true)) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 47 true) [47] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 15 true) [15] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 17 true) [17] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 18 true) [18] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
-- ie 3de39dabe8bf55
example : resolves (fork (leaf 5 false) (fork (leaf 9 false) (leaf 4 true))) [5] = false := by decide
example : resolves (fork (leaf 5 false) (fork (leaf 9 false) (leaf 4 true))) [9] = false := by decide
example : resolves (fork (leaf 5 false) (fork (leaf 9 false) (leaf 4 true))) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 27 true) [27] = true := by decide
example : resolves (leaf 47 true) [47] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 15 true) [15] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 44 true) [44] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
-- ie 1d85d6fc11567e
example : resolves (fork (leaf 14 false) (fork (leaf 18 false) (leaf 2 true))) [14] = false := by decide
example : resolves (fork (leaf 14 false) (fork (leaf 18 false) (leaf 2 true))) [18] = false := by decide
example : resolves (fork (leaf 14 false) (fork (leaf 18 false) (leaf 2 true))) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 25 true) [25] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
-- ie 7f69edcf03c944
example : resolves (fork (fork (leaf 3 false) (leaf 4 false)) (fork (leaf 6 false) (leaf 10 true))) [3] = false := by decide
example : resolves (fork (fork (leaf 3 false) (leaf 4 false)) (fork (leaf 6 false) (leaf 10 true))) [4] = false := by decide
example : resolves (fork (fork (leaf 3 false) (leaf 4 false)) (fork (leaf 6 false) (leaf 10 true))) [6] = false := by decide
example : resolves (fork (fork (leaf 3 false) (leaf 4 false)) (fork (leaf 6 false) (leaf 10 true))) [10] = true := by decide
example : resolves (leaf 16 true) [16] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 15 true) [15] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 45 true) [45] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
-- ie da9deb0eaaab55
example : resolves (fork (leaf 10 false) (fork (leaf 55 false) (leaf 5 true))) [10] = false := by decide
example : resolves (fork (leaf 10 false) (fork (leaf 55 false) (leaf 5 true))) [55] = false := by decide
example : resolves (fork (leaf 10 false) (fork (leaf 55 false) (leaf 5 true))) [5] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 20 true) [20] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
-- ie b0584f24711b7f
example : resolves (fork (leaf 5 false) (fork (leaf 9 false) (leaf 2 true))) [5] = false := by decide
example : resolves (fork (leaf 5 false) (fork (leaf 9 false) (leaf 2 true))) [9] = false := by decide
example : resolves (fork (leaf 5 false) (fork (leaf 9 false) (leaf 2 true))) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 39 true) [39] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 24 true) [24] = true := by decide
example : resolves (leaf 29 true) [29] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 15 true) [15] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
-- ie 241389521e9c4c
example : resolves (fork (leaf 15 false) (leaf 3 true)) [15] = false := by decide
example : resolves (fork (leaf 15 false) (leaf 3 true)) [3] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
-- ie b6ffa0bde28bdb
example : resolves (fork (leaf 33 false) (leaf 8 true)) [33] = false := by decide
example : resolves (fork (leaf 33 false) (leaf 8 true)) [8] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 35 true) [35] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 18 true) [18] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 20 true) [20] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
-- ie 34181aaf808376
example : resolves (fork (leaf 43 false) (leaf 10 true)) [43] = false := by decide
example : resolves (fork (leaf 43 false) (leaf 10 true)) [10] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 19 true) [19] = true := by decide
example : resolves (leaf 15 true) [15] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 50 true) [50] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
-- ie 20519972baf976
example : resolves (fork (leaf 31 false) (fork (leaf 55 false) (leaf 4 true))) [31] = false := by decide
example : resolves (fork (leaf 31 false) (fork (leaf 55 false) (leaf 4 true))) [55] = false := by decide
example : resolves (fork (leaf 31 false) (fork (leaf 55 false) (leaf 4 true))) [4] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
-- ie 3bd9bd85838f9b
example : resolves (fork (leaf 75 false) (leaf 3 true)) [75] = false := by decide
example : resolves (fork (leaf 75 false) (leaf 3 true)) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 12 true) [12] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 68 true) [68] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
-- ie 3823246c34904a
example : resolves (fork (leaf 37 false) (leaf 8 true)) [37] = false := by decide
example : resolves (fork (leaf 37 false) (leaf 8 true)) [8] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
-- ie 1c7996230e2449
example : resolves (fork (fork (leaf 7 false) (fork (leaf 10 false) (leaf 15 false))) (fork (leaf 26 false) (fork (leaf 42 false) (leaf 4 true)))) [7] = false := by decide
example : resolves (fork (fork (leaf 7 false) (fork (leaf 10 false) (leaf 15 false))) (fork (leaf 26 false) (fork (leaf 42 false) (leaf 4 true)))) [10] = false := by decide
example : resolves (fork (fork (leaf 7 false) (fork (leaf 10 false) (leaf 15 false))) (fork (leaf 26 false) (fork (leaf 42 false) (leaf 4 true)))) [15] = false := by decide
example : resolves (fork (fork (leaf 7 false) (fork (leaf 10 false) (leaf 15 false))) (fork (leaf 26 false) (fork (leaf 42 false) (leaf 4 true)))) [26] = false := by decide
example : resolves (fork (fork (leaf 7 false) (fork (leaf 10 false) (leaf 15 false))) (fork (leaf 26 false) (fork (leaf 42 false) (leaf 4 true)))) [42] = false := by decide
example : resolves (fork (fork (leaf 7 false) (fork (leaf 10 false) (leaf 15 false))) (fork (leaf 26 false) (fork (leaf 42 false) (leaf 4 true)))) [4] = true := by decide
example : resolves (leaf 66 true) [66] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
-- ie e5393a59bd7311
example : resolves (fork (leaf 38 false) (leaf 8 true)) [38] = false := by decide
example : resolves (fork (leaf 38 false) (leaf 8 true)) [8] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 32 true) [32] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 44 true) [44] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
-- ie a212b92afaa6f1
example : resolves (fork (leaf 74 false) (leaf 3 true)) [74] = false := by decide
example : resolves (fork (leaf 74 false) (leaf 3 true)) [3] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 18 true) [18] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 18 true) [18] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
-- ie 05ba6fc7e4e070
example : resolves (fork (leaf 7 false) (leaf 2 true)) [7] = false := by decide
example : resolves (fork (leaf 7 false) (leaf 2 true)) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
-- ie c7dd3d32966b4e
example : resolves (fork (fork (leaf 31 false) (leaf 35 false)) (fork (leaf 36 false) (leaf 5 true))) [31] = false := by decide
example : resolves (fork (fork (leaf 31 false) (leaf 35 false)) (fork (leaf 36 false) (leaf 5 true))) [35] = false := by decide
example : resolves (fork (fork (leaf 31 false) (leaf 35 false)) (fork (leaf 36 false) (leaf 5 true))) [36] = false := by decide
example : resolves (fork (fork (leaf 31 false) (leaf 35 false)) (fork (leaf 36 false) (leaf 5 true))) [5] = true := by decide
-- ie 65aa92eb8784bd
example : resolves (fork (leaf 10 false) (leaf 7 true)) [10] = false := by decide
example : resolves (fork (leaf 10 false) (leaf 7 true)) [7] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 15 true) [15] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 18 true) [18] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 37 true) [37] = true := by decide
example : resolves (leaf 12 true) [12] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
-- ie 2ed6501762073b
example : resolves (fork (leaf 8 false) (leaf 19 true)) [8] = false := by decide
example : resolves (fork (leaf 8 false) (leaf 19 true)) [19] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 73 true) [73] = true := by decide
example : resolves (leaf 16 true) [16] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 12 true) [12] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
-- ie acf13be70f5e49
example : resolves (fork (fork (leaf 39 false) (fork (leaf 41 false) (leaf 42 false))) (fork (leaf 56 false) (fork (leaf 67 false) (leaf 7 true)))) [39] = false := by decide
example : resolves (fork (fork (leaf 39 false) (fork (leaf 41 false) (leaf 42 false))) (fork (leaf 56 false) (fork (leaf 67 false) (leaf 7 true)))) [41] = false := by decide
example : resolves (fork (fork (leaf 39 false) (fork (leaf 41 false) (leaf 42 false))) (fork (leaf 56 false) (fork (leaf 67 false) (leaf 7 true)))) [42] = false := by decide
example : resolves (fork (fork (leaf 39 false) (fork (leaf 41 false) (leaf 42 false))) (fork (leaf 56 false) (fork (leaf 67 false) (leaf 7 true)))) [56] = false := by decide
example : resolves (fork (fork (leaf 39 false) (fork (leaf 41 false) (leaf 42 false))) (fork (leaf 56 false) (fork (leaf 67 false) (leaf 7 true)))) [67] = false := by decide
example : resolves (fork (fork (leaf 39 false) (fork (leaf 41 false) (leaf 42 false))) (fork (leaf 56 false) (fork (leaf 67 false) (leaf 7 true)))) [7] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 35 true) [35] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 36 true) [36] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 19 true) [19] = true := by decide
example : resolves (leaf 33 true) [33] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 25 true) [25] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 35 true) [35] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
-- ie f53457ec9e33d8
example : resolves (fork (leaf 37 false) (leaf 10 true)) [37] = false := by decide
example : resolves (fork (leaf 37 false) (leaf 10 true)) [10] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
-- ie 5d8f875cb1d40a
example : resolves (fork (fork (leaf 3 false) (leaf 7 false)) (fork (leaf 11 false) (leaf 13 true))) [3] = false := by decide
example : resolves (fork (fork (leaf 3 false) (leaf 7 false)) (fork (leaf 11 false) (leaf 13 true))) [7] = false := by decide
example : resolves (fork (fork (leaf 3 false) (leaf 7 false)) (fork (leaf 11 false) (leaf 13 true))) [11] = false := by decide
example : resolves (fork (fork (leaf 3 false) (leaf 7 false)) (fork (leaf 11 false) (leaf 13 true))) [13] = true := by decide
-- ie 3942de67d2d3fa
example : resolves (fork (fork (fork (fork (leaf 10 false) (leaf 11 false)) (fork (leaf 12 false) (leaf 13 false))) (fork (fork (leaf 15 false) (leaf 16 false)) (fork (leaf 17 false) (leaf 18 false)))) (fork (fork (fork (leaf 27 false) (leaf 28 false)) (fork (leaf 31 false) (leaf 95 false))) (fork (fork (leaf 118 false) (leaf 119 false)) (fork (leaf 149 false) (leaf 3 true))))) [10] = false := by decide
example : resolves (fork (fork (fork (fork (leaf 10 false) (leaf 11 false)) (fork (leaf 12 false) (leaf 13 false))) (fork (fork (leaf 15 false) (leaf 16 false)) (fork (leaf 17 false) (leaf 18 false)))) (fork (fork (fork (leaf 27 false) (leaf 28 false)) (fork (leaf 31 false) (leaf 95 false))) (fork (fork (leaf 118 false) (leaf 119 false)) (fork (leaf 149 false) (leaf 3 true))))) [11] = false := by decide
example : resolves (fork (fork (fork (fork (leaf 10 false) (leaf 11 false)) (fork (leaf 12 false) (leaf 13 false))) (fork (fork (leaf 15 false) (leaf 16 false)) (fork (leaf 17 false) (leaf 18 false)))) (fork (fork (fork (leaf 27 false) (leaf 28 false)) (fork (leaf 31 false) (leaf 95 false))) (fork (fork (leaf 118 false) (leaf 119 false)) (fork (leaf 149 false) (leaf 3 true))))) [12] = false := by decide
example : resolves (fork (fork (fork (fork (leaf 10 false) (leaf 11 false)) (fork (leaf 12 false) (leaf 13 false))) (fork (fork (leaf 15 false) (leaf 16 false)) (fork (leaf 17 false) (leaf 18 false)))) (fork (fork (fork (leaf 27 false) (leaf 28 false)) (fork (leaf 31 false) (leaf 95 false))) (fork (fork (leaf 118 false) (leaf 119 false)) (fork (leaf 149 false) (leaf 3 true))))) [13] = false := by decide
example : resolves (fork (fork (fork (fork (leaf 10 false) (leaf 11 false)) (fork (leaf 12 false) (leaf 13 false))) (fork (fork (leaf 15 false) (leaf 16 false)) (fork (leaf 17 false) (leaf 18 false)))) (fork (fork (fork (leaf 27 false) (leaf 28 false)) (fork (leaf 31 false) (leaf 95 false))) (fork (fork (leaf 118 false) (leaf 119 false)) (fork (leaf 149 false) (leaf 3 true))))) [15] = false := by decide
example : resolves (fork (fork (fork (fork (leaf 10 false) (leaf 11 false)) (fork (leaf 12 false) (leaf 13 false))) (fork (fork (leaf 15 false) (leaf 16 false)) (fork (leaf 17 false) (leaf 18 false)))) (fork (fork (fork (leaf 27 false) (leaf 28 false)) (fork (leaf 31 false) (leaf 95 false))) (fork (fork (leaf 118 false) (leaf 119 false)) (fork (leaf 149 false) (leaf 3 true))))) [16] = false := by decide
example : resolves (fork (fork (fork (fork (leaf 10 false) (leaf 11 false)) (fork (leaf 12 false) (leaf 13 false))) (fork (fork (leaf 15 false) (leaf 16 false)) (fork (leaf 17 false) (leaf 18 false)))) (fork (fork (fork (leaf 27 false) (leaf 28 false)) (fork (leaf 31 false) (leaf 95 false))) (fork (fork (leaf 118 false) (leaf 119 false)) (fork (leaf 149 false) (leaf 3 true))))) [17] = false := by decide
example : resolves (fork (fork (fork (fork (leaf 10 false) (leaf 11 false)) (fork (leaf 12 false) (leaf 13 false))) (fork (fork (leaf 15 false) (leaf 16 false)) (fork (leaf 17 false) (leaf 18 false)))) (fork (fork (fork (leaf 27 false) (leaf 28 false)) (fork (leaf 31 false) (leaf 95 false))) (fork (fork (leaf 118 false) (leaf 119 false)) (fork (leaf 149 false) (leaf 3 true))))) [18] = false := by decide
example : resolves (fork (fork (fork (fork (leaf 10 false) (leaf 11 false)) (fork (leaf 12 false) (leaf 13 false))) (fork (fork (leaf 15 false) (leaf 16 false)) (fork (leaf 17 false) (leaf 18 false)))) (fork (fork (fork (leaf 27 false) (leaf 28 false)) (fork (leaf 31 false) (leaf 95 false))) (fork (fork (leaf 118 false) (leaf 119 false)) (fork (leaf 149 false) (leaf 3 true))))) [27] = false := by decide
example : resolves (fork (fork (fork (fork (leaf 10 false) (leaf 11 false)) (fork (leaf 12 false) (leaf 13 false))) (fork (fork (leaf 15 false) (leaf 16 false)) (fork (leaf 17 false) (leaf 18 false)))) (fork (fork (fork (leaf 27 false) (leaf 28 false)) (fork (leaf 31 false) (leaf 95 false))) (fork (fork (leaf 118 false) (leaf 119 false)) (fork (leaf 149 false) (leaf 3 true))))) [28] = false := by decide
example : resolves (fork (fork (fork (fork (leaf 10 false) (leaf 11 false)) (fork (leaf 12 false) (leaf 13 false))) (fork (fork (leaf 15 false) (leaf 16 false)) (fork (leaf 17 false) (leaf 18 false)))) (fork (fork (fork (leaf 27 false) (leaf 28 false)) (fork (leaf 31 false) (leaf 95 false))) (fork (fork (leaf 118 false) (leaf 119 false)) (fork (leaf 149 false) (leaf 3 true))))) [31] = false := by decide
example : resolves (fork (fork (fork (fork (leaf 10 false) (leaf 11 false)) (fork (leaf 12 false) (leaf 13 false))) (fork (fork (leaf 15 false) (leaf 16 false)) (fork (leaf 17 false) (leaf 18 false)))) (fork (fork (fork (leaf 27 false) (leaf 28 false)) (fork (leaf 31 false) (leaf 95 false))) (fork (fork (leaf 118 false) (leaf 119 false)) (fork (leaf 149 false) (leaf 3 true))))) [95] = false := by decide
example : resolves (fork (fork (fork (fork (leaf 10 false) (leaf 11 false)) (fork (leaf 12 false) (leaf 13 false))) (fork (fork (leaf 15 false) (leaf 16 false)) (fork (leaf 17 false) (leaf 18 false)))) (fork (fork (fork (leaf 27 false) (leaf 28 false)) (fork (leaf 31 false) (leaf 95 false))) (fork (fork (leaf 118 false) (leaf 119 false)) (fork (leaf 149 false) (leaf 3 true))))) [118] = false := by decide
example : resolves (fork (fork (fork (fork (leaf 10 false) (leaf 11 false)) (fork (leaf 12 false) (leaf 13 false))) (fork (fork (leaf 15 false) (leaf 16 false)) (fork (leaf 17 false) (leaf 18 false)))) (fork (fork (fork (leaf 27 false) (leaf 28 false)) (fork (leaf 31 false) (leaf 95 false))) (fork (fork (leaf 118 false) (leaf 119 false)) (fork (leaf 149 false) (leaf 3 true))))) [119] = false := by decide
example : resolves (fork (fork (fork (fork (leaf 10 false) (leaf 11 false)) (fork (leaf 12 false) (leaf 13 false))) (fork (fork (leaf 15 false) (leaf 16 false)) (fork (leaf 17 false) (leaf 18 false)))) (fork (fork (fork (leaf 27 false) (leaf 28 false)) (fork (leaf 31 false) (leaf 95 false))) (fork (fork (leaf 118 false) (leaf 119 false)) (fork (leaf 149 false) (leaf 3 true))))) [149] = false := by decide
example : resolves (fork (fork (fork (fork (leaf 10 false) (leaf 11 false)) (fork (leaf 12 false) (leaf 13 false))) (fork (fork (leaf 15 false) (leaf 16 false)) (fork (leaf 17 false) (leaf 18 false)))) (fork (fork (fork (leaf 27 false) (leaf 28 false)) (fork (leaf 31 false) (leaf 95 false))) (fork (fork (leaf 118 false) (leaf 119 false)) (fork (leaf 149 false) (leaf 3 true))))) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
-- ie d4307dfd9f225d
example : resolves (fork (leaf 33 false) (leaf 8 true)) [33] = false := by decide
example : resolves (fork (leaf 33 false) (leaf 8 true)) [8] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
-- ie 9980c9c6c54846
example : resolves (fork (leaf 31 false) (leaf 8 true)) [31] = false := by decide
example : resolves (fork (leaf 31 false) (leaf 8 true)) [8] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 267 true) [267] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
-- ie 84837931ff24ca
example : resolves (fork (leaf 59 false) (fork (leaf 90 false) (leaf 243 true))) [59] = false := by decide
example : resolves (fork (leaf 59 false) (fork (leaf 90 false) (leaf 243 true))) [90] = false := by decide
example : resolves (fork (leaf 59 false) (fork (leaf 90 false) (leaf 243 true))) [243] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 17 true) [17] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 15 true) [15] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
-- ie 01694156622e71
example : resolves (fork (fork (leaf 8 false) (leaf 9 false)) (fork (leaf 24 false) (leaf 36 true))) [8] = false := by decide
example : resolves (fork (fork (leaf 8 false) (leaf 9 false)) (fork (leaf 24 false) (leaf 36 true))) [9] = false := by decide
example : resolves (fork (fork (leaf 8 false) (leaf 9 false)) (fork (leaf 24 false) (leaf 36 true))) [24] = false := by decide
example : resolves (fork (fork (leaf 8 false) (leaf 9 false)) (fork (leaf 24 false) (leaf 36 true))) [36] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 23 true) [23] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
-- ie c23e274b3a7412
example : resolves (fork (leaf 11 false) (leaf 2 true)) [11] = false := by decide
example : resolves (fork (leaf 11 false) (leaf 2 true)) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
-- ie 9d18e88db4d93d
example : resolves (fork (fork (leaf 29 false) (leaf 37 false)) (fork (leaf 39 false) (leaf 4 true))) [29] = false := by decide
example : resolves (fork (fork (leaf 29 false) (leaf 37 false)) (fork (leaf 39 false) (leaf 4 true))) [37] = false := by decide
example : resolves (fork (fork (leaf 29 false) (leaf 37 false)) (fork (leaf 39 false) (leaf 4 true))) [39] = false := by decide
example : resolves (fork (fork (leaf 29 false) (leaf 37 false)) (fork (leaf 39 false) (leaf 4 true))) [4] = true := by decide
-- ie e25848045e8925
example : resolves (fork (fork (leaf 13 false) (leaf 15 false)) (fork (leaf 16 false) (fork (leaf 17 false) (leaf 31 true)))) [13] = false := by decide
example : resolves (fork (fork (leaf 13 false) (leaf 15 false)) (fork (leaf 16 false) (fork (leaf 17 false) (leaf 31 true)))) [15] = false := by decide
example : resolves (fork (fork (leaf 13 false) (leaf 15 false)) (fork (leaf 16 false) (fork (leaf 17 false) (leaf 31 true)))) [16] = false := by decide
example : resolves (fork (fork (leaf 13 false) (leaf 15 false)) (fork (leaf 16 false) (fork (leaf 17 false) (leaf 31 true)))) [17] = false := by decide
example : resolves (fork (fork (leaf 13 false) (leaf 15 false)) (fork (leaf 16 false) (fork (leaf 17 false) (leaf 31 true)))) [31] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
-- ie c36d504b41fe8d
example : resolves (fork (leaf 9 false) (leaf 4 true)) [9] = false := by decide
example : resolves (fork (leaf 9 false) (leaf 4 true)) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
-- ie 78a93413bacc60
example : resolves (fork (fork (leaf 9 false) (fork (leaf 13 false) (leaf 20 false))) (fork (leaf 22 false) (fork (leaf 28 false) (leaf 8 true)))) [9] = false := by decide
example : resolves (fork (fork (leaf 9 false) (fork (leaf 13 false) (leaf 20 false))) (fork (leaf 22 false) (fork (leaf 28 false) (leaf 8 true)))) [13] = false := by decide
example : resolves (fork (fork (leaf 9 false) (fork (leaf 13 false) (leaf 20 false))) (fork (leaf 22 false) (fork (leaf 28 false) (leaf 8 true)))) [20] = false := by decide
example : resolves (fork (fork (leaf 9 false) (fork (leaf 13 false) (leaf 20 false))) (fork (leaf 22 false) (fork (leaf 28 false) (leaf 8 true)))) [22] = false := by decide
example : resolves (fork (fork (leaf 9 false) (fork (leaf 13 false) (leaf 20 false))) (fork (leaf 22 false) (fork (leaf 28 false) (leaf 8 true)))) [28] = false := by decide
example : resolves (fork (fork (leaf 9 false) (fork (leaf 13 false) (leaf 20 false))) (fork (leaf 22 false) (fork (leaf 28 false) (leaf 8 true)))) [8] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
-- ie 337cf6a8967b1f
example : resolves (fork (leaf 6 false) (fork (leaf 10 false) (leaf 4 true))) [6] = false := by decide
example : resolves (fork (leaf 6 false) (fork (leaf 10 false) (leaf 4 true))) [10] = false := by decide
example : resolves (fork (leaf 6 false) (fork (leaf 10 false) (leaf 4 true))) [4] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 27 true) [27] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
-- ie cd67263f8a516a
example : resolves (fork (fork (fork (leaf 6 false) (leaf 8 false)) (fork (leaf 10 false) (leaf 11 false))) (fork (fork (leaf 12 false) (leaf 13 false)) (fork (leaf 21 false) (fork (leaf 25 false) (leaf 34 true))))) [6] = false := by decide
example : resolves (fork (fork (fork (leaf 6 false) (leaf 8 false)) (fork (leaf 10 false) (leaf 11 false))) (fork (fork (leaf 12 false) (leaf 13 false)) (fork (leaf 21 false) (fork (leaf 25 false) (leaf 34 true))))) [8] = false := by decide
example : resolves (fork (fork (fork (leaf 6 false) (leaf 8 false)) (fork (leaf 10 false) (leaf 11 false))) (fork (fork (leaf 12 false) (leaf 13 false)) (fork (leaf 21 false) (fork (leaf 25 false) (leaf 34 true))))) [10] = false := by decide
example : resolves (fork (fork (fork (leaf 6 false) (leaf 8 false)) (fork (leaf 10 false) (leaf 11 false))) (fork (fork (leaf 12 false) (leaf 13 false)) (fork (leaf 21 false) (fork (leaf 25 false) (leaf 34 true))))) [11] = false := by decide
example : resolves (fork (fork (fork (leaf 6 false) (leaf 8 false)) (fork (leaf 10 false) (leaf 11 false))) (fork (fork (leaf 12 false) (leaf 13 false)) (fork (leaf 21 false) (fork (leaf 25 false) (leaf 34 true))))) [12] = false := by decide
example : resolves (fork (fork (fork (leaf 6 false) (leaf 8 false)) (fork (leaf 10 false) (leaf 11 false))) (fork (fork (leaf 12 false) (leaf 13 false)) (fork (leaf 21 false) (fork (leaf 25 false) (leaf 34 true))))) [13] = false := by decide
example : resolves (fork (fork (fork (leaf 6 false) (leaf 8 false)) (fork (leaf 10 false) (leaf 11 false))) (fork (fork (leaf 12 false) (leaf 13 false)) (fork (leaf 21 false) (fork (leaf 25 false) (leaf 34 true))))) [21] = false := by decide
example : resolves (fork (fork (fork (leaf 6 false) (leaf 8 false)) (fork (leaf 10 false) (leaf 11 false))) (fork (fork (leaf 12 false) (leaf 13 false)) (fork (leaf 21 false) (fork (leaf 25 false) (leaf 34 true))))) [25] = false := by decide
example : resolves (fork (fork (fork (leaf 6 false) (leaf 8 false)) (fork (leaf 10 false) (leaf 11 false))) (fork (fork (leaf 12 false) (leaf 13 false)) (fork (leaf 21 false) (fork (leaf 25 false) (leaf 34 true))))) [34] = true := by decide
-- ie c4139e30a01920
example : resolves (fork (leaf 20 false) (fork (leaf 22 false) (leaf 25 true))) [20] = false := by decide
example : resolves (fork (leaf 20 false) (fork (leaf 22 false) (leaf 25 true))) [22] = false := by decide
example : resolves (fork (leaf 20 false) (fork (leaf 22 false) (leaf 25 true))) [25] = true := by decide
-- ie 4595cf6cf9333b
example : resolves (fork (leaf 14 false) (leaf 4 true)) [14] = false := by decide
example : resolves (fork (leaf 14 false) (leaf 4 true)) [4] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
-- ie 6ee6e4a625a608
example : resolves (fork (fork (leaf 4 false) (leaf 5 false)) (fork (leaf 6 false) (leaf 24 true))) [4] = false := by decide
example : resolves (fork (fork (leaf 4 false) (leaf 5 false)) (fork (leaf 6 false) (leaf 24 true))) [5] = false := by decide
example : resolves (fork (fork (leaf 4 false) (leaf 5 false)) (fork (leaf 6 false) (leaf 24 true))) [6] = false := by decide
example : resolves (fork (fork (leaf 4 false) (leaf 5 false)) (fork (leaf 6 false) (leaf 24 true))) [24] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 15 true) [15] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 34 true) [34] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 26 true) [26] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 25 true) [25] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
-- ie 0468473c7fd632
example : resolves (fork (leaf 70 false) (leaf 4 true)) [70] = false := by decide
example : resolves (fork (leaf 70 false) (leaf 4 true)) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
-- ie b179b95c47e7df
example : resolves (fork (leaf 28 false) (fork (leaf 36 false) (leaf 9 true))) [28] = false := by decide
example : resolves (fork (leaf 28 false) (fork (leaf 36 false) (leaf 9 true))) [36] = false := by decide
example : resolves (fork (leaf 28 false) (fork (leaf 36 false) (leaf 9 true))) [9] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 19 true) [19] = true := by decide
example : resolves (leaf 52 true) [52] = true := by decide
-- ie 20e60ce7bfa7c3
example : resolves (fork (fork (leaf 23 false) (leaf 25 false)) (fork (leaf 26 false) (fork (leaf 45 false) (leaf 31 true)))) [23] = false := by decide
example : resolves (fork (fork (leaf 23 false) (leaf 25 false)) (fork (leaf 26 false) (fork (leaf 45 false) (leaf 31 true)))) [25] = false := by decide
example : resolves (fork (fork (leaf 23 false) (leaf 25 false)) (fork (leaf 26 false) (fork (leaf 45 false) (leaf 31 true)))) [26] = false := by decide
example : resolves (fork (fork (leaf 23 false) (leaf 25 false)) (fork (leaf 26 false) (fork (leaf 45 false) (leaf 31 true)))) [45] = false := by decide
example : resolves (fork (fork (leaf 23 false) (leaf 25 false)) (fork (leaf 26 false) (fork (leaf 45 false) (leaf 31 true)))) [31] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 34 true) [34] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
-- ie 75c073d59af3a6
example : resolves (fork (leaf 63 false) (leaf 32 true)) [63] = false := by decide
example : resolves (fork (leaf 63 false) (leaf 32 true)) [32] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
-- ie e59cd455806daa
example : resolves (fork (leaf 59 false) (fork (leaf 62 false) (leaf 4 true))) [59] = false := by decide
example : resolves (fork (leaf 59 false) (fork (leaf 62 false) (leaf 4 true))) [62] = false := by decide
example : resolves (fork (leaf 59 false) (fork (leaf 62 false) (leaf 4 true))) [4] = true := by decide
-- ie a23e017c9e4794
example : resolves (fork (leaf 26 false) (leaf 37 true)) [26] = false := by decide
example : resolves (fork (leaf 26 false) (leaf 37 true)) [37] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 28 true) [28] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
-- ie 0c9338e9252c0c
example : resolves (fork (fork (leaf 7 false) (fork (leaf 9 false) (leaf 16 false))) (fork (fork (leaf 21 false) (leaf 22 false)) (fork (leaf 23 false) (leaf 48 true)))) [7] = false := by decide
example : resolves (fork (fork (leaf 7 false) (fork (leaf 9 false) (leaf 16 false))) (fork (fork (leaf 21 false) (leaf 22 false)) (fork (leaf 23 false) (leaf 48 true)))) [9] = false := by decide
example : resolves (fork (fork (leaf 7 false) (fork (leaf 9 false) (leaf 16 false))) (fork (fork (leaf 21 false) (leaf 22 false)) (fork (leaf 23 false) (leaf 48 true)))) [16] = false := by decide
example : resolves (fork (fork (leaf 7 false) (fork (leaf 9 false) (leaf 16 false))) (fork (fork (leaf 21 false) (leaf 22 false)) (fork (leaf 23 false) (leaf 48 true)))) [21] = false := by decide
example : resolves (fork (fork (leaf 7 false) (fork (leaf 9 false) (leaf 16 false))) (fork (fork (leaf 21 false) (leaf 22 false)) (fork (leaf 23 false) (leaf 48 true)))) [22] = false := by decide
example : resolves (fork (fork (leaf 7 false) (fork (leaf 9 false) (leaf 16 false))) (fork (fork (leaf 21 false) (leaf 22 false)) (fork (leaf 23 false) (leaf 48 true)))) [23] = false := by decide
example : resolves (fork (fork (leaf 7 false) (fork (leaf 9 false) (leaf 16 false))) (fork (fork (leaf 21 false) (leaf 22 false)) (fork (leaf 23 false) (leaf 48 true)))) [48] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
-- ie 690cad63919b07
example : resolves (fork (leaf 21 false) (leaf 2 true)) [21] = false := by decide
example : resolves (fork (leaf 21 false) (leaf 2 true)) [2] = true := by decide
example : resolves (leaf 28 true) [28] = true := by decide
example : resolves (leaf 52 true) [52] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 37 true) [37] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 24 true) [24] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
-- ie f9f6b8a503a2c1
example : resolves (fork (leaf 86 false) (leaf 100 true)) [86] = false := by decide
example : resolves (fork (leaf 86 false) (leaf 100 true)) [100] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 35 true) [35] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 38 true) [38] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 35 true) [35] = true := by decide
-- ie 20de9660935c02
example : resolves (fork (fork (leaf 7 false) (fork (leaf 23 false) (leaf 31 false))) (fork (leaf 37 false) (fork (leaf 39 false) (leaf 4 true)))) [7] = false := by decide
example : resolves (fork (fork (leaf 7 false) (fork (leaf 23 false) (leaf 31 false))) (fork (leaf 37 false) (fork (leaf 39 false) (leaf 4 true)))) [23] = false := by decide
example : resolves (fork (fork (leaf 7 false) (fork (leaf 23 false) (leaf 31 false))) (fork (leaf 37 false) (fork (leaf 39 false) (leaf 4 true)))) [31] = false := by decide
example : resolves (fork (fork (leaf 7 false) (fork (leaf 23 false) (leaf 31 false))) (fork (leaf 37 false) (fork (leaf 39 false) (leaf 4 true)))) [37] = false := by decide
example : resolves (fork (fork (leaf 7 false) (fork (leaf 23 false) (leaf 31 false))) (fork (leaf 37 false) (fork (leaf 39 false) (leaf 4 true)))) [39] = false := by decide
example : resolves (fork (fork (leaf 7 false) (fork (leaf 23 false) (leaf 31 false))) (fork (leaf 37 false) (fork (leaf 39 false) (leaf 4 true)))) [4] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 53 true) [53] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 16 true) [16] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 107 true) [107] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 37 true) [37] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
-- ie f94910d2ab548b
example : resolves (fork (leaf 26 false) (leaf 9 true)) [26] = false := by decide
example : resolves (fork (leaf 26 false) (leaf 9 true)) [9] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 24 true) [24] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
-- ie e27ce86391d68c
example : resolves (fork (leaf 41 false) (leaf 5 true)) [41] = false := by decide
example : resolves (fork (leaf 41 false) (leaf 5 true)) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 63 true) [63] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 232 true) [232] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 30 true) [30] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
-- ie 89d1647ab344b6
example : resolves (fork (leaf 1 false) (fork (leaf 13 false) (leaf 3 true))) [1] = false := by decide
example : resolves (fork (leaf 1 false) (fork (leaf 13 false) (leaf 3 true))) [13] = false := by decide
example : resolves (fork (leaf 1 false) (fork (leaf 13 false) (leaf 3 true))) [3] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
-- ie 2affe506682c7d
example : resolves (fork (leaf 3 false) (fork (leaf 6 false) (leaf 10 false))) [3] = false := by decide
example : resolves (fork (leaf 3 false) (fork (leaf 6 false) (leaf 10 false))) [6] = false := by decide
example : resolves (fork (leaf 3 false) (fork (leaf 6 false) (leaf 10 false))) [10] = false := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 93 true) [93] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 17 true) [17] = true := by decide
example : resolves (leaf 20 true) [20] = true := by decide
example : resolves (leaf 16 true) [16] = true := by decide
-- ie 395fdc7ec0f4d3
example : resolves (fork (leaf 48 false) (fork (leaf 53 false) (leaf 4 true))) [48] = false := by decide
example : resolves (fork (leaf 48 false) (fork (leaf 53 false) (leaf 4 true))) [53] = false := by decide
example : resolves (fork (leaf 48 false) (fork (leaf 53 false) (leaf 4 true))) [4] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 34 true) [34] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 12 true) [12] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 15 true) [15] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 29 true) [29] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
-- ie bcf73c5390a74f
example : resolves (fork (fork (leaf 31 false) (leaf 36 false)) (fork (leaf 101 false) (leaf 4 true))) [31] = false := by decide
example : resolves (fork (fork (leaf 31 false) (leaf 36 false)) (fork (leaf 101 false) (leaf 4 true))) [36] = false := by decide
example : resolves (fork (fork (leaf 31 false) (leaf 36 false)) (fork (leaf 101 false) (leaf 4 true))) [101] = false := by decide
example : resolves (fork (fork (leaf 31 false) (leaf 36 false)) (fork (leaf 101 false) (leaf 4 true))) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 49 true) [49] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 16 true) [16] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 17 true) [17] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 12 true) [12] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 16 true) [16] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 16 true) [16] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 17 true) [17] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 25 true) [25] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 12 true) [12] = true := by decide
-- ie a85809c4ce1dbf
example : resolves (fork (leaf 6 false) (leaf 3 true)) [6] = false := by decide
example : resolves (fork (leaf 6 false) (leaf 3 true)) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 30 true) [30] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 22 true) [22] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
-- ie 6348db95914f6c
example : resolves (fork (leaf 33 false) (leaf 5 true)) [33] = false := by decide
example : resolves (fork (leaf 33 false) (leaf 5 true)) [5] = true := by decide
example : resolves (leaf 12 true) [12] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 17 true) [17] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 47 true) [47] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 12 true) [12] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
-- ie 4f17ac4de1e959
example : resolves (fork (leaf 32 false) (leaf 5 true)) [32] = false := by decide
example : resolves (fork (leaf 32 false) (leaf 5 true)) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
-- ie 74165be93e05c1
example : resolves (fork (leaf 169 false) (leaf 172 true)) [169] = false := by decide
example : resolves (fork (leaf 169 false) (leaf 172 true)) [172] = true := by decide
example : resolves (leaf 16 true) [16] = true := by decide
example : resolves (leaf 16 true) [16] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 73 true) [73] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 30 true) [30] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 19 true) [19] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 19 true) [19] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
-- ie 5da2aa8d42656a
example : resolves (fork (fork (leaf 354 false) (leaf 948 false)) (fork (leaf 952 false) (leaf 4 true))) [354] = false := by decide
example : resolves (fork (fork (leaf 354 false) (leaf 948 false)) (fork (leaf 952 false) (leaf 4 true))) [948] = false := by decide
example : resolves (fork (fork (leaf 354 false) (leaf 948 false)) (fork (leaf 952 false) (leaf 4 true))) [952] = false := by decide
example : resolves (fork (fork (leaf 354 false) (leaf 948 false)) (fork (leaf 952 false) (leaf 4 true))) [4] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 69 true) [69] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 35 true) [35] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 36 true) [36] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
-- ie e2abd1738f840f
example : resolves (fork (leaf 21 false) (leaf 4 true)) [21] = false := by decide
example : resolves (fork (leaf 21 false) (leaf 4 true)) [4] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 31 true) [31] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
-- ie 76a82827f72490
example : resolves (fork (fork (leaf 5 false) (fork (leaf 6 false) (leaf 10 false))) (fork (leaf 12 false) (fork (leaf 15 false) (leaf 21 true)))) [5] = false := by decide
example : resolves (fork (fork (leaf 5 false) (fork (leaf 6 false) (leaf 10 false))) (fork (leaf 12 false) (fork (leaf 15 false) (leaf 21 true)))) [6] = false := by decide
example : resolves (fork (fork (leaf 5 false) (fork (leaf 6 false) (leaf 10 false))) (fork (leaf 12 false) (fork (leaf 15 false) (leaf 21 true)))) [10] = false := by decide
example : resolves (fork (fork (leaf 5 false) (fork (leaf 6 false) (leaf 10 false))) (fork (leaf 12 false) (fork (leaf 15 false) (leaf 21 true)))) [12] = false := by decide
example : resolves (fork (fork (leaf 5 false) (fork (leaf 6 false) (leaf 10 false))) (fork (leaf 12 false) (fork (leaf 15 false) (leaf 21 true)))) [15] = false := by decide
example : resolves (fork (fork (leaf 5 false) (fork (leaf 6 false) (leaf 10 false))) (fork (leaf 12 false) (fork (leaf 15 false) (leaf 21 true)))) [21] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 33 true) [33] = true := by decide
example : resolves (leaf 25 true) [25] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 12 true) [12] = true := by decide
example : resolves (leaf 51 true) [51] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
-- ie c040f0c0f2cd76
example : resolves (fork (leaf 57 false) (leaf 3 true)) [57] = false := by decide
example : resolves (fork (leaf 57 false) (leaf 3 true)) [3] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
-- ie cfeacd2e1d9a28
example : resolves (fork (fork (leaf 15 false) (fork (leaf 20 false) (leaf 22 false))) (fork (fork (leaf 54 false) (leaf 56 false)) (fork (leaf 57 false) (leaf 47 true)))) [15] = false := by decide
example : resolves (fork (fork (leaf 15 false) (fork (leaf 20 false) (leaf 22 false))) (fork (fork (leaf 54 false) (leaf 56 false)) (fork (leaf 57 false) (leaf 47 true)))) [20] = false := by decide
example : resolves (fork (fork (leaf 15 false) (fork (leaf 20 false) (leaf 22 false))) (fork (fork (leaf 54 false) (leaf 56 false)) (fork (leaf 57 false) (leaf 47 true)))) [22] = false := by decide
example : resolves (fork (fork (leaf 15 false) (fork (leaf 20 false) (leaf 22 false))) (fork (fork (leaf 54 false) (leaf 56 false)) (fork (leaf 57 false) (leaf 47 true)))) [54] = false := by decide
example : resolves (fork (fork (leaf 15 false) (fork (leaf 20 false) (leaf 22 false))) (fork (fork (leaf 54 false) (leaf 56 false)) (fork (leaf 57 false) (leaf 47 true)))) [56] = false := by decide
example : resolves (fork (fork (leaf 15 false) (fork (leaf 20 false) (leaf 22 false))) (fork (fork (leaf 54 false) (leaf 56 false)) (fork (leaf 57 false) (leaf 47 true)))) [57] = false := by decide
example : resolves (fork (fork (leaf 15 false) (fork (leaf 20 false) (leaf 22 false))) (fork (fork (leaf 54 false) (leaf 56 false)) (fork (leaf 57 false) (leaf 47 true)))) [47] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
-- ie ee8e4389869972
example : resolves (fork (fork (leaf 108 false) (fork (leaf 110 false) (leaf 116 false))) (fork (leaf 121 false) (fork (leaf 131 false) (leaf 175 true)))) [108] = false := by decide
example : resolves (fork (fork (leaf 108 false) (fork (leaf 110 false) (leaf 116 false))) (fork (leaf 121 false) (fork (leaf 131 false) (leaf 175 true)))) [110] = false := by decide
example : resolves (fork (fork (leaf 108 false) (fork (leaf 110 false) (leaf 116 false))) (fork (leaf 121 false) (fork (leaf 131 false) (leaf 175 true)))) [116] = false := by decide
example : resolves (fork (fork (leaf 108 false) (fork (leaf 110 false) (leaf 116 false))) (fork (leaf 121 false) (fork (leaf 131 false) (leaf 175 true)))) [121] = false := by decide
example : resolves (fork (fork (leaf 108 false) (fork (leaf 110 false) (leaf 116 false))) (fork (leaf 121 false) (fork (leaf 131 false) (leaf 175 true)))) [131] = false := by decide
example : resolves (fork (fork (leaf 108 false) (fork (leaf 110 false) (leaf 116 false))) (fork (leaf 121 false) (fork (leaf 131 false) (leaf 175 true)))) [175] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 17 true) [17] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 52 true) [52] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 37 true) [37] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 30 true) [30] = true := by decide
-- ie 3df54215d7ed61
example : resolves (fork (leaf 43 false) (fork (leaf 53 false) (leaf 5 true))) [43] = false := by decide
example : resolves (fork (leaf 43 false) (fork (leaf 53 false) (leaf 5 true))) [53] = false := by decide
example : resolves (fork (leaf 43 false) (fork (leaf 53 false) (leaf 5 true))) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 78 true) [78] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
-- ie dd41f2483e73c0
example : resolves (fork (leaf 34 false) (leaf 2 true)) [34] = false := by decide
example : resolves (fork (leaf 34 false) (leaf 2 true)) [2] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 54 true) [54] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 12 true) [12] = true := by decide
example : resolves (leaf 26 true) [26] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 17 true) [17] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 23 true) [23] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
-- ie f40ad3e3c1a41a
example : resolves (fork (leaf 41 false) (leaf 7 true)) [41] = false := by decide
example : resolves (fork (leaf 41 false) (leaf 7 true)) [7] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 38 true) [38] = true := by decide
example : resolves (leaf 27 true) [27] = true := by decide
example : resolves (leaf 31 true) [31] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 40 true) [40] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 28 true) [28] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 25 true) [25] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
-- ie f3926569883086
example : resolves (fork (leaf 5 false) (fork (leaf 8 false) (leaf 14 true))) [5] = false := by decide
example : resolves (fork (leaf 5 false) (fork (leaf 8 false) (leaf 14 true))) [8] = false := by decide
example : resolves (fork (leaf 5 false) (fork (leaf 8 false) (leaf 14 true))) [14] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 25 true) [25] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 12 true) [12] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 33 true) [33] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 23 true) [23] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 24 true) [24] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 17 true) [17] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 30 true) [30] = true := by decide
example : resolves (leaf 24 true) [24] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 19 true) [19] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 31 true) [31] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
-- ie 4e61d8dffdc347
example : resolves (fork (leaf 128 false) (fork (leaf 142 false) (leaf 4 true))) [128] = false := by decide
example : resolves (fork (leaf 128 false) (fork (leaf 142 false) (leaf 4 true))) [142] = false := by decide
example : resolves (fork (leaf 128 false) (fork (leaf 142 false) (leaf 4 true))) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 27 true) [27] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 105 true) [105] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 74 true) [74] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 31 true) [31] = true := by decide
-- ie 151c5d6f0b3c02
example : resolves (fork (leaf 7 false) (leaf 3 true)) [7] = false := by decide
example : resolves (fork (leaf 7 false) (leaf 3 true)) [3] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 23 true) [23] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 63 true) [63] = true := by decide
example : resolves (leaf 228 true) [228] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 75 true) [75] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 52 true) [52] = true := by decide
example : resolves (leaf 15 true) [15] = true := by decide
example : resolves (leaf 25 true) [25] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 40 true) [40] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 226 true) [226] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 36 true) [36] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 39 true) [39] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 15 true) [15] = true := by decide
example : resolves (leaf 12 true) [12] = true := by decide
example : resolves (leaf 22 true) [22] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 32 true) [32] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 65 true) [65] = true := by decide
example : resolves (leaf 16 true) [16] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 18 true) [18] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 25 true) [25] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 19 true) [19] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 26 true) [26] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 15 true) [15] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 30 true) [30] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 40 true) [40] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 19 true) [19] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 20 true) [20] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
-- bd 7d5344b516e5e4
example : resolves (fork (leaf 81 false) (leaf 3 true)) [81] = false := by decide
example : resolves (fork (leaf 81 false) (leaf 3 true)) [3] = true := by decide
-- bd b25b2779bb03a2
example : resolves (fork (leaf 56 false) (leaf 3 true)) [56] = false := by decide
example : resolves (fork (leaf 56 false) (leaf 3 true)) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 15 true) [15] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
-- bd 65d620c553b244
example : resolves (fork (fork (leaf 2 false) (leaf 4 false)) (fork (leaf 33 false) (leaf 3 true))) [2] = false := by decide
example : resolves (fork (fork (leaf 2 false) (leaf 4 false)) (fork (leaf 33 false) (leaf 3 true))) [4] = false := by decide
example : resolves (fork (fork (leaf 2 false) (leaf 4 false)) (fork (leaf 33 false) (leaf 3 true))) [33] = false := by decide
example : resolves (fork (fork (leaf 2 false) (leaf 4 false)) (fork (leaf 33 false) (leaf 3 true))) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
-- bd 11e2318f509a19
example : resolves (fork (leaf 3 false) (leaf 6 true)) [3] = false := by decide
example : resolves (fork (leaf 3 false) (leaf 6 true)) [6] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
-- bd cae164cd00d5b8
example : resolves (fork (leaf 3 false) (leaf 10 true)) [3] = false := by decide
example : resolves (fork (leaf 3 false) (leaf 10 true)) [10] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
-- bd b98a819bf9775e
example : resolves (fork (fork (leaf 30 false) (leaf 34 false)) (fork (leaf 226 false) (leaf 3 true))) [30] = false := by decide
example : resolves (fork (fork (leaf 30 false) (leaf 34 false)) (fork (leaf 226 false) (leaf 3 true))) [34] = false := by decide
example : resolves (fork (fork (leaf 30 false) (leaf 34 false)) (fork (leaf 226 false) (leaf 3 true))) [226] = false := by decide
example : resolves (fork (fork (leaf 30 false) (leaf 34 false)) (fork (leaf 226 false) (leaf 3 true))) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
-- bd 0008155c8cd638
example : resolves (fork (leaf 30 false) (leaf 3 true)) [30] = false := by decide
example : resolves (fork (leaf 30 false) (leaf 3 true)) [3] = true := by decide
-- bd f124bc22a1da8e
example : resolves (fork (leaf 47 false) (fork (leaf 125 false) (leaf 3 true))) [47] = false := by decide
example : resolves (fork (leaf 47 false) (fork (leaf 125 false) (leaf 3 true))) [125] = false := by decide
example : resolves (fork (leaf 47 false) (fork (leaf 125 false) (leaf 3 true))) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
-- bd 9d35ae454b6f14
example : resolves (leaf 4 false) [4] = false := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
-- bd 12175f0e391539
example : resolves (fork (leaf 2 false) (leaf 3 true)) [2] = false := by decide
example : resolves (fork (leaf 2 false) (leaf 3 true)) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 69 true) [69] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
-- bd 5708ba8e10b593
example : resolves (fork (leaf 6 false) (leaf 3 true)) [6] = false := by decide
example : resolves (fork (leaf 6 false) (leaf 3 true)) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
-- bd 32586184accb4e
example : resolves (fork (leaf 19 false) (leaf 3 true)) [19] = false := by decide
example : resolves (fork (leaf 19 false) (leaf 3 true)) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 27 true) [27] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 20 true) [20] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 15 true) [15] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 182 true) [182] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 12 true) [12] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 22 true) [22] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 17 true) [17] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 20 true) [20] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 23 true) [23] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 123 true) [123] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 42 true) [42] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 18 true) [18] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 20 true) [20] = true := by decide
example : resolves (leaf 25 true) [25] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 16 true) [16] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 32 true) [32] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 32 true) [32] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 36 true) [36] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 24 true) [24] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 32 true) [32] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 17 true) [17] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 48 true) [48] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 37 true) [37] = true := by decide
example : resolves (leaf 162 true) [162] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 36 true) [36] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 18 true) [18] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 29 true) [29] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
-- bd 5850866f6a6389
example : resolves (fork (leaf 17 false) (leaf 4 true)) [17] = false := by decide
example : resolves (fork (leaf 17 false) (leaf 4 true)) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 16 true) [16] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 18 true) [18] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 17 true) [17] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
-- na 87ccc487fd1c1d
example : resolves (fork (leaf 8 false) (leaf 9 true)) [8] = false := by decide
example : resolves (fork (leaf 8 false) (leaf 9 true)) [9] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 20 true) [20] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
-- na 8f92739ea48d49
example : resolves (fork (leaf 2 false) (leaf 3 true)) [2] = false := by decide
example : resolves (fork (leaf 2 false) (leaf 3 true)) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 103 true) [103] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 18 true) [18] = true := by decide
-- na 65b1de01272230
example : resolves (fork (leaf 5 false) (fork (leaf 6 false) (leaf 2 true))) [5] = false := by decide
example : resolves (fork (leaf 5 false) (fork (leaf 6 false) (leaf 2 true))) [6] = false := by decide
example : resolves (fork (leaf 5 false) (fork (leaf 6 false) (leaf 2 true))) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 16 true) [16] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 12 true) [12] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 54 true) [54] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 78 true) [78] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
-- na b91b2a227d964b
example : resolves (fork (leaf 13 false) (leaf 8 true)) [13] = false := by decide
example : resolves (fork (leaf 13 false) (leaf 8 true)) [8] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
-- na d74a354a4a5158
example : resolves (leaf 2 false) [2] = false := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 19 true) [19] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 26 true) [26] = true := by decide
example : resolves (leaf 30 true) [30] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 26 true) [26] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 25 true) [25] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 23 true) [23] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 34 true) [34] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 27 true) [27] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 20 true) [20] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 20 true) [20] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
-- na ce79ebce23c2ea
example : resolves (fork (leaf 7 false) (leaf 2 true)) [7] = false := by decide
example : resolves (fork (leaf 7 false) (leaf 2 true)) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 16 true) [16] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 25 true) [25] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 15 true) [15] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 42 true) [42] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 18 true) [18] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
-- na 616bd85ed62474
example : resolves (fork (leaf 16 false) (leaf 181 true)) [16] = false := by decide
example : resolves (fork (leaf 16 false) (leaf 181 true)) [181] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 20 true) [20] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
-- na a2038af7a35ebc
example : resolves (fork (leaf 4 false) (leaf 206 true)) [4] = false := by decide
example : resolves (fork (leaf 4 false) (leaf 206 true)) [206] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 22 true) [22] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 38 true) [38] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 12 true) [12] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 48 true) [48] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
-- na 9852793b4357bd
example : resolves (leaf 5 false) [5] = false := by decide
example : resolves (leaf 13 true) [13] = true := by decide
-- na 9c43a199265434
example : resolves (leaf 4 false) [4] = false := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
-- na b7c683cd5ff733
example : resolves (leaf 4 false) [4] = false := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 12 true) [12] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 30 true) [30] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 23 true) [23] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 12 true) [12] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 15 true) [15] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
-- ug 188d285fd7a316
example : resolves (fork (fork (leaf 23 false) (leaf 118 false)) (fork (leaf 120 false) (leaf 3 true))) [23] = false := by decide
example : resolves (fork (fork (leaf 23 false) (leaf 118 false)) (fork (leaf 120 false) (leaf 3 true))) [118] = false := by decide
example : resolves (fork (fork (leaf 23 false) (leaf 118 false)) (fork (leaf 120 false) (leaf 3 true))) [120] = false := by decide
example : resolves (fork (fork (leaf 23 false) (leaf 118 false)) (fork (leaf 120 false) (leaf 3 true))) [3] = true := by decide
example : resolves (leaf 30 true) [30] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 18 true) [18] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 38 true) [38] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 28 true) [28] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 21 true) [21] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 34 true) [34] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 31 true) [31] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 74 true) [74] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 116 true) [116] = true := by decide
example : resolves (leaf 11 true) [11] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 18 true) [18] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 5 true) [5] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 16 true) [16] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 10 true) [10] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 16 true) [16] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 8 true) [8] = true := by decide
example : resolves (leaf 28 true) [28] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 15 true) [15] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 24 true) [24] = true := by decide
example : resolves (leaf 24 true) [24] = true := by decide
example : resolves (leaf 7 true) [7] = true := by decide
example : resolves (leaf 23 true) [23] = true := by decide
example : resolves (leaf 4 true) [4] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 22 true) [22] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 1 true) [1] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 9 true) [9] = true := by decide
example : resolves (leaf 2 true) [2] = true := by decide
example : resolves (leaf 19 true) [19] = true := by decide
example : resolves (leaf 24 true) [24] = true := by decide
example : resolves (leaf 3 true) [3] = true := by decide
example : resolves (leaf 28 true) [28] = true := by decide
example : resolves (leaf 28 true) [28] = true := by decide
example : resolves (leaf 6 true) [6] = true := by decide
example : resolves (leaf 13 true) [13] = true := by decide
example : resolves (leaf 39 true) [39] = true := by decide
example : resolves (leaf 40 true) [40] = true := by decide
example : resolves (leaf 14 true) [14] = true := by decide
example : resolves (leaf 40 true) [40] = true := by decide
