import RuleSpan
namespace RuleSpan.Editor
abbrev Tape := List Char
structure Point where
  row : Nat
  col : Nat
  deriving DecidableEq, Repr

def zero : Point := ⟨0,0⟩
def before (p q : Point) := p.row < q.row ∨ p.row = q.row ∧ p.col < q.col

def units (x : Char) : Nat := if x.toNat < 65536 then 1 else 2

def step (p : Point) (x : Char) : Point :=
  if x = '\n' then ⟨p.row+1,0⟩ else ⟨p.row,p.col + units x⟩

def endAt (p : Point) (s : Tape) := s.foldl step p

def along (s : Tape) := endAt zero s

def shift (p q : Point) : Point := ⟨p.row+q.row, if q.row = 0 then p.col+q.col else q.col⟩

def index (p : Point) : Tape → List Point
  | [] => [p]
  | c::cs => p :: index (step p c) cs

def splitAt? (s : Tape) (p : Point) : Option (Tape × Tape) :=
  let i := (index zero s).idxOf p
  if i ≤ s.length then some (s.take i,s.drop i) else none

def select (s : Tape) (p q : Point) : Option Tape := do
  let (_,r) ← splitAt? s p
  let (l,_) ← splitAt? s q
  if s.length ≤ l.length + r.length then some (l.drop (s.length-r.length)) else none

def doc (ps : List Piece) := (printText ps).toList

def locate (s : Tape) (k : Cursor) := along (s.take k.cp)

def cursor (s : Tape) := advance origin (String.ofList s)

def owner (xs : List Piece) (p : Point) := do
  let (l,r) ← splitAt? (doc xs) p
  if r.isEmpty then none else atByte xs (cursor l).byte
end RuleSpan.Editor
