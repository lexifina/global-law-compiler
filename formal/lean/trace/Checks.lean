import InverseProof
open Transition Transition.Image
namespace Test

-- Same Boolean, same number of instructions, different ordered branches.
private def fork (a b : Bool) := Node.guard true
    (.more (.guard a .empty) (.more (.guard b .empty) .empty))
example : execute (code (fork true false) []) [] =
          execute (code (fork false true) []) [] ∧
          recover (code (fork true false) []) ≠
          recover (code (fork false true) []) := by
  constructor
  · rfl
  · have l := (recover_iff _ (fork true false) _).mpr ⟨rfl,rfl⟩
    have r := (recover_iff _ (fork false true) _).mpr ⟨rfl,rfl⟩
    rw [l,r]; intro h; cases h

-- VM singleton is insufficient: bare list, double closure, mistyped merge.
example : execute [.openList] [] = some [false] ∧ recover [.openList] = none := by
  exact ⟨rfl,rfl⟩
example : execute [.openList,.closeRule true,.closeRule true] [] = some [false] ∧
    recover [.openList,.closeRule true,.closeRule true] = none := by exact ⟨rfl,rfl⟩
example : execute [.openList,.openList,.merge,.closeRule true] [] = some [true] ∧
    recover [.openList,.openList,.merge,.closeRule true] = none := by exact ⟨rfl,rfl⟩
end Test
