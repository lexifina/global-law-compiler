import Front
import Consumer
namespace RuleSpan
/- Build a compact directory of failure intervals. Compare materialized results
   (including after patches and cap changes) with a full pass on raw marks. -/
def traceF (k : String) (xs : List Piece) : IO Unit := do
  let hs := emit origin xs
  let a := hs.map fun h => h.lo.byte
  let z := hs.reverse.map fun h => h.hi.byte-1
  let enc := fun (ls : List Hit) => String.intercalate ":" (ls.map encode)
  for b in [0,1,2,4,7,11,12,13] do
    for cap in [b/2,b] do
      let fr := frontier xs b cap
      let mut rows := #[]
      for u in [:cap+1] do
        let r := rejected xs u b
        unless lookup b cap u fr = r && r.isNone == decide (stopAt b cap 0 fr ≤ u) do
          throw (IO.userError "boundary")
        unless frontier xs b u = fr.filter (fun h => decide (startOf b cap h fr ≤ u)) do
          throw (IO.userError "prefix")
        let atU := fr.filter fun h => decide (startOf b cap h fr ≤ u ∧ u < weight h.value b cap)
        unless atU = r.toList do throw (IO.userError "interval")
        rows := rows.push r
      let compressed := (rows.toList.filterMap id).eraseDups
      unless compressed = fr && decide (fr.length ≤ cap+1) do throw (IO.userError "size")
      let mut buf := #[]
      let mut lo := 0
      let mut byte := 0
      let mut cp := 0
      for h in fr do
        let hi := weight h.value b cap
        unless lo < hi && byte ≤ h.lo.byte && cp ≤ h.lo.cp do throw (IO.userError "order")
        buf := buf.push s!"{encode h},{lo},{hi}"
        lo := hi
        byte := h.hi.byte
        cp := h.hi.cp
      IO.println s!"I\t{k}\t{b},{cap}\t{lo}\t{String.intercalate ":" buf.toList}"
      for cuts in [a.take 1,z.take 1,a] do
        let ys := invalidate xs cuts
        let next := frontier ys b cap
        let survived := fr.filter fun h => !(suspect cuts h)
        let same := (List.range (cap+1)).all fun v => rejected xs v b == rejected ys v b
        unless survived = next.filter (fun h => fr.contains h) &&
            same == fr.all (fun h => !(affected xs cuts).contains h) do
          throw (IO.userError "patch")
        IO.println s!"P\t{k}\t{b},{cap}\t{same}\t{enc next}"
end RuleSpan
