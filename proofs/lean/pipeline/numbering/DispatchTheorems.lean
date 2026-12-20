-- proof-id: pf-226ffe2384f7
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
