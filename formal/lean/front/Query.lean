import Consumer
import Refresh
namespace RuleSpan

def traceRefresh (k : String) (xs : List Piece) : IO Unit := do
  let marks := emit origin xs
  let starts := marks.map fun h => h.lo.byte
  let ends := marks.map fun h => h.hi.byte
  let inside := ends.map (· - 1)
  let width := (advance origin (printText xs)).byte
  for (b,c) in [(0,0),(0,3),(1,5),(2,2),(7,4),(7,7),(12,13),(17,8)] do
    let dir := frontier xs b c
    for cuts in [[], [width], starts, starts.take 1, inside.reverse.take 1,
                 inside.take 1 ++ inside.take 1, ends.take 1, starts.drop 2] do
      let ys := invalidate xs cuts
      for v in [:c+3] do
        let old := lookup b c (min v c) dir
        let dirty := needsRefresh dir cuts b c v
        let cached := if dirty then rejected ys (min v c) b else old
        unless cached == rejected ys (min v c) b && dirty == (old != cached) do
          throw (IO.userError "changed report")
        -- Deliberately truncate the directory and also try using global change.
        let short := needsRefresh (dir.take 2) cuts b c v
        let globalChange := dir.any (suspect cuts)
        IO.println s!"{k}\t{b},{c},{v}\t{reportHit old}\t{reportHit cached}\t{dirty},{short},{globalChange}"
end RuleSpan
