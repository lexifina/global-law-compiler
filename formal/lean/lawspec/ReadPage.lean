import Main
import Packets
open Page
namespace Held

def months := ["January","February","March","April","May","June","July","August","September","October","November","December"]
def weekdays := ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]

-- Use structural operations whose reductions the kernel can check on the literals.
def split (c : Char) (s : String) := (s.toList.splitOn c).map String.ofList

def decimal (s : String) : Option Nat := do
  let cs := s.toList
  guard (!cs.isEmpty && cs.all Char.isDigit)
  return cs.foldl (fun n c => n * 10 + (c.toNat - '0'.toNat)) 0

def dayNum (s : String) : Option Nat := do
  let digits := String.ofList (s.toList.takeWhile Char.isDigit)
  guard (s == digits || ["th","st","nd","rd"].any (fun x => s == digits ++ x))
  decimal digits

def date (d m y : String) : Option (List Int) := do
  let some i := months.idxOf? m | none
  return [Int.ofNat (← decimal y), Int.ofNat (i+1), Int.ofNat (← dayNum d)]

def numeral (s : String) : Option Int := do
  let xs := s.toList
  let head := "## Section ".toList
  let t := if xs.head? == some '(' && xs.getLast? == some ')' then String.ofList xs.tail.dropLast
    else if head.isPrefixOf xs then String.ofList (xs.drop head.length) else s
  return Int.ofNat (← decimal t)

-- Preserve source order. Only extract the leftmost column of the selected pair.
def readStep (mode s : String) : Option (List Int) := do
  match mode, split ' ' s with
  | "week", [w,d,m,y] =>
    let some n := weekdays.idxOf? w | none
    return (← date d m y) ++ [Int.ofNat n]
  | "cal", [d,m,y] => date d m y
  | "band", pair::_ =>
    let [a,b] := split '-' pair | none
    return [Int.ofNat (← decimal a), Int.ofNat (← decimal b)]
  | "seq", _ => return [← numeral s]
  | _,_ => none

def step (mode : String) (s : Span) : Step (List Int) :=
  ⟨s, fun _ xs => match readStep mode s.literal with
    | none => .unfinished "token"
    | some ys => .answered (xs ++ ys)⟩

def anchor (s : String) : Option Span := do
  let [a,z,label,text] := split ':' s | none
  let l ← decimal a
  let h ← decimal z
  guard (!label.isEmpty && !text.isEmpty && l + text.utf8ByteSize == h)
  return ⟨label,l,h,text⟩

def assumptions (key sha : String) : Assumptions :=
  ⟨⟨key,"held",sha⟩, none, "numeric-fragment", "partial-unverified", .printed, "all-unchecked"⟩

def read (mode key sha : String) (raw : List String) : Option (List Int) := do
  let ss ← raw.mapM anchor
  guard (ss.Pairwise (fun s t => s.stop ≤ t.start))
  let a := assumptions key sha
  let p : Provision := ⟨a.edition,key,[],⟨"as-key",a.subject,"not-assessed"⟩,⟨ss⟩,[],[]⟩
  match literalRun p a (ss.map (step mode)) [] with
    | .answered xs => some xs
    | _ => none

def run (mode key sha : String) (raw : List String) : Option (List Int × Bool) := do
  let xs ← read mode key sha raw
  let b ← evaluate mode xs
  return (xs,b)

def dispatch (line : String) : Option String := do
  let id::mode::key::sha::raw := line.splitOn "\t" | none
  let status := match run mode key sha raw with
    | some (xs,b) => (String.intercalate "," (xs.map toString)) ++ (if b then "\t1" else "\t0")
    | none => "?\t!"
  return id ++ "\t" ++ mode ++ "\t" ++ status ++ "\t" ++ describe (assumptions key sha)

@[export packet_entry]
def entry (args : List String) : IO Unit := do
  unless args.isEmpty do throw (IO.userError "arguments")
  let stdin ← IO.getStdin
  let stdout ← IO.getStdout
  let mut n := 0
  repeat
    let line ← stdin.getLine
    if line.isEmpty then break
    let some row := dispatch (line.dropSuffix "\n").toString | throw (IO.userError "frame")
    stdout.putStrLn row
    n := n+1
  stdout.putStrLn s!"end {n}"
end Held
