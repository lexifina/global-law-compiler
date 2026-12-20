import Front
/- Unbounded comparison of the acceptance test for two annotation streams.
   Diagnostic throughout, on positive common base b and votes v ≤ b. -/
namespace RuleSpan
namespace Compare

def floorCut : Fraction := ⟨0,1,.inclusive⟩
def ceilCut : Fraction := ⟨1,1,.strict⟩

def trim (f : Fraction) : Fraction :=
  if f.denominator = 0 then
    if f.numerator = 0 ∧ f.sense = .inclusive then floorCut else ceilCut
  else if f.numerator ≤ f.denominator then f else ceilCut

def tighter (f g : Fraction) : Bool :=
  let l := f.numerator*g.denominator
  let r := g.numerator*f.denominator
  decide (r < l ∨ (r = l ∧ f.sense = .strict ∧ g.sense = .inclusive))

def compile : List Piece → Fraction
  | [] => floorCut
  | p::ps =>
    let q := compile ps
    match p.mark with
    | none => q
    | some f => if tighter (trim f) q then trim f else q

structure Poll where
  votes : Nat
  base : Nat
  deriving DecidableEq, Repr

def valid (w : Poll) := 0 < w.base ∧ w.votes ≤ w.base

def pass (xs : List Piece) (w : Poll) := rejected xs w.votes w.base = none

def separates (xs ys : List Piece) (w : Poll) :=
  valid w ∧ pass xs w ∧ ¬ pass ys w

def challenge (f g : Fraction) : Option Poll :=
  if tighter g f then some (
    if f.sense = .inclusive then ⟨f.numerator, f.denominator⟩
    else if g.sense = .strict then ⟨g.numerator, g.denominator⟩
    else ⟨f.numerator + g.numerator, f.denominator + g.denominator⟩)
  else none

def loads (f g : Fraction) (b : Nat) : Nat := weight g b b - weight f b b

def sweep (f g : Fraction) (n : Nat) :=
  ((List.range (n+1)).filter (· > 0)).find? (fun b => decide (loads f g b > 0))

def smallest (f g : Fraction) : Option Poll := do
  let b ← sweep f g (f.denominator + g.denominator)
  return ⟨weight f b b, b⟩

def earlier (w z : Poll) := w.base < z.base ∨ (w.base = z.base ∧ w.votes < z.votes)

def count (xs ys : List Piece) (b : Nat) :=
  ((List.range (b+1)).filter fun v =>
   (rejected xs v b).isNone && (rejected ys v b).isSome).length

def period (f : Fraction) := f.denominator / Nat.gcd f.denominator f.numerator

def alter (s : Sense) (f : Fraction) := {f with sense := s}

def flipBoundary (xs : List Piece) (b : Nat) :=
  let f := compile xs
  ∃ v, v ≤ b ∧ (alter .strict f).applies v b ≠ (alter .inclusive f).applies v b

def limit (f g : Fraction) :=
  f.denominator * g.denominator
end Compare
end RuleSpan
namespace RuleSpan.Compare

def blocks (xs : List Piece) (p : Piece) :=
  ∀ w, valid w → (pass [p] w → pass xs w)

def retention (xs : List Piece) (cuts : List Nat) :=
  let f := compile xs
  !(tighter f floorCut) || (emit origin xs).any (fun h =>
    !(suspect cuts h) && !(tighter f (trim h.value)))

def neighbors (f g : Fraction) :=
  f.sense = .strict ∧ g.sense = .inclusive ∧
  f.numerator*g.denominator + 1 = g.numerator*f.denominator

def combine (f g : Fraction) (k m : Nat) : Poll :=
  ⟨k*f.numerator + m*g.numerator, k*f.denominator + m*g.denominator⟩

end RuleSpan.Compare
