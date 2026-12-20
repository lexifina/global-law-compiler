import Facts
import DispatchTheorems
namespace Facts

theorem sent (m : Mode) (xs : List Int) (b : Bool) :
    evaluate (name m) xs = some b ↔ relation m xs b := by
  cases m
  · exact Numbering.sent xs b
  · exact Bounds.sent xs b
  · exact Calendar.sent xs b
  · exact Week.sent xs b

theorem allSent (m : Mode) (qs : List (List Int)) (bits : List Bool) :
    run m qs = some bits ↔ ordered (relation m) qs bits := by
  induction qs generalizing bits with
  | nil => cases bits <;> simp [run, ordered]
  | cons p ps ih =>
    have step : run m (p::ps) = (do
        let b ← evaluate (name m) p
        let bs ← run m ps
        return b::bs) := by simp [run]
    rw [step]
    cases h : evaluate (name m) p <;> cases g : run m ps <;> cases bits <;>
      simp [ordered, ← sent, ← ih, h, g]
end Facts
