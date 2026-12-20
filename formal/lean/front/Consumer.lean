import RuleSpan
namespace RuleSpan

def encode (h : Hit) : String :=
  s!"{h.lo.cp},{h.lo.byte},{h.hi.cp},{h.hi.byte},{h.value.numerator},{h.value.denominator},{decide (h.value.sense = .strict)}"

def reportHit (h : Option Hit) := (h.map encode).getD "-"

def diagnostic (key : String) (xs : List Piece) : IO Unit := do
  let s := printText xs
  let hs := emit origin xs
  let k := advance origin s
  let cs := emit k xs
  let recombined := emit origin (xs ++ xs)
  unless recombined = hs ++ cs && cs = hs.map (Hit.shift k) do throw (IO.userError "chunk")
  unless ((emit k xs).filter Hit.positive).map Hit.value =
      (xs.filter fun p => p.text != "").filterMap Piece.mark do throw (IO.userError "values")
  let mut endPos := origin
  for h in hs do
    unless endPos.cp ≤ h.lo.cp && endPos.byte ≤ h.lo.byte do throw (IO.userError "order")
    unless (h.chars s).toUTF8 = h.bytes s do throw (IO.userError "slice")
    endPos := h.hi
    IO.println s!"H\t{key}\t{encode h}\t{h.chars s}"
  -- Retain a boundary map for every byte including interiors and EOF.
  let mut prev := none
  for i in [:s.utf8ByteSize+1] do
    let h := atByte xs i
    if h != prev || i == 0 then
      IO.println s!"B\t{key}\t{i}\t{reportHit h}"
    prev := h
  -- Shared input sweep on annotations; actual meeting populations not inferred.
  for b in [1:9] do
    for v in [:b+1] do
      IO.println s!"R\t{key}\t{v},{b}\t{reportHit (rejected xs v b)}"
end RuleSpan
