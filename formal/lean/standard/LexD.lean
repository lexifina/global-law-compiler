import RuleSpan
namespace RuleSpan.Lex
/- Exact case, consecutive Unicode scalar values, no boundary convention or normalization.
   Overlapping phrase hits are retained. Identical fields are one fact. -/
structure Entry where
  key : List Char
  label : Fraction
  deriving DecidableEq, Repr
abbrev Book := List Entry
abbrev Text := List Char
structure Fact where
  atCp : Nat
  entry : Entry
  deriving DecidableEq, Repr

def Fact.stop (h : Fact) := h.atCp + h.entry.key.length

def Fact.real (h : Fact) (D : Book) (s : Text) := h.entry ∈ D ∧ h.entry.key ≠ [] ∧
  ∃ l r, l.length = h.atCp ∧ s = l ++ h.entry.key ++ r

def probe (D : Book) (s : Text) (i : Nat) : List Fact :=
  ((D.filter fun e => !e.key.isEmpty && e.key.isPrefixOf (s.drop i)).map (Fact.mk i))

def area (D : Book) (s : Text) (a n : Nat) := (List.range' a n).flatMap (probe D s)

def findAll (D : Book) (s : Text) := (area D s 0 s.length).eraseDups

def width (D : Book) : Nat := (D.map fun e => e.key.length).foldr max 0

def back (D : Book) (pos : Nat) := pos + 1 - width D

def move (a b : Nat) (h : Fact) : Fact := {h with atCp := b + (h.atCp - a)}

def patch (D : Book) (l old new r : Text) (cache : List Fact) :=
  let a := l.length + old.length
  let b := l.length + new.length
  let j := min l.length (back D l.length)
  (cache.filter (fun h => decide (h.atCp < j)) ++
   area D (l ++ new ++ r) j (b - j) ++
   (cache.filter (fun h => decide (a ≤ h.atCp))).map (move a b)).eraseDups

def Exact (cache : List Fact) (D : Book) (s : Text) := ∀ h, h ∈ cache ↔ h.real D s

def touches (h k : Fact) : Bool := decide (h ≠ k ∧ h.atCp < k.stop ∧ k.atCp < h.stop)

def clean (D : Book) (s : Text) :=
  let m := findAll D s
  !m.any fun h => m.any (touches h)

def compatible (u v : Text) := u.isPrefixOf v || v.isPrefixOf u

def clash (e f : Entry) (i : Nat) :=
  !f.key.isEmpty && (decide (i ≠ 0) || decide (e ≠ f)) && compatible (e.key.drop i) f.key

def safe (D : Book) := !D.any fun e => D.any fun f => (List.range e.key.length).any (clash e f)

def Fact.hit (s : Text) (h : Fact) : Hit :=
  let c := advance origin (String.ofList (s.take h.atCp))
  ⟨c,advance c (String.ofList h.entry.key),h.entry.label⟩

def emitFacts (c : Nat) : List Piece → List Fact
  | [] => []
  | p :: ps =>
    let tail := emitFacts (c+p.text.length) ps
    match p.mark with
    | some f => ⟨c,⟨p.text.toList,f⟩⟩ :: tail
    | none => tail

def aligned (D : Book) (ps : List Piece) := Exact (emitFacts 0 ps) D (printText ps).toList

def paint (D : Book) (s : Text) : List Piece :=
  go 0 0 s where
  go (i busy : Nat) : Text → List Piece
    | [] => []
    | x::xs =>
      if busy > 0 then go (i+1) (busy-1) xs else
      match (probe D s i).head? with
      | none => ⟨String.singleton x,none⟩ :: go (i+1) 0 xs
      | some h => ⟨String.ofList h.entry.key,some h.entry.label⟩ :: go (i+1) (h.entry.key.length-1) xs
end RuleSpan.Lex
