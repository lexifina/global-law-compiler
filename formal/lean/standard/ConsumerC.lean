import Compare
namespace RuleSpan.Compare

def showPoll : Option Poll → String
 | none => "-"
 | some w => s!"{w.votes},{w.base}"

def flag (x : Prop) [Decidable x] := if x then "1" else "0"

/- Acceptance-difference directory. The run verifies local summaries against
   the original calls on actual streams, without interpreting those streams. -/
def indexC (key : String) (xs : List Piece) (peers : List (List Piece)) : IO Unit := do
  let f := compile xs
  let hs := emit origin xs
  let starts := hs.map (·.lo.byte)
  let ends := hs.reverse.map (·.hi.byte - 1)
  let bits := String.join (xs.map fun p => flag (tighter f (trim (p.mark.getD floorCut)) = false))
  let keep := String.join ([[],starts.take 1,ends.take 1,starts].map fun cuts =>
      flag (retention xs cuts = true))
  let mut flips := ""
  for b in [:17] do
    let flip := (List.range (b+1)).any fun v =>
      (alter .strict f).applies v b != (alter .inclusive f).applies v b
    unless flip == decide (period f ∣ b) do throw (IO.userError "period")
    flips := flips ++ flag flip
  IO.println s!"C\t{key}\t{bits}\t{keep}\t{flips}"
  for ys in peers do
    let g := compile ys
    let m := smallest f g
    let z := challenge f g
    let near := f.sense == .strict && g.sense == .inclusive &&
       f.numerator*g.denominator + 1 == g.numerator*f.denominator
    let mut levels := #[]
    for b in [1:17] do
      for v in [:b+1] do
        let left := (rejected xs v b).isNone
        let right := (rejected ys v b).isNone
        unless left == f.applies v b && right == g.applies v b do throw (IO.userError "compile")
        if near then
          let k := b*g.numerator - v*g.denominator
          let j := v*f.denominator - b*f.numerator
          unless (left && !right) == (decide (0 < k ∧ 0 < j) && combine f g k j == ⟨v,b⟩) do
            throw (IO.userError "recover")
      let q := count xs ys b
      let next := b + limit f g
      unless q = loads f g b && loads f g next = q + (g.numerator*f.denominator - f.numerator*g.denominator) do
        throw (IO.userError "loads")
      if near then
        unless (b != limit f g || q == 0) && (decide (b ≤ limit f g) || q != 0) do
          throw (IO.userError "endpoint")
      levels := levels.push (toString q)
    IO.println s!"D\t{key}\t{showPoll z}\t{showPoll m}\t{String.intercalate "," levels.toList}"
end RuleSpan.Compare
