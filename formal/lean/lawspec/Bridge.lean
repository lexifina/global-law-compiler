import Facts
import Lean.Data.Json.Parser
open Lean Facts
namespace Bridge

def ints : Json → Option Int
  | .num ⟨n,0⟩ => some n
  | _ => none

def interval : Json → Option (Int × Int)
  | .arr #[_,_,a,b] => Prod.mk <$> ints a <*> ints b
  | _ => none

def decode : Json → Option Event
  | .arr #[.str "D",p,_,y,m,d,_] => Event.date <$> ints p <*> ints y <*> ints m <*> ints d
  | .arr #[.str "W",_,p,w] => Event.day <$> ints p <*> ints w
  | .arr #[.str "L",.arr starts,.arr nums,_] =>
    Event.labels <$> starts.toList.mapM ints <*> nums.toList.mapM ints
  | .arr #[.str "I",.arr rs] => Event.rows <$> rs.toList.mapM interval
  | .arr arr => do
    let some (Json.str tag) := arr[0]? | none
    guard (!["D","W","L","I"].contains tag)
    return .other
  | _ => none

def hex (n : Nat) (s : String) : Bool :=
  s.length == n && s.all (fun c : Char => c.isDigit || ('a' ≤ c && c ≤ 'f'))

def provision (line : String) : Option (String × List Event) := do
  let .ok (.arr #[.str fp,.str "local",.str "pl",_,_,_,_,_,_,_,.arr events]) := Json.parse line | none
  guard (hex 32 fp)
  return (fp, ← events.toList.mapM decode)

structure Sink where
  mode : Mode
  wire : IO.FS.Handle
  result : IO.FS.Handle
  label : String

def present (s : Sink) (fp : String) (es : List Event) : IO Unit := do
  let some qs := ask s.mode es | throw (IO.userError "bad event link or length")
  let some bits := run s.mode qs | throw (IO.userError "packet unfinished")
  let mut msg := fp
  for q in qs do msg := msg ++ " " ++ String.intercalate "," (q.map toString)
  s.wire.putStrLn msg
  let ans := if bits.isEmpty then "?no-question" else
    String.ofList (bits.map fun b => if b then '1' else '0')
  s.result.putStrLn s!"{fp} {ans} {s.label}"

@[export facts_entry]
def entry (_ : List String) : IO Unit := do
  let stdin ← IO.getStdin
  let mut sinks := #[]
  for m in [Mode.seq,.band,.cal,.week] do
    let a ← IO.FS.Handle.mk (name m ++ ".wire") .write
    let b ← IO.FS.Handle.mk (name m ++ ".result") .write
    sinks := sinks.push (Sink.mk m a b "")
  let mut n := 0
  let mut parts := 0
  repeat
    let line ← stdin.getLine
    if line.isEmpty then break
    if line.startsWith "@ " then
      let ed := (line.drop 2).trimAscii.toString
      unless hex 64 ed do throw (IO.userError "edition")
      parts := parts+1
      sinks ← sinks.mapM fun s => do
        s.wire.putStrLn ("@ " ++ ed)
        return {s with label := name s.mode ++ " " ++ describe (context ed)}
    else
      unless parts > 0 do throw (IO.userError "unbound record")
      let some (fp,es) := provision line | throw (IO.userError s!"record {n}")
      for s in sinks do present s fp es
      n := n+1
  if n == 0 then throw (IO.userError "empty stream")
  for s in sinks do
    s.result.putStrLn s!"end {name s.mode} {n}"
    s.wire.flush
    s.result.flush
  IO.println s!"parts {parts} rows {n}"
end Bridge
