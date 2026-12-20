import OwnerE
import GapE
import Consumer
namespace RuleSpan.Editor

def atPt (p : Point) : String := s!"{p.row},{p.col}"

def atCur (s : Tape) : String := s!"{(cursor s).cp},{(cursor s).byte}"

def code (s : Option Tape) :=
  (s.map fun cs => ":" ++ String.intercalate "," (cs.map fun c => toString c.toNat)).getD "-"

-- Accept ranges in editorial coordinates; require two valid boundaries, a marked first
-- scalar, and both exact endpoints before offering the UTF-8 source range for export.
def exportRange (xs : List Piece) (p q : Point) : Option Hit := do
  let h ← owner xs p
  let s := doc xs
  if p = locate s h.lo ∧ q = locate s h.hi then some h else none

def inspect (key : String) (xs : List Piece) (points : List Point) (ranges : List (Point × Point)) : IO Unit := do
  let s := doc xs
  let t := "!𐀀\n@".toList
  let table := (index zero s).take s.length ++ (index zero t).map (shift (along s))
  unless table = index zero (s ++ t) do throw (IO.userError "join")
  IO.println s!"J\t{key}\t{String.intercalate ";" (table.map atPt)}"
  for p in points do
    let pair := splitAt? s p
    if let some (a,b) := pair then
      unless a ++ b = s && along a = p do throw (IO.userError "inverse")
    let a := (pair.map (fun u => atCur u.1 ++ ";" ++ atCur u.2)).getD "-"
    IO.println s!"I\t{key}\t{atPt p}\t{a}\t{reportHit (owner xs p)}"
  for (p,q) in ranges do
    IO.println s!"S\t{key}\t{atPt p}\t{atPt q}\t{code (select s p q)}\t{reportHit (exportRange xs p q)}"
  for h in emit origin xs do
    let p := locate s h.lo
    let q := locate s h.hi
    unless (splitAt? s p).map (fun u => cursor u.1) = some h.lo &&
        (splitAt? s q).map (fun u => cursor u.1) = some h.hi &&
        select s p q = some (h.chars (printText xs)).toList do
      throw (IO.userError "endpoint roundtrip")
    IO.println s!"H\t{key}\t{encode h}\t{atPt p}\t{atPt q}\t{code (select s p q)}"
end RuleSpan.Editor
