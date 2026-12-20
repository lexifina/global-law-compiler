import MaskV
namespace RuleSpan

/-- Take the first authorized address per failing positive mark, in stream order.
    May produce a partial plan. Commit only after the budget and rejection checks. -/
def plan (xs : List Piece) (allowed : List Nat) (v b : Nat) : List Nat :=
  ((emit origin xs).filter fun h => h.positive && !(h.value.applies v b)).filterMap
    fun h => allowed.find? (fun i => decide (atByte xs i = some h))
end RuleSpan
