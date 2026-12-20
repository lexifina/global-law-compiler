import Extra
import CertificateTheorems
open Juris
namespace Extra

theorem liftVote (v b : Bool) (P : Prop) (h : v = true ↔ P) :
    some v = some b ↔ (b = true ↔ P) := by
  rw [← h]; cases v <;> cases b <;> simp

theorem three (xs : List Int) (b : Bool) : vote (3::xs) = some b ↔ missing xs b := by
  cases xs with
  | nil => simp [vote, missing]
  | cons x ys => exact liftVote _ b _ (absent_spec x ys)

theorem four (xs : List Int) (b : Bool) : vote (4::xs) = some b ↔ repeated xs b :=
  liftVote _ b _ (duplicate_spec xs)

theorem six (xs : List Int) (b : Bool) : vote (6::xs) = some b ↔ sum xs b := by
  cases xs with
  | nil => simp [vote, sum]
  | cons x ys => exact liftVote _ b _ (sum_spec x ys)

theorem seven (xs : List Int) (b : Bool) : vote (7::xs) = some b ↔ empty xs b := by
  rcases xs with _|⟨x,_|⟨y,_|xs⟩⟩
  · simp [vote, empty]
  · simp [vote, empty]
  · exact liftVote _ b _ (joint_spec x y)
  · simp [vote, empty]

theorem eight (xs : List Int) (b : Bool) : vote (8::xs) = some b ↔ different xs b := by
  rcases xs with _|⟨x,_|⟨y,_|xs⟩⟩
  · simp [vote, different]
  · simp [vote, different]
  · exact liftVote _ b _ (same_spec x y)
  · simp [vote, different]

theorem nine (xs : List Int) (b : Bool) : vote (9::xs) = some b ↔ endpoints xs b := by
  rcases xs with _|⟨l,_|⟨u,_|⟨r,_|⟨v,_|xs⟩⟩⟩⟩ <;> simp [vote, endpoints]
  cases b <;> simp

theorem nineOrdered (l u r v : Int) (ordered : l ≤ u) :
    vote [9,l,u,r,v] = some true ↔ ∀ x : Int, hit (l,u) x → hit (r,v) x := by
  rw [nine]; change (true = true ↔ _) ↔ _
  simpa using swallow_spec l u r v ordered

theorem ten (xs : List Int) (b : Bool) : vote (10::xs) = some b ↔ unbalanced xs b :=
  liftVote _ b _ (balance_spec xs)

theorem thirteen (xs : List Int) (b : Bool) : vote (13::xs) = some b ↔ differentLists xs b := by
  cases xs with
  | nil => simp [vote, differentLists]
  | cons n ys =>
    simp only [vote, differentLists]
    split
    · simp; omega
    · have h : 0 ≤ n ∧ n.toNat ≤ ys.length := by omega
      rw [and_iff_right h.1, and_iff_right h.2]
      exact liftVote _ b _ (compare_spec _ _)

theorem fourteen (xs : List Int) (b : Bool) : vote (14::xs) = some b ↔ alternatives xs b := by
  rcases xs with _|⟨x,_|⟨y,_|xs⟩⟩
  · simp [vote, alternatives]
  · simp [vote, alternatives]
  · exact liftVote _ b _ (nonunique_spec (x == 1) (y == 1))
  · simp [vote, alternatives]

theorem fifteen (xs : List Int) (b : Bool) : vote (15::xs) = some b ↔ halves xs b := by
  rcases xs with _|⟨v,_|⟨t,_|⟨s,_|xs⟩⟩⟩
  · simp [vote, halves]
  · simp [vote, halves]
  · simp [vote, halves]
  · exact liftVote _ b _ (fallsShort_spec v t (s == 1))
  · simp [vote, halves]
end Extra
