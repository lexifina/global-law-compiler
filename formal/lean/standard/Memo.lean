import Weight
namespace Support.Positive
variable {n : Nat} (r : Positive n) (b : Bool)
private abbrev Packed (s : Nat) := {arr : Array Bool // arr.size = s}
private def pack (x : Mask n) : Packed n := ⟨Array.ofFn x,Array.size_ofFn⟩
private def unpack (p : Packed n) : Mask n := fun i => p.val[i.val]'(by rw [p.property]; exact i.isLt)
private theorem ext (x : Mask n) : unpack (pack x) = x := by funext i; simp [pack, unpack]

private def store : Nat → Packed n
  | 0 => pack fun _ => !b
  | k+1 => pack (r.op (unpack (store k)))

private theorem exactEval (k : Nat) : unpack (r.store b k) = r.seq b k := by
  induction k with
  | zero => exact ext _
  | succ k ih => simp only [seq,store,ext,ih]

def endpoints := (unpack (r.store true n), unpack (r.store false n))

theorem exactCalc : r.endpoints = (r.lo,r.hi) := by simp [endpoints,lo,hi,exactEval]
end Support.Positive
#print axioms Support.Positive.exactCalc
