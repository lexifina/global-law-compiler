import ReadPage
import DispatchTheorems
namespace Held

theorem bridge (m k h : String) (ss : List String) (xs : List Int) (b : Bool) : run m k h ss = some (xs,b) ↔ read m k h ss = some xs ∧ evaluate m xs = some b := by
  simp only [run, bind, Option.bind]
  cases e : read m k h ss with
  | none => simp
  | some ys =>
    cases a : evaluate m ys <;> simp
    all_goals by_cases eq : ys = xs <;> simp_all

theorem seq (k h : String) (ss : List String) (xs : List Int) (b : Bool) : run "seq" k h ss = some (xs,b) ↔ read "seq" k h ss = some xs ∧ Numbering.packet xs b := by rw [bridge, Numbering.sent]
theorem band (k h : String) (ss : List String) (xs : List Int) (b : Bool) : run "band" k h ss = some (xs,b) ↔ read "band" k h ss = some xs ∧ Bounds.packet xs b := by rw [bridge, Bounds.sent]
theorem cal (k h : String) (ss : List String) (xs : List Int) (b : Bool) : run "cal" k h ss = some (xs,b) ↔ read "cal" k h ss = some xs ∧ Calendar.packet xs b := by rw [bridge, Calendar.sent]
theorem week (k h : String) (ss : List String) (xs : List Int) (b : Bool) : run "week" k h ss = some (xs,b) ↔ read "week" k h ss = some xs ∧ Week.packet xs b := by rw [bridge, Week.sent]
end Held
