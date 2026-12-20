import LexD
namespace RuleSpan.Lex
def D03a (D : Book) (s : Text) := ∀ e, e ∈ D → ∀ n,
  ((∀ h : Fact, h.entry = e → h.atCp + n < s.length → ∀ u v : Text,
    (h.real D (s ++ u) ↔ h.real D (s ++ v))) ↔
    ¬ ∃ i : Nat, i + n < s.length ∧ s.length < i + e.key.length ∧ (s.drop i <+: e.key))

end RuleSpan.Lex
