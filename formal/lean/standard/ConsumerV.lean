import Consumer
import MaskV
namespace RuleSpan

def traceV (k : String) (xs : List Piece) : IO Unit := do
  let hs := emit origin xs
  let a := hs.map fun h => h.lo.byte
  let b := (hs.reverse.map fun h => h.hi.byte - 1) ++ [0,0,(printText xs).utf8ByteSize]
  let mut prev : List Nat := []
  for cuts in [[], a.take 1, b.take 1, a, b, a ++ b] do
    let ys := invalidate xs cuts
    let old := affected xs cuts
    let now := emit origin ys
    unless (printText ys = printText xs) && now = hs.filter (fun h => !suspect cuts h) do
      throw (IO.userError "materialization")
    let common := prev.filter fun i => (atByte xs i).any fun h => decide (h ∈ old)
    unless lost xs prev + lost xs cuts = lost xs (prev++cuts) + lost xs common do
      throw (IO.userError "union")
    unless (invalidate xs prev == ys) == ((affected xs prev).all (old.contains ·) &&
        old.all ((affected xs prev).contains ·)) do throw (IO.userError "equivalence")
    for h in hs do
      unless old.contains h != now.contains h do throw (IO.userError "loss")
      unless atByte ys h.lo.byte = (atByte xs h.lo.byte).filter (fun t => !(old.contains t)) do
        throw (IO.userError "address")
    unless lost xs cuts = old.eraseDups.length do throw (IO.userError "count")
    let enc := fun (ls : List Hit) => String.intercalate ":" (ls.map encode)
    IO.println s!"D\t{k}\t{lost xs cuts}\t{lost xs common}\t{enc old}\t{enc now}"
    prev := cuts
  for base in [1:9] do
    for v in [:base+1] do
      let d := dropPositive xs v base
      let out := invalidate xs d
      let required := xs.map fun p => if p.text = "" then p else
        {p with mark := p.mark.filter fun f => f.applies v base}
      unless out = required do throw (IO.userError "result")
      let pass := (rejected out v base).isNone
      unless pass == (xs.all fun p => p.text != "" || p.mark.all fun f => f.applies v base) do
        throw (IO.userError "feasibility")
      for budget in [:hs.length+1] do
        let cs := d.take budget
        let fail := rejected (invalidate xs cs) v base
        unless fail.isNone == (pass && decide (d.length ≤ budget)) &&
            fail.isNone == (hs.all fun h => h.value.applies v base || (affected xs cs).contains h) do
          throw (IO.userError "budget")
        IO.println s!"Q\t{k}\t{v},{base},{budget}\t{d.length}\t{reportHit fail}"
end RuleSpan
