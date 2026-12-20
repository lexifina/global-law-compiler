import Main
import AllPackets

namespace Bridge
theorem seq (xs : List Int) : evaluate "seq" xs = vote (1 :: xs) := by
  rcases xs with _|⟨a,_|⟨b,xs⟩⟩ <;> rfl

theorem band (xs : List Int) : evaluate "band" xs =
    guardedBand xs := by
  rcases xs with _|⟨a,_|⟨b,_|⟨c,_|⟨d,_|tail⟩⟩⟩⟩ <;> try rfl
  simp [guardedBand, evaluate, guard, and_assoc]
  split <;> simp [failure] <;> rfl

theorem bandDifference (a b c d : Int) :
    evaluate "band" [a,b,c,d] ≠ vote [2,a,b,c,d] ↔ ¬ (a < b ∧ c < d ∧ a < c) := by
  rw [band]; simp only [guardedBand]; split <;> simp_all [vote]

theorem cal (xs : List Int) : evaluate "cal" xs = vote (5 :: xs) := by
  rcases xs with _|⟨y,_|⟨m,_|⟨d,_|tail⟩⟩⟩ <;> try rfl
  simp [evaluate, guard, vote, Calendar.flag, and_assoc]
  split <;> simp [failure] <;> grind

theorem week (xs : List Int) : evaluate "week" xs = vote (11 :: xs) := by
  rcases xs with _|⟨y,_|⟨m,_|⟨d,_|⟨w,_|tail⟩⟩⟩⟩ <;> try rfl
  simp [evaluate, guard, vote, Calendar.flag, Week.flag, and_assoc]
  split <;> simp [failure] <;> grind
end Bridge
