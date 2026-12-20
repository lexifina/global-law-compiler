import Daily
open Notice
example : report 10 9 4 [1, 2, 3, 4, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47] [13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27] = (some 4,none) := by simp [report,logAt,takeTo,merge,mark]
example : report 10 9 4 [1, 2, 3, 4, 13, 14, 30, 31, 33, 36, 37, 42, 43, 46, 47] [24, 25, 26, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 46, 47] = (none,none) := by simp [report,logAt,takeTo,merge]
example : report 10 9 14 [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 47] [23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37] = (some 14,none) := by simp [report,logAt,takeTo,merge,mark]
example : report 10 9 14 [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 47] [24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 47] = (none,none) := by simp [report,logAt,takeTo,merge]
