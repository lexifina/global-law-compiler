import substance.Transitions
open Transition

-- Data-only reader for the two observed ground fixture shapes. Never elaborate
-- arbitrary lines. A different shape or token fails the input contract.
private def tree : String → Option Node
 | "(.guard true .empty)" => some (.guard true .empty)
 | "(.guard false .empty)" => some (.guard false .empty)
 | "(.guard true (.more (.guard true .empty) .empty))" =>
    some (.guard true (.more (.guard true .empty) .empty))
 | "(.guard true (.more (.guard false .empty) .empty))" =>
    some (.guard true (.more (.guard false .empty) .empty))
 | "(.guard false (.more (.guard true .empty) .empty))" =>
    some (.guard false (.more (.guard true .empty) .empty))
 | "(.guard false (.more (.guard false .empty) .empty))" =>
    some (.guard false (.more (.guard false .empty) .empty))
 | _ => none

private def spell : Ins → String
 | .openList => ".openList"
 | .merge => ".merge"
 | .closeRule b => ".closeRule " ++ toString b

private def readOp : String → Option Ins
 | ".openList" => some .openList
 | ".merge" => some .merge
 | ".closeRule true" => some (.closeRule true)
 | ".closeRule false" => some (.closeRule false)
 | _ => none

private def judge (statement : String) : Option String := do
  let ["",body] := statement.splitOn ": code " | none
  let [literal,tail] := body.splitOn " [] = [" | none
  let [ops,right] := tail.splitOn "] ∧ applyRule " | none
  let [again,want] := right.splitOn " = " | none
  guard (literal == again && (want == "true" || want == "false"))
  let n ← tree literal
  let program ← (ops.splitOn ",").mapM readOp
  let computed := code n []
  let exact := String.intercalate "," (computed.map spell) == ops
  let treeOK := toString (applyRule n) == want
  let runOK := execute program [] == some [want == "true"]
  let compilerOK := execute computed [] == some [applyRule n]
  return s!"{exact} {treeOK} {runOK} {compilerOK}"

def main : IO Unit := do
  let input ← IO.getStdin
  repeat
    let line ← input.getLine
    if line.isEmpty then break
    let [key,raw] := line.trimAsciiEnd.toString.splitOn "\t"
      | throw (IO.userError "missing row key or statement")
    IO.println (key ++ " " ++ (judge raw).getD "reject")
