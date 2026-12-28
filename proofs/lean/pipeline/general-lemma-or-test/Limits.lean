-- proof-id: pf-d3c02ec88c2d
/- No law is encoded here. Limits of the calendar and control-flow specifications: which tempting simpler statements are false.
`badDate`, `badWeek` and `polarity` are counterexamples (30 February; a weekday numbered 7 where the days run from 0 to 6; a program whose fixed result is the wrong value). -/
import substance.Transitions
namespace Bound
open Juris Transition

theorem dayLimit {y m d n} (p : Elapsed y m d n) : d ≤ monthDays y m := by
  cases p with
  | epoch => decide
  | day _ h => exact h
  | month => exact daysPos _ _
  | year => exact daysPos _ _

theorem badDate : ¬ (Elapsed 1 2 30 (ordinal 1 2 30) ↔ ordinal 1 2 30 = ordinal 1 2 30) := by
  intro t
  exact (show ¬30 ≤ monthDays 1 2 by decide) (dayLimit (t.mpr rfl))

theorem badWeek : ¬ (decide (ordinal 1 1 8 % 7 ≠ 7) = true ↔ ¬ ∃ k, Elapsed 1 1 8 (7*k+7)) := by
  intro t
  exact t.mp (by decide) ⟨0,(dayProof (by unfold greg; decide : greg 1 1 8) _).mpr rfl⟩

theorem polarity (v : Bool) : (¬ ∃ t, Agrees [true] v (v::t)) ∧ (∃ t, Agrees [false] v (v::t)) := by
  rw [closed,closed]; decide

def leaf (g : Bool) := Node.guard g .empty
def tree (g h : Bool) : Node :=
  .guard true (.more (.guard true (.more (leaf g) .empty)) (.more (leaf h) .empty))

theorem nested (g h : Bool) : execute (code (tree g h) []) [] = some [true] ↔ g = true ∧ h = false := by
  rw [exactTrace]; cases g <;> cases h <;> decide
end Bound
#print axioms Bound.dayLimit
#print axioms Bound.badDate
#print axioms Bound.badWeek
#print axioms Bound.polarity
#print axioms Bound.nested
