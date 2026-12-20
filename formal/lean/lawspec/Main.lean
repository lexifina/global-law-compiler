import Numbering
import Bounds
import Calendar
import Week
import Page
open Page

def context (id : String) : Assumptions :=
  ⟨⟨"formal-bulk-v2", "snapshot", id⟩, none, "extracted-facts", "copy-unverified", .printed, "all-unchecked"⟩

def describe (a : Assumptions) : String :=
  let date := match a.day with
    | none => "unknown"
    | some d => s!"{d.year}-{d.month}-{d.day}"
  let r := match a.reading with
    | .printed => "printed"
    | .proposed name _ => "proposal:" ++ name
  s!"edition={a.edition.work}/{a.edition.version}/{a.edition.digest} day={date} subject={a.subject} completeness={a.completeness} reading={r} savings={a.uncheckedSavings}"

def evaluate (mode : String) (fields : List Int) : Option Bool := do
  match mode, fields with
  | "seq", _::_::_ => return Numbering.flag fields
  | "band", [a,b,c,d] =>
    guard (a < b && c < d && a < c)
    return Bounds.flag (a,b,c,d)
  | "cal", [y,m,d] =>
    guard (y ≥ 0 && m ≥ 0 && d ≥ 0)
    return Calendar.flag (y.toNat,m.toNat,d.toNat)
  | "week", [y,m,d,w] =>
    guard (y ≥ 1 && m ≥ 1 && d ≥ 1 && w ≥ 0)
    guard (!Calendar.flag (y.toNat,m.toNat,d.toNat))
    if h : w.toNat < 7 then return Week.flag (y.toNat,m.toNat,d.toNat,⟨w.toNat,h⟩)
    else none
  | _, _ => none

def answers (mode : String) (qs : List String) : Result String := Id.run do
  if qs.isEmpty then return .missing "no-question"
  let mut bits := ""
  for q in qs do
    let some b := (q.splitOn ",").mapM String.toInt? >>= evaluate mode
      | return .unfinished "packet"
    bits := bits.push (if b then '1' else '0')
  return .answered bits

def main (args : List String) : IO Unit := do
  let [mode] := args | throw (IO.userError "one mode required")
  unless ["seq","band","cal","week"].contains mode do throw (IO.userError "unknown mode")
  let stdin ← IO.getStdin
  let stdout ← IO.getStdout
  let mut label := ""
  let mut total := 0
  repeat
    let line ← stdin.getLine
    if line.isEmpty then break
    match line.trimAscii.toString.splitOn " " with
    | ["@",id] => label := mode ++ " " ++ describe (context id)
    | key :: qs =>
      if label.isEmpty || key.isEmpty then throw (IO.userError "unbound row")
      let res := match answers mode qs with
        | .answered bits => bits
        | .missing why => "?" ++ why
        | .unfinished why => "!" ++ why
      stdout.putStrLn s!"{key} {res} {label}"
      total := total+1
    | _ => throw (IO.userError "row")
  stdout.putStrLn s!"end {mode} {total}"
