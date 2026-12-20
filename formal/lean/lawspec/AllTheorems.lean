import AllPackets
import ExtraTheorems
import PathTheorems
import BridgeTheorems
import DispatchTheorems
namespace Contract

theorem one (xs : List Int) (b : Bool) : vote (1::xs) = some b ↔ Numbering.packet xs b := by
  rw [← Bridge.seq, Numbering.sent]

theorem two (xs : List Int) (b : Bool) : vote (2::xs) = some b ↔ rawBand xs b := by
  rcases xs with _|⟨l,_|⟨u,_|⟨s,_|⟨t,_|tail⟩⟩⟩⟩ <;> simp only [vote,rawBand] <;> try simp
  simpa only [Option.some.injEq, Bounds.flag] using Extra.liftVote _ b _ (Bounds.correct (l,u,s,t))

theorem five (xs : List Int) (b : Bool) : vote (5::xs) = some b ↔ Calendar.packet xs b := by
  rw [← Bridge.cal, Calendar.sent]

theorem eleven (xs : List Int) (b : Bool) : vote (11::xs) = some b ↔ Week.packet xs b := by
  rw [← Bridge.week, Week.sent]

theorem all (input : List Int) (b : Bool) : vote input = some b ↔ packet input b := by
  cases input with
  | nil => simp [vote,packet]
  | cons n xs =>
    by_cases h : n=1 ∨ n=2 ∨ n=3 ∨ n=4 ∨ n=5 ∨ n=6 ∨ n=7 ∨ n=8 ∨ n=9 ∨ n=10 ∨ n=11 ∨ n=12 ∨ n=13 ∨ n=14 ∨ n=15
    · rcases h with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl
      · exact one xs b
      · exact two xs b
      · exact Extra.three xs b
      · exact Extra.four xs b
      · exact five xs b
      · exact Extra.six xs b
      · exact Extra.seven xs b
      · exact Extra.eight xs b
      · exact Extra.nine xs b
      · exact Extra.ten xs b
      · exact eleven xs b
      · exact Extra.twelve xs b
      · exact Extra.thirteen xs b
      · exact Extra.fourteen xs b
      · exact Extra.fifteen xs b
    · unfold packet vote
      split <;> simp only [List.cons.injEq] at * <;> try omega
      split <;> simp only [List.cons.injEq] at * <;> first | omega | simp

theorem rejected (input : List Int) : vote input = none ↔ ¬∃ b, packet input b := by
  simp only [← all]; cases vote input <;> simp
end Contract
