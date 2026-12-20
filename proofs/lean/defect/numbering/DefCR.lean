-- proof-id: pf-d4787a81bcb4
import NatCore
import NatData
/-! Defect theorems for `cr` (check national, 17 Dec 2026): each exception of a national theorem in a
candidate class, with its witness. Statements are about the extracted labels / dates (see defects/cr.jsonl for spans). -/
namespace National.DefCR
open National Juris
open scoped National.Data
set_option maxRecDepth 100000
set_option maxHeartbeats 0
set_option Elab.async false

theorem art_repeat_07b0062ab39d : ¬ Clean ([1,1] : List Int) ∧ doubled ([1,1] : List Int) = true ∧ ∃ l r, ([1,1] : List Int) = l ++ (1 : Int) :: (1 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_8797a310c41a : ¬ Clean ([1,1,2,3,4] : List Int) ∧ doubled ([1,1,2,3,4] : List Int) = true ∧ ∃ l r, ([1,1,2,3,4] : List Int) = l ++ (1 : Int) :: (1 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_335e448ba976 : ¬ Clean ([1,1,2] : List Int) ∧ doubled ([1,1,2] : List Int) = true ∧ ∃ l r, ([1,1,2] : List Int) = l ++ (1 : Int) :: (1 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_0f331c0be674 : ¬ Clean ([1,1,2,3] : List Int) ∧ doubled ([1,1,2,3] : List Int) = true ∧ ∃ l r, ([1,1,2,3] : List Int) = l ++ (1 : Int) :: (1 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_38ccc041a6ce : ¬ Clean ([1,2,2,3,4,5,6,7,8,9,10,11,15,16,17,18,20,21,22,23,24,25,26,28,29,31,32,33,34,35] : List Int) ∧ doubled ([1,2,2,3,4,5,6,7,8,9,10,11,15,16,17,18,20,21,22,23,24,25,26,28,29,31,32,33,34,35] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6,7,8,9,10,11,15,16,17,18,20,21,22,23,24,25,26,28,29,31,32,33,34,35] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_a24c95e7b78b : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,17] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,17] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,17] : List Int) = l ++ (17 : Int) :: (17 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_f1ea56d53858 : ¬ Clean ([1,1,2,3,4,5,6,7] : List Int) ∧ doubled ([1,1,2,3,4,5,6,7] : List Int) = true ∧ ∃ l r, ([1,1,2,3,4,5,6,7] : List Int) = l ++ (1 : Int) :: (1 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_074b75db8e11 : ¬ Clean ([1,1,2,2] : List Int) ∧ doubled ([1,1,2,2] : List Int) = true ∧ ∃ l r, ([1,1,2,2] : List Int) = l ++ (1 : Int) :: (1 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_f679aa3f6565 : ¬ Clean ([1,1,2,3,4,5,6] : List Int) ∧ doubled ([1,1,2,3,4,5,6] : List Int) = true ∧ ∃ l r, ([1,1,2,3,4,5,6] : List Int) = l ++ (1 : Int) :: (1 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_bc65e915e774 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115] : List Int) = l ++ (54 : Int) :: (54 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_454521adb999 : ¬ Clean ([1,1,2,2,3,4,5,6,7,8,9,10] : List Int) ∧ doubled ([1,1,2,2,3,4,5,6,7,8,9,10] : List Int) = true ∧ ∃ l r, ([1,1,2,2,3,4,5,6,7,8,9,10] : List Int) = l ++ (1 : Int) :: (1 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_e38a46867675 : ¬ Clean ([1,1,2,3,4,5] : List Int) ∧ doubled ([1,1,2,3,4,5] : List Int) = true ∧ ∃ l r, ([1,1,2,3,4,5] : List Int) = l ++ (1 : Int) :: (1 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_b1cae0abfba1 : ¬ Clean ([1,1,2,3,25,26,27,34,72,73,74] : List Int) ∧ doubled ([1,1,2,3,25,26,27,34,72,73,74] : List Int) = true ∧ ∃ l r, ([1,1,2,3,25,26,27,34,72,73,74] : List Int) = l ++ (1 : Int) :: (1 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_873b5a2df1fc : ¬ Clean ([1,1,2,3,4,5,6,7,8,9,10,11] : List Int) ∧ doubled ([1,1,2,3,4,5,6,7,8,9,10,11] : List Int) = true ∧ ∃ l r, ([1,1,2,3,4,5,6,7,8,9,10,11] : List Int) = l ++ (1 : Int) :: (1 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_6bd0f9f35db4 : ¬ Clean ([1,2,4,5,6,7] : List Int) ∧ jumps ([1,2,4,5,6,7] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_46e2da11d25e : ¬ Clean ([1,2,3,4,6,11,12,13,14,17,19] : List Int) ∧ jumps ([1,2,3,4,6,11,12,13,14,17,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,11,12,13,14,17,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fa87ec31fee9 : ¬ Clean ([1,2,3,4,6] : List Int) ∧ jumps ([1,2,3,4,6] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_d1d9856a2d34 : ¬ Clean ([1,2,3,3,4] : List Int) ∧ doubled ([1,2,3,3,4] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_cf3a275ee2d8 : ¬ Clean ([1,2,3,4,12,13] : List Int) ∧ jumps ([1,2,3,4,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2672dcafb023 : ¬ Clean ([1,5,6] : List Int) ∧ jumps ([1,5,6] : List Int) = true ∧ ∃ l a b r, ([1,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_60453748e803 : ¬ Clean ([1,2,11,12,13,14] : List Int) ∧ jumps ([1,2,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cf9ab64fcff5 : ¬ Clean ([2,13,14,15] : List Int) ∧ jumps ([2,13,14,15] : List Int) = true ∧ ∃ l a b r, ([2,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_62c1d3f92602 : ¬ Clean ([1,2,2,3,4,5,6,7,8] : List Int) ∧ doubled ([1,2,2,3,4,5,6,7,8] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6,7,8] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_81be44b225e3 : ¬ Clean ([1,2,3,4,5,6,7,11] : List Int) ∧ jumps ([1,2,3,4,5,6,7,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cb931c6ac819 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_c55ed1907efc : ¬ Clean ([1,2,3,4,4] : List Int) ∧ doubled ([1,2,3,4,4] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_1f8e41b351ee : ¬ Clean ([1,2,3,4,5,8] : List Int) ∧ jumps ([1,2,3,4,5,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_782a0ebfba28 : ¬ Clean ([1,2,3,4,5,6,7,8,10] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_81cdc7eaec93 : ¬ Clean ([1,2,3,4,5,11] : List Int) ∧ jumps ([1,2,3,4,5,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bcdba1a14b78 : ¬ Clean ([1,2,3,4,5,6,12] : List Int) ∧ jumps ([1,2,3,4,5,6,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8ad5ab6dde4c : ¬ Clean ([1,2,3,4,5,6,7,14] : List Int) ∧ jumps ([1,2,3,4,5,6,7,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_932236ca1f9c : ¬ Clean ([1,2,3,4,15] : List Int) ∧ jumps ([1,2,3,4,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a77496c2249d : ¬ Clean ([1,2,3,4,6,7,8] : List Int) ∧ jumps ([1,2,3,4,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d4f2a86a05fd : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,40,41,42,43,44,45,46,48,49,50,51,53,54,55,56,57,58,59,60,62,63,65,66] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,40,41,42,43,44,45,46,48,49,50,51,53,54,55,56,57,58,59,60,62,63,65,66] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,40,41,42,43,44,45,46,48,49,50,51,53,54,55,56,57,58,59,60,62,63,65,66] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d55c6bc6a6d9 : ¬ Clean ([1,67,70,71,72,74,76,77,78,79,80,81,82,83,84,85,86,88,89,90,91,92,93,94,95,96,97,98,100,101,102,103,104,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122] : List Int) ∧ jumps ([1,67,70,71,72,74,76,77,78,79,80,81,82,83,84,85,86,88,89,90,91,92,93,94,95,96,97,98,100,101,102,103,104,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122] : List Int) = true ∧ ∃ l a b r, ([1,67,70,71,72,74,76,77,78,79,80,81,82,83,84,85,86,88,89,90,91,92,93,94,95,96,97,98,100,101,102,103,104,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ca3f13c4ccac : ¬ Clean ([1,2,3,4,5,6,8] : List Int) ∧ jumps ([1,2,3,4,5,6,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_594ce4a888d3 : ¬ Clean ([1,2,4] : List Int) ∧ jumps ([1,2,4] : List Int) = true ∧ ∃ l a b r, ([1,2,4] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c8e14ddea573 : ¬ Clean ([1,2,3,12] : List Int) ∧ jumps ([1,2,3,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6f194d5f5f2f : ¬ Clean ([1,2,3,5,6,7,8,10,11,12] : List Int) ∧ jumps ([1,2,3,5,6,7,8,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9b4c1d41028b : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d5ab259cc489 : ¬ Clean ([1,2,3,4,6,8] : List Int) ∧ jumps ([1,2,3,4,6,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_11a5c5ecd37f : ¬ Clean ([1,2,4,5] : List Int) ∧ jumps ([1,2,4,5] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d40430729c70 : ¬ Clean ([1,3] : List Int) ∧ jumps ([1,3] : List Int) = true ∧ ∃ l a b r, ([1,3] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1c041147e686 : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c968b9ee9b3f : ¬ Clean ([1,5,6,7] : List Int) ∧ jumps ([1,5,6,7] : List Int) = true ∧ ∃ l a b r, ([1,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bfe000c5cbbb : ¬ Clean ([1,2,3,4,5,7] : List Int) ∧ jumps ([1,2,3,4,5,7] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ce51a7ef1ef1 : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12,13] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_28f72ea92531 : ¬ Clean ([1,2,6] : List Int) ∧ jumps ([1,2,6] : List Int) = true ∧ ∃ l a b r, ([1,2,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_85edfe27704c : ¬ Clean ([1,3,4,5] : List Int) ∧ jumps ([1,3,4,5] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dcaf830ef0b5 : ¬ Clean ([1,2,4,5,6] : List Int) ∧ jumps ([1,2,4,5,6] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_38287b7a934a : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_1a409a12ec9e : ¬ Clean ([1,2,3,3,4,5,6,7] : List Int) ∧ doubled ([1,2,3,3,4,5,6,7] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,5,6,7] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_6b05d7bdc168 : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12,13,14] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7b294471e553 : ¬ Clean ([1,2,3,5,6,7,8] : List Int) ∧ jumps ([1,2,3,5,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_210e1239fb8c : ¬ Clean ([1,3,4,5,6,7] : List Int) ∧ jumps ([1,3,4,5,6,7] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e231e0bcf29f : ¬ Clean ([1,2,3,5] : List Int) ∧ jumps ([1,2,3,5] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6db17802929a : ¬ Clean ([2,15,16,17] : List Int) ∧ jumps ([2,15,16,17] : List Int) = true ∧ ∃ l a b r, ([2,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_456f99e5dc89 : ¬ Clean ([1,9,10,11,12,13,14,15,16] : List Int) ∧ jumps ([1,9,10,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,9,10,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8e92cd601413 : ¬ Clean ([2,3,4,5,6,7,8,9,11,12] : List Int) ∧ jumps ([2,3,4,5,6,7,8,9,11,12] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,6,7,8,9,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_40b07893eebc : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,18] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a1d5c41fce11 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,16,17,18,19,20,21,22,23] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,16,17,18,19,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,16,17,18,19,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_34371ea6235c : ¬ Clean ([1,2,3,5,6,7] : List Int) ∧ jumps ([1,2,3,5,6,7] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_f9f63735c252 : ¬ Clean ([1,2,3,4,5,5] : List Int) ∧ doubled ([1,2,3,4,5,5] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,5] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_b9d0a5bdd890 : ¬ Clean ([1,2,3,4,5,6,6] : List Int) ∧ doubled ([1,2,3,4,5,6,6] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,6] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_2e8a9e1d59e4 : ¬ Clean ([1,2,3,4,7] : List Int) ∧ jumps ([1,2,3,4,7] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9bd9b97021f7 : ¬ Clean ([1,2,3,4,83] : List Int) ∧ jumps ([1,2,3,4,83] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,83] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8bc33dbd835b : ¬ Clean ([1,2,3,4,5,6,9,10] : List Int) ∧ jumps ([1,2,3,4,5,6,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_d1bfee561019 : ¬ Clean ([1,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2] : List Int) ∧ doubled ([1,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2] : List Int) = true ∧ ∃ l r, ([1,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_fbe378bae719 : ¬ Clean ([0,0,0] : List Int) ∧ doubled ([0,0,0] : List Int) = true ∧ ∃ l r, ([0,0,0] : List Int) = l ++ (0 : Int) :: (0 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_b817153dca75 : ¬ Clean ([0,0,0,0,0,0] : List Int) ∧ doubled ([0,0,0,0,0,0] : List Int) = true ∧ ∃ l r, ([0,0,0,0,0,0] : List Int) = l ++ (0 : Int) :: (0 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_dc5483d88f00 : ¬ Clean ([1,2,3,4,8] : List Int) ∧ jumps ([1,2,3,4,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a1c7a1b439de : ¬ Clean ([1,2,3,4,5,6,9] : List Int) ∧ jumps ([1,2,3,4,5,6,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2a731c7a3e8d : ¬ Clean ([1,2,3,4,10] : List Int) ∧ jumps ([1,2,3,4,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a0cfa4ae874e : ¬ Clean ([1,2,11] : List Int) ∧ jumps ([1,2,11] : List Int) = true ∧ ∃ l a b r, ([1,2,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d9b1738b3e08 : ¬ Clean ([1,2,3,12,13] : List Int) ∧ jumps ([1,2,3,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fd21c4b3b61c : ¬ Clean ([1,2,14] : List Int) ∧ jumps ([1,2,14] : List Int) = true ∧ ∃ l a b r, ([1,2,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_25981125d0c2 : ¬ Clean ([1,2,3,4,15,16,17,18,19] : List Int) ∧ jumps ([1,2,3,4,15,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,15,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fff4aac3340d : ¬ Clean ([1,2,5] : List Int) ∧ jumps ([1,2,5] : List Int) = true ∧ ∃ l a b r, ([1,2,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4c0b1a2c3109 : ¬ Clean ([1,3,4,5,6,7,8,9,10] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a4ba989bb528 : ¬ Clean ([1,2,3,5,6,7,9,10] : List Int) ∧ jumps ([1,2,3,5,6,7,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_135f947de022 : ¬ Clean ([4,8] : List Int) ∧ jumps ([4,8] : List Int) = true ∧ ∃ l a b r, ([4,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_032411250725 : ¬ Clean ([1,2,3,4,5,6,11] : List Int) ∧ jumps ([1,2,3,4,5,6,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3f4eafdcc92c : ¬ Clean ([1,2,3,5,6] : List Int) ∧ jumps ([1,2,3,5,6] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_748904ad4c5c : ¬ Clean ([7,10] : List Int) ∧ jumps ([7,10] : List Int) = true ∧ ∃ l a b r, ([7,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_654c974c9054 : ¬ Clean ([1,2,2] : List Int) ∧ doubled ([1,2,2] : List Int) = true ∧ ∃ l r, ([1,2,2] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_229688a0c591 : ¬ Clean ([1,2,3,3] : List Int) ∧ doubled ([1,2,3,3] : List Int) = true ∧ ∃ l r, ([1,2,3,3] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_8a49e9358331 : ¬ Clean ([1,3,5,7,9,11,13] : List Int) ∧ jumps ([1,3,5,7,9,11,13] : List Int) = true ∧ ∃ l a b r, ([1,3,5,7,9,11,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5687d53ae257 : ¬ Clean ([1,3,5,7,9,11,13,17,21,23,25,27,29,31,33,35,37,39,41,43,45,47,49,51,53,55,57,59,61] : List Int) ∧ jumps ([1,3,5,7,9,11,13,17,21,23,25,27,29,31,33,35,37,39,41,43,45,47,49,51,53,55,57,59,61] : List Int) = true ∧ ∃ l a b r, ([1,3,5,7,9,11,13,17,21,23,25,27,29,31,33,35,37,39,41,43,45,47,49,51,53,55,57,59,61] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2fa18e1ce8e5 : ¬ Clean ([1,3,5,7,9,11,13,15,17,19,21,23,25,27,29,31,33,35,37,39,41,43,45,47,49,51,53,55,57,59,61,63,65,67] : List Int) ∧ jumps ([1,3,5,7,9,11,13,15,17,19,21,23,25,27,29,31,33,35,37,39,41,43,45,47,49,51,53,55,57,59,61,63,65,67] : List Int) = true ∧ ∃ l a b r, ([1,3,5,7,9,11,13,15,17,19,21,23,25,27,29,31,33,35,37,39,41,43,45,47,49,51,53,55,57,59,61,63,65,67] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c02b3ab02bf5 : ¬ Clean ([1,3,5,7,9,11,13,15,17,19,21,23,25,27,29,31,33,35,37,39,41,43,45,47,49,51,53,55,57,59,61] : List Int) ∧ jumps ([1,3,5,7,9,11,13,15,17,19,21,23,25,27,29,31,33,35,37,39,41,43,45,47,49,51,53,55,57,59,61] : List Int) = true ∧ ∃ l a b r, ([1,3,5,7,9,11,13,15,17,19,21,23,25,27,29,31,33,35,37,39,41,43,45,47,49,51,53,55,57,59,61] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6d76ac837b41 : ¬ Clean ([1,3,5,7,9,11,13,15,17,19,21,23,25,27] : List Int) ∧ jumps ([1,3,5,7,9,11,13,15,17,19,21,23,25,27] : List Int) = true ∧ ∃ l a b r, ([1,3,5,7,9,11,13,15,17,19,21,23,25,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5dcb12d37e87 : ¬ Clean ([1,9,10,11,12,13,14,15,16,17,18,19] : List Int) ∧ jumps ([1,9,10,11,12,13,14,15,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,9,10,11,12,13,14,15,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cc7f4616b9eb : ¬ Clean ([1,2,3,7] : List Int) ∧ jumps ([1,2,3,7] : List Int) = true ∧ ∃ l a b r, ([1,2,3,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d939b2c53b20 : ¬ Clean ([1,2,3,4,5,15,16,17,18,19] : List Int) ∧ jumps ([1,2,3,4,5,15,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,15,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cc1752014729 : ¬ Clean ([3,7] : List Int) ∧ jumps ([3,7] : List Int) = true ∧ ∃ l a b r, ([3,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_b4dac0f0bc26 : ¬ Clean ([1,2,3,4,4,5] : List Int) ∧ doubled ([1,2,3,4,4,5] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,5] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_8fc5ac4639ee : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29,30,31,32,33,34,35,36,37] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29,30,31,32,33,34,35,36,37] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29,30,31,32,33,34,35,36,37] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_710e1c77342a : ¬ Clean ([1,2,3,17] : List Int) ∧ jumps ([1,2,3,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3fc68423af40 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_061aba38e597 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8671c87da2c2 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_15ae2a157b2d : ¬ Clean ([1,2,6,7,8] : List Int) ∧ jumps ([1,2,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e4796608684b : ¬ Clean ([1,2,9,10] : List Int) ∧ jumps ([1,2,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_773dcb4f4b2c : ¬ Clean ([1,2,3,11] : List Int) ∧ jumps ([1,2,3,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_152458b305b6 : ¬ Clean ([1,2,3,4,5,13,14] : List Int) ∧ jumps ([1,2,3,4,5,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4a6cc3925002 : ¬ Clean ([1,2,15] : List Int) ∧ jumps ([1,2,15] : List Int) = true ∧ ∃ l a b r, ([1,2,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_404a5db39d61 : ¬ Clean ([1,2,16,17,18,19,20,21] : List Int) ∧ jumps ([1,2,16,17,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,16,17,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f5bc44fa6521 : ¬ Clean ([1,2,3,4,5,6,7,9,10,11,12,13,14,15] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ad99c5c1ff9d : ¬ Clean ([1,2,3,4,5,6,8,9] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_04f7a13d95dd : ¬ Clean ([1,2,2,3,4] : List Int) ∧ doubled ([1,2,2,3,4] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_1ee6b2b34e26 : ¬ Clean ([3,4,5,7] : List Int) ∧ jumps ([3,4,5,7] : List Int) = true ∧ ∃ l a b r, ([3,4,5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_39b64d611e21 : ¬ Clean ([7,10,12,13,16] : List Int) ∧ jumps ([7,10,12,13,16] : List Int) = true ∧ ∃ l a b r, ([7,10,12,13,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5dc9cae3f606 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,14,15,16,17,18,19,20,21] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,14,15,16,17,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,14,15,16,17,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6809cbce85ba : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_96807dd4527f : ¬ Clean ([1,2,3,4,5,7,8,11,12,16] : List Int) ∧ jumps ([1,2,3,4,5,7,8,11,12,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,11,12,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3be2326c506a : ¬ Clean ([1,2,6,7,8,9,11,12] : List Int) ∧ jumps ([1,2,6,7,8,9,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,6,7,8,9,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_1777b3d333fc : ¬ Clean ([1,2,2,2,3,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17] : List Int) ∧ doubled ([1,2,2,2,3,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17] : List Int) = true ∧ ∃ l r, ([1,2,2,2,3,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_7c3ee88c15c7 : ¬ Clean ([1,2,3,3,4,5] : List Int) ∧ doubled ([1,2,3,3,4,5] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,5] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_fadd6e652dbf : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ecd687667697 : ¬ Clean ([1,2,3,4,5,6,7,8,9,12,13] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0d63f730c658 : ¬ Clean ([1,2,3,4,14,15,16] : List Int) ∧ jumps ([1,2,3,4,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b99ac1ddfc60 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,14,15] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1b80917f5314 : ¬ Clean ([1,2,7] : List Int) ∧ jumps ([1,2,7] : List Int) = true ∧ ∃ l a b r, ([1,2,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_00ed4dcacea0 : ¬ Clean ([1,6,7] : List Int) ∧ jumps ([1,6,7] : List Int) = true ∧ ∃ l a b r, ([1,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_20f49c784258 : ¬ Clean ([1,2,8,9,10,11] : List Int) ∧ jumps ([1,2,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_39a496c13214 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12,13] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_06479cd64d0b : ¬ Clean ([1,2,3,4,5,7,8] : List Int) ∧ jumps ([1,2,3,4,5,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_09cc1eb2d494 : ¬ Clean ([1,2,3,6,7] : List Int) ∧ jumps ([1,2,3,6,7] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_187ddee309b1 : ¬ Clean ([1,2,8,9,10] : List Int) ∧ jumps ([1,2,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_39fd61befd49 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f51a5d9f86f5 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,15,16,18,19,20] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,15,16,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,15,16,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ead5122c09e6 : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_570deafedac7 : ¬ Clean ([14,15,17] : List Int) ∧ jumps ([14,15,17] : List Int) = true ∧ ∃ l a b r, ([14,15,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_652cb348dc37 : ¬ Clean ([7,9] : List Int) ∧ jumps ([7,9] : List Int) = true ∧ ∃ l a b r, ([7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b28a009e4fbe : ¬ Clean ([2,4,5,6,7] : List Int) ∧ jumps ([2,4,5,6,7] : List Int) = true ∧ ∃ l a b r, ([2,4,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e3547e48121c : ¬ Clean ([8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,29,30,31,32,33,34,35,36,37,38] : List Int) ∧ jumps ([8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,29,30,31,32,33,34,35,36,37,38] : List Int) = true ∧ ∃ l a b r, ([8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,29,30,31,32,33,34,35,36,37,38] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_2e057c323e70 : ¬ Clean ([1,2,3,4,5,6,7,8,8] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,8] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,8] : List Int) = l ++ (8 : Int) :: (8 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_8c2a8a6aea15 : ¬ Clean ([1,2,3,4,7,8] : List Int) ∧ jumps ([1,2,3,4,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_4e0ccf549a43 : ¬ Clean ([3,4,5,5,6] : List Int) ∧ doubled ([3,4,5,5,6] : List Int) = true ∧ ∃ l r, ([3,4,5,5,6] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_5b3a7b6cab79 : ¬ Clean ([1,6,6,7,7,8,8,8,8,8] : List Int) ∧ doubled ([1,6,6,7,7,8,8,8,8,8] : List Int) = true ∧ ∃ l r, ([1,6,6,7,7,8,8,8,8,8] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_7a8bc87ae400 : ¬ Clean ([1,2,5,6,7,8,9,10,11,13] : List Int) ∧ jumps ([1,2,5,6,7,8,9,10,11,13] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,8,9,10,11,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_52c663a2be8c : ¬ Clean ([1,2,5,6,7,8,9,10,11,12] : List Int) ∧ jumps ([1,2,5,6,7,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7c61e91a4b76 : ¬ Clean ([1,2,6,7,8,10] : List Int) ∧ jumps ([1,2,6,7,8,10] : List Int) = true ∧ ∃ l a b r, ([1,2,6,7,8,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_262e8db2315c : ¬ Clean ([1,2,2,3] : List Int) ∧ doubled ([1,2,2,3] : List Int) = true ∧ ∃ l r, ([1,2,2,3] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_7c961efe0cf5 : ¬ Clean ([1,2,3,4,9,10,11] : List Int) ∧ jumps ([1,2,3,4,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a354bb3e8aa9 : ¬ Clean ([2,3,4,5,6,7,8,9,10,12,13,14,15,16] : List Int) ∧ jumps ([2,3,4,5,6,7,8,9,10,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,6,7,8,9,10,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9fbde5af7d1a : ¬ Clean ([1,3,4] : List Int) ∧ jumps ([1,3,4] : List Int) = true ∧ ∃ l a b r, ([1,3,4] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_be0fe16628b0 : ¬ Clean ([1,2,2,2,6,7] : List Int) ∧ doubled ([1,2,2,2,6,7] : List Int) = true ∧ ∃ l r, ([1,2,2,2,6,7] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_5133c0bc7fcd : ¬ Clean ([1,2,3,4,6,7] : List Int) ∧ jumps ([1,2,3,4,6,7] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ff6329516223 : ¬ Clean ([1,8,9,10] : List Int) ∧ jumps ([1,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_147e29662a3b : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4271936a1c7d : ¬ Clean ([6,8,9] : List Int) ∧ jumps ([6,8,9] : List Int) = true ∧ ∃ l a b r, ([6,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6669d7a08767 : ¬ Clean ([1,3,4,5,6,7,8,9,10,11] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0d38f6f44bdd : ¬ Clean ([3,4,5,6,8] : List Int) ∧ jumps ([3,4,5,6,8] : List Int) = true ∧ ∃ l a b r, ([3,4,5,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5eac3a5be78c : ¬ Clean ([1,2,3,4,5,9] : List Int) ∧ jumps ([1,2,3,4,5,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b6a096415b39 : ¬ Clean ([1,2,3,4,5,6,7,10,11] : List Int) ∧ jumps ([1,2,3,4,5,6,7,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_117705a1f138 : ¬ Clean ([1,2,3,4,5,5,6,7] : List Int) ∧ doubled ([1,2,3,4,5,5,6,7] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,5,6,7] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_e55a440b85b0 : ¬ Clean ([1,2,2,3,4,5] : List Int) ∧ doubled ([1,2,2,3,4,5] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_707e36ba3c47 : ¬ Clean ([1,4,5] : List Int) ∧ jumps ([1,4,5] : List Int) = true ∧ ∃ l a b r, ([1,4,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_36163ef30ce5 : ¬ Clean ([1,2,3,4,5,6,7,8,11] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_85fa8e091b81 : ¬ Clean ([1,2,6,7] : List Int) ∧ jumps ([1,2,6,7] : List Int) = true ∧ ∃ l a b r, ([1,2,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_83fbf542c3b8 : ¬ Clean ([1,2,12] : List Int) ∧ jumps ([1,2,12] : List Int) = true ∧ ∃ l a b r, ([1,2,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8574c692ec0e : ¬ Clean ([1,2,13] : List Int) ∧ jumps ([1,2,13] : List Int) = true ∧ ∃ l a b r, ([1,2,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e111e03417b5 : ¬ Clean ([1,2,3,6] : List Int) ∧ jumps ([1,2,3,6] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9925b50c2140 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7443cfd12a5a : ¬ Clean ([1,2,3,26,27,28,29] : List Int) ∧ jumps ([1,2,3,26,27,28,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,26,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_2d76c9f30891 : ¬ Clean ([1,2,2,4,5] : List Int) ∧ doubled ([1,2,2,4,5] : List Int) = true ∧ ∃ l r, ([1,2,2,4,5] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_14acda5a6b78 : ¬ Clean ([1,2,3,4,4,5,6] : List Int) ∧ doubled ([1,2,3,4,4,5,6] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,5,6] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_2f1f2ee9cd48 : ¬ Clean ([1,4,5,6,7] : List Int) ∧ jumps ([1,4,5,6,7] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fc32ae064f1e : ¬ Clean ([1,2,5,6] : List Int) ∧ jumps ([1,2,5,6] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_19f9caaab053 : ¬ Clean ([1,3,4,6,7,8,9,10] : List Int) ∧ jumps ([1,3,4,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,3,4,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_96ea0e1bdfcb : ¬ Clean ([1,2,3,4,6,7,8,9,10] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_edcb8fd795d6 : ¬ Clean ([1,2,3,8,9,10,11] : List Int) ∧ jumps ([1,2,3,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_14afb9eab138 : ¬ Clean ([1,2,3,4,5,6,7,10] : List Int) ∧ jumps ([1,2,3,4,5,6,7,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_11b89947d2bf : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,15,16] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7eb4084fc0dc : ¬ Clean ([1,2,3,8,9] : List Int) ∧ jumps ([1,2,3,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b449d91843df : ¬ Clean ([1,2,3,4,5,7,8,9,10,11] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_3e9de03b35e5 : ¬ Clean ([1,2,3,3,4,5,6,7,8,9,10,11] : List Int) ∧ doubled ([1,2,3,3,4,5,6,7,8,9,10,11] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,5,6,7,8,9,10,11] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_1eab19c69b1d : ¬ Clean ([1,7] : List Int) ∧ jumps ([1,7] : List Int) = true ∧ ∃ l a b r, ([1,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bc24ba6ee66e : ¬ Clean ([1,2,8] : List Int) ∧ jumps ([1,2,8] : List Int) = true ∧ ∃ l a b r, ([1,2,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3a54476868b1 : ¬ Clean ([1,2,3,10] : List Int) ∧ jumps ([1,2,3,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_421919a2a617 : ¬ Clean ([1,2,3,12,13,14] : List Int) ∧ jumps ([1,2,3,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_42d33b89864e : ¬ Clean ([1,2,3,4,5,6,8,9,10,11,12,13] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e522cc358a10 : ¬ Clean ([1,3,4,5,6,7,8] : List Int) ∧ jumps ([1,3,4,5,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d751395e86f7 : ¬ Clean ([1,2,3,4,5,6,158] : List Int) ∧ jumps ([1,2,3,4,5,6,158] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,158] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c99e612c721d : ¬ Clean ([1,2,3,4,5,6,7,8,9,182] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,182] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,182] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5cd6718361c8 : ¬ Clean ([1,2,3,4,5,6,7,9] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_466e55a6dcef : ¬ Clean ([1,2,3,4,5,6,7,8,257] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,257] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,257] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1b6e115350e6 : ¬ Clean ([1,2,3,4,7,8,9] : List Int) ∧ jumps ([1,2,3,4,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c7155816d938 : ¬ Clean ([1,2,3,8] : List Int) ∧ jumps ([1,2,3,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_346bdc447cfb : ¬ Clean ([1,2,3,9] : List Int) ∧ jumps ([1,2,3,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_82b5dc25f31b : ¬ Clean ([1,2,3,13] : List Int) ∧ jumps ([1,2,3,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_20775886daf9 : ¬ Clean ([1,2,3,14] : List Int) ∧ jumps ([1,2,3,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_70ab9fd30802 : ¬ Clean ([1,2,3,15] : List Int) ∧ jumps ([1,2,3,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_37a4dcf1b2b7 : ¬ Clean ([1,2,3,16] : List Int) ∧ jumps ([1,2,3,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3ce24aa939e6 : ¬ Clean ([1,2,3,18] : List Int) ∧ jumps ([1,2,3,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5e41f59bc5d8 : ¬ Clean ([1,2,3,19] : List Int) ∧ jumps ([1,2,3,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b63530727367 : ¬ Clean ([1,2,3,20] : List Int) ∧ jumps ([1,2,3,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_67480bd9fb4d : ¬ Clean ([1,2,3,21] : List Int) ∧ jumps ([1,2,3,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0c5e56d18fa4 : ¬ Clean ([1,2,3,22] : List Int) ∧ jumps ([1,2,3,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d4976ef30d6a : ¬ Clean ([1,2,3,23] : List Int) ∧ jumps ([1,2,3,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f3a578996f20 : ¬ Clean ([1,2,3,24] : List Int) ∧ jumps ([1,2,3,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6e437732d58c : ¬ Clean ([1,2,3,25] : List Int) ∧ jumps ([1,2,3,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c2469e70a03a : ¬ Clean ([1,2,3,26] : List Int) ∧ jumps ([1,2,3,26] : List Int) = true ∧ ∃ l a b r, ([1,2,3,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2c443d665388 : ¬ Clean ([1,2,3,27] : List Int) ∧ jumps ([1,2,3,27] : List Int) = true ∧ ∃ l a b r, ([1,2,3,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fe412cc37387 : ¬ Clean ([1,2,3,28] : List Int) ∧ jumps ([1,2,3,28] : List Int) = true ∧ ∃ l a b r, ([1,2,3,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_68f7907ddd4d : ¬ Clean ([1,2,3,29] : List Int) ∧ jumps ([1,2,3,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fc2e82788eb6 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,13] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_2c837dcdbf5c : ¬ Clean ([1,2,3,4,5,6,7,7] : List Int) ∧ doubled ([1,2,3,4,5,6,7,7] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,7] : List Int) = l ++ (7 : Int) :: (7 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_f4f5e727bb83 : ¬ Clean ([1,2,3,4,5,6,10] : List Int) ∧ jumps ([1,2,3,4,5,6,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c243b5f55421 : ¬ Clean ([1,2,4,5,6,7,8,9] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7c819b16b9e2 : ¬ Clean ([1,2,3,5,6,7,8,9] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2b68d7d1b42d : ¬ Clean ([1,5,6,7,8,9,10] : List Int) ∧ jumps ([1,5,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,5,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8bcba0f54e11 : ¬ Clean ([1,2,3,4,5,6,7,8,16,17] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_649d9a89b2ca : ¬ Clean ([1,2,3,4,5,6,7,7,8,9,10,11,12,13,15,16] : List Int) ∧ doubled ([1,2,3,4,5,6,7,7,8,9,10,11,12,13,15,16] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,7,8,9,10,11,12,13,15,16] : List Int) = l ++ (7 : Int) :: (7 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_535eba33c6fe : ¬ Clean ([2,5,6,7,13] : List Int) ∧ jumps ([2,5,6,7,13] : List Int) = true ∧ ∃ l a b r, ([2,5,6,7,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c0df93688591 : ¬ Clean ([2,3,4,5,7] : List Int) ∧ jumps ([2,3,4,5,7] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d8908b39938b : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e7ad762fc05f : ¬ Clean ([500,501,502,503,504,505,506,507,508,509,510,511,512,550,551,552,553,554,555,556,557,559,560,563,564,565,566,567,568,600,601,602,603,604,605,606,607,608,609,650,651,652,653,654,655,656,660,661,662,663,664,700,701,702,703,704,705,706,707,708,709,710,750,751,752] : List Int) ∧ jumps ([500,501,502,503,504,505,506,507,508,509,510,511,512,550,551,552,553,554,555,556,557,559,560,563,564,565,566,567,568,600,601,602,603,604,605,606,607,608,609,650,651,652,653,654,655,656,660,661,662,663,664,700,701,702,703,704,705,706,707,708,709,710,750,751,752] : List Int) = true ∧ ∃ l a b r, ([500,501,502,503,504,505,506,507,508,509,510,511,512,550,551,552,553,554,555,556,557,559,560,563,564,565,566,567,568,600,601,602,603,604,605,606,607,608,609,650,651,652,653,654,655,656,660,661,662,663,664,700,701,702,703,704,705,706,707,708,709,710,750,751,752] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_73be36df87ac : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,37,38,39,40,41,42,43,44,45,46,47,48,49] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,37,38,39,40,41,42,43,44,45,46,47,48,49] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,37,38,39,40,41,42,43,44,45,46,47,48,49] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ef4fa7b9c972 : ¬ Clean ([2,3,5] : List Int) ∧ jumps ([2,3,5] : List Int) = true ∧ ∃ l a b r, ([2,3,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8540306b1e3b : ¬ Clean ([2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24] : List Int) ∧ jumps ([2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8a8f3fd4d023 : ¬ Clean ([1,3,4,5,6] : List Int) ∧ jumps ([1,3,4,5,6] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c0b68d849e4e : ¬ Clean ([69,170,171,172,173,174,175] : List Int) ∧ jumps ([69,170,171,172,173,174,175] : List Int) = true ∧ ∃ l a b r, ([69,170,171,172,173,174,175] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ab2f5708ca05 : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_310e8376d6a0 : ¬ Clean ([4,7,12,13,14,15,16,17,18,19,22,23,25,26,29,32,34] : List Int) ∧ jumps ([4,7,12,13,14,15,16,17,18,19,22,23,25,26,29,32,34] : List Int) = true ∧ ∃ l a b r, ([4,7,12,13,14,15,16,17,18,19,22,23,25,26,29,32,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_85d851ea58bc : ¬ Clean ([12,14] : List Int) ∧ jumps ([12,14] : List Int) = true ∧ ∃ l a b r, ([12,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7ff4a12c40ba : ¬ Clean ([1,9,10] : List Int) ∧ jumps ([1,9,10] : List Int) = true ∧ ∃ l a b r, ([1,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_f56584a874a5 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,14,15,16,17] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,14,15,16,17] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,14,15,16,17] : List Int) = l ++ (14 : Int) :: (14 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_c934bfde9ec6 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,13,14,15,16,17] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,13,14,15,16,17] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,13,14,15,16,17] : List Int) = l ++ (13 : Int) :: (13 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_822edcf644cc : ¬ Clean ([1,2,3,4,5,10] : List Int) ∧ jumps ([1,2,3,4,5,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_5e46f79ec133 : ¬ Clean ([1,2,3,3,4,5,6] : List Int) ∧ doubled ([1,2,3,3,4,5,6] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,5,6] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_fb952fcc7f95 : ¬ Clean ([1,2,3,4,6,7,8,9] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_50cab737c44b : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,13] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_d7e08e0d1bc1 : ¬ Clean ([1,3,4,6,7,9,10,11,12,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,58,58,59,60,61,62,63,64,65,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,86,87,88,89,90,91,92,93,94,95,96,98,99,100] : List Int) ∧ doubled ([1,3,4,6,7,9,10,11,12,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,58,58,59,60,61,62,63,64,65,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,86,87,88,89,90,91,92,93,94,95,96,98,99,100] : List Int) = true ∧ ∃ l r, ([1,3,4,6,7,9,10,11,12,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,58,58,59,60,61,62,63,64,65,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,86,87,88,89,90,91,92,93,94,95,96,98,99,100] : List Int) = l ++ (58 : Int) :: (58 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_e95c9c9ff4c6 : ¬ Clean ([5,8,13,66] : List Int) ∧ jumps ([5,8,13,66] : List Int) = true ∧ ∃ l a b r, ([5,8,13,66] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4d6b6ec896bb : ¬ Clean ([1,2,5,8] : List Int) ∧ jumps ([1,2,5,8] : List Int) = true ∧ ∃ l a b r, ([1,2,5,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b3efe10eca44 : ¬ Clean ([1,3,4,5,6,7,8,9] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_565b15bd4d3e : ¬ Clean ([1,2,3,4,5,6,8,9,10,11,12,13,14] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_103137011dbb : ¬ Clean ([1,2,3,4,5,6,7,8,15,16,17] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_621dccc4a745 : ¬ Clean ([1,2,18,19,20,21,22,23] : List Int) ∧ jumps ([1,2,18,19,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,18,19,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0ab07b8cd3c3 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,24,25] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,24,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f3cf9cc0eed8 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,29,31,32,33] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,29,31,32,33] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,29,31,32,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d20e84053bfd : ¬ Clean ([1,2,3,4,5,6,7,8,9,36] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,36] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,36] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d2dbce44740f : ¬ Clean ([1,2,3,4,37,38,39,40,41,42] : List Int) ∧ jumps ([1,2,3,4,37,38,39,40,41,42] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,37,38,39,40,41,42] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a0987096e29d : ¬ Clean ([1,6,7,8] : List Int) ∧ jumps ([1,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_976277112a3d : ¬ Clean ([1,2,3,4,4,5,6,7] : List Int) ∧ doubled ([1,2,3,4,4,5,6,7] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,5,6,7] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_a15cefa77369 : ¬ Clean ([2,2,2] : List Int) ∧ doubled ([2,2,2] : List Int) = true ∧ ∃ l r, ([2,2,2] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_94a05e7b90a0 : ¬ Clean ([1,2,3,9,10,11,12,13,14,15,16] : List Int) ∧ jumps ([1,2,3,9,10,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,9,10,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_87253043c4fe : ¬ Clean ([1,2,5,6,7,8,9,10] : List Int) ∧ jumps ([1,2,5,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_32827c3e0779 : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_6ae5ea64b0e8 : ¬ Clean ([1,2,3,4,5,6,6,7,8] : List Int) ∧ doubled ([1,2,3,4,5,6,6,7,8] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,6,7,8] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_2777dda7b807 : ¬ Clean ([1,2,3,4,4,6,7,8] : List Int) ∧ doubled ([1,2,3,4,4,6,7,8] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,6,7,8] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_267d7ea74adb : ¬ Clean ([2,3,6,9] : List Int) ∧ jumps ([2,3,6,9] : List Int) = true ∧ ∃ l a b r, ([2,3,6,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1f6dc1b79982 : ¬ Clean ([2,3,5,7,8,9,10,11] : List Int) ∧ jumps ([2,3,5,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([2,3,5,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_3b23f278c704 : ¬ Clean ([3,3] : List Int) ∧ doubled ([3,3] : List Int) = true ∧ ∃ l r, ([3,3] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_420008145d9f : ¬ Clean ([1,2,3,4,4,5,6,7,8,9,10,11] : List Int) ∧ doubled ([1,2,3,4,4,5,6,7,8,9,10,11] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,5,6,7,8,9,10,11] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_b6abf577371a : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4b5a0515c7af : ¬ Clean ([1,2,3,4,5,6,7,8,9,11] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5a7e29ac22e7 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12,13,14] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e69c90c148a8 : ¬ Clean ([1,2,3,4,6,7,8,9,10,13] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,10,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,10,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3d1c1b3348d2 : ¬ Clean ([302,304,305,306] : List Int) ∧ jumps ([302,304,305,306] : List Int) = true ∧ ∃ l a b r, ([302,304,305,306] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_09de3157917a : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12,13,14,15] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c795eb33205d : ¬ Clean ([12,14,15,16,17,18,20,21] : List Int) ∧ jumps ([12,14,15,16,17,18,20,21] : List Int) = true ∧ ∃ l a b r, ([12,14,15,16,17,18,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_361dfeb035da : ¬ Clean ([1,3,4,5,6,7,8,9,10,11,12,13,14] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_10dd700a0e4a : ¬ Clean ([7,7] : List Int) ∧ doubled ([7,7] : List Int) = true ∧ ∃ l r, ([7,7] : List Int) = l ++ (7 : Int) :: (7 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_dbca9a424098 : ¬ Clean ([2,4,6,7,8,9] : List Int) ∧ jumps ([2,4,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([2,4,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_facfdeaec741 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_7bcc84493a14 : ¬ Clean ([2,3,4,5,6,6,7,8,9,10,11,12] : List Int) ∧ doubled ([2,3,4,5,6,6,7,8,9,10,11,12] : List Int) = true ∧ ∃ l r, ([2,3,4,5,6,6,7,8,9,10,11,12] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_e2a5ec84c5ce : ¬ Clean ([1,2,3,4,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31] : List Int) ∧ jumps ([1,2,3,4,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6614aacd2956 : ¬ Clean ([1,5,9,13,17] : List Int) ∧ jumps ([1,5,9,13,17] : List Int) = true ∧ ∃ l a b r, ([1,5,9,13,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_923caac27476 : ¬ Clean ([1,4,5,6] : List Int) ∧ jumps ([1,4,5,6] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4cc0632a44cb : ¬ Clean ([2,4,5] : List Int) ∧ jumps ([2,4,5] : List Int) = true ∧ ∃ l a b r, ([2,4,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_41e82290f43f : ¬ Clean ([15,16,17,18,19,26,34,35,36,37,38,39,42,43,44,45,46,47,48,55,56,57,58,59,60,61,62,63,64,65] : List Int) ∧ jumps ([15,16,17,18,19,26,34,35,36,37,38,39,42,43,44,45,46,47,48,55,56,57,58,59,60,61,62,63,64,65] : List Int) = true ∧ ∃ l a b r, ([15,16,17,18,19,26,34,35,36,37,38,39,42,43,44,45,46,47,48,55,56,57,58,59,60,61,62,63,64,65] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_97e833ecf116 : ¬ Clean ([6,7,8,9,10,11,12,13,14,15,16,22,23,24,25,27,28,29] : List Int) ∧ jumps ([6,7,8,9,10,11,12,13,14,15,16,22,23,24,25,27,28,29] : List Int) = true ∧ ∃ l a b r, ([6,7,8,9,10,11,12,13,14,15,16,22,23,24,25,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8f6b4b9878bc : ¬ Clean ([3,18] : List Int) ∧ jumps ([3,18] : List Int) = true ∧ ∃ l a b r, ([3,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c66853c8f61b : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,48,49,50,51,52,53,54,55] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,48,49,50,51,52,53,54,55] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,48,49,50,51,52,53,54,55] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_22f05d915d33 : ¬ Clean ([1,2,5,6,7,8,11,12,14,15,17] : List Int) ∧ jumps ([1,2,5,6,7,8,11,12,14,15,17] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,8,11,12,14,15,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_630f5f983c80 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_814ba9546f75 : ¬ Clean ([1,3,11] : List Int) ∧ jumps ([1,3,11] : List Int) = true ∧ ∃ l a b r, ([1,3,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_8b9f6bfa0c4e : ¬ Clean ([1,2,5,5,6] : List Int) ∧ doubled ([1,2,5,5,6] : List Int) = true ∧ ∃ l r, ([1,2,5,5,6] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_e980f2daccb8 : ¬ Clean ([1,3,5,6] : List Int) ∧ jumps ([1,3,5,6] : List Int) = true ∧ ∃ l a b r, ([1,3,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_aaa129544925 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d26f282e45d5 : ¬ Clean ([1,2,3,6,7,8,9,10,11,12] : List Int) ∧ jumps ([1,2,3,6,7,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,7,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f06e2bf3a0aa : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,34,35,36,37,38,39] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,34,35,36,37,38,39] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,34,35,36,37,38,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_172caf5e3605 : ¬ Clean ([2,6] : List Int) ∧ jumps ([2,6] : List Int) = true ∧ ∃ l a b r, ([2,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5d58dea65cfa : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_47e4b0689eb6 : ¬ Clean ([1,2,3,4,5,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126] : List Int) ∧ jumps ([1,2,3,4,5,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cbe295826451 : ¬ Clean ([17,27,28,37] : List Int) ∧ jumps ([17,27,28,37] : List Int) = true ∧ ∃ l a b r, ([17,27,28,37] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f7fc04ec50e7 : ¬ Clean ([2,8,9] : List Int) ∧ jumps ([2,8,9] : List Int) = true ∧ ∃ l a b r, ([2,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d26a7a475480 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,38] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,38] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,38] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_69a4a5b26e23 : ¬ Clean ([1,2,3,5,7] : List Int) ∧ jumps ([1,2,3,5,7] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c471f078c099 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,14] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_396bdb757994 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_67562c6203f8 : ¬ Clean ([4,12] : List Int) ∧ jumps ([4,12] : List Int) = true ∧ ∃ l a b r, ([4,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ca8f138b14a4 : ¬ Clean ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_442a34734bc3 : ¬ Clean ([1,2,5,6,7] : List Int) ∧ jumps ([1,2,5,6,7] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b432b654abc0 : ¬ Clean ([1,2,10,11,12,13] : List Int) ∧ jumps ([1,2,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fe7b64fd4437 : ¬ Clean ([1,2,3,4,5,6,7,14,15,16,17,18] : List Int) ∧ jumps ([1,2,3,4,5,6,7,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a3347e14b5cc : ¬ Clean ([1,2,9,10,11] : List Int) ∧ jumps ([1,2,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_404dca6e9908 : ¬ Clean ([1,2,3,4,5,5,6,7,10,11] : List Int) ∧ doubled ([1,2,3,4,5,5,6,7,10,11] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,5,6,7,10,11] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_83cdcdd5c39a : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_49e70883c595 : ¬ Clean ([1,2,3,4,4,6,7,8,9,10,11] : List Int) ∧ doubled ([1,2,3,4,4,6,7,8,9,10,11] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,6,7,8,9,10,11] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_c13b9494ae1f : ¬ Clean ([40,46] : List Int) ∧ jumps ([40,46] : List Int) = true ∧ ∃ l a b r, ([40,46] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_78d1a160a36e : ¬ Clean ([1,3,4,5,6,7,8,9,10,11,12] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_29cc2fe95fef : ¬ Clean ([4,5,11] : List Int) ∧ jumps ([4,5,11] : List Int) = true ∧ ∃ l a b r, ([4,5,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_002b8cb4749d : ¬ Clean ([1,2,4,5,6,7,8] : List Int) ∧ jumps ([1,2,4,5,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6f4f615b8abe : ¬ Clean ([1,2,3,5,6,7,8,9,10] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a326a8e368f3 : ¬ Clean ([1,2,3,4,5,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) ∧ jumps ([1,2,3,4,5,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0f2c9ab865fb : ¬ Clean ([1,2,4,5,6,7,8,9,10] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d27d110d124b : ¬ Clean ([1,4,5,6,7,8,9,10,11] : List Int) ∧ jumps ([1,4,5,6,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4c1085270f42 : ¬ Clean ([4,6,8] : List Int) ∧ jumps ([4,6,8] : List Int) = true ∧ ∃ l a b r, ([4,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4307b26a1b0f : ¬ Clean ([1,2,3,4,5,6,7,12] : List Int) ∧ jumps ([1,2,3,4,5,6,7,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b1a98c52d6b3 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,16,18] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,16,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,16,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7d004ff07a5f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,15] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4df7fbc7647f : ¬ Clean ([1,4,5,13,14,15] : List Int) ∧ jumps ([1,4,5,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,4,5,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_efb4f225ee3b : ¬ Clean ([3,12,23,26,34,34,51] : List Int) ∧ doubled ([3,12,23,26,34,34,51] : List Int) = true ∧ ∃ l r, ([3,12,23,26,34,34,51] : List Int) = l ++ (34 : Int) :: (34 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_3e8454915ed0 : ¬ Clean ([1,5] : List Int) ∧ jumps ([1,5] : List Int) = true ∧ ∃ l a b r, ([1,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_49271294f690 : ¬ Clean ([14,45] : List Int) ∧ jumps ([14,45] : List Int) = true ∧ ∃ l a b r, ([14,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4a0e300b5695 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_11376531021a : ¬ Clean ([1,2,3,4,11,12,13,14,15,16] : List Int) ∧ jumps ([1,2,3,4,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3af13300a3a8 : ¬ Clean ([1,2,4,6,8,9] : List Int) ∧ jumps ([1,2,4,6,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,4,6,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_42509da4a24a : ¬ Clean ([3,5,7,10] : List Int) ∧ jumps ([3,5,7,10] : List Int) = true ∧ ∃ l a b r, ([3,5,7,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a0cf3a8f9d6a : ¬ Clean ([1,2,3,5,6,7,8,9,10,11] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d23fe7ed7705 : ¬ Clean ([4,5,6,7,9,10,11,12,14,15] : List Int) ∧ jumps ([4,5,6,7,9,10,11,12,14,15] : List Int) = true ∧ ∃ l a b r, ([4,5,6,7,9,10,11,12,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ed268fb2202e : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,30,31,32,33,34,35,36,37] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,30,31,32,33,34,35,36,37] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,30,31,32,33,34,35,36,37] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1a793672e51c : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,27,28,29,30,31,32,33,34,36,37,38,39,40,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,27,28,29,30,31,32,33,34,36,37,38,39,40,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,27,28,29,30,31,32,33,34,36,37,38,39,40,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cf8696747f70 : ¬ Clean ([1,2,3,4,5,6,7,9,10] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_8678d94433f6 : ¬ Clean ([1,2,2,3,3,4,5,6,7] : List Int) ∧ doubled ([1,2,2,3,3,4,5,6,7] : List Int) = true ∧ ∃ l r, ([1,2,2,3,3,4,5,6,7] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_232a3a352f25 : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12,13] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5d7057f27358 : ¬ Clean ([8,30,31] : List Int) ∧ jumps ([8,30,31] : List Int) = true ∧ ∃ l a b r, ([8,30,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_664a36307679 : ¬ Clean ([4,5,6,7,8,9,10,11,12,14,15] : List Int) ∧ jumps ([4,5,6,7,8,9,10,11,12,14,15] : List Int) = true ∧ ∃ l a b r, ([4,5,6,7,8,9,10,11,12,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d56beca4f15f : ¬ Clean ([9,12] : List Int) ∧ jumps ([9,12] : List Int) = true ∧ ∃ l a b r, ([9,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8df186b64f34 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,19] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_181bf7849844 : ¬ Clean ([12,18] : List Int) ∧ jumps ([12,18] : List Int) = true ∧ ∃ l a b r, ([12,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3d7585eafc8f : ¬ Clean ([1,2,3,4,5,6,8,9,10,11] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b6e6200f5c0a : ¬ Clean ([8,9,10,11,13] : List Int) ∧ jumps ([8,9,10,11,13] : List Int) = true ∧ ∃ l a b r, ([8,9,10,11,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b83fe50b70c9 : ¬ Clean ([1,2,3,4,5,7,9,10,11,12,13] : List Int) ∧ jumps ([1,2,3,4,5,7,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fd0fbf686c8f : ¬ Clean ([6,8] : List Int) ∧ jumps ([6,8] : List Int) = true ∧ ∃ l a b r, ([6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_28c51e92aba8 : ¬ Clean ([1,2,5,9,11] : List Int) ∧ jumps ([1,2,5,9,11] : List Int) = true ∧ ∃ l a b r, ([1,2,5,9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_83d0a3f9ad71 : ¬ Clean ([3,4,6,7,8,10] : List Int) ∧ jumps ([3,4,6,7,8,10] : List Int) = true ∧ ∃ l a b r, ([3,4,6,7,8,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0074ec56a6ad : ¬ Clean ([1,3,4,8,9,12,13,15] : List Int) ∧ jumps ([1,3,4,8,9,12,13,15] : List Int) = true ∧ ∃ l a b r, ([1,3,4,8,9,12,13,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_02a60da27f96 : ¬ Clean ([2,5,6,7,10,11,14,16] : List Int) ∧ jumps ([2,5,6,7,10,11,14,16] : List Int) = true ∧ ∃ l a b r, ([2,5,6,7,10,11,14,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fea1721fa711 : ¬ Clean ([2,3,8] : List Int) ∧ jumps ([2,3,8] : List Int) = true ∧ ∃ l a b r, ([2,3,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_70b18be047e7 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_313ed20e99cb : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2b15dd16a0c1 : ¬ Clean ([12,14,15,16,19,20,21,22] : List Int) ∧ jumps ([12,14,15,16,19,20,21,22] : List Int) = true ∧ ∃ l a b r, ([12,14,15,16,19,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_87a0b3a97000 : ¬ Clean ([1,2,3,4,5,7,8,9,10] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4fbb504dc79d : ¬ Clean ([1,4] : List Int) ∧ jumps ([1,4] : List Int) = true ∧ ∃ l a b r, ([1,4] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1373d0cbff73 : ¬ Clean ([3,4,9] : List Int) ∧ jumps ([3,4,9] : List Int) = true ∧ ∃ l a b r, ([3,4,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_839f26eb1228 : ¬ Clean ([1,2,3,4,5,6,7,8,11,12] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2db5b2422aed : ¬ Clean ([1,2,3,4,5,7,8,9] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_efa845bf4528 : ¬ Clean ([8,9,10,11,12,13,14,15,17,18,19,20,21,22,23,24,25,28,29,30,31,32] : List Int) ∧ jumps ([8,9,10,11,12,13,14,15,17,18,19,20,21,22,23,24,25,28,29,30,31,32] : List Int) = true ∧ ∃ l a b r, ([8,9,10,11,12,13,14,15,17,18,19,20,21,22,23,24,25,28,29,30,31,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6403755d9bd3 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,20,22,24,28,29,30,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,20,22,24,28,29,30,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,20,22,24,28,29,30,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_0c49224c038c : ¬ Clean ([0,0] : List Int) ∧ doubled ([0,0] : List Int) = true ∧ ∃ l r, ([0,0] : List Int) = l ++ (0 : Int) :: (0 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_253e0315e26f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b64a8f84a240 : ¬ Clean ([1,2,3,5,6,8,9,11,13] : List Int) ∧ jumps ([1,2,3,5,6,8,9,11,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,8,9,11,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4bff63ab7052 : ¬ Clean ([8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,38,39,40,41,42,43,44,45,46,47,48,49,50,51] : List Int) ∧ jumps ([8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,38,39,40,41,42,43,44,45,46,47,48,49,50,51] : List Int) = true ∧ ∃ l a b r, ([8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,38,39,40,41,42,43,44,45,46,47,48,49,50,51] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8cbc906d1f40 : ¬ Clean ([1,2,3,4,5,6,8,9,10] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_0b5745e4c467 : ¬ Clean ([3,3,3,3] : List Int) ∧ doubled ([3,3,3,3] : List Int) = true ∧ ∃ l r, ([3,3,3,3] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_3d1fb24ac038 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,27,28,29,30,31,32,33,34,36,37,38,39,40,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,27,28,29,30,31,32,33,34,36,37,38,39,40,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,27,28,29,30,31,32,33,34,36,37,38,39,40,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_55848d58f1c7 : ¬ Clean ([1,2,3,4,5,6,8,10] : List Int) ∧ jumps ([1,2,3,4,5,6,8,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_576e9af62b2f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,26,27,28,29,30,31,32,33,34,35,36,37] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,26,27,28,29,30,31,32,33,34,35,36,37] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,26,27,28,29,30,31,32,33,34,35,36,37] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1ecfea05ad65 : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_47ead46e4a46 : ¬ Clean ([1,2,3,9,10,11,12,13,14] : List Int) ∧ jumps ([1,2,3,9,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,9,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f1cfe3810e5a : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_12987e39f4c6 : ¬ Clean ([1,2,3,9,10] : List Int) ∧ jumps ([1,2,3,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1e73574aef66 : ¬ Clean ([1,2,3,4,11,12] : List Int) ∧ jumps ([1,2,3,4,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_68c759ebfb9b : ¬ Clean ([1,8,14,15] : List Int) ∧ jumps ([1,8,14,15] : List Int) = true ∧ ∃ l a b r, ([1,8,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bec0de997836 : ¬ Clean ([1,4,19,21] : List Int) ∧ jumps ([1,4,19,21] : List Int) = true ∧ ∃ l a b r, ([1,4,19,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b1bf102e6fd0 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,22,23,24] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,22,23,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_069ef2119c1f : ¬ Clean ([5,6,8,9,10,11,12,13] : List Int) ∧ jumps ([5,6,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([5,6,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b23de7b31bee : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,14,16,17,19] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,14,16,17,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,14,16,17,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1dea2a87896a : ¬ Clean ([1,2,3,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) ∧ jumps ([1,2,3,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b52d22cc295b : ¬ Clean ([2,10,16,56,57,62] : List Int) ∧ jumps ([2,10,16,56,57,62] : List Int) = true ∧ ∃ l a b r, ([2,10,16,56,57,62] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c9a9fb3809c8 : ¬ Clean ([1,2,4,6,8] : List Int) ∧ jumps ([1,2,4,6,8] : List Int) = true ∧ ∃ l a b r, ([1,2,4,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_361550ccfd47 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,29,31,32,33,34,35,36,37,38] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,29,31,32,33,34,35,36,37,38] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,29,31,32,33,34,35,36,37,38] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_03f84991956e : ¬ Clean ([1,6] : List Int) ∧ jumps ([1,6] : List Int) = true ∧ ∃ l a b r, ([1,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c42d3f40b75b : ¬ Clean ([19,23,24] : List Int) ∧ jumps ([19,23,24] : List Int) = true ∧ ∃ l a b r, ([19,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_fd459325c4bc : ¬ Clean ([2,2,3,4] : List Int) ∧ doubled ([2,2,3,4] : List Int) = true ∧ ∃ l r, ([2,2,3,4] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_23e284eb2c5b : ¬ Clean ([3,6,9,12,15] : List Int) ∧ jumps ([3,6,9,12,15] : List Int) = true ∧ ∃ l a b r, ([3,6,9,12,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ace32eae341a : ¬ Clean ([1,2,3,4,5,6,11,111] : List Int) ∧ jumps ([1,2,3,4,5,6,11,111] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,11,111] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_77ef89ca99b1 : ¬ Clean ([10,31] : List Int) ∧ jumps ([10,31] : List Int) = true ∧ ∃ l a b r, ([10,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_24e97bc4fe0b : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_c15fa0fc01df : ¬ Clean ([1,2,3,3,5,6,7,8] : List Int) ∧ doubled ([1,2,3,3,5,6,7,8] : List Int) = true ∧ ∃ l r, ([1,2,3,3,5,6,7,8] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_72475e3fdd22 : ¬ Clean ([1,2,3,4,6,7,8,9,10,11,12,13,15,17,18,19,20,21,22,23,24,26,27,28,29,30,31] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,10,11,12,13,15,17,18,19,20,21,22,23,24,26,27,28,29,30,31] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,10,11,12,13,15,17,18,19,20,21,22,23,24,26,27,28,29,30,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b746fdd811cf : ¬ Clean ([2,3,4,5,6,7,8,9,12] : List Int) ∧ jumps ([2,3,4,5,6,7,8,9,12] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,6,7,8,9,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_491e404911ca : ¬ Clean ([2,3,4,5,6,7,7,8,9,10] : List Int) ∧ doubled ([2,3,4,5,6,7,7,8,9,10] : List Int) = true ∧ ∃ l r, ([2,3,4,5,6,7,7,8,9,10] : List Int) = l ++ (7 : Int) :: (7 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_59a601b879bd : ¬ Clean ([1,5,13] : List Int) ∧ jumps ([1,5,13] : List Int) = true ∧ ∃ l a b r, ([1,5,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_963399ad0559 : ¬ Clean ([1,2,3,4,5,5,6] : List Int) ∧ doubled ([1,2,3,4,5,5,6] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,5,6] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_851ae2c117cb : ¬ Clean ([2,4,5,6,7,8] : List Int) ∧ jumps ([2,4,5,6,7,8] : List Int) = true ∧ ∃ l a b r, ([2,4,5,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0ccc73719f4c : ¬ Clean ([1,2,3,4,5,6,7,9,10,11] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_157bd5fe476c : ¬ Clean ([1,2,3,8,9,10] : List Int) ∧ jumps ([1,2,3,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_bc934301425b : ¬ Clean ([1,2,3,4,4,6,7] : List Int) ∧ doubled ([1,2,3,4,4,6,7] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,6,7] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_b4c5086d5f4e : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_395c9d61b6e2 : ¬ Clean ([2,3,4,6,7] : List Int) ∧ jumps ([2,3,4,6,7] : List Int) = true ∧ ∃ l a b r, ([2,3,4,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2d1c18a39ad4 : ¬ Clean ([1,2,3,11,12,13] : List Int) ∧ jumps ([1,2,3,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_70ac639ab41c : ¬ Clean ([1,2,3,4,5,6,7,8,9,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6c8af8b4522d : ¬ Clean ([1,2,3,4,5,6,7,8,9,24,25,26,27,28,29,30,31,32] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,24,25,26,27,28,29,30,31,32] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,24,25,26,27,28,29,30,31,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_bd15908a86ae : ¬ Clean ([2,2,3,4,5] : List Int) ∧ doubled ([2,2,3,4,5] : List Int) = true ∧ ∃ l r, ([2,2,3,4,5] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_3d11265fbbb6 : ¬ Clean ([1,2,8,9,10,11,12,13,14,16] : List Int) ∧ jumps ([1,2,8,9,10,11,12,13,14,16] : List Int) = true ∧ ∃ l a b r, ([1,2,8,9,10,11,12,13,14,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_04e3cf7fe8b7 : ¬ Clean ([1,2,3,6,7,8,9,10,11] : List Int) ∧ jumps ([1,2,3,6,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_14ff81955dbd : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,13,15,16,17,18,19,20,22,23,24,25,26,30,31,32,34,35,36,37,38,40,42,43,44] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,13,15,16,17,18,19,20,22,23,24,25,26,30,31,32,34,35,36,37,38,40,42,43,44] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,13,15,16,17,18,19,20,22,23,24,25,26,30,31,32,34,35,36,37,38,40,42,43,44] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2a21f89b917c : ¬ Clean ([1,2,3,4,5,6,7,8,9,15,16] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9aa08f029393 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6761e90d4552 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,21] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bdb60ae540c3 : ¬ Clean ([1,2,3,4,5,6,7,8,9,13] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_39b82a9482c6 : ¬ Clean ([1,4,5,7] : List Int) ∧ jumps ([1,4,5,7] : List Int) = true ∧ ∃ l a b r, ([1,4,5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_45094956d6eb : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,16] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e13d4ed83398 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,16,17,18,19,21,22,23,24,25] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,16,17,18,19,21,22,23,24,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,16,17,18,19,21,22,23,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_538fef5142a4 : ¬ Clean ([5,11,12,15,18] : List Int) ∧ jumps ([5,11,12,15,18] : List Int) = true ∧ ∃ l a b r, ([5,11,12,15,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_437979b38ee2 : ¬ Clean ([6,8,13] : List Int) ∧ jumps ([6,8,13] : List Int) = true ∧ ∃ l a b r, ([6,8,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_45382b3ad5f0 : ¬ Clean ([1,2,3,4,5,6,7,26,27] : List Int) ∧ jumps ([1,2,3,4,5,6,7,26,27] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,26,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b78cb09583a9 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a8c1d439546c : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e0a0e6bb5060 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19,20,21] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ffc786ab4614 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_40c7d224f001 : ¬ Clean ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fa7d4348fcf9 : ¬ Clean ([1,3,5] : List Int) ∧ jumps ([1,3,5] : List Int) = true ∧ ∃ l a b r, ([1,3,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2f78e82d0e2c : ¬ Clean ([1,2,3,6,7,8,9] : List Int) ∧ jumps ([1,2,3,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_de2ae1006a5b : ¬ Clean ([6,7,9] : List Int) ∧ jumps ([6,7,9] : List Int) = true ∧ ∃ l a b r, ([6,7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_27c95ea6321c : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,47,48,49,50,51,52,53,54,55] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,47,48,49,50,51,52,53,54,55] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,47,48,49,50,51,52,53,54,55] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9385ce90ac9e : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,14,15,16,17,18,19] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,14,15,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,14,15,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0d2d42067d1f : ¬ Clean ([2,3,4,5,7,8,9] : List Int) ∧ jumps ([2,3,4,5,7,8,9] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_85368cf58324 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26,27,28,29,30,31] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26,27,28,29,30,31] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26,27,28,29,30,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_98940a9cf068 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,10,11,12,13,14,15,16,17,18] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,10,11,12,13,14,15,16,17,18] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,10,11,12,13,14,15,16,17,18] : List Int) = l ++ (10 : Int) :: (10 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_c6c7ce82445d : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2986c139ae43 : ¬ Clean ([1,2,3,4,5,6,7,8,9,15,16,25,28,29,30] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,15,16,25,28,29,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,15,16,25,28,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4958d099fea5 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,17] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ebc9d871fc12 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,15] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f1af194dc4d8 : ¬ Clean ([1,8] : List Int) ∧ jumps ([1,8] : List Int) = true ∧ ∃ l a b r, ([1,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8c9b7fd1696e : ¬ Clean ([1,6,33] : List Int) ∧ jumps ([1,6,33] : List Int) = true ∧ ∃ l a b r, ([1,6,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b9f2597ed907 : ¬ Clean ([1,2,3,10,11,12,13,14,15] : List Int) ∧ jumps ([1,2,3,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_035fa4f3060a : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,17,18,19,20,21] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,17,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,17,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_650f1fdac191 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,16,18,19,20,22,23,24,25,26] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,16,18,19,20,22,23,24,25,26] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,16,18,19,20,22,23,24,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c7fcbd47d625 : ¬ Clean ([1,2,3,4,5,18,19] : List Int) ∧ jumps ([1,2,3,4,5,18,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d4a3a80f284a : ¬ Clean ([1,2,3,4,5,6,20] : List Int) ∧ jumps ([1,2,3,4,5,6,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8f9cd0839d10 : ¬ Clean ([1,7,8] : List Int) ∧ jumps ([1,7,8] : List Int) = true ∧ ∃ l a b r, ([1,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_c2ef6ce4651e : ¬ Clean ([1,2,3,4,5,9,16,16] : List Int) ∧ doubled ([1,2,3,4,5,9,16,16] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,9,16,16] : List Int) = l ++ (16 : Int) :: (16 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_5eae4b8e92d3 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,39,40,41,42] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,39,40,41,42] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,39,40,41,42] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3f88b2851392 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,28,29,30,31] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,28,29,30,31] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,28,29,30,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4fa0b0fc0d98 : ¬ Clean ([1,2,3,4,5,6,7,8,9,22,23,35] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,22,23,35] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,22,23,35] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3d9d2d7328ad : ¬ Clean ([1,2,3,4,5,6,8,9,10,11,12] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4064676a082d : ¬ Clean ([28,31] : List Int) ∧ jumps ([28,31] : List Int) = true ∧ ∃ l a b r, ([28,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_08649f01c177 : ¬ Clean ([1,2,3,4,5,6,8,9,10,13,14,15,16,17,18,19,20,21] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,13,14,15,16,17,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,13,14,15,16,17,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1c4e0a7275f9 : ¬ Clean ([1,2,3,4,5,6,7,8,9,14,22,27] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,14,22,27] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,14,22,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_12f6a8af3dc1 : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8bdd304919b0 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c2a2c78fbdee : ¬ Clean ([1,2,3,4,5,6,7,8,13] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5dd221fa7370 : ¬ Clean ([1,4,6,7] : List Int) ∧ jumps ([1,4,6,7] : List Int) = true ∧ ∃ l a b r, ([1,4,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6c2d9998ea4e : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29,30] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_34564e4ee754 : ¬ Clean ([1,2,8,9,10,11,12,13] : List Int) ∧ jumps ([1,2,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_37c54bbed48e : ¬ Clean ([5,10] : List Int) ∧ jumps ([5,10] : List Int) = true ∧ ∃ l a b r, ([5,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_830799ae4c3f : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4e119303c85b : ¬ Clean ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_baac66d78054 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4b440ff93e99 : ¬ Clean ([1,2,3,6,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) ∧ jumps ([1,2,3,6,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_b542a7d8d040 : ¬ Clean ([1,2,2,2] : List Int) ∧ doubled ([1,2,2,2] : List Int) = true ∧ ∃ l r, ([1,2,2,2] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_02987f96d335 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,16,19,24] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,16,19,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,16,19,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_13db93ca4ac5 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,16,17,18,21,23,24,25,29,31,32] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,16,17,18,21,23,24,25,29,31,32] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,16,17,18,21,23,24,25,29,31,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_73da0bcd556b : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,102,103,104,105,106,107,108,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,102,103,104,105,106,107,108,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,102,103,104,105,106,107,108,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_aa4aabeb29fa : ¬ Clean ([1,2,3,4,4,4] : List Int) ∧ doubled ([1,2,3,4,4,4] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,4] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_fa66d8801c93 : ¬ Clean ([1,2,3,3,11] : List Int) ∧ doubled ([1,2,3,3,11] : List Int) = true ∧ ∃ l r, ([1,2,3,3,11] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_bff8deb080b1 : ¬ Clean ([1,2,3,8,9,23,24,125] : List Int) ∧ jumps ([1,2,3,8,9,23,24,125] : List Int) = true ∧ ∃ l a b r, ([1,2,3,8,9,23,24,125] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9a5600932eb6 : ¬ Clean ([8,14,22,27] : List Int) ∧ jumps ([8,14,22,27] : List Int) = true ∧ ∃ l a b r, ([8,14,22,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6486b492c9ed : ¬ Clean ([2,3,4,5,6,8,9] : List Int) ∧ jumps ([2,3,4,5,6,8,9] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,6,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_698477a5ab0b : ¬ Clean ([2,3,4,6,7,8,9] : List Int) ∧ jumps ([2,3,4,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([2,3,4,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0dd305b0cfc4 : ¬ Clean ([1,2,3,4,5,6,7,8,14,15,16,17] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7cd45253e62f : ¬ Clean ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0546f428cb3f : ¬ Clean ([1,4,5,6,7,8,9,10,11,12] : List Int) ∧ jumps ([1,4,5,6,7,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6,7,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a1f7be003afd : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_57e2ced87dea : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,38,39,40,41,42,43] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,38,39,40,41,42,43] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,38,39,40,41,42,43] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fe4dbba417f4 : ¬ Clean ([14,39,40,41,42] : List Int) ∧ jumps ([14,39,40,41,42] : List Int) = true ∧ ∃ l a b r, ([14,39,40,41,42] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_948e5be99acc : ¬ Clean ([3,9] : List Int) ∧ jumps ([3,9] : List Int) = true ∧ ∃ l a b r, ([3,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9f6ba67c284b : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b3e64119da69 : ¬ Clean ([1,2,3,4,5,6,7,9,10,11,13,14,15,16,18,20,21,22,23,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11,13,14,15,16,18,20,21,22,23,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11,13,14,15,16,18,20,21,22,23,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d8ac9293d588 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,15,16,17] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_3bfccfdfbb49 : ¬ Clean ([1,2,2,2,4] : List Int) ∧ doubled ([1,2,2,2,4] : List Int) = true ∧ ∃ l r, ([1,2,2,2,4] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_3cdd22eeba84 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,13,15,16,17,19,20,21] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,13,15,16,17,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,13,15,16,17,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2d0af6deecbb : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,15,19,21,22] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,15,19,21,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,15,19,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ede870457d36 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_aec7d92c48c0 : ¬ Clean ([1,2,5,6,7,8,9,10,11] : List Int) ∧ jumps ([1,2,5,6,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_41dfd45f69d9 : ¬ Clean ([1,2,3,4,5,6,8,9,11,12,13,14,15,16] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_87a4ec8bfc03 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,51,52,53,54,55,56,57,58,59,60,61,62] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,51,52,53,54,55,56,57,58,59,60,61,62] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,51,52,53,54,55,56,57,58,59,60,61,62] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f84add9574d6 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12,13,14,15] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_94221104d02c : ¬ Clean ([9,10,12,14,15,31,32,38,39] : List Int) ∧ jumps ([9,10,12,14,15,31,32,38,39] : List Int) = true ∧ ∃ l a b r, ([9,10,12,14,15,31,32,38,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d4286a31d497 : ¬ Clean ([6,15] : List Int) ∧ jumps ([6,15] : List Int) = true ∧ ∃ l a b r, ([6,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_261d81dda7be : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d130065896ca : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_aa657a4c3a34 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,32,33,34,35,36,37,38,39] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,32,33,34,35,36,37,38,39] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,32,33,34,35,36,37,38,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_687c0c01643f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d0630f599b16 : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,13,14] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_57b41ad2e9f2 : ¬ Clean ([4,6,8,10,11] : List Int) ∧ jumps ([4,6,8,10,11] : List Int) = true ∧ ∃ l a b r, ([4,6,8,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c697d4487bf7 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_93af57cad3b4 : ¬ Clean ([1,2,2,3,4,5,6,7,8,9,10] : List Int) ∧ doubled ([1,2,2,3,4,5,6,7,8,9,10] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6,7,8,9,10] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_a31c62fdd689 : ¬ Clean ([1,3,4,5,7,8,9,11,12,13,14,15,16] : List Int) ∧ jumps ([1,3,4,5,7,8,9,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,7,8,9,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e16ff899d64a : ¬ Clean ([1,2,13,14] : List Int) ∧ jumps ([1,2,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_850611600e26 : ¬ Clean ([1,2,3,4,15,16] : List Int) ∧ jumps ([1,2,3,4,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ed7346c9b59a : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4f3ea59beebc : ¬ Clean ([1,2,3,4,5,6,7,11,111] : List Int) ∧ jumps ([1,2,3,4,5,6,7,11,111] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,11,111] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8ed86b8d7b8c : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,38,39,40,41] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,38,39,40,41] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,38,39,40,41] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2787408e7a3a : ¬ Clean ([7,8,10,11,12,26,29,30] : List Int) ∧ jumps ([7,8,10,11,12,26,29,30] : List Int) = true ∧ ∃ l a b r, ([7,8,10,11,12,26,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9df53212b257 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4595a1bbab04 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_818531740b6a : ¬ Clean ([1,7,8,9,10] : List Int) ∧ jumps ([1,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_de46189d3aa0 : ¬ Clean ([19,22] : List Int) ∧ jumps ([19,22] : List Int) = true ∧ ∃ l a b r, ([19,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c311af744f1f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,14,16,18,19,20,21,22] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,14,16,18,19,20,21,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,14,16,18,19,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_1423620a381e : ¬ Clean ([1,2,3,4,5,6,7,8,8,9,10,11,12,13,14,15,16,17] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,8,9,10,11,12,13,14,15,16,17] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,8,9,10,11,12,13,14,15,16,17] : List Int) = l ++ (8 : Int) :: (8 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_0eb45ed665af : ¬ Clean ([2,5] : List Int) ∧ jumps ([2,5] : List Int) = true ∧ ∃ l a b r, ([2,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b68a4746668d : ¬ Clean ([7,14,15] : List Int) ∧ jumps ([7,14,15] : List Int) = true ∧ ∃ l a b r, ([7,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1163b52a9048 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,17,41,52,54] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,17,41,52,54] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,17,41,52,54] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7fc07c44262e : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,19] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_7ed5c239b936 : ¬ Clean ([1,2,2,3,4,6] : List Int) ∧ doubled ([1,2,2,3,4,6] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,6] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_978821963526 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,23,24,26,27,28,29] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,23,24,26,27,28,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,23,24,26,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_112db9b3da97 : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fe50eff56672 : ¬ Clean ([1,2,3,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,23,24,25,26,27,28,29,30,31,32] : List Int) ∧ jumps ([1,2,3,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,23,24,25,26,27,28,29,30,31,32] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,23,24,25,26,27,28,29,30,31,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9216a720a172 : ¬ Clean ([1,2,3,4,5,6,7,8,14] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_751baf5bd379 : ¬ Clean ([1,2,3,4,5,6,8,9,10,12,13,14,15,16,17,18,19,20,21] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,12,13,14,15,16,17,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,12,13,14,15,16,17,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_178ae822a210 : ¬ Clean ([1,2,3,4,7,8,9,10,11,12,13,14,15] : List Int) ∧ jumps ([1,2,3,4,7,8,9,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,7,8,9,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_38a6c60d9eec : ¬ Clean ([4,15] : List Int) ∧ jumps ([4,15] : List Int) = true ∧ ∃ l a b r, ([4,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7c42f1031156 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6858419d3622 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,26,27] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,26,27] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,26,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5d9e7f0bef80 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ba172ddc907c : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,33,34,35] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,33,34,35] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,33,34,35] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_d3365dd661cf : ¬ Clean ([2,2] : List Int) ∧ doubled ([2,2] : List Int) = true ∧ ∃ l r, ([2,2] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_a93f1205540f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_34d3be550c72 : ¬ Clean ([1,7,8,9] : List Int) ∧ jumps ([1,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_a86b01cf6775 : ¬ Clean ([1,2,3,4,5,6,7,8,9,9,10] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,9,10] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,9,10] : List Int) = l ++ (9 : Int) :: (9 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_f31fa60b34a6 : ¬ Clean ([1,2,4,6,7,8] : List Int) ∧ jumps ([1,2,4,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,4,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1641a62effb5 : ¬ Clean ([1,2,5,99] : List Int) ∧ jumps ([1,2,5,99] : List Int) = true ∧ ∃ l a b r, ([1,2,5,99] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cc0e26b7fea1 : ¬ Clean ([1,2,99] : List Int) ∧ jumps ([1,2,99] : List Int) = true ∧ ∃ l a b r, ([1,2,99] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_98c9fbe391eb : ¬ Clean ([1,2,3,4,4,4,5] : List Int) ∧ doubled ([1,2,3,4,4,4,5] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,4,5] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_4f31ad8161ae : ¬ Clean ([1,2,5,6,7,8] : List Int) ∧ jumps ([1,2,5,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_87160efa30a7 : ¬ Clean ([1,2,3,4,5,6,7,8,9,9] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,9] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,9] : List Int) = l ++ (9 : Int) :: (9 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_0ddfb462642c : ¬ Clean ([1,2,3,4,10,10] : List Int) ∧ doubled ([1,2,3,4,10,10] : List Int) = true ∧ ∃ l r, ([1,2,3,4,10,10] : List Int) = l ++ (10 : Int) :: (10 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_530e199cebb9 : ¬ Clean ([2,3,4,5,6,7,8,10,11,12,13,14,15] : List Int) ∧ jumps ([2,3,4,5,6,7,8,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,6,7,8,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8a29c3470eff : ¬ Clean ([8,45] : List Int) ∧ jumps ([8,45] : List Int) = true ∧ ∃ l a b r, ([8,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_0dd0984d39da : ¬ Clean ([2,2,3,4,90] : List Int) ∧ doubled ([2,2,3,4,90] : List Int) = true ∧ ∃ l r, ([2,2,3,4,90] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_edaca8d6bc82 : ¬ Clean ([1,2,3,4,5,24,30] : List Int) ∧ jumps ([1,2,3,4,5,24,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,24,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_69488fd4bffd : ¬ Clean ([1,28] : List Int) ∧ jumps ([1,28] : List Int) = true ∧ ∃ l a b r, ([1,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f8130288942d : ¬ Clean ([3,6] : List Int) ∧ jumps ([3,6] : List Int) = true ∧ ∃ l a b r, ([3,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d85260ec0de1 : ¬ Clean ([1,2,3,4,6,8,9,10,11,12,13,14,15,16] : List Int) ∧ jumps ([1,2,3,4,6,8,9,10,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,8,9,10,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_db0479366244 : ¬ Clean ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c968c112ba77 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_7f4dc6572c05 : ¬ Clean ([1,2,3,4,6,6,7,8,9,10,11,12] : List Int) ∧ doubled ([1,2,3,4,6,6,7,8,9,10,11,12] : List Int) = true ∧ ∃ l r, ([1,2,3,4,6,6,7,8,9,10,11,12] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_b89de727bd16 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,22,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,22,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,22,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45] : List Int) = l ++ (22 : Int) :: (22 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_3451b87adaf3 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_49c8566f4da7 : ¬ Clean ([1,2,2,5,7,8,9,12,13] : List Int) ∧ doubled ([1,2,2,5,7,8,9,12,13] : List Int) = true ∧ ∃ l r, ([1,2,2,5,7,8,9,12,13] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_5c0618d998cb : ¬ Clean ([1,2,4,5,6,10] : List Int) ∧ jumps ([1,2,4,5,6,10] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fa68ba803e5b : ¬ Clean ([1,2,3,4,11,12,13,14,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,51,52,61,62,63,64,71,72,73,81,82,83,84,90] : List Int) ∧ jumps ([1,2,3,4,11,12,13,14,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,51,52,61,62,63,64,71,72,73,81,82,83,84,90] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,11,12,13,14,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,51,52,61,62,63,64,71,72,73,81,82,83,84,90] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_145cb686f8f3 : ¬ Clean ([1,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) ∧ jumps ([1,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f4d28d264ddc : ¬ Clean ([1,2,3,4,59] : List Int) ∧ jumps ([1,2,3,4,59] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,59] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8313d0174fc6 : ¬ Clean ([1,2,3,4,5,12,13,14,16] : List Int) ∧ jumps ([1,2,3,4,5,12,13,14,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,12,13,14,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7848fb025833 : ¬ Clean ([12,13,14,15,28] : List Int) ∧ jumps ([12,13,14,15,28] : List Int) = true ∧ ∃ l a b r, ([12,13,14,15,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_f0938464d9d0 : ¬ Clean ([2,2,3] : List Int) ∧ doubled ([2,2,3] : List Int) = true ∧ ∃ l r, ([2,2,3] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_b193a4269137 : ¬ Clean ([34,46] : List Int) ∧ jumps ([34,46] : List Int) = true ∧ ∃ l a b r, ([34,46] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_54f677940d00 : ¬ Clean ([2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28] : List Int) ∧ jumps ([2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_85e3df37e755 : ¬ Clean ([1,2,2,30] : List Int) ∧ doubled ([1,2,2,30] : List Int) = true ∧ ∃ l r, ([1,2,2,30] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_4e93aa6e30b5 : ¬ Clean ([18,65] : List Int) ∧ jumps ([18,65] : List Int) = true ∧ ∃ l a b r, ([18,65] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d0be40b4434a : ¬ Clean ([1,2,4,6,7,9,11,12,13,14,15,16,17,18,20,21,22,23,24,26,27,28,30,31,32,33,36,39,41,43,45] : List Int) ∧ jumps ([1,2,4,6,7,9,11,12,13,14,15,16,17,18,20,21,22,23,24,26,27,28,30,31,32,33,36,39,41,43,45] : List Int) = true ∧ ∃ l a b r, ([1,2,4,6,7,9,11,12,13,14,15,16,17,18,20,21,22,23,24,26,27,28,30,31,32,33,36,39,41,43,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_89d096ab03e5 : ¬ Clean ([2,46] : List Int) ∧ jumps ([2,46] : List Int) = true ∧ ∃ l a b r, ([2,46] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d084a35335d8 : ¬ Clean ([10,45] : List Int) ∧ jumps ([10,45] : List Int) = true ∧ ∃ l a b r, ([10,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0c3b5643af5f : ¬ Clean ([1,45] : List Int) ∧ jumps ([1,45] : List Int) = true ∧ ∃ l a b r, ([1,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_61f49b86fd71 : ¬ Clean ([1,2,3,7,8,9] : List Int) ∧ jumps ([1,2,3,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_844f90b11259 : ¬ Clean ([1,2,3,4,6,7,8,9,10,11,12,13,14] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_17f86994c8d9 : ¬ Clean ([1,2,3,4,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) ∧ jumps ([1,2,3,4,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e2a775d7aeb5 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c070bcb60327 : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,13,14,15] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_d70fd74c5cd9 : ¬ Clean ([30,30] : List Int) ∧ doubled ([30,30] : List Int) = true ∧ ∃ l r, ([30,30] : List Int) = l ++ (30 : Int) :: (30 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_57ed775ae208 : ¬ Clean ([1,2,30] : List Int) ∧ jumps ([1,2,30] : List Int) = true ∧ ∃ l a b r, ([1,2,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9f87e312deb9 : ¬ Clean ([1,3,45] : List Int) ∧ jumps ([1,3,45] : List Int) = true ∧ ∃ l a b r, ([1,3,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ae6ed91919f8 : ¬ Clean ([1,2,3,4,5,6,7,8,15,30] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,15,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,15,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_30aa31374b31 : ¬ Clean ([1,2,3,4,5,6,7,8,30] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cc05ce30977c : ¬ Clean ([30,60] : List Int) ∧ jumps ([30,60] : List Int) = true ∧ ∃ l a b r, ([30,60] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8eee8661b847 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,15] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_dd9aa1fa9434 : ¬ Clean ([1,2,2,2,3,3,4,4,5] : List Int) ∧ doubled ([1,2,2,2,3,3,4,4,5] : List Int) = true ∧ ∃ l r, ([1,2,2,2,3,3,4,4,5] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_e0cc3406a7b5 : ¬ Clean ([18,30,30] : List Int) ∧ doubled ([18,30,30] : List Int) = true ∧ ∃ l r, ([18,30,30] : List Int) = l ++ (30 : Int) :: (30 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_4a29036dd988 : ¬ Clean ([91,506] : List Int) ∧ jumps ([91,506] : List Int) = true ∧ ∃ l a b r, ([91,506] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_72bc71d9590d : ¬ Clean ([30,90] : List Int) ∧ jumps ([30,90] : List Int) = true ∧ ∃ l a b r, ([30,90] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_513e965fa7bf : ¬ Clean ([4,30,360] : List Int) ∧ jumps ([4,30,360] : List Int) = true ∧ ∃ l a b r, ([4,30,360] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fd742693b9fe : ¬ Clean ([9,14,17] : List Int) ∧ jumps ([9,14,17] : List Int) = true ∧ ∃ l a b r, ([9,14,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1dd37f169fb5 : ¬ Clean ([1,5,6,11,12,13,14,16,17,18,20,21,22,24] : List Int) ∧ jumps ([1,5,6,11,12,13,14,16,17,18,20,21,22,24] : List Int) = true ∧ ∃ l a b r, ([1,5,6,11,12,13,14,16,17,18,20,21,22,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_1539bd3244a7 : ¬ Clean ([1,3,3] : List Int) ∧ doubled ([1,3,3] : List Int) = true ∧ ∃ l r, ([1,3,3] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_8ec450faafcb : ¬ Clean ([5,5,6] : List Int) ∧ doubled ([5,5,6] : List Int) = true ∧ ∃ l r, ([5,5,6] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_6ee7c175a06a : ¬ Clean ([2,3,5,6,7,8] : List Int) ∧ jumps ([2,3,5,6,7,8] : List Int) = true ∧ ∃ l a b r, ([2,3,5,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dd0435949a68 : ¬ Clean ([20,25,26] : List Int) ∧ jumps ([20,25,26] : List Int) = true ∧ ∃ l a b r, ([20,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_25f76a9702e2 : ¬ Clean ([12,17] : List Int) ∧ jumps ([12,17] : List Int) = true ∧ ∃ l a b r, ([12,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_d5eb2e553c88 : ¬ Clean ([1,2,2,3,3,4,4,5,8,9] : List Int) ∧ doubled ([1,2,2,3,3,4,4,5,8,9] : List Int) = true ∧ ∃ l r, ([1,2,2,3,3,4,4,5,8,9] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_45d7891cbf08 : ¬ Clean ([2,4] : List Int) ∧ jumps ([2,4] : List Int) = true ∧ ∃ l a b r, ([2,4] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3d4b27c8e887 : ¬ Clean ([1,3,5,7] : List Int) ∧ jumps ([1,3,5,7] : List Int) = true ∧ ∃ l a b r, ([1,3,5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f193dfd77944 : ¬ Clean ([3,4,7,8,9,10,12] : List Int) ∧ jumps ([3,4,7,8,9,10,12] : List Int) = true ∧ ∃ l a b r, ([3,4,7,8,9,10,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_45b4e20027dd : ¬ Clean ([1,3,4,9,10] : List Int) ∧ jumps ([1,3,4,9,10] : List Int) = true ∧ ∃ l a b r, ([1,3,4,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_714a9e56bc8a : ¬ Clean ([1,3,4,5,7,8] : List Int) ∧ jumps ([1,3,4,5,7,8] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_58cdda5c4386 : ¬ Clean ([2,3,4,6,9] : List Int) ∧ jumps ([2,3,4,6,9] : List Int) = true ∧ ∃ l a b r, ([2,3,4,6,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_511a61903f40 : ¬ Clean ([5,7] : List Int) ∧ jumps ([5,7] : List Int) = true ∧ ∃ l a b r, ([5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b323b0354ac9 : ¬ Clean ([1,2,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b4377700f5b6 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,48,49,50,51] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,48,49,50,51] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,48,49,50,51] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4119a3177aa3 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,57,58,59,60,61,62,63,64,65,66,67,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,57,58,59,60,61,62,63,64,65,66,67,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,57,58,59,60,61,62,63,64,65,66,67,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_a1208f0bc529 : ¬ Clean ([1,2,2,3,4,5,6,7] : List Int) ∧ doubled ([1,2,2,3,4,5,6,7] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6,7] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_22338760aed2 : ¬ Clean ([506,506] : List Int) ∧ doubled ([506,506] : List Int) = true ∧ ∃ l r, ([506,506] : List Int) = l ++ (506 : Int) :: (506 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_6262fffdee51 : ¬ Clean ([6,8,9,21,28] : List Int) ∧ jumps ([6,8,9,21,28] : List Int) = true ∧ ∃ l a b r, ([6,8,9,21,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c084a9b8ec32 : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fec2658321b3 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,81,82,83,84,85,86,87,88,89,90,91] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,81,82,83,84,85,86,87,88,89,90,91] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,81,82,83,84,85,86,87,88,89,90,91] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_00875f34357a : ¬ Clean ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9ed2eff3d2d4 : ¬ Clean ([1,2,3,4,6,7,8,9,10,11,12,13] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d9580fe8015f : ¬ Clean ([3,10,23,28,29,32] : List Int) ∧ jumps ([3,10,23,28,29,32] : List Int) = true ∧ ∃ l a b r, ([3,10,23,28,29,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_69798c08602f : ¬ Clean ([12,14,18,19,25,26,37,38,39,44,46,48] : List Int) ∧ jumps ([12,14,18,19,25,26,37,38,39,44,46,48] : List Int) = true ∧ ∃ l a b r, ([12,14,18,19,25,26,37,38,39,44,46,48] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_473c58ef1fcb : ¬ Clean ([41,43,47] : List Int) ∧ jumps ([41,43,47] : List Int) = true ∧ ∃ l a b r, ([41,43,47] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3fa3eb952e06 : ¬ Clean ([9,10,18] : List Int) ∧ jumps ([9,10,18] : List Int) = true ∧ ∃ l a b r, ([9,10,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_02ed7b39b80b : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9293cfc803cc : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,25,28,29,30,31,32,33,34,35,37] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,25,28,29,30,31,32,33,34,35,37] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,25,28,29,30,31,32,33,34,35,37] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e898b2a10c60 : ¬ Clean ([1,2,3,4,5,6,7,8,19,20,21] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c3105c1806a5 : ¬ Clean ([1,2,3,4,5,6,7,8,20,21,22] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,20,21,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_89155c365b82 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8215696f282c : ¬ Clean ([1,2,3,4,5,6,10,12,13,14,15,16] : List Int) ∧ jumps ([1,2,3,4,5,6,10,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,10,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4055dff5d14f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e881b3512362 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,27,28] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,27,28] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f9f92392c183 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,38,39,40,41,42] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,38,39,40,41,42] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,38,39,40,41,42] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e14cb77d534a : ¬ Clean ([4,7] : List Int) ∧ jumps ([4,7] : List Int) = true ∧ ∃ l a b r, ([4,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c1487aa73802 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1cf7c47016a2 : ¬ Clean ([4,11] : List Int) ∧ jumps ([4,11] : List Int) = true ∧ ∃ l a b r, ([4,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_00d20c70cc82 : ¬ Clean ([2,3,4,5,6,7,8,9,11,12,13,14,15] : List Int) ∧ jumps ([2,3,4,5,6,7,8,9,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,6,7,8,9,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c752edcf0b2b : ¬ Clean ([2,33] : List Int) ∧ jumps ([2,33] : List Int) = true ∧ ∃ l a b r, ([2,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2051965e2f39 : ¬ Clean ([5,7,13,14,15,17,18] : List Int) ∧ jumps ([5,7,13,14,15,17,18] : List Int) = true ∧ ∃ l a b r, ([5,7,13,14,15,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_27ec4beb7855 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_89de9c810b6b : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2544fa347e08 : ¬ Clean ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_33e07717b112 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c51f5792f780 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_203ccebdd713 : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1d73afc45e06 : ¬ Clean ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_52843c3dc61e : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ab42486bab02 : ¬ Clean ([1,2,3,6,7,8,9,10,12] : List Int) ∧ jumps ([1,2,3,6,7,8,9,10,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,7,8,9,10,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7e83fcc5ee50 : ¬ Clean ([1,2,3,4,5,6,7,8,9,18] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_13354eb1adc5 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,19,20] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c9e55d4aa9d2 : ¬ Clean ([1,2,3,4,5,6,7,40] : List Int) ∧ jumps ([1,2,3,4,5,6,7,40] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,40] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f5d5a4bfe76a : ¬ Clean ([1,2,3,4,5,6,7,8,42] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,42] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,42] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_76cbaed17995 : ¬ Clean ([1,2,3,43,44,45,46,47,48] : List Int) ∧ jumps ([1,2,3,43,44,45,46,47,48] : List Int) = true ∧ ∃ l a b r, ([1,2,3,43,44,45,46,47,48] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f4331434ddbe : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,220,221,222,223,224,225,226,227,228,229,230,231,232,233,234,235,236,237,238,239,240,241,242,243,244,245,246,247,248,249,250,251,252,253,254,255,256,257,258,259,260,261,262,263,264,265,266,267,268,269,270,271,272,273,274,275,276,277,278,279,280,281,282,283,284,285,286,287,288,289,290,291,292,293,294,295,296,297,298,299,300,301,302,303,304,305,306,307,308,309,310,311,312,313,314,315,316,317,318,319,320,321,322,323,324,325,326,327,328,329,330,331,332,333,334,335,336,337,338,339,340,341,342,343,344,345,346,347,348,349,350,351,352,353,354,355,356,357,358,359,360,361,362,363,364,365,366,367,368,369,370,371,372,373,374,375,376,377,378,379,380,381,382,383,384,385,386,387,388,389,390,391,392,393,394,395,396,397,398,399,400,401,402,403,404,405,406,407,408,409,410,411,412,413,414,415,416,417,418,419,420,421,422,423,424,425,426,427,428,429,430,431,432,433,434,435,436,437,438,439,440,441,442,443,444,445,446,447,448,449,450,451,452,453,454,455,456,457,458,459,460,461,462,463,464,465,466,467,468,469,470,471,472,473,474,475,476,477,478,479,480,481,482,483,484,485,487,488,489,490,491,492,493,494,495,496,497,498,499,500,501,502,503,504,505,506,507,508,509,510,511,512,513,514,515,516,517,518,519,521,522,523,524,525,526,527,528,529,530,531,532,533,534,535,536,537,538,539,540,541,542,543,544,545,546,547,548,549,550,551,552,553,554,555,556,557,558,559,560,561,562,563,564,565,566,567,568,569,570,571,572,573,574,575,576,577,578,579,580,581,582,583,584,585,586,587,588,589,590,591,592,593,594,595,596,597,598,599,600,601,602,603,604,605,606,607,608,609,610,611,612,613,614,615,616,617,618,619,620,621,622,623,624,625,626,627,628,629,630,631,632,633,634,635,636,637,638,639,640,641,642,643,644,645,646,647,648,649,650,651,652,653,654,655,656,657,658,659,661,662,663,664,665,666,667,668,669,670,671,672,673,674,675,676,677,678,679,680,681,682,684,685,686,687,688,689,690,691,692,693,694,695,696,697,698,699,700,701,702,703,704,705,706,707,708,709,710,711,712,713,714,715,716,717,718,719,720,721,722,723,724,725,726,727,728,729,730,731,732,733,734,735,736,737,738,739,740,741,742,743,744,745,746,747,748,749,750,751,752,753,754,755,756,757,758,759,760,761,762,763,764,765,766,767,768,769,770,771,772,773,775,776,777,778,779,780,781,782,783,784,785,786,787,788,789,790,791,792,793,794,795,796,797,798,799,800,801,802,803,804,805,806,807,808,809,810,811,812,813,814,815,816,817,818,819,820,821,822,823,824,825,826,827,828,829,830,831,832,833,834,835,836,837,838,839,840,841,842,843,844,845,846,847,848,849,850,851,852,853,854,855,856,857,858,859,860,861,862,863,864,865,866,867,868,869,870,871,872,873,874,875,876,877,878,879,880,881,882,883,884,885,886,887,888,889,890,891,892,893,894,895,896,897,898,899,900,901,902,903,904,905,906,907,908,909,910,911,912,913,914,915,916,917,918,919,920,921,922,923,924,925,926,927,928,929,930,931,932,933,934,935,936,937,938,939,940,942,943,944,945,946,947,948,949,950,951,952,953,954,955,956,957,958,959,960,961,962,963,964,965,966,967,968,969,970,971,972,973,974,975,976,977,978,979,980,981,982,983,984,985,986,987,988,989,990,991,992,993,994,995,996,997,998,999] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,220,221,222,223,224,225,226,227,228,229,230,231,232,233,234,235,236,237,238,239,240,241,242,243,244,245,246,247,248,249,250,251,252,253,254,255,256,257,258,259,260,261,262,263,264,265,266,267,268,269,270,271,272,273,274,275,276,277,278,279,280,281,282,283,284,285,286,287,288,289,290,291,292,293,294,295,296,297,298,299,300,301,302,303,304,305,306,307,308,309,310,311,312,313,314,315,316,317,318,319,320,321,322,323,324,325,326,327,328,329,330,331,332,333,334,335,336,337,338,339,340,341,342,343,344,345,346,347,348,349,350,351,352,353,354,355,356,357,358,359,360,361,362,363,364,365,366,367,368,369,370,371,372,373,374,375,376,377,378,379,380,381,382,383,384,385,386,387,388,389,390,391,392,393,394,395,396,397,398,399,400,401,402,403,404,405,406,407,408,409,410,411,412,413,414,415,416,417,418,419,420,421,422,423,424,425,426,427,428,429,430,431,432,433,434,435,436,437,438,439,440,441,442,443,444,445,446,447,448,449,450,451,452,453,454,455,456,457,458,459,460,461,462,463,464,465,466,467,468,469,470,471,472,473,474,475,476,477,478,479,480,481,482,483,484,485,487,488,489,490,491,492,493,494,495,496,497,498,499,500,501,502,503,504,505,506,507,508,509,510,511,512,513,514,515,516,517,518,519,521,522,523,524,525,526,527,528,529,530,531,532,533,534,535,536,537,538,539,540,541,542,543,544,545,546,547,548,549,550,551,552,553,554,555,556,557,558,559,560,561,562,563,564,565,566,567,568,569,570,571,572,573,574,575,576,577,578,579,580,581,582,583,584,585,586,587,588,589,590,591,592,593,594,595,596,597,598,599,600,601,602,603,604,605,606,607,608,609,610,611,612,613,614,615,616,617,618,619,620,621,622,623,624,625,626,627,628,629,630,631,632,633,634,635,636,637,638,639,640,641,642,643,644,645,646,647,648,649,650,651,652,653,654,655,656,657,658,659,661,662,663,664,665,666,667,668,669,670,671,672,673,674,675,676,677,678,679,680,681,682,684,685,686,687,688,689,690,691,692,693,694,695,696,697,698,699,700,701,702,703,704,705,706,707,708,709,710,711,712,713,714,715,716,717,718,719,720,721,722,723,724,725,726,727,728,729,730,731,732,733,734,735,736,737,738,739,740,741,742,743,744,745,746,747,748,749,750,751,752,753,754,755,756,757,758,759,760,761,762,763,764,765,766,767,768,769,770,771,772,773,775,776,777,778,779,780,781,782,783,784,785,786,787,788,789,790,791,792,793,794,795,796,797,798,799,800,801,802,803,804,805,806,807,808,809,810,811,812,813,814,815,816,817,818,819,820,821,822,823,824,825,826,827,828,829,830,831,832,833,834,835,836,837,838,839,840,841,842,843,844,845,846,847,848,849,850,851,852,853,854,855,856,857,858,859,860,861,862,863,864,865,866,867,868,869,870,871,872,873,874,875,876,877,878,879,880,881,882,883,884,885,886,887,888,889,890,891,892,893,894,895,896,897,898,899,900,901,902,903,904,905,906,907,908,909,910,911,912,913,914,915,916,917,918,919,920,921,922,923,924,925,926,927,928,929,930,931,932,933,934,935,936,937,938,939,940,942,943,944,945,946,947,948,949,950,951,952,953,954,955,956,957,958,959,960,961,962,963,964,965,966,967,968,969,970,971,972,973,974,975,976,977,978,979,980,981,982,983,984,985,986,987,988,989,990,991,992,993,994,995,996,997,998,999] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,220,221,222,223,224,225,226,227,228,229,230,231,232,233,234,235,236,237,238,239,240,241,242,243,244,245,246,247,248,249,250,251,252,253,254,255,256,257,258,259,260,261,262,263,264,265,266,267,268,269,270,271,272,273,274,275,276,277,278,279,280,281,282,283,284,285,286,287,288,289,290,291,292,293,294,295,296,297,298,299,300,301,302,303,304,305,306,307,308,309,310,311,312,313,314,315,316,317,318,319,320,321,322,323,324,325,326,327,328,329,330,331,332,333,334,335,336,337,338,339,340,341,342,343,344,345,346,347,348,349,350,351,352,353,354,355,356,357,358,359,360,361,362,363,364,365,366,367,368,369,370,371,372,373,374,375,376,377,378,379,380,381,382,383,384,385,386,387,388,389,390,391,392,393,394,395,396,397,398,399,400,401,402,403,404,405,406,407,408,409,410,411,412,413,414,415,416,417,418,419,420,421,422,423,424,425,426,427,428,429,430,431,432,433,434,435,436,437,438,439,440,441,442,443,444,445,446,447,448,449,450,451,452,453,454,455,456,457,458,459,460,461,462,463,464,465,466,467,468,469,470,471,472,473,474,475,476,477,478,479,480,481,482,483,484,485,487,488,489,490,491,492,493,494,495,496,497,498,499,500,501,502,503,504,505,506,507,508,509,510,511,512,513,514,515,516,517,518,519,521,522,523,524,525,526,527,528,529,530,531,532,533,534,535,536,537,538,539,540,541,542,543,544,545,546,547,548,549,550,551,552,553,554,555,556,557,558,559,560,561,562,563,564,565,566,567,568,569,570,571,572,573,574,575,576,577,578,579,580,581,582,583,584,585,586,587,588,589,590,591,592,593,594,595,596,597,598,599,600,601,602,603,604,605,606,607,608,609,610,611,612,613,614,615,616,617,618,619,620,621,622,623,624,625,626,627,628,629,630,631,632,633,634,635,636,637,638,639,640,641,642,643,644,645,646,647,648,649,650,651,652,653,654,655,656,657,658,659,661,662,663,664,665,666,667,668,669,670,671,672,673,674,675,676,677,678,679,680,681,682,684,685,686,687,688,689,690,691,692,693,694,695,696,697,698,699,700,701,702,703,704,705,706,707,708,709,710,711,712,713,714,715,716,717,718,719,720,721,722,723,724,725,726,727,728,729,730,731,732,733,734,735,736,737,738,739,740,741,742,743,744,745,746,747,748,749,750,751,752,753,754,755,756,757,758,759,760,761,762,763,764,765,766,767,768,769,770,771,772,773,775,776,777,778,779,780,781,782,783,784,785,786,787,788,789,790,791,792,793,794,795,796,797,798,799,800,801,802,803,804,805,806,807,808,809,810,811,812,813,814,815,816,817,818,819,820,821,822,823,824,825,826,827,828,829,830,831,832,833,834,835,836,837,838,839,840,841,842,843,844,845,846,847,848,849,850,851,852,853,854,855,856,857,858,859,860,861,862,863,864,865,866,867,868,869,870,871,872,873,874,875,876,877,878,879,880,881,882,883,884,885,886,887,888,889,890,891,892,893,894,895,896,897,898,899,900,901,902,903,904,905,906,907,908,909,910,911,912,913,914,915,916,917,918,919,920,921,922,923,924,925,926,927,928,929,930,931,932,933,934,935,936,937,938,939,940,942,943,944,945,946,947,948,949,950,951,952,953,954,955,956,957,958,959,960,961,962,963,964,965,966,967,968,969,970,971,972,973,974,975,976,977,978,979,980,981,982,983,984,985,986,987,988,989,990,991,992,993,994,995,996,997,998,999] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0056b6c357f3 : ¬ Clean ([1,2,3,4,5,6,7,8,9,16] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8f23f8f7b4a7 : ¬ Clean ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_800d00fda976 : ¬ Clean ([2,10] : List Int) ∧ jumps ([2,10] : List Int) = true ∧ ∃ l a b r, ([2,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f9b5b182f1dc : ¬ Clean ([1,2,3,4,5,6,7,8,9,30] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d6005b5421f1 : ¬ Clean ([1,2,106,107] : List Int) ∧ jumps ([1,2,106,107] : List Int) = true ∧ ∃ l a b r, ([1,2,106,107] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7bbdfd700286 : ¬ Clean ([1,5,6,7,8] : List Int) ∧ jumps ([1,5,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,5,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5ed4fe0eacf3 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,73,74,75,76,77,78,79,80,81,82,84,85,86,87,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,73,74,75,76,77,78,79,80,81,82,84,85,86,87,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,73,74,75,76,77,78,79,80,81,82,84,85,86,87,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_492ad771ce7e : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_20c6bc129b94 : ¬ Clean ([1,3,4,6] : List Int) ∧ jumps ([1,3,4,6] : List Int) = true ∧ ∃ l a b r, ([1,3,4,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2183c16eb993 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,58,59] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,58,59] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,58,59] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_77d270d99ee9 : ¬ Clean ([34,35,53,54,55,56,57,60,61,62,63,64,65,66,67,68] : List Int) ∧ jumps ([34,35,53,54,55,56,57,60,61,62,63,64,65,66,67,68] : List Int) = true ∧ ∃ l a b r, ([34,35,53,54,55,56,57,60,61,62,63,64,65,66,67,68] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_410e58920c39 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c2d5cd8bb5fe : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_20f400f811a2 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2e1c44ec5086 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,18,19,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,18,19,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,18,19,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f4cbec74803a : ¬ Clean ([16,20] : List Int) ∧ jumps ([16,20] : List Int) = true ∧ ∃ l a b r, ([16,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3457d6dfa6bd : ¬ Clean ([16,20,21] : List Int) ∧ jumps ([16,20,21] : List Int) = true ∧ ∃ l a b r, ([16,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_66289c483319 : ¬ Clean ([1,2,3,4,7,11,25,38] : List Int) ∧ jumps ([1,2,3,4,7,11,25,38] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,7,11,25,38] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_adcb6b50638f : ¬ Clean ([1,7,37] : List Int) ∧ jumps ([1,7,37] : List Int) = true ∧ ∃ l a b r, ([1,7,37] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9acc98393a9c : ¬ Clean ([1,3,7] : List Int) ∧ jumps ([1,3,7] : List Int) = true ∧ ∃ l a b r, ([1,3,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7c7d97be835c : ¬ Clean ([1,2,6,7,11,12,13,14,15,16,18,19,20,21,22,23,26,28,33,36] : List Int) ∧ jumps ([1,2,6,7,11,12,13,14,15,16,18,19,20,21,22,23,26,28,33,36] : List Int) = true ∧ ∃ l a b r, ([1,2,6,7,11,12,13,14,15,16,18,19,20,21,22,23,26,28,33,36] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_fb1ab82c1312 : ¬ Clean ([1,2,2,4,5,6,7,12,13,14,15,16,17,18,19,20,22,23,24,25] : List Int) ∧ doubled ([1,2,2,4,5,6,7,12,13,14,15,16,17,18,19,20,22,23,24,25] : List Int) = true ∧ ∃ l r, ([1,2,2,4,5,6,7,12,13,14,15,16,17,18,19,20,22,23,24,25] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_806f398e35a3 : ¬ Clean ([1,2,5,6,7,8,9,10,11,12,16] : List Int) ∧ jumps ([1,2,5,6,7,8,9,10,11,12,16] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,8,9,10,11,12,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_04eefd836eaa : ¬ Clean ([1,2,5,6,7,8,9] : List Int) ∧ jumps ([1,2,5,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_45eaa2b6714d : ¬ Clean ([1,2,4,5,7,9] : List Int) ∧ jumps ([1,2,4,5,7,9] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fc5dad7b173a : ¬ Clean ([1,2,6,7,8,9] : List Int) ∧ jumps ([1,2,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bf9a3f78fd8d : ¬ Clean ([1,3,5,6,8] : List Int) ∧ jumps ([1,3,5,6,8] : List Int) = true ∧ ∃ l a b r, ([1,3,5,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_81248826ccc4 : ¬ Clean ([3,5,6,8,9,10] : List Int) ∧ jumps ([3,5,6,8,9,10] : List Int) = true ∧ ∃ l a b r, ([3,5,6,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b7e445b88099 : ¬ Clean ([2,4,10] : List Int) ∧ jumps ([2,4,10] : List Int) = true ∧ ∃ l a b r, ([2,4,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1da29c67f0fe : ¬ Clean ([1,2,10] : List Int) ∧ jumps ([1,2,10] : List Int) = true ∧ ∃ l a b r, ([1,2,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2ae922deec3f : ¬ Clean ([3,8,10] : List Int) ∧ jumps ([3,8,10] : List Int) = true ∧ ∃ l a b r, ([3,8,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_7d1602b3401e : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,42,43,43,44,45,46,47,47,48,49,50,51,52,53,54,55,57,58,59,60,61,62] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,42,43,43,44,45,46,47,47,48,49,50,51,52,53,54,55,57,58,59,60,61,62] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,42,43,43,44,45,46,47,47,48,49,50,51,52,53,54,55,57,58,59,60,61,62] : List Int) = l ++ (43 : Int) :: (43 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_de3c2e8c5071 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,15] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3d5196cb2466 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,37,38,39,40,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,61,62,63,64,65] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,37,38,39,40,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,61,62,63,64,65] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,37,38,39,40,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,61,62,63,64,65] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_20ec8257aac5 : ¬ Clean ([1,5,6,7,8,9] : List Int) ∧ jumps ([1,5,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,5,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_056a090f4c5f : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_530237f5c564 : ¬ Clean ([1,2,3,4,8,9] : List Int) ∧ jumps ([1,2,3,4,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c90d722e8099 : ¬ Clean ([1,2,3,4,6,8,9,12,13,15,16,19,20,21,22,23] : List Int) ∧ jumps ([1,2,3,4,6,8,9,12,13,15,16,19,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,8,9,12,13,15,16,19,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4aac140eb472 : ¬ Clean ([1,2,4,5,7] : List Int) ∧ jumps ([1,2,4,5,7] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5415e24b205f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_b796642f1991 : ¬ Clean ([10,10] : List Int) ∧ doubled ([10,10] : List Int) = true ∧ ∃ l r, ([10,10] : List Int) = l ++ (10 : Int) :: (10 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_cbbb50dbe455 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2d96bf944537 : ¬ Clean ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cbad1aee9167 : ¬ Clean ([1,4,6,7,8] : List Int) ∧ jumps ([1,4,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,4,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_f0832b815306 : ¬ Clean ([1,2,3,3,4,5,6,7,8,9,10] : List Int) ∧ doubled ([1,2,3,3,4,5,6,7,8,9,10] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,5,6,7,8,9,10] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_ce4b0171eab7 : ¬ Clean ([1,2,3,4,6,7,8,9,10,11,12] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7b1804bb8004 : ¬ Clean ([1,2,3,7,8,9,10,11] : List Int) ∧ jumps ([1,2,3,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_05443db337ab : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,110] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,110] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,110] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_22d9c54e6381 : ¬ Clean ([2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,18,19,20] : List Int) ∧ jumps ([2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a83304b12e6f : ¬ Clean ([1,2,3,4,5,6,7,8,9,12,13,14] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d14f1b3d97cc : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,45] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,45] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_35b67815b25c : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_627b34058610 : ¬ Clean ([8,9,21] : List Int) ∧ jumps ([8,9,21] : List Int) = true ∧ ∃ l a b r, ([8,9,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8bf47595ddc0 : ¬ Clean ([2,4,12] : List Int) ∧ jumps ([2,4,12] : List Int) = true ∧ ∃ l a b r, ([2,4,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bcc37ed2dfd8 : ¬ Clean ([1,2,3,6,7,8,9,10] : List Int) ∧ jumps ([1,2,3,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8d7e433b36cf : ¬ Clean ([3,4,11] : List Int) ∧ jumps ([3,4,11] : List Int) = true ∧ ∃ l a b r, ([3,4,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_29b35fee9f8f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,25,26,27,28,29,30] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,25,26,27,28,29,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,25,26,27,28,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7f808b8d247e : ¬ Clean ([1,2,3,4,6,7,8,9,10,11] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1fad0a963452 : ¬ Clean ([1,3,4,5,6,8,9] : List Int) ∧ jumps ([1,3,4,5,6,8,9] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7bdde9a86b0d : ¬ Clean ([1,3,4,5,6,7,8,9,10,11,12,13,14,15] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b30d053c53dd : ¬ Clean ([4,6,9,10,16,17,20,45,50,51,55,60,61,63,67,69] : List Int) ∧ jumps ([4,6,9,10,16,17,20,45,50,51,55,60,61,63,67,69] : List Int) = true ∧ ∃ l a b r, ([4,6,9,10,16,17,20,45,50,51,55,60,61,63,67,69] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_50c4c9519f9f : ¬ Clean ([1,2,3,4,5,6,70,72,75] : List Int) ∧ jumps ([1,2,3,4,5,6,70,72,75] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,70,72,75] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a9a665c7339a : ¬ Clean ([1,2,3,4,76,77] : List Int) ∧ jumps ([1,2,3,4,76,77] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,76,77] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ce595b0bc13d : ¬ Clean ([23,29,31,55] : List Int) ∧ jumps ([23,29,31,55] : List Int) = true ∧ ∃ l a b r, ([23,29,31,55] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_1ee94f46a05b : ¬ Clean ([14,14,22,22,25,25,31,31,32,36,36,40,40,41,41,45,45,46,46,47,47,55,55] : List Int) ∧ doubled ([14,14,22,22,25,25,31,31,32,36,36,40,40,41,41,45,45,46,46,47,47,55,55] : List Int) = true ∧ ∃ l r, ([14,14,22,22,25,25,31,31,32,36,36,40,40,41,41,45,45,46,46,47,47,55,55] : List Int) = l ++ (14 : Int) :: (14 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_cac6fbeede45 : ¬ Clean ([14,27,32,49,54,60,65] : List Int) ∧ jumps ([14,27,32,49,54,60,65] : List Int) = true ∧ ∃ l a b r, ([14,27,32,49,54,60,65] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4c1de8a30d97 : ¬ Clean ([4,11,32,44,45,46,49,75] : List Int) ∧ jumps ([4,11,32,44,45,46,49,75] : List Int) = true ∧ ∃ l a b r, ([4,11,32,44,45,46,49,75] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d9ec39494bfc : ¬ Clean ([6,7,8,32] : List Int) ∧ jumps ([6,7,8,32] : List Int) = true ∧ ∃ l a b r, ([6,7,8,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_889542b61164 : ¬ Clean ([1,2,3,4,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) ∧ doubled ([1,2,3,4,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_b70d6dba72cc : ¬ Clean ([1,2,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) ∧ doubled ([1,2,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_5437df01e92a : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,13,14,15] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8e59c2fb8888 : ¬ Clean ([1,2,3,7,11] : List Int) ∧ jumps ([1,2,3,7,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,7,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c3ec82acda63 : ¬ Clean ([1,2,6,10,11,12,13,14,15,16,17] : List Int) ∧ jumps ([1,2,6,10,11,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,6,10,11,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d732e47e37a5 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_be5a58ed13c9 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7423905c0bc8 : ¬ Clean ([3,6,7,17,18,19] : List Int) ∧ jumps ([3,6,7,17,18,19] : List Int) = true ∧ ∃ l a b r, ([3,6,7,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_20771d8deed0 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,34,35,36,37,38,39,40,41] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,34,35,36,37,38,39,40,41] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,34,35,36,37,38,39,40,41] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_206eac830fa6 : ¬ Clean ([2,2,5] : List Int) ∧ doubled ([2,2,5] : List Int) = true ∧ ∃ l r, ([2,2,5] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_cbd23ac4f92d : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,45,46,47,48,49,50,51,52,53,55,56,57,58,59,60,61,62,63,64,65] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,45,46,47,48,49,50,51,52,53,55,56,57,58,59,60,61,62,63,64,65] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,45,46,47,48,49,50,51,52,53,55,56,57,58,59,60,61,62,63,64,65] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3fb05e415aed : ¬ Clean ([1,9,10,11,12] : List Int) ∧ jumps ([1,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_c05b7a9e5e45 : ¬ Clean ([1,2,2,13,14,15,16,17,18] : List Int) ∧ doubled ([1,2,2,13,14,15,16,17,18] : List Int) = true ∧ ∃ l r, ([1,2,2,13,14,15,16,17,18] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_e68203952bb7 : ¬ Clean ([1,9,10,11] : List Int) ∧ jumps ([1,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cf6151e42bce : ¬ Clean ([1,2,12,13,14,15,16,17] : List Int) ∧ jumps ([1,2,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ae09b5782222 : ¬ Clean ([2,7] : List Int) ∧ jumps ([2,7] : List Int) = true ∧ ∃ l a b r, ([2,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_8fc980f91892 : ¬ Clean ([3,3,4,5,6,7,8,9,10] : List Int) ∧ doubled ([3,3,4,5,6,7,8,9,10] : List Int) = true ∧ ∃ l r, ([3,3,4,5,6,7,8,9,10] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_0b3bb6bd351a : ¬ Clean ([1,2,2,3,188] : List Int) ∧ doubled ([1,2,2,3,188] : List Int) = true ∧ ∃ l r, ([1,2,2,3,188] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_35fca2134d92 : ¬ Clean ([1,2,3,4,23,25] : List Int) ∧ jumps ([1,2,3,4,23,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,23,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d37fc3605a44 : ¬ Clean ([1,2,3,7,8,9,10,11,12,13,14,15,16] : List Int) ∧ jumps ([1,2,3,7,8,9,10,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,7,8,9,10,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dcbbdfe06860 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_02eda1166028 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,16] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0e1343d9886c : ¬ Clean ([1,2,3,4,5,8,9,17] : List Int) ∧ jumps ([1,2,3,4,5,8,9,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,8,9,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_89c18f31c579 : ¬ Clean ([1,2,188] : List Int) ∧ jumps ([1,2,188] : List Int) = true ∧ ∃ l a b r, ([1,2,188] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3f55e3a795cb : ¬ Clean ([1,2,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27] : List Int) ∧ jumps ([1,2,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27] : List Int) = true ∧ ∃ l a b r, ([1,2,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9116d5fdca6a : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,17,18,19,21,22,24,26,27,28,29,30,32,33,34,35,36,37,39,41,43,45,46,47] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,17,18,19,21,22,24,26,27,28,29,30,32,33,34,35,36,37,39,41,43,45,46,47] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,17,18,19,21,22,24,26,27,28,29,30,32,33,34,35,36,37,39,41,43,45,46,47] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_eb31c3183125 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,17,19,20,21,22,23,24] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,17,19,20,21,22,23,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,17,19,20,21,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c1b50923a117 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,23,24,25,26,27,28,30,32,34,35,38] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,23,24,25,26,27,28,30,32,34,35,38] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,23,24,25,26,27,28,30,32,34,35,38] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fd16d542cfa3 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_493898ae152e : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28,29,30] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28,29,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ab0136b09fff : ¬ Clean ([1,2,3,6,7,8] : List Int) ∧ jumps ([1,2,3,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c187e6c66a57 : ¬ Clean ([1,2,3,4,5,6,15,16,17,18,19,20,21] : List Int) ∧ jumps ([1,2,3,4,5,6,15,16,17,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,15,16,17,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_ef778ce3c6f3 : ¬ Clean ([1,2,3,3,3,3,4,5,6,7,8,9] : List Int) ∧ doubled ([1,2,3,3,3,3,4,5,6,7,8,9] : List Int) = true ∧ ∃ l r, ([1,2,3,3,3,3,4,5,6,7,8,9] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_8bcd54c59be1 : ¬ Clean ([1,2,3,4,5,6,7,8,9,12,13,14,15,16,17,20,25] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,12,13,14,15,16,17,20,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,12,13,14,15,16,17,20,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fd5b5365c151 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_31223323f16b : ¬ Clean ([1,2,3,5,6,7,8,10,11] : List Int) ∧ jumps ([1,2,3,5,6,7,8,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_95194143becc : ¬ Clean ([4,9] : List Int) ∧ jumps ([4,9] : List Int) = true ∧ ∃ l a b r, ([4,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dda59170e1f9 : ¬ Clean ([1,2,3,5,6,8] : List Int) ∧ jumps ([1,2,3,5,6,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_69fc7765b301 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,32,33,34,35,36] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,32,33,34,35,36] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,32,33,34,35,36] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_faae433724ca : ¬ Clean ([1,2,3,10,11,12] : List Int) ∧ jumps ([1,2,3,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_eb83904833ab : ¬ Clean ([5,6,7,9] : List Int) ∧ jumps ([5,6,7,9] : List Int) = true ∧ ∃ l a b r, ([5,6,7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f255df8a6892 : ¬ Clean ([1,5,12,13] : List Int) ∧ jumps ([1,5,12,13] : List Int) = true ∧ ∃ l a b r, ([1,5,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d5263e51f9b0 : ¬ Clean ([8,10,11,12,13,14,15] : List Int) ∧ jumps ([8,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([8,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7fbc14c12e58 : ¬ Clean ([1,2,3,4,5,6,7,8,23,24,25,26,27,28,29,30] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,23,24,25,26,27,28,29,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,23,24,25,26,27,28,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1e9ce53119ee : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12,13,14,15] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f721eff3d96a : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b4ac51c920fc : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_e9c3f0237335 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135] : List Int) = l ++ (21 : Int) :: (21 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_6c51ca0b8a9b : ¬ Clean ([1,2,3,4,5,6,7,117] : List Int) ∧ jumps ([1,2,3,4,5,6,7,117] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,117] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0d97711f9563 : ¬ Clean ([4,5,7] : List Int) ∧ jumps ([4,5,7] : List Int) = true ∧ ∃ l a b r, ([4,5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a52b81765627 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_09504fab9aeb : ¬ Clean ([1,22] : List Int) ∧ jumps ([1,22] : List Int) = true ∧ ∃ l a b r, ([1,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_c25f2f7e82ad : ¬ Clean ([1,2,2,3,5] : List Int) ∧ doubled ([1,2,2,3,5] : List Int) = true ∧ ∃ l r, ([1,2,2,3,5] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_e5ca24a85450 : ¬ Clean ([2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25] : List Int) ∧ jumps ([2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2e7c44a11c55 : ¬ Clean ([1,3,10] : List Int) ∧ jumps ([1,3,10] : List Int) = true ∧ ∃ l a b r, ([1,3,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9cdd47bccdca : ¬ Clean ([1,5,7] : List Int) ∧ jumps ([1,5,7] : List Int) = true ∧ ∃ l a b r, ([1,5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_369ad9115439 : ¬ Clean ([2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25] : List Int) ∧ jumps ([2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f7324749b0b3 : ¬ Clean ([1,2,3,4,5,6,10,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) ∧ jumps ([1,2,3,4,5,6,10,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,10,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_36b0e8cdbded : ¬ Clean ([1,2,3,4,7,8,9,10,11] : List Int) ∧ jumps ([1,2,3,4,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0f123ab8cbbf : ¬ Clean ([1,2,3,4,5,6,7,8,9,27] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,27] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1263795801f8 : ¬ Clean ([2,3,6,7,8,9] : List Int) ∧ jumps ([2,3,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([2,3,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_402cf3522b15 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_141e9b2ad650 : ¬ Clean ([1,34] : List Int) ∧ jumps ([1,34] : List Int) = true ∧ ∃ l a b r, ([1,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_81ee4ae36df1 : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_31f1a6c3a125 : ¬ Clean ([1,2,30,31,32,33,34,35,36,37,38,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127] : List Int) ∧ jumps ([1,2,30,31,32,33,34,35,36,37,38,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127] : List Int) = true ∧ ∃ l a b r, ([1,2,30,31,32,33,34,35,36,37,38,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_003c280fcec1 : ¬ Clean ([1,2,3,3,3,3,3,3,3,4,4,4,4,4,4,4,4,4,4,4,5,6,6,6,6,6,6,6,6] : List Int) ∧ doubled ([1,2,3,3,3,3,3,3,3,4,4,4,4,4,4,4,4,4,4,4,5,6,6,6,6,6,6,6,6] : List Int) = true ∧ ∃ l r, ([1,2,3,3,3,3,3,3,3,4,4,4,4,4,4,4,4,4,4,4,5,6,6,6,6,6,6,6,6] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_4dfc43f553e8 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5303c19c7f93 : ¬ Clean ([1,2,3,4,5,6,7,8,9,21,22,23,26] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,21,22,23,26] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,21,22,23,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0f010c8b6991 : ¬ Clean ([2,3,4,5,6,7,8,9,10,13,14] : List Int) ∧ jumps ([2,3,4,5,6,7,8,9,10,13,14] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,6,7,8,9,10,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d2f073d068ce : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,35] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,35] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,35] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c40f3613f8a1 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_825b44010ef2 : ¬ Clean ([1,5,7,8] : List Int) ∧ jumps ([1,5,7,8] : List Int) = true ∧ ∃ l a b r, ([1,5,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5e84c13b0e85 : ¬ Clean ([1,2,3,4,5,6,7,9,10,11,12,13,14] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6a52e09d312d : ¬ Clean ([2,5,6] : List Int) ∧ jumps ([2,5,6] : List Int) = true ∧ ∃ l a b r, ([2,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_433205d6bcc8 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2e010df7aa3e : ¬ Clean ([1,2,3,6,9,10] : List Int) ∧ jumps ([1,2,3,6,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c6803cf8b194 : ¬ Clean ([1,2,3,4,6,7,17] : List Int) ∧ jumps ([1,2,3,4,6,7,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3a3fbaa9fcaf : ¬ Clean ([1,2,3,6,7,18] : List Int) ∧ jumps ([1,2,3,6,7,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,7,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bc4c3d393821 : ¬ Clean ([1,2,3,4,6,19] : List Int) ∧ jumps ([1,2,3,4,6,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_38bea6a725eb : ¬ Clean ([1,2,3,6,7,20] : List Int) ∧ jumps ([1,2,3,6,7,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,7,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c51c5d0edbcb : ¬ Clean ([1,2,3,4,6,7,21] : List Int) ∧ jumps ([1,2,3,4,6,7,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e971cbd2fe3c : ¬ Clean ([1,3,7,24] : List Int) ∧ jumps ([1,3,7,24] : List Int) = true ∧ ∃ l a b r, ([1,3,7,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_db02a0236367 : ¬ Clean ([1,2,7,26] : List Int) ∧ jumps ([1,2,7,26] : List Int) = true ∧ ∃ l a b r, ([1,2,7,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_10be00385597 : ¬ Clean ([1,4,7,27] : List Int) ∧ jumps ([1,4,7,27] : List Int) = true ∧ ∃ l a b r, ([1,4,7,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_57f83b06dff9 : ¬ Clean ([1,2,6,7,30] : List Int) ∧ jumps ([1,2,6,7,30] : List Int) = true ∧ ∃ l a b r, ([1,2,6,7,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_645aeb3b007a : ¬ Clean ([1,2,4,6,7,31] : List Int) ∧ jumps ([1,2,4,6,7,31] : List Int) = true ∧ ∃ l a b r, ([1,2,4,6,7,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2a9cd7192f9c : ¬ Clean ([1,3,4,6,7,32] : List Int) ∧ jumps ([1,3,4,6,7,32] : List Int) = true ∧ ∃ l a b r, ([1,3,4,6,7,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a79a11241b7e : ¬ Clean ([1,3,4,6,7,33] : List Int) ∧ jumps ([1,3,4,6,7,33] : List Int) = true ∧ ∃ l a b r, ([1,3,4,6,7,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9c44a7dae718 : ¬ Clean ([1,2,3,7,34] : List Int) ∧ jumps ([1,2,3,7,34] : List Int) = true ∧ ∃ l a b r, ([1,2,3,7,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_2dc5b6e468c0 : ¬ Clean ([1,2,5,6,7,7] : List Int) ∧ doubled ([1,2,5,6,7,7] : List Int) = true ∧ ∃ l r, ([1,2,5,6,7,7] : List Int) = l ++ (7 : Int) :: (7 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_429a47f59a6f : ¬ Clean ([1,2,5,6,7,9] : List Int) ∧ jumps ([1,2,5,6,7,9] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5654acdee087 : ¬ Clean ([1,2,5,6,7,10] : List Int) ∧ jumps ([1,2,5,6,7,10] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_01b6669069ae : ¬ Clean ([1,2,5,6,7,13] : List Int) ∧ jumps ([1,2,5,6,7,13] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0fae8b05a143 : ¬ Clean ([1,2,5,6,7,14] : List Int) ∧ jumps ([1,2,5,6,7,14] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_16e2e8cd3bd6 : ¬ Clean ([1,2,5,6,7,15] : List Int) ∧ jumps ([1,2,5,6,7,15] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2cf4cf4cbf23 : ¬ Clean ([1,2,5,6,7,16] : List Int) ∧ jumps ([1,2,5,6,7,16] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c709d2cc8a33 : ¬ Clean ([1,2,5,7,17] : List Int) ∧ jumps ([1,2,5,7,17] : List Int) = true ∧ ∃ l a b r, ([1,2,5,7,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_191dbfe1f717 : ¬ Clean ([1,2,4,5,6,7,18] : List Int) ∧ jumps ([1,2,4,5,6,7,18] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2fa9451b3656 : ¬ Clean ([1,2,5,6,7,19] : List Int) ∧ jumps ([1,2,5,6,7,19] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1241e0133a89 : ¬ Clean ([1,2,5,6,7,20] : List Int) ∧ jumps ([1,2,5,6,7,20] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e63b0b2071a0 : ¬ Clean ([1,2,3,4,5,6,22] : List Int) ∧ jumps ([1,2,3,4,5,6,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a2f9b496ab3e : ¬ Clean ([1,2,4,5,6,7,23] : List Int) ∧ jumps ([1,2,4,5,6,7,23] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d55b56b0c710 : ¬ Clean ([1,2,4,5,6,7,24] : List Int) ∧ jumps ([1,2,4,5,6,7,24] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_51f392deb8e8 : ¬ Clean ([1,2,4,5,6,7,25] : List Int) ∧ jumps ([1,2,4,5,6,7,25] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_030369ac99cc : ¬ Clean ([1,2,4,5,6,7,26] : List Int) ∧ jumps ([1,2,4,5,6,7,26] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6c53ebef619d : ¬ Clean ([1,2,5,6,7,27] : List Int) ∧ jumps ([1,2,5,6,7,27] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_93555544577a : ¬ Clean ([1,2,5,6,7,28] : List Int) ∧ jumps ([1,2,5,6,7,28] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_842f2d183beb : ¬ Clean ([1,2,5,6,7,29] : List Int) ∧ jumps ([1,2,5,6,7,29] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_93a5230e030d : ¬ Clean ([1,2,5,6,7,30] : List Int) ∧ jumps ([1,2,5,6,7,30] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b39b11419fa7 : ¬ Clean ([1,2,5,6,7,31] : List Int) ∧ jumps ([1,2,5,6,7,31] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_48d17d83ff47 : ¬ Clean ([1,2,5,6,7,32] : List Int) ∧ jumps ([1,2,5,6,7,32] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b3866b38b049 : ¬ Clean ([1,2,4,5,6,7,33] : List Int) ∧ jumps ([1,2,4,5,6,7,33] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_afae42acca09 : ¬ Clean ([1,2,5,6,7,34] : List Int) ∧ jumps ([1,2,5,6,7,34] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2067ecae2145 : ¬ Clean ([1,2,5,6,7,35] : List Int) ∧ jumps ([1,2,5,6,7,35] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,35] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_39a139bd6a64 : ¬ Clean ([1,2,5,6,7,36] : List Int) ∧ jumps ([1,2,5,6,7,36] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,36] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bf0b0ddbba6a : ¬ Clean ([1,2,5,6,7,37] : List Int) ∧ jumps ([1,2,5,6,7,37] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,37] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fb598f6565dc : ¬ Clean ([1,2,5,6,7,38] : List Int) ∧ jumps ([1,2,5,6,7,38] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,38] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_160ea8f4c149 : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e5cf2ecaa595 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,29,30,31,32,33,34] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,29,30,31,32,33,34] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,29,30,31,32,33,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6e13e2910559 : ¬ Clean ([1,2,4,5,6,8,9,10,11] : List Int) ∧ jumps ([1,2,4,5,6,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_07ccd0c27791 : ¬ Clean ([1,2,3,4,5,6,7,8,33] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,33] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0989c09bbb27 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,35,36,37,38,39] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,35,36,37,38,39] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,35,36,37,38,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_76ef902370e3 : ¬ Clean ([1,2,3,4,28] : List Int) ∧ jumps ([1,2,3,4,28] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9a0f092068c5 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,88,89,90,91,92,93,94,95,96,97,98,99,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,176,177,178,179,180,181,183,184,185,186,187,188,189,190,191,192,193,194,195,196] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,88,89,90,91,92,93,94,95,96,97,98,99,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,176,177,178,179,180,181,183,184,185,186,187,188,189,190,191,192,193,194,195,196] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,88,89,90,91,92,93,94,95,96,97,98,99,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,176,177,178,179,180,181,183,184,185,186,187,188,189,190,191,192,193,194,195,196] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7f06b17708e0 : ¬ Clean ([1,2,3,4,5,6,7,8,9,21] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_524e480fdcac : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37] : List Int) = l ++ (15 : Int) :: (15 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_40fd83b40802 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,65,70,71,72,73,74,75,76,77,78,79] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,65,70,71,72,73,74,75,76,77,78,79] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,65,70,71,72,73,74,75,76,77,78,79] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cdf83e131a22 : ¬ Clean ([5,6,7,9,12,13,14,15,16,17] : List Int) ∧ jumps ([5,6,7,9,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([5,6,7,9,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5a9aa3b29472 : ¬ Clean ([8,11] : List Int) ∧ jumps ([8,11] : List Int) = true ∧ ∃ l a b r, ([8,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5cce0db20734 : ¬ Clean ([5,8] : List Int) ∧ jumps ([5,8] : List Int) = true ∧ ∃ l a b r, ([5,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_eda1f64990bd : ¬ Clean ([2,3,4,5,7,8] : List Int) ∧ jumps ([2,3,4,5,7,8] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a614e768608d : ¬ Clean ([1,2,3,4,5,9,10] : List Int) ∧ jumps ([1,2,3,4,5,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_74a344f431f7 : ¬ Clean ([1,2,3,11,12] : List Int) ∧ jumps ([1,2,3,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_80831153211a : ¬ Clean ([1,2,3,4,5,7,9,10,11,12] : List Int) ∧ jumps ([1,2,3,4,5,7,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dd04ec815cd1 : ¬ Clean ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_370ade0dd62f : ¬ Clean ([2,3,4,5,6,9,10,11] : List Int) ∧ jumps ([2,3,4,5,6,9,10,11] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,6,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2be036b330a5 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e940d1601684 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,13,14] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_20848b160b37 : ¬ Clean ([1,2,3,4,5,6,7,8,9,12] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2c5bc48f7cb6 : ¬ Clean ([1,4,5,6,7,8] : List Int) ∧ jumps ([1,4,5,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9141cdbf4e5f : ¬ Clean ([1,2,3,4,5,6,7,8,10,11] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_92778840f621 : ¬ Clean ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_682d73d78384 : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4ee7d810ea41 : ¬ Clean ([1,3,4,7,8,9,10,11,12,13,14,15,16,17] : List Int) ∧ jumps ([1,3,4,7,8,9,10,11,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,3,4,7,8,9,10,11,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fbb7181b7408 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,13,14,15,16] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2c3d93c7b95e : ¬ Clean ([1,40] : List Int) ∧ jumps ([1,40] : List Int) = true ∧ ∃ l a b r, ([1,40] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2251dad7565f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,58,59] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,58,59] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,58,59] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b51cdb0469ca : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,98,99,100,101,102,103,105,106,107,108,109,110,111,112,113] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,98,99,100,101,102,103,105,106,107,108,109,110,111,112,113] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,98,99,100,101,102,103,105,106,107,108,109,110,111,112,113] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_61b4bbc43883 : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d40856b13aa5 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,28,29,30,31,32,33,34] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,28,29,30,31,32,33,34] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,28,29,30,31,32,33,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f832d1e96b0a : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,14] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dabe8a922804 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,61,62,63,64,65,66,67,68,69,70,71,72] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,61,62,63,64,65,66,67,68,69,70,71,72] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,61,62,63,64,65,66,67,68,69,70,71,72] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b43743f9a697 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_26cb96ae9dd5 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6344dd53905a : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,48,49] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,48,49] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,48,49] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c0a7d850fd03 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,56,57,58,59,60,61,62] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,56,57,58,59,60,61,62] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,56,57,58,59,60,61,62] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7b7aa162ae52 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6e31e910e0ac : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_da79226e71c7 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5f4b72f10a9c : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,75,76,77,78,79,80,81,82,83] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,75,76,77,78,79,80,81,82,83] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,75,76,77,78,79,80,81,82,83] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c59f9e6c6d1e : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_431c465441d9 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_542ae4851def : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e4e0713dd646 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7c646d6fe289 : ¬ Clean ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_85b1831048db : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,85,86,87,88,89] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,85,86,87,88,89] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,85,86,87,88,89] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7340e9321d27 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,37,38,39,40,41,42,43,44,45] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,37,38,39,40,41,42,43,44,45] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,37,38,39,40,41,42,43,44,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1d1959b04c81 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f62993e64e83 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_99c1e658bd45 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7b0b4a8e7276 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b582d3fb5a9d : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_221491531ffe : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1a5810ba05c5 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d69c5ea41aba : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3a67e21a709c : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_78bce1b12d39 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,56,57,58,59,60,61,63,64,65] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,56,57,58,59,60,61,63,64,65] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,56,57,58,59,60,61,63,64,65] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a66006d48539 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ed61a7a6ffd7 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ba1fcc4fe927 : ¬ Clean ([1,2,3,4,5,6,7,8,9,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4d4d7919871e : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b6a5d804b147 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c8af2bb152a2 : ¬ Clean ([1,2,3,4,5,6,7,8,75,76,77,78,79,80] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,75,76,77,78,79,80] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,75,76,77,78,79,80] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_663d7d23484e : ¬ Clean ([1,2,3,4,5,6,7,8,9,51] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,51] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,51] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c30c9e0258a0 : ¬ Clean ([1,2,3,4,5,6,7,8,16] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b6d8b412ef7d : ¬ Clean ([1,2,3,4,5,6,7,8,9,14,15] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5c8be369cefd : ¬ Clean ([1,2,3,4,5,6,7,8,9,32,33,34] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,32,33,34] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,32,33,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_57c2932a9865 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28,29,30,31,32,33,34,35,36,37,38,39,40,43] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28,29,30,31,32,33,34,35,36,37,38,39,40,43] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28,29,30,31,32,33,34,35,36,37,38,39,40,43] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_24cb569c4a7f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6fb739e19f2f : ¬ Clean ([1,2,3,4,6,7,8,9,11,54,63,64] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,11,54,63,64] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,11,54,63,64] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_53429d5738a9 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,31,34,43,44] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,31,34,43,44] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,31,34,43,44] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_43fb99799616 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,52,53,54,55,56,57,58,59,60,61,62,63,64,65] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,52,53,54,55,56,57,58,59,60,61,62,63,64,65] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,52,53,54,55,56,57,58,59,60,61,62,63,64,65] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_339309d40f33 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a1e4a7a96035 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5f7585adc38e : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,36] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,36] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,36] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e1156ab05901 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2196edcee6e9 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f3f788baf02b : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_63f3fa5bd874 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6c855c838ff8 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,45,46,47,48,49,50,51,52,53,54,55,56] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,45,46,47,48,49,50,51,52,53,54,55,56] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,45,46,47,48,49,50,51,52,53,54,55,56] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7220f272aa78 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29,30,31] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29,30,31] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29,30,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a6d50d67c174 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28,29,30,31,32,33,34,35,36,37,38,39] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28,29,30,31,32,33,34,35,36,37,38,39] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28,29,30,31,32,33,34,35,36,37,38,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8e1f96cb1ad4 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_75596d73e755 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19,20] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_267d9f5775d7 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_625ccecd8d77 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,25,26] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,25,26] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2cfac2617570 : ¬ Clean ([1,2,3,4,5,6,7,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3de7464a7c1d : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_73613fd26531 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a7ba61c8dc67 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,44,45,46,47] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,44,45,46,47] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,44,45,46,47] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_eae63985de18 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,22,23,24,25,26,27] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,22,23,24,25,26,27] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,22,23,24,25,26,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cfd5a66c0cd6 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,17,18] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c3cff6944127 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1ce88c6fd7f9 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_39667a74694a : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f841b887bdab : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,60,61,62,63] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,60,61,62,63] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,60,61,62,63] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_70f05719cc68 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,26,27,28,29] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,26,27,28,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,26,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4501327ca012 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28,29,30,31,32] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28,29,30,31,32] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28,29,30,31,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b4e12003353c : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,43] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,43] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,43] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e7cdfefb2915 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29,30,31,32,33,34,35] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29,30,31,32,33,34,35] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29,30,31,32,33,34,35] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_56ed84a1ba1f : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_268e96a345c5 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,69,70,71,72,73,74,75,76,77,78] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,69,70,71,72,73,74,75,76,77,78] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,69,70,71,72,73,74,75,76,77,78] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_671874462141 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,43,44,45,46,47,48,49,51,52,53,54] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,43,44,45,46,47,48,49,51,52,53,54] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,43,44,45,46,47,48,49,51,52,53,54] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d60d720efab7 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3f42ce85b3cf : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,37,38,39,40] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,37,38,39,40] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,37,38,39,40] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ae836591c77f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,22] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a2f726883d61 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_87a07796d403 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8cb7cbab970a : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,25] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_64bff44989f1 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_63f52c30949c : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,39,40,41] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,39,40,41] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,39,40,41] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_13ccb895ce83 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,52,53,54,55,56,57,58,59,60,61,62,63,64,65] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,52,53,54,55,56,57,58,59,60,61,62,63,64,65] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,52,53,54,55,56,57,58,59,60,61,62,63,64,65] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e3bb5f617b9e : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1c8c7e0ffdd7 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d89cfde0de46 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,100,101,102,103,104] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,100,101,102,103,104] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,100,101,102,103,104] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_24013e3a3f15 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,22] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8e2d3fabace1 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_606f78f10c33 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,86,87,88,89,90,91,92,93,94,95,96,97,98,99] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,86,87,88,89,90,91,92,93,94,95,96,97,98,99] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,86,87,88,89,90,91,92,93,94,95,96,97,98,99] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a579137a584e : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_50823331b41c : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,55,56] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,55,56] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,55,56] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7778d5b8ac6f : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,87,88,89,90,91,92,93,94,95,96,97,98,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,87,88,89,90,91,92,93,94,95,96,97,98,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,87,88,89,90,91,92,93,94,95,96,97,98,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_99d7f0b36266 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,80,81,82,83,84,85,86,87,88,89,90,91] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,80,81,82,83,84,85,86,87,88,89,90,91] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,80,81,82,83,84,85,86,87,88,89,90,91] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9ddd2b6fd99f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,30,31,32,33,34,35,36] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,30,31,32,33,34,35,36] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,30,31,32,33,34,35,36] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6bc73df896d7 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,35,36,37,38] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,35,36,37,38] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,35,36,37,38] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a410d76c799c : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d2ad8d45b87b : ¬ Clean ([1,2,3,4,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120] : List Int) ∧ jumps ([1,2,3,4,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_12b47de9fe34 : ¬ Clean ([1,2,4,5,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) ∧ jumps ([1,2,4,5,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2b9c1cc69e58 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,18,19,21,22,23,25,26,27] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,18,19,21,22,23,25,26,27] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,18,19,21,22,23,25,26,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6b9e74241aea : ¬ Clean ([1,3,4,6,7] : List Int) ∧ jumps ([1,3,4,6,7] : List Int) = true ∧ ∃ l a b r, ([1,3,4,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_97d17868150a : ¬ Clean ([1,2,4,6,7,9,12,13,14,17,19,20,22,23,24,26,28,29,31,34,35,36,38,40,42,44,46,47,50,51,54,56,58,60,61,63,64,65] : List Int) ∧ jumps ([1,2,4,6,7,9,12,13,14,17,19,20,22,23,24,26,28,29,31,34,35,36,38,40,42,44,46,47,50,51,54,56,58,60,61,63,64,65] : List Int) = true ∧ ∃ l a b r, ([1,2,4,6,7,9,12,13,14,17,19,20,22,23,24,26,28,29,31,34,35,36,38,40,42,44,46,47,50,51,54,56,58,60,61,63,64,65] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ee973652d3aa : ¬ Clean ([1,3,6,8,10,12] : List Int) ∧ jumps ([1,3,6,8,10,12] : List Int) = true ∧ ∃ l a b r, ([1,3,6,8,10,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_667f6ff871ae : ¬ Clean ([1,3,4,7,8,9,11,13,14,16,18,20,21,23,25,26,28,30] : List Int) ∧ jumps ([1,3,4,7,8,9,11,13,14,16,18,20,21,23,25,26,28,30] : List Int) = true ∧ ∃ l a b r, ([1,3,4,7,8,9,11,13,14,16,18,20,21,23,25,26,28,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b0154d9b14a1 : ¬ Clean ([1,4,5,6,7,9,11,13,15,16] : List Int) ∧ jumps ([1,4,5,6,7,9,11,13,15,16] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6,7,9,11,13,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6735e4be1c4d : ¬ Clean ([1,2,3,4,5,6,7,8,75,76,77] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,75,76,77] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,75,76,77] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c95467498bf1 : ¬ Clean ([1,2,4,5,7,8,9,11,14,16,19,21,22,24,25,26,28,30,31,33,36,37,38,40,41,42,44,46,48,49,52,53,55,56,58,59] : List Int) ∧ jumps ([1,2,4,5,7,8,9,11,14,16,19,21,22,24,25,26,28,30,31,33,36,37,38,40,41,42,44,46,48,49,52,53,55,56,58,59] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,7,8,9,11,14,16,19,21,22,24,25,26,28,30,31,33,36,37,38,40,41,42,44,46,48,49,52,53,55,56,58,59] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2608dc4e8cef : ¬ Clean ([1,2,4,6,7,8,10,12,13,16,17,19,20,22,23,25] : List Int) ∧ jumps ([1,2,4,6,7,8,10,12,13,16,17,19,20,22,23,25] : List Int) = true ∧ ∃ l a b r, ([1,2,4,6,7,8,10,12,13,16,17,19,20,22,23,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f0c3f812568b : ¬ Clean ([1,3,5,6,8,9,12,14,16,18,21,22,23,24,27,29,31,33,35,37,39,40,41,43,45,47,49,51,53,54,55,56,57,61,62,63,65,66,67,68,70,71] : List Int) ∧ jumps ([1,3,5,6,8,9,12,14,16,18,21,22,23,24,27,29,31,33,35,37,39,40,41,43,45,47,49,51,53,54,55,56,57,61,62,63,65,66,67,68,70,71] : List Int) = true ∧ ∃ l a b r, ([1,3,5,6,8,9,12,14,16,18,21,22,23,24,27,29,31,33,35,37,39,40,41,43,45,47,49,51,53,54,55,56,57,61,62,63,65,66,67,68,70,71] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5df8a68a161e : ¬ Clean ([1,3,5,8,9,11,13,14] : List Int) ∧ jumps ([1,3,5,8,9,11,13,14] : List Int) = true ∧ ∃ l a b r, ([1,3,5,8,9,11,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_87ad84d9754e : ¬ Clean ([1,3,5,7,8] : List Int) ∧ jumps ([1,3,5,7,8] : List Int) = true ∧ ∃ l a b r, ([1,3,5,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_90980df853aa : ¬ Clean ([1,2,4,5,7,9,12,14,16,17,19,21,22,24,25,27,29,30,31,34,35,36,37,38,40,42,43,45,47,48,49,51,52,54,55,57,58,60,63,64,66,67,68,69,71] : List Int) ∧ jumps ([1,2,4,5,7,9,12,14,16,17,19,21,22,24,25,27,29,30,31,34,35,36,37,38,40,42,43,45,47,48,49,51,52,54,55,57,58,60,63,64,66,67,68,69,71] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,7,9,12,14,16,17,19,21,22,24,25,27,29,30,31,34,35,36,37,38,40,42,43,45,47,48,49,51,52,54,55,57,58,60,63,64,66,67,68,69,71] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_776d1dd0976b : ¬ Clean ([1,2,3,4,5,6,8,10,12,14,15,18,21,23,24,26,29,30,31,33,35,36,38,40,42,43,45,46,47] : List Int) ∧ jumps ([1,2,3,4,5,6,8,10,12,14,15,18,21,23,24,26,29,30,31,33,35,36,38,40,42,43,45,46,47] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,10,12,14,15,18,21,23,24,26,29,30,31,33,35,36,38,40,42,43,45,46,47] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f4a479087782 : ¬ Clean ([1,3,5,7,9,10,12,14,15,17,18,20,23,25,28,29,30,32,33,36,38,39,42] : List Int) ∧ jumps ([1,3,5,7,9,10,12,14,15,17,18,20,23,25,28,29,30,32,33,36,38,39,42] : List Int) = true ∧ ∃ l a b r, ([1,3,5,7,9,10,12,14,15,17,18,20,23,25,28,29,30,32,33,36,38,39,42] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_eb8b639e1bfb : ¬ Clean ([1,2,4,6,8,12,14,16,17,19] : List Int) ∧ jumps ([1,2,4,6,8,12,14,16,17,19] : List Int) = true ∧ ∃ l a b r, ([1,2,4,6,8,12,14,16,17,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bd07cc4e9af5 : ¬ Clean ([1,2,4,7,8,10,12,13,15,16,19,21,23,26,27,29,31,33,34,37,38,40,42,44,47,49,51,52,54,56,57,59,60,62,63,67,68,69,71,74,75,76,77,78,80,81,83,85,87,89,91,93,94,95,96,99,100,102,103,104,108,110,111,114,116,117,118,120,122,124,126,128,129,131,132,134,137,139,140,141,143,144,146,147,148,149] : List Int) ∧ jumps ([1,2,4,7,8,10,12,13,15,16,19,21,23,26,27,29,31,33,34,37,38,40,42,44,47,49,51,52,54,56,57,59,60,62,63,67,68,69,71,74,75,76,77,78,80,81,83,85,87,89,91,93,94,95,96,99,100,102,103,104,108,110,111,114,116,117,118,120,122,124,126,128,129,131,132,134,137,139,140,141,143,144,146,147,148,149] : List Int) = true ∧ ∃ l a b r, ([1,2,4,7,8,10,12,13,15,16,19,21,23,26,27,29,31,33,34,37,38,40,42,44,47,49,51,52,54,56,57,59,60,62,63,67,68,69,71,74,75,76,77,78,80,81,83,85,87,89,91,93,94,95,96,99,100,102,103,104,108,110,111,114,116,117,118,120,122,124,126,128,129,131,132,134,137,139,140,141,143,144,146,147,148,149] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_46299b78170d : ¬ Clean ([1,2,10,11,12] : List Int) ∧ jumps ([1,2,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_15eb386ee086 : ¬ Clean ([1,2,6,10,11,12,13,14,15,16,17,18] : List Int) ∧ jumps ([1,2,6,10,11,12,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,6,10,11,12,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3f2a8f0568bf : ¬ Clean ([1,3,10,11,12,13,14,15,16,17] : List Int) ∧ jumps ([1,3,10,11,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,3,10,11,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5b23ce134b24 : ¬ Clean ([1,3,6,7,10,11,12,13,14] : List Int) ∧ jumps ([1,3,6,7,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,3,6,7,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b5f850581246 : ¬ Clean ([1,7,10,11,12,13,14] : List Int) ∧ jumps ([1,7,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,7,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_18029d004198 : ¬ Clean ([1,2,5,7,8,11,13,14,16] : List Int) ∧ jumps ([1,2,5,7,8,11,13,14,16] : List Int) = true ∧ ∃ l a b r, ([1,2,5,7,8,11,13,14,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4ebc97a1c94d : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_30d357306428 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d2c038643856 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b5653af9d8b8 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a7cf78872f65 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,47,48,49,50,51,52,53,54,55,56,57,58] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,47,48,49,50,51,52,53,54,55,56,57,58] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,47,48,49,50,51,52,53,54,55,56,57,58] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_065ec994529f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cfabda169782 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2a9b6819332e : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_76ffd61939c0 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fa83cd897f6b : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_24b271a1e472 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,43,44,45] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,43,44,45] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,43,44,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9c380033b733 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9b6dba7ff5cb : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_096407fa037a : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,27] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,27] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a6075cfe9cc8 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,24,25,26,27] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,24,25,26,27] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,24,25,26,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9a37881c4a67 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e05ba71676d0 : ¬ Clean ([1,3,4,5,7,8,9,10,11,12] : List Int) ∧ jumps ([1,3,4,5,7,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,7,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_50675dd16f7f : ¬ Clean ([1,2,3,6,7,10,11,12,13,14] : List Int) ∧ jumps ([1,2,3,6,7,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,7,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9603d20b7480 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b74545f1137c : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d9b786cc4630 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,70,71,72,73,74,75,76,77,78] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,70,71,72,73,74,75,76,77,78] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,70,71,72,73,74,75,76,77,78] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ea89d2c2f480 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,51,52,53,54] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,51,52,53,54] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,51,52,53,54] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cf8104366c56 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,25,26,27,28,29,30,31,32,33] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,25,26,27,28,29,30,31,32,33] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,25,26,27,28,29,30,31,32,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6ab78a6bb878 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,38,39,40] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,38,39,40] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,38,39,40] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cc2d0e85835c : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ff5278a1f121 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0a959a7bb678 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,25,26,27] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,25,26,27] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,25,26,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f4eb2fd515f7 : ¬ Clean ([1,2,3,4,5,6,7,9,10,13,14,15,16,17,18,19] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,13,14,15,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,13,14,15,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d2fb53f7dd6b : ¬ Clean ([1,2,3,4,7,8,9,10,11,12] : List Int) ∧ jumps ([1,2,3,4,7,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,7,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_800d0064e40f : ¬ Clean ([1,4,5,6,7,8,9,10,11,12,13] : List Int) ∧ jumps ([1,4,5,6,7,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6,7,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_51b3896661ab : ¬ Clean ([1,2,3,4,5,8,9,10,11,12,13] : List Int) ∧ jumps ([1,2,3,4,5,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e62a69307504 : ¬ Clean ([1,3,4,5,7] : List Int) ∧ jumps ([1,3,4,5,7] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_afb749fd1c91 : ¬ Clean ([1,3,5,6,7,8,9,10,11,12] : List Int) ∧ jumps ([1,3,5,6,7,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,3,5,6,7,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_958ee59d81e9 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,23,24,25,26,27,28,29,30,31,32] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,23,24,25,26,27,28,29,30,31,32] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,23,24,25,26,27,28,29,30,31,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4d614a4474d7 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,34,35,36] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,34,35,36] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,34,35,36] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6618b407d52c : ¬ Clean ([1,2,3,4,5,6,7,13,14,15,16,17,18,19,20,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51] : List Int) ∧ jumps ([1,2,3,4,5,6,7,13,14,15,16,17,18,19,20,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,13,14,15,16,17,18,19,20,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7346a5f56c29 : ¬ Clean ([8,14,15,16,17,18,21,22,28,29] : List Int) ∧ jumps ([8,14,15,16,17,18,21,22,28,29] : List Int) = true ∧ ∃ l a b r, ([8,14,15,16,17,18,21,22,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_681de86b9208 : ¬ Clean ([1,2,3,4,5,6,7,7,8] : List Int) ∧ doubled ([1,2,3,4,5,6,7,7,8] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,7,8] : List Int) = l ++ (7 : Int) :: (7 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_ab1b11782699 : ¬ Clean ([1,2,3,4,5,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,75,76,77,78,79,80,81,82,83,84,85,86] : List Int) ∧ jumps ([1,2,3,4,5,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,75,76,77,78,79,80,81,82,83,84,85,86] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,75,76,77,78,79,80,81,82,83,84,85,86] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d5b41d9e7186 : ¬ Clean ([2,10,11] : List Int) ∧ jumps ([2,10,11] : List Int) = true ∧ ∃ l a b r, ([2,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_bd5cb1c41728 : ¬ Clean ([1,2,2,3,4,5,6] : List Int) ∧ doubled ([1,2,2,3,4,5,6] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_11f23e23a7cd : ¬ Clean ([1,36] : List Int) ∧ jumps ([1,36] : List Int) = true ∧ ∃ l a b r, ([1,36] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4c0a2c550753 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_59a5572753f3 : ¬ Clean ([1,3,4,6,7,9,10,12,13,14,19,21,23,25,26,27,28,29,30,31,32,33,34,35,36,37,38] : List Int) ∧ jumps ([1,3,4,6,7,9,10,12,13,14,19,21,23,25,26,27,28,29,30,31,32,33,34,35,36,37,38] : List Int) = true ∧ ∃ l a b r, ([1,3,4,6,7,9,10,12,13,14,19,21,23,25,26,27,28,29,30,31,32,33,34,35,36,37,38] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8e62de1fd7f0 : ¬ Clean ([1,2,4,6,8,9,10,11,12] : List Int) ∧ jumps ([1,2,4,6,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,4,6,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8f7e027c882e : ¬ Clean ([1,5,6,8,9,10,11,12] : List Int) ∧ jumps ([1,5,6,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,5,6,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c6cd803b40fd : ¬ Clean ([1,3,4,5,6,7,9] : List Int) ∧ jumps ([1,3,4,5,6,7,9] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3c95323c290b : ¬ Clean ([1,2,3,6,7,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) ∧ jumps ([1,2,3,6,7,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,7,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_16d58b62b260 : ¬ Clean ([1,2,5,6,7,8,9,11,12,13] : List Int) ∧ jumps ([1,2,5,6,7,8,9,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,8,9,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_efedbe75892a : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,25,26] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,25,26] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7cb2e91c3a59 : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12,13,16,17,18,19,20,22,23,24,26,27,28,29] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12,13,16,17,18,19,20,22,23,24,26,27,28,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12,13,16,17,18,19,20,22,23,24,26,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_214b3a969c95 : ¬ Clean ([1,2,3,4,5,6,8,9,10,11,12,13,14,15] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_6423497bb4d9 : ¬ Clean ([1,2,2,3,4,5,6,7,8,9,10,11,12,13,14] : List Int) ∧ doubled ([1,2,2,3,4,5,6,7,8,9,10,11,12,13,14] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6,7,8,9,10,11,12,13,14] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_2254d05aecf3 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0a169ab7c630 : ¬ Clean ([3,6,7] : List Int) ∧ jumps ([3,6,7] : List Int) = true ∧ ∃ l a b r, ([3,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8be4a7f11187 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,26,27,28,29,30] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,26,27,28,29,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,26,27,28,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_517c3137f7d5 : ¬ Clean ([1,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137] : List Int) ∧ jumps ([1,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137] : List Int) = true ∧ ∃ l a b r, ([1,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d2c3bd85d192 : ¬ Clean ([1,2,3,4,64] : List Int) ∧ jumps ([1,2,3,4,64] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,64] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6856d12adf56 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36,37,38,39,40,41,42] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36,37,38,39,40,41,42] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36,37,38,39,40,41,42] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b3c0a6ede34a : ¬ Clean ([1,2,3,4,5,6,7,8,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6a7d183ff59a : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,47,48,49,50,51,52,53,54,55,56,57,58] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,47,48,49,50,51,52,53,54,55,56,57,58] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,47,48,49,50,51,52,53,54,55,56,57,58] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0f51bdada56a : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_360ad3b39219 : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_499e81da9ee1 : ¬ Clean ([5,5] : List Int) ∧ doubled ([5,5] : List Int) = true ∧ ∃ l r, ([5,5] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_06c489f47d42 : ¬ Clean ([1,2,2,2,2,2,2] : List Int) ∧ doubled ([1,2,2,2,2,2,2] : List Int) = true ∧ ∃ l r, ([1,2,2,2,2,2,2] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_2e4d194c73f4 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,153,154,155,156,157,158,159,160] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,153,154,155,156,157,158,159,160] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,153,154,155,156,157,158,159,160] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3b90f60a369e : ¬ Clean ([1,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,96,97,98,99,100] : List Int) ∧ jumps ([1,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,96,97,98,99,100] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,96,97,98,99,100] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_88294c445692 : ¬ Clean ([36,45] : List Int) ∧ jumps ([36,45] : List Int) = true ∧ ∃ l a b r, ([36,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_23f3a77c96e1 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,39,40,41,42,43,44,45,46] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,39,40,41,42,43,44,45,46] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,39,40,41,42,43,44,45,46] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_eaab8c84a01a : ¬ Clean ([1,2,3,4,5,40] : List Int) ∧ jumps ([1,2,3,4,5,40] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,40] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7cca1d95c21e : ¬ Clean ([1,2,3,4,5,6,9,10,11] : List Int) ∧ jumps ([1,2,3,4,5,6,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_70084923a12b : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,167,168,169,170,182,183,184,185] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,167,168,169,170,182,183,184,185] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,167,168,169,170,182,183,184,185] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_557a2d3f9cac : ¬ Clean ([1,2,7,8,9,10,11,12,13,14,15,16,17] : List Int) ∧ jumps ([1,2,7,8,9,10,11,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,7,8,9,10,11,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_4f454a800743 : ¬ Clean ([2,3,4,4,6,7,8,9,10,11,12] : List Int) ∧ doubled ([2,3,4,4,6,7,8,9,10,11,12] : List Int) = true ∧ ∃ l r, ([2,3,4,4,6,7,8,9,10,11,12] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_cb3f23bd3408 : ¬ Clean ([101,102,103,104,105,106,107,201,202,203,204,205,206,207,208,209,210,301,302,303,304,305,306,307,308,401,402,403,404,405,501,502,503,504] : List Int) ∧ jumps ([101,102,103,104,105,106,107,201,202,203,204,205,206,207,208,209,210,301,302,303,304,305,306,307,308,401,402,403,404,405,501,502,503,504] : List Int) = true ∧ ∃ l a b r, ([101,102,103,104,105,106,107,201,202,203,204,205,206,207,208,209,210,301,302,303,304,305,306,307,308,401,402,403,404,405,501,502,503,504] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fa5c9941c4a5 : ¬ Clean ([1,2,103] : List Int) ∧ jumps ([1,2,103] : List Int) = true ∧ ∃ l a b r, ([1,2,103] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_eebe6186c585 : ¬ Clean ([1,2,105] : List Int) ∧ jumps ([1,2,105] : List Int) = true ∧ ∃ l a b r, ([1,2,105] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ecfe29a9d7b4 : ¬ Clean ([1,2,3,107] : List Int) ∧ jumps ([1,2,3,107] : List Int) = true ∧ ∃ l a b r, ([1,2,3,107] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c3813135ef8c : ¬ Clean ([1,202] : List Int) ∧ jumps ([1,202] : List Int) = true ∧ ∃ l a b r, ([1,202] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e69ac6b8ba5c : ¬ Clean ([1,203] : List Int) ∧ jumps ([1,203] : List Int) = true ∧ ∃ l a b r, ([1,203] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c737c1a6a953 : ¬ Clean ([1,2,3,4,5,6,7,8,204] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,204] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,204] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_09b055052484 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,206] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,206] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,206] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_156fe407a88b : ¬ Clean ([1,2,3,207] : List Int) ∧ jumps ([1,2,3,207] : List Int) = true ∧ ∃ l a b r, ([1,2,3,207] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7837ab10920f : ¬ Clean ([1,2,3,208] : List Int) ∧ jumps ([1,2,3,208] : List Int) = true ∧ ∃ l a b r, ([1,2,3,208] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f7d58b2de633 : ¬ Clean ([1,2,3,4,5,209] : List Int) ∧ jumps ([1,2,3,4,5,209] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,209] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_961d8767406a : ¬ Clean ([1,210] : List Int) ∧ jumps ([1,210] : List Int) = true ∧ ∃ l a b r, ([1,210] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e01a81ccc201 : ¬ Clean ([1,2,3,4,302] : List Int) ∧ jumps ([1,2,3,4,302] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,302] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b000dbb4aaca : ¬ Clean ([1,303] : List Int) ∧ jumps ([1,303] : List Int) = true ∧ ∃ l a b r, ([1,303] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fdbb165a4c2f : ¬ Clean ([1,2,304] : List Int) ∧ jumps ([1,2,304] : List Int) = true ∧ ∃ l a b r, ([1,2,304] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3b01d2599a8c : ¬ Clean ([1,306] : List Int) ∧ jumps ([1,306] : List Int) = true ∧ ∃ l a b r, ([1,306] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1fa80d2dd28c : ¬ Clean ([1,307] : List Int) ∧ jumps ([1,307] : List Int) = true ∧ ∃ l a b r, ([1,307] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9ac09caa7071 : ¬ Clean ([1,308] : List Int) ∧ jumps ([1,308] : List Int) = true ∧ ∃ l a b r, ([1,308] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_350df4761415 : ¬ Clean ([1,2,3,403] : List Int) ∧ jumps ([1,2,3,403] : List Int) = true ∧ ∃ l a b r, ([1,2,3,403] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bf83df075708 : ¬ Clean ([1,405] : List Int) ∧ jumps ([1,405] : List Int) = true ∧ ∃ l a b r, ([1,405] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f961dac91c54 : ¬ Clean ([1,2,3,4,502] : List Int) ∧ jumps ([1,2,3,4,502] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,502] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c9e323d1762f : ¬ Clean ([1,503] : List Int) ∧ jumps ([1,503] : List Int) = true ∧ ∃ l a b r, ([1,503] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6baab1357c6c : ¬ Clean ([1,504] : List Int) ∧ jumps ([1,504] : List Int) = true ∧ ∃ l a b r, ([1,504] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_30c75e6a7475 : ¬ Clean ([135,137,138,139,140,141,142,143,144,145] : List Int) ∧ jumps ([135,137,138,139,140,141,142,143,144,145] : List Int) = true ∧ ∃ l a b r, ([135,137,138,139,140,141,142,143,144,145] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_6d9f51e820d7 : ¬ Clean ([1,2,3,4,5,6,6,7] : List Int) ∧ doubled ([1,2,3,4,5,6,6,7] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,6,7] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_a3e539d96636 : ¬ Clean ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fbd646fd3325 : ¬ Clean ([1,2,3,4,5,6,7,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,52,53,54] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,52,53,54] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,52,53,54] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_65f211297fde : ¬ Clean ([2,4,8] : List Int) ∧ jumps ([2,4,8] : List Int) = true ∧ ∃ l a b r, ([2,4,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ac6508eb2ce0 : ¬ Clean ([1,2,3,4,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) ∧ jumps ([1,2,3,4,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_88403a2948e7 : ¬ Clean ([2,3,5,6,7] : List Int) ∧ jumps ([2,3,5,6,7] : List Int) = true ∧ ∃ l a b r, ([2,3,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_111522b6a76e : ¬ Clean ([1,2,16] : List Int) ∧ jumps ([1,2,16] : List Int) = true ∧ ∃ l a b r, ([1,2,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1cbd4bf0c984 : ¬ Clean ([1,20,21,22,23,24,25,26,27] : List Int) ∧ jumps ([1,20,21,22,23,24,25,26,27] : List Int) = true ∧ ∃ l a b r, ([1,20,21,22,23,24,25,26,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_da3150d7fe8f : ¬ Clean ([1,2,3,4,28,29,30] : List Int) ∧ jumps ([1,2,3,4,28,29,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,28,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_69d9dbfab61e : ¬ Clean ([1,9] : List Int) ∧ jumps ([1,9] : List Int) = true ∧ ∃ l a b r, ([1,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f5550bd77467 : ¬ Clean ([1,2,8,9] : List Int) ∧ jumps ([1,2,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_abe2647de283 : ¬ Clean ([1,2,14,15,16,17,18,19,20,21,22,23] : List Int) ∧ jumps ([1,2,14,15,16,17,18,19,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,14,15,16,17,18,19,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f47f0565a6f2 : ¬ Clean ([1,2,3,4,24] : List Int) ∧ jumps ([1,2,3,4,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4d42d025b2fc : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,28,29,30] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,28,29,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,28,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ad720b5884a2 : ¬ Clean ([2,4,5,6,7,9,10] : List Int) ∧ jumps ([2,4,5,6,7,9,10] : List Int) = true ∧ ∃ l a b r, ([2,4,5,6,7,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4221cf36eff6 : ¬ Clean ([2,9] : List Int) ∧ jumps ([2,9] : List Int) = true ∧ ∃ l a b r, ([2,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3121f3e17853 : ¬ Clean ([10,13,15,19] : List Int) ∧ jumps ([10,13,15,19] : List Int) = true ∧ ∃ l a b r, ([10,13,15,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_789887807885 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e16930a1805d : ¬ Clean ([1,2,115,116,120] : List Int) ∧ jumps ([1,2,115,116,120] : List Int) = true ∧ ∃ l a b r, ([1,2,115,116,120] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_310dee91e0c8 : ¬ Clean ([1,2,3,4,7,8,10] : List Int) ∧ jumps ([1,2,3,4,7,8,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,7,8,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_40a4144d4d9c : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bbaa4b8a20a3 : ¬ Clean ([16,19] : List Int) ∧ jumps ([16,19] : List Int) = true ∧ ∃ l a b r, ([16,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_12a9ab04a715 : ¬ Clean ([3,3,4,5,6] : List Int) ∧ doubled ([3,3,4,5,6] : List Int) = true ∧ ∃ l r, ([3,3,4,5,6] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_37aa30ae0afd : ¬ Clean ([1,2,3,4,5,6,28] : List Int) ∧ jumps ([1,2,3,4,5,6,28] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_462c028e6d4e : ¬ Clean ([2,3,4,5,5] : List Int) ∧ doubled ([2,3,4,5,5] : List Int) = true ∧ ∃ l r, ([2,3,4,5,5] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_f240a4513b81 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e1dc009a8222 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28,29,30,31,32,33] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28,29,30,31,32,33] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28,29,30,31,32,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_c8cd4d726537 : ¬ Clean ([1,2,5,5] : List Int) ∧ doubled ([1,2,5,5] : List Int) = true ∧ ∃ l r, ([1,2,5,5] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_b071fca4149a : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_11ca18252f0f : ¬ Clean ([1,2,11,12,13] : List Int) ∧ jumps ([1,2,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9a4364b79faf : ¬ Clean ([1,2,3,4,5,6,18] : List Int) ∧ jumps ([1,2,3,4,5,6,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_b26b3f671a4e : ¬ Clean ([1,2,2,4,5,6] : List Int) ∧ doubled ([1,2,2,4,5,6] : List Int) = true ∧ ∃ l r, ([1,2,2,4,5,6] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_438f159077a2 : ¬ Clean ([1,2,2,5] : List Int) ∧ doubled ([1,2,2,5] : List Int) = true ∧ ∃ l r, ([1,2,2,5] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_532fa66119d0 : ¬ Clean ([2,3,4,5,6,6,7,8] : List Int) ∧ doubled ([2,3,4,5,6,6,7,8] : List Int) = true ∧ ∃ l r, ([2,3,4,5,6,6,7,8] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_ca3436871e0f : ¬ Clean ([1,3,4,5,6,7,8,9,11,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) ∧ doubled ([1,3,4,5,6,7,8,9,11,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) = true ∧ ∃ l r, ([1,3,4,5,6,7,8,9,11,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) = l ++ (11 : Int) :: (11 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_350be7aad5ec : ¬ Clean ([1,2,4,6,7,8,9] : List Int) ∧ jumps ([1,2,4,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,4,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c6f168d381fa : ¬ Clean ([1,2,3,5,6,7,8,9,19] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7c25467cde97 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,18,19] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,18,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4e46e36e955f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,18,19,20,21,22,23] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,18,19,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,18,19,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_500ed0efd828 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,18,19,20,21,22,23,24,25,26] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,18,19,20,21,22,23,24,25,26] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,18,19,20,21,22,23,24,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9d2e26728172 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,18,19,20,21,22,23,24] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,18,19,20,21,22,23,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,18,19,20,21,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_804cd98b6c5c : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,15] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fc37807ac036 : ¬ Clean ([1,2,3,4,5,6,8,9,10,11,12,13,14,16,17,18] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11,12,13,14,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11,12,13,14,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f5b82ba727f6 : ¬ Clean ([1,2,3,4,5,6,7,8,9,20] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2abd340cf079 : ¬ Clean ([1,2,4,8,9,10,11,12,13,15] : List Int) ∧ jumps ([1,2,4,8,9,10,11,12,13,15] : List Int) = true ∧ ∃ l a b r, ([1,2,4,8,9,10,11,12,13,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b81b69bf8295 : ¬ Clean ([1,2,3,4,9,13,15] : List Int) ∧ jumps ([1,2,3,4,9,13,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,9,13,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c60d4fdfeb33 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_60f6ec5d0e8f : ¬ Clean ([1,2,2,2,3,4,5,6,7,8,9] : List Int) ∧ doubled ([1,2,2,2,3,4,5,6,7,8,9] : List Int) = true ∧ ∃ l r, ([1,2,2,2,3,4,5,6,7,8,9] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_12744334bf69 : ¬ Clean ([1,3,5,6,7] : List Int) ∧ jumps ([1,3,5,6,7] : List Int) = true ∧ ∃ l a b r, ([1,3,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7b63c73b5789 : ¬ Clean ([1,2,3,4,9,10,11,12,13] : List Int) ∧ jumps ([1,2,3,4,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_348422237d99 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_261e65d0509d : ¬ Clean ([1,2,3,4,5,6,9,9] : List Int) ∧ doubled ([1,2,3,4,5,6,9,9] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,9,9] : List Int) = l ++ (9 : Int) :: (9 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_bf6fce6a8e4b : ¬ Clean ([1,2,3,4,6,7,8,9,28,30,31,32,33,34,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,60,68,69] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,28,30,31,32,33,34,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,60,68,69] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,28,30,31,32,33,34,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,60,68,69] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3e2089587cf7 : ¬ Clean ([1,2,3,7,8,9,10] : List Int) ∧ jumps ([1,2,3,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5ae138cea049 : ¬ Clean ([1,2,13,14,15] : List Int) ∧ jumps ([1,2,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fe1124b5ee0f : ¬ Clean ([2,4,6] : List Int) ∧ jumps ([2,4,6] : List Int) = true ∧ ∃ l a b r, ([2,4,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3cf91b188460 : ¬ Clean ([6,7,8,12] : List Int) ∧ jumps ([6,7,8,12] : List Int) = true ∧ ∃ l a b r, ([6,7,8,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_e745f4a27b91 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,20,20,20,21,21,22,22,24,24,25,26,27,29,30,31,32,33,34,35,36] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,20,20,20,21,21,22,22,24,24,25,26,27,29,30,31,32,33,34,35,36] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,20,20,20,21,21,22,22,24,24,25,26,27,29,30,31,32,33,34,35,36] : List Int) = l ++ (20 : Int) :: (20 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_6cb51fda5cff : ¬ Clean ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9f596144976e : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,21,22,23,24] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,21,22,23,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,21,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fc4f5958be1a : ¬ Clean ([1,2,3,4,6,7,9] : List Int) ∧ jumps ([1,2,3,4,6,7,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_eac9612f2879 : ¬ Clean ([1,4,5,6,7,8,9,10,11,12,13,14,15,16,17] : List Int) ∧ jumps ([1,4,5,6,7,8,9,10,11,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6,7,8,9,10,11,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f0af67fd1cfe : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_19dd0742f2e1 : ¬ Clean ([6,8,10,11,12,13,14,15,16,17,18] : List Int) ∧ jumps ([6,8,10,11,12,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([6,8,10,11,12,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4913baec0d33 : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2d6a5c5e359c : ¬ Clean ([1,20,27] : List Int) ∧ jumps ([1,20,27] : List Int) = true ∧ ∃ l a b r, ([1,20,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dedeaf515340 : ¬ Clean ([7,8,9,10,11,12,13,14,33,34,35,36] : List Int) ∧ jumps ([7,8,9,10,11,12,13,14,33,34,35,36] : List Int) = true ∧ ∃ l a b r, ([7,8,9,10,11,12,13,14,33,34,35,36] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9e72bfe80e8a : ¬ Clean ([1,2,3,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) ∧ jumps ([1,2,3,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_294a86c1faa6 : ¬ Clean ([15,15,15] : List Int) ∧ doubled ([15,15,15] : List Int) = true ∧ ∃ l r, ([15,15,15] : List Int) = l ++ (15 : Int) :: (15 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_722a9d8702a1 : ¬ Clean ([3,4,8] : List Int) ∧ jumps ([3,4,8] : List Int) = true ∧ ∃ l a b r, ([3,4,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a2e4b91f26fa : ¬ Clean ([1,2,4,5,6,9,10,11] : List Int) ∧ jumps ([1,2,4,5,6,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_11c9303d8415 : ¬ Clean ([1,2,4,6,7] : List Int) ∧ jumps ([1,2,4,6,7] : List Int) = true ∧ ∃ l a b r, ([1,2,4,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_99628f9d930b : ¬ Clean ([1,2,10,10] : List Int) ∧ doubled ([1,2,10,10] : List Int) = true ∧ ∃ l r, ([1,2,10,10] : List Int) = l ++ (10 : Int) :: (10 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_afef5c1951cc : ¬ Clean ([1,3,4,5,6,9] : List Int) ∧ jumps ([1,3,4,5,6,9] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c6d8456e840c : ¬ Clean ([2,3,6] : List Int) ∧ jumps ([2,3,6] : List Int) = true ∧ ∃ l a b r, ([2,3,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_792fbe764684 : ¬ Clean ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7d680f588605 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d0fb27ed0526 : ¬ Clean ([1,2,3,4,5,6,7,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_53603af46415 : ¬ Clean ([1,2,3,4,5,6,7,9,11,12,13] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bb606c910b64 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,21,23,24] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,21,23,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,21,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c21a8f06fec8 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c0453efbd1cd : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,13,14] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_203e911c4328 : ¬ Clean ([1,2,3,5,6,8,9,10] : List Int) ∧ jumps ([1,2,3,5,6,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_f6e3160dd4c8 : ¬ Clean ([1,2,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) ∧ doubled ([1,2,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_354007da07b6 : ¬ Clean ([1,3,4,5,6,7,8,9,10,11,12,13] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
/-- 31.11.2017 is not a Gregorian date: month 11 of 2017 has fewer than 31 days. -/
theorem date_2017_11_31 : ¬ greg 2017 11 31 ∧ monthDays 2017 11 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.2.2018 is not a Gregorian date: month 2 of 2018 has fewer than 31 days. -/
theorem date_2018_2_31 : ¬ greg 2018 2 31 ∧ monthDays 2018 2 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.9.2024 is not a Gregorian date: month 9 of 2024 has fewer than 31 days. -/
theorem date_2024_9_31 : ¬ greg 2024 9 31 ∧ monthDays 2024 9 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.11.2022 is not a Gregorian date: month 11 of 2022 has fewer than 31 days. -/
theorem date_2022_11_31 : ¬ greg 2022 11 31 ∧ monthDays 2022 11 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.9.2003 is not a Gregorian date: month 9 of 2003 has fewer than 31 days. -/
theorem date_2003_9_31 : ¬ greg 2003 9 31 ∧ monthDays 2003 9 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.6.2025 is not a Gregorian date: month 6 of 2025 has fewer than 31 days. -/
theorem date_2025_6_31 : ¬ greg 2025 6 31 ∧ monthDays 2025 6 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 29.2.1953 is not a Gregorian date: month 2 of 1953 has fewer than 29 days. -/
theorem date_1953_2_29 : ¬ greg 1953 2 29 ∧ monthDays 1953 2 < 29 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.11.1995 is not a Gregorian date: month 11 of 1995 has fewer than 31 days. -/
theorem date_1995_11_31 : ¬ greg 1995 11 31 ∧ monthDays 1995 11 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.11.2007 is not a Gregorian date: month 11 of 2007 has fewer than 31 days. -/
theorem date_2007_11_31 : ¬ greg 2007 11 31 ∧ monthDays 2007 11 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 29.2.2009 is not a Gregorian date: month 2 of 2009 has fewer than 29 days. -/
theorem date_2009_2_29 : ¬ greg 2009 2 29 ∧ monthDays 2009 2 < 29 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.4.1992 is not a Gregorian date: month 4 of 1992 has fewer than 31 days. -/
theorem date_1992_4_31 : ¬ greg 1992 4 31 ∧ monthDays 1992 4 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.9.1963 is not a Gregorian date: month 9 of 1963 has fewer than 31 days. -/
theorem date_1963_9_31 : ¬ greg 1963 9 31 ∧ monthDays 1963 9 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 29.2.1975 is not a Gregorian date: month 2 of 1975 has fewer than 29 days. -/
theorem date_1975_2_29 : ¬ greg 1975 2 29 ∧ monthDays 1975 2 < 29 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.9.2008 is not a Gregorian date: month 9 of 2008 has fewer than 31 days. -/
theorem date_2008_9_31 : ¬ greg 2008 9 31 ∧ monthDays 2008 9 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.4.2020 is not a Gregorian date: month 4 of 2020 has fewer than 31 days. -/
theorem date_2020_4_31 : ¬ greg 2020 4 31 ∧ monthDays 2020 4 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 29.2.2017 is not a Gregorian date: month 2 of 2017 has fewer than 29 days. -/
theorem date_2017_2_29 : ¬ greg 2017 2 29 ∧ monthDays 2017 2 < 29 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.9.2000 is not a Gregorian date: month 9 of 2000 has fewer than 31 days. -/
theorem date_2000_9_31 : ¬ greg 2000 9 31 ∧ monthDays 2000 9 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.6.2009 is not a Gregorian date: month 6 of 2009 has fewer than 31 days. -/
theorem date_2009_6_31 : ¬ greg 2009 6 31 ∧ monthDays 2009 6 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.11.2011 is not a Gregorian date: month 11 of 2011 has fewer than 31 days. -/
theorem date_2011_11_31 : ¬ greg 2011 11 31 ∧ monthDays 2011 11 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.4.2015 is not a Gregorian date: month 4 of 2015 has fewer than 31 days. -/
theorem date_2015_4_31 : ¬ greg 2015 4 31 ∧ monthDays 2015 4 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.11.2016 is not a Gregorian date: month 11 of 2016 has fewer than 31 days. -/
theorem date_2016_11_31 : ¬ greg 2016 11 31 ∧ monthDays 2016 11 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 30.2.2016 is not a Gregorian date: month 2 of 2016 has fewer than 30 days. -/
theorem date_2016_2_30 : ¬ greg 2016 2 30 ∧ monthDays 2016 2 < 30 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.6.2018 is not a Gregorian date: month 6 of 2018 has fewer than 31 days. -/
theorem date_2018_6_31 : ¬ greg 2018 6 31 ∧ monthDays 2018 6 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
end National.DefCR
