import Bridge

/- Only produces terms to be checked. Input bits may be arbitrary. -/
namespace Packed

-- 2^k bits, little-endian, move each group of 2^(k-1) to a block of lanes.
-- After doubling the separation, merge both halves with a repeating mask.
def spreadStep (n halfGroup x : Nat) :=
  let period := 32*halfGroup
  let pattern := (((1 <<< (32*n))-1) / ((1 <<< period)-1)) * ((1 <<< halfGroup)-1)
  (x ||| (x <<< (31*halfGroup))) &&& pattern

def unpackAux (n : Nat) : Nat → Nat → Nat
  | 0, x => x
  | k+1, x => unpackAux n k (spreadStep n (2^k) x)

def unpack (k x : Nat) := unpackAux (2^k) k x

def fill (v t : Column) (s : Nat) (ps : List Nat) : Planes :=
  let k := ps.length+1
  let n := 2^k
  let u := ((1 <<< (32*n))-1) / (B-1)
  let side := unpack k s
  let rows := ps.map (unpack k)
  let a := columnPack u side rows v
  let b := columnPack u side rows t
  ⟨u, side, rows, a - prev n a - u, b - prev n b⟩
end Packed
