-- proof-id: pf-226ffe2384f7
/- No law is encoded here. The program that receives a list of integers answers exactly for the inputs in the stated format of each
check, with exactly that check's answer; every other list gets no answer. -/
import Main
import ClaimTheorems
import Packets


theorem Numbering.sent (xs : List Int) (b : Bool) : evaluate "seq" xs = some b ↔ Numbering.packet xs b := by
  rcases xs with _|⟨a,_|⟨u,tail⟩⟩ <;> simp [evaluate, packet, ←correct]
  exact eq_comm

theorem Bounds.sent (xs : List Int) (b : Bool) : evaluate "band" xs = some b ↔ Bounds.packet xs b := by
  rcases xs with _|⟨l,_|⟨u,_|⟨s,_|⟨t,_|tail⟩⟩⟩⟩ <;> simp [evaluate, packet, guard, ←correct, and_assoc]
  split <;> simp [failure] <;> grind

theorem Calendar.sent (xs : List Int) (b : Bool) : evaluate "cal" xs = some b ↔ Calendar.packet xs b := by
  rcases xs with _|⟨y,_|⟨m,_|⟨d,_|tail⟩⟩⟩ <;> simp [evaluate, packet, guard, ←correct, and_assoc]
  split <;> simp [failure] <;> grind

theorem Week.sent (xs : List Int) (b : Bool) : evaluate "week" xs = some b ↔ Week.packet xs b := by
  rcases xs with _|⟨y,_|⟨m,_|⟨d,_|⟨w,_|tail⟩⟩⟩⟩ <;> simp [evaluate, packet, guard, ←correct, ←Calendar.correct, and_assoc]
  split <;> simp [failure]
  · split <;> simp
    · rename_i hy h
      exact ⟨fun ⟨hw,e⟩ => ⟨hy.1,hy.2.1,hy.2.2.1,hy.2.2.2,h,⟨hw,e.symm⟩⟩, fun ⟨_,_,_,_,_,hw,e⟩ => ⟨hw,e.symm⟩⟩
    · grind
  · grind

/-! Controls: reversed bounds, a missing field and a weekday outside 0 to 6 get no answer at all. -/
example : evaluate "band" [0,9,10,20] = some false ∧ evaluate "band" [9,0,10,20] = none := by decide
example : evaluate "cal" [1900,2,29] = some true ∧ evaluate "cal" [1900,2] = none := by decide
example : evaluate "week" [2000,1,1,7] = none := by decide
