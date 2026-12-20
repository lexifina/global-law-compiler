import MaskV
namespace RuleSpan

/- Compile first failures for a common base and every vote count through a cap.
   An entry weights cap+1 for a condition that never passes within that range. -/
def weight (f : Fraction) (b cap : Nat) :=
  let t := b * f.numerator + (if f.sense = .strict then 1 else 0)
  if t = 0 then 0 else
  if f.denominator = 0 then cap+1 else
    min (cap+1) ((t-1)/f.denominator+1)

def records (b cap k : Nat) : List Hit → List Hit
 | [] => []
 | h::hs =>
   let n := weight h.value b cap
   if k < n then h :: records b cap n hs else records b cap k hs

def frontier (xs : List Piece) (b cap : Nat) := records b cap 0 (emit origin xs)

def lookup (b cap v : Nat) (rs : List Hit) := rs.find? (fun h => decide (v < weight h.value b cap))

def sameReport (xs : List Piece) (b cap : Nat) (rs : List Hit) :=
  ∀ v, lookup b cap (min v cap) rs = rejected xs (min v cap) b

def startOf (b cap : Nat) (x : Hit) : List Hit → Nat
 | [] => 0
 | r::rs => if r = x then 0 else max (weight r.value b cap) (startOf b cap x rs)

def stopAt (b cap k : Nat) : List Hit → Nat
 | [] => k
 | r::rs => stopAt b cap (max k (weight r.value b cap)) rs

end RuleSpan
