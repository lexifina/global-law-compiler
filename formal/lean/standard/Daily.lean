import Merge
open Notice
theorem windowSize (h : Nat) : (∃ F, Restricted 15 10 h F) ↔ 9 ≤ h := by
  rw [need (by decide) (by decide)]; omega
theorem shortest : ∃ d A B X Y, Challenge 15 10 8 d 47 A B X Y ∧ occupied A B X Y 47 = 30 :=
  tight (n:=15) (w:=10) (by decide) (by decide)
theorem cannotBeat {d T A B X Y} (c : Challenge 15 10 8 d T A B X Y) :
    47 ≤ T ∧ 30 ≤ occupied A B X Y T := minimum c (by decide)
#print axioms windowSize
#print axioms shortest
#print axioms cannotBeat
example : ∃ i j t, days [1, 7, 13] i ∧ days [3, 4, 10] j ∧ (i<t ∧ j<t ∧ t≤i+3 ∧ t≤j+3) ∧
    ∀ d, report 3 2 d [1, 7, 13] [3, 4, 10] = (mark d i,mark d j) := by
  apply guaranteed
  · simp [OrdList]
  · simp [OrdList]
  · decide
  · exact ⟨1,3,by simp [Good,days]⟩
example : ∃ i j t, days [1, 8, 9] i ∧ days [7, 8, 9] j ∧ (i<t ∧ j<t ∧ t≤i+3 ∧ t≤j+3) ∧
    ∀ d, report 3 2 d [1, 8, 9] [7, 8, 9] = (mark d i,mark d j) := by
  apply guaranteed
  · simp [OrdList]
  · simp [OrdList]
  · decide
  · exact ⟨8,7,by simp [Good,days]⟩
example : ∃ i j t, days [1, 2, 3, 4, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47] i ∧ days [13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27] j ∧ (i<t ∧ j<t ∧ t≤i+10 ∧ t≤j+10) ∧
    ∀ d, report 10 9 d [1, 2, 3, 4, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47] [13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27] = (mark d i,mark d j) := by
  apply guaranteed
  · simp [OrdList]
  · simp [OrdList]
  · decide
  · exact ⟨4,13,by simp [Good,days]⟩
example : ∃ i j t, days [1, 2, 3, 4, 13, 14, 30, 31, 33, 36, 37, 42, 43, 46, 47] i ∧ days [24, 25, 26, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 46, 47] j ∧ (i<t ∧ j<t ∧ t≤i+10 ∧ t≤j+10) ∧
    ∀ d, report 10 9 d [1, 2, 3, 4, 13, 14, 30, 31, 33, 36, 37, 42, 43, 46, 47] [24, 25, 26, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 46, 47] = (mark d i,mark d j) := by
  apply guaranteed
  · simp [OrdList]
  · simp [OrdList]
  · decide
  · exact ⟨30,24,by simp [Good,days]⟩
example : ∃ i j t, days [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 47] i ∧ days [23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37] j ∧ (i<t ∧ j<t ∧ t≤i+10 ∧ t≤j+10) ∧
    ∀ d, report 10 9 d [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 47] [23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37] = (mark d i,mark d j) := by
  apply guaranteed
  · simp [OrdList]
  · simp [OrdList]
  · decide
  · exact ⟨14,23,by simp [Good,days]⟩
example : ∃ i j t, days [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 47] i ∧ days [24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 47] j ∧ (i<t ∧ j<t ∧ t≤i+10 ∧ t≤j+10) ∧
    ∀ d, report 10 9 d [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 47] [24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 47] = (mark d i,mark d j) := by
  apply guaranteed
  · simp [OrdList]
  · simp [OrdList]
  · decide
  · exact ⟨47,47,by simp [Good,days]⟩
#print axioms guaranteed
