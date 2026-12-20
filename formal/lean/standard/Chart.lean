import Lift
open Boundary

theorem point_3_2 : Realized 3 2 35 12 5 [9, 8] [6, 7] ∧
    ∀ v b r ws ys, Full 3 2 v ws ys r → v ≤ 3*b → 35 ≤ v ∧ 12 ≤ b := by
  exact ⟨attain 3 1 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 3 1 v b r ws ys h c).2⟩
theorem point_3_3 (v r : Nat) (ws : List Block) (ys : List Nat) : ¬ Full 3 3 v ws ys r := by
  intro h; have u := (@bound 3 2 v r ws ys h).1; omega
theorem point_4_2 : Realized 4 2 30 8 3 [6, 6, 6] [4, 5] ∧
    ∀ v b r ws ys, Full 4 2 v ws ys r → v ≤ 4*b → 30 ≤ v ∧ 8 ≤ b := by
  exact ⟨attain 4 1 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 4 1 v b r ws ys h c).2⟩
theorem point_4_3 : Realized 4 3 103 26 12 [17, 16, 16] [13, 14, 15] ∧
    ∀ v b r ws ys, Full 4 3 v ws ys r → v ≤ 4*b → 103 ≤ v ∧ 26 ≤ b := by
  exact ⟨attain 4 2 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 4 2 v b r ws ys h c).2⟩
theorem point_4_4 (v r : Nat) (ws : List Block) (ys : List Nat) : ¬ Full 4 4 v ws ys r := by
  intro h; have u := (@bound 4 3 v r ws ys h).1; omega
theorem point_5_2 : Realized 5 2 28 6 2 [5, 5, 5, 4] [3, 4] ∧
    ∀ v b r ws ys, Full 5 2 v ws ys r → v ≤ 5*b → 28 ≤ v ∧ 6 ≤ b := by
  exact ⟨attain 5 1 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 5 1 v b r ws ys h c).2⟩
theorem point_5_3 : Realized 5 3 78 16 7 [11, 11, 11, 11] [8, 9, 10] ∧
    ∀ v b r ws ys, Full 5 3 v ws ys r → v ≤ 5*b → 78 ≤ v ∧ 16 ≤ b := by
  exact ⟨attain 5 2 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 5 2 v b r ws ys h c).2⟩
theorem point_5_4 : Realized 5 4 229 46 22 [28, 27, 27, 27] [23, 24, 25, 26] ∧
    ∀ v b r ws ys, Full 5 4 v ws ys r → v ≤ 5*b → 229 ≤ v ∧ 46 ≤ b := by
  exact ⟨attain 5 3 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 5 3 v b r ws ys h c).2⟩
theorem point_5_5 (v r : Nat) (ws : List Block) (ys : List Nat) : ¬ Full 5 5 v ws ys r := by
  intro h; have u := (@bound 5 4 v r ws ys h).1; omega
theorem point_6_2 : Realized 6 2 32 6 2 [5, 5, 5, 4, 4] [3, 4] ∧
    ∀ v b r ws ys, Full 6 2 v ws ys r → v ≤ 6*b → 32 ≤ v ∧ 6 ≤ b := by
  exact ⟨attain 6 1 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 6 1 v b r ws ys h c).2⟩
theorem point_6_3 : Realized 6 3 70 12 5 [9, 9, 9, 9, 8] [6, 7, 8] ∧
    ∀ v b r ws ys, Full 6 3 v ws ys r → v ≤ 6*b → 70 ≤ v ∧ 12 ≤ b := by
  exact ⟨attain 6 2 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 6 2 v b r ws ys h c).2⟩
theorem point_6_4 : Realized 6 4 155 26 12 [17, 17, 17, 17, 17] [13, 14, 15, 16] ∧
    ∀ v b r ws ys, Full 6 4 v ws ys r → v ≤ 6*b → 155 ≤ v ∧ 26 ≤ b := by
  exact ⟨attain 6 3 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 6 3 v b r ws ys h c).2⟩
theorem point_6_5 : Realized 6 5 431 72 35 [42, 41, 41, 41, 41] [36, 37, 38, 39, 40] ∧
    ∀ v b r ws ys, Full 6 5 v ws ys r → v ≤ 6*b → 431 ≤ v ∧ 72 ≤ b := by
  exact ⟨attain 6 4 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 6 4 v b r ws ys h c).2⟩
theorem point_6_6 (v r : Nat) (ws : List Block) (ys : List Nat) : ¬ Full 6 6 v ws ys r := by
  intro h; have u := (@bound 6 5 v r ws ys h).1; omega
theorem point_7_2 : Realized 7 2 27 4 1 [4, 4, 4, 3, 3, 3] [2, 3] ∧
    ∀ v b r ws ys, Full 7 2 v ws ys r → v ≤ 7*b → 27 ≤ v ∧ 4 ≤ b := by
  exact ⟨attain 7 1 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 7 1 v b r ws ys h c).2⟩
theorem point_7_3 : Realized 7 3 68 10 4 [8, 8, 8, 8, 7, 7] [5, 6, 7] ∧
    ∀ v b r ws ys, Full 7 3 v ws ys r → v ≤ 7*b → 68 ≤ v ∧ 10 ≤ b := by
  exact ⟨attain 7 2 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 7 2 v b r ws ys h c).2⟩
theorem point_7_4 : Realized 7 4 138 20 9 [14, 14, 14, 14, 14, 13] [10, 11, 12, 13] ∧
    ∀ v b r ws ys, Full 7 4 v ws ys r → v ≤ 7*b → 138 ≤ v ∧ 20 ≤ b := by
  exact ⟨attain 7 3 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 7 3 v b r ws ys h c).2⟩
theorem point_7_5 : Realized 7 5 279 40 19 [25, 25, 25, 25, 25, 25] [20, 21, 22, 23, 24] ∧
    ∀ v b r ws ys, Full 7 5 v ws ys r → v ≤ 7*b → 279 ≤ v ∧ 40 ≤ b := by
  exact ⟨attain 7 4 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 7 4 v b r ws ys h c).2⟩
theorem point_7_6 : Realized 7 6 727 104 51 [59, 58, 58, 58, 58, 58] [52, 53, 54, 55, 56, 57] ∧
    ∀ v b r ws ys, Full 7 6 v ws ys r → v ≤ 7*b → 727 ≤ v ∧ 104 ≤ b := by
  exact ⟨attain 7 5 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 7 5 v b r ws ys h c).2⟩
theorem point_7_7 (v r : Nat) (ws : List Block) (ys : List Nat) : ¬ Full 7 7 v ws ys r := by
  intro h; have u := (@bound 7 6 v r ws ys h).1; omega
theorem point_8_2 : Realized 8 2 30 4 1 [4, 4, 4, 3, 3, 3, 3] [2, 3] ∧
    ∀ v b r ws ys, Full 8 2 v ws ys r → v ≤ 8*b → 30 ≤ v ∧ 4 ≤ b := by
  exact ⟨attain 8 1 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 8 1 v b r ws ys h c).2⟩
theorem point_8_3 : Realized 8 3 75 10 4 [8, 8, 8, 8, 7, 7, 7] [5, 6, 7] ∧
    ∀ v b r ws ys, Full 8 3 v ws ys r → v ≤ 8*b → 75 ≤ v ∧ 10 ≤ b := by
  exact ⟨attain 8 2 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 8 2 v b r ws ys h c).2⟩
theorem point_8_4 : Realized 8 4 127 16 7 [12, 12, 12, 12, 12, 11, 11] [8, 9, 10, 11] ∧
    ∀ v b r ws ys, Full 8 4 v ws ys r → v ≤ 8*b → 127 ≤ v ∧ 16 ≤ b := by
  exact ⟨attain 8 3 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 8 3 v b r ws ys h c).2⟩
theorem point_8_5 : Realized 8 5 238 30 14 [20, 20, 20, 20, 20, 20, 19] [15, 16, 17, 18, 19] ∧
    ∀ v b r ws ys, Full 8 5 v ws ys r → v ≤ 8*b → 238 ≤ v ∧ 30 ≤ b := by
  exact ⟨attain 8 4 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 8 4 v b r ws ys h c).2⟩
theorem point_8_6 : Realized 8 6 462 58 28 [35, 35, 35, 35, 35, 35, 35] [29, 30, 31, 32, 33, 34] ∧
    ∀ v b r ws ys, Full 8 6 v ws ys r → v ≤ 8*b → 462 ≤ v ∧ 58 ≤ b := by
  exact ⟨attain 8 5 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 8 5 v b r ws ys h c).2⟩
theorem point_8_7 : Realized 8 7 1135 142 70 [79, 78, 78, 78, 78, 78, 78] [71, 72, 73, 74, 75, 76, 77] ∧
    ∀ v b r ws ys, Full 8 7 v ws ys r → v ≤ 8*b → 1135 ≤ v ∧ 142 ≤ b := by
  exact ⟨attain 8 6 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 8 6 v b r ws ys h c).2⟩
theorem point_8_8 (v r : Nat) (ws : List Block) (ys : List Nat) : ¬ Full 8 8 v ws ys r := by
  intro h; have u := (@bound 8 7 v r ws ys h).1; omega
theorem point_9_2 : Realized 9 2 33 4 1 [4, 4, 4, 3, 3, 3, 3, 3] [2, 3] ∧
    ∀ v b r ws ys, Full 9 2 v ws ys r → v ≤ 9*b → 33 ≤ v ∧ 4 ≤ b := by
  exact ⟨attain 9 1 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 9 1 v b r ws ys h c).2⟩
theorem point_9_3 : Realized 9 3 70 8 3 [7, 7, 7, 7, 6, 6, 6, 6] [4, 5, 6] ∧
    ∀ v b r ws ys, Full 9 3 v ws ys r → v ≤ 9*b → 70 ≤ v ∧ 8 ≤ b := by
  exact ⟨attain 9 2 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 9 2 v b r ws ys h c).2⟩
theorem point_9_4 : Realized 9 4 125 14 6 [11, 11, 11, 11, 11, 10, 10, 10] [7, 8, 9, 10] ∧
    ∀ v b r ws ys, Full 9 4 v ws ys r → v ≤ 9*b → 125 ≤ v ∧ 14 ≤ b := by
  exact ⟨attain 9 3 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 9 3 v b r ws ys h c).2⟩
theorem point_9_5 : Realized 9 5 215 24 11 [17, 17, 17, 17, 17, 17, 16, 16] [12, 13, 14, 15, 16] ∧
    ∀ v b r ws ys, Full 9 5 v ws ys r → v ≤ 9*b → 215 ≤ v ∧ 24 ≤ b := by
  exact ⟨attain 9 4 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 9 4 v b r ws ys h c).2⟩
theorem point_9_6 : Realized 9 6 376 42 20 [27, 27, 27, 27, 27, 27, 27, 26] [21, 22, 23, 24, 25, 26] ∧
    ∀ v b r ws ys, Full 9 6 v ws ys r → v ≤ 9*b → 376 ≤ v ∧ 42 ≤ b := by
  exact ⟨attain 9 5 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 9 5 v b r ws ys h c).2⟩
theorem point_9_7 : Realized 9 7 700 78 38 [46, 46, 46, 46, 46, 46, 46, 46] [39, 40, 41, 42, 43, 44, 45] ∧
    ∀ v b r ws ys, Full 9 7 v ws ys r → v ≤ 9*b → 700 ≤ v ∧ 78 ≤ b := by
  exact ⟨attain 9 6 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 9 6 v b r ws ys h c).2⟩
theorem point_9_8 : Realized 9 8 1673 186 92 [102, 101, 101, 101, 101, 101, 101, 101] [93, 94, 95, 96, 97, 98, 99, 100] ∧
    ∀ v b r ws ys, Full 9 8 v ws ys r → v ≤ 9*b → 1673 ≤ v ∧ 186 ≤ b := by
  exact ⟨attain 9 7 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 9 7 v b r ws ys h c).2⟩
theorem point_9_9 (v r : Nat) (ws : List Block) (ys : List Nat) : ¬ Full 9 9 v ws ys r := by
  intro h; have u := (@bound 9 8 v r ws ys h).1; omega
theorem point_10_2 : Realized 10 2 36 4 1 [4, 4, 4, 3, 3, 3, 3, 3, 3] [2, 3] ∧
    ∀ v b r ws ys, Full 10 2 v ws ys r → v ≤ 10*b → 36 ≤ v ∧ 4 ≤ b := by
  exact ⟨attain 10 1 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 10 1 v b r ws ys h c).2⟩
theorem point_10_3 : Realized 10 3 76 8 3 [7, 7, 7, 7, 6, 6, 6, 6, 6] [4, 5, 6] ∧
    ∀ v b r ws ys, Full 10 3 v ws ys r → v ≤ 10*b → 76 ≤ v ∧ 8 ≤ b := by
  exact ⟨attain 10 2 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 10 2 v b r ws ys h c).2⟩
theorem point_10_4 : Realized 10 4 135 14 6 [11, 11, 11, 11, 11, 10, 10, 10, 10] [7, 8, 9, 10] ∧
    ∀ v b r ws ys, Full 10 4 v ws ys r → v ≤ 10*b → 135 ≤ v ∧ 14 ≤ b := by
  exact ⟨attain 10 3 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 10 3 v b r ws ys h c).2⟩
theorem point_10_5 : Realized 10 5 216 22 10 [16, 16, 16, 16, 16, 16, 15, 15, 15] [11, 12, 13, 14, 15] ∧
    ∀ v b r ws ys, Full 10 5 v ws ys r → v ≤ 10*b → 216 ≤ v ∧ 22 ≤ b := by
  exact ⟨attain 10 4 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 10 4 v b r ws ys h c).2⟩
theorem point_10_6 : Realized 10 6 338 34 16 [23, 23, 23, 23, 23, 23, 23, 22, 22] [17, 18, 19, 20, 21, 22] ∧
    ∀ v b r ws ys, Full 10 6 v ws ys r → v ≤ 10*b → 338 ≤ v ∧ 34 ≤ b := by
  exact ⟨attain 10 5 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 10 5 v b r ws ys h c).2⟩
theorem point_10_7 : Realized 10 7 558 56 27 [35, 35, 35, 35, 35, 35, 35, 35, 34] [28, 29, 30, 31, 32, 33, 34] ∧
    ∀ v b r ws ys, Full 10 7 v ws ys r → v ≤ 10*b → 558 ≤ v ∧ 56 ≤ b := by
  exact ⟨attain 10 6 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 10 6 v b r ws ys h c).2⟩
theorem point_10_8 : Realized 10 8 999 100 49 [58, 58, 58, 58, 58, 58, 58, 58, 58] [50, 51, 52, 53, 54, 55, 56, 57] ∧
    ∀ v b r ws ys, Full 10 8 v ws ys r → v ≤ 10*b → 999 ≤ v ∧ 100 ≤ b := by
  exact ⟨attain 10 7 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 10 7 v b r ws ys h c).2⟩
theorem point_10_9 : Realized 10 9 2359 236 117 [128, 127, 127, 127, 127, 127, 127, 127, 127] [118, 119, 120, 121, 122, 123, 124, 125, 126] ∧
    ∀ v b r ws ys, Full 10 9 v ws ys r → v ≤ 10*b → 2359 ≤ v ∧ 236 ≤ b := by
  exact ⟨attain 10 8 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 10 8 v b r ws ys h c).2⟩
theorem point_10_10 (v r : Nat) (ws : List Block) (ys : List Nat) : ¬ Full 10 10 v ws ys r := by
  intro h; have u := (@bound 10 9 v r ws ys h).1; omega
theorem point_11_2 : Realized 11 2 39 4 1 [4, 4, 4, 3, 3, 3, 3, 3, 3, 3] [2, 3] ∧
    ∀ v b r ws ys, Full 11 2 v ws ys r → v ≤ 11*b → 39 ≤ v ∧ 4 ≤ b := by
  exact ⟨attain 11 1 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 11 1 v b r ws ys h c).2⟩
theorem point_11_3 : Realized 11 3 82 8 3 [7, 7, 7, 7, 6, 6, 6, 6, 6, 6] [4, 5, 6] ∧
    ∀ v b r ws ys, Full 11 3 v ws ys r → v ≤ 11*b → 82 ≤ v ∧ 8 ≤ b := by
  exact ⟨attain 11 2 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 11 2 v b r ws ys h c).2⟩
theorem point_11_4 : Realized 11 4 130 12 5 [10, 10, 10, 10, 10, 9, 9, 9, 9, 9] [6, 7, 8, 9] ∧
    ∀ v b r ws ys, Full 11 4 v ws ys r → v ≤ 11*b → 130 ≤ v ∧ 12 ≤ b := by
  exact ⟨attain 11 3 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 11 3 v b r ws ys h c).2⟩
theorem point_11_5 : Realized 11 5 215 20 9 [15, 15, 15, 15, 15, 15, 14, 14, 14, 14] [10, 11, 12, 13, 14] ∧
    ∀ v b r ws ys, Full 11 5 v ws ys r → v ≤ 11*b → 215 ≤ v ∧ 20 ≤ b := by
  exact ⟨attain 11 4 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 11 4 v b r ws ys h c).2⟩
theorem point_11_6 : Realized 11 6 326 30 14 [21, 21, 21, 21, 21, 21, 21, 20, 20, 20] [15, 16, 17, 18, 19, 20] ∧
    ∀ v b r ws ys, Full 11 6 v ws ys r → v ≤ 11*b → 326 ≤ v ∧ 30 ≤ b := by
  exact ⟨attain 11 5 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 11 5 v b r ws ys h c).2⟩
theorem point_11_7 : Realized 11 7 502 46 22 [30, 30, 30, 30, 30, 30, 30, 30, 29, 29] [23, 24, 25, 26, 27, 28, 29] ∧
    ∀ v b r ws ys, Full 11 7 v ws ys r → v ≤ 11*b → 502 ≤ v ∧ 46 ≤ b := by
  exact ⟨attain 11 6 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 11 6 v b r ws ys h c).2⟩
theorem point_11_8 : Realized 11 8 790 72 35 [44, 44, 44, 44, 44, 44, 44, 44, 44, 43] [36, 37, 38, 39, 40, 41, 42, 43] ∧
    ∀ v b r ws ys, Full 11 8 v ws ys r → v ≤ 11*b → 790 ≤ v ∧ 72 ≤ b := by
  exact ⟨attain 11 7 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 11 7 v b r ws ys h c).2⟩
theorem point_11_9 : Realized 11 9 1385 126 62 [72, 72, 72, 72, 72, 72, 72, 72, 72, 72] [63, 64, 65, 66, 67, 68, 69, 70, 71] ∧
    ∀ v b r ws ys, Full 11 9 v ws ys r → v ≤ 11*b → 1385 ≤ v ∧ 126 ≤ b := by
  exact ⟨attain 11 8 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 11 8 v b r ws ys h c).2⟩
theorem point_11_10 : Realized 11 10 3211 292 145 [157, 156, 156, 156, 156, 156, 156, 156, 156, 156] [146, 147, 148, 149, 150, 151, 152, 153, 154, 155] ∧
    ∀ v b r ws ys, Full 11 10 v ws ys r → v ≤ 11*b → 3211 ≤ v ∧ 292 ≤ b := by
  exact ⟨attain 11 9 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 11 9 v b r ws ys h c).2⟩
theorem point_11_11 (v r : Nat) (ws : List Block) (ys : List Nat) : ¬ Full 11 11 v ws ys r := by
  intro h; have u := (@bound 11 10 v r ws ys h).1; omega
theorem point_12_2 : Realized 12 2 42 4 1 [4, 4, 4, 3, 3, 3, 3, 3, 3, 3, 3] [2, 3] ∧
    ∀ v b r ws ys, Full 12 2 v ws ys r → v ≤ 12*b → 42 ≤ v ∧ 4 ≤ b := by
  exact ⟨attain 12 1 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 12 1 v b r ws ys h c).2⟩
theorem point_12_3 : Realized 12 3 88 8 3 [7, 7, 7, 7, 6, 6, 6, 6, 6, 6, 6] [4, 5, 6] ∧
    ∀ v b r ws ys, Full 12 3 v ws ys r → v ≤ 12*b → 88 ≤ v ∧ 8 ≤ b := by
  exact ⟨attain 12 2 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 12 2 v b r ws ys h c).2⟩
theorem point_12_4 : Realized 12 4 139 12 5 [10, 10, 10, 10, 10, 9, 9, 9, 9, 9, 9] [6, 7, 8, 9] ∧
    ∀ v b r ws ys, Full 12 4 v ws ys r → v ≤ 12*b → 139 ≤ v ∧ 12 ≤ b := by
  exact ⟨attain 12 3 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 12 3 v b r ws ys h c).2⟩
theorem point_12_5 : Realized 12 5 212 18 8 [14, 14, 14, 14, 14, 14, 13, 13, 13, 13, 13] [9, 10, 11, 12, 13] ∧
    ∀ v b r ws ys, Full 12 5 v ws ys r → v ≤ 12*b → 212 ≤ v ∧ 18 ≤ b := by
  exact ⟨attain 12 4 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 12 4 v b r ws ys h c).2⟩
theorem point_12_6 : Realized 12 6 310 26 12 [19, 19, 19, 19, 19, 19, 19, 18, 18, 18, 18] [13, 14, 15, 16, 17, 18] ∧
    ∀ v b r ws ys, Full 12 6 v ws ys r → v ≤ 12*b → 310 ≤ v ∧ 26 ≤ b := by
  exact ⟨attain 12 5 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 12 5 v b r ws ys h c).2⟩
theorem point_12_7 : Realized 12 7 455 38 18 [26, 26, 26, 26, 26, 26, 26, 26, 25, 25, 25] [19, 20, 21, 22, 23, 24, 25] ∧
    ∀ v b r ws ys, Full 12 7 v ws ys r → v ≤ 12*b → 455 ≤ v ∧ 38 ≤ b := by
  exact ⟨attain 12 6 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 12 6 v b r ws ys h c).2⟩
theorem point_12_8 : Realized 12 8 693 58 28 [37, 37, 37, 37, 37, 37, 37, 37, 37, 36, 36] [29, 30, 31, 32, 33, 34, 35, 36] ∧
    ∀ v b r ws ys, Full 12 8 v ws ys r → v ≤ 12*b → 693 ≤ v ∧ 58 ≤ b := by
  exact ⟨attain 12 7 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 12 7 v b r ws ys h c).2⟩
theorem point_12_9 : Realized 12 9 1078 90 44 [54, 54, 54, 54, 54, 54, 54, 54, 54, 54, 53] [45, 46, 47, 48, 49, 50, 51, 52, 53] ∧
    ∀ v b r ws ys, Full 12 9 v ws ys r → v ≤ 12*b → 1078 ≤ v ∧ 90 ≤ b := by
  exact ⟨attain 12 8 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 12 8 v b r ws ys h c).2⟩
theorem point_12_10 : Realized 12 10 1870 156 77 [88, 88, 88, 88, 88, 88, 88, 88, 88, 88, 88] [78, 79, 80, 81, 82, 83, 84, 85, 86, 87] ∧
    ∀ v b r ws ys, Full 12 10 v ws ys r → v ≤ 12*b → 1870 ≤ v ∧ 156 ≤ b := by
  exact ⟨attain 12 9 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 12 9 v b r ws ys h c).2⟩
theorem point_12_11 : Realized 12 11 4247 354 176 [189, 188, 188, 188, 188, 188, 188, 188, 188, 188, 188] [177, 178, 179, 180, 181, 182, 183, 184, 185, 186, 187] ∧
    ∀ v b r ws ys, Full 12 11 v ws ys r → v ≤ 12*b → 4247 ≤ v ∧ 354 ≤ b := by
  exact ⟨attain 12 10 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 12 10 v b r ws ys h c).2⟩
theorem point_12_12 (v r : Nat) (ws : List Block) (ys : List Nat) : ¬ Full 12 12 v ws ys r := by
  intro h; have u := (@bound 12 11 v r ws ys h).1; omega
theorem point_13_2 : Realized 13 2 45 4 1 [4, 4, 4, 3, 3, 3, 3, 3, 3, 3, 3, 3] [2, 3] ∧
    ∀ v b r ws ys, Full 13 2 v ws ys r → v ≤ 13*b → 45 ≤ v ∧ 4 ≤ b := by
  exact ⟨attain 13 1 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 13 1 v b r ws ys h c).2⟩
theorem point_13_3 : Realized 13 3 94 8 3 [7, 7, 7, 7, 6, 6, 6, 6, 6, 6, 6, 6] [4, 5, 6] ∧
    ∀ v b r ws ys, Full 13 3 v ws ys r → v ≤ 13*b → 94 ≤ v ∧ 8 ≤ b := by
  exact ⟨attain 13 2 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 13 2 v b r ws ys h c).2⟩
theorem point_13_4 : Realized 13 4 148 12 5 [10, 10, 10, 10, 10, 9, 9, 9, 9, 9, 9, 9] [6, 7, 8, 9] ∧
    ∀ v b r ws ys, Full 13 4 v ws ys r → v ≤ 13*b → 148 ≤ v ∧ 12 ≤ b := by
  exact ⟨attain 13 3 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 13 3 v b r ws ys h c).2⟩
theorem point_13_5 : Realized 13 5 207 16 7 [13, 13, 13, 13, 13, 13, 12, 12, 12, 12, 12, 12] [8, 9, 10, 11, 12] ∧
    ∀ v b r ws ys, Full 13 5 v ws ys r → v ≤ 13*b → 207 ≤ v ∧ 16 ≤ b := by
  exact ⟨attain 13 4 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 13 4 v b r ws ys h c).2⟩
theorem point_13_6 : Realized 13 6 309 24 11 [18, 18, 18, 18, 18, 18, 18, 17, 17, 17, 17, 17] [12, 13, 14, 15, 16, 17] ∧
    ∀ v b r ws ys, Full 13 6 v ws ys r → v ≤ 13*b → 309 ≤ v ∧ 24 ≤ b := by
  exact ⟨attain 13 5 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 13 5 v b r ws ys h c).2⟩
theorem point_13_7 : Realized 13 7 440 34 16 [24, 24, 24, 24, 24, 24, 24, 24, 23, 23, 23, 23] [17, 18, 19, 20, 21, 22, 23] ∧
    ∀ v b r ws ys, Full 13 7 v ws ys r → v ≤ 13*b → 440 ≤ v ∧ 34 ≤ b := by
  exact ⟨attain 13 6 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 13 6 v b r ws ys h c).2⟩
theorem point_13_8 : Realized 13 8 645 50 24 [33, 33, 33, 33, 33, 33, 33, 33, 33, 32, 32, 32] [25, 26, 27, 28, 29, 30, 31, 32] ∧
    ∀ v b r ws ys, Full 13 8 v ws ys r → v ≤ 13*b → 645 ≤ v ∧ 50 ≤ b := by
  exact ⟨attain 13 7 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 13 7 v b r ws ys h c).2⟩
theorem point_13_9 : Realized 13 9 933 72 35 [45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 44, 44] [36, 37, 38, 39, 40, 41, 42, 43, 44] ∧
    ∀ v b r ws ys, Full 13 9 v ws ys r → v ≤ 13*b → 933 ≤ v ∧ 72 ≤ b := by
  exact ⟨attain 13 8 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 13 8 v b r ws ys h c).2⟩
theorem point_13_10 : Realized 13 10 1428 110 54 [65, 65, 65, 65, 65, 65, 65, 65, 65, 65, 65, 64] [55, 56, 57, 58, 59, 60, 61, 62, 63, 64] ∧
    ∀ v b r ws ys, Full 13 10 v ws ys r → v ≤ 13*b → 1428 ≤ v ∧ 110 ≤ b := by
  exact ⟨attain 13 9 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 13 9 v b r ws ys h c).2⟩
theorem point_13_11 : Realized 13 11 2442 188 93 [105, 105, 105, 105, 105, 105, 105, 105, 105, 105, 105, 105] [94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104] ∧
    ∀ v b r ws ys, Full 13 11 v ws ys r → v ≤ 13*b → 2442 ≤ v ∧ 188 ≤ b := by
  exact ⟨attain 13 10 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 13 10 v b r ws ys h c).2⟩
theorem point_13_12 : Realized 13 12 5485 422 210 [224, 223, 223, 223, 223, 223, 223, 223, 223, 223, 223, 223] [211, 212, 213, 214, 215, 216, 217, 218, 219, 220, 221, 222] ∧
    ∀ v b r ws ys, Full 13 12 v ws ys r → v ≤ 13*b → 5485 ≤ v ∧ 422 ≤ b := by
  exact ⟨attain 13 11 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 13 11 v b r ws ys h c).2⟩
theorem point_13_13 (v r : Nat) (ws : List Block) (ys : List Nat) : ¬ Full 13 13 v ws ys r := by
  intro h; have u := (@bound 13 12 v r ws ys h).1; omega
theorem point_14_2 : Realized 14 2 48 4 1 [4, 4, 4, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3] [2, 3] ∧
    ∀ v b r ws ys, Full 14 2 v ws ys r → v ≤ 14*b → 48 ≤ v ∧ 4 ≤ b := by
  exact ⟨attain 14 1 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 14 1 v b r ws ys h c).2⟩
theorem point_14_3 : Realized 14 3 83 6 2 [6, 6, 6, 6, 5, 5, 5, 5, 5, 5, 5, 5, 5] [3, 4, 5] ∧
    ∀ v b r ws ys, Full 14 3 v ws ys r → v ≤ 14*b → 83 ≤ v ∧ 6 ≤ b := by
  exact ⟨attain 14 2 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 14 2 v b r ws ys h c).2⟩
theorem point_14_4 : Realized 14 4 139 10 4 [9, 9, 9, 9, 9, 8, 8, 8, 8, 8, 8, 8, 8] [5, 6, 7, 8] ∧
    ∀ v b r ws ys, Full 14 4 v ws ys r → v ≤ 14*b → 139 ≤ v ∧ 10 ≤ b := by
  exact ⟨attain 14 3 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 14 3 v b r ws ys h c).2⟩
theorem point_14_5 : Realized 14 5 219 16 7 [13, 13, 13, 13, 13, 13, 12, 12, 12, 12, 12, 12, 12] [8, 9, 10, 11, 12] ∧
    ∀ v b r ws ys, Full 14 5 v ws ys r → v ≤ 14*b → 219 ≤ v ∧ 16 ≤ b := by
  exact ⟨attain 14 4 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 14 4 v b r ws ys h c).2⟩
theorem point_14_6 : Realized 14 6 306 22 10 [17, 17, 17, 17, 17, 17, 17, 16, 16, 16, 16, 16, 16] [11, 12, 13, 14, 15, 16] ∧
    ∀ v b r ws ys, Full 14 6 v ws ys r → v ≤ 14*b → 306 ≤ v ∧ 22 ≤ b := by
  exact ⟨attain 14 5 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 14 5 v b r ws ys h c).2⟩
theorem point_14_7 : Realized 14 7 442 32 15 [23, 23, 23, 23, 23, 23, 23, 23, 22, 22, 22, 22, 22] [16, 17, 18, 19, 20, 21, 22] ∧
    ∀ v b r ws ys, Full 14 7 v ws ys r → v ≤ 14*b → 442 ≤ v ∧ 32 ≤ b := by
  exact ⟨attain 14 6 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 14 6 v b r ws ys h c).2⟩
theorem point_14_8 : Realized 14 8 611 44 21 [30, 30, 30, 30, 30, 30, 30, 30, 30, 29, 29, 29, 29] [22, 23, 24, 25, 26, 27, 28, 29] ∧
    ∀ v b r ws ys, Full 14 8 v ws ys r → v ≤ 14*b → 611 ≤ v ∧ 44 ≤ b := by
  exact ⟨attain 14 7 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 14 7 v b r ws ys h c).2⟩
theorem point_14_9 : Realized 14 9 839 60 29 [39, 39, 39, 39, 39, 39, 39, 39, 39, 39, 38, 38, 38] [30, 31, 32, 33, 34, 35, 36, 37, 38] ∧
    ∀ v b r ws ys, Full 14 9 v ws ys r → v ≤ 14*b → 839 ≤ v ∧ 60 ≤ b := by
  exact ⟨attain 14 8 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 14 8 v b r ws ys h c).2⟩
theorem point_14_10 : Realized 14 10 1228 88 43 [54, 54, 54, 54, 54, 54, 54, 54, 54, 54, 54, 53, 53] [44, 45, 46, 47, 48, 49, 50, 51, 52, 53] ∧
    ∀ v b r ws ys, Full 14 10 v ws ys r → v ≤ 14*b → 1228 ≤ v ∧ 88 ≤ b := by
  exact ⟨attain 14 9 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 14 9 v b r ws ys h c).2⟩
theorem point_14_11 : Realized 14 11 1846 132 65 [77, 77, 77, 77, 77, 77, 77, 77, 77, 77, 77, 77, 76] [66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76] ∧
    ∀ v b r ws ys, Full 14 11 v ws ys r → v ≤ 14*b → 1846 ≤ v ∧ 132 ≤ b := by
  exact ⟨attain 14 10 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 14 10 v b r ws ys h c).2⟩
theorem point_14_12 : Realized 14 12 3107 222 110 [123, 123, 123, 123, 123, 123, 123, 123, 123, 123, 123, 123, 123] [111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122] ∧
    ∀ v b r ws ys, Full 14 12 v ws ys r → v ≤ 14*b → 3107 ≤ v ∧ 222 ≤ b := by
  exact ⟨attain 14 11 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 14 11 v b r ws ys h c).2⟩
theorem point_14_13 : Realized 14 13 6943 496 247 [262, 261, 261, 261, 261, 261, 261, 261, 261, 261, 261, 261, 261] [248, 249, 250, 251, 252, 253, 254, 255, 256, 257, 258, 259, 260] ∧
    ∀ v b r ws ys, Full 14 13 v ws ys r → v ≤ 14*b → 6943 ≤ v ∧ 496 ≤ b := by
  exact ⟨attain 14 12 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 14 12 v b r ws ys h c).2⟩
theorem point_14_14 (v r : Nat) (ws : List Block) (ys : List Nat) : ¬ Full 14 14 v ws ys r := by
  intro h; have u := (@bound 14 13 v r ws ys h).1; omega
theorem point_15_2 : Realized 15 2 51 4 1 [4, 4, 4, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3] [2, 3] ∧
    ∀ v b r ws ys, Full 15 2 v ws ys r → v ≤ 15*b → 51 ≤ v ∧ 4 ≤ b := by
  exact ⟨attain 15 1 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 15 1 v b r ws ys h c).2⟩
theorem point_15_3 : Realized 15 3 88 6 2 [6, 6, 6, 6, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5] [3, 4, 5] ∧
    ∀ v b r ws ys, Full 15 3 v ws ys r → v ≤ 15*b → 88 ≤ v ∧ 6 ≤ b := by
  exact ⟨attain 15 2 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 15 2 v b r ws ys h c).2⟩
theorem point_15_4 : Realized 15 4 147 10 4 [9, 9, 9, 9, 9, 8, 8, 8, 8, 8, 8, 8, 8, 8] [5, 6, 7, 8] ∧
    ∀ v b r ws ys, Full 15 4 v ws ys r → v ≤ 15*b → 147 ≤ v ∧ 10 ≤ b := by
  exact ⟨attain 15 3 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 15 3 v b r ws ys h c).2⟩
theorem point_15_5 : Realized 15 5 231 16 7 [13, 13, 13, 13, 13, 13, 12, 12, 12, 12, 12, 12, 12, 12] [8, 9, 10, 11, 12] ∧
    ∀ v b r ws ys, Full 15 5 v ws ys r → v ≤ 15*b → 231 ≤ v ∧ 16 ≤ b := by
  exact ⟨attain 15 4 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 15 4 v b r ws ys h c).2⟩
theorem point_15_6 : Realized 15 6 322 22 10 [17, 17, 17, 17, 17, 17, 17, 16, 16, 16, 16, 16, 16, 16] [11, 12, 13, 14, 15, 16] ∧
    ∀ v b r ws ys, Full 15 6 v ws ys r → v ≤ 15*b → 322 ≤ v ∧ 22 ≤ b := by
  exact ⟨attain 15 5 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 15 5 v b r ws ys h c).2⟩
theorem point_15_7 : Realized 15 7 442 30 14 [22, 22, 22, 22, 22, 22, 22, 22, 21, 21, 21, 21, 21, 21] [15, 16, 17, 18, 19, 20, 21] ∧
    ∀ v b r ws ys, Full 15 7 v ws ys r → v ≤ 15*b → 442 ≤ v ∧ 30 ≤ b := by
  exact ⟨attain 15 6 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 15 6 v b r ws ys h c).2⟩
theorem point_15_8 : Realized 15 8 594 40 19 [28, 28, 28, 28, 28, 28, 28, 28, 28, 27, 27, 27, 27, 27] [20, 21, 22, 23, 24, 25, 26, 27] ∧
    ∀ v b r ws ys, Full 15 8 v ws ys r → v ≤ 15*b → 594 ≤ v ∧ 40 ≤ b := by
  exact ⟨attain 15 7 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 15 7 v b r ws ys h c).2⟩
theorem point_15_9 : Realized 15 9 805 54 26 [36, 36, 36, 36, 36, 36, 36, 36, 36, 36, 35, 35, 35, 35] [27, 28, 29, 30, 31, 32, 33, 34, 35] ∧
    ∀ v b r ws ys, Full 15 9 v ws ys r → v ≤ 15*b → 805 ≤ v ∧ 54 ≤ b := by
  exact ⟨attain 15 8 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 15 8 v b r ws ys h c).2⟩
theorem point_15_10 : Realized 15 10 1106 74 36 [47, 47, 47, 47, 47, 47, 47, 47, 47, 47, 47, 46, 46, 46] [37, 38, 39, 40, 41, 42, 43, 44, 45, 46] ∧
    ∀ v b r ws ys, Full 15 10 v ws ys r → v ≤ 15*b → 1106 ≤ v ∧ 74 ≤ b := by
  exact ⟨attain 15 9 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 15 9 v b r ws ys h c).2⟩
theorem point_15_11 : Realized 15 11 1558 104 51 [63, 63, 63, 63, 63, 63, 63, 63, 63, 63, 63, 63, 62, 62] [52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62] ∧
    ∀ v b r ws ys, Full 15 11 v ws ys r → v ≤ 15*b → 1558 ≤ v ∧ 104 ≤ b := by
  exact ⟨attain 15 10 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 15 10 v b r ws ys h c).2⟩
theorem point_15_12 : Realized 15 12 2338 156 77 [90, 90, 90, 90, 90, 90, 90, 90, 90, 90, 90, 90, 90, 89] [78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89] ∧
    ∀ v b r ws ys, Full 15 12 v ws ys r → v ≤ 15*b → 2338 ≤ v ∧ 156 ≤ b := by
  exact ⟨attain 15 11 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 15 11 v b r ws ys h c).2⟩
theorem point_15_13 : Realized 15 13 3899 260 129 [143, 143, 143, 143, 143, 143, 143, 143, 143, 143, 143, 143, 143, 143] [130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142] ∧
    ∀ v b r ws ys, Full 15 13 v ws ys r → v ≤ 15*b → 3899 ≤ v ∧ 260 ≤ b := by
  exact ⟨attain 15 12 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 15 12 v b r ws ys h c).2⟩
theorem point_15_14 : Realized 15 14 8639 576 287 [303, 302, 302, 302, 302, 302, 302, 302, 302, 302, 302, 302, 302, 302] [288, 289, 290, 291, 292, 293, 294, 295, 296, 297, 298, 299, 300, 301] ∧
    ∀ v b r ws ys, Full 15 14 v ws ys r → v ≤ 15*b → 8639 ≤ v ∧ 576 ≤ b := by
  exact ⟨attain 15 13 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 15 13 v b r ws ys h c).2⟩
theorem point_15_15 (v r : Nat) (ws : List Block) (ys : List Nat) : ¬ Full 15 15 v ws ys r := by
  intro h; have u := (@bound 15 14 v r ws ys h).1; omega
theorem point_16_2 : Realized 16 2 54 4 1 [4, 4, 4, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3] [2, 3] ∧
    ∀ v b r ws ys, Full 16 2 v ws ys r → v ≤ 16*b → 54 ≤ v ∧ 4 ≤ b := by
  exact ⟨attain 16 1 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 16 1 v b r ws ys h c).2⟩
theorem point_16_3 : Realized 16 3 93 6 2 [6, 6, 6, 6, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5] [3, 4, 5] ∧
    ∀ v b r ws ys, Full 16 3 v ws ys r → v ≤ 16*b → 93 ≤ v ∧ 6 ≤ b := by
  exact ⟨attain 16 2 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 16 2 v b r ws ys h c).2⟩
theorem point_16_4 : Realized 16 4 155 10 4 [9, 9, 9, 9, 9, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8] [5, 6, 7, 8] ∧
    ∀ v b r ws ys, Full 16 4 v ws ys r → v ≤ 16*b → 155 ≤ v ∧ 10 ≤ b := by
  exact ⟨attain 16 3 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 16 3 v b r ws ys h c).2⟩
theorem point_16_5 : Realized 16 5 222 14 6 [12, 12, 12, 12, 12, 12, 11, 11, 11, 11, 11, 11, 11, 11, 11] [7, 8, 9, 10, 11] ∧
    ∀ v b r ws ys, Full 16 5 v ws ys r → v ≤ 16*b → 222 ≤ v ∧ 14 ≤ b := by
  exact ⟨attain 16 4 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 16 4 v b r ws ys h c).2⟩
theorem point_16_6 : Realized 16 6 316 20 9 [16, 16, 16, 16, 16, 16, 16, 15, 15, 15, 15, 15, 15, 15, 15] [10, 11, 12, 13, 14, 15] ∧
    ∀ v b r ws ys, Full 16 6 v ws ys r → v ≤ 16*b → 316 ≤ v ∧ 20 ≤ b := by
  exact ⟨attain 16 5 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 16 5 v b r ws ys h c).2⟩
theorem point_16_7 : Realized 16 7 440 28 13 [21, 21, 21, 21, 21, 21, 21, 21, 20, 20, 20, 20, 20, 20, 20] [14, 15, 16, 17, 18, 19, 20] ∧
    ∀ v b r ws ys, Full 16 7 v ws ys r → v ≤ 16*b → 440 ≤ v ∧ 28 ≤ b := by
  exact ⟨attain 16 6 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 16 6 v b r ws ys h c).2⟩
theorem point_16_8 : Realized 16 8 573 36 17 [26, 26, 26, 26, 26, 26, 26, 26, 26, 25, 25, 25, 25, 25, 25] [18, 19, 20, 21, 22, 23, 24, 25] ∧
    ∀ v b r ws ys, Full 16 8 v ws ys r → v ≤ 16*b → 573 ≤ v ∧ 36 ≤ b := by
  exact ⟨attain 16 7 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 16 7 v b r ws ys h c).2⟩
theorem point_16_9 : Realized 16 9 765 48 23 [33, 33, 33, 33, 33, 33, 33, 33, 33, 33, 32, 32, 32, 32, 32] [24, 25, 26, 27, 28, 29, 30, 31, 32] ∧
    ∀ v b r ws ys, Full 16 9 v ws ys r → v ≤ 16*b → 765 ≤ v ∧ 48 ≤ b := by
  exact ⟨attain 16 8 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 16 8 v b r ws ys h c).2⟩
theorem point_16_10 : Realized 16 10 1022 64 31 [42, 42, 42, 42, 42, 42, 42, 42, 42, 42, 42, 41, 41, 41, 41] [32, 33, 34, 35, 36, 37, 38, 39, 40, 41] ∧
    ∀ v b r ws ys, Full 16 10 v ws ys r → v ≤ 16*b → 1022 ≤ v ∧ 64 ≤ b := by
  exact ⟨attain 16 9 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 16 9 v b r ws ys h c).2⟩
theorem point_16_11 : Realized 16 11 1404 88 43 [55, 55, 55, 55, 55, 55, 55, 55, 55, 55, 55, 55, 54, 54, 54] [44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54] ∧
    ∀ v b r ws ys, Full 16 11 v ws ys r → v ≤ 16*b → 1404 ≤ v ∧ 88 ≤ b := by
  exact ⟨attain 16 10 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 16 10 v b r ws ys h c).2⟩
theorem point_16_12 : Realized 16 12 1951 122 60 [73, 73, 73, 73, 73, 73, 73, 73, 73, 73, 73, 73, 73, 72, 72] [61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72] ∧
    ∀ v b r ws ys, Full 16 12 v ws ys r → v ≤ 16*b → 1951 ≤ v ∧ 122 ≤ b := by
  exact ⟨attain 16 11 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 16 11 v b r ws ys h c).2⟩
theorem point_16_13 : Realized 16 13 2910 182 90 [104, 104, 104, 104, 104, 104, 104, 104, 104, 104, 104, 104, 104, 104, 103] [91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103] ∧
    ∀ v b r ws ys, Full 16 13 v ws ys r → v ≤ 16*b → 2910 ≤ v ∧ 182 ≤ b := by
  exact ⟨attain 16 12 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 16 12 v b r ws ys h c).2⟩
theorem point_16_14 : Realized 16 14 4830 302 150 [165, 165, 165, 165, 165, 165, 165, 165, 165, 165, 165, 165, 165, 165, 165] [151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164] ∧
    ∀ v b r ws ys, Full 16 14 v ws ys r → v ≤ 16*b → 4830 ≤ v ∧ 302 ≤ b := by
  exact ⟨attain 16 13 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 16 13 v b r ws ys h c).2⟩
theorem point_16_15 : Realized 16 15 10591 662 330 [347, 346, 346, 346, 346, 346, 346, 346, 346, 346, 346, 346, 346, 346, 346] [331, 332, 333, 334, 335, 336, 337, 338, 339, 340, 341, 342, 343, 344, 345] ∧
    ∀ v b r ws ys, Full 16 15 v ws ys r → v ≤ 16*b → 10591 ≤ v ∧ 662 ≤ b := by
  exact ⟨attain 16 14 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 16 14 v b r ws ys h c).2⟩
theorem point_16_16 (v r : Nat) (ws : List Block) (ys : List Nat) : ¬ Full 16 16 v ws ys r := by
  intro h; have u := (@bound 16 15 v r ws ys h).1; omega
theorem point_17_2 : Realized 17 2 57 4 1 [4, 4, 4, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3] [2, 3] ∧
    ∀ v b r ws ys, Full 17 2 v ws ys r → v ≤ 17*b → 57 ≤ v ∧ 4 ≤ b := by
  exact ⟨attain 17 1 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 17 1 v b r ws ys h c).2⟩
theorem point_17_3 : Realized 17 3 98 6 2 [6, 6, 6, 6, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5] [3, 4, 5] ∧
    ∀ v b r ws ys, Full 17 3 v ws ys r → v ≤ 17*b → 98 ≤ v ∧ 6 ≤ b := by
  exact ⟨attain 17 2 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 17 2 v b r ws ys h c).2⟩
theorem point_17_4 : Realized 17 4 163 10 4 [9, 9, 9, 9, 9, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8] [5, 6, 7, 8] ∧
    ∀ v b r ws ys, Full 17 4 v ws ys r → v ≤ 17*b → 163 ≤ v ∧ 10 ≤ b := by
  exact ⟨attain 17 3 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 17 3 v b r ws ys h c).2⟩
theorem point_17_5 : Realized 17 5 233 14 6 [12, 12, 12, 12, 12, 12, 11, 11, 11, 11, 11, 11, 11, 11, 11, 11] [7, 8, 9, 10, 11] ∧
    ∀ v b r ws ys, Full 17 5 v ws ys r → v ≤ 17*b → 233 ≤ v ∧ 14 ≤ b := by
  exact ⟨attain 17 4 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 17 4 v b r ws ys h c).2⟩
theorem point_17_6 : Realized 17 6 331 20 9 [16, 16, 16, 16, 16, 16, 16, 15, 15, 15, 15, 15, 15, 15, 15, 15] [10, 11, 12, 13, 14, 15] ∧
    ∀ v b r ws ys, Full 17 6 v ws ys r → v ≤ 17*b → 331 ≤ v ∧ 20 ≤ b := by
  exact ⟨attain 17 5 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 17 5 v b r ws ys h c).2⟩
theorem point_17_7 : Realized 17 7 436 26 12 [20, 20, 20, 20, 20, 20, 20, 20, 19, 19, 19, 19, 19, 19, 19, 19] [13, 14, 15, 16, 17, 18, 19] ∧
    ∀ v b r ws ys, Full 17 7 v ws ys r → v ≤ 17*b → 436 ≤ v ∧ 26 ≤ b := by
  exact ⟨attain 17 6 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 17 6 v b r ws ys h c).2⟩
theorem point_17_8 : Realized 17 8 573 34 16 [25, 25, 25, 25, 25, 25, 25, 25, 25, 24, 24, 24, 24, 24, 24, 24] [17, 18, 19, 20, 21, 22, 23, 24] ∧
    ∀ v b r ws ys, Full 17 8 v ws ys r → v ≤ 17*b → 573 ≤ v ∧ 34 ≤ b := by
  exact ⟨attain 17 7 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 17 7 v b r ws ys h c).2⟩
theorem point_17_9 : Realized 17 9 745 44 21 [31, 31, 31, 31, 31, 31, 31, 31, 31, 31, 30, 30, 30, 30, 30, 30] [22, 23, 24, 25, 26, 27, 28, 29, 30] ∧
    ∀ v b r ws ys, Full 17 9 v ws ys r → v ≤ 17*b → 745 ≤ v ∧ 44 ≤ b := by
  exact ⟨attain 17 8 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 17 8 v b r ws ys h c).2⟩
theorem point_17_10 : Realized 17 10 982 58 28 [39, 39, 39, 39, 39, 39, 39, 39, 39, 39, 39, 38, 38, 38, 38, 38] [29, 30, 31, 32, 33, 34, 35, 36, 37, 38] ∧
    ∀ v b r ws ys, Full 17 10 v ws ys r → v ≤ 17*b → 982 ≤ v ∧ 58 ≤ b := by
  exact ⟨attain 17 9 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 17 9 v b r ws ys h c).2⟩
theorem point_17_11 : Realized 17 11 1290 76 37 [49, 49, 49, 49, 49, 49, 49, 49, 49, 49, 49, 49, 48, 48, 48, 48] [38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48] ∧
    ∀ v b r ws ys, Full 17 11 v ws ys r → v ≤ 17*b → 1290 ≤ v ∧ 76 ≤ b := by
  exact ⟨attain 17 10 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 17 10 v b r ws ys h c).2⟩
theorem point_17_12 : Realized 17 12 1733 102 50 [63, 63, 63, 63, 63, 63, 63, 63, 63, 63, 63, 63, 63, 62, 62, 62] [51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62] ∧
    ∀ v b r ws ys, Full 17 12 v ws ys r → v ≤ 17*b → 1733 ≤ v ∧ 102 ≤ b := by
  exact ⟨attain 17 11 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 17 11 v b r ws ys h c).2⟩
theorem point_17_13 : Realized 17 13 2413 142 70 [84, 84, 84, 84, 84, 84, 84, 84, 84, 84, 84, 84, 84, 84, 83, 83] [71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83] ∧
    ∀ v b r ws ys, Full 17 13 v ws ys r → v ≤ 17*b → 2413 ≤ v ∧ 142 ≤ b := by
  exact ⟨attain 17 12 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 17 12 v b r ws ys h c).2⟩
theorem point_17_14 : Realized 17 14 3568 210 104 [119, 119, 119, 119, 119, 119, 119, 119, 119, 119, 119, 119, 119, 119, 119, 118] [105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118] ∧
    ∀ v b r ws ys, Full 17 14 v ws ys r → v ≤ 17*b → 3568 ≤ v ∧ 210 ≤ b := by
  exact ⟨attain 17 13 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 17 13 v b r ws ys h c).2⟩
theorem point_17_15 : Realized 17 15 5880 346 172 [188, 188, 188, 188, 188, 188, 188, 188, 188, 188, 188, 188, 188, 188, 188, 188] [173, 174, 175, 176, 177, 178, 179, 180, 181, 182, 183, 184, 185, 186, 187] ∧
    ∀ v b r ws ys, Full 17 15 v ws ys r → v ≤ 17*b → 5880 ≤ v ∧ 346 ≤ b := by
  exact ⟨attain 17 14 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 17 14 v b r ws ys h c).2⟩
theorem point_17_16 : Realized 17 16 12817 754 376 [394, 393, 393, 393, 393, 393, 393, 393, 393, 393, 393, 393, 393, 393, 393, 393] [377, 378, 379, 380, 381, 382, 383, 384, 385, 386, 387, 388, 389, 390, 391, 392] ∧
    ∀ v b r ws ys, Full 17 16 v ws ys r → v ≤ 17*b → 12817 ≤ v ∧ 754 ≤ b := by
  exact ⟨attain 17 15 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 17 15 v b r ws ys h c).2⟩
theorem point_17_17 (v r : Nat) (ws : List Block) (ys : List Nat) : ¬ Full 17 17 v ws ys r := by
  intro h; have u := (@bound 17 16 v r ws ys h).1; omega
theorem point_20_2 : Realized 20 2 66 4 1 [4, 4, 4, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3] [2, 3] ∧
    ∀ v b r ws ys, Full 20 2 v ws ys r → v ≤ 20*b → 66 ≤ v ∧ 4 ≤ b := by
  exact ⟨attain 20 1 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 20 1 v b r ws ys h c).2⟩
theorem point_20_3 : Realized 20 3 113 6 2 [6, 6, 6, 6, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5] [3, 4, 5] ∧
    ∀ v b r ws ys, Full 20 3 v ws ys r → v ≤ 20*b → 113 ≤ v ∧ 6 ≤ b := by
  exact ⟨attain 20 2 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 20 2 v b r ws ys h c).2⟩
theorem point_20_4 : Realized 20 4 187 10 4 [9, 9, 9, 9, 9, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8] [5, 6, 7, 8] ∧
    ∀ v b r ws ys, Full 20 4 v ws ys r → v ≤ 20*b → 187 ≤ v ∧ 10 ≤ b := by
  exact ⟨attain 20 3 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 20 3 v b r ws ys h c).2⟩
theorem point_20_5 : Realized 20 5 266 14 6 [12, 12, 12, 12, 12, 12, 11, 11, 11, 11, 11, 11, 11, 11, 11, 11, 11, 11, 11] [7, 8, 9, 10, 11] ∧
    ∀ v b r ws ys, Full 20 5 v ws ys r → v ≤ 20*b → 266 ≤ v ∧ 14 ≤ b := by
  exact ⟨attain 20 4 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 20 4 v b r ws ys h c).2⟩
theorem point_20_6 : Realized 20 6 350 18 8 [15, 15, 15, 15, 15, 15, 15, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14] [9, 10, 11, 12, 13, 14] ∧
    ∀ v b r ws ys, Full 20 6 v ws ys r → v ≤ 20*b → 350 ≤ v ∧ 18 ≤ b := by
  exact ⟨attain 20 5 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 20 5 v b r ws ys h c).2⟩
theorem point_20_7 : Realized 20 7 439 22 10 [18, 18, 18, 18, 18, 18, 18, 18, 17, 17, 17, 17, 17, 17, 17, 17, 17, 17, 17] [11, 12, 13, 14, 15, 16, 17] ∧
    ∀ v b r ws ys, Full 20 7 v ws ys r → v ≤ 20*b → 439 ≤ v ∧ 22 ≤ b := by
  exact ⟨attain 20 6 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 20 6 v b r ws ys h c).2⟩
theorem point_20_8 : Realized 20 8 589 30 14 [23, 23, 23, 23, 23, 23, 23, 23, 23, 22, 22, 22, 22, 22, 22, 22, 22, 22, 22] [15, 16, 17, 18, 19, 20, 21, 22] ∧
    ∀ v b r ws ys, Full 20 8 v ws ys r → v ≤ 20*b → 589 ≤ v ∧ 30 ≤ b := by
  exact ⟨attain 20 7 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 20 7 v b r ws ys h c).2⟩
theorem point_20_9 : Realized 20 9 719 36 17 [27, 27, 27, 27, 27, 27, 27, 27, 27, 27, 26, 26, 26, 26, 26, 26, 26, 26, 26] [18, 19, 20, 21, 22, 23, 24, 25, 26] ∧
    ∀ v b r ws ys, Full 20 9 v ws ys r → v ≤ 20*b → 719 ≤ v ∧ 36 ≤ b := by
  exact ⟨attain 20 8 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 20 8 v b r ws ys h c).2⟩
theorem point_20_10 : Realized 20 10 916 46 22 [33, 33, 33, 33, 33, 33, 33, 33, 33, 33, 33, 32, 32, 32, 32, 32, 32, 32, 32] [23, 24, 25, 26, 27, 28, 29, 30, 31, 32] ∧
    ∀ v b r ws ys, Full 20 10 v ws ys r → v ≤ 20*b → 916 ≤ v ∧ 46 ≤ b := by
  exact ⟨attain 20 9 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 20 9 v b r ws ys h c).2⟩
theorem point_20_11 : Realized 20 11 1155 58 28 [40, 40, 40, 40, 40, 40, 40, 40, 40, 40, 40, 40, 39, 39, 39, 39, 39, 39, 39] [29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39] ∧
    ∀ v b r ws ys, Full 20 11 v ws ys r → v ≤ 20*b → 1155 ≤ v ∧ 58 ≤ b := by
  exact ⟨attain 20 10 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 20 10 v b r ws ys h c).2⟩
theorem point_20_12 : Realized 20 12 1439 72 35 [48, 48, 48, 48, 48, 48, 48, 48, 48, 48, 48, 48, 48, 47, 47, 47, 47, 47, 47] [36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47] ∧
    ∀ v b r ws ys, Full 20 12 v ws ys r → v ≤ 20*b → 1439 ≤ v ∧ 72 ≤ b := by
  exact ⟨attain 20 11 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 20 11 v b r ws ys h c).2⟩
theorem point_20_13 : Realized 20 13 1837 92 45 [59, 59, 59, 59, 59, 59, 59, 59, 59, 59, 59, 59, 59, 59, 58, 58, 58, 58, 58] [46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58] ∧
    ∀ v b r ws ys, Full 20 13 v ws ys r → v ≤ 20*b → 1837 ≤ v ∧ 92 ≤ b := by
  exact ⟨attain 20 12 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 20 12 v b r ws ys h c).2⟩
theorem point_20_14 : Realized 20 14 2358 118 58 [73, 73, 73, 73, 73, 73, 73, 73, 73, 73, 73, 73, 73, 73, 73, 72, 72, 72, 72] [59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72] ∧
    ∀ v b r ws ys, Full 20 14 v ws ys r → v ≤ 20*b → 2358 ≤ v ∧ 118 ≤ b := by
  exact ⟨attain 20 13 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 20 13 v b r ws ys h c).2⟩
theorem point_20_15 : Realized 20 15 3116 156 77 [93, 93, 93, 93, 93, 93, 93, 93, 93, 93, 93, 93, 93, 93, 93, 93, 92, 92, 92] [78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92] ∧
    ∀ v b r ws ys, Full 20 15 v ws ys r → v ≤ 20*b → 3116 ≤ v ∧ 156 ≤ b := by
  exact ⟨attain 20 14 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 20 14 v b r ws ys h c).2⟩
theorem point_20_16 : Realized 20 16 4237 212 105 [122, 122, 122, 122, 122, 122, 122, 122, 122, 122, 122, 122, 122, 122, 122, 122, 122, 121, 121] [106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121] ∧
    ∀ v b r ws ys, Full 20 16 v ws ys r → v ≤ 20*b → 4237 ≤ v ∧ 212 ≤ b := by
  exact ⟨attain 20 15 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 20 15 v b r ws ys h c).2⟩
theorem point_20_17 : Realized 20 17 6118 306 152 [170, 170, 170, 170, 170, 170, 170, 170, 170, 170, 170, 170, 170, 170, 170, 170, 170, 170, 169] [153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168, 169] ∧
    ∀ v b r ws ys, Full 20 17 v ws ys r → v ≤ 20*b → 6118 ≤ v ∧ 306 ≤ b := by
  exact ⟨attain 20 16 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 20 16 v b r ws ys h c).2⟩
theorem point_20_18 : Realized 20 18 9918 496 247 [266, 266, 266, 266, 266, 266, 266, 266, 266, 266, 266, 266, 266, 266, 266, 266, 266, 266, 266] [248, 249, 250, 251, 252, 253, 254, 255, 256, 257, 258, 259, 260, 261, 262, 263, 264, 265] ∧
    ∀ v b r ws ys, Full 20 18 v ws ys r → v ≤ 20*b → 9918 ≤ v ∧ 496 ≤ b := by
  exact ⟨attain 20 17 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 20 17 v b r ws ys h c).2⟩
theorem point_20_19 : Realized 20 19 21319 1066 532 [553, 552, 552, 552, 552, 552, 552, 552, 552, 552, 552, 552, 552, 552, 552, 552, 552, 552, 552] [533, 534, 535, 536, 537, 538, 539, 540, 541, 542, 543, 544, 545, 546, 547, 548, 549, 550, 551] ∧
    ∀ v b r ws ys, Full 20 19 v ws ys r → v ≤ 20*b → 21319 ≤ v ∧ 1066 ≤ b := by
  exact ⟨attain 20 18 (by decide) (by decide),
    fun v b r ws ys h c => (@optimum 20 18 v b r ws ys h c).2⟩
theorem point_20_20 (v r : Nat) (ws : List Block) (ys : List Nat) : ¬ Full 20 20 v ws ys r := by
  intro h; have u := (@bound 20 19 v r ws ys h).1; omega
#print axioms point_7_2
#print axioms point_20_19
#print axioms point_20_20
