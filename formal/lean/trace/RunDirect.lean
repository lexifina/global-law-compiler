import substance.Transitions
open Transition

-- Plain data probe only: exercise the imported compiler, interpreter and tree
-- evaluator. Use '+' and '-' for the two possible closeRule instructions.
private def render : Ins → Char
 | .openList => 'O'
 | .merge => 'M'
 | .closeRule true => '+'
 | .closeRule false => '-'

private def probe (n : Node) : IO Unit := do
  let p := code n []
  let trace := String.ofList (p.map render)
  match execute p [] with
  | some [v] => IO.println s!"{trace} {applyRule n} {v}"
  | _ => throw (IO.userError "unexpected stack")

def main : IO Unit := do
  for g in [false,true] do
    probe (.guard g .empty)
    for h in [false,true] do
      probe (.guard g (.more (.guard h .empty) .empty))
  probe (.guard true (.more (.guard true .empty) (.more (.guard true .empty) .empty)))
