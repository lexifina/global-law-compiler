import Memo
open Support
namespace Controls
/- a and b form a strict two-cycle, neither has independent support. -/
def loopRow (i : Fin 2) : Holding 2 := ⟨0,fun j => if i = j then 0 else 1,0⟩
def self := Threshold.system fun i => (loopRow i).row
example : self.fringe 1 = true := by decide
example : self.validate true (fun _ => true) (fun _ => 0) = false := by decide
example : self.validate false (fun _ => true) (fun _ => 0) = true := by decide
example : self.hi 1 = true := by decide
example : self.lo 1 = false := by decide
/- Independent first step, strict second step. -/
def chainRow (i : Fin 2) : Holding 2 := ⟨if i = 0 then 1 else 0, fun j => if j.val+1 = i.val then 1 else 0,0⟩
def c := Threshold.system fun i => (chainRow i).row
example : c.seq true 2 1 = true := by decide
example : c.validate true (fun _ => true) (fun i => i.val) = true := by decide
example : c.fringe 1 = false := by decide
example : (Holding.row (n:=0) ⟨1,fun _ => 0,1⟩).apply (fun _ => false) = false := by decide
example : c.validate true (fun _ => false) (fun _ => 0) = false := by decide
end Controls
