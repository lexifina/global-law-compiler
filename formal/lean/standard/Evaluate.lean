import Upper
open Calibrate Council

def main : IO Unit := do
  let ok := checked
  IO.println s!"six-place candidate: {ok}"
  unless ok do throw (IO.userError "rejected candidate")
