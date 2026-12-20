import RuleSpan
namespace RuleSpan

def S01 (xs : List Piece) := ∀ (ys : List Piece) (c : Cursor),
  emit c (xs ++ ys) = emit c xs ++ emit (advance c (printText xs)) ys

def S02 (xs : List Piece) := ∀ (c : Cursor) (h : Hit),
  h ∈ emit c xs ↔ ∃ (p q : List Piece) (s : String),
    xs = p ++ ⟨s,some h.value⟩ :: q ∧ h.lo = advance c (printText p) ∧
    h.hi = advance h.lo s

def S03 (xs : List Piece) := ∀ h ∈ emit origin xs, ∃ (p q : List Piece) (s : String),
  xs = p ++ ⟨s,some h.value⟩ :: q ∧
  h.chars (printText xs) = s ∧ h.bytes (printText xs) = s.toUTF8

def S04 (xs : List Piece) := ∀ (c : Cursor),
  (emit c xs).Pairwise (fun a b => a.hi.cp ≤ b.lo.cp ∧ a.hi.byte ≤ b.lo.byte)

def S05 (xs : List Piece) := ∀ (c k : Cursor),
  emit (c.shift k) xs = (emit c xs).map (Hit.shift k)

def S06 (xs : List Piece) := ∀ (c : Cursor),
  ((emit c xs).filter Hit.positive).map Hit.value =
    (xs.filter fun p => p.text != "").filterMap Piece.mark

def S07 (xs : List Piece) := ∀ (i : Nat) (h : Hit),
  atByte xs i = some h ↔ h ∈ emit origin xs ∧ h.lo.byte ≤ i ∧ i < h.hi.byte

def S08 (xs : List Piece) := ∀ (i : Nat), atByte xs i = none ↔
  (printText xs).utf8ByteSize ≤ i ∨ ∃ (p q : List Piece) (s : String),
  xs = p ++ ⟨s,none⟩ :: q ∧ (printText p).utf8ByteSize ≤ i ∧
    i < (printText p).utf8ByteSize + s.utf8ByteSize

def S09 (xs : List Piece) := ∀ (v b : Nat), rejected xs v b = none ↔
  ∀ p ∈ xs, ∀ f : Fraction, p.mark = some f → f.applies v b = true

def S10 (xs : List Piece) := ∀ (v b : Nat) (h : Hit), rejected xs v b = some h ↔
  ∃ (p q : List Piece) (s : String), xs = p ++ ⟨s,some h.value⟩ :: q ∧
    h.lo = advance origin (printText p) ∧ h.hi = advance h.lo s ∧
    h.value.applies v b = false ∧
    ∀ t ∈ p, ∀ f : Fraction, t.mark = some f → f.applies v b = true

end RuleSpan
