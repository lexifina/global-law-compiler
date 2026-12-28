/-
  VClaim: what a checker of two readings must promise. Frozen (sha256 in frozen/FROZEN.txt) before
  the checker VCheck.lean was written; the proof may change, this file may not (a changed promise
  is a new version, VClaim2).
-/
import VLang
namespace Versions

/-- The two readings give the same answer on every valid input. -/
def Agree (s : Schema) (c₁ c₂ : Cond) : Prop :=
  ∀ v, Valid s v → eval v c₁ = eval v c₂

/-- `w` is a valid input on which the two readings give different answers. -/
def Separates (s : Schema) (c₁ c₂ : Cond) (w : Input) : Prop :=
  Valid s w ∧ eval w c₁ ≠ eval w c₂

/-- Lexicographic order on inputs: fact 0 first, then fact 1, ... -/
def LexLe : Input → Input → Prop
  | [], _ => True
  | _ :: _, [] => False
  | a :: v, b :: w => a < b ∨ (a = b ∧ LexLe v w)

/-- The frozen promise. For every schema and every two conditions:
    (1) the checker answers `none` exactly when the readings agree on every valid input
        (agreement is reported only when true: sound; every disagreement is reported: complete);
    (2) any input it returns is valid and really separates the readings, and it is the smallest
        such input (lexicographically: no separating input comes before it). -/
def Correct (chk : Schema → Cond → Cond → Option Input) : Prop :=
  ∀ s c₁ c₂,
    (chk s c₁ c₂ = none ↔ Agree s c₁ c₂) ∧
    (∀ w, chk s c₁ c₂ = some w →
        Separates s c₁ c₂ w ∧ ∀ v, Separates s c₁ c₂ v → LexLe w v)

end Versions
