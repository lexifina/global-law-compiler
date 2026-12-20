import substance.Transitions
open Transition

-- Plain negative controls for the held bytecode interpreter. No proof declarations.
private def renderOp : Ins → Char
 | .openList => 'O'
 | .merge => 'M'
 | .closeRule true => '+'
 | .closeRule false => '-'

private def result (xs : List Ins) : String :=
 match execute xs [] with
 | none => "underflow"
 | some [v] => toString v
 | some _ => "non-singleton"

def main : IO Unit := do
  let t : Node := .guard true .empty
  let f : Node := .guard false .empty
  for n in [t, .guard true (.more t .empty), .guard true (.more f .empty)] do
    let p := code n []
    let ident := String.ofList (p.map renderOp)
    for k in [:p.length] do
      let erased := p.eraseIdx k
      IO.println s!"{ident} erase {k} {result erased}"
      match p[k]? with
      | some (.closeRule g) =>
        IO.println s!"{ident} invert {k} {result (p.set k (.closeRule (!g)))}"
      | _ => pure ()
    IO.println s!"{ident} prefix merge {result (.merge :: p)}"
    IO.println s!"{ident} suffix open {result (p ++ [.openList])}"
