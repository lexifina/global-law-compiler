import LexD
namespace RuleSpan.Lex

def D01 (D : Book) (s : Text) := Exact (findAll D s) D s ∧ (findAll D s).Nodup

def D02 (D : Book) (l : Text) := ∀ old new r cache,
  Exact cache D (l ++ old ++ r) → Exact (patch D l old new r cache) D (l ++ new ++ r)

def D03 (D : Book) (s : Text) := ∀ e, e ∈ D → e.key ≠ [] → ∀ n,
  ((∀ h : Fact, h.entry = e → h.atCp + n < s.length → ∀ u v : Text,
    (h.real D (s ++ u) ↔ h.real D (s ++ v))) ↔
    ¬ ∃ i : Nat, i + n < s.length ∧ s.length < i + e.key.length ∧ (s.drop i <+: e.key))

def D04 (D : Book) := safe D = true ↔ ∀ s, clean D s = true

def D05 (D : Book) (s : Text) := clean D s = true ↔
  ∃ ps, printText ps = String.ofList s ∧ aligned D ps

def D06 (D : Book) (s : Text) := clean D s = true →
  printText (paint D s) = String.ofList s ∧ aligned D (paint D s)

def D07 (D : Book) (ps : List Piece) := aligned D ps →
  ((findAll D (printText ps).toList).map (Fact.hit (printText ps).toList)).Perm (emit origin ps)

def D08 (D : Book) (s : Text) := ∀ u : Text, ∀ m,
  ((∀ h ∈ findAll D (s ++ u), h.atCp < s.length → h ∉ findAll D s → h.stop ≤ s.length + m) ↔
   ¬ ∃ e ∈ D, ∃ a b : Text, a ≠ [] ∧ b.length > m ∧ e.key = a ++ b ∧ a <:+ s ∧ b <+: u)
end RuleSpan.Lex
