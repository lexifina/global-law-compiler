import LexD
namespace RuleSpan.Lex
def D08a (D : Book) (s : Text) := ∀ u : Text, ∀ m,
  ((∀ h ∈ findAll D (s ++ u), h.atCp < s.length → h.stop ≤ s.length + m) ↔
   ¬ ∃ e ∈ D, ∃ a b : Text, a ≠ [] ∧ b.length > m ∧ e.key = a ++ b ∧ a <:+ s ∧ b <+: u)
end RuleSpan.Lex
