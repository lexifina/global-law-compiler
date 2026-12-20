import Front
namespace RuleSpan
/-- Decide whether the cached first failure for this vote must be replaced.
Only uses the directory and the patch; neither the pieces nor a second directory. -/
def needsRefresh (directory : List Hit) (cuts : List Nat) (b cap v : Nat) : Bool :=
  (lookup b cap (min v cap) directory).any (suspect cuts)
end RuleSpan
