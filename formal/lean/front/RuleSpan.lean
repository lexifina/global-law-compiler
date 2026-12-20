import Std

/- Private. Input is a typed sequence of adjacent source pieces. A scanner labels only
   the disjoint threshold tokens. Raw pieces preserve exact whitespace. No correctness
   assumption on a scanner is smuggled into the token semantics. -/
namespace RuleSpan

inductive Sense where
  | strict
  | inclusive
  deriving DecidableEq, Repr

structure Fraction where
  numerator : Nat
  denominator : Nat
  sense : Sense
  deriving DecidableEq, Repr

def Fraction.applies (f : Fraction) (votes base : Nat) : Bool :=
  match f.sense with
  | .strict => decide (votes * f.denominator > base * f.numerator)
  | .inclusive => decide (votes * f.denominator ≥ base * f.numerator)

structure Piece where
  text : String
  mark : Option Fraction
  deriving DecidableEq, Repr

structure Cursor where
  cp : Nat
  byte : Nat
  deriving DecidableEq, Repr

def advance (c : Cursor) (s : String) : Cursor :=
  ⟨c.cp + s.length, c.byte + s.utf8ByteSize⟩

structure Hit where
  lo : Cursor
  hi : Cursor
  value : Fraction
  deriving DecidableEq, Repr

def emit (c : Cursor) : List Piece → List Hit
  | [] => []
  | p::ps =>
    let d := advance c p.text
    match p.mark with
    | none => emit d ps
    | some f => ⟨c,d,f⟩ :: emit d ps

def printText (ps : List Piece) := String.join (ps.map Piece.text)

def origin : Cursor := ⟨0,0⟩

def Cursor.shift (c k : Cursor) : Cursor := ⟨k.cp+c.cp,k.byte+c.byte⟩

def Hit.shift (k : Cursor) (h : Hit) : Hit :=
  ⟨h.lo.shift k,h.hi.shift k,h.value⟩

def Hit.bytes (s : String) (h : Hit) : ByteArray :=
  s.toUTF8.extract h.lo.byte h.hi.byte

def Hit.chars (s : String) (h : Hit) : String :=
  String.ofList ((s.toList.drop h.lo.cp).take (h.hi.cp - h.lo.cp))

def Hit.positive (h : Hit) : Bool := decide (h.lo.byte < h.hi.byte)

def Hit.contains (i : Nat) (h : Hit) : Bool :=
  decide (h.lo.byte ≤ i ∧ i < h.hi.byte)

def atByte (ps : List Piece) (i : Nat) : Option Hit :=
  (emit origin ps).find? (Hit.contains i)

def rejected (ps : List Piece) (v b : Nat) : Option Hit :=
  (emit origin ps).find? (fun h => !(h.value.applies v b))

end RuleSpan
