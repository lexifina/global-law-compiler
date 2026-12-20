import UseD
import Consumer
open RuleSpan RuleSpan.Lex CatalogD

def alignedList (ps : List Piece) := decide (findAll shelf (doc ps) = emitFacts 0 ps)

theorem guardOriginal (ps : List Piece) (p : alignedList ps = true) : aligned shelf ps := by
  unfold alignedList at p
  unfold aligned; rw [← of_decide_eq_true p]; exact (lex01 shelf (doc ps)).1

def lexical (k : String) (ps : List Piece) (cut gap : Nat) : IO Unit := do
  let s := doc ps
  let hits := findAll shelf s
  let painted := paint shelf s
  unless alignedList ps && clean shelf s && doc painted = s && hits = emitFacts 0 painted do
    throw <| IO.userError "coverage"
  let expected := (hits.map (Fact.hit s)).map encode
  unless expected = (emit origin ps).map encode && expected = (emit origin painted).map encode do
    throw <| IO.userError "projection"
  IO.println s!"D\t{k}\t{String.intercalate ";" expected}"
  let l := s.take cut
  let old := (s.drop cut).take 1
  let r := s.drop (cut+1)
  let residual := (l.drop (cut-gap))
  let proper := shelf.any fun e => decide (residual.length < e.key.length) && residual.isPrefixOf e.key
  let cross := (hits.filter fun h => h.atCp < cut && cut < h.stop).map fun h => h.stop-cut
  IO.println s!"S\t{k}\t{proper}\t{cross.foldl max 0}"
  for replacement in [[],['_','_'],old] do
    let fresh := l ++ replacement ++ r
    let patched := patch shelf l old replacement r hits
    unless patched = findAll shelf fresh do throw <| IO.userError "patch"
    let out := (patched.map (Fact.hit fresh)).map encode
    IO.println s!"P\t{k}\t{replacement.length}\t{String.intercalate ";" out}"
