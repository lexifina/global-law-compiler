-- proof-id: pf-c8c3b6cae5a0
import NatCore
import NatData
/-! Defect theorems for `fi` (check national, 17 Dec 2026): each exception of a national theorem in a
candidate class, with its witness. Statements are about the extracted labels / dates (see defects/fi.jsonl for spans). -/
namespace National.DefFI
open National Juris
open scoped National.Data
set_option maxRecDepth 100000
set_option maxHeartbeats 0
set_option Elab.async false

theorem art_repeat_55c8e72a2130 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,41] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,41] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,41] : List Int) = l ++ (41 : Int) :: (41 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_07b0062ab39d : ¬ Clean ([1,1] : List Int) ∧ doubled ([1,1] : List Int) = true ∧ ∃ l r, ([1,1] : List Int) = l ++ (1 : Int) :: (1 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_4e7d9e1c5771 : ¬ Clean ([1,1,1] : List Int) ∧ doubled ([1,1,1] : List Int) = true ∧ ∃ l r, ([1,1,1] : List Int) = l ++ (1 : Int) :: (1 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_6612b71f69f4 : ¬ Clean ([1,1,10] : List Int) ∧ doubled ([1,1,10] : List Int) = true ∧ ∃ l r, ([1,1,10] : List Int) = l ++ (1 : Int) :: (1 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_ad4ac9ea97f6 : ¬ Clean ([1,2,3,4,5,6,8,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72] : List Int) ∧ doubled ([1,2,3,4,5,6,8,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,8,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72] : List Int) = l ++ (8 : Int) :: (8 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_e38a46867675 : ¬ Clean ([1,1,2,3,4,5] : List Int) ∧ doubled ([1,1,2,3,4,5] : List Int) = true ∧ ∃ l r, ([1,1,2,3,4,5] : List Int) = l ++ (1 : Int) :: (1 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_4f3370bce5f7 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,17,18,19,20,21,22,23,24,25,26] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,17,18,19,20,21,22,23,24,25,26] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,17,18,19,20,21,22,23,24,25,26] : List Int) = l ++ (17 : Int) :: (17 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_c099a6682431 : ¬ Clean ([1,3,4,4,7,9,10] : List Int) ∧ doubled ([1,3,4,4,7,9,10] : List Int) = true ∧ ∃ l r, ([1,3,4,4,7,9,10] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_ba9d0fe9eb39 : ¬ Clean ([5,6,6] : List Int) ∧ doubled ([5,6,6] : List Int) = true ∧ ∃ l r, ([5,6,6] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_bffe8ab7ba58 : ¬ Clean ([3,3,7] : List Int) ∧ doubled ([3,3,7] : List Int) = true ∧ ∃ l r, ([3,3,7] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_1f4368aebe9a : ¬ Clean ([1,1,2,3,4,5,6,7,8] : List Int) ∧ doubled ([1,1,2,3,4,5,6,7,8] : List Int) = true ∧ ∃ l r, ([1,1,2,3,4,5,6,7,8] : List Int) = l ++ (1 : Int) :: (1 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_7d8924f4302c : ¬ Clean ([3,3,8] : List Int) ∧ doubled ([3,3,8] : List Int) = true ∧ ∃ l r, ([3,3,8] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_f5c6d30cff8b : ¬ Clean ([3,4,4,7,8,9,10,11,12,13] : List Int) ∧ doubled ([3,4,4,7,8,9,10,11,12,13] : List Int) = true ∧ ∃ l r, ([3,4,4,7,8,9,10,11,12,13] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_e03f18a5fd96 : ¬ Clean ([2,18,18] : List Int) ∧ doubled ([2,18,18] : List Int) = true ∧ ∃ l r, ([2,18,18] : List Int) = l ++ (18 : Int) :: (18 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_f8115f53c3c7 : ¬ Clean ([3,3,4,7] : List Int) ∧ doubled ([3,3,4,7] : List Int) = true ∧ ∃ l r, ([3,3,4,7] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_d14ea6330304 : ¬ Clean ([2,2] : List Int) ∧ doubled ([2,2] : List Int) = true ∧ ∃ l r, ([2,2] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_309230a11061 : ¬ Clean ([1,2,4,4] : List Int) ∧ doubled ([1,2,4,4] : List Int) = true ∧ ∃ l r, ([1,2,4,4] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_9a435933ce4b : ¬ Clean ([3,3] : List Int) ∧ doubled ([3,3] : List Int) = true ∧ ∃ l r, ([3,3] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_0c37fdd5919e : ¬ Clean ([7,7] : List Int) ∧ doubled ([7,7] : List Int) = true ∧ ∃ l r, ([7,7] : List Int) = l ++ (7 : Int) :: (7 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_f0ef4aab8a8f : ¬ Clean ([4,4] : List Int) ∧ doubled ([4,4] : List Int) = true ∧ ∃ l r, ([4,4] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_123e48dd86dc : ¬ Clean ([1,4,4] : List Int) ∧ doubled ([1,4,4] : List Int) = true ∧ ∃ l r, ([1,4,4] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_dcbbf9db8244 : ¬ Clean ([2,7,7,7] : List Int) ∧ doubled ([2,7,7,7] : List Int) = true ∧ ∃ l r, ([2,7,7,7] : List Int) = l ++ (7 : Int) :: (7 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_52c090e7189e : ¬ Clean ([5,8,8,11,17,21] : List Int) ∧ doubled ([5,8,8,11,17,21] : List Int) = true ∧ ∃ l r, ([5,8,8,11,17,21] : List Int) = l ++ (8 : Int) :: (8 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_e0329d186d8d : ¬ Clean ([2,5,5] : List Int) ∧ doubled ([2,5,5] : List Int) = true ∧ ∃ l r, ([2,5,5] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_2e6cfab73dbd : ¬ Clean ([5,5] : List Int) ∧ doubled ([5,5] : List Int) = true ∧ ∃ l r, ([5,5] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_b991af3fcd0e : ¬ Clean ([2,4,4] : List Int) ∧ doubled ([2,4,4] : List Int) = true ∧ ∃ l r, ([2,4,4] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_2f4035857957 : ¬ Clean ([1,1,8] : List Int) ∧ doubled ([1,1,8] : List Int) = true ∧ ∃ l r, ([1,1,8] : List Int) = l ++ (1 : Int) :: (1 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_ecf029447320 : ¬ Clean ([3,3,5,6] : List Int) ∧ doubled ([3,3,5,6] : List Int) = true ∧ ∃ l r, ([3,3,5,6] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_72cab3e20735 : ¬ Clean ([8,8,9,10,16,20] : List Int) ∧ doubled ([8,8,9,10,16,20] : List Int) = true ∧ ∃ l r, ([8,8,9,10,16,20] : List Int) = l ++ (8 : Int) :: (8 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_0af0c5371ca6 : ¬ Clean ([11,11] : List Int) ∧ doubled ([11,11] : List Int) = true ∧ ∃ l r, ([11,11] : List Int) = l ++ (11 : Int) :: (11 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_0e542247a68f : ¬ Clean ([7,9,9,11] : List Int) ∧ doubled ([7,9,9,11] : List Int) = true ∧ ∃ l r, ([7,9,9,11] : List Int) = l ++ (9 : Int) :: (9 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_2a40b612d5ba : ¬ Clean ([2,2,3,5] : List Int) ∧ doubled ([2,2,3,5] : List Int) = true ∧ ∃ l r, ([2,2,3,5] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_4ee94c36426f : ¬ Clean ([1,1,6] : List Int) ∧ doubled ([1,1,6] : List Int) = true ∧ ∃ l r, ([1,1,6] : List Int) = l ++ (1 : Int) :: (1 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_40332cdfdb1d : ¬ Clean ([1,1,4,5] : List Int) ∧ doubled ([1,1,4,5] : List Int) = true ∧ ∃ l r, ([1,1,4,5] : List Int) = l ++ (1 : Int) :: (1 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_0de52cf90c60 : ¬ Clean ([1,1,2,3,10] : List Int) ∧ doubled ([1,1,2,3,10] : List Int) = true ∧ ∃ l r, ([1,1,2,3,10] : List Int) = l ++ (1 : Int) :: (1 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_9ed2eff3d2d4 : ¬ Clean ([1,2,3,4,6,7,8,9,10,11,12,13] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9e45a5cbe6b8 : ¬ Clean ([2,3,4,5,6,7,8,10] : List Int) ∧ jumps ([2,3,4,5,6,7,8,10] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,6,7,8,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_594ce4a888d3 : ¬ Clean ([1,2,4] : List Int) ∧ jumps ([1,2,4] : List Int) = true ∧ ∃ l a b r, ([1,2,4] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2faed720f396 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,14] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6f4f615b8abe : ¬ Clean ([1,2,3,5,6,7,8,9,10] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5775568470c5 : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_db7b52315b88 : ¬ Clean ([1,2,3,4,5,6,7,9,10,11,12,13] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3d7585eafc8f : ¬ Clean ([1,2,3,4,5,6,8,9,10,11] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5133c0bc7fcd : ¬ Clean ([1,2,3,4,6,7] : List Int) ∧ jumps ([1,2,3,4,6,7] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8f059d3e623d : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9a3361ce003a : ¬ Clean ([1,2,3,4,6,7,8,9,10,12] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,10,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,10,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_52530c60ddd4 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,19,21,22,23,24,25,26,27] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,19,21,22,23,24,25,26,27] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,19,21,22,23,24,25,26,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bfe000c5cbbb : ¬ Clean ([1,2,3,4,5,7] : List Int) ∧ jumps ([1,2,3,4,5,7] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_400a741413c6 : ¬ Clean ([1,2,4,5,7,8,9] : List Int) ∧ jumps ([1,2,4,5,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9fbde5af7d1a : ¬ Clean ([1,3,4] : List Int) ∧ jumps ([1,3,4] : List Int) = true ∧ ∃ l a b r, ([1,3,4] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fa87ec31fee9 : ¬ Clean ([1,2,3,4,6] : List Int) ∧ jumps ([1,2,3,4,6] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_37c9d9b83e7a : ¬ Clean ([1,2,3,4,5,9,10,11,12] : List Int) ∧ jumps ([1,2,3,4,5,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7cdee49bfd34 : ¬ Clean ([1,2,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) ∧ jumps ([1,2,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) = true ∧ ∃ l a b r, ([1,2,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e231e0bcf29f : ¬ Clean ([1,2,3,5] : List Int) ∧ jumps ([1,2,3,5] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_34371ea6235c : ¬ Clean ([1,2,3,5,6,7] : List Int) ∧ jumps ([1,2,3,5,6,7] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9141cdbf4e5f : ¬ Clean ([1,2,3,4,5,6,7,8,10,11] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_38287b7a934a : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_210e1239fb8c : ¬ Clean ([1,3,4,5,6,7] : List Int) ∧ jumps ([1,3,4,5,6,7] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f067134895f3 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_534f8c3fc64e : ¬ Clean ([1,2,4,7,8,9,10,11,12,13,14] : List Int) ∧ jumps ([1,2,4,7,8,9,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,4,7,8,9,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d40430729c70 : ¬ Clean ([1,3] : List Int) ∧ jumps ([1,3] : List Int) = true ∧ ∃ l a b r, ([1,3] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b0eb3539fc30 : ¬ Clean ([1,2,3,4,5,6,7,9,10,11,13] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_074acd779338 : ¬ Clean ([1,2,3,6,7,8,9,10,11,13,14,16,17] : List Int) ∧ jumps ([1,2,3,6,7,8,9,10,11,13,14,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,7,8,9,10,11,13,14,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4b5a0515c7af : ¬ Clean ([1,2,3,4,5,6,7,8,9,11] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a3b73c812220 : ¬ Clean ([1,2,3,5,7,8,9,10,11,12,13,14] : List Int) ∧ jumps ([1,2,3,5,7,8,9,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,7,8,9,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6bd0f9f35db4 : ¬ Clean ([1,2,4,5,6,7] : List Int) ∧ jumps ([1,2,4,5,6,7] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8c274d169b9a : ¬ Clean ([3,4,5,6,7,8,10,11,12,13,14,15,16] : List Int) ∧ jumps ([3,4,5,6,7,8,10,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([3,4,5,6,7,8,10,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_78d1a160a36e : ¬ Clean ([1,3,4,5,6,7,8,9,10,11,12] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_11a5c5ecd37f : ¬ Clean ([1,2,4,5] : List Int) ∧ jumps ([1,2,4,5] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_85edfe27704c : ¬ Clean ([1,3,4,5] : List Int) ∧ jumps ([1,3,4,5] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e111e03417b5 : ¬ Clean ([1,2,3,6] : List Int) ∧ jumps ([1,2,3,6] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0f2c9ab865fb : ¬ Clean ([1,2,4,5,6,7,8,9,10] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_20137f30489c : ¬ Clean ([1,2,3,4,5,6,8,10,11,12,13,14,15,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) ∧ jumps ([1,2,3,4,5,6,8,10,11,12,13,14,15,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,10,11,12,13,14,15,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_87a0b3a97000 : ¬ Clean ([1,2,3,4,5,7,8,9,10] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dcaf830ef0b5 : ¬ Clean ([1,2,4,5,6] : List Int) ∧ jumps ([1,2,4,5,6] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7b294471e553 : ¬ Clean ([1,2,3,5,6,7,8] : List Int) ∧ jumps ([1,2,3,5,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2db5b2422aed : ¬ Clean ([1,2,3,4,5,7,8,9] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5cd6718361c8 : ¬ Clean ([1,2,3,4,5,6,7,9] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f9964721e493 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_32c22d768bbc : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_20e3e5ace26e : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28,29,30] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28,29,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4a7d3f768382 : ¬ Clean ([1,2,3,6,8,9,10,11] : List Int) ∧ jumps ([1,2,3,6,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9d055f62be2e : ¬ Clean ([2,4,5,6,7,8,9,10,11] : List Int) ∧ jumps ([2,4,5,6,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([2,4,5,6,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_facfdeaec741 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3f4eafdcc92c : ¬ Clean ([1,2,3,5,6] : List Int) ∧ jumps ([1,2,3,5,6] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2e1627937e8a : ¬ Clean ([1,4,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) ∧ jumps ([1,4,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7d5b032f25ef : ¬ Clean ([1,2,3,5,7,8,9,10,11,12,13] : List Int) ∧ jumps ([1,2,3,5,7,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,7,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_be5a58ed13c9 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_55731638c251 : ¬ Clean ([1,2,3,4,8,9,10] : List Int) ∧ jumps ([1,2,3,4,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c6dec96d469d : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e62a69307504 : ¬ Clean ([1,3,4,5,7] : List Int) ∧ jumps ([1,3,4,5,7] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8a8f3fd4d023 : ¬ Clean ([1,3,4,5,6] : List Int) ∧ jumps ([1,3,4,5,6] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ee9996a61459 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dfcc3ab492dc : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,25,26,27,28,29,30,31,32,33,34,35,36,37,38] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,25,26,27,28,29,30,31,32,33,34,35,36,37,38] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,25,26,27,28,29,30,31,32,33,34,35,36,37,38] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a1c7a1b439de : ¬ Clean ([1,2,3,4,5,6,9] : List Int) ∧ jumps ([1,2,3,4,5,6,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8bd3d9894f93 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_477e2244d371 : ¬ Clean ([1,2,4,5,6,8,9,10,11,12] : List Int) ∧ jumps ([1,2,4,5,6,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a77496c2249d : ¬ Clean ([1,2,3,4,6,7,8] : List Int) ∧ jumps ([1,2,3,4,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a0cf3a8f9d6a : ¬ Clean ([1,2,3,5,6,7,8,9,10,11] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_1bf8aaa5c459 : ¬ Clean ([1,2,4,4,5,6,7,8] : List Int) ∧ doubled ([1,2,4,4,5,6,7,8] : List Int) = true ∧ ∃ l r, ([1,2,4,4,5,6,7,8] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_d3365dd661cf : ¬ Clean ([2,2] : List Int) ∧ doubled ([2,2] : List Int) = true ∧ ∃ l r, ([2,2] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_3b23f278c704 : ¬ Clean ([3,3] : List Int) ∧ doubled ([3,3] : List Int) = true ∧ ∃ l r, ([3,3] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_096dbc166121 : ¬ Clean ([4,4] : List Int) ∧ doubled ([4,4] : List Int) = true ∧ ∃ l r, ([4,4] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_7cd1c5c9e300 : ¬ Clean ([3,4,5,8,22] : List Int) ∧ jumps ([3,4,5,8,22] : List Int) = true ∧ ∃ l a b r, ([3,4,5,8,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4fbb504dc79d : ¬ Clean ([1,4] : List Int) ∧ jumps ([1,4] : List Int) = true ∧ ∃ l a b r, ([1,4] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_59b38ca37360 : ¬ Clean ([31,34] : List Int) ∧ jumps ([31,34] : List Int) = true ∧ ∃ l a b r, ([31,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_147e29662a3b : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d9077b53dea5 : ¬ Clean ([9,10,11,13] : List Int) ∧ jumps ([9,10,11,13] : List Int) = true ∧ ∃ l a b r, ([9,10,11,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f90fdd3002aa : ¬ Clean ([3,24] : List Int) ∧ jumps ([3,24] : List Int) = true ∧ ∃ l a b r, ([3,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_80ee59ae636b : ¬ Clean ([3,24,39,40] : List Int) ∧ jumps ([3,24,39,40] : List Int) = true ∧ ∃ l a b r, ([3,24,39,40] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_d4e2498e864e : ¬ Clean ([1,2,3,3,5,6,7,8,9,10] : List Int) ∧ doubled ([1,2,3,3,5,6,7,8,9,10] : List Int) = true ∧ ∃ l r, ([1,2,3,3,5,6,7,8,9,10] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_8032fcad2448 : ¬ Clean ([1,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) ∧ jumps ([1,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) = true ∧ ∃ l a b r, ([1,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5ff580c6ebbd : ¬ Clean ([12,22] : List Int) ∧ jumps ([12,22] : List Int) = true ∧ ∃ l a b r, ([12,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f8130288942d : ¬ Clean ([3,6] : List Int) ∧ jumps ([3,6] : List Int) = true ∧ ∃ l a b r, ([3,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a8dc54bae00a : ¬ Clean ([2,3,4,8] : List Int) ∧ jumps ([2,3,4,8] : List Int) = true ∧ ∃ l a b r, ([2,3,4,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_95194143becc : ¬ Clean ([4,9] : List Int) ∧ jumps ([4,9] : List Int) = true ∧ ∃ l a b r, ([4,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0eb45ed665af : ¬ Clean ([2,5] : List Int) ∧ jumps ([2,5] : List Int) = true ∧ ∃ l a b r, ([2,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d9f1c0122c8f : ¬ Clean ([17,21] : List Int) ∧ jumps ([17,21] : List Int) = true ∧ ∃ l a b r, ([17,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8320bd334d80 : ¬ Clean ([20,22] : List Int) ∧ jumps ([20,22] : List Int) = true ∧ ∃ l a b r, ([20,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4812860c386b : ¬ Clean ([5,7,10] : List Int) ∧ jumps ([5,7,10] : List Int) = true ∧ ∃ l a b r, ([5,7,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fff4aac3340d : ¬ Clean ([1,2,5] : List Int) ∧ jumps ([1,2,5] : List Int) = true ∧ ∃ l a b r, ([1,2,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f832d1e96b0a : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,14] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_65f211297fde : ¬ Clean ([2,4,8] : List Int) ∧ jumps ([2,4,8] : List Int) = true ∧ ∃ l a b r, ([2,4,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e14cb77d534a : ¬ Clean ([4,7] : List Int) ∧ jumps ([4,7] : List Int) = true ∧ ∃ l a b r, ([4,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_654c974c9054 : ¬ Clean ([1,2,2] : List Int) ∧ doubled ([1,2,2] : List Int) = true ∧ ∃ l r, ([1,2,2] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_393c888d210c : ¬ Clean ([5,29,43,44] : List Int) ∧ jumps ([5,29,43,44] : List Int) = true ∧ ∃ l a b r, ([5,29,43,44] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9a1647708207 : ¬ Clean ([9,25] : List Int) ∧ jumps ([9,25] : List Int) = true ∧ ∃ l a b r, ([9,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_446f955e7f61 : ¬ Clean ([4,6] : List Int) ∧ jumps ([4,6] : List Int) = true ∧ ∃ l a b r, ([4,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_db6caac5dbd4 : ¬ Clean ([25,31,47] : List Int) ∧ jumps ([25,31,47] : List Int) = true ∧ ∃ l a b r, ([25,31,47] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4153105efb66 : ¬ Clean ([1,4,8] : List Int) ∧ jumps ([1,4,8] : List Int) = true ∧ ∃ l a b r, ([1,4,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_916e79305e58 : ¬ Clean ([4,6,7] : List Int) ∧ jumps ([4,6,7] : List Int) = true ∧ ∃ l a b r, ([4,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a1f7be003afd : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fd0fbf686c8f : ¬ Clean ([6,8] : List Int) ∧ jumps ([6,8] : List Int) = true ∧ ∃ l a b r, ([6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0ccc73719f4c : ¬ Clean ([1,2,3,4,5,6,7,9,10,11] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_652cb348dc37 : ¬ Clean ([7,9] : List Int) ∧ jumps ([7,9] : List Int) = true ∧ ∃ l a b r, ([7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_45d7891cbf08 : ¬ Clean ([2,4] : List Int) ∧ jumps ([2,4] : List Int) = true ∧ ∃ l a b r, ([2,4] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b28a009e4fbe : ¬ Clean ([2,4,5,6,7] : List Int) ∧ jumps ([2,4,5,6,7] : List Int) = true ∧ ∃ l a b r, ([2,4,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d2207b174b9b : ¬ Clean ([2,3,6,7] : List Int) ∧ jumps ([2,3,6,7] : List Int) = true ∧ ∃ l a b r, ([2,3,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b22c05303a11 : ¬ Clean ([6,10] : List Int) ∧ jumps ([6,10] : List Int) = true ∧ ∃ l a b r, ([6,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ca3f13c4ccac : ¬ Clean ([1,2,3,4,5,6,8] : List Int) ∧ jumps ([1,2,3,4,5,6,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_72229f09c15c : ¬ Clean ([4,8,12,13] : List Int) ∧ jumps ([4,8,12,13] : List Int) = true ∧ ∃ l a b r, ([4,8,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_135f947de022 : ¬ Clean ([4,8] : List Int) ∧ jumps ([4,8] : List Int) = true ∧ ∃ l a b r, ([4,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9f06378ff7fd : ¬ Clean ([4,8,10,11,12] : List Int) ∧ jumps ([4,8,10,11,12] : List Int) = true ∧ ∃ l a b r, ([4,8,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_356ec012d309 : ¬ Clean ([3,8,9,10] : List Int) ∧ jumps ([3,8,9,10] : List Int) = true ∧ ∃ l a b r, ([3,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b8cf368da478 : ¬ Clean ([8,13] : List Int) ∧ jumps ([8,13] : List Int) = true ∧ ∃ l a b r, ([8,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e4338de29085 : ¬ Clean ([7,14] : List Int) ∧ jumps ([7,14] : List Int) = true ∧ ∃ l a b r, ([7,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bf30f1a4612d : ¬ Clean ([3,5,6,10] : List Int) ∧ jumps ([3,5,6,10] : List Int) = true ∧ ∃ l a b r, ([3,5,6,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0b2cdc66f9f1 : ¬ Clean ([11,14] : List Int) ∧ jumps ([11,14] : List Int) = true ∧ ∃ l a b r, ([11,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1373d0cbff73 : ¬ Clean ([3,4,9] : List Int) ∧ jumps ([3,4,9] : List Int) = true ∧ ∃ l a b r, ([3,4,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_493ede03002c : ¬ Clean ([3,5] : List Int) ∧ jumps ([3,5] : List Int) = true ∧ ∃ l a b r, ([3,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_24115317bf8a : ¬ Clean ([11,20] : List Int) ∧ jumps ([11,20] : List Int) = true ∧ ∃ l a b r, ([11,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_377a55fd7e72 : ¬ Clean ([2,6,9,14,15,17,18,19] : List Int) ∧ jumps ([2,6,9,14,15,17,18,19] : List Int) = true ∧ ∃ l a b r, ([2,6,9,14,15,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_60ee1a4ff069 : ¬ Clean ([2,4,7] : List Int) ∧ jumps ([2,4,7] : List Int) = true ∧ ∃ l a b r, ([2,4,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b1ada80a261f : ¬ Clean ([4,13,14,15] : List Int) ∧ jumps ([4,13,14,15] : List Int) = true ∧ ∃ l a b r, ([4,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9c7d5a480dae : ¬ Clean ([3,7,14,16,17,23] : List Int) ∧ jumps ([3,7,14,16,17,23] : List Int) = true ∧ ∃ l a b r, ([3,7,14,16,17,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c03b4281c7ec : ¬ Clean ([2,4,6,9,10,11] : List Int) ∧ jumps ([2,4,6,9,10,11] : List Int) = true ∧ ∃ l a b r, ([2,4,6,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_754ac4af5ebc : ¬ Clean ([1,4,5,9] : List Int) ∧ jumps ([1,4,5,9] : List Int) = true ∧ ∃ l a b r, ([1,4,5,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_03f84991956e : ¬ Clean ([1,6] : List Int) ∧ jumps ([1,6] : List Int) = true ∧ ∃ l a b r, ([1,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_707e36ba3c47 : ¬ Clean ([1,4,5] : List Int) ∧ jumps ([1,4,5] : List Int) = true ∧ ∃ l a b r, ([1,4,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_20c6bc129b94 : ¬ Clean ([1,3,4,6] : List Int) ∧ jumps ([1,3,4,6] : List Int) = true ∧ ∃ l a b r, ([1,3,4,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0ffb20301766 : ¬ Clean ([1,4,6] : List Int) ∧ jumps ([1,4,6] : List Int) = true ∧ ∃ l a b r, ([1,4,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3e8454915ed0 : ¬ Clean ([1,5] : List Int) ∧ jumps ([1,5] : List Int) = true ∧ ∃ l a b r, ([1,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cbd578eb87ee : ¬ Clean ([2,8] : List Int) ∧ jumps ([2,8] : List Int) = true ∧ ∃ l a b r, ([2,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_13206adde625 : ¬ Clean ([1,2,4,7,10,12,15,16,17,20,21,23,27,71] : List Int) ∧ jumps ([1,2,4,7,10,12,15,16,17,20,21,23,27,71] : List Int) = true ∧ ∃ l a b r, ([1,2,4,7,10,12,15,16,17,20,21,23,27,71] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cb1f51af5a5f : ¬ Clean ([1,3,6] : List Int) ∧ jumps ([1,3,6] : List Int) = true ∧ ∃ l a b r, ([1,3,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c0734d2f1a74 : ¬ Clean ([15,21,22,23] : List Int) ∧ jumps ([15,21,22,23] : List Int) = true ∧ ∃ l a b r, ([15,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9aab7f4c5ab3 : ¬ Clean ([2,7,8] : List Int) ∧ jumps ([2,7,8] : List Int) = true ∧ ∃ l a b r, ([2,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7047e49f1abe : ¬ Clean ([4,11,12,14] : List Int) ∧ jumps ([4,11,12,14] : List Int) = true ∧ ∃ l a b r, ([4,11,12,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_49857c26de8b : ¬ Clean ([5,9] : List Int) ∧ jumps ([5,9] : List Int) = true ∧ ∃ l a b r, ([5,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e01ec2ed38e0 : ¬ Clean ([3,14] : List Int) ∧ jumps ([3,14] : List Int) = true ∧ ∃ l a b r, ([3,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0b4c9684529e : ¬ Clean ([13,18,20,23,24] : List Int) ∧ jumps ([13,18,20,23,24] : List Int) = true ∧ ∃ l a b r, ([13,18,20,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ef4fa7b9c972 : ¬ Clean ([2,3,5] : List Int) ∧ jumps ([2,3,5] : List Int) = true ∧ ∃ l a b r, ([2,3,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4cc0632a44cb : ¬ Clean ([2,4,5] : List Int) ∧ jumps ([2,4,5] : List Int) = true ∧ ∃ l a b r, ([2,4,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9d332fb9a3ae : ¬ Clean ([3,8,9,10,11] : List Int) ∧ jumps ([3,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([3,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_346bdc447cfb : ¬ Clean ([1,2,3,9] : List Int) ∧ jumps ([1,2,3,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_28bffdf79fa1 : ¬ Clean ([4,5,7,8,9,10] : List Int) ∧ jumps ([4,5,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([4,5,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cf3545ab5a67 : ¬ Clean ([5,6,10] : List Int) ∧ jumps ([5,6,10] : List Int) = true ∧ ∃ l a b r, ([5,6,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0cc4e23f3bc7 : ¬ Clean ([8,10,11,12,13,14,15,16,17,18,19] : List Int) ∧ jumps ([8,10,11,12,13,14,15,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([8,10,11,12,13,14,15,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b3ac142b47d7 : ¬ Clean ([5,13,14,22,23] : List Int) ∧ jumps ([5,13,14,22,23] : List Int) = true ∧ ∃ l a b r, ([5,13,14,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2ea52ed4d690 : ¬ Clean ([10,11,14,18,19,20] : List Int) ∧ jumps ([10,11,14,18,19,20] : List Int) = true ∧ ∃ l a b r, ([10,11,14,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cc1752014729 : ¬ Clean ([3,7] : List Int) ∧ jumps ([3,7] : List Int) = true ∧ ∃ l a b r, ([3,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_172caf5e3605 : ¬ Clean ([2,6] : List Int) ∧ jumps ([2,6] : List Int) = true ∧ ∃ l a b r, ([2,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_56ed84a1ba1f : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_05483f7562a8 : ¬ Clean ([1,2,12,13,14] : List Int) ∧ jumps ([1,2,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fec62cff0ccc : ¬ Clean ([2,9,10,11] : List Int) ∧ jumps ([2,9,10,11] : List Int) = true ∧ ∃ l a b r, ([2,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2fc64ce8535b : ¬ Clean ([3,8,18,19,20,21,22,23,24,25] : List Int) ∧ jumps ([3,8,18,19,20,21,22,23,24,25] : List Int) = true ∧ ∃ l a b r, ([3,8,18,19,20,21,22,23,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e908c7e278fd : ¬ Clean ([2,3,4,5,9,10,11,12] : List Int) ∧ jumps ([2,3,4,5,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0f49bcb42350 : ¬ Clean ([7,14,15,16,19] : List Int) ∧ jumps ([7,14,15,16,19] : List Int) = true ∧ ∃ l a b r, ([7,14,15,16,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4f34a66a8bce : ¬ Clean ([2,7,8,9,10] : List Int) ∧ jumps ([2,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([2,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fea1721fa711 : ¬ Clean ([2,3,8] : List Int) ∧ jumps ([2,3,8] : List Int) = true ∧ ∃ l a b r, ([2,3,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_62f7966733a1 : ¬ Clean ([4,10,12,13,14] : List Int) ∧ jumps ([4,10,12,13,14] : List Int) = true ∧ ∃ l a b r, ([4,10,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ab013295f912 : ¬ Clean ([3,7,10] : List Int) ∧ jumps ([3,7,10] : List Int) = true ∧ ∃ l a b r, ([3,7,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5b5bd97f9feb : ¬ Clean ([7,12] : List Int) ∧ jumps ([7,12] : List Int) = true ∧ ∃ l a b r, ([7,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5b31d3b6bde4 : ¬ Clean ([3,4,6] : List Int) ∧ jumps ([3,4,6] : List Int) = true ∧ ∃ l a b r, ([3,4,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_17d90f81a3ca : ¬ Clean ([3,5,6,7] : List Int) ∧ jumps ([3,5,6,7] : List Int) = true ∧ ∃ l a b r, ([3,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a0987096e29d : ¬ Clean ([1,6,7,8] : List Int) ∧ jumps ([1,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_82bc7b0ff8c8 : ¬ Clean ([6,15,17] : List Int) ∧ jumps ([6,15,17] : List Int) = true ∧ ∃ l a b r, ([6,15,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fb5a5425ed14 : ¬ Clean ([20,24,32,33,34,35,38,40,71,73,85] : List Int) ∧ jumps ([20,24,32,33,34,35,38,40,71,73,85] : List Int) = true ∧ ∃ l a b r, ([20,24,32,33,34,35,38,40,71,73,85] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_511a61903f40 : ¬ Clean ([5,7] : List Int) ∧ jumps ([5,7] : List Int) = true ∧ ∃ l a b r, ([5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d6fd66904394 : ¬ Clean ([3,4,7] : List Int) ∧ jumps ([3,4,7] : List Int) = true ∧ ∃ l a b r, ([3,4,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d7b1ddc9f962 : ¬ Clean ([5,7,9,13] : List Int) ∧ jumps ([5,7,9,13] : List Int) = true ∧ ∃ l a b r, ([5,7,9,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d694498d3bb8 : ¬ Clean ([61,84,85] : List Int) ∧ jumps ([61,84,85] : List Int) = true ∧ ∃ l a b r, ([61,84,85] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_518cd2917390 : ¬ Clean ([6,8,12] : List Int) ∧ jumps ([6,8,12] : List Int) = true ∧ ∃ l a b r, ([6,8,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e8bb530573ac : ¬ Clean ([1,2,3,4,5,6,9,10,11,12,13,14] : List Int) ∧ jumps ([1,2,3,4,5,6,9,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,9,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a7d45c9c452c : ¬ Clean ([14,16,17,18] : List Int) ∧ jumps ([14,16,17,18] : List Int) = true ∧ ∃ l a b r, ([14,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_541eb596563c : ¬ Clean ([2,8,17] : List Int) ∧ jumps ([2,8,17] : List Int) = true ∧ ∃ l a b r, ([2,8,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1ac23e60b439 : ¬ Clean ([8,17,20] : List Int) ∧ jumps ([8,17,20] : List Int) = true ∧ ∃ l a b r, ([8,17,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_36a58d5d758c : ¬ Clean ([2,4,5,12] : List Int) ∧ jumps ([2,4,5,12] : List Int) = true ∧ ∃ l a b r, ([2,4,5,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8bf47595ddc0 : ¬ Clean ([2,4,12] : List Int) ∧ jumps ([2,4,12] : List Int) = true ∧ ∃ l a b r, ([2,4,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_968bc65e6658 : ¬ Clean ([1,9,11,12] : List Int) ∧ jumps ([1,9,11,12] : List Int) = true ∧ ∃ l a b r, ([1,9,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6325d3b9ce8c : ¬ Clean ([3,7,14,15,18] : List Int) ∧ jumps ([3,7,14,15,18] : List Int) = true ∧ ∃ l a b r, ([3,7,14,15,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3a2e961685e8 : ¬ Clean ([13,21,22,24,26,28,31,34] : List Int) ∧ jumps ([13,21,22,24,26,28,31,34] : List Int) = true ∧ ∃ l a b r, ([13,21,22,24,26,28,31,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_220247e08647 : ¬ Clean ([5,11] : List Int) ∧ jumps ([5,11] : List Int) = true ∧ ∃ l a b r, ([5,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ac3509629865 : ¬ Clean ([5,7,8,9] : List Int) ∧ jumps ([5,7,8,9] : List Int) = true ∧ ∃ l a b r, ([5,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c34e3192a84b : ¬ Clean ([9,18] : List Int) ∧ jumps ([9,18] : List Int) = true ∧ ∃ l a b r, ([9,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e8ef4919b8f2 : ¬ Clean ([7,18,24] : List Int) ∧ jumps ([7,18,24] : List Int) = true ∧ ∃ l a b r, ([7,18,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_85d851ea58bc : ¬ Clean ([12,14] : List Int) ∧ jumps ([12,14] : List Int) = true ∧ ∃ l a b r, ([12,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1802a1738232 : ¬ Clean ([16,17,19,22] : List Int) ∧ jumps ([16,17,19,22] : List Int) = true ∧ ∃ l a b r, ([16,17,19,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_89bd115c7eb8 : ¬ Clean ([6,8,9,10,11,12,13,14,15,16,17,18] : List Int) ∧ jumps ([6,8,9,10,11,12,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([6,8,9,10,11,12,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3d0b44157b55 : ¬ Clean ([4,9,10,11] : List Int) ∧ jumps ([4,9,10,11] : List Int) = true ∧ ∃ l a b r, ([4,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_42e433f3382e : ¬ Clean ([7,8,20] : List Int) ∧ jumps ([7,8,20] : List Int) = true ∧ ∃ l a b r, ([7,8,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_35b81f1facfc : ¬ Clean ([9,15,18,21,33,37] : List Int) ∧ jumps ([9,15,18,21,33,37] : List Int) = true ∧ ∃ l a b r, ([9,15,18,21,33,37] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d56beca4f15f : ¬ Clean ([9,12] : List Int) ∧ jumps ([9,12] : List Int) = true ∧ ∃ l a b r, ([9,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0d97711f9563 : ¬ Clean ([4,5,7] : List Int) ∧ jumps ([4,5,7] : List Int) = true ∧ ∃ l a b r, ([4,5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1c3033f4c41f : ¬ Clean ([1,84,94] : List Int) ∧ jumps ([1,84,94] : List Int) = true ∧ ∃ l a b r, ([1,84,94] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bfcc55c47c78 : ¬ Clean ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3d2c851cdf93 : ¬ Clean ([24,25,27] : List Int) ∧ jumps ([24,25,27] : List Int) = true ∧ ∃ l a b r, ([24,25,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1d8715fad251 : ¬ Clean ([6,8,13,25] : List Int) ∧ jumps ([6,8,13,25] : List Int) = true ∧ ∃ l a b r, ([6,8,13,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6ee40a93246b : ¬ Clean ([24,26,28] : List Int) ∧ jumps ([24,26,28] : List Int) = true ∧ ∃ l a b r, ([24,26,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f167f37760e3 : ¬ Clean ([1,9,12,32] : List Int) ∧ jumps ([1,9,12,32] : List Int) = true ∧ ∃ l a b r, ([1,9,12,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f9bd2f331b86 : ¬ Clean ([8,16,24,25,31,32,37] : List Int) ∧ jumps ([8,16,24,25,31,32,37] : List Int) = true ∧ ∃ l a b r, ([8,16,24,25,31,32,37] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_134d369dd3d0 : ¬ Clean ([7,11] : List Int) ∧ jumps ([7,11] : List Int) = true ∧ ∃ l a b r, ([7,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dfc51db7fe7b : ¬ Clean ([1,2,6,10] : List Int) ∧ jumps ([1,2,6,10] : List Int) = true ∧ ∃ l a b r, ([1,2,6,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_006020300425 : ¬ Clean ([11,12,15,17,18,24,25,26] : List Int) ∧ jumps ([11,12,15,17,18,24,25,26] : List Int) = true ∧ ∃ l a b r, ([11,12,15,17,18,24,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f3652e57f802 : ¬ Clean ([10,11,12,14] : List Int) ∧ jumps ([10,11,12,14] : List Int) = true ∧ ∃ l a b r, ([10,11,12,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ed61c90edc92 : ¬ Clean ([7,8,13] : List Int) ∧ jumps ([7,8,13] : List Int) = true ∧ ∃ l a b r, ([7,8,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ed6c29902616 : ¬ Clean ([1,2,3,4,6,7,8,10,11,12,15,16,17,19,20,21,23,27,97] : List Int) ∧ jumps ([1,2,3,4,6,7,8,10,11,12,15,16,17,19,20,21,23,27,97] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,10,11,12,15,16,17,19,20,21,23,27,97] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8a8de2e3885d : ¬ Clean ([3,10,19,27,28] : List Int) ∧ jumps ([3,10,19,27,28] : List Int) = true ∧ ∃ l a b r, ([3,10,19,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c93b9b5ce22a : ¬ Clean ([3,6,18,24] : List Int) ∧ jumps ([3,6,18,24] : List Int) = true ∧ ∃ l a b r, ([3,6,18,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6bf95fb0189c : ¬ Clean ([3,7,13,14] : List Int) ∧ jumps ([3,7,13,14] : List Int) = true ∧ ∃ l a b r, ([3,7,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9bef0f178c20 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33,34,35] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33,34,35] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33,34,35] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a5bec0e73146 : ¬ Clean ([2,4,8,9,10] : List Int) ∧ jumps ([2,4,8,9,10] : List Int) = true ∧ ∃ l a b r, ([2,4,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8b0d4e281aad : ¬ Clean ([2,3,7] : List Int) ∧ jumps ([2,3,7] : List Int) = true ∧ ∃ l a b r, ([2,3,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_43766e7a87eb : ¬ Clean ([7,10,19] : List Int) ∧ jumps ([7,10,19] : List Int) = true ∧ ∃ l a b r, ([7,10,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_02f57008377f : ¬ Clean ([1,90] : List Int) ∧ jumps ([1,90] : List Int) = true ∧ ∃ l a b r, ([1,90] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7ed8ab96439e : ¬ Clean ([8,9,10,11,18] : List Int) ∧ jumps ([8,9,10,11,18] : List Int) = true ∧ ∃ l a b r, ([8,9,10,11,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_68e7e3844d90 : ¬ Clean ([3,5,7] : List Int) ∧ jumps ([3,5,7] : List Int) = true ∧ ∃ l a b r, ([3,5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6a52e09d312d : ¬ Clean ([2,5,6] : List Int) ∧ jumps ([2,5,6] : List Int) = true ∧ ∃ l a b r, ([2,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e5ffb1713a2e : ¬ Clean ([1,2,3,4,6,7,8,10,11,12,15,16,17,19,20,21,23,27] : List Int) ∧ jumps ([1,2,3,4,6,7,8,10,11,12,15,16,17,19,20,21,23,27] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,10,11,12,15,16,17,19,20,21,23,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3e33287b7017 : ¬ Clean ([3,4,6,7] : List Int) ∧ jumps ([3,4,6,7] : List Int) = true ∧ ∃ l a b r, ([3,4,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_7fb63f0711bc : ¬ Clean ([1,5,5,7,13] : List Int) ∧ doubled ([1,5,5,7,13] : List Int) = true ∧ ∃ l r, ([1,5,5,7,13] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_79df5421e2b6 : ¬ Clean ([2,7,10] : List Int) ∧ jumps ([2,7,10] : List Int) = true ∧ ∃ l a b r, ([2,7,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e15c0d16da36 : ¬ Clean ([7,9,10,11] : List Int) ∧ jumps ([7,9,10,11] : List Int) = true ∧ ∃ l a b r, ([7,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8e4e92838a82 : ¬ Clean ([5,12] : List Int) ∧ jumps ([5,12] : List Int) = true ∧ ∃ l a b r, ([5,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1cf7c47016a2 : ¬ Clean ([4,11] : List Int) ∧ jumps ([4,11] : List Int) = true ∧ ∃ l a b r, ([4,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1f7a5fa2b8a7 : ¬ Clean ([9,23] : List Int) ∧ jumps ([9,23] : List Int) = true ∧ ∃ l a b r, ([9,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3d88b5ed6932 : ¬ Clean ([2,3,10,14] : List Int) ∧ jumps ([2,3,10,14] : List Int) = true ∧ ∃ l a b r, ([2,3,10,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e8ccccdfc948 : ¬ Clean ([11,19,20] : List Int) ∧ jumps ([11,19,20] : List Int) = true ∧ ∃ l a b r, ([11,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3af9f8a35114 : ¬ Clean ([4,7,10] : List Int) ∧ jumps ([4,7,10] : List Int) = true ∧ ∃ l a b r, ([4,7,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3d0b5ccc01e5 : ¬ Clean ([8,16,23] : List Int) ∧ jumps ([8,16,23] : List Int) = true ∧ ∃ l a b r, ([8,16,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cc7f4616b9eb : ¬ Clean ([1,2,3,7] : List Int) ∧ jumps ([1,2,3,7] : List Int) = true ∧ ∃ l a b r, ([1,2,3,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f25334819f88 : ¬ Clean ([10,35] : List Int) ∧ jumps ([10,35] : List Int) = true ∧ ∃ l a b r, ([10,35] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0a169ab7c630 : ¬ Clean ([3,6,7] : List Int) ∧ jumps ([3,6,7] : List Int) = true ∧ ∃ l a b r, ([3,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_43f775847220 : ¬ Clean ([8,15,17] : List Int) ∧ jumps ([8,15,17] : List Int) = true ∧ ∃ l a b r, ([8,15,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8e34fe16dde6 : ¬ Clean ([3,5,26] : List Int) ∧ jumps ([3,5,26] : List Int) = true ∧ ∃ l a b r, ([3,5,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_09a9e782b6b4 : ¬ Clean ([2,11] : List Int) ∧ jumps ([2,11] : List Int) = true ∧ ∃ l a b r, ([2,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8f9cd0839d10 : ¬ Clean ([1,7,8] : List Int) ∧ jumps ([1,7,8] : List Int) = true ∧ ∃ l a b r, ([1,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cf27fafacd68 : ¬ Clean ([4,5,8] : List Int) ∧ jumps ([4,5,8] : List Int) = true ∧ ∃ l a b r, ([4,5,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_293303d62f02 : ¬ Clean ([2,4,5,6,17] : List Int) ∧ jumps ([2,4,5,6,17] : List Int) = true ∧ ∃ l a b r, ([2,4,5,6,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e36e3b2b0a80 : ¬ Clean ([7,9,11] : List Int) ∧ jumps ([7,9,11] : List Int) = true ∧ ∃ l a b r, ([7,9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_95dcd7289663 : ¬ Clean ([3,4,12] : List Int) ∧ jumps ([3,4,12] : List Int) = true ∧ ∃ l a b r, ([3,4,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4271936a1c7d : ¬ Clean ([6,8,9] : List Int) ∧ jumps ([6,8,9] : List Int) = true ∧ ∃ l a b r, ([6,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_21d533574801 : ¬ Clean ([7,9,10] : List Int) ∧ jumps ([7,9,10] : List Int) = true ∧ ∃ l a b r, ([7,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2bf255fa3f0f : ¬ Clean ([3,5,10,11] : List Int) ∧ jumps ([3,5,10,11] : List Int) = true ∧ ∃ l a b r, ([3,5,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5cce0db20734 : ¬ Clean ([5,8] : List Int) ∧ jumps ([5,8] : List Int) = true ∧ ∃ l a b r, ([5,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a01f960124dd : ¬ Clean ([3,6,7,8] : List Int) ∧ jumps ([3,6,7,8] : List Int) = true ∧ ∃ l a b r, ([3,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_671d1913d836 : ¬ Clean ([4,8,9,10] : List Int) ∧ jumps ([4,8,9,10] : List Int) = true ∧ ∃ l a b r, ([4,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ba3608b3fadc : ¬ Clean ([1,7,10] : List Int) ∧ jumps ([1,7,10] : List Int) = true ∧ ∃ l a b r, ([1,7,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f1af194dc4d8 : ¬ Clean ([1,8] : List Int) ∧ jumps ([1,8] : List Int) = true ∧ ∃ l a b r, ([1,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_00ed4dcacea0 : ¬ Clean ([1,6,7] : List Int) ∧ jumps ([1,6,7] : List Int) = true ∧ ∃ l a b r, ([1,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5e95fa9e522f : ¬ Clean ([4,5,7,8,9] : List Int) ∧ jumps ([4,5,7,8,9] : List Int) = true ∧ ∃ l a b r, ([4,5,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a923303ada0c : ¬ Clean ([5,19,20,21,22] : List Int) ∧ jumps ([5,19,20,21,22] : List Int) = true ∧ ∃ l a b r, ([5,19,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_37c54bbed48e : ¬ Clean ([5,10] : List Int) ∧ jumps ([5,10] : List Int) = true ∧ ∃ l a b r, ([5,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_980d1c5d0829 : ¬ Clean ([1,2,9] : List Int) ∧ jumps ([1,2,9] : List Int) = true ∧ ∃ l a b r, ([1,2,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2672dcafb023 : ¬ Clean ([1,5,6] : List Int) ∧ jumps ([1,5,6] : List Int) = true ∧ ∃ l a b r, ([1,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_e55a440b85b0 : ¬ Clean ([1,2,2,3,4,5] : List Int) ∧ doubled ([1,2,2,3,4,5] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_1539bd3244a7 : ¬ Clean ([1,3,3] : List Int) ∧ doubled ([1,3,3] : List Int) = true ∧ ∃ l r, ([1,3,3] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_c968b9ee9b3f : ¬ Clean ([1,5,6,7] : List Int) ∧ jumps ([1,5,6,7] : List Int) = true ∧ ∃ l a b r, ([1,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0fb81ac28eca : ¬ Clean ([2,4,8,13,14,15,16] : List Int) ∧ jumps ([2,4,8,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([2,4,8,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d1cc22f78266 : ¬ Clean ([9,12,13] : List Int) ∧ jumps ([9,12,13] : List Int) = true ∧ ∃ l a b r, ([9,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2f7f8b6c9b8b : ¬ Clean ([8,25] : List Int) ∧ jumps ([8,25] : List Int) = true ∧ ∃ l a b r, ([8,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ac412d2de819 : ¬ Clean ([15,17] : List Int) ∧ jumps ([15,17] : List Int) = true ∧ ∃ l a b r, ([15,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d8af2cb080ac : ¬ Clean ([3,4,6,7,8,10,11,12,15,16,19,20,21,23] : List Int) ∧ jumps ([3,4,6,7,8,10,11,12,15,16,19,20,21,23] : List Int) = true ∧ ∃ l a b r, ([3,4,6,7,8,10,11,12,15,16,19,20,21,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1688027daf97 : ¬ Clean ([3,5,9,10] : List Int) ∧ jumps ([3,5,9,10] : List Int) = true ∧ ∃ l a b r, ([3,5,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_15b00ba0f150 : ¬ Clean ([6,22,23,24] : List Int) ∧ jumps ([6,22,23,24] : List Int) = true ∧ ∃ l a b r, ([6,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b3f8cb849433 : ¬ Clean ([1,7,9] : List Int) ∧ jumps ([1,7,9] : List Int) = true ∧ ∃ l a b r, ([1,7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_06479cd64d0b : ¬ Clean ([1,2,3,4,5,7,8] : List Int) ∧ jumps ([1,2,3,4,5,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_24fc3151d44c : ¬ Clean ([17,20,21,23] : List Int) ∧ jumps ([17,20,21,23] : List Int) = true ∧ ∃ l a b r, ([17,20,21,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_46299b78170d : ¬ Clean ([1,2,10,11,12] : List Int) ∧ jumps ([1,2,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_248789f4f39f : ¬ Clean ([3,7,9] : List Int) ∧ jumps ([3,7,9] : List Int) = true ∧ ∃ l a b r, ([3,7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_62663dab613b : ¬ Clean ([4,7,12] : List Int) ∧ jumps ([4,7,12] : List Int) = true ∧ ∃ l a b r, ([4,7,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_74a773611751 : ¬ Clean ([5,8,9] : List Int) ∧ jumps ([5,8,9] : List Int) = true ∧ ∃ l a b r, ([5,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_333862080c72 : ¬ Clean ([1,3,20,31,49] : List Int) ∧ jumps ([1,3,20,31,49] : List Int) = true ∧ ∃ l a b r, ([1,3,20,31,49] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9e5a376346bf : ¬ Clean ([1,2,4,5,9] : List Int) ∧ jumps ([1,2,4,5,9] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e0a0e6bb5060 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19,20,21] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6b54e2ad0c88 : ¬ Clean ([3,8] : List Int) ∧ jumps ([3,8] : List Int) = true ∧ ∃ l a b r, ([3,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_948e5be99acc : ¬ Clean ([3,9] : List Int) ∧ jumps ([3,9] : List Int) = true ∧ ∃ l a b r, ([3,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_0ff866cdc999 : ¬ Clean ([1,2,3,3,5,6,7,8,9] : List Int) ∧ doubled ([1,2,3,3,5,6,7,8,9] : List Int) = true ∧ ∃ l r, ([1,2,3,3,5,6,7,8,9] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_dd21635a67fe : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,39,40] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,39,40] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,39,40] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_77e371ece4df : ¬ Clean ([12,15,25,26,27,28] : List Int) ∧ jumps ([12,15,25,26,27,28] : List Int) = true ∧ ∃ l a b r, ([12,15,25,26,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_168fd319f674 : ¬ Clean ([3,6,7,8,9,10] : List Int) ∧ jumps ([3,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([3,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b4b8aa5f0268 : ¬ Clean ([1,3,6,7,8] : List Int) ∧ jumps ([1,3,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,3,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1eab19c69b1d : ¬ Clean ([1,7] : List Int) ∧ jumps ([1,7] : List Int) = true ∧ ∃ l a b r, ([1,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9207e433d3fd : ¬ Clean ([1,3,4,7] : List Int) ∧ jumps ([1,3,4,7] : List Int) = true ∧ ∃ l a b r, ([1,3,4,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b39bf0ebca2b : ¬ Clean ([1,91] : List Int) ∧ jumps ([1,91] : List Int) = true ∧ ∃ l a b r, ([1,91] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a5134b66ab24 : ¬ Clean ([1,71] : List Int) ∧ jumps ([1,71] : List Int) = true ∧ ∃ l a b r, ([1,71] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c7155816d938 : ¬ Clean ([1,2,3,8] : List Int) ∧ jumps ([1,2,3,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_3e477134691c : ¬ Clean ([1,2,9,9] : List Int) ∧ doubled ([1,2,9,9] : List Int) = true ∧ ∃ l r, ([1,2,9,9] : List Int) = l ++ (9 : Int) :: (9 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_aa4aabeb29fa : ¬ Clean ([1,2,3,4,4,4] : List Int) ∧ doubled ([1,2,3,4,4,4] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,4] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_d097284f1ebf : ¬ Clean ([1,2,2,3,4,4,5,5,6,7,8,9] : List Int) ∧ doubled ([1,2,2,3,4,4,5,5,6,7,8,9] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,4,5,5,6,7,8,9] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_fc32ae064f1e : ¬ Clean ([1,2,5,6] : List Int) ∧ jumps ([1,2,5,6] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_229688a0c591 : ¬ Clean ([1,2,3,3] : List Int) ∧ doubled ([1,2,3,3] : List Int) = true ∧ ∃ l r, ([1,2,3,3] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_bb41ce3702d1 : ¬ Clean ([13,13] : List Int) ∧ doubled ([13,13] : List Int) = true ∧ ∃ l r, ([13,13] : List Int) = l ++ (13 : Int) :: (13 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_04f7a13d95dd : ¬ Clean ([1,2,2,3,4] : List Int) ∧ doubled ([1,2,2,3,4] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_b7060f0fc5ec : ¬ Clean ([6,7,12,18,19,20,21,22,23,24,25,26,27,28] : List Int) ∧ jumps ([6,7,12,18,19,20,21,22,23,24,25,26,27,28] : List Int) = true ∧ ∃ l a b r, ([6,7,12,18,19,20,21,22,23,24,25,26,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4ac6ba1ed645 : ¬ Clean ([10,12] : List Int) ∧ jumps ([10,12] : List Int) = true ∧ ∃ l a b r, ([10,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_6f0b2109cd81 : ¬ Clean ([1,2,8,8] : List Int) ∧ doubled ([1,2,8,8] : List Int) = true ∧ ∃ l r, ([1,2,8,8] : List Int) = l ++ (8 : Int) :: (8 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_628e3229709d : ¬ Clean ([1,2,4,5,6,8,9,10] : List Int) ∧ jumps ([1,2,4,5,6,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4decf4b0ff49 : ¬ Clean ([13,15] : List Int) ∧ jumps ([13,15] : List Int) = true ∧ ∃ l a b r, ([13,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9877e6b09561 : ¬ Clean ([9,14] : List Int) ∧ jumps ([9,14] : List Int) = true ∧ ∃ l a b r, ([9,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cbad1aee9167 : ¬ Clean ([1,4,6,7,8] : List Int) ∧ jumps ([1,4,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,4,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5759278f1ee5 : ¬ Clean ([3,4,6,8] : List Int) ∧ jumps ([3,4,6,8] : List Int) = true ∧ ∃ l a b r, ([3,4,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_6e4b450369f2 : ¬ Clean ([1,2,3,4,4,8,9,10] : List Int) ∧ doubled ([1,2,3,4,4,8,9,10] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,8,9,10] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_34d18203d28a : ¬ Clean ([15,19] : List Int) ∧ jumps ([15,19] : List Int) = true ∧ ∃ l a b r, ([15,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3bfa7e60fa0b : ¬ Clean ([8,9,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) ∧ jumps ([8,9,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) = true ∧ ∃ l a b r, ([8,9,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_07fe63fc1b35 : ¬ Clean ([1,2,4,4] : List Int) ∧ doubled ([1,2,4,4] : List Int) = true ∧ ∃ l r, ([1,2,4,4] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_c8cd4d726537 : ¬ Clean ([1,2,5,5] : List Int) ∧ doubled ([1,2,5,5] : List Int) = true ∧ ∃ l r, ([1,2,5,5] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_bd5cb1c41728 : ¬ Clean ([1,2,2,3,4,5,6] : List Int) ∧ doubled ([1,2,2,3,4,5,6] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_85c9502c86e9 : ¬ Clean ([3,9,10] : List Int) ∧ jumps ([3,9,10] : List Int) = true ∧ ∃ l a b r, ([3,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c0df93688591 : ¬ Clean ([2,3,4,5,7] : List Int) ∧ jumps ([2,3,4,5,7] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a410d76c799c : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e2a977e6b440 : ¬ Clean ([24,29,30] : List Int) ∧ jumps ([24,29,30] : List Int) = true ∧ ∃ l a b r, ([24,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_cf8e0b7db7c5 : ¬ Clean ([1,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4] : List Int) ∧ doubled ([1,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4] : List Int) = true ∧ ∃ l r, ([1,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_28f72ea92531 : ¬ Clean ([1,2,6] : List Int) ∧ jumps ([1,2,6] : List Int) = true ∧ ∃ l a b r, ([1,2,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_354007da07b6 : ¬ Clean ([1,3,4,5,6,7,8,9,10,11,12,13] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fb8b8f167c12 : ¬ Clean ([11,18,20] : List Int) ∧ jumps ([11,18,20] : List Int) = true ∧ ∃ l a b r, ([11,18,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cbce159b0324 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,23,24,25,26,28,29,30,31,32,33,34,35] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,23,24,25,26,28,29,30,31,32,33,34,35] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,23,24,25,26,28,29,30,31,32,33,34,35] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_85519257338c : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,21,22,23,24,25,26,27,29,30,31,32,33,35,36,42,43,44,45,47,48,49,50,51,52,53,55,56,57,59,60,61,62,63] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,21,22,23,24,25,26,27,29,30,31,32,33,35,36,42,43,44,45,47,48,49,50,51,52,53,55,56,57,59,60,61,62,63] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,21,22,23,24,25,26,27,29,30,31,32,33,35,36,42,43,44,45,47,48,49,50,51,52,53,55,56,57,59,60,61,62,63] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0aeff286f091 : ¬ Clean ([6,9] : List Int) ∧ jumps ([6,9] : List Int) = true ∧ ∃ l a b r, ([6,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1601228d5829 : ¬ Clean ([4,6,9,10,11] : List Int) ∧ jumps ([4,6,9,10,11] : List Int) = true ∧ ∃ l a b r, ([4,6,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_b542a7d8d040 : ¬ Clean ([1,2,2,2] : List Int) ∧ doubled ([1,2,2,2] : List Int) = true ∧ ∃ l r, ([1,2,2,2] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_923caac27476 : ¬ Clean ([1,4,5,6] : List Int) ∧ jumps ([1,4,5,6] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2f1f2ee9cd48 : ¬ Clean ([1,4,5,6,7] : List Int) ∧ jumps ([1,4,5,6,7] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4bab6dfe15de : ¬ Clean ([8,13,15,16] : List Int) ∧ jumps ([8,13,15,16] : List Int) = true ∧ ∃ l a b r, ([8,13,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dc27cdacfffd : ¬ Clean ([11,14,15] : List Int) ∧ jumps ([11,14,15] : List Int) = true ∧ ∃ l a b r, ([11,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5483128b3747 : ¬ Clean ([3,15] : List Int) ∧ jumps ([3,15] : List Int) = true ∧ ∃ l a b r, ([3,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1aa54a7abd22 : ¬ Clean ([8,14] : List Int) ∧ jumps ([8,14] : List Int) = true ∧ ∃ l a b r, ([8,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cf8696747f70 : ¬ Clean ([1,2,3,4,5,6,7,9,10] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8def79306e71 : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12,13,14] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8e2d3fabace1 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b99ac1ddfc60 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,14,15] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ac6c3e152bf0 : ¬ Clean ([6,19,20,21] : List Int) ∧ jumps ([6,19,20,21] : List Int) = true ∧ ∃ l a b r, ([6,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1c34e7fe558c : ¬ Clean ([2,9,10,11,12,13,14,15,16] : List Int) ∧ jumps ([2,9,10,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([2,9,10,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2b68d7d1b42d : ¬ Clean ([1,5,6,7,8,9,10] : List Int) ∧ jumps ([1,5,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,5,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_170b7dbb3b5b : ¬ Clean ([2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23] : List Int) ∧ jumps ([2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_96ea0e1bdfcb : ¬ Clean ([1,2,3,4,6,7,8,9,10] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_262e8db2315c : ¬ Clean ([1,2,2,3] : List Int) ∧ doubled ([1,2,2,3] : List Int) = true ∧ ∃ l r, ([1,2,2,3] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_5e0888f9a915 : ¬ Clean ([2,9,21,22] : List Int) ∧ jumps ([2,9,21,22] : List Int) = true ∧ ∃ l a b r, ([2,9,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f56926aca0ec : ¬ Clean ([2,5,14] : List Int) ∧ jumps ([2,5,14] : List Int) = true ∧ ∃ l a b r, ([2,5,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_0786f9f85fde : ¬ Clean ([8,8] : List Int) ∧ doubled ([8,8] : List Int) = true ∧ ∃ l r, ([8,8] : List Int) = l ++ (8 : Int) :: (8 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_4bac3abb73de : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_46f62471a1cc : ¬ Clean ([17,23,24,25] : List Int) ∧ jumps ([17,23,24,25] : List Int) = true ∧ ∃ l a b r, ([17,23,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_71459ff9cf2c : ¬ Clean ([1,5,8] : List Int) ∧ jumps ([1,5,8] : List Int) = true ∧ ∃ l a b r, ([1,5,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9fcc26e2114d : ¬ Clean ([3,6,8,9] : List Int) ∧ jumps ([3,6,8,9] : List Int) = true ∧ ∃ l a b r, ([3,6,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c3b5c1d71900 : ¬ Clean ([2,11,12,13] : List Int) ∧ jumps ([2,11,12,13] : List Int) = true ∧ ∃ l a b r, ([2,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2236375baf7a : ¬ Clean ([1,6,8,9,10,11] : List Int) ∧ jumps ([1,6,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,6,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_061aba38e597 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ff4a78f8b1e6 : ¬ Clean ([3,11,12,13] : List Int) ∧ jumps ([3,11,12,13] : List Int) = true ∧ ∃ l a b r, ([3,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fb952fcc7f95 : ¬ Clean ([1,2,3,4,6,7,8,9] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_413c32837250 : ¬ Clean ([2,12] : List Int) ∧ jumps ([2,12] : List Int) = true ∧ ∃ l a b r, ([2,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_c94c8449d7a9 : ¬ Clean ([2,3,3,5] : List Int) ∧ doubled ([2,3,3,5] : List Int) = true ∧ ∃ l r, ([2,3,3,5] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_8ed17b9bb867 : ¬ Clean ([2,5,8,11,12,13,14] : List Int) ∧ jumps ([2,5,8,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([2,5,8,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_da5c8b55c6b1 : ¬ Clean ([10,13,27] : List Int) ∧ jumps ([10,13,27] : List Int) = true ∧ ∃ l a b r, ([10,13,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_752e5caeeee9 : ¬ Clean ([2,8,9,10] : List Int) ∧ jumps ([2,8,9,10] : List Int) = true ∧ ∃ l a b r, ([2,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_896bf12a20d7 : ¬ Clean ([5,9,15,68,75] : List Int) ∧ jumps ([5,9,15,68,75] : List Int) = true ∧ ∃ l a b r, ([5,9,15,68,75] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_86ab951be5ac : ¬ Clean ([4,10] : List Int) ∧ jumps ([4,10] : List Int) = true ∧ ∃ l a b r, ([4,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b8e9bf752fc5 : ¬ Clean ([2,4,5,11,12,13,14] : List Int) ∧ jumps ([2,4,5,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([2,4,5,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9b9cf4fd8d16 : ¬ Clean ([2,3,6,7,8,9,10] : List Int) ∧ jumps ([2,3,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([2,3,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b28bb819a083 : ¬ Clean ([1,3,4,7,9,10,11,12] : List Int) ∧ jumps ([1,3,4,7,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,3,4,7,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e68203952bb7 : ¬ Clean ([1,9,10,11] : List Int) ∧ jumps ([1,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_481e7b08a147 : ¬ Clean ([10,12,13,15,16] : List Int) ∧ jumps ([10,12,13,15,16] : List Int) = true ∧ ∃ l a b r, ([10,12,13,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e2159f1c38df : ¬ Clean ([2,7,13,17,18,20,21] : List Int) ∧ jumps ([2,7,13,17,18,20,21] : List Int) = true ∧ ∃ l a b r, ([2,7,13,17,18,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_16c4b651d298 : ¬ Clean ([3,5,8,10,12,13,14,15,16] : List Int) ∧ jumps ([3,5,8,10,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([3,5,8,10,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_76c2ce1906ee : ¬ Clean ([6,26] : List Int) ∧ jumps ([6,26] : List Int) = true ∧ ∃ l a b r, ([6,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_47440a12d79c : ¬ Clean ([1,2,3,5,9,10,11,12,13,14] : List Int) ∧ jumps ([1,2,3,5,9,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,9,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6a1caa78f11f : ¬ Clean ([7,23] : List Int) ∧ jumps ([7,23] : List Int) = true ∧ ∃ l a b r, ([7,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_01b5fe416f89 : ¬ Clean ([3,7,8] : List Int) ∧ jumps ([3,7,8] : List Int) = true ∧ ∃ l a b r, ([3,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e2f7a40d7cbf : ¬ Clean ([3,4,5,9,16] : List Int) ∧ jumps ([3,4,5,9,16] : List Int) = true ∧ ∃ l a b r, ([3,4,5,9,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f636c599a572 : ¬ Clean ([2,4,5,6] : List Int) ∧ jumps ([2,4,5,6] : List Int) = true ∧ ∃ l a b r, ([2,4,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1b80917f5314 : ¬ Clean ([1,2,7] : List Int) ∧ jumps ([1,2,7] : List Int) = true ∧ ∃ l a b r, ([1,2,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d20352bd2883 : ¬ Clean ([3,4,8,9,10] : List Int) ∧ jumps ([3,4,8,9,10] : List Int) = true ∧ ∃ l a b r, ([3,4,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d3bc0d7a947e : ¬ Clean ([2,3,4,6] : List Int) ∧ jumps ([2,3,4,6] : List Int) = true ∧ ∃ l a b r, ([2,3,4,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_02a0475ca057 : ¬ Clean ([11,13,15,16,17,18] : List Int) ∧ jumps ([11,13,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([11,13,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bf099d00caea : ¬ Clean ([9,11] : List Int) ∧ jumps ([9,11] : List Int) = true ∧ ∃ l a b r, ([9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e9a17c90d4c8 : ¬ Clean ([3,4,27,30] : List Int) ∧ jumps ([3,4,27,30] : List Int) = true ∧ ∃ l a b r, ([3,4,27,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4040cf602173 : ¬ Clean ([13,14,22] : List Int) ∧ jumps ([13,14,22] : List Int) = true ∧ ∃ l a b r, ([13,14,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fa7d4348fcf9 : ¬ Clean ([1,3,5] : List Int) ∧ jumps ([1,3,5] : List Int) = true ∧ ∃ l a b r, ([1,3,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_78d2c9b8fa69 : ¬ Clean ([5,10,12] : List Int) ∧ jumps ([5,10,12] : List Int) = true ∧ ∃ l a b r, ([5,10,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4e213b07d2ea : ¬ Clean ([9,10,12] : List Int) ∧ jumps ([9,10,12] : List Int) = true ∧ ∃ l a b r, ([9,10,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_ebfbec04178c : ¬ Clean ([1,3,4,4] : List Int) ∧ doubled ([1,3,4,4] : List Int) = true ∧ ∃ l r, ([1,3,4,4] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_653c1059dd8d : ¬ Clean ([1,2,7,8] : List Int) ∧ jumps ([1,2,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_55d88bff08ae : ¬ Clean ([3,13] : List Int) ∧ jumps ([3,13] : List Int) = true ∧ ∃ l a b r, ([3,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_014f7824c69c : ¬ Clean ([2,3,9,10,13] : List Int) ∧ jumps ([2,3,9,10,13] : List Int) = true ∧ ∃ l a b r, ([2,3,9,10,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9d024203aeb3 : ¬ Clean ([6,8,9,10] : List Int) ∧ jumps ([6,8,9,10] : List Int) = true ∧ ∃ l a b r, ([6,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fe1124b5ee0f : ¬ Clean ([2,4,6] : List Int) ∧ jumps ([2,4,6] : List Int) = true ∧ ∃ l a b r, ([2,4,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cb7ca4c14459 : ¬ Clean ([4,7,8,9] : List Int) ∧ jumps ([4,7,8,9] : List Int) = true ∧ ∃ l a b r, ([4,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3d9dc6602506 : ¬ Clean ([2,5,7,8] : List Int) ∧ jumps ([2,5,7,8] : List Int) = true ∧ ∃ l a b r, ([2,5,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_72dd11f09cdb : ¬ Clean ([4,6,7,11] : List Int) ∧ jumps ([4,6,7,11] : List Int) = true ∧ ∃ l a b r, ([4,6,7,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1c82ea162c56 : ¬ Clean ([2,5,6,8] : List Int) ∧ jumps ([2,5,6,8] : List Int) = true ∧ ∃ l a b r, ([2,5,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ac940b53e409 : ¬ Clean ([9,21] : List Int) ∧ jumps ([9,21] : List Int) = true ∧ ∃ l a b r, ([9,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9925b50c2140 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d8c913332a6d : ¬ Clean ([72,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91] : List Int) ∧ jumps ([72,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91] : List Int) = true ∧ ∃ l a b r, ([72,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9020b15f1e81 : ¬ Clean ([10,12,13,15] : List Int) ∧ jumps ([10,12,13,15] : List Int) = true ∧ ∃ l a b r, ([10,12,13,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0bad5c2b4bd2 : ¬ Clean ([3,12,14,16,20,21,22] : List Int) ∧ jumps ([3,12,14,16,20,21,22] : List Int) = true ∧ ∃ l a b r, ([3,12,14,16,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c505d66ee828 : ¬ Clean ([5,9,10] : List Int) ∧ jumps ([5,9,10] : List Int) = true ∧ ∃ l a b r, ([5,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1d633b12467a : ¬ Clean ([1,6,7,9,11] : List Int) ∧ jumps ([1,6,7,9,11] : List Int) = true ∧ ∃ l a b r, ([1,6,7,9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d57ca07f2a38 : ¬ Clean ([8,10] : List Int) ∧ jumps ([8,10] : List Int) = true ∧ ∃ l a b r, ([8,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5c37e2d8cbde : ¬ Clean ([6,8,9,16,22] : List Int) ∧ jumps ([6,8,9,16,22] : List Int) = true ∧ ∃ l a b r, ([6,8,9,16,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bcbfed252071 : ¬ Clean ([8,15,16,17,18,19] : List Int) ∧ jumps ([8,15,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([8,15,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_45b4e20027dd : ¬ Clean ([1,3,4,9,10] : List Int) ∧ jumps ([1,3,4,9,10] : List Int) = true ∧ ∃ l a b r, ([1,3,4,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_152d304cf32b : ¬ Clean ([5,8,9,10,11] : List Int) ∧ jumps ([5,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([5,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c66417fc052f : ¬ Clean ([1,2,6,12] : List Int) ∧ jumps ([1,2,6,12] : List Int) = true ∧ ∃ l a b r, ([1,2,6,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_e6d51b8a4ada : ¬ Clean ([3,3,7,8,9] : List Int) ∧ doubled ([3,3,7,8,9] : List Int) = true ∧ ∃ l r, ([3,3,7,8,9] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_7bbdfd700286 : ¬ Clean ([1,5,6,7,8] : List Int) ∧ jumps ([1,5,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,5,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6fc0df3a81ef : ¬ Clean ([5,7,8] : List Int) ∧ jumps ([5,7,8] : List Int) = true ∧ ∃ l a b r, ([5,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_aae58dacbc0e : ¬ Clean ([3,8,11] : List Int) ∧ jumps ([3,8,11] : List Int) = true ∧ ∃ l a b r, ([3,8,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a9895d635946 : ¬ Clean ([4,5,6,12] : List Int) ∧ jumps ([4,5,6,12] : List Int) = true ∧ ∃ l a b r, ([4,5,6,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9a7725d93528 : ¬ Clean ([6,12] : List Int) ∧ jumps ([6,12] : List Int) = true ∧ ∃ l a b r, ([6,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1ee6b2b34e26 : ¬ Clean ([3,4,5,7] : List Int) ∧ jumps ([3,4,5,7] : List Int) = true ∧ ∃ l a b r, ([3,4,5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_caece2c99672 : ¬ Clean ([2,3,9] : List Int) ∧ jumps ([2,3,9] : List Int) = true ∧ ∃ l a b r, ([2,3,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_43e8d90c5ec8 : ¬ Clean ([2,6,7,8] : List Int) ∧ jumps ([2,6,7,8] : List Int) = true ∧ ∃ l a b r, ([2,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b37803e636f5 : ¬ Clean ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_748904ad4c5c : ¬ Clean ([7,10] : List Int) ∧ jumps ([7,10] : List Int) = true ∧ ∃ l a b r, ([7,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3442dffadbc0 : ¬ Clean ([7,9,10,14] : List Int) ∧ jumps ([7,9,10,14] : List Int) = true ∧ ∃ l a b r, ([7,9,10,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_01e72b093e13 : ¬ Clean ([5,7,8,12] : List Int) ∧ jumps ([5,7,8,12] : List Int) = true ∧ ∃ l a b r, ([5,7,8,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_de5b8864226b : ¬ Clean ([2,5,6,7] : List Int) ∧ jumps ([2,5,6,7] : List Int) = true ∧ ∃ l a b r, ([2,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6ba602f5a7b5 : ¬ Clean ([6,13] : List Int) ∧ jumps ([6,13] : List Int) = true ∧ ∃ l a b r, ([6,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_81248826ccc4 : ¬ Clean ([3,5,6,8,9,10] : List Int) ∧ jumps ([3,5,6,8,9,10] : List Int) = true ∧ ∃ l a b r, ([3,5,6,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b18bb5912717 : ¬ Clean ([3,7,8,9] : List Int) ∧ jumps ([3,7,8,9] : List Int) = true ∧ ∃ l a b r, ([3,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_04fcce1a5e02 : ¬ Clean ([3,5,6,9,10] : List Int) ∧ jumps ([3,5,6,9,10] : List Int) = true ∧ ∃ l a b r, ([3,5,6,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e317b0e96cb5 : ¬ Clean ([1,2,3,8,11] : List Int) ∧ jumps ([1,2,3,8,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,8,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b740b7e853ea : ¬ Clean ([2,5,7,9] : List Int) ∧ jumps ([2,5,7,9] : List Int) = true ∧ ∃ l a b r, ([2,5,7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ead5122c09e6 : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e80c02fb6516 : ¬ Clean ([8,11,13] : List Int) ∧ jumps ([8,11,13] : List Int) = true ∧ ∃ l a b r, ([8,11,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_20194855af84 : ¬ Clean ([5,6,8] : List Int) ∧ jumps ([5,6,8] : List Int) = true ∧ ∃ l a b r, ([5,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_9b4b12bc5cfc : ¬ Clean ([1,2,2,2,2,2,2,2,2,2,3,3,3,3,3,3,3,3,3,4,5,6] : List Int) ∧ doubled ([1,2,2,2,2,2,2,2,2,2,3,3,3,3,3,3,3,3,3,4,5,6] : List Int) = true ∧ ∃ l r, ([1,2,2,2,2,2,2,2,2,2,3,3,3,3,3,3,3,3,3,4,5,6] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_bd15908a86ae : ¬ Clean ([2,2,3,4,5] : List Int) ∧ doubled ([2,2,3,4,5] : List Int) = true ∧ ∃ l r, ([2,2,3,4,5] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_e2c9a60bc251 : ¬ Clean ([6,8,11,12,13,14,15,16,17] : List Int) ∧ jumps ([6,8,11,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([6,8,11,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2d8a334e7da7 : ¬ Clean ([4,5,6,10] : List Int) ∧ jumps ([4,5,6,10] : List Int) = true ∧ ∃ l a b r, ([4,5,6,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_382093aedb5e : ¬ Clean ([1,2,4,7,9,11,13,14,22] : List Int) ∧ jumps ([1,2,4,7,9,11,13,14,22] : List Int) = true ∧ ∃ l a b r, ([1,2,4,7,9,11,13,14,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ff9379ac4fb4 : ¬ Clean ([5,11,12,13,14,15,16,17,18] : List Int) ∧ jumps ([5,11,12,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([5,11,12,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c0b55ac099f3 : ¬ Clean ([1,2,5,13,14,20,25,39,51,54,55,77] : List Int) ∧ jumps ([1,2,5,13,14,20,25,39,51,54,55,77] : List Int) = true ∧ ∃ l a b r, ([1,2,5,13,14,20,25,39,51,54,55,77] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e23991fe8f5c : ¬ Clean ([8,10,12,13,19] : List Int) ∧ jumps ([8,10,12,13,19] : List Int) = true ∧ ∃ l a b r, ([8,10,12,13,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0dd43d1a42eb : ¬ Clean ([9,13] : List Int) ∧ jumps ([9,13] : List Int) = true ∧ ∃ l a b r, ([9,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7309b8852d6c : ¬ Clean ([5,8,9,10] : List Int) ∧ jumps ([5,8,9,10] : List Int) = true ∧ ∃ l a b r, ([5,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_90313b87b3a0 : ¬ Clean ([1,6,8,9,10,11,12] : List Int) ∧ jumps ([1,6,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,6,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d189402fa732 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,28] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,28] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_904bcb386097 : ¬ Clean ([1,8,9,10,11,12,13,14,15] : List Int) ∧ jumps ([1,8,9,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,8,9,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7ff4a12c40ba : ¬ Clean ([1,9,10] : List Int) ∧ jumps ([1,9,10] : List Int) = true ∧ ∃ l a b r, ([1,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ae419c452ac8 : ¬ Clean ([1,2,3,4,17,19] : List Int) ∧ jumps ([1,2,3,4,17,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,17,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8ce190740dba : ¬ Clean ([2,11,13] : List Int) ∧ jumps ([2,11,13] : List Int) = true ∧ ∃ l a b r, ([2,11,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_94abede73dff : ¬ Clean ([1,2,3,5,10,15,20,25,30,35,40,42,43,44,45,50,51,70,71,72,73,74,75,76,77,78,79] : List Int) ∧ jumps ([1,2,3,5,10,15,20,25,30,35,40,42,43,44,45,50,51,70,71,72,73,74,75,76,77,78,79] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,10,15,20,25,30,35,40,42,43,44,45,50,51,70,71,72,73,74,75,76,77,78,79] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4a84fb57cb77 : ¬ Clean ([4,5,6,10,18,20,21,22,23,24] : List Int) ∧ jumps ([4,5,6,10,18,20,21,22,23,24] : List Int) = true ∧ ∃ l a b r, ([4,5,6,10,18,20,21,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_82db94fadb68 : ¬ Clean ([4,18,28,40] : List Int) ∧ jumps ([4,18,28,40] : List Int) = true ∧ ∃ l a b r, ([4,18,28,40] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5573ad9ce5fb : ¬ Clean ([7,8,10,12,13,14,15,16,17,18,19,20,21,22] : List Int) ∧ jumps ([7,8,10,12,13,14,15,16,17,18,19,20,21,22] : List Int) = true ∧ ∃ l a b r, ([7,8,10,12,13,14,15,16,17,18,19,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_625575bf7dd9 : ¬ Clean ([4,5,9] : List Int) ∧ jumps ([4,5,9] : List Int) = true ∧ ∃ l a b r, ([4,5,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_09a48c8cc313 : ¬ Clean ([4,5,10] : List Int) ∧ jumps ([4,5,10] : List Int) = true ∧ ∃ l a b r, ([4,5,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3de4fe7b4514 : ¬ Clean ([1,2,8,10] : List Int) ∧ jumps ([1,2,8,10] : List Int) = true ∧ ∃ l a b r, ([1,2,8,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_519c51798b35 : ¬ Clean ([3,4,7,8,10,11,12] : List Int) ∧ jumps ([3,4,7,8,10,11,12] : List Int) = true ∧ ∃ l a b r, ([3,4,7,8,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f1562815b58d : ¬ Clean ([3,12,13] : List Int) ∧ jumps ([3,12,13] : List Int) = true ∧ ∃ l a b r, ([3,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7f3bf83dfaf0 : ¬ Clean ([2,3,4,9] : List Int) ∧ jumps ([2,3,4,9] : List Int) = true ∧ ∃ l a b r, ([2,3,4,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9e8011fe19cd : ¬ Clean ([2,3,8,13,14,16,19] : List Int) ∧ jumps ([2,3,8,13,14,16,19] : List Int) = true ∧ ∃ l a b r, ([2,3,8,13,14,16,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b9935663f3c2 : ¬ Clean ([1,3,4,7,12] : List Int) ∧ jumps ([1,3,4,7,12] : List Int) = true ∧ ∃ l a b r, ([1,3,4,7,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e522cc358a10 : ¬ Clean ([1,3,4,5,6,7,8] : List Int) ∧ jumps ([1,3,4,5,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_44d2f60b0108 : ¬ Clean ([3,5,6] : List Int) ∧ jumps ([3,5,6] : List Int) = true ∧ ∃ l a b r, ([3,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ad99c5c1ff9d : ¬ Clean ([1,2,3,4,5,6,8,9] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d2e7108f92ef : ¬ Clean ([12,14,15] : List Int) ∧ jumps ([12,14,15] : List Int) = true ∧ ∃ l a b r, ([12,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ec05954300d8 : ¬ Clean ([1,4,5,8,9,10] : List Int) ∧ jumps ([1,4,5,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,4,5,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9308d50a51bd : ¬ Clean ([2,3,10] : List Int) ∧ jumps ([2,3,10] : List Int) = true ∧ ∃ l a b r, ([2,3,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8c8825da2407 : ¬ Clean ([1,27,30,34,37,44,82] : List Int) ∧ jumps ([1,27,30,34,37,44,82] : List Int) = true ∧ ∃ l a b r, ([1,27,30,34,37,44,82] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0562fb1e3982 : ¬ Clean ([1,24,25,26] : List Int) ∧ jumps ([1,24,25,26] : List Int) = true ∧ ∃ l a b r, ([1,24,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c9c12dd6ef44 : ¬ Clean ([1,2,3,5,7,8] : List Int) ∧ jumps ([1,2,3,5,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a75f4b6efc9e : ¬ Clean ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b586c6035e6e : ¬ Clean ([10,11,13,15] : List Int) ∧ jumps ([10,11,13,15] : List Int) = true ∧ ∃ l a b r, ([10,11,13,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b0af31092ed7 : ¬ Clean ([4,5,7,8,9,10,12,13,17,18] : List Int) ∧ jumps ([4,5,7,8,9,10,12,13,17,18] : List Int) = true ∧ ∃ l a b r, ([4,5,7,8,9,10,12,13,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0cbdf309158d : ¬ Clean ([2,6,7] : List Int) ∧ jumps ([2,6,7] : List Int) = true ∧ ∃ l a b r, ([2,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ef3d11ecd2ee : ¬ Clean ([2,6,7,13] : List Int) ∧ jumps ([2,6,7,13] : List Int) = true ∧ ∃ l a b r, ([2,6,7,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4ffa150fca09 : ¬ Clean ([2,7,9] : List Int) ∧ jumps ([2,7,9] : List Int) = true ∧ ∃ l a b r, ([2,7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7dc29fdc1fc5 : ¬ Clean ([3,4,7,9,12,13,14] : List Int) ∧ jumps ([3,4,7,9,12,13,14] : List Int) = true ∧ ∃ l a b r, ([3,4,7,9,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6b4bc068a959 : ¬ Clean ([3,13,14,15] : List Int) ∧ jumps ([3,13,14,15] : List Int) = true ∧ ∃ l a b r, ([3,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_b9ac7c01c56d : ¬ Clean ([1,2,2,4] : List Int) ∧ doubled ([1,2,2,4] : List Int) = true ∧ ∃ l r, ([1,2,2,4] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_69d9dbfab61e : ¬ Clean ([1,9] : List Int) ∧ jumps ([1,9] : List Int) = true ∧ ∃ l a b r, ([1,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cd75d8a1a240 : ¬ Clean ([3,4,5,8,10] : List Int) ∧ jumps ([3,4,5,8,10] : List Int) = true ∧ ∃ l a b r, ([3,4,5,8,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a3347e14b5cc : ¬ Clean ([1,2,9,10,11] : List Int) ∧ jumps ([1,2,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4ccda842fdc7 : ¬ Clean ([5,9,10,11,12,13,14] : List Int) ∧ jumps ([5,9,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([5,9,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_818531740b6a : ¬ Clean ([1,7,8,9,10] : List Int) ∧ jumps ([1,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_002b8cb4749d : ¬ Clean ([1,2,4,5,6,7,8] : List Int) ∧ jumps ([1,2,4,5,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9adeff9d8249 : ¬ Clean ([1,2,4,8,9] : List Int) ∧ jumps ([1,2,4,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,4,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_077969d43217 : ¬ Clean ([47,70,71] : List Int) ∧ jumps ([47,70,71] : List Int) = true ∧ ∃ l a b r, ([47,70,71] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8b35f02d6777 : ¬ Clean ([1,5,8,9,10,11,12,13,14] : List Int) ∧ jumps ([1,5,8,9,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,5,8,9,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c3ebb640c861 : ¬ Clean ([6,8,10,11] : List Int) ∧ jumps ([6,8,10,11] : List Int) = true ∧ ∃ l a b r, ([6,8,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_47b838991e9a : ¬ Clean ([5,6,9,10,11] : List Int) ∧ jumps ([5,6,9,10,11] : List Int) = true ∧ ∃ l a b r, ([5,6,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_98fd373e0309 : ¬ Clean ([10,11,13] : List Int) ∧ jumps ([10,11,13] : List Int) = true ∧ ∃ l a b r, ([10,11,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_20ec8257aac5 : ¬ Clean ([1,5,6,7,8,9] : List Int) ∧ jumps ([1,5,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,5,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0915a7572342 : ¬ Clean ([3,4,26,27,28,29] : List Int) ∧ jumps ([3,4,26,27,28,29] : List Int) = true ∧ ∃ l a b r, ([3,4,26,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_76d4c0de0c53 : ¬ Clean ([9,18,19] : List Int) ∧ jumps ([9,18,19] : List Int) = true ∧ ∃ l a b r, ([9,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6e3f40860f1a : ¬ Clean ([7,10,16,17] : List Int) ∧ jumps ([7,10,16,17] : List Int) = true ∧ ∃ l a b r, ([7,10,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7b54cc63bbe6 : ¬ Clean ([3,7,13,14,15,16,17,18,19,20] : List Int) ∧ jumps ([3,7,13,14,15,16,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([3,7,13,14,15,16,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9203ce0ed478 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ff704a209954 : ¬ Clean ([7,15,16] : List Int) ∧ jumps ([7,15,16] : List Int) = true ∧ ∃ l a b r, ([7,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f1030a00f91a : ¬ Clean ([1,2,3,4,90,95] : List Int) ∧ jumps ([1,2,3,4,90,95] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,90,95] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_77b1ae810fbc : ¬ Clean ([10,11,12,15,18,19] : List Int) ∧ jumps ([10,11,12,15,18,19] : List Int) = true ∧ ∃ l a b r, ([10,11,12,15,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c648377d8445 : ¬ Clean ([1,4,7,8,9,10] : List Int) ∧ jumps ([1,4,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,4,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2f82ef66380d : ¬ Clean ([1,2,4,5,7,8] : List Int) ∧ jumps ([1,2,4,5,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8f2907738ca0 : ¬ Clean ([10,18] : List Int) ∧ jumps ([10,18] : List Int) = true ∧ ∃ l a b r, ([10,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_99bee09b5522 : ¬ Clean ([1,2,5,6,8,14,15,16] : List Int) ∧ jumps ([1,2,5,6,8,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,8,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_85181dde969a : ¬ Clean ([78,78,95] : List Int) ∧ doubled ([78,78,95] : List Int) = true ∧ ∃ l r, ([78,78,95] : List Int) = l ++ (78 : Int) :: (78 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_fd1deded37bb : ¬ Clean ([1,3,14,15,16] : List Int) ∧ jumps ([1,3,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,3,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_896167cd08e6 : ¬ Clean ([5,8,10,11] : List Int) ∧ jumps ([5,8,10,11] : List Int) = true ∧ ∃ l a b r, ([5,8,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3a1cd1b59431 : ¬ Clean ([12,14,22,23] : List Int) ∧ jumps ([12,14,22,23] : List Int) = true ∧ ∃ l a b r, ([12,14,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a24bdd23b48f : ¬ Clean ([21,23] : List Int) ∧ jumps ([21,23] : List Int) = true ∧ ∃ l a b r, ([21,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0f05f2bc3184 : ¬ Clean ([1,2,3,4,5,10,11] : List Int) ∧ jumps ([1,2,3,4,5,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5fd1ba475a70 : ¬ Clean ([13,18,20,21] : List Int) ∧ jumps ([13,18,20,21] : List Int) = true ∧ ∃ l a b r, ([13,18,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_04baff1f13b2 : ¬ Clean ([3,7,12,18,19] : List Int) ∧ jumps ([3,7,12,18,19] : List Int) = true ∧ ∃ l a b r, ([3,7,12,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_213e85e0668d : ¬ Clean ([1,6,8,10,12,13,15,19] : List Int) ∧ jumps ([1,6,8,10,12,13,15,19] : List Int) = true ∧ ∃ l a b r, ([1,6,8,10,12,13,15,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6e4f79f49d14 : ¬ Clean ([3,8,9] : List Int) ∧ jumps ([3,8,9] : List Int) = true ∧ ∃ l a b r, ([3,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ae09b5782222 : ¬ Clean ([2,7] : List Int) ∧ jumps ([2,7] : List Int) = true ∧ ∃ l a b r, ([2,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c8193c5d74b2 : ¬ Clean ([5,6,11] : List Int) ∧ jumps ([5,6,11] : List Int) = true ∧ ∃ l a b r, ([5,6,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9d9b6daa119e : ¬ Clean ([4,5,8,11] : List Int) ∧ jumps ([4,5,8,11] : List Int) = true ∧ ∃ l a b r, ([4,5,8,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8d7e433b36cf : ¬ Clean ([3,4,11] : List Int) ∧ jumps ([3,4,11] : List Int) = true ∧ ∃ l a b r, ([3,4,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_d1d9856a2d34 : ¬ Clean ([1,2,3,3,4] : List Int) ∧ doubled ([1,2,3,3,4] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_b182098b26ea : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b8954eb56f9e : ¬ Clean ([5,14] : List Int) ∧ jumps ([5,14] : List Int) = true ∧ ∃ l a b r, ([5,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_16dc4c6420e0 : ¬ Clean ([2,5,9,10,11,12,13] : List Int) ∧ jumps ([2,5,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([2,5,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_11de09b8495d : ¬ Clean ([5,21] : List Int) ∧ jumps ([5,21] : List Int) = true ∧ ∃ l a b r, ([5,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ffd498473d21 : ¬ Clean ([7,8,13,16,17] : List Int) ∧ jumps ([7,8,13,16,17] : List Int) = true ∧ ∃ l a b r, ([7,8,13,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bf5e3dfa731a : ¬ Clean ([30,32,37] : List Int) ∧ jumps ([30,32,37] : List Int) = true ∧ ∃ l a b r, ([30,32,37] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_39a496c13214 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12,13] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_33a6bb98e7dc : ¬ Clean ([4,13,17] : List Int) ∧ jumps ([4,13,17] : List Int) = true ∧ ∃ l a b r, ([4,13,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_09f4f5375a32 : ¬ Clean ([1,4,6,9] : List Int) ∧ jumps ([1,4,6,9] : List Int) = true ∧ ∃ l a b r, ([1,4,6,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_23eac13786f5 : ¬ Clean ([2,3,5,7,9,10,11,12,14,15,16,17,19,22] : List Int) ∧ jumps ([2,3,5,7,9,10,11,12,14,15,16,17,19,22] : List Int) = true ∧ ∃ l a b r, ([2,3,5,7,9,10,11,12,14,15,16,17,19,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_361c73874bae : ¬ Clean ([12,14,15,16,17] : List Int) ∧ jumps ([12,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([12,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1b6e115350e6 : ¬ Clean ([1,2,3,4,7,8,9] : List Int) ∧ jumps ([1,2,3,4,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2c4120f57cd5 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3f813ba64645 : ¬ Clean ([5,7,11,15] : List Int) ∧ jumps ([5,7,11,15] : List Int) = true ∧ ∃ l a b r, ([5,7,11,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a1e4509f266a : ¬ Clean ([5,10,13] : List Int) ∧ jumps ([5,10,13] : List Int) = true ∧ ∃ l a b r, ([5,10,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b4266a45163e : ¬ Clean ([12,20] : List Int) ∧ jumps ([12,20] : List Int) = true ∧ ∃ l a b r, ([12,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_78258acedc2a : ¬ Clean ([3,8,13,14,15,16] : List Int) ∧ jumps ([3,8,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([3,8,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_61ae46542807 : ¬ Clean ([3,7,12,13] : List Int) ∧ jumps ([3,7,12,13] : List Int) = true ∧ ∃ l a b r, ([3,7,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e4a15a25f104 : ¬ Clean ([11,13] : List Int) ∧ jumps ([11,13] : List Int) = true ∧ ∃ l a b r, ([11,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_035ed042e50e : ¬ Clean ([6,11] : List Int) ∧ jumps ([6,11] : List Int) = true ∧ ∃ l a b r, ([6,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9f8346473b5e : ¬ Clean ([6,8,14] : List Int) ∧ jumps ([6,8,14] : List Int) = true ∧ ∃ l a b r, ([6,8,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cf9ab64fcff5 : ¬ Clean ([2,13,14,15] : List Int) ∧ jumps ([2,13,14,15] : List Int) = true ∧ ∃ l a b r, ([2,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d64897893694 : ¬ Clean ([4,8,12,15] : List Int) ∧ jumps ([4,8,12,15] : List Int) = true ∧ ∃ l a b r, ([4,8,12,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_74aafc8768d5 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,14] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fb569f7813b5 : ¬ Clean ([361,363] : List Int) ∧ jumps ([361,363] : List Int) = true ∧ ∃ l a b r, ([361,363] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_af9a55d8b428 : ¬ Clean ([1,2,3,4,4,11] : List Int) ∧ doubled ([1,2,3,4,4,11] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,11] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_1c60392f6a1a : ¬ Clean ([10,15,16,17,20] : List Int) ∧ jumps ([10,15,16,17,20] : List Int) = true ∧ ∃ l a b r, ([10,15,16,17,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_20c730410b16 : ¬ Clean ([11,15,18] : List Int) ∧ jumps ([11,15,18] : List Int) = true ∧ ∃ l a b r, ([11,15,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_73076e6a3292 : ¬ Clean ([1,2,3,5,6,7,9,10,12,13,14,17,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35] : List Int) ∧ jumps ([1,2,3,5,6,7,9,10,12,13,14,17,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,9,10,12,13,14,17,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4fc6735ee011 : ¬ Clean ([4,9,18,19] : List Int) ∧ jumps ([4,9,18,19] : List Int) = true ∧ ∃ l a b r, ([4,9,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6ea7035c58a8 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a8a00fe4867f : ¬ Clean ([4,8,9] : List Int) ∧ jumps ([4,8,9] : List Int) = true ∧ ∃ l a b r, ([4,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8dd71990c8cf : ¬ Clean ([2,5,15,16,17,18,19,20] : List Int) ∧ jumps ([2,5,15,16,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([2,5,15,16,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7892c5897557 : ¬ Clean ([2,12,13] : List Int) ∧ jumps ([2,12,13] : List Int) = true ∧ ∃ l a b r, ([2,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cd5c52a402f1 : ¬ Clean ([5,8,10] : List Int) ∧ jumps ([5,8,10] : List Int) = true ∧ ∃ l a b r, ([5,8,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3caa1b80d964 : ¬ Clean ([9,10,13] : List Int) ∧ jumps ([9,10,13] : List Int) = true ∧ ∃ l a b r, ([9,10,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5437df01e92a : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,13,14,15] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e96e38725078 : ¬ Clean ([1,4,6,7,8,9,10,11] : List Int) ∧ jumps ([1,4,6,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,4,6,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3ef459a64129 : ¬ Clean ([6,10,11] : List Int) ∧ jumps ([6,10,11] : List Int) = true ∧ ∃ l a b r, ([6,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0a136f4af3a1 : ¬ Clean ([6,11,12] : List Int) ∧ jumps ([6,11,12] : List Int) = true ∧ ∃ l a b r, ([6,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_653ad6e9654a : ¬ Clean ([1,2,3,5,10,15,20,25,30,35,40,42,43,44,45,50,51,70,71,72,73,74,75,76,77,78,79,95,96] : List Int) ∧ jumps ([1,2,3,5,10,15,20,25,30,35,40,42,43,44,45,50,51,70,71,72,73,74,75,76,77,78,79,95,96] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,10,15,20,25,30,35,40,42,43,44,45,50,51,70,71,72,73,74,75,76,77,78,79,95,96] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_944e0fde8450 : ¬ Clean ([9,19] : List Int) ∧ jumps ([9,19] : List Int) = true ∧ ∃ l a b r, ([9,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1cd205594890 : ¬ Clean ([8,12] : List Int) ∧ jumps ([8,12] : List Int) = true ∧ ∃ l a b r, ([8,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_26af6b82979a : ¬ Clean ([8,17,25,26,27] : List Int) ∧ jumps ([8,17,25,26,27] : List Int) = true ∧ ∃ l a b r, ([8,17,25,26,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a2154932b51d : ¬ Clean ([3,10] : List Int) ∧ jumps ([3,10] : List Int) = true ∧ ∃ l a b r, ([3,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_49cb25dbadb5 : ¬ Clean ([9,41,42,43] : List Int) ∧ jumps ([9,41,42,43] : List Int) = true ∧ ∃ l a b r, ([9,41,42,43] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_1a409a12ec9e : ¬ Clean ([1,2,3,3,4,5,6,7] : List Int) ∧ doubled ([1,2,3,3,4,5,6,7] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,5,6,7] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_291c8dbdcfad : ¬ Clean ([2,4,5,12,13] : List Int) ∧ jumps ([2,4,5,12,13] : List Int) = true ∧ ∃ l a b r, ([2,4,5,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_67562c6203f8 : ¬ Clean ([4,12] : List Int) ∧ jumps ([4,12] : List Int) = true ∧ ∃ l a b r, ([4,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5b22b533587b : ¬ Clean ([6,8,10] : List Int) ∧ jumps ([6,8,10] : List Int) = true ∧ ∃ l a b r, ([6,8,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_007ff8a45abe : ¬ Clean ([1,4,12,13,14,15,16] : List Int) ∧ jumps ([1,4,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,4,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3e7c04963e64 : ¬ Clean ([14,32,40] : List Int) ∧ jumps ([14,32,40] : List Int) = true ∧ ∃ l a b r, ([14,32,40] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a01244a2c935 : ¬ Clean ([1,2,4,6,9,10,11,14,15,16,17,18,19,20] : List Int) ∧ jumps ([1,2,4,6,9,10,11,14,15,16,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,4,6,9,10,11,14,15,16,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2eae4a297a4c : ¬ Clean ([2,18] : List Int) ∧ jumps ([2,18] : List Int) = true ∧ ∃ l a b r, ([2,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e85bac3d0851 : ¬ Clean ([25,40,41] : List Int) ∧ jumps ([25,40,41] : List Int) = true ∧ ∃ l a b r, ([25,40,41] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_793d1ba74940 : ¬ Clean ([7,13,14] : List Int) ∧ jumps ([7,13,14] : List Int) = true ∧ ∃ l a b r, ([7,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_931a46bce036 : ¬ Clean ([7,9,12,13] : List Int) ∧ jumps ([7,9,12,13] : List Int) = true ∧ ∃ l a b r, ([7,9,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9eb906e7f200 : ¬ Clean ([3,7,8,13] : List Int) ∧ jumps ([3,7,8,13] : List Int) = true ∧ ∃ l a b r, ([3,7,8,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f674fb5f3a6c : ¬ Clean ([10,20,21] : List Int) ∧ jumps ([10,20,21] : List Int) = true ∧ ∃ l a b r, ([10,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a5c0d999eed1 : ¬ Clean ([7,8,11] : List Int) ∧ jumps ([7,8,11] : List Int) = true ∧ ∃ l a b r, ([7,8,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_daa5696a90cf : ¬ Clean ([8,12,14] : List Int) ∧ jumps ([8,12,14] : List Int) = true ∧ ∃ l a b r, ([8,12,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7c646d6fe289 : ¬ Clean ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fc704e6ad1e1 : ¬ Clean ([10,11,14,15] : List Int) ∧ jumps ([10,11,14,15] : List Int) = true ∧ ∃ l a b r, ([10,11,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1434fef18c5d : ¬ Clean ([11,18] : List Int) ∧ jumps ([11,18] : List Int) = true ∧ ∃ l a b r, ([11,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_343467acb2f8 : ¬ Clean ([1,5,6,8,10] : List Int) ∧ jumps ([1,5,6,8,10] : List Int) = true ∧ ∃ l a b r, ([1,5,6,8,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_851ae2c117cb : ¬ Clean ([2,4,5,6,7,8] : List Int) ∧ jumps ([2,4,5,6,7,8] : List Int) = true ∧ ∃ l a b r, ([2,4,5,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2b337cc88b16 : ¬ Clean ([2,12,13,14] : List Int) ∧ jumps ([2,12,13,14] : List Int) = true ∧ ∃ l a b r, ([2,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6907b57adea7 : ¬ Clean ([8,10,11] : List Int) ∧ jumps ([8,10,11] : List Int) = true ∧ ∃ l a b r, ([8,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8b0f2b7d9f1f : ¬ Clean ([1,4,9] : List Int) ∧ jumps ([1,4,9] : List Int) = true ∧ ∃ l a b r, ([1,4,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ecba746ec531 : ¬ Clean ([46,79,80,81,90,96,97] : List Int) ∧ jumps ([46,79,80,81,90,96,97] : List Int) = true ∧ ∃ l a b r, ([46,79,80,81,90,96,97] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4221cf36eff6 : ¬ Clean ([2,9] : List Int) ∧ jumps ([2,9] : List Int) = true ∧ ∃ l a b r, ([2,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_be21fc807b1a : ¬ Clean ([5,11,16,17] : List Int) ∧ jumps ([5,11,16,17] : List Int) = true ∧ ∃ l a b r, ([5,11,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2f32a371857b : ¬ Clean ([3,4,5,6,7,12,13,14] : List Int) ∧ jumps ([3,4,5,6,7,12,13,14] : List Int) = true ∧ ∃ l a b r, ([3,4,5,6,7,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d49dcfa90ae4 : ¬ Clean ([1,9,10,13,14,15,16] : List Int) ∧ jumps ([1,9,10,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,9,10,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_62c5f97c64bb : ¬ Clean ([27,30,31,32] : List Int) ∧ jumps ([27,30,31,32] : List Int) = true ∧ ∃ l a b r, ([27,30,31,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1929a2efc009 : ¬ Clean ([1,4,7] : List Int) ∧ jumps ([1,4,7] : List Int) = true ∧ ∃ l a b r, ([1,4,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2028344790c5 : ¬ Clean ([2,6,13,14,15,16] : List Int) ∧ jumps ([2,6,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([2,6,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f28d5bb4b5b7 : ¬ Clean ([10,14,15] : List Int) ∧ jumps ([10,14,15] : List Int) = true ∧ ∃ l a b r, ([10,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e3a5b6521a9e : ¬ Clean ([11,17,18,19] : List Int) ∧ jumps ([11,17,18,19] : List Int) = true ∧ ∃ l a b r, ([11,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_bf7610005503 : ¬ Clean ([1,2,3,4,5,6,7,7,8,9] : List Int) ∧ doubled ([1,2,3,4,5,6,7,7,8,9] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,7,8,9] : List Int) = l ++ (7 : Int) :: (7 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_49f057cff89b : ¬ Clean ([5,12,13] : List Int) ∧ jumps ([5,12,13] : List Int) = true ∧ ∃ l a b r, ([5,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_465b2a2a2a1d : ¬ Clean ([1,5,8,11] : List Int) ∧ jumps ([1,5,8,11] : List Int) = true ∧ ∃ l a b r, ([1,5,8,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_86b4373a423e : ¬ Clean ([4,5,13,15,26,27,28,29] : List Int) ∧ jumps ([4,5,13,15,26,27,28,29] : List Int) = true ∧ ∃ l a b r, ([4,5,13,15,26,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7370ad879607 : ¬ Clean ([2,5,9] : List Int) ∧ jumps ([2,5,9] : List Int) = true ∧ ∃ l a b r, ([2,5,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9ace119697da : ¬ Clean ([3,8,13,14] : List Int) ∧ jumps ([3,8,13,14] : List Int) = true ∧ ∃ l a b r, ([3,8,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b1a7858f3a0f : ¬ Clean ([1,2,3,6,7,8,10,11,12] : List Int) ∧ jumps ([1,2,3,6,7,8,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,7,8,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4f7fe796dfb6 : ¬ Clean ([1,8,9] : List Int) ∧ jumps ([1,8,9] : List Int) = true ∧ ∃ l a b r, ([1,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f9e1f388f3ac : ¬ Clean ([1,2,10,14,17,18] : List Int) ∧ jumps ([1,2,10,14,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,10,14,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ceec3f6deee1 : ¬ Clean ([1,2,10,11] : List Int) ∧ jumps ([1,2,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_35f8c44185ee : ¬ Clean ([7,13] : List Int) ∧ jumps ([7,13] : List Int) = true ∧ ∃ l a b r, ([7,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fce0cc9d07c3 : ¬ Clean ([14,16,25,26] : List Int) ∧ jumps ([14,16,25,26] : List Int) = true ∧ ∃ l a b r, ([14,16,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4d608dab6a7f : ¬ Clean ([5,19] : List Int) ∧ jumps ([5,19] : List Int) = true ∧ ∃ l a b r, ([5,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c52c5178d023 : ¬ Clean ([3,5,7,11] : List Int) ∧ jumps ([3,5,7,11] : List Int) = true ∧ ∃ l a b r, ([3,5,7,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_58e7c5887213 : ¬ Clean ([1,7,11] : List Int) ∧ jumps ([1,7,11] : List Int) = true ∧ ∃ l a b r, ([1,7,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3a91a6677424 : ¬ Clean ([4,5,6,7,8,9,10,12,13] : List Int) ∧ jumps ([4,5,6,7,8,9,10,12,13] : List Int) = true ∧ ∃ l a b r, ([4,5,6,7,8,9,10,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b1d108ebdda8 : ¬ Clean ([1,4,19,20,21,22,23] : List Int) ∧ jumps ([1,4,19,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,4,19,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_03a295ba648d : ¬ Clean ([4,11,12] : List Int) ∧ jumps ([4,11,12] : List Int) = true ∧ ∃ l a b r, ([4,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_33827fb3dca6 : ¬ Clean ([10,23,24,25,26] : List Int) ∧ jumps ([10,23,24,25,26] : List Int) = true ∧ ∃ l a b r, ([10,23,24,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6a7ed02bbb2f : ¬ Clean ([4,7,14,17] : List Int) ∧ jumps ([4,7,14,17] : List Int) = true ∧ ∃ l a b r, ([4,7,14,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dfcebca2545f : ¬ Clean ([2,18,19] : List Int) ∧ jumps ([2,18,19] : List Int) = true ∧ ∃ l a b r, ([2,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b64605d93296 : ¬ Clean ([1,4,5,6,7,8,9] : List Int) ∧ jumps ([1,4,5,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fceb518214ba : ¬ Clean ([8,10,14,15] : List Int) ∧ jumps ([8,10,14,15] : List Int) = true ∧ ∃ l a b r, ([8,10,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_4ada585a7a7b : ¬ Clean ([4,4,12] : List Int) ∧ doubled ([4,4,12] : List Int) = true ∧ ∃ l r, ([4,4,12] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_feffa87ea303 : ¬ Clean ([5,7,13,14] : List Int) ∧ jumps ([5,7,13,14] : List Int) = true ∧ ∃ l a b r, ([5,7,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b8d7af1f69df : ¬ Clean ([1,2,3,5,7,14,15,16,17,18] : List Int) ∧ jumps ([1,2,3,5,7,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,7,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e193e74e1bad : ¬ Clean ([2,5,9,11,12,13,17,18] : List Int) ∧ jumps ([2,5,9,11,12,13,17,18] : List Int) = true ∧ ∃ l a b r, ([2,5,9,11,12,13,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bc24ba6ee66e : ¬ Clean ([1,2,8] : List Int) ∧ jumps ([1,2,8] : List Int) = true ∧ ∃ l a b r, ([1,2,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_15f5c158d08d : ¬ Clean ([13,17,18] : List Int) ∧ jumps ([13,17,18] : List Int) = true ∧ ∃ l a b r, ([13,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_194b90eca66c : ¬ Clean ([2,3,10,11,12] : List Int) ∧ jumps ([2,3,10,11,12] : List Int) = true ∧ ∃ l a b r, ([2,3,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4f2661486b91 : ¬ Clean ([3,12,36] : List Int) ∧ jumps ([3,12,36] : List Int) = true ∧ ∃ l a b r, ([3,12,36] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_916f5c5dff25 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,11,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,11,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,11,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) = l ++ (11 : Int) :: (11 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_711c7260de4a : ¬ Clean ([6,16,21,30] : List Int) ∧ jumps ([6,16,21,30] : List Int) = true ∧ ∃ l a b r, ([6,16,21,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_89cd9a703528 : ¬ Clean ([13,15,23,24,25,42] : List Int) ∧ jumps ([13,15,23,24,25,42] : List Int) = true ∧ ∃ l a b r, ([13,15,23,24,25,42] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fc84144a25a4 : ¬ Clean ([1,2,6,9,10] : List Int) ∧ jumps ([1,2,6,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,6,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_90e23bda2170 : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_58e589030775 : ¬ Clean ([6,20,21,23] : List Int) ∧ jumps ([6,20,21,23] : List Int) = true ∧ ∃ l a b r, ([6,20,21,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bca0d80bd832 : ¬ Clean ([41,42,45] : List Int) ∧ jumps ([41,42,45] : List Int) = true ∧ ∃ l a b r, ([41,42,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_00209569aef9 : ¬ Clean ([5,23] : List Int) ∧ jumps ([5,23] : List Int) = true ∧ ∃ l a b r, ([5,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d9bd3bf32cd5 : ¬ Clean ([2,3,7,8,9,10,11] : List Int) ∧ jumps ([2,3,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([2,3,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7a9e0a802205 : ¬ Clean ([4,11,25] : List Int) ∧ jumps ([4,11,25] : List Int) = true ∧ ∃ l a b r, ([4,11,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_34d3be550c72 : ¬ Clean ([1,7,8,9] : List Int) ∧ jumps ([1,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a18309623c3e : ¬ Clean ([6,7,8,11] : List Int) ∧ jumps ([6,7,8,11] : List Int) = true ∧ ∃ l a b r, ([6,7,8,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_731a1996e57e : ¬ Clean ([4,5,14] : List Int) ∧ jumps ([4,5,14] : List Int) = true ∧ ∃ l a b r, ([4,5,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d8908b39938b : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_70dba3a160bd : ¬ Clean ([2,3,13,14] : List Int) ∧ jumps ([2,3,13,14] : List Int) = true ∧ ∃ l a b r, ([2,3,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_800d00fda976 : ¬ Clean ([2,10] : List Int) ∧ jumps ([2,10] : List Int) = true ∧ ∃ l a b r, ([2,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_438fc159ce25 : ¬ Clean ([3,11] : List Int) ∧ jumps ([3,11] : List Int) = true ∧ ∃ l a b r, ([3,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0e8c447102a7 : ¬ Clean ([2,3,19,20] : List Int) ∧ jumps ([2,3,19,20] : List Int) = true ∧ ∃ l a b r, ([2,3,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f5bc44fa6521 : ¬ Clean ([1,2,3,4,5,6,7,9,10,11,12,13,14,15] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_efdb25fa5b7d : ¬ Clean ([8,9,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) ∧ jumps ([8,9,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) = true ∧ ∃ l a b r, ([8,9,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a4dd92ac3127 : ¬ Clean ([4,22,23] : List Int) ∧ jumps ([4,22,23] : List Int) = true ∧ ∃ l a b r, ([4,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d13b67582e02 : ¬ Clean ([9,10,20,21,22,23] : List Int) ∧ jumps ([9,10,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([9,10,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6cd0172ace65 : ¬ Clean ([13,32] : List Int) ∧ jumps ([13,32] : List Int) = true ∧ ∃ l a b r, ([13,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a2391c67fb4d : ¬ Clean ([2,7,18] : List Int) ∧ jumps ([2,7,18] : List Int) = true ∧ ∃ l a b r, ([2,7,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2e8a9e1d59e4 : ¬ Clean ([1,2,3,4,7] : List Int) ∧ jumps ([1,2,3,4,7] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_c9e2357b525f : ¬ Clean ([3,4,5,5,6,7] : List Int) ∧ doubled ([3,4,5,5,6,7] : List Int) = true ∧ ∃ l r, ([3,4,5,5,6,7] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_11c9303d8415 : ¬ Clean ([1,2,4,6,7] : List Int) ∧ jumps ([1,2,4,6,7] : List Int) = true ∧ ∃ l a b r, ([1,2,4,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cc79cd22cbe2 : ¬ Clean ([12,18,19,20,21] : List Int) ∧ jumps ([12,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([12,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1aa419386a81 : ¬ Clean ([1,6,9] : List Int) ∧ jumps ([1,6,9] : List Int) = true ∧ ∃ l a b r, ([1,6,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e051d468520a : ¬ Clean ([17,40] : List Int) ∧ jumps ([17,40] : List Int) = true ∧ ∃ l a b r, ([17,40] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e571f4f798c2 : ¬ Clean ([6,7,16] : List Int) ∧ jumps ([6,7,16] : List Int) = true ∧ ∃ l a b r, ([6,7,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f15e47d0c59e : ¬ Clean ([6,27,28] : List Int) ∧ jumps ([6,27,28] : List Int) = true ∧ ∃ l a b r, ([6,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6a1eda00f669 : ¬ Clean ([1,20] : List Int) ∧ jumps ([1,20] : List Int) = true ∧ ∃ l a b r, ([1,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_789a1692587e : ¬ Clean ([12,14,15,16] : List Int) ∧ jumps ([12,14,15,16] : List Int) = true ∧ ∃ l a b r, ([12,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b6ad76471690 : ¬ Clean ([1,2,3,5,8,10] : List Int) ∧ jumps ([1,2,3,5,8,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,8,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_35b081dac9df : ¬ Clean ([11,17,30] : List Int) ∧ jumps ([11,17,30] : List Int) = true ∧ ∃ l a b r, ([11,17,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4e80f771314e : ¬ Clean ([1,5,9,10] : List Int) ∧ jumps ([1,5,9,10] : List Int) = true ∧ ∃ l a b r, ([1,5,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_92919dab1c90 : ¬ Clean ([4,9,10] : List Int) ∧ jumps ([4,9,10] : List Int) = true ∧ ∃ l a b r, ([4,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5517ff494480 : ¬ Clean ([4,34] : List Int) ∧ jumps ([4,34] : List Int) = true ∧ ∃ l a b r, ([4,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_885ce7a7c2c0 : ¬ Clean ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_140d9083d2a7 : ¬ Clean ([1,2,3,4,4,6,7,8,9,10] : List Int) ∧ doubled ([1,2,3,4,4,6,7,8,9,10] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,6,7,8,9,10] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_4c5756afb427 : ¬ Clean ([24,30,31] : List Int) ∧ jumps ([24,30,31] : List Int) = true ∧ ∃ l a b r, ([24,30,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f255df8a6892 : ¬ Clean ([1,5,12,13] : List Int) ∧ jumps ([1,5,12,13] : List Int) = true ∧ ∃ l a b r, ([1,5,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c317149884b0 : ¬ Clean ([9,10,17,19] : List Int) ∧ jumps ([9,10,17,19] : List Int) = true ∧ ∃ l a b r, ([9,10,17,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6c74b4fd4826 : ¬ Clean ([2,4,5,7,10,11] : List Int) ∧ jumps ([2,4,5,7,10,11] : List Int) = true ∧ ∃ l a b r, ([2,4,5,7,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5a9aa3b29472 : ¬ Clean ([8,11] : List Int) ∧ jumps ([8,11] : List Int) = true ∧ ∃ l a b r, ([8,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a96b840b0415 : ¬ Clean ([6,9,10,11,12] : List Int) ∧ jumps ([6,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([6,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_38e9888ceede : ¬ Clean ([10,22] : List Int) ∧ jumps ([10,22] : List Int) = true ∧ ∃ l a b r, ([10,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8a76f4aba832 : ¬ Clean ([25,36] : List Int) ∧ jumps ([25,36] : List Int) = true ∧ ∃ l a b r, ([25,36] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3ae2568c34a1 : ¬ Clean ([8,13,14,15] : List Int) ∧ jumps ([8,13,14,15] : List Int) = true ∧ ∃ l a b r, ([8,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d7d00737d37a : ¬ Clean ([13,20,21] : List Int) ∧ jumps ([13,20,21] : List Int) = true ∧ ∃ l a b r, ([13,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_19f78ceba9a7 : ¬ Clean ([11,21,22] : List Int) ∧ jumps ([11,21,22] : List Int) = true ∧ ∃ l a b r, ([11,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1374f7b2f8fe : ¬ Clean ([10,20,24,30,31] : List Int) ∧ jumps ([10,20,24,30,31] : List Int) = true ∧ ∃ l a b r, ([10,20,24,30,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_742714eed67d : ¬ Clean ([14,23] : List Int) ∧ jumps ([14,23] : List Int) = true ∧ ∃ l a b r, ([14,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cbfb20f37e69 : ¬ Clean ([9,10,13,15,16,17] : List Int) ∧ jumps ([9,10,13,15,16,17] : List Int) = true ∧ ∃ l a b r, ([9,10,13,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c0a2b8785fc6 : ¬ Clean ([6,37,38] : List Int) ∧ jumps ([6,37,38] : List Int) = true ∧ ∃ l a b r, ([6,37,38] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_04309fcad9d2 : ¬ Clean ([17,18,25,26] : List Int) ∧ jumps ([17,18,25,26] : List Int) = true ∧ ∃ l a b r, ([17,18,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e71e80945cc6 : ¬ Clean ([10,23] : List Int) ∧ jumps ([10,23] : List Int) = true ∧ ∃ l a b r, ([10,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4ba066845f21 : ¬ Clean ([5,13,14,20,22] : List Int) ∧ jumps ([5,13,14,20,22] : List Int) = true ∧ ∃ l a b r, ([5,13,14,20,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2f6ad421be94 : ¬ Clean ([6,9,10] : List Int) ∧ jumps ([6,9,10] : List Int) = true ∧ ∃ l a b r, ([6,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a8f1529eb6a9 : ¬ Clean ([3,6,10,31,32,33] : List Int) ∧ jumps ([3,6,10,31,32,33] : List Int) = true ∧ ∃ l a b r, ([3,6,10,31,32,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e55ce50cb119 : ¬ Clean ([12,18,19] : List Int) ∧ jumps ([12,18,19] : List Int) = true ∧ ∃ l a b r, ([12,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b2f0f3a67b74 : ¬ Clean ([12,14,21,22] : List Int) ∧ jumps ([12,14,21,22] : List Int) = true ∧ ∃ l a b r, ([12,14,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6865ab6a5b13 : ¬ Clean ([12,19,20,22] : List Int) ∧ jumps ([12,19,20,22] : List Int) = true ∧ ∃ l a b r, ([12,19,20,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_21724700681a : ¬ Clean ([3,15,17] : List Int) ∧ jumps ([3,15,17] : List Int) = true ∧ ∃ l a b r, ([3,15,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_716339baa84b : ¬ Clean ([6,14] : List Int) ∧ jumps ([6,14] : List Int) = true ∧ ∃ l a b r, ([6,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_15eb44863d25 : ¬ Clean ([1,3,6,7] : List Int) ∧ jumps ([1,3,6,7] : List Int) = true ∧ ∃ l a b r, ([1,3,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cb5db89b2b35 : ¬ Clean ([1,2,3,4,5,6,7,15,16,17] : List Int) ∧ jumps ([1,2,3,4,5,6,7,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8a2153b46dbd : ¬ Clean ([21,23,24] : List Int) ∧ jumps ([21,23,24] : List Int) = true ∧ ∃ l a b r, ([21,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c9d29435e619 : ¬ Clean ([5,16,28,30] : List Int) ∧ jumps ([5,16,28,30] : List Int) = true ∧ ∃ l a b r, ([5,16,28,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e35cc0859a69 : ¬ Clean ([17,20] : List Int) ∧ jumps ([17,20] : List Int) = true ∧ ∃ l a b r, ([17,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2ce96244ac51 : ¬ Clean ([10,22,23,24,25] : List Int) ∧ jumps ([10,22,23,24,25] : List Int) = true ∧ ∃ l a b r, ([10,22,23,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6b34a225f562 : ¬ Clean ([1,6,12,15,16,17] : List Int) ∧ jumps ([1,6,12,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,6,12,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5948107ad458 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,27,28] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,27,28] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_34ea334558ac : ¬ Clean ([11,13,14] : List Int) ∧ jumps ([11,13,14] : List Int) = true ∧ ∃ l a b r, ([11,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d4ac10d47fec : ¬ Clean ([1,2,3,4,8,9,10,11,12,13,15] : List Int) ∧ jumps ([1,2,3,4,8,9,10,11,12,13,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,8,9,10,11,12,13,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7888d9e39577 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3088bd4e98e9 : ¬ Clean ([10,21] : List Int) ∧ jumps ([10,21] : List Int) = true ∧ ∃ l a b r, ([10,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_727c4c4d6747 : ¬ Clean ([416,417,426] : List Int) ∧ jumps ([416,417,426] : List Int) = true ∧ ∃ l a b r, ([416,417,426] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f231f9dd5950 : ¬ Clean ([11,17] : List Int) ∧ jumps ([11,17] : List Int) = true ∧ ∃ l a b r, ([11,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ca05298f98f0 : ¬ Clean ([38,43,44,45,46] : List Int) ∧ jumps ([38,43,44,45,46] : List Int) = true ∧ ∃ l a b r, ([38,43,44,45,46] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_23445940dbe1 : ¬ Clean ([4,5,6,10,35,36] : List Int) ∧ jumps ([4,5,6,10,35,36] : List Int) = true ∧ ∃ l a b r, ([4,5,6,10,35,36] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_054a60e31122 : ¬ Clean ([1,9,11,13,14,15,16] : List Int) ∧ jumps ([1,9,11,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,9,11,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ddd57bd0ae77 : ¬ Clean ([4,8,16,18,19,21,22,23,24,25] : List Int) ∧ jumps ([4,8,16,18,19,21,22,23,24,25] : List Int) = true ∧ ∃ l a b r, ([4,8,16,18,19,21,22,23,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8a14093070f4 : ¬ Clean ([6,10,34,35] : List Int) ∧ jumps ([6,10,34,35] : List Int) = true ∧ ∃ l a b r, ([6,10,34,35] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e16ff899d64a : ¬ Clean ([1,2,13,14] : List Int) ∧ jumps ([1,2,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_373d8ac36206 : ¬ Clean ([9,17] : List Int) ∧ jumps ([9,17] : List Int) = true ∧ ∃ l a b r, ([9,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_27b10e52528b : ¬ Clean ([19,25,26,27] : List Int) ∧ jumps ([19,25,26,27] : List Int) = true ∧ ∃ l a b r, ([19,25,26,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9acc98393a9c : ¬ Clean ([1,3,7] : List Int) ∧ jumps ([1,3,7] : List Int) = true ∧ ∃ l a b r, ([1,3,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e799d12deebf : ¬ Clean ([1,22,24,25,26] : List Int) ∧ jumps ([1,22,24,25,26] : List Int) = true ∧ ∃ l a b r, ([1,22,24,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f495d32e0a22 : ¬ Clean ([2,4,6,15,16] : List Int) ∧ jumps ([2,4,6,15,16] : List Int) = true ∧ ∃ l a b r, ([2,4,6,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9cae719f1058 : ¬ Clean ([17,24] : List Int) ∧ jumps ([17,24] : List Int) = true ∧ ∃ l a b r, ([17,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0ca9a24f7b2a : ¬ Clean ([13,14,16] : List Int) ∧ jumps ([13,14,16] : List Int) = true ∧ ∃ l a b r, ([13,14,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1335454e0be1 : ¬ Clean ([8,9,11] : List Int) ∧ jumps ([8,9,11] : List Int) = true ∧ ∃ l a b r, ([8,9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_96f94b67cbe7 : ¬ Clean ([2,3,6,7,8] : List Int) ∧ jumps ([2,3,6,7,8] : List Int) = true ∧ ∃ l a b r, ([2,3,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_36f4d6e606bf : ¬ Clean ([2,3,7,10] : List Int) ∧ jumps ([2,3,7,10] : List Int) = true ∧ ∃ l a b r, ([2,3,7,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a8b94d28a4aa : ¬ Clean ([2,9,12] : List Int) ∧ jumps ([2,9,12] : List Int) = true ∧ ∃ l a b r, ([2,9,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0be7b1d1b9a8 : ¬ Clean ([25,32] : List Int) ∧ jumps ([25,32] : List Int) = true ∧ ∃ l a b r, ([25,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_514181e55ad6 : ¬ Clean ([32,38] : List Int) ∧ jumps ([32,38] : List Int) = true ∧ ∃ l a b r, ([32,38] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5ec3ef115091 : ¬ Clean ([9,24,25,26] : List Int) ∧ jumps ([9,24,25,26] : List Int) = true ∧ ∃ l a b r, ([9,24,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4203858410bc : ¬ Clean ([7,8,10] : List Int) ∧ jumps ([7,8,10] : List Int) = true ∧ ∃ l a b r, ([7,8,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c62cd5c91f5c : ¬ Clean ([2,8,22] : List Int) ∧ jumps ([2,8,22] : List Int) = true ∧ ∃ l a b r, ([2,8,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_a15cefa77369 : ¬ Clean ([2,2,2] : List Int) ∧ doubled ([2,2,2] : List Int) = true ∧ ∃ l r, ([2,2,2] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_5411f8e17e1d : ¬ Clean ([1,2,6,7,8,9,10] : List Int) ∧ jumps ([1,2,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b2a0f54620ef : ¬ Clean ([11,12,14,15,16] : List Int) ∧ jumps ([11,12,14,15,16] : List Int) = true ∧ ∃ l a b r, ([11,12,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_c7faba47b885 : ¬ Clean ([1,2,3,4,4,5,12] : List Int) ∧ doubled ([1,2,3,4,4,5,12] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,5,12] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_7255b021edc5 : ¬ Clean ([4,5,12] : List Int) ∧ jumps ([4,5,12] : List Int) = true ∧ ∃ l a b r, ([4,5,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_e7d65af9cf79 : ¬ Clean ([1,2,3,4,4,12] : List Int) ∧ doubled ([1,2,3,4,4,12] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,12] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_5da03e22deb6 : ¬ Clean ([4,5,11,12] : List Int) ∧ jumps ([4,5,11,12] : List Int) = true ∧ ∃ l a b r, ([4,5,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6cfbdafda108 : ¬ Clean ([7,8,10,11,12,14,15,17,18,20,21] : List Int) ∧ jumps ([7,8,10,11,12,14,15,17,18,20,21] : List Int) = true ∧ ∃ l a b r, ([7,8,10,11,12,14,15,17,18,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_32db41fb6d02 : ¬ Clean ([1,2,3,4,9,10] : List Int) ∧ jumps ([1,2,3,4,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e83e0e5f268a : ¬ Clean ([5,24] : List Int) ∧ jumps ([5,24] : List Int) = true ∧ ∃ l a b r, ([5,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4a77c9f04006 : ¬ Clean ([3,12] : List Int) ∧ jumps ([3,12] : List Int) = true ∧ ∃ l a b r, ([3,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_938397340d09 : ¬ Clean ([9,14,15] : List Int) ∧ jumps ([9,14,15] : List Int) = true ∧ ∃ l a b r, ([9,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ff6329516223 : ¬ Clean ([1,8,9,10] : List Int) ∧ jumps ([1,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dc8d226f27c6 : ¬ Clean ([4,6,7,8,9,11] : List Int) ∧ jumps ([4,6,7,8,9,11] : List Int) = true ∧ ∃ l a b r, ([4,6,7,8,9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_31487d01a64c : ¬ Clean ([4,6,7,8] : List Int) ∧ jumps ([4,6,7,8] : List Int) = true ∧ ∃ l a b r, ([4,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_05333cda2ce7 : ¬ Clean ([2,7,8,9] : List Int) ∧ jumps ([2,7,8,9] : List Int) = true ∧ ∃ l a b r, ([2,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_1a04b9621f72 : ¬ Clean ([2,3,4,4,5,12] : List Int) ∧ doubled ([2,3,4,4,5,12] : List Int) = true ∧ ∃ l r, ([2,3,4,4,5,12] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_80779beea4fb : ¬ Clean ([1,6,8] : List Int) ∧ jumps ([1,6,8] : List Int) = true ∧ ∃ l a b r, ([1,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b7e445b88099 : ¬ Clean ([2,4,10] : List Int) ∧ jumps ([2,4,10] : List Int) = true ∧ ∃ l a b r, ([2,4,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0c5e56d18fa4 : ¬ Clean ([1,2,3,22] : List Int) ∧ jumps ([1,2,3,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_85ceee87e280 : ¬ Clean ([11,15,16,27,28] : List Int) ∧ jumps ([11,15,16,27,28] : List Int) = true ∧ ∃ l a b r, ([11,15,16,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4c7ba2a22f0c : ¬ Clean ([1,2,37] : List Int) ∧ jumps ([1,2,37] : List Int) = true ∧ ∃ l a b r, ([1,2,37] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b93f1cb62765 : ¬ Clean ([8,21,22,27,29,30] : List Int) ∧ jumps ([8,21,22,27,29,30] : List Int) = true ∧ ∃ l a b r, ([8,21,22,27,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_60453748e803 : ¬ Clean ([1,2,11,12,13,14] : List Int) ∧ jumps ([1,2,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_04de8bb3d50e : ¬ Clean ([1,2,9,10,11,12,13] : List Int) ∧ jumps ([1,2,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0757176ce0f5 : ¬ Clean ([9,13,18,19] : List Int) ∧ jumps ([9,13,18,19] : List Int) = true ∧ ∃ l a b r, ([9,13,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_99c90f1109de : ¬ Clean ([6,8,9,10,11] : List Int) ∧ jumps ([6,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([6,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_22880d327de1 : ¬ Clean ([5,6,11,12,13,14,15] : List Int) ∧ jumps ([5,6,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([5,6,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_827fceb6570e : ¬ Clean ([11,12,19,20] : List Int) ∧ jumps ([11,12,19,20] : List Int) = true ∧ ∃ l a b r, ([11,12,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_123a2af80041 : ¬ Clean ([5,6,8,9] : List Int) ∧ jumps ([5,6,8,9] : List Int) = true ∧ ∃ l a b r, ([5,6,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_db9dbdc66aae : ¬ Clean ([20,31] : List Int) ∧ jumps ([20,31] : List Int) = true ∧ ∃ l a b r, ([20,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_46fcba8e29d8 : ¬ Clean ([10,32,33] : List Int) ∧ jumps ([10,32,33] : List Int) = true ∧ ∃ l a b r, ([10,32,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2f9ec8c0ea57 : ¬ Clean ([20,45] : List Int) ∧ jumps ([20,45] : List Int) = true ∧ ∃ l a b r, ([20,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_472c5fcea196 : ¬ Clean ([7,11,13] : List Int) ∧ jumps ([7,11,13] : List Int) = true ∧ ∃ l a b r, ([7,11,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dc2b9f0d13ba : ¬ Clean ([4,9,10,11,13] : List Int) ∧ jumps ([4,9,10,11,13] : List Int) = true ∧ ∃ l a b r, ([4,9,10,11,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2a4d279473b8 : ¬ Clean ([4,10,17] : List Int) ∧ jumps ([4,10,17] : List Int) = true ∧ ∃ l a b r, ([4,10,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_050a9cd08866 : ¬ Clean ([9,19,20,21,22,23,24] : List Int) ∧ jumps ([9,19,20,21,22,23,24] : List Int) = true ∧ ∃ l a b r, ([9,19,20,21,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_95878575eb77 : ¬ Clean ([6,12,14,19] : List Int) ∧ jumps ([6,12,14,19] : List Int) = true ∧ ∃ l a b r, ([6,12,14,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a4b88827149b : ¬ Clean ([2,8,14] : List Int) ∧ jumps ([2,8,14] : List Int) = true ∧ ∃ l a b r, ([2,8,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ee5bdc5b1c17 : ¬ Clean ([9,16,25,26,27] : List Int) ∧ jumps ([9,16,25,26,27] : List Int) = true ∧ ∃ l a b r, ([9,16,25,26,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_591da964d5c5 : ¬ Clean ([29,41] : List Int) ∧ jumps ([29,41] : List Int) = true ∧ ∃ l a b r, ([29,41] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b867a7d2fb5a : ¬ Clean ([5,6,13] : List Int) ∧ jumps ([5,6,13] : List Int) = true ∧ ∃ l a b r, ([5,6,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4c9ee2daa2a5 : ¬ Clean ([7,25,26,27,28,29] : List Int) ∧ jumps ([7,25,26,27,28,29] : List Int) = true ∧ ∃ l a b r, ([7,25,26,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_13239c7ad27b : ¬ Clean ([7,14,15,16,17] : List Int) ∧ jumps ([7,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([7,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0a42806cc947 : ¬ Clean ([15,29,32,35,36] : List Int) ∧ jumps ([15,29,32,35,36] : List Int) = true ∧ ∃ l a b r, ([15,29,32,35,36] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c583e20fa481 : ¬ Clean ([2,4,5,6,12] : List Int) ∧ jumps ([2,4,5,6,12] : List Int) = true ∧ ∃ l a b r, ([2,4,5,6,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7a88b80e7bc3 : ¬ Clean ([14,20] : List Int) ∧ jumps ([14,20] : List Int) = true ∧ ∃ l a b r, ([14,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f15d91d0ba5b : ¬ Clean ([1,2,3,6,8] : List Int) ∧ jumps ([1,2,3,6,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9853ed0b8a4f : ¬ Clean ([1,2,4,6] : List Int) ∧ jumps ([1,2,4,6] : List Int) = true ∧ ∃ l a b r, ([1,2,4,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_550e77671b39 : ¬ Clean ([7,9,12,13,14,16,19,21,22] : List Int) ∧ jumps ([7,9,12,13,14,16,19,21,22] : List Int) = true ∧ ∃ l a b r, ([7,9,12,13,14,16,19,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_62b28614d349 : ¬ Clean ([3,4,6,16] : List Int) ∧ jumps ([3,4,6,16] : List Int) = true ∧ ∃ l a b r, ([3,4,6,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5689cbd9e119 : ¬ Clean ([11,23,24,27] : List Int) ∧ jumps ([11,23,24,27] : List Int) = true ∧ ∃ l a b r, ([11,23,24,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_01aedb5030d0 : ¬ Clean ([11,15,16,17] : List Int) ∧ jumps ([11,15,16,17] : List Int) = true ∧ ∃ l a b r, ([11,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e067666c8583 : ¬ Clean ([8,9,15] : List Int) ∧ jumps ([8,9,15] : List Int) = true ∧ ∃ l a b r, ([8,9,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_adfb8a960a1c : ¬ Clean ([9,15,16] : List Int) ∧ jumps ([9,15,16] : List Int) = true ∧ ∃ l a b r, ([9,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9e56b907a3aa : ¬ Clean ([4,6,14,20] : List Int) ∧ jumps ([4,6,14,20] : List Int) = true ∧ ∃ l a b r, ([4,6,14,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c55884d97f67 : ¬ Clean ([1,2,17,18] : List Int) ∧ jumps ([1,2,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e79b00d7143a : ¬ Clean ([5,11,12] : List Int) ∧ jumps ([5,11,12] : List Int) = true ∧ ∃ l a b r, ([5,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f54a7be092a2 : ¬ Clean ([18,19,23,24,25,26,27,28,29,30,31,32,33] : List Int) ∧ jumps ([18,19,23,24,25,26,27,28,29,30,31,32,33] : List Int) = true ∧ ∃ l a b r, ([18,19,23,24,25,26,27,28,29,30,31,32,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c6d8456e840c : ¬ Clean ([2,3,6] : List Int) ∧ jumps ([2,3,6] : List Int) = true ∧ ∃ l a b r, ([2,3,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_555a595ee0ed : ¬ Clean ([1,3,8] : List Int) ∧ jumps ([1,3,8] : List Int) = true ∧ ∃ l a b r, ([1,3,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b8f42c59e6b2 : ¬ Clean ([2,6,10] : List Int) ∧ jumps ([2,6,10] : List Int) = true ∧ ∃ l a b r, ([2,6,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cc81259c1f70 : ¬ Clean ([3,13,14] : List Int) ∧ jumps ([3,13,14] : List Int) = true ∧ ∃ l a b r, ([3,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_64ad3408def0 : ¬ Clean ([3,4,7,15] : List Int) ∧ jumps ([3,4,7,15] : List Int) = true ∧ ∃ l a b r, ([3,4,7,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6e2a085beb31 : ¬ Clean ([3,4,7,16] : List Int) ∧ jumps ([3,4,7,16] : List Int) = true ∧ ∃ l a b r, ([3,4,7,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_41b903cc5ecf : ¬ Clean ([3,6,8] : List Int) ∧ jumps ([3,6,8] : List Int) = true ∧ ∃ l a b r, ([3,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8dbc2d831cda : ¬ Clean ([10,11,15,16] : List Int) ∧ jumps ([10,11,15,16] : List Int) = true ∧ ∃ l a b r, ([10,11,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_52f24671d205 : ¬ Clean ([1,6,7,9,12] : List Int) ∧ jumps ([1,6,7,9,12] : List Int) = true ∧ ∃ l a b r, ([1,6,7,9,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_586511aec538 : ¬ Clean ([16,23,25,33,34,35] : List Int) ∧ jumps ([16,23,25,33,34,35] : List Int) = true ∧ ∃ l a b r, ([16,23,25,33,34,35] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_210bdd1ffffb : ¬ Clean ([3,10,11] : List Int) ∧ jumps ([3,10,11] : List Int) = true ∧ ∃ l a b r, ([3,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_739497344a44 : ¬ Clean ([10,11,19,20] : List Int) ∧ jumps ([10,11,19,20] : List Int) = true ∧ ∃ l a b r, ([10,11,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4dcd4b679b78 : ¬ Clean ([10,13,15,16] : List Int) ∧ jumps ([10,13,15,16] : List Int) = true ∧ ∃ l a b r, ([10,13,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a0fce2bb53da : ¬ Clean ([5,7,19,23,54] : List Int) ∧ jumps ([5,7,19,23,54] : List Int) = true ∧ ∃ l a b r, ([5,7,19,23,54] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3ae52cc082a2 : ¬ Clean ([5,11,21,26,29,30,31,33,36,37,38,39] : List Int) ∧ jumps ([5,11,21,26,29,30,31,33,36,37,38,39] : List Int) = true ∧ ∃ l a b r, ([5,11,21,26,29,30,31,33,36,37,38,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3ea1a0bd101e : ¬ Clean ([3,21,22,23,24] : List Int) ∧ jumps ([3,21,22,23,24] : List Int) = true ∧ ∃ l a b r, ([3,21,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_959c7d9d3b90 : ¬ Clean ([6,7,8,9,12] : List Int) ∧ jumps ([6,7,8,9,12] : List Int) = true ∧ ∃ l a b r, ([6,7,8,9,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2d4f0f3c5c24 : ¬ Clean ([6,12,13] : List Int) ∧ jumps ([6,12,13] : List Int) = true ∧ ∃ l a b r, ([6,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dcc6af489aad : ¬ Clean ([3,4,9,14,19,20,22,23] : List Int) ∧ jumps ([3,4,9,14,19,20,22,23] : List Int) = true ∧ ∃ l a b r, ([3,4,9,14,19,20,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_fe76479c07a0 : ¬ Clean ([6,6] : List Int) ∧ doubled ([6,6] : List Int) = true ∧ ∃ l r, ([6,6] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_eae83634de73 : ¬ Clean ([1,21,22] : List Int) ∧ jumps ([1,21,22] : List Int) = true ∧ ∃ l a b r, ([1,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_92e34a461897 : ¬ Clean ([4,5,6,7,8,9,17] : List Int) ∧ jumps ([4,5,6,7,8,9,17] : List Int) = true ∧ ∃ l a b r, ([4,5,6,7,8,9,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0343a70d1cf1 : ¬ Clean ([9,11,20] : List Int) ∧ jumps ([9,11,20] : List Int) = true ∧ ∃ l a b r, ([9,11,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1d420440779f : ¬ Clean ([38,40,41] : List Int) ∧ jumps ([38,40,41] : List Int) = true ∧ ∃ l a b r, ([38,40,41] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4f06da78fdbf : ¬ Clean ([14,18] : List Int) ∧ jumps ([14,18] : List Int) = true ∧ ∃ l a b r, ([14,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_de289053ece5 : ¬ Clean ([4,15,16,17,18] : List Int) ∧ jumps ([4,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([4,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c7b53d6e2e96 : ¬ Clean ([3,12,14] : List Int) ∧ jumps ([3,12,14] : List Int) = true ∧ ∃ l a b r, ([3,12,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_78e9b0cc4cd0 : ¬ Clean ([4,11,20,21] : List Int) ∧ jumps ([4,11,20,21] : List Int) = true ∧ ∃ l a b r, ([4,11,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bd532e8cd3e6 : ¬ Clean ([23,34] : List Int) ∧ jumps ([23,34] : List Int) = true ∧ ∃ l a b r, ([23,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8574c692ec0e : ¬ Clean ([1,2,13] : List Int) ∧ jumps ([1,2,13] : List Int) = true ∧ ∃ l a b r, ([1,2,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0c350c70f63d : ¬ Clean ([83,105,177,178,179,180,181,182,183] : List Int) ∧ jumps ([83,105,177,178,179,180,181,182,183] : List Int) = true ∧ ∃ l a b r, ([83,105,177,178,179,180,181,182,183] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9881f83d6de9 : ¬ Clean ([3,4,11,16,17,18] : List Int) ∧ jumps ([3,4,11,16,17,18] : List Int) = true ∧ ∃ l a b r, ([3,4,11,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fc1ab4c9684b : ¬ Clean ([25,33] : List Int) ∧ jumps ([25,33] : List Int) = true ∧ ∃ l a b r, ([25,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e66488b8e607 : ¬ Clean ([6,7,15] : List Int) ∧ jumps ([6,7,15] : List Int) = true ∧ ∃ l a b r, ([6,7,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_44c55fa08ebd : ¬ Clean ([10,38,39,40,41] : List Int) ∧ jumps ([10,38,39,40,41] : List Int) = true ∧ ∃ l a b r, ([10,38,39,40,41] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ae214c995377 : ¬ Clean ([10,15,17] : List Int) ∧ jumps ([10,15,17] : List Int) = true ∧ ∃ l a b r, ([10,15,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6ccf6ee9fddb : ¬ Clean ([4,16] : List Int) ∧ jumps ([4,16] : List Int) = true ∧ ∃ l a b r, ([4,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d5ab259cc489 : ¬ Clean ([1,2,3,4,6,8] : List Int) ∧ jumps ([1,2,3,4,6,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8ba7a5f0dc63 : ¬ Clean ([1,2,3,7,8] : List Int) ∧ jumps ([1,2,3,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d129b1b82b6b : ¬ Clean ([23,25] : List Int) ∧ jumps ([23,25] : List Int) = true ∧ ∃ l a b r, ([23,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_17b19facbfe6 : ¬ Clean ([4,5,8,9,10] : List Int) ∧ jumps ([4,5,8,9,10] : List Int) = true ∧ ∃ l a b r, ([4,5,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8528038a12b8 : ¬ Clean ([4,5,9,10,11,12] : List Int) ∧ jumps ([4,5,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([4,5,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d0981aacdc66 : ¬ Clean ([3,9,10,11,12] : List Int) ∧ jumps ([3,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([3,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9ea2f5fe2a74 : ¬ Clean ([1,2,3,11,12,13,14,15,16] : List Int) ∧ jumps ([1,2,3,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c0cd5ed71aef : ¬ Clean ([7,9,10,11,12,13,14,15] : List Int) ∧ jumps ([7,9,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([7,9,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_25c6b1a9532f : ¬ Clean ([11,25,28] : List Int) ∧ jumps ([11,25,28] : List Int) = true ∧ ∃ l a b r, ([11,25,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_59456c4544f1 : ¬ Clean ([10,14,16,17] : List Int) ∧ jumps ([10,14,16,17] : List Int) = true ∧ ∃ l a b r, ([10,14,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4e1dcec02311 : ¬ Clean ([7,10,11,12,13] : List Int) ∧ jumps ([7,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([7,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_75a9dceea9a5 : ¬ Clean ([3,5,14] : List Int) ∧ jumps ([3,5,14] : List Int) = true ∧ ∃ l a b r, ([3,5,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_59399fe5729e : ¬ Clean ([1,2,3,6,8,9,10,12,13,14] : List Int) ∧ jumps ([1,2,3,6,8,9,10,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,8,9,10,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_519a696db97a : ¬ Clean ([1,3,4,8,9,10,11] : List Int) ∧ jumps ([1,3,4,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,3,4,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e99b89be3db3 : ¬ Clean ([37,61,62] : List Int) ∧ jumps ([37,61,62] : List Int) = true ∧ ∃ l a b r, ([37,61,62] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ef290330daed : ¬ Clean ([10,12,13] : List Int) ∧ jumps ([10,12,13] : List Int) = true ∧ ∃ l a b r, ([10,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_60c67c18530d : ¬ Clean ([3,7,11,14] : List Int) ∧ jumps ([3,7,11,14] : List Int) = true ∧ ∃ l a b r, ([3,7,11,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_10e4626bf3c1 : ¬ Clean ([1,2,3,5,13] : List Int) ∧ jumps ([1,2,3,5,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f2228d85383b : ¬ Clean ([1,6,7,9,15,23,24] : List Int) ∧ jumps ([1,6,7,9,15,23,24] : List Int) = true ∧ ∃ l a b r, ([1,6,7,9,15,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_68401f34c639 : ¬ Clean ([15,21] : List Int) ∧ jumps ([15,21] : List Int) = true ∧ ∃ l a b r, ([15,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d0e18874e657 : ¬ Clean ([3,4,5,10,11,13] : List Int) ∧ jumps ([3,4,5,10,11,13] : List Int) = true ∧ ∃ l a b r, ([3,4,5,10,11,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_25389c33a32f : ¬ Clean ([7,8,10,11,12] : List Int) ∧ jumps ([7,8,10,11,12] : List Int) = true ∧ ∃ l a b r, ([7,8,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_46697be2747e : ¬ Clean ([21,33,35] : List Int) ∧ jumps ([21,33,35] : List Int) = true ∧ ∃ l a b r, ([21,33,35] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c7a599771e62 : ¬ Clean ([21,22,24,25,26] : List Int) ∧ jumps ([21,22,24,25,26] : List Int) = true ∧ ∃ l a b r, ([21,22,24,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_85fa8e091b81 : ¬ Clean ([1,2,6,7] : List Int) ∧ jumps ([1,2,6,7] : List Int) = true ∧ ∃ l a b r, ([1,2,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f1a34fb51908 : ¬ Clean ([1,3,9,10] : List Int) ∧ jumps ([1,3,9,10] : List Int) = true ∧ ∃ l a b r, ([1,3,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f7fc04ec50e7 : ¬ Clean ([2,8,9] : List Int) ∧ jumps ([2,8,9] : List Int) = true ∧ ∃ l a b r, ([2,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5dd221fa7370 : ¬ Clean ([1,4,6,7] : List Int) ∧ jumps ([1,4,6,7] : List Int) = true ∧ ∃ l a b r, ([1,4,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_22e2558e56b9 : ¬ Clean ([13,14,16,17,18,19] : List Int) ∧ jumps ([13,14,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([13,14,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ddfc41dcefd0 : ¬ Clean ([1,2,3,6,8,9,10] : List Int) ∧ jumps ([1,2,3,6,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9b59c78f8956 : ¬ Clean ([11,16,17,18,19,20,21] : List Int) ∧ jumps ([11,16,17,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([11,16,17,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_e9f3bc262b40 : ¬ Clean ([4,5,5,6] : List Int) ∧ doubled ([4,5,5,6] : List Int) = true ∧ ∃ l r, ([4,5,5,6] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_54be3209687e : ¬ Clean ([2,5,7,11] : List Int) ∧ jumps ([2,5,7,11] : List Int) = true ∧ ∃ l a b r, ([2,5,7,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8443a280cf87 : ¬ Clean ([8,11,12,13] : List Int) ∧ jumps ([8,11,12,13] : List Int) = true ∧ ∃ l a b r, ([8,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d5495d29fd73 : ¬ Clean ([3,9,10,11] : List Int) ∧ jumps ([3,9,10,11] : List Int) = true ∧ ∃ l a b r, ([3,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_987c11eb76a4 : ¬ Clean ([2,13,14,15,16,17,18] : List Int) ∧ jumps ([2,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([2,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0b9432bde3cd : ¬ Clean ([3,7,8,9,10] : List Int) ∧ jumps ([3,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([3,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_81946cc71901 : ¬ Clean ([1,2,4,5,8,9,10,11,12,13,14,15] : List Int) ∧ jumps ([1,2,4,5,8,9,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,8,9,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_09028ac92363 : ¬ Clean ([7,8,17,18] : List Int) ∧ jumps ([7,8,17,18] : List Int) = true ∧ ∃ l a b r, ([7,8,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_22cb9b4975a6 : ¬ Clean ([10,13,14] : List Int) ∧ jumps ([10,13,14] : List Int) = true ∧ ∃ l a b r, ([10,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
/-- 31.9.2029 is not a Gregorian date: month 9 of 2029 has fewer than 31 days. -/
theorem date_2029_9_31 : ¬ greg 2029 9 31 ∧ monthDays 2029 9 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 29.2.1993 is not a Gregorian date: month 2 of 1993 has fewer than 29 days. -/
theorem date_1993_2_29 : ¬ greg 1993 2 29 ∧ monthDays 1993 2 < 29 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 29.2.2002 is not a Gregorian date: month 2 of 2002 has fewer than 29 days. -/
theorem date_2002_2_29 : ¬ greg 2002 2 29 ∧ monthDays 2002 2 < 29 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.4.2008 is not a Gregorian date: month 4 of 2008 has fewer than 31 days. -/
theorem date_2008_4_31 : ¬ greg 2008 4 31 ∧ monthDays 2008 4 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.11.2021 is not a Gregorian date: month 11 of 2021 has fewer than 31 days. -/
theorem date_2021_11_31 : ¬ greg 2021 11 31 ∧ monthDays 2021 11 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
end National.DefFI
