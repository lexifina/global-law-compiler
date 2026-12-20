import InverseProof
open Transition Transition.Image

private def ins : Char → IO Ins
  | 'O' => pure .openList
  | 'M' => pure .merge
  | '+' => pure (.closeRule true)
  | '-' => pure (.closeRule false)
  | c => throw (IO.userError s!"bad op {c}")

private def sign (b : Bool) := if b then "+" else "-"
mutual
  private def label : Node → String
    | .guard g f => sign g ++ "(" ++ labels f ++ ")"
  private def labels : Forest → String
    | .empty => ""
    | .more n ns => label n ++ labels ns
end

private def vm : Option (List Bool) → String
  | none => "!"
  | some bs => "=" ++ String.join (bs.map sign)

private def result : Option (Node × Bool) → String
  | none => "?"
  | some (n,b) => sign b ++ label n

def main : IO Unit := do
  let stdin ← IO.getStdin
  repeat
    let line ← stdin.getLine
    if line.isEmpty then break
    let key := line.trimAsciiEnd.toString
    let p ← key.toList.mapM ins
    IO.println (key ++ ":" ++ vm (execute p []) ++ ":" ++ result (recover p))
