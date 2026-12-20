import Main
import Packets

namespace Facts
inductive Mode where | seq | band | cal | week deriving BEq

def name : Mode → String
  | .seq => "seq" | .band => "band" | .cal => "cal" | .week => "week"

inductive Event where
  | date (pos y m d : Int)
  | labels (starts ns : List Int)
  | rows (rs : List (Int × Int))
  | day (start dow : Int)
  | other

def pairs : List (Int × Int) → List (List Int)
  | (a,b)::(c,d)::rest => [a,b,c,d] :: pairs ((c,d)::rest)
  | _ => []

-- Immediate previous date only; another event breaks the link.
def route (prev : Event) (e : Event) : Option (Mode × List (List Int)) := do
  match e with
  | .date _ y m d => return (.cal, [[y,m,d]])
  | .labels starts ns =>
    guard (starts.length == ns.length && starts.eraseDups.length == ns.length)
    guard (4 ≤ ns.length && ns.length ≤ 80)
    return (.seq, [ns])
  | .rows rs =>
    guard (4 ≤ rs.length && rs.length ≤ 120)
    return (.band, pairs rs)
  | .day start w =>
    let .date p y m d := prev | none
    guard (p == start)
    return (.week, [[y,m,d,w]])
  | .other => return (.seq, [])

def ask (mode : Mode) (events : List Event) : Option (List (List Int)) := do
  let mut prev := Event.other
  let mut packets := []
  for e in events do
    let (m,xs) ← route prev e
    if m == mode then packets := xs.reverse ++ packets
    prev := e
  return packets.reverse

def run (mode : Mode) (packets : List (List Int)) : Option (List Bool) :=
  packets.mapM (evaluate (name mode))

def relation : Mode → List Int → Bool → Prop
  | .seq => Numbering.packet | .band => Bounds.packet
  | .cal => Calendar.packet | .week => Week.packet

def ordered (r : List Int → Bool → Prop) : List (List Int) → List Bool → Prop
  | [], [] => True
  | p::ps, b::bs => r p b ∧ ordered r ps bs
  | _, _ => False
end Facts
