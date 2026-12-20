-- proof-id: pf-930d342b7ba2
import NatCore
import NatData
/-! Defect theorems for `cz` (check national, 17 Dec 2026): each exception of a national theorem in a
candidate class, with its witness. Statements are about the extracted labels / dates (see defects/cz.jsonl for spans). -/
namespace National.DefCZ
open National Juris
open scoped National.Data
set_option maxRecDepth 100000
set_option maxHeartbeats 0
set_option Elab.async false

theorem art_repeat_d14ea6330304 : ¬ Clean ([2,2] : List Int) ∧ doubled ([2,2] : List Int) = true ∧ ∃ l r, ([2,2] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_ec6b3f4ab3d9 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,18,18,18,18,19,20] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,18,18,18,18,19,20] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,18,18,18,18,19,20] : List Int) = l ++ (18 : Int) :: (18 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_9d216779a509 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,14,15,16,17,18,19,20,21,22,23] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,14,15,16,17,18,19,20,21,22,23] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,14,15,16,17,18,19,20,21,22,23] : List Int) = l ++ (14 : Int) :: (14 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_34d35c2102a8 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84] : List Int) = l ++ (18 : Int) :: (18 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_495d84d1ec7a : ¬ Clean ([18,18,18,18] : List Int) ∧ doubled ([18,18,18,18] : List Int) = true ∧ ∃ l r, ([18,18,18,18] : List Int) = l ++ (18 : Int) :: (18 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_f80f99e5ca27 : ¬ Clean ([1,2,3,4,4,5,5,5,6,6,6,7,7,8,9,10,11,12,13,14,15,16,16,17,17,18,19] : List Int) ∧ doubled ([1,2,3,4,4,5,5,5,6,6,6,7,7,8,9,10,11,12,13,14,15,16,16,17,17,18,19] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,5,5,5,6,6,6,7,7,8,9,10,11,12,13,14,15,16,16,17,17,18,19] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_9f789006b0cf : ¬ Clean ([1,2,3,4,4,5,5,5,6,7,8,8,9,9,9,10,11,12] : List Int) ∧ doubled ([1,2,3,4,4,5,5,5,6,7,8,8,9,9,9,10,11,12] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,5,5,5,6,7,8,8,9,9,9,10,11,12] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_f0ef4aab8a8f : ¬ Clean ([4,4] : List Int) ∧ doubled ([4,4] : List Int) = true ∧ ∃ l r, ([4,4] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_bdd191d98149 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) = l ++ (16 : Int) :: (16 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_a274786f26b1 : ¬ Clean ([1,2,3,4,5,6,6,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) ∧ doubled ([1,2,3,4,5,6,6,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,6,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_0a3c5063077b : ¬ Clean ([2,3,4,4] : List Int) ∧ doubled ([2,3,4,4] : List Int) = true ∧ ∃ l r, ([2,3,4,4] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_a1eb8a1b2058 : ¬ Clean ([15,15] : List Int) ∧ doubled ([15,15] : List Int) = true ∧ ∃ l r, ([15,15] : List Int) = l ++ (15 : Int) :: (15 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_8e65d070104c : ¬ Clean ([1,2,3,4,5,6,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) ∧ doubled ([1,2,3,4,5,6,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_0e159fe76ac3 : ¬ Clean ([4,16,16,22,27,27,27,27,27,27,28,29,30,49,60,60,61] : List Int) ∧ doubled ([4,16,16,22,27,27,27,27,27,27,28,29,30,49,60,60,61] : List Int) = true ∧ ∃ l r, ([4,16,16,22,27,27,27,27,27,27,28,29,30,49,60,60,61] : List Int) = l ++ (16 : Int) :: (16 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_be5e284a777e : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) = l ++ (16 : Int) :: (16 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_4965a91ebc54 : ¬ Clean ([1,2,3,4,5,6,6] : List Int) ∧ doubled ([1,2,3,4,5,6,6] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,6] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_bfacabcb3ac5 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,12,13,14] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,12,13,14] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,12,13,14] : List Int) = l ++ (12 : Int) :: (12 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_79dd4084a9f7 : ¬ Clean ([1,2,3,4,5,5] : List Int) ∧ doubled ([1,2,3,4,5,5] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,5] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_e0ca6cd26692 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29,30,31,32,33,34,36,37,38,40,41,42,43,44,45,46,47,48,49,50,51,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,165] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29,30,31,32,33,34,36,37,38,40,41,42,43,44,45,46,47,48,49,50,51,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,165] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29,30,31,32,33,34,36,37,38,40,41,42,43,44,45,46,47,48,49,50,51,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,165] : List Int) = l ++ (165 : Int) :: (165 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_bd125a3fb4af : ¬ Clean ([1,2,2,3] : List Int) ∧ doubled ([1,2,2,3] : List Int) = true ∧ ∃ l r, ([1,2,2,3] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_4b6fee7a7f51 : ¬ Clean ([58,63,63] : List Int) ∧ doubled ([58,63,63] : List Int) = true ∧ ∃ l r, ([58,63,63] : List Int) = l ++ (63 : Int) :: (63 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_a058b326f65e : ¬ Clean ([5,10,18,18] : List Int) ∧ doubled ([5,10,18,18] : List Int) = true ∧ ∃ l r, ([5,10,18,18] : List Int) = l ++ (18 : Int) :: (18 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_2e6cfab73dbd : ¬ Clean ([5,5] : List Int) ∧ doubled ([5,5] : List Int) = true ∧ ∃ l r, ([5,5] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_58c2e5f6e125 : ¬ Clean ([1,1,5,12,18] : List Int) ∧ doubled ([1,1,5,12,18] : List Int) = true ∧ ∃ l r, ([1,1,5,12,18] : List Int) = l ++ (1 : Int) :: (1 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_c98aa7b07acb : ¬ Clean ([1,1,1,8,8,10,11,11,11,11,11] : List Int) ∧ doubled ([1,1,1,8,8,10,11,11,11,11,11] : List Int) = true ∧ ∃ l r, ([1,1,1,8,8,10,11,11,11,11,11] : List Int) = l ++ (1 : Int) :: (1 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_408c13441f59 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56] : List Int) = l ++ (41 : Int) :: (41 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_07b0062ab39d : ¬ Clean ([1,1] : List Int) ∧ doubled ([1,1] : List Int) = true ∧ ∃ l r, ([1,1] : List Int) = l ++ (1 : Int) :: (1 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_0da39cf3c000 : ¬ Clean ([5,5,5] : List Int) ∧ doubled ([5,5,5] : List Int) = true ∧ ∃ l r, ([5,5,5] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_ff55e343b3e0 : ¬ Clean ([1,2,3,4,5,6,7,8,8,9] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,8,9] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,8,9] : List Int) = l ++ (8 : Int) :: (8 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_61ba71dfdd91 : ¬ Clean ([6,6] : List Int) ∧ doubled ([6,6] : List Int) = true ∧ ∃ l r, ([6,6] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_aa1c635ce7db : ¬ Clean ([1,2,3,3,4,5] : List Int) ∧ doubled ([1,2,3,3,4,5] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,5] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_9a435933ce4b : ¬ Clean ([3,3] : List Int) ∧ doubled ([3,3] : List Int) = true ∧ ∃ l r, ([3,3] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_5957fa2ffab6 : ¬ Clean ([3,3,4,8] : List Int) ∧ doubled ([3,3,4,8] : List Int) = true ∧ ∃ l r, ([3,3,4,8] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_d02bcbc0918d : ¬ Clean ([1,2,2,4,6] : List Int) ∧ doubled ([1,2,2,4,6] : List Int) = true ∧ ∃ l r, ([1,2,2,4,6] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_65d34672db7f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,16,17,18] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,16,17,18] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,16,17,18] : List Int) = l ++ (16 : Int) :: (16 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_438633a3fea3 : ¬ Clean ([1,2,3,4,6,6,7,8,9,10,11] : List Int) ∧ doubled ([1,2,3,4,6,6,7,8,9,10,11] : List Int) = true ∧ ∃ l r, ([1,2,3,4,6,6,7,8,9,10,11] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_4fbb504dc79d : ¬ Clean ([1,4] : List Int) ∧ jumps ([1,4] : List Int) = true ∧ ∃ l a b r, ([1,4] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8a8f3fd4d023 : ¬ Clean ([1,3,4,5,6] : List Int) ∧ jumps ([1,3,4,5,6] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1eab19c69b1d : ¬ Clean ([1,7] : List Int) ∧ jumps ([1,7] : List Int) = true ∧ ∃ l a b r, ([1,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_11a5c5ecd37f : ¬ Clean ([1,2,4,5] : List Int) ∧ jumps ([1,2,4,5] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e231e0bcf29f : ¬ Clean ([1,2,3,5] : List Int) ∧ jumps ([1,2,3,5] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9fbde5af7d1a : ¬ Clean ([1,3,4] : List Int) ∧ jumps ([1,3,4] : List Int) = true ∧ ∃ l a b r, ([1,3,4] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_002b8cb4749d : ¬ Clean ([1,2,4,5,6,7,8] : List Int) ∧ jumps ([1,2,4,5,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f1af194dc4d8 : ¬ Clean ([1,8] : List Int) ∧ jumps ([1,8] : List Int) = true ∧ ∃ l a b r, ([1,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_654c974c9054 : ¬ Clean ([1,2,2] : List Int) ∧ doubled ([1,2,2] : List Int) = true ∧ ∃ l r, ([1,2,2] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_7c819b16b9e2 : ¬ Clean ([1,2,3,5,6,7,8,9] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6f4f615b8abe : ¬ Clean ([1,2,3,5,6,7,8,9,10] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_210e1239fb8c : ¬ Clean ([1,3,4,5,6,7] : List Int) ∧ jumps ([1,3,4,5,6,7] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_3b23f278c704 : ¬ Clean ([3,3] : List Int) ∧ doubled ([3,3] : List Int) = true ∧ ∃ l r, ([3,3] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_499e81da9ee1 : ¬ Clean ([5,5] : List Int) ∧ doubled ([5,5] : List Int) = true ∧ ∃ l r, ([5,5] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_85edfe27704c : ¬ Clean ([1,3,4,5] : List Int) ∧ jumps ([1,3,4,5] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_791189e6fadc : ¬ Clean ([301,314,315,318] : List Int) ∧ jumps ([301,314,315,318] : List Int) = true ∧ ∃ l a b r, ([301,314,315,318] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6e93fa83932d : ¬ Clean ([1,7,11,16,19,24,28,29,33] : List Int) ∧ jumps ([1,7,11,16,19,24,28,29,33] : List Int) = true ∧ ∃ l a b r, ([1,7,11,16,19,24,28,29,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d40430729c70 : ¬ Clean ([1,3] : List Int) ∧ jumps ([1,3] : List Int) = true ∧ ∃ l a b r, ([1,3] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_594ce4a888d3 : ¬ Clean ([1,2,4] : List Int) ∧ jumps ([1,2,4] : List Int) = true ∧ ∃ l a b r, ([1,2,4] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9c9073854f2c : ¬ Clean ([1,4,5,6,8] : List Int) ∧ jumps ([1,4,5,6,8] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cbd578eb87ee : ¬ Clean ([2,8] : List Int) ∧ jumps ([2,8] : List Int) = true ∧ ∃ l a b r, ([2,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dec4ae5b72ec : ¬ Clean ([1,2,3,4,9,12] : List Int) ∧ jumps ([1,2,3,4,9,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,9,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c2ab1071a51d : ¬ Clean ([1,5,6,9,14] : List Int) ∧ jumps ([1,5,6,9,14] : List Int) = true ∧ ∃ l a b r, ([1,5,6,9,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_45d7891cbf08 : ¬ Clean ([2,4] : List Int) ∧ jumps ([2,4] : List Int) = true ∧ ∃ l a b r, ([2,4] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4153105efb66 : ¬ Clean ([1,4,8] : List Int) ∧ jumps ([1,4,8] : List Int) = true ∧ ∃ l a b r, ([1,4,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4cf936a89bd0 : ¬ Clean ([1,4,7,15,16] : List Int) ∧ jumps ([1,4,7,15,16] : List Int) = true ∧ ∃ l a b r, ([1,4,7,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_aa5f15a46f54 : ¬ Clean ([4,4,4] : List Int) ∧ doubled ([4,4,4] : List Int) = true ∧ ∃ l r, ([4,4,4] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_398610f9d8e7 : ¬ Clean ([1,6,7,8,9,10,11,12,13,14,15] : List Int) ∧ jumps ([1,6,7,8,9,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,6,7,8,9,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3e8454915ed0 : ¬ Clean ([1,5] : List Int) ∧ jumps ([1,5] : List Int) = true ∧ ∃ l a b r, ([1,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_03f84991956e : ¬ Clean ([1,6] : List Int) ∧ jumps ([1,6] : List Int) = true ∧ ∃ l a b r, ([1,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ad99c5c1ff9d : ¬ Clean ([1,2,3,4,5,6,8,9] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5232f6b53466 : ¬ Clean ([1,2,5,10,14,16,24,29,36,41,43,47,49,54,56,59,60,64,67,70,72,73,80,84,88,91] : List Int) ∧ jumps ([1,2,5,10,14,16,24,29,36,41,43,47,49,54,56,59,60,64,67,70,72,73,80,84,88,91] : List Int) = true ∧ ∃ l a b r, ([1,2,5,10,14,16,24,29,36,41,43,47,49,54,56,59,60,64,67,70,72,73,80,84,88,91] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_75185e8b2605 : ¬ Clean ([1,5,6,9,12] : List Int) ∧ jumps ([1,5,6,9,12] : List Int) = true ∧ ∃ l a b r, ([1,5,6,9,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fdb977361adf : ¬ Clean ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5c198eb59c30 : ¬ Clean ([1,3,7,10,11] : List Int) ∧ jumps ([1,3,7,10,11] : List Int) = true ∧ ∃ l a b r, ([1,3,7,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6cb51fda5cff : ¬ Clean ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7ce9664417a2 : ¬ Clean ([1,2,3,6,9,10,11,13] : List Int) ∧ jumps ([1,2,3,6,9,10,11,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,9,10,11,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_707e36ba3c47 : ¬ Clean ([1,4,5] : List Int) ∧ jumps ([1,4,5] : List Int) = true ∧ ∃ l a b r, ([1,4,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_339c7220ffac : ¬ Clean ([1,3,4,5,7,8,9,10,11,12,16] : List Int) ∧ jumps ([1,3,4,5,7,8,9,10,11,12,16] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,7,8,9,10,11,12,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_a24d7b7fe233 : ¬ Clean ([1,2,2,3,4,6,8] : List Int) ∧ doubled ([1,2,2,3,4,6,8] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,6,8] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_ca8f138b14a4 : ¬ Clean ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c7155816d938 : ¬ Clean ([1,2,3,8] : List Int) ∧ jumps ([1,2,3,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f5550bd77467 : ¬ Clean ([1,2,8,9] : List Int) ∧ jumps ([1,2,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cc1752014729 : ¬ Clean ([3,7] : List Int) ∧ jumps ([3,7] : List Int) = true ∧ ∃ l a b r, ([3,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_923c69e5379c : ¬ Clean ([1,3,4,9,10,11] : List Int) ∧ jumps ([1,3,4,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,3,4,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d5ab259cc489 : ¬ Clean ([1,2,3,4,6,8] : List Int) ∧ jumps ([1,2,3,4,6,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_30f5332b168b : ¬ Clean ([1,3,4,5,6,7,8,10,11,12,13] : List Int) ∧ jumps ([1,3,4,5,6,7,8,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_44b3d63f20aa : ¬ Clean ([1,3,7,8] : List Int) ∧ jumps ([1,3,7,8] : List Int) = true ∧ ∃ l a b r, ([1,3,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_493ede03002c : ¬ Clean ([3,5] : List Int) ∧ jumps ([3,5] : List Int) = true ∧ ∃ l a b r, ([3,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_caece2c99672 : ¬ Clean ([2,3,9] : List Int) ∧ jumps ([2,3,9] : List Int) = true ∧ ∃ l a b r, ([2,3,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_773dcb4f4b2c : ¬ Clean ([1,2,3,11] : List Int) ∧ jumps ([1,2,3,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0a169ab7c630 : ¬ Clean ([3,6,7] : List Int) ∧ jumps ([3,6,7] : List Int) = true ∧ ∃ l a b r, ([3,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3f4eafdcc92c : ¬ Clean ([1,2,3,5,6] : List Int) ∧ jumps ([1,2,3,5,6] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_36b0e8cdbded : ¬ Clean ([1,2,3,4,7,8,9,10,11] : List Int) ∧ jumps ([1,2,3,4,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3e2089587cf7 : ¬ Clean ([1,2,3,7,8,9,10] : List Int) ∧ jumps ([1,2,3,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_cbac1c9ed2fc : ¬ Clean ([2,2,11] : List Int) ∧ doubled ([2,2,11] : List Int) = true ∧ ∃ l r, ([2,2,11] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_3ba33cee6a65 : ¬ Clean ([10,12,13,14,15,16,17,19,20,21,22] : List Int) ∧ jumps ([10,12,13,14,15,16,17,19,20,21,22] : List Int) = true ∧ ∃ l a b r, ([10,12,13,14,15,16,17,19,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cb1f51af5a5f : ¬ Clean ([1,3,6] : List Int) ∧ jumps ([1,3,6] : List Int) = true ∧ ∃ l a b r, ([1,3,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_4e0ccf549a43 : ¬ Clean ([3,4,5,5,6] : List Int) ∧ doubled ([3,4,5,5,6] : List Int) = true ∧ ∃ l r, ([3,4,5,5,6] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_02873b2abc72 : ¬ Clean ([6,10,11,12,13,15,16,17,18] : List Int) ∧ jumps ([6,10,11,12,13,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([6,10,11,12,13,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e576e6c6d100 : ¬ Clean ([20,21,22,23,24,26] : List Int) ∧ jumps ([20,21,22,23,24,26] : List Int) = true ∧ ∃ l a b r, ([20,21,22,23,24,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c8e14ddea573 : ¬ Clean ([1,2,3,12] : List Int) ∧ jumps ([1,2,3,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_52033d9053a8 : ¬ Clean ([1,2,3,7,9,10,11,13,15,16,20] : List Int) ∧ jumps ([1,2,3,7,9,10,11,13,15,16,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,7,9,10,11,13,15,16,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_69d9dbfab61e : ¬ Clean ([1,9] : List Int) ∧ jumps ([1,9] : List Int) = true ∧ ∃ l a b r, ([1,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0bb4bc2df453 : ¬ Clean ([1,24] : List Int) ∧ jumps ([1,24] : List Int) = true ∧ ∃ l a b r, ([1,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ea29666fddf5 : ¬ Clean ([1,21] : List Int) ∧ jumps ([1,21] : List Int) = true ∧ ∃ l a b r, ([1,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_777f4e5b664e : ¬ Clean ([1,25] : List Int) ∧ jumps ([1,25] : List Int) = true ∧ ∃ l a b r, ([1,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_938f4cab90fd : ¬ Clean ([2,3,4,7] : List Int) ∧ jumps ([2,3,4,7] : List Int) = true ∧ ∃ l a b r, ([2,3,4,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e14cb77d534a : ¬ Clean ([4,7] : List Int) ∧ jumps ([4,7] : List Int) = true ∧ ∃ l a b r, ([4,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0eb45ed665af : ¬ Clean ([2,5] : List Int) ∧ jumps ([2,5] : List Int) = true ∧ ∃ l a b r, ([2,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4f6706e0e7fe : ¬ Clean ([1,5,6,10,16,19] : List Int) ∧ jumps ([1,5,6,10,16,19] : List Int) = true ∧ ∃ l a b r, ([1,5,6,10,16,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4c0b1a2c3109 : ¬ Clean ([1,3,4,5,6,7,8,9,10] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fb952fcc7f95 : ¬ Clean ([1,2,3,4,6,7,8,9] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a0cf3a8f9d6a : ¬ Clean ([1,2,3,5,6,7,8,9,10,11] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4af0c3739a8d : ¬ Clean ([1,3,4,7,8,10,11,12,13,14,17,18] : List Int) ∧ jumps ([1,3,4,7,8,10,11,12,13,14,17,18] : List Int) = true ∧ ∃ l a b r, ([1,3,4,7,8,10,11,12,13,14,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7bdde9a86b0d : ¬ Clean ([1,3,4,5,6,7,8,9,10,11,12,13,14,15] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_db81ea31c607 : ¬ Clean ([1,2,5,6,7,8,9,12] : List Int) ∧ jumps ([1,2,5,6,7,8,9,12] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,8,9,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ab2f5708ca05 : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_e55a440b85b0 : ¬ Clean ([1,2,2,3,4,5] : List Int) ∧ doubled ([1,2,2,3,4,5] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_1574792dbee3 : ¬ Clean ([1,2,2,2,2] : List Int) ∧ doubled ([1,2,2,2,2] : List Int) = true ∧ ∃ l r, ([1,2,2,2,2] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_43e98ca2e09b : ¬ Clean ([1,2,3,4,5,6,7,8,29] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cef8d9913aa5 : ¬ Clean ([1,2,3,47] : List Int) ∧ jumps ([1,2,3,47] : List Int) = true ∧ ∃ l a b r, ([1,2,3,47] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_d1d9856a2d34 : ¬ Clean ([1,2,3,3,4] : List Int) ∧ doubled ([1,2,3,3,4] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_1a409a12ec9e : ¬ Clean ([1,2,3,3,4,5,6,7] : List Int) ∧ doubled ([1,2,3,3,4,5,6,7] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,5,6,7] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_0ffb20301766 : ¬ Clean ([1,4,6] : List Int) ∧ jumps ([1,4,6] : List Int) = true ∧ ∃ l a b r, ([1,4,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_1539bd3244a7 : ¬ Clean ([1,3,3] : List Int) ∧ doubled ([1,3,3] : List Int) = true ∧ ∃ l r, ([1,3,3] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_03738b3acce0 : ¬ Clean ([2,3,4,6,7,11,12,13] : List Int) ∧ jumps ([2,3,4,6,7,11,12,13] : List Int) = true ∧ ∃ l a b r, ([2,3,4,6,7,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_624b2a5176cf : ¬ Clean ([2,4,8,11,12] : List Int) ∧ jumps ([2,4,8,11,12] : List Int) = true ∧ ∃ l a b r, ([2,4,8,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f00634ae2f33 : ¬ Clean ([1,2,3,4,5,6,8,9,12,14] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,12,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,12,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_d3365dd661cf : ¬ Clean ([2,2] : List Int) ∧ doubled ([2,2] : List Int) = true ∧ ∃ l r, ([2,2] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_6669d7a08767 : ¬ Clean ([1,3,4,5,6,7,8,9,10,11] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_c55ed1907efc : ¬ Clean ([1,2,3,4,4] : List Int) ∧ doubled ([1,2,3,4,4] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_ca3f13c4ccac : ¬ Clean ([1,2,3,4,5,6,8] : List Int) ∧ jumps ([1,2,3,4,5,6,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7f8c008ff702 : ¬ Clean ([2,6,11] : List Int) ∧ jumps ([2,6,11] : List Int) = true ∧ ∃ l a b r, ([2,6,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d55948b3376c : ¬ Clean ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_b69af6fba0de : ¬ Clean ([1,2,3,4,4,5,6,7,8,9,10] : List Int) ∧ doubled ([1,2,3,4,4,5,6,7,8,9,10] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,5,6,7,8,9,10] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_57b7bee899bb : ¬ Clean ([2,3,4,5,6,8] : List Int) ∧ jumps ([2,3,4,5,6,8] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6a52e09d312d : ¬ Clean ([2,5,6] : List Int) ∧ jumps ([2,5,6] : List Int) = true ∧ ∃ l a b r, ([2,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b920a923ffd8 : ¬ Clean ([2,3,7,8] : List Int) ∧ jumps ([2,3,7,8] : List Int) = true ∧ ∃ l a b r, ([2,3,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7b294471e553 : ¬ Clean ([1,2,3,5,6,7,8] : List Int) ∧ jumps ([1,2,3,5,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1b44c8274f1b : ¬ Clean ([1,4,5,6,7,10] : List Int) ∧ jumps ([1,4,5,6,7,10] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6,7,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_442a34734bc3 : ¬ Clean ([1,2,5,6,7] : List Int) ∧ jumps ([1,2,5,6,7] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e111e03417b5 : ¬ Clean ([1,2,3,6] : List Int) ∧ jumps ([1,2,3,6] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1da29c67f0fe : ¬ Clean ([1,2,10] : List Int) ∧ jumps ([1,2,10] : List Int) = true ∧ ∃ l a b r, ([1,2,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_845d8956bc28 : ¬ Clean ([1,2,3,4,5,6,10,11,12,13,14,15,16,17,18,19,20] : List Int) ∧ jumps ([1,2,3,4,5,6,10,11,12,13,14,15,16,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,10,11,12,13,14,15,16,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_02b223c67b4a : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_234c5b2566d7 : ¬ Clean ([1,2,3,4,5,9,10,11,12,13] : List Int) ∧ jumps ([1,2,3,4,5,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6f9a86522143 : ¬ Clean ([2,3,5,6,7,8,9,10,11,12,13,14,15] : List Int) ∧ jumps ([2,3,5,6,7,8,9,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([2,3,5,6,7,8,9,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_138b8d0a6ae0 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,25,26,27] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,25,26,27] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,25,26,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_a1208f0bc529 : ¬ Clean ([1,2,2,3,4,5,6,7] : List Int) ∧ doubled ([1,2,2,3,4,5,6,7] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6,7] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_b449d91843df : ¬ Clean ([1,2,3,4,5,7,8,9,10,11] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_963399ad0559 : ¬ Clean ([1,2,3,4,5,5,6] : List Int) ∧ doubled ([1,2,3,4,5,5,6] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,5,6] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_5133c0bc7fcd : ¬ Clean ([1,2,3,4,6,7] : List Int) ∧ jumps ([1,2,3,4,6,7] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_04eefd836eaa : ¬ Clean ([1,2,5,6,7,8,9] : List Int) ∧ jumps ([1,2,5,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fa87ec31fee9 : ¬ Clean ([1,2,3,4,6] : List Int) ∧ jumps ([1,2,3,4,6] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_fd459325c4bc : ¬ Clean ([2,2,3,4] : List Int) ∧ doubled ([2,2,3,4] : List Int) = true ∧ ∃ l r, ([2,2,3,4] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_3d4b27c8e887 : ¬ Clean ([1,3,5,7] : List Int) ∧ jumps ([1,3,5,7] : List Int) = true ∧ ∃ l a b r, ([1,3,5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_dbd1c620cf46 : ¬ Clean ([41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,86,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112] : List Int) ∧ doubled ([41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,86,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112] : List Int) = true ∧ ∃ l r, ([41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,86,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112] : List Int) = l ++ (86 : Int) :: (86 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_e550a2b876f4 : ¬ Clean ([24,25,26,27,28,29,30,32,33,34,35,37,38,39,40,41,42,43,44,45,46,47,48,49,51,52,53,54,55,56,57,58,59,60,61,62,63,64] : List Int) ∧ jumps ([24,25,26,27,28,29,30,32,33,34,35,37,38,39,40,41,42,43,44,45,46,47,48,49,51,52,53,54,55,56,57,58,59,60,61,62,63,64] : List Int) = true ∧ ∃ l a b r, ([24,25,26,27,28,29,30,32,33,34,35,37,38,39,40,41,42,43,44,45,46,47,48,49,51,52,53,54,55,56,57,58,59,60,61,62,63,64] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_916e79305e58 : ¬ Clean ([4,6,7] : List Int) ∧ jumps ([4,6,7] : List Int) = true ∧ ∃ l a b r, ([4,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_33634a78792b : ¬ Clean ([27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,82,83,84,85,86,87,88] : List Int) ∧ jumps ([27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,82,83,84,85,86,87,88] : List Int) = true ∧ ∃ l a b r, ([27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,82,83,84,85,86,87,88] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_58d8b816e685 : ¬ Clean ([118,119,120,121,122,123,124,125,126,127,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144] : List Int) ∧ jumps ([118,119,120,121,122,123,124,125,126,127,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144] : List Int) = true ∧ ∃ l a b r, ([118,119,120,121,122,123,124,125,126,127,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_354007da07b6 : ¬ Clean ([1,3,4,5,6,7,8,9,10,11,12,13] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_01afbb340ae8 : ¬ Clean ([1,7,9,11,12,13,14,17,18] : List Int) ∧ jumps ([1,7,9,11,12,13,14,17,18] : List Int) = true ∧ ∃ l a b r, ([1,7,9,11,12,13,14,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_431c465441d9 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_28bd4eeea0e4 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e85c02eda6cc : ¬ Clean ([1,2,3,4,5,6,7,21] : List Int) ∧ jumps ([1,2,3,4,5,6,7,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_2c837dcdbf5c : ¬ Clean ([1,2,3,4,5,6,7,7] : List Int) ∧ doubled ([1,2,3,4,5,6,7,7] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,7] : List Int) = l ++ (7 : Int) :: (7 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_83fbf542c3b8 : ¬ Clean ([1,2,12] : List Int) ∧ jumps ([1,2,12] : List Int) = true ∧ ∃ l a b r, ([1,2,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_05c16ac2ef3e : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,20] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,20] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,20] : List Int) = l ++ (20 : Int) :: (20 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_2e2fce24bc72 : ¬ Clean ([1,2,3,4,5,6,7,8,9,15,25] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,15,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,15,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1c026db22b0f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_65cec2690a80 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,23] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,23] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,23] : List Int) = l ++ (23 : Int) :: (23 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_0bd9fc0b446a : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,24] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_ed0b6c774790 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,26] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,26] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,26] : List Int) = l ++ (26 : Int) :: (26 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_74169e48c521 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,27] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,27] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e07aba5028d3 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,32] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,32] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8e782abca079 : ¬ Clean ([1,2,3,4,5,6,7,8,9,33] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,33] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f2a6f068a9df : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,37] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,37] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,37] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1e7a1dce52c8 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,38] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,38] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,38] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6c5dd4593d55 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_229688a0c591 : ¬ Clean ([1,2,3,3] : List Int) ∧ doubled ([1,2,3,3] : List Int) = true ∧ ∃ l r, ([1,2,3,3] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_85fa8e091b81 : ¬ Clean ([1,2,6,7] : List Int) ∧ jumps ([1,2,6,7] : List Int) = true ∧ ∃ l a b r, ([1,2,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b6abf577371a : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a72c2cb749a1 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_28f72ea92531 : ¬ Clean ([1,2,6] : List Int) ∧ jumps ([1,2,6] : List Int) = true ∧ ∃ l a b r, ([1,2,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5ee6de4b8056 : ¬ Clean ([1,2,3,4,5,6,7,29] : List Int) ∧ jumps ([1,2,3,4,5,6,7,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2d123a9fb62f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_6f08b532e17f : ¬ Clean ([1,2,3,4,5,5,7,8] : List Int) ∧ doubled ([1,2,3,4,5,5,7,8] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,5,7,8] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_dcaf830ef0b5 : ¬ Clean ([1,2,4,5,6] : List Int) ∧ jumps ([1,2,4,5,6] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_eeaaf7ba3321 : ¬ Clean ([1,2,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) ∧ jumps ([1,2,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) = true ∧ ∃ l a b r, ([1,2,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a3eedc7c4e7d : ¬ Clean ([1,2,7,8,9,10] : List Int) ∧ jumps ([1,2,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a0cfa4ae874e : ¬ Clean ([1,2,11] : List Int) ∧ jumps ([1,2,11] : List Int) = true ∧ ∃ l a b r, ([1,2,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0a936ea20e17 : ¬ Clean ([1,2,12,13] : List Int) ∧ jumps ([1,2,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_989842b80e61 : ¬ Clean ([1,2,3,14,15,16,17,18] : List Int) ∧ jumps ([1,2,3,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_280bed1dfc2c : ¬ Clean ([1,2,3,19,20] : List Int) ∧ jumps ([1,2,3,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_78d1a160a36e : ¬ Clean ([1,3,4,5,6,7,8,9,10,11,12] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_b9d0a5bdd890 : ¬ Clean ([1,2,3,4,5,6,6] : List Int) ∧ doubled ([1,2,3,4,5,6,6] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,6] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_a1c7a1b439de : ¬ Clean ([1,2,3,4,5,6,9] : List Int) ∧ jumps ([1,2,3,4,5,6,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f4f5e727bb83 : ¬ Clean ([1,2,3,4,5,6,10] : List Int) ∧ jumps ([1,2,3,4,5,6,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_032411250725 : ¬ Clean ([1,2,3,4,5,6,11] : List Int) ∧ jumps ([1,2,3,4,5,6,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bcdba1a14b78 : ¬ Clean ([1,2,3,4,5,6,12] : List Int) ∧ jumps ([1,2,3,4,5,6,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b9c058057bbf : ¬ Clean ([1,2,3,4,5,6,13] : List Int) ∧ jumps ([1,2,3,4,5,6,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7d711f2ca84d : ¬ Clean ([1,5,6,14] : List Int) ∧ jumps ([1,5,6,14] : List Int) = true ∧ ∃ l a b r, ([1,5,6,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8d9535fb03ee : ¬ Clean ([1,2,3,4,5,6,15] : List Int) ∧ jumps ([1,2,3,4,5,6,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bee393ca6d25 : ¬ Clean ([1,2,3,4,5,6,16] : List Int) ∧ jumps ([1,2,3,4,5,6,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_754be35b6fd3 : ¬ Clean ([1,5,6,17] : List Int) ∧ jumps ([1,5,6,17] : List Int) = true ∧ ∃ l a b r, ([1,5,6,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9a4364b79faf : ¬ Clean ([1,2,3,4,5,6,18] : List Int) ∧ jumps ([1,2,3,4,5,6,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1039cf6c3690 : ¬ Clean ([1,2,3,4,5,6,19] : List Int) ∧ jumps ([1,2,3,4,5,6,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d4a3a80f284a : ¬ Clean ([1,2,3,4,5,6,20] : List Int) ∧ jumps ([1,2,3,4,5,6,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bf288c839b50 : ¬ Clean ([1,2,3,4,5,6,21] : List Int) ∧ jumps ([1,2,3,4,5,6,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e63b0b2071a0 : ¬ Clean ([1,2,3,4,5,6,22] : List Int) ∧ jumps ([1,2,3,4,5,6,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a0df8925473a : ¬ Clean ([1,2,3,4,5,6,23] : List Int) ∧ jumps ([1,2,3,4,5,6,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3e5b82354847 : ¬ Clean ([1,2,3,4,5,6,24] : List Int) ∧ jumps ([1,2,3,4,5,6,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e30bb5e06fab : ¬ Clean ([1,2,3,4,5,6,25] : List Int) ∧ jumps ([1,2,3,4,5,6,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d0f16ba220e5 : ¬ Clean ([1,2,3,4,5,6,26] : List Int) ∧ jumps ([1,2,3,4,5,6,26] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_116ab892fb7a : ¬ Clean ([1,2,3,4,5,6,27] : List Int) ∧ jumps ([1,2,3,4,5,6,27] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_37aa30ae0afd : ¬ Clean ([1,2,3,4,5,6,28] : List Int) ∧ jumps ([1,2,3,4,5,6,28] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7ded435dd993 : ¬ Clean ([1,2,3,4,5,6,29] : List Int) ∧ jumps ([1,2,3,4,5,6,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b36f3815c6dd : ¬ Clean ([1,2,3,4,5,6,30] : List Int) ∧ jumps ([1,2,3,4,5,6,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d3b9da441d9e : ¬ Clean ([1,2,3,4,5,6,31] : List Int) ∧ jumps ([1,2,3,4,5,6,31] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e8e51e89906b : ¬ Clean ([1,2,3,4,5,6,32] : List Int) ∧ jumps ([1,2,3,4,5,6,32] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_12babd82c77d : ¬ Clean ([1,2,3,4,5,6,33] : List Int) ∧ jumps ([1,2,3,4,5,6,33] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d653f8cc8285 : ¬ Clean ([1,2,3,4,5,6,34] : List Int) ∧ jumps ([1,2,3,4,5,6,34] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_05ddf990de6b : ¬ Clean ([1,2,3,4,5,6,35] : List Int) ∧ jumps ([1,2,3,4,5,6,35] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,35] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_42d35e66de1a : ¬ Clean ([1,2,3,4,5,6,36] : List Int) ∧ jumps ([1,2,3,4,5,6,36] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,36] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7f49c82cc43d : ¬ Clean ([1,2,3,4,5,6,37] : List Int) ∧ jumps ([1,2,3,4,5,6,37] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,37] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_077c5c387de3 : ¬ Clean ([1,2,3,4,5,6,38] : List Int) ∧ jumps ([1,2,3,4,5,6,38] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,38] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c090c2471778 : ¬ Clean ([1,2,3,4,5,6,39] : List Int) ∧ jumps ([1,2,3,4,5,6,39] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8b3e096a81ce : ¬ Clean ([1,2,3,4,5,6,40] : List Int) ∧ jumps ([1,2,3,4,5,6,40] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,40] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e7fd6ff34e9d : ¬ Clean ([1,2,3,4,5,6,41] : List Int) ∧ jumps ([1,2,3,4,5,6,41] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,41] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cf68207e2006 : ¬ Clean ([1,2,3,4,5,6,42] : List Int) ∧ jumps ([1,2,3,4,5,6,42] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,42] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_59f72144a3ca : ¬ Clean ([1,2,3,4,5,6,43] : List Int) ∧ jumps ([1,2,3,4,5,6,43] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,43] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_172eec2480c9 : ¬ Clean ([1,2,3,4,5,6,44] : List Int) ∧ jumps ([1,2,3,4,5,6,44] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,44] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c36fb00d3d26 : ¬ Clean ([1,2,3,4,5,6,45] : List Int) ∧ jumps ([1,2,3,4,5,6,45] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0c18eb53253d : ¬ Clean ([1,2,3,4,5,6,46] : List Int) ∧ jumps ([1,2,3,4,5,6,46] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,46] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9b8d70d6ebfb : ¬ Clean ([1,2,3,4,5,6,47] : List Int) ∧ jumps ([1,2,3,4,5,6,47] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,47] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_63c565ac35c4 : ¬ Clean ([1,2,3,4,5,6,48] : List Int) ∧ jumps ([1,2,3,4,5,6,48] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,48] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e4d06ce5c26f : ¬ Clean ([1,2,3,4,5,6,49] : List Int) ∧ jumps ([1,2,3,4,5,6,49] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,49] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4b39616fcbcf : ¬ Clean ([1,2,3,4,5,6,50] : List Int) ∧ jumps ([1,2,3,4,5,6,50] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,50] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c6b953b479f4 : ¬ Clean ([1,2,3,4,5,6,51] : List Int) ∧ jumps ([1,2,3,4,5,6,51] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,51] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4607b403b739 : ¬ Clean ([1,2,3,4,5,6,52] : List Int) ∧ jumps ([1,2,3,4,5,6,52] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,52] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_db5b07a9e41e : ¬ Clean ([1,2,3,4,5,6,53] : List Int) ∧ jumps ([1,2,3,4,5,6,53] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,53] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6e6210bcee37 : ¬ Clean ([1,2,3,4,5,6,54] : List Int) ∧ jumps ([1,2,3,4,5,6,54] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,54] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0dd743de6a86 : ¬ Clean ([1,2,3,4,5,6,55] : List Int) ∧ jumps ([1,2,3,4,5,6,55] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,55] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dfb5d4caf0eb : ¬ Clean ([1,2,3,4,5,6,56] : List Int) ∧ jumps ([1,2,3,4,5,6,56] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,56] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_05382e4846f3 : ¬ Clean ([1,2,3,4,5,6,57] : List Int) ∧ jumps ([1,2,3,4,5,6,57] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,57] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8c26c1c23769 : ¬ Clean ([1,2,3,4,5,6,58] : List Int) ∧ jumps ([1,2,3,4,5,6,58] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,58] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a29bbc9a3697 : ¬ Clean ([1,2,3,4,5,6,59] : List Int) ∧ jumps ([1,2,3,4,5,6,59] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,59] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2672dcafb023 : ¬ Clean ([1,5,6] : List Int) ∧ jumps ([1,5,6] : List Int) = true ∧ ∃ l a b r, ([1,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f7b5639b19c1 : ¬ Clean ([1,2,3,4,5,23,24] : List Int) ∧ jumps ([1,2,3,4,5,23,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2b356c531264 : ¬ Clean ([196,197,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214,215] : List Int) ∧ jumps ([196,197,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214,215] : List Int) = true ∧ ∃ l a b r, ([196,197,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214,215] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dd21635a67fe : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,39,40] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,39,40] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,39,40] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e22001f1011f : ¬ Clean ([1,2,3,4,5,6,14] : List Int) ∧ jumps ([1,2,3,4,5,6,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_73ac037e5eba : ¬ Clean ([1,2,3,4,5,6,16,17] : List Int) ∧ jumps ([1,2,3,4,5,6,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_45c7d8003f31 : ¬ Clean ([1,2,3,4,5,6,17] : List Int) ∧ jumps ([1,2,3,4,5,6,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1b35c7de425c : ¬ Clean ([1,2,3,4,5,6,70] : List Int) ∧ jumps ([1,2,3,4,5,6,70] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,70] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2508fcd64fbc : ¬ Clean ([1,2,3,4,5,6,71] : List Int) ∧ jumps ([1,2,3,4,5,6,71] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,71] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bfbc9ec21235 : ¬ Clean ([1,2,3,4,5,6,72] : List Int) ∧ jumps ([1,2,3,4,5,6,72] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,72] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cc82faf7b42e : ¬ Clean ([1,2,3,4,5,6,73] : List Int) ∧ jumps ([1,2,3,4,5,6,73] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,73] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fa63608f4bed : ¬ Clean ([1,2,3,4,5,6,74] : List Int) ∧ jumps ([1,2,3,4,5,6,74] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,74] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d23e0781f1d5 : ¬ Clean ([1,2,3,4,5,6,75] : List Int) ∧ jumps ([1,2,3,4,5,6,75] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,75] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b79e971c8e43 : ¬ Clean ([1,2,3,4,5,6,76] : List Int) ∧ jumps ([1,2,3,4,5,6,76] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,76] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_64478d1b9648 : ¬ Clean ([1,2,3,4,5,6,77] : List Int) ∧ jumps ([1,2,3,4,5,6,77] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,77] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a19a55077e98 : ¬ Clean ([1,2,3,4,5,6,78] : List Int) ∧ jumps ([1,2,3,4,5,6,78] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,78] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_aea43b6b62c0 : ¬ Clean ([1,2,3,4,5,6,79] : List Int) ∧ jumps ([1,2,3,4,5,6,79] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,79] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9e7336306c2c : ¬ Clean ([1,2,3,4,5,6,80] : List Int) ∧ jumps ([1,2,3,4,5,6,80] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,80] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7412a28bff3b : ¬ Clean ([1,2,3,4,5,6,81] : List Int) ∧ jumps ([1,2,3,4,5,6,81] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,81] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4fa174004b65 : ¬ Clean ([1,2,3,4,5,6,82] : List Int) ∧ jumps ([1,2,3,4,5,6,82] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,82] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c22b75b70fd2 : ¬ Clean ([1,2,3,4,5,6,83] : List Int) ∧ jumps ([1,2,3,4,5,6,83] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,83] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e97d628bc1c2 : ¬ Clean ([1,2,3,4,5,6,84] : List Int) ∧ jumps ([1,2,3,4,5,6,84] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,84] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6afb199690a2 : ¬ Clean ([1,2,3,4,5,6,85] : List Int) ∧ jumps ([1,2,3,4,5,6,85] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,85] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ea90b5a80343 : ¬ Clean ([1,2,3,4,5,6,86] : List Int) ∧ jumps ([1,2,3,4,5,6,86] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,86] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_de53997761ae : ¬ Clean ([1,2,3,4,5,6,87] : List Int) ∧ jumps ([1,2,3,4,5,6,87] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,87] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_232c4a7de9aa : ¬ Clean ([1,2,3,4,5,6,88] : List Int) ∧ jumps ([1,2,3,4,5,6,88] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,88] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_eb8f47923cd3 : ¬ Clean ([1,2,3,4,5,6,89] : List Int) ∧ jumps ([1,2,3,4,5,6,89] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,89] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e72a1039c4a8 : ¬ Clean ([1,2,3,4,5,6,90] : List Int) ∧ jumps ([1,2,3,4,5,6,90] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,90] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6f224a6c1666 : ¬ Clean ([1,2,3,4,5,6,91] : List Int) ∧ jumps ([1,2,3,4,5,6,91] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,91] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_09c0546bfbe2 : ¬ Clean ([1,2,3,4,5,6,92] : List Int) ∧ jumps ([1,2,3,4,5,6,92] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,92] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c9f8bb6e1fbc : ¬ Clean ([1,2,3,4,5,6,93] : List Int) ∧ jumps ([1,2,3,4,5,6,93] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,93] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_46b1de103fff : ¬ Clean ([1,2,3,4,5,6,94] : List Int) ∧ jumps ([1,2,3,4,5,6,94] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,94] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6e4fb23ebd58 : ¬ Clean ([1,2,3,4,5,6,95] : List Int) ∧ jumps ([1,2,3,4,5,6,95] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,95] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cd20cec7dc55 : ¬ Clean ([1,2,3,4,5,6,96] : List Int) ∧ jumps ([1,2,3,4,5,6,96] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,96] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4f5c565d5cf6 : ¬ Clean ([1,2,3,4,5,6,97] : List Int) ∧ jumps ([1,2,3,4,5,6,97] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,97] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_378ec35cde19 : ¬ Clean ([1,2,3,4,5,6,98] : List Int) ∧ jumps ([1,2,3,4,5,6,98] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,98] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b8d9afde7bfd : ¬ Clean ([1,2,3,4,5,6,99] : List Int) ∧ jumps ([1,2,3,4,5,6,99] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,99] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_906c420b5df5 : ¬ Clean ([1,2,3,4,5,6,100] : List Int) ∧ jumps ([1,2,3,4,5,6,100] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,100] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f963a316dc66 : ¬ Clean ([1,2,3,4,5,6,101] : List Int) ∧ jumps ([1,2,3,4,5,6,101] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,101] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dae35329b812 : ¬ Clean ([1,2,3,4,5,6,102] : List Int) ∧ jumps ([1,2,3,4,5,6,102] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,102] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9803b6dfa839 : ¬ Clean ([1,2,3,4,5,6,103] : List Int) ∧ jumps ([1,2,3,4,5,6,103] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,103] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_51339cd8bc5d : ¬ Clean ([1,2,3,4,5,6,104] : List Int) ∧ jumps ([1,2,3,4,5,6,104] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,104] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f860f18b5117 : ¬ Clean ([1,2,3,4,5,6,105] : List Int) ∧ jumps ([1,2,3,4,5,6,105] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,105] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_591710291172 : ¬ Clean ([1,2,3,4,5,6,106] : List Int) ∧ jumps ([1,2,3,4,5,6,106] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,106] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cc93a95d633b : ¬ Clean ([1,2,3,4,5,6,107] : List Int) ∧ jumps ([1,2,3,4,5,6,107] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,107] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5c8ae171a7f7 : ¬ Clean ([1,2,3,4,5,6,108] : List Int) ∧ jumps ([1,2,3,4,5,6,108] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,108] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_147ba32f606c : ¬ Clean ([1,2,3,4,5,6,109] : List Int) ∧ jumps ([1,2,3,4,5,6,109] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,109] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9efec121155c : ¬ Clean ([1,2,3,4,5,6,110] : List Int) ∧ jumps ([1,2,3,4,5,6,110] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,110] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6c31997391cd : ¬ Clean ([1,2,3,4,5,6,111] : List Int) ∧ jumps ([1,2,3,4,5,6,111] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,111] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5c114d3fcaa7 : ¬ Clean ([1,2,3,4,5,6,112] : List Int) ∧ jumps ([1,2,3,4,5,6,112] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,112] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ae8f009c1fbd : ¬ Clean ([1,5,6,113] : List Int) ∧ jumps ([1,5,6,113] : List Int) = true ∧ ∃ l a b r, ([1,5,6,113] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e1b795122595 : ¬ Clean ([1,2,3,4,5,6,114] : List Int) ∧ jumps ([1,2,3,4,5,6,114] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,114] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0b9b41582368 : ¬ Clean ([1,2,3,4,5,6,115] : List Int) ∧ jumps ([1,2,3,4,5,6,115] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,115] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f65958dd5d88 : ¬ Clean ([1,5,6,116] : List Int) ∧ jumps ([1,5,6,116] : List Int) = true ∧ ∃ l a b r, ([1,5,6,116] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_980feb97ed15 : ¬ Clean ([1,2,3,4,5,6,117] : List Int) ∧ jumps ([1,2,3,4,5,6,117] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,117] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4ffdd011157e : ¬ Clean ([1,2,3,4,5,6,118] : List Int) ∧ jumps ([1,2,3,4,5,6,118] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,118] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a785d559f378 : ¬ Clean ([1,2,3,4,5,6,119] : List Int) ∧ jumps ([1,2,3,4,5,6,119] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,119] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c144c9f4d418 : ¬ Clean ([1,2,3,4,5,6,120] : List Int) ∧ jumps ([1,2,3,4,5,6,120] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,120] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dcdb1e67f177 : ¬ Clean ([1,2,3,4,5,6,121] : List Int) ∧ jumps ([1,2,3,4,5,6,121] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,121] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1a772cd4fcb1 : ¬ Clean ([1,2,3,4,5,6,122] : List Int) ∧ jumps ([1,2,3,4,5,6,122] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,122] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6b0d48ebd10d : ¬ Clean ([1,2,3,4,5,6,123] : List Int) ∧ jumps ([1,2,3,4,5,6,123] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,123] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4825908aaa95 : ¬ Clean ([1,2,3,4,5,6,124] : List Int) ∧ jumps ([1,2,3,4,5,6,124] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,124] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_66d87a067685 : ¬ Clean ([1,2,3,4,5,6,125] : List Int) ∧ jumps ([1,2,3,4,5,6,125] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,125] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d4ea0b483671 : ¬ Clean ([1,2,3,4,5,6,126] : List Int) ∧ jumps ([1,2,3,4,5,6,126] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,126] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1d7487ec0bf6 : ¬ Clean ([1,2,3,4,5,6,127] : List Int) ∧ jumps ([1,2,3,4,5,6,127] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,127] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a9a5803f7b3c : ¬ Clean ([1,2,3,4,5,6,128] : List Int) ∧ jumps ([1,2,3,4,5,6,128] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,128] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7e6a4531317c : ¬ Clean ([1,2,3,4,5,6,129] : List Int) ∧ jumps ([1,2,3,4,5,6,129] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,129] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_004d7598dc90 : ¬ Clean ([1,2,3,4,5,6,130] : List Int) ∧ jumps ([1,2,3,4,5,6,130] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,130] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_02d02de04866 : ¬ Clean ([1,2,3,4,5,6,131] : List Int) ∧ jumps ([1,2,3,4,5,6,131] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,131] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_498a63277078 : ¬ Clean ([1,2,3,4,5,6,132] : List Int) ∧ jumps ([1,2,3,4,5,6,132] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,132] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_34d5263ce8b0 : ¬ Clean ([1,2,3,4,5,6,133] : List Int) ∧ jumps ([1,2,3,4,5,6,133] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,133] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_75ab2079714b : ¬ Clean ([1,2,3,4,5,6,134] : List Int) ∧ jumps ([1,2,3,4,5,6,134] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,134] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_79aef7fad96b : ¬ Clean ([1,2,3,4,5,6,135] : List Int) ∧ jumps ([1,2,3,4,5,6,135] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,135] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ab4dd644bfb9 : ¬ Clean ([1,2,3,4,5,6,136] : List Int) ∧ jumps ([1,2,3,4,5,6,136] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,136] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2d0a8ce39f47 : ¬ Clean ([1,5,6,10] : List Int) ∧ jumps ([1,5,6,10] : List Int) = true ∧ ∃ l a b r, ([1,5,6,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c24a41a606ab : ¬ Clean ([1,3,4,6,7,8,9,10,11] : List Int) ∧ jumps ([1,3,4,6,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,3,4,6,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bc24ba6ee66e : ¬ Clean ([1,2,8] : List Int) ∧ jumps ([1,2,8] : List Int) = true ∧ ∃ l a b r, ([1,2,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1131f65acf12 : ¬ Clean ([1,5,6,106] : List Int) ∧ jumps ([1,5,6,106] : List Int) = true ∧ ∃ l a b r, ([1,5,6,106] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4529cf6f768a : ¬ Clean ([1,5,6,109] : List Int) ∧ jumps ([1,5,6,109] : List Int) = true ∧ ∃ l a b r, ([1,5,6,109] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7512baa0c616 : ¬ Clean ([1,2,3,4,5,6,113] : List Int) ∧ jumps ([1,2,3,4,5,6,113] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,113] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_77664e1f251d : ¬ Clean ([1,2,3,4,5,6,116] : List Int) ∧ jumps ([1,2,3,4,5,6,116] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,116] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_01a1a6d7e3e8 : ¬ Clean ([1,2,3,4,5,6,137] : List Int) ∧ jumps ([1,2,3,4,5,6,137] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,137] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d04877e974e5 : ¬ Clean ([1,2,3,4,5,6,138] : List Int) ∧ jumps ([1,2,3,4,5,6,138] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,138] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_441587029b4b : ¬ Clean ([1,2,3,4,5,6,139] : List Int) ∧ jumps ([1,2,3,4,5,6,139] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,139] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1cb8659286c6 : ¬ Clean ([1,2,3,4,5,6,140] : List Int) ∧ jumps ([1,2,3,4,5,6,140] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,140] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_92aef3000d8f : ¬ Clean ([1,2,3,4,5,6,141] : List Int) ∧ jumps ([1,2,3,4,5,6,141] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,141] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2e27dae9b488 : ¬ Clean ([1,2,3,4,5,6,142] : List Int) ∧ jumps ([1,2,3,4,5,6,142] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,142] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bd2b74d23aa9 : ¬ Clean ([1,2,3,4,5,6,143] : List Int) ∧ jumps ([1,2,3,4,5,6,143] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,143] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bedadbb9b496 : ¬ Clean ([1,2,3,4,5,6,145] : List Int) ∧ jumps ([1,2,3,4,5,6,145] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,145] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5212455ea9fa : ¬ Clean ([1,2,3,4,5,6,146] : List Int) ∧ jumps ([1,2,3,4,5,6,146] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,146] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e1a7cd166bff : ¬ Clean ([1,2,3,4,5,6,147] : List Int) ∧ jumps ([1,2,3,4,5,6,147] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,147] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_99dc339aa188 : ¬ Clean ([1,2,3,4,5,6,148] : List Int) ∧ jumps ([1,2,3,4,5,6,148] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,148] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_343327050d04 : ¬ Clean ([1,2,3,4,5,6,149] : List Int) ∧ jumps ([1,2,3,4,5,6,149] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,149] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3158e16323b6 : ¬ Clean ([1,2,3,4,33,34,35,36,37,38,39,40,41] : List Int) ∧ jumps ([1,2,3,4,33,34,35,36,37,38,39,40,41] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,33,34,35,36,37,38,39,40,41] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_06479cd64d0b : ¬ Clean ([1,2,3,4,5,7,8] : List Int) ∧ jumps ([1,2,3,4,5,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7d43549ac4b1 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,19] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_8c1ed83ba492 : ¬ Clean ([1,2,3,4,5,5,7] : List Int) ∧ doubled ([1,2,3,4,5,5,7] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,5,7] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_ebc9d871fc12 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,15] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_f9f63735c252 : ¬ Clean ([1,2,3,4,5,5] : List Int) ∧ doubled ([1,2,3,4,5,5] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,5] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_bfe000c5cbbb : ¬ Clean ([1,2,3,4,5,7] : List Int) ∧ jumps ([1,2,3,4,5,7] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_71459ff9cf2c : ¬ Clean ([1,5,8] : List Int) ∧ jumps ([1,5,8] : List Int) = true ∧ ∃ l a b r, ([1,5,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5eac3a5be78c : ¬ Clean ([1,2,3,4,5,9] : List Int) ∧ jumps ([1,2,3,4,5,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ccdd778ecce4 : ¬ Clean ([1,5,10] : List Int) ∧ jumps ([1,5,10] : List Int) = true ∧ ∃ l a b r, ([1,5,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_81cdc7eaec93 : ¬ Clean ([1,2,3,4,5,11] : List Int) ∧ jumps ([1,2,3,4,5,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dc181d74d9cb : ¬ Clean ([1,2,3,4,5,12] : List Int) ∧ jumps ([1,2,3,4,5,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d74ec2ddff26 : ¬ Clean ([1,2,3,4,5,13] : List Int) ∧ jumps ([1,2,3,4,5,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8f912745fb09 : ¬ Clean ([1,2,3,4,5,14] : List Int) ∧ jumps ([1,2,3,4,5,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_45b14b6cc42f : ¬ Clean ([1,5,15] : List Int) ∧ jumps ([1,5,15] : List Int) = true ∧ ∃ l a b r, ([1,5,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8feb8bdf9468 : ¬ Clean ([1,2,3,4,5,16] : List Int) ∧ jumps ([1,2,3,4,5,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8d31eb205371 : ¬ Clean ([1,2,3,4,5,18] : List Int) ∧ jumps ([1,2,3,4,5,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c09e45bba5f7 : ¬ Clean ([1,2,3,4,5,21] : List Int) ∧ jumps ([1,2,3,4,5,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_89069cfe9f7d : ¬ Clean ([1,2,3,4,5,22] : List Int) ∧ jumps ([1,2,3,4,5,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b9db70d1e338 : ¬ Clean ([1,2,3,4,5,23] : List Int) ∧ jumps ([1,2,3,4,5,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6a75985b1afb : ¬ Clean ([1,2,3,4,5,24] : List Int) ∧ jumps ([1,2,3,4,5,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ac3871f959be : ¬ Clean ([1,2,3,4,5,25] : List Int) ∧ jumps ([1,2,3,4,5,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2123c4a090aa : ¬ Clean ([1,2,3,4,5,26] : List Int) ∧ jumps ([1,2,3,4,5,26] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9f7aa6037ede : ¬ Clean ([1,2,3,4,5,27] : List Int) ∧ jumps ([1,2,3,4,5,27] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b7d7e66f58c6 : ¬ Clean ([1,2,3,4,5,28] : List Int) ∧ jumps ([1,2,3,4,5,28] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9fb2ba4df3f7 : ¬ Clean ([1,2,3,4,5,29] : List Int) ∧ jumps ([1,2,3,4,5,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7283c1f51cd5 : ¬ Clean ([1,2,3,4,5,30] : List Int) ∧ jumps ([1,2,3,4,5,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_87451688b465 : ¬ Clean ([1,2,3,4,5,31] : List Int) ∧ jumps ([1,2,3,4,5,31] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_46050b8bad18 : ¬ Clean ([1,2,3,4,5,32] : List Int) ∧ jumps ([1,2,3,4,5,32] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_741b2a6413c5 : ¬ Clean ([1,2,3,4,5,33] : List Int) ∧ jumps ([1,2,3,4,5,33] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c45e18757327 : ¬ Clean ([1,2,3,4,5,34] : List Int) ∧ jumps ([1,2,3,4,5,34] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3af770883fdc : ¬ Clean ([1,2,3,4,5,35] : List Int) ∧ jumps ([1,2,3,4,5,35] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,35] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5d4bcbc5f4ee : ¬ Clean ([1,2,3,4,5,36] : List Int) ∧ jumps ([1,2,3,4,5,36] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,36] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_496ee060e83a : ¬ Clean ([1,2,3,4,5,37] : List Int) ∧ jumps ([1,2,3,4,5,37] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,37] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1d107328da8c : ¬ Clean ([1,2,3,4,5,38] : List Int) ∧ jumps ([1,2,3,4,5,38] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,38] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cbb0a9887f8c : ¬ Clean ([1,2,3,4,5,39] : List Int) ∧ jumps ([1,2,3,4,5,39] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_eaab8c84a01a : ¬ Clean ([1,2,3,4,5,40] : List Int) ∧ jumps ([1,2,3,4,5,40] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,40] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fb76ab9917f9 : ¬ Clean ([1,2,3,4,5,41] : List Int) ∧ jumps ([1,2,3,4,5,41] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,41] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a23bb3d52a54 : ¬ Clean ([1,2,3,4,5,42] : List Int) ∧ jumps ([1,2,3,4,5,42] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,42] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_32b8cba48603 : ¬ Clean ([1,2,3,4,5,43] : List Int) ∧ jumps ([1,2,3,4,5,43] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,43] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3ecef16cb498 : ¬ Clean ([1,2,3,4,5,44] : List Int) ∧ jumps ([1,2,3,4,5,44] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,44] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_27199ada1143 : ¬ Clean ([1,2,3,4,5,45] : List Int) ∧ jumps ([1,2,3,4,5,45] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e919a58f5361 : ¬ Clean ([1,2,3,4,5,46] : List Int) ∧ jumps ([1,2,3,4,5,46] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,46] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3d20c87e8a8b : ¬ Clean ([1,2,3,4,5,47] : List Int) ∧ jumps ([1,2,3,4,5,47] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,47] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bb6d5302443d : ¬ Clean ([1,2,3,4,5,48] : List Int) ∧ jumps ([1,2,3,4,5,48] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,48] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b175157e00bd : ¬ Clean ([1,2,3,4,5,49] : List Int) ∧ jumps ([1,2,3,4,5,49] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,49] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_721ac6247b61 : ¬ Clean ([1,2,3,4,5,60] : List Int) ∧ jumps ([1,2,3,4,5,60] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,60] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_14c3616dba3f : ¬ Clean ([1,2,3,4,5,61] : List Int) ∧ jumps ([1,2,3,4,5,61] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,61] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_244a533f87a3 : ¬ Clean ([1,2,3,4,5,62] : List Int) ∧ jumps ([1,2,3,4,5,62] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,62] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_80ccb00889e4 : ¬ Clean ([1,2,3,4,5,63] : List Int) ∧ jumps ([1,2,3,4,5,63] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,63] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_461ebfe5b44e : ¬ Clean ([1,2,3,4,5,64] : List Int) ∧ jumps ([1,2,3,4,5,64] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,64] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d080887cbb0d : ¬ Clean ([1,2,3,4,5,65] : List Int) ∧ jumps ([1,2,3,4,5,65] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,65] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_96d464a12d21 : ¬ Clean ([1,2,3,4,5,66] : List Int) ∧ jumps ([1,2,3,4,5,66] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,66] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f94f63cf6c08 : ¬ Clean ([1,2,3,4,5,67] : List Int) ∧ jumps ([1,2,3,4,5,67] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,67] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_169117b07ff9 : ¬ Clean ([1,2,3,4,5,68] : List Int) ∧ jumps ([1,2,3,4,5,68] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,68] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ca83bbf5a6ea : ¬ Clean ([1,2,3,4,5,69] : List Int) ∧ jumps ([1,2,3,4,5,69] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,69] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c6276262dcaf : ¬ Clean ([1,2,3,4,5,70] : List Int) ∧ jumps ([1,2,3,4,5,70] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,70] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0e7de0ea28a5 : ¬ Clean ([1,2,3,4,5,71] : List Int) ∧ jumps ([1,2,3,4,5,71] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,71] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fde088c3bdd6 : ¬ Clean ([1,2,3,4,5,72] : List Int) ∧ jumps ([1,2,3,4,5,72] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,72] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_867e45f74f9b : ¬ Clean ([1,2,3,4,5,73] : List Int) ∧ jumps ([1,2,3,4,5,73] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,73] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1601169c9c5b : ¬ Clean ([1,2,3,4,5,74] : List Int) ∧ jumps ([1,2,3,4,5,74] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,74] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_89c15aa5f6a3 : ¬ Clean ([1,2,3,4,5,75] : List Int) ∧ jumps ([1,2,3,4,5,75] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,75] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1300a85a53dc : ¬ Clean ([1,2,3,4,5,76] : List Int) ∧ jumps ([1,2,3,4,5,76] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,76] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_535f57eb5676 : ¬ Clean ([1,2,3,4,5,77] : List Int) ∧ jumps ([1,2,3,4,5,77] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,77] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a5019e47fe81 : ¬ Clean ([1,2,3,4,5,78] : List Int) ∧ jumps ([1,2,3,4,5,78] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,78] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ee73d4948b3d : ¬ Clean ([1,2,3,4,5,79] : List Int) ∧ jumps ([1,2,3,4,5,79] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,79] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5e3efef1f293 : ¬ Clean ([1,2,3,4,5,80] : List Int) ∧ jumps ([1,2,3,4,5,80] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,80] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2c1d1f36ed2c : ¬ Clean ([1,2,3,4,5,81] : List Int) ∧ jumps ([1,2,3,4,5,81] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,81] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7f4c7e8bcef6 : ¬ Clean ([1,2,3,4,5,82] : List Int) ∧ jumps ([1,2,3,4,5,82] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,82] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2c8ae473694b : ¬ Clean ([1,2,3,4,5,83] : List Int) ∧ jumps ([1,2,3,4,5,83] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,83] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c3efa29f889d : ¬ Clean ([1,2,3,4,5,84] : List Int) ∧ jumps ([1,2,3,4,5,84] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,84] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_275369ba35d5 : ¬ Clean ([1,2,3,4,5,85] : List Int) ∧ jumps ([1,2,3,4,5,85] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,85] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_029a02c72557 : ¬ Clean ([1,2,3,4,5,86] : List Int) ∧ jumps ([1,2,3,4,5,86] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,86] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_acecab78d7f3 : ¬ Clean ([1,2,3,4,5,87] : List Int) ∧ jumps ([1,2,3,4,5,87] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,87] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c2f2798e8824 : ¬ Clean ([1,2,3,4,5,88] : List Int) ∧ jumps ([1,2,3,4,5,88] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,88] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6e869fc09775 : ¬ Clean ([1,2,3,4,5,89] : List Int) ∧ jumps ([1,2,3,4,5,89] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,89] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0043138da126 : ¬ Clean ([1,2,3,4,5,90] : List Int) ∧ jumps ([1,2,3,4,5,90] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,90] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_71e81b2fed7d : ¬ Clean ([1,2,3,4,5,91] : List Int) ∧ jumps ([1,2,3,4,5,91] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,91] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8baf84608131 : ¬ Clean ([1,2,3,4,5,92] : List Int) ∧ jumps ([1,2,3,4,5,92] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,92] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e9bf3b7ef340 : ¬ Clean ([1,2,3,4,5,93] : List Int) ∧ jumps ([1,2,3,4,5,93] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,93] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_32887555c33b : ¬ Clean ([1,2,3,4,5,94] : List Int) ∧ jumps ([1,2,3,4,5,94] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,94] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c8cae8424ead : ¬ Clean ([1,2,3,4,5,95] : List Int) ∧ jumps ([1,2,3,4,5,95] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,95] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_128b1bf21a47 : ¬ Clean ([1,2,3,4,5,96] : List Int) ∧ jumps ([1,2,3,4,5,96] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,96] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d595a622c55c : ¬ Clean ([1,2,3,4,5,97] : List Int) ∧ jumps ([1,2,3,4,5,97] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,97] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b333dc357603 : ¬ Clean ([1,2,3,4,5,98] : List Int) ∧ jumps ([1,2,3,4,5,98] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,98] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3cf7f3c7b3e1 : ¬ Clean ([1,2,3,4,5,99] : List Int) ∧ jumps ([1,2,3,4,5,99] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,99] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_469f3dbd8980 : ¬ Clean ([1,2,3,4,5,100] : List Int) ∧ jumps ([1,2,3,4,5,100] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,100] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1261ad30a651 : ¬ Clean ([1,2,3,4,5,101] : List Int) ∧ jumps ([1,2,3,4,5,101] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,101] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bdd2ede1cafd : ¬ Clean ([1,2,3,4,5,102] : List Int) ∧ jumps ([1,2,3,4,5,102] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,102] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_062325a5b2ad : ¬ Clean ([1,2,3,4,5,103] : List Int) ∧ jumps ([1,2,3,4,5,103] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,103] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9d006e994f2f : ¬ Clean ([1,2,3,4,5,104] : List Int) ∧ jumps ([1,2,3,4,5,104] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,104] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4bc9368d55d0 : ¬ Clean ([1,2,3,4,5,105] : List Int) ∧ jumps ([1,2,3,4,5,105] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,105] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b66c1d5c23c1 : ¬ Clean ([1,5,106] : List Int) ∧ jumps ([1,5,106] : List Int) = true ∧ ∃ l a b r, ([1,5,106] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0a23c931d92c : ¬ Clean ([1,2,3,4,5,107] : List Int) ∧ jumps ([1,2,3,4,5,107] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,107] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4f4d71a5c4c2 : ¬ Clean ([1,2,3,4,5,108] : List Int) ∧ jumps ([1,2,3,4,5,108] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,108] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a11551d8b58a : ¬ Clean ([1,5,109] : List Int) ∧ jumps ([1,5,109] : List Int) = true ∧ ∃ l a b r, ([1,5,109] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3d36cd52c380 : ¬ Clean ([1,2,3,4,5,110] : List Int) ∧ jumps ([1,2,3,4,5,110] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,110] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_25079defddad : ¬ Clean ([1,2,3,4,5,111] : List Int) ∧ jumps ([1,2,3,4,5,111] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,111] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_104cf24906fe : ¬ Clean ([1,2,3,4,5,112] : List Int) ∧ jumps ([1,2,3,4,5,112] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,112] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9c974b7afa1f : ¬ Clean ([1,2,3,4,5,113] : List Int) ∧ jumps ([1,2,3,4,5,113] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,113] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_18a2831f4163 : ¬ Clean ([1,2,3,4,5,114] : List Int) ∧ jumps ([1,2,3,4,5,114] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,114] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ebd43d5d2f0a : ¬ Clean ([1,2,3,4,5,115] : List Int) ∧ jumps ([1,2,3,4,5,115] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,115] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_71d0f6eae657 : ¬ Clean ([1,2,3,4,5,116] : List Int) ∧ jumps ([1,2,3,4,5,116] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,116] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_32a9d4cedaff : ¬ Clean ([1,2,3,4,5,117] : List Int) ∧ jumps ([1,2,3,4,5,117] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,117] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2169662ba8d0 : ¬ Clean ([1,2,3,4,5,118] : List Int) ∧ jumps ([1,2,3,4,5,118] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,118] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_65a0842ee252 : ¬ Clean ([1,2,3,4,5,119] : List Int) ∧ jumps ([1,2,3,4,5,119] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,119] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bf20dd4888b9 : ¬ Clean ([1,2,3,4,5,120] : List Int) ∧ jumps ([1,2,3,4,5,120] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,120] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5290df52c153 : ¬ Clean ([1,2,3,4,5,121] : List Int) ∧ jumps ([1,2,3,4,5,121] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,121] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_864457fdd229 : ¬ Clean ([1,2,3,4,5,122] : List Int) ∧ jumps ([1,2,3,4,5,122] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,122] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_24ee71ceffda : ¬ Clean ([1,2,3,4,5,123] : List Int) ∧ jumps ([1,2,3,4,5,123] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,123] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0318c76a85f9 : ¬ Clean ([1,2,3,4,5,124] : List Int) ∧ jumps ([1,2,3,4,5,124] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,124] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_101bed861a89 : ¬ Clean ([1,2,3,4,5,125] : List Int) ∧ jumps ([1,2,3,4,5,125] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,125] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_96c81887998f : ¬ Clean ([1,2,3,4,5,126] : List Int) ∧ jumps ([1,2,3,4,5,126] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,126] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4a1d06111677 : ¬ Clean ([1,2,3,4,5,127] : List Int) ∧ jumps ([1,2,3,4,5,127] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,127] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fa2579fdf500 : ¬ Clean ([1,2,3,4,5,128] : List Int) ∧ jumps ([1,2,3,4,5,128] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,128] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a4b24db2e7f3 : ¬ Clean ([1,2,3,4,5,129] : List Int) ∧ jumps ([1,2,3,4,5,129] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,129] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_118ce93f875b : ¬ Clean ([1,2,3,4,5,130] : List Int) ∧ jumps ([1,2,3,4,5,130] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,130] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_848ccfce8ecd : ¬ Clean ([1,2,3,4,5,131] : List Int) ∧ jumps ([1,2,3,4,5,131] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,131] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bbef21f6b81e : ¬ Clean ([1,2,3,4,5,132] : List Int) ∧ jumps ([1,2,3,4,5,132] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,132] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_10b93d4bd319 : ¬ Clean ([1,2,3,4,5,133] : List Int) ∧ jumps ([1,2,3,4,5,133] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,133] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_53a88cdefab1 : ¬ Clean ([1,2,3,4,5,134] : List Int) ∧ jumps ([1,2,3,4,5,134] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,134] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_55ab44a9b5d2 : ¬ Clean ([1,2,3,4,5,135] : List Int) ∧ jumps ([1,2,3,4,5,135] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,135] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_73759ee99700 : ¬ Clean ([1,2,3,4,5,136] : List Int) ∧ jumps ([1,2,3,4,5,136] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,136] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_266ecd2ef0d2 : ¬ Clean ([1,2,3,4,5,137] : List Int) ∧ jumps ([1,2,3,4,5,137] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,137] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_986f1b467c39 : ¬ Clean ([1,2,3,4,5,138] : List Int) ∧ jumps ([1,2,3,4,5,138] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,138] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b5306c7ec39d : ¬ Clean ([1,2,3,4,5,139] : List Int) ∧ jumps ([1,2,3,4,5,139] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,139] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3e0ad8ea9c5c : ¬ Clean ([1,2,3,4,5,140] : List Int) ∧ jumps ([1,2,3,4,5,140] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,140] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8d77e8565155 : ¬ Clean ([1,2,3,4,5,141] : List Int) ∧ jumps ([1,2,3,4,5,141] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,141] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_30a0f1c22517 : ¬ Clean ([1,2,3,4,5,142] : List Int) ∧ jumps ([1,2,3,4,5,142] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,142] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b6e1db4b7101 : ¬ Clean ([1,2,3,4,5,143] : List Int) ∧ jumps ([1,2,3,4,5,143] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,143] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8d125427beba : ¬ Clean ([1,2,3,4,5,144] : List Int) ∧ jumps ([1,2,3,4,5,144] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,144] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b0e6d8b7eecc : ¬ Clean ([1,2,3,4,5,145] : List Int) ∧ jumps ([1,2,3,4,5,145] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,145] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a1843cc14ec6 : ¬ Clean ([1,2,3,4,5,146] : List Int) ∧ jumps ([1,2,3,4,5,146] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,146] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a38b25d78583 : ¬ Clean ([1,2,3,4,5,147] : List Int) ∧ jumps ([1,2,3,4,5,147] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,147] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_eb7fba12188d : ¬ Clean ([1,2,3,4,5,148] : List Int) ∧ jumps ([1,2,3,4,5,148] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,148] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d6a8d3a5c107 : ¬ Clean ([1,2,3,4,5,149] : List Int) ∧ jumps ([1,2,3,4,5,149] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,149] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1f8e41b351ee : ¬ Clean ([1,2,3,4,5,8] : List Int) ∧ jumps ([1,2,3,4,5,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_822edcf644cc : ¬ Clean ([1,2,3,4,5,10] : List Int) ∧ jumps ([1,2,3,4,5,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1ef23eeea4ca : ¬ Clean ([1,2,3,4,5,19] : List Int) ∧ jumps ([1,2,3,4,5,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_78b171d3a691 : ¬ Clean ([1,2,3,4,5,20] : List Int) ∧ jumps ([1,2,3,4,5,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b1e5dc9d5aaa : ¬ Clean ([1,2,3,4,5,15] : List Int) ∧ jumps ([1,2,3,4,5,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9bd132af09d8 : ¬ Clean ([1,2,3,4,5,17] : List Int) ∧ jumps ([1,2,3,4,5,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_db7b52315b88 : ¬ Clean ([1,2,3,4,5,6,7,9,10,11,12,13] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c2d5cd8bb5fe : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0ee09906b843 : ¬ Clean ([1,3,4,8,9,11] : List Int) ∧ jumps ([1,3,4,8,9,11] : List Int) = true ∧ ∃ l a b r, ([1,3,4,8,9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_b4dac0f0bc26 : ¬ Clean ([1,2,3,4,4,5] : List Int) ∧ doubled ([1,2,3,4,4,5] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,5] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_6875e7cd932e : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,17,18,19,20] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_24a774967a53 : ¬ Clean ([1,5,64] : List Int) ∧ jumps ([1,5,64] : List Int) = true ∧ ∃ l a b r, ([1,5,64] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_efd65c7b3feb : ¬ Clean ([1,5,67] : List Int) ∧ jumps ([1,5,67] : List Int) = true ∧ ∃ l a b r, ([1,5,67] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b73ae98e340b : ¬ Clean ([1,2,3,4,5,106] : List Int) ∧ jumps ([1,2,3,4,5,106] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,106] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ee57124df585 : ¬ Clean ([1,2,3,4,5,109] : List Int) ∧ jumps ([1,2,3,4,5,109] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,109] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_88403a2948e7 : ¬ Clean ([2,3,5,6,7] : List Int) ∧ jumps ([2,3,5,6,7] : List Int) = true ∧ ∃ l a b r, ([2,3,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dcfb63ede76b : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_b542a7d8d040 : ¬ Clean ([1,2,2,2] : List Int) ∧ doubled ([1,2,2,2] : List Int) = true ∧ ∃ l r, ([1,2,2,2] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_04f7a13d95dd : ¬ Clean ([1,2,2,3,4] : List Int) ∧ doubled ([1,2,2,3,4] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_021be689653f : ¬ Clean ([1,2,3,4,5,11,12,13,14,15,16,17,18,19,20] : List Int) ∧ jumps ([1,2,3,4,5,11,12,13,14,15,16,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,11,12,13,14,15,16,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_20775886daf9 : ¬ Clean ([1,2,3,14] : List Int) ∧ jumps ([1,2,3,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_34371ea6235c : ¬ Clean ([1,2,3,5,6,7] : List Int) ∧ jumps ([1,2,3,5,6,7] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8bf24c60b419 : ¬ Clean ([1,5,62] : List Int) ∧ jumps ([1,5,62] : List Int) = true ∧ ∃ l a b r, ([1,5,62] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_10d77f4400ca : ¬ Clean ([1,5,65] : List Int) ∧ jumps ([1,5,65] : List Int) = true ∧ ∃ l a b r, ([1,5,65] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_530237f5c564 : ¬ Clean ([1,2,3,4,8,9] : List Int) ∧ jumps ([1,2,3,4,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2a731c7a3e8d : ¬ Clean ([1,2,3,4,10] : List Int) ∧ jumps ([1,2,3,4,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_245a32b5fbf4 : ¬ Clean ([1,2,3,4,5,6,7,12,13,14,15,16] : List Int) ∧ jumps ([1,2,3,4,5,6,7,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e11db5d883f8 : ¬ Clean ([1,2,3,4,5,6,9,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) ∧ jumps ([1,2,3,4,5,6,9,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,9,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_709d9f972ed6 : ¬ Clean ([1,2,3,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) ∧ jumps ([1,2,3,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) = true ∧ ∃ l a b r, ([1,2,3,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e17e8b182bb7 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,34,35,36,37,38,39,40,41,42] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,34,35,36,37,38,39,40,41,42] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,34,35,36,37,38,39,40,41,42] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bbd3a3beeb8f : ¬ Clean ([1,2,3,43,44,45,46,47] : List Int) ∧ jumps ([1,2,3,43,44,45,46,47] : List Int) = true ∧ ∃ l a b r, ([1,2,3,43,44,45,46,47] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_228473e9d801 : ¬ Clean ([1,2,2,3,4,5,6,7,8,9,10,11,12] : List Int) ∧ doubled ([1,2,2,3,4,5,6,7,8,9,10,11,12] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6,7,8,9,10,11,12] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_82b5dc25f31b : ¬ Clean ([1,2,3,13] : List Int) ∧ jumps ([1,2,3,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0860bddb723c : ¬ Clean ([1,2,14,15,16] : List Int) ∧ jumps ([1,2,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ffc0d506eff3 : ¬ Clean ([1,2,17] : List Int) ∧ jumps ([1,2,17] : List Int) = true ∧ ∃ l a b r, ([1,2,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8ef098e66618 : ¬ Clean ([1,2,3,18,19,20,21,22] : List Int) ∧ jumps ([1,2,3,18,19,20,21,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,18,19,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cf3a275ee2d8 : ¬ Clean ([1,2,3,4,12,13] : List Int) ∧ jumps ([1,2,3,4,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9dbae959dea6 : ¬ Clean ([1,2,15,16] : List Int) ∧ jumps ([1,2,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c55884d97f67 : ¬ Clean ([1,2,17,18] : List Int) ∧ jumps ([1,2,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_98ec36117297 : ¬ Clean ([1,2,19] : List Int) ∧ jumps ([1,2,19] : List Int) = true ∧ ∃ l a b r, ([1,2,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_262e8db2315c : ¬ Clean ([1,2,2,3] : List Int) ∧ doubled ([1,2,2,3] : List Int) = true ∧ ∃ l r, ([1,2,2,3] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_05483f7562a8 : ¬ Clean ([1,2,12,13,14] : List Int) ∧ jumps ([1,2,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4a6cc3925002 : ¬ Clean ([1,2,15] : List Int) ∧ jumps ([1,2,15] : List Int) = true ∧ ∃ l a b r, ([1,2,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ec17768ae3f9 : ¬ Clean ([1,2,3,4,16] : List Int) ∧ jumps ([1,2,3,4,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1ac07c54f6ed : ¬ Clean ([1,2,18,20] : List Int) ∧ jumps ([1,2,18,20] : List Int) = true ∧ ∃ l a b r, ([1,2,18,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d4976ef30d6a : ¬ Clean ([1,2,3,23] : List Int) ∧ jumps ([1,2,3,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_27ac26051b5f : ¬ Clean ([1,2,42] : List Int) ∧ jumps ([1,2,42] : List Int) = true ∧ ∃ l a b r, ([1,2,42] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c80c1e0a5181 : ¬ Clean ([1,2,43] : List Int) ∧ jumps ([1,2,43] : List Int) = true ∧ ∃ l a b r, ([1,2,43] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8b5cef44621a : ¬ Clean ([1,2,44,51,52] : List Int) ∧ jumps ([1,2,44,51,52] : List Int) = true ∧ ∃ l a b r, ([1,2,44,51,52] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3f46212fe941 : ¬ Clean ([1,2,3,53] : List Int) ∧ jumps ([1,2,3,53] : List Int) = true ∧ ∃ l a b r, ([1,2,3,53] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_18ecbd90c218 : ¬ Clean ([1,2,59] : List Int) ∧ jumps ([1,2,59] : List Int) = true ∧ ∃ l a b r, ([1,2,59] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8499e02856c0 : ¬ Clean ([1,2,60] : List Int) ∧ jumps ([1,2,60] : List Int) = true ∧ ∃ l a b r, ([1,2,60] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_39974ea013c3 : ¬ Clean ([1,2,3,61,62] : List Int) ∧ jumps ([1,2,3,61,62] : List Int) = true ∧ ∃ l a b r, ([1,2,3,61,62] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b59b61f2f750 : ¬ Clean ([1,2,63,64,65,66,67,68,71,72,73] : List Int) ∧ jumps ([1,2,63,64,65,66,67,68,71,72,73] : List Int) = true ∧ ∃ l a b r, ([1,2,63,64,65,66,67,68,71,72,73] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e06c9df2e3de : ¬ Clean ([1,2,71,72,73] : List Int) ∧ jumps ([1,2,71,72,73] : List Int) = true ∧ ∃ l a b r, ([1,2,71,72,73] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7dd65d325af0 : ¬ Clean ([1,2,90] : List Int) ∧ jumps ([1,2,90] : List Int) = true ∧ ∃ l a b r, ([1,2,90] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4ccebd002e67 : ¬ Clean ([1,2,5,6,7,8,9,10,11,12,13,14,15,16,17,31] : List Int) ∧ jumps ([1,2,5,6,7,8,9,10,11,12,13,14,15,16,17,31] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,8,9,10,11,12,13,14,15,16,17,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_26e8f4c26130 : ¬ Clean ([1,2,64,65,66] : List Int) ∧ jumps ([1,2,64,65,66] : List Int) = true ∧ ∃ l a b r, ([1,2,64,65,66] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_15016a941c8b : ¬ Clean ([1,2,67,68,69,70,71,72,73,74,75,76,81] : List Int) ∧ jumps ([1,2,67,68,69,70,71,72,73,74,75,76,81] : List Int) = true ∧ ∃ l a b r, ([1,2,67,68,69,70,71,72,73,74,75,76,81] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_b36f375d01f8 : ¬ Clean ([1,2,3,4,6,6,7,8] : List Int) ∧ doubled ([1,2,3,4,6,6,7,8] : List Int) = true ∧ ∃ l r, ([1,2,3,4,6,6,7,8] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_11ca18252f0f : ¬ Clean ([1,2,11,12,13] : List Int) ∧ jumps ([1,2,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_68eb0e0e6206 : ¬ Clean ([1,2,3,14,20] : List Int) ∧ jumps ([1,2,3,14,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,14,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_0e6d451c09cd : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,11,12,13,14,15] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,11,12,13,14,15] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,11,12,13,14,15] : List Int) = l ++ (11 : Int) :: (11 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_a0bffa7fe40d : ¬ Clean ([1,2,3,5,53] : List Int) ∧ jumps ([1,2,3,5,53] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,53] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f49908d65294 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b0717aa69d7b : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,26] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,26] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_8684dc813244 : ¬ Clean ([1,2,2,2,3,3,4] : List Int) ∧ doubled ([1,2,2,2,3,3,4] : List Int) = true ∧ ∃ l r, ([1,2,2,2,3,3,4] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_238175db0876 : ¬ Clean ([1,5,68] : List Int) ∧ jumps ([1,5,68] : List Int) = true ∧ ∃ l a b r, ([1,5,68] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e2737bb9cc83 : ¬ Clean ([1,5,71] : List Int) ∧ jumps ([1,5,71] : List Int) = true ∧ ∃ l a b r, ([1,5,71] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a191265d5e54 : ¬ Clean ([1,2,3,4,76,77,78,79,80] : List Int) ∧ jumps ([1,2,3,4,76,77,78,79,80] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,76,77,78,79,80] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9925b50c2140 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_37c9d9b83e7a : ¬ Clean ([1,2,3,4,5,9,10,11,12] : List Int) ∧ jumps ([1,2,3,4,5,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_47c3dfa5843d : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cc7f4616b9eb : ¬ Clean ([1,2,3,7] : List Int) ∧ jumps ([1,2,3,7] : List Int) = true ∧ ∃ l a b r, ([1,2,3,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2d1c18a39ad4 : ¬ Clean ([1,2,3,11,12,13] : List Int) ∧ jumps ([1,2,3,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fd21c4b3b61c : ¬ Clean ([1,2,14] : List Int) ∧ jumps ([1,2,14] : List Int) = true ∧ ∃ l a b r, ([1,2,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1c5e19a9cbba : ¬ Clean ([1,2,3,20,21,22,23,24] : List Int) ∧ jumps ([1,2,3,20,21,22,23,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,20,21,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_1b27c4fcca54 : ¬ Clean ([1,2,3,5,6,7,9,9,10,11,12,13,14] : List Int) ∧ doubled ([1,2,3,5,6,7,9,9,10,11,12,13,14] : List Int) = true ∧ ∃ l r, ([1,2,3,5,6,7,9,9,10,11,12,13,14] : List Int) = l ++ (9 : Int) :: (9 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_2f406e1e04e2 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_1ef3bc568e0a : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,10,11] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,10,11] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,10,11] : List Int) = l ++ (10 : Int) :: (10 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_ccafb077c3cf : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,56,57,58,59,60,61,62,63,64,65] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,56,57,58,59,60,61,62,63,64,65] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,56,57,58,59,60,61,62,63,64,65] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fff4aac3340d : ¬ Clean ([1,2,5] : List Int) ∧ jumps ([1,2,5] : List Int) = true ∧ ∃ l a b r, ([1,2,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_59289d039711 : ¬ Clean ([1,2,3,21,22] : List Int) ∧ jumps ([1,2,3,21,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8bdd304919b0 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_aa3c5fc56e50 : ¬ Clean ([1,2,3,4,5,6,7,8,9,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2a7969ba5a60 : ¬ Clean ([1,8,9,10,11,12,13,14] : List Int) ∧ jumps ([1,8,9,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,8,9,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_431211630444 : ¬ Clean ([1,2,162,163,164,165,166,167,168,169,171,172,173,174,175,176,177,178,179,180,181,182,183] : List Int) ∧ jumps ([1,2,162,163,164,165,166,167,168,169,171,172,173,174,175,176,177,178,179,180,181,182,183] : List Int) = true ∧ ∃ l a b r, ([1,2,162,163,164,165,166,167,168,169,171,172,173,174,175,176,177,178,179,180,181,182,183] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5cd6718361c8 : ¬ Clean ([1,2,3,4,5,6,7,9] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c243b5f55421 : ¬ Clean ([1,2,4,5,6,7,8,9] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f49d6e8ff544 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,14] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b071fca4149a : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6b4ef905ca01 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5340b6d8be19 : ¬ Clean ([1,2,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) ∧ jumps ([1,2,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a9a665c7339a : ¬ Clean ([1,2,3,4,76,77] : List Int) ∧ jumps ([1,2,3,4,76,77] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,76,77] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_27f0d7db0da6 : ¬ Clean ([1,2,3,3,4,5,6,7,8,9,10,11,12,13,14] : List Int) ∧ doubled ([1,2,3,3,4,5,6,7,8,9,10,11,12,13,14] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,5,6,7,8,9,10,11,12,13,14] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_bd5cb1c41728 : ¬ Clean ([1,2,2,3,4,5,6] : List Int) ∧ doubled ([1,2,2,3,4,5,6] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_87160efa30a7 : ¬ Clean ([1,2,3,4,5,6,7,8,9,9] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,9] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,9] : List Int) = l ++ (9 : Int) :: (9 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_dc5483d88f00 : ¬ Clean ([1,2,3,4,8] : List Int) ∧ jumps ([1,2,3,4,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ecd9ad1d5997 : ¬ Clean ([1,2,3,4,11] : List Int) ∧ jumps ([1,2,3,4,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_db4a1b879937 : ¬ Clean ([1,2,3,4,9] : List Int) ∧ jumps ([1,2,3,4,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1b80917f5314 : ¬ Clean ([1,2,7] : List Int) ∧ jumps ([1,2,7] : List Int) = true ∧ ∃ l a b r, ([1,2,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_346bdc447cfb : ¬ Clean ([1,2,3,9] : List Int) ∧ jumps ([1,2,3,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4323b96a8241 : ¬ Clean ([1,3,4,8] : List Int) ∧ jumps ([1,3,4,8] : List Int) = true ∧ ∃ l a b r, ([1,3,4,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_980d1c5d0829 : ¬ Clean ([1,2,9] : List Int) ∧ jumps ([1,2,9] : List Int) = true ∧ ∃ l a b r, ([1,2,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2e8a9e1d59e4 : ¬ Clean ([1,2,3,4,7] : List Int) ∧ jumps ([1,2,3,4,7] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3a54476868b1 : ¬ Clean ([1,2,3,10] : List Int) ∧ jumps ([1,2,3,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b90ab4e6d4b0 : ¬ Clean ([1,2,4,5,8] : List Int) ∧ jumps ([1,2,4,5,8] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6c6e45e6b04e : ¬ Clean ([1,2,3,4,14] : List Int) ∧ jumps ([1,2,3,4,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dfc51db7fe7b : ¬ Clean ([1,2,6,10] : List Int) ∧ jumps ([1,2,6,10] : List Int) = true ∧ ∃ l a b r, ([1,2,6,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_36163ef30ce5 : ¬ Clean ([1,2,3,4,5,6,7,8,11] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f78c6dc6f1b8 : ¬ Clean ([1,2,3,4,5,6,7,8,12] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c2a2c78fbdee : ¬ Clean ([1,2,3,4,5,6,7,8,13] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_e0c5af647047 : ¬ Clean ([1,2,3,4,4,4,5,6,7] : List Int) ∧ doubled ([1,2,3,4,4,4,5,6,7] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,4,5,6,7] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_8d97c07f466f : ¬ Clean ([1,2,64,65,66,67,68] : List Int) ∧ jumps ([1,2,64,65,66,67,68] : List Int) = true ∧ ∃ l a b r, ([1,2,64,65,66,67,68] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6490f57b02a9 : ¬ Clean ([1,2,3,4,5,6,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131] : List Int) ∧ jumps ([1,2,3,4,5,6,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_37df1e55fca2 : ¬ Clean ([1,2,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79] : List Int) ∧ jumps ([1,2,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79] : List Int) = true ∧ ∃ l a b r, ([1,2,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7c0ab9302218 : ¬ Clean ([1,2,3,4,65] : List Int) ∧ jumps ([1,2,3,4,65] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,65] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c8185fd46dfd : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36,37,38,57,58,59,60] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36,37,38,57,58,59,60] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36,37,38,57,58,59,60] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fe1124b5ee0f : ¬ Clean ([2,4,6] : List Int) ∧ jumps ([2,4,6] : List Int) = true ∧ ∃ l a b r, ([2,4,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0971a22ebeab : ¬ Clean ([1,2,3,4,5,6,7,9,10,11,17,18,19,20,21,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,48,49,50,51,52,53,54,55,56,57,58,59,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,80,81,82,83,84,85,86,87,88,89,90,92,93,94,95,96,97,98,99,100,101,102] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11,17,18,19,20,21,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,48,49,50,51,52,53,54,55,56,57,58,59,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,80,81,82,83,84,85,86,87,88,89,90,92,93,94,95,96,97,98,99,100,101,102] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11,17,18,19,20,21,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,48,49,50,51,52,53,54,55,56,57,58,59,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,80,81,82,83,84,85,86,87,88,89,90,92,93,94,95,96,97,98,99,100,101,102] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7bbdfd700286 : ¬ Clean ([1,5,6,7,8] : List Int) ∧ jumps ([1,5,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,5,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6bd0f9f35db4 : ¬ Clean ([1,2,4,5,6,7] : List Int) ∧ jumps ([1,2,4,5,6,7] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_71c2e845876d : ¬ Clean ([1,2,3,4,5,8,9,10,11] : List Int) ∧ jumps ([1,2,3,4,5,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f39db8198a4b : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_b26b3f671a4e : ¬ Clean ([1,2,2,4,5,6] : List Int) ∧ doubled ([1,2,2,4,5,6] : List Int) = true ∧ ∃ l r, ([1,2,2,4,5,6] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_9b4c1d41028b : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_b79bece98bd2 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106] : List Int) = l ++ (55 : Int) :: (55 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_620cef914917 : ¬ Clean ([2,3,4,6,8,9,11,12,13] : List Int) ∧ jumps ([2,3,4,6,8,9,11,12,13] : List Int) = true ∧ ∃ l a b r, ([2,3,4,6,8,9,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a3347e14b5cc : ¬ Clean ([1,2,9,10,11] : List Int) ∧ jumps ([1,2,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_09cc1eb2d494 : ¬ Clean ([1,2,3,6,7] : List Int) ∧ jumps ([1,2,3,6,7] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f193e080568e : ¬ Clean ([128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,170,172,173,174,175,176,177,178,179,181,182,183,184,185,187,188,189,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,212,213,214,215,216,217,218,219,220,221,222,223,224,225,226,227,228,229,230,231,232,233,234,235,236,237,238,239,240,241,242,243,244,245] : List Int) ∧ jumps ([128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,170,172,173,174,175,176,177,178,179,181,182,183,184,185,187,188,189,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,212,213,214,215,216,217,218,219,220,221,222,223,224,225,226,227,228,229,230,231,232,233,234,235,236,237,238,239,240,241,242,243,244,245] : List Int) = true ∧ ∃ l a b r, ([128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,170,172,173,174,175,176,177,178,179,181,182,183,184,185,187,188,189,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,212,213,214,215,216,217,218,219,220,221,222,223,224,225,226,227,228,229,230,231,232,233,234,235,236,237,238,239,240,241,242,243,244,245] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_7c3ee88c15c7 : ¬ Clean ([1,2,3,3,4,5] : List Int) ∧ doubled ([1,2,3,3,4,5] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,5] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_69c9674f329d : ¬ Clean ([1,2,8,9,10,11,12] : List Int) ∧ jumps ([1,2,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_ab767ad66f3c : ¬ Clean ([1,2,3,5,6,7,9,9,10,11] : List Int) ∧ doubled ([1,2,3,5,6,7,9,9,10,11] : List Int) = true ∧ ∃ l r, ([1,2,3,5,6,7,9,9,10,11] : List Int) = l ++ (9 : Int) :: (9 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_d1b0c6ce0cbe : ¬ Clean ([1,2,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191] : List Int) ∧ jumps ([1,2,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191] : List Int) = true ∧ ∃ l a b r, ([1,2,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2f9184da7020 : ¬ Clean ([1,2,3,4,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58] : List Int) ∧ jumps ([1,2,3,4,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_79736a865290 : ¬ Clean ([87,88,89,90,91,92,93,94,94] : List Int) ∧ doubled ([87,88,89,90,91,92,93,94,94] : List Int) = true ∧ ∃ l r, ([87,88,89,90,91,92,93,94,94] : List Int) = l ++ (94 : Int) :: (94 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_6145bee7cc91 : ¬ Clean ([1,2,3,4,5,67,68,69,70,71,72,73,74] : List Int) ∧ jumps ([1,2,3,4,5,67,68,69,70,71,72,73,74] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,67,68,69,70,71,72,73,74] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d42762dbcaa5 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d27c4c802622 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36,37,38,39,40,41,42,43,44,46,47,50,53,55,56,57,59,60,61,64,65,66,68,69,70,71,72,74,75,76] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36,37,38,39,40,41,42,43,44,46,47,50,53,55,56,57,59,60,61,64,65,66,68,69,70,71,72,74,75,76] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36,37,38,39,40,41,42,43,44,46,47,50,53,55,56,57,59,60,61,64,65,66,68,69,70,71,72,74,75,76] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cbc48825d722 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,15,16] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5ac6c79ab080 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,78,79,80,81,82,83,84] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,78,79,80,81,82,83,84] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,78,79,80,81,82,83,84] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_96ab7feea6f3 : ¬ Clean ([1,2,3,7,12,13,14,15,16,17,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58] : List Int) ∧ jumps ([1,2,3,7,12,13,14,15,16,17,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58] : List Int) = true ∧ ∃ l a b r, ([1,2,3,7,12,13,14,15,16,17,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3af285dfeab8 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_df8b1e6dfd64 : ¬ Clean ([1,2,3,14,15,16,17] : List Int) ∧ jumps ([1,2,3,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c6db408e78fe : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_28ffb72a2d56 : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4f31ad8161ae : ¬ Clean ([1,2,5,6,7,8] : List Int) ∧ jumps ([1,2,5,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_05a44f7e998b : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,39,40,41,42,43] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,39,40,41,42,43] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,39,40,41,42,43] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0a3b4ed603df : ¬ Clean ([1,53,54] : List Int) ∧ jumps ([1,53,54] : List Int) = true ∧ ∃ l a b r, ([1,53,54] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_431586845c4a : ¬ Clean ([1,2,3,5,7,8,9,11,13,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,47,48,49,50,53,54,55,58,59,61,62,63,64,65,66,67,69] : List Int) ∧ jumps ([1,2,3,5,7,8,9,11,13,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,47,48,49,50,53,54,55,58,59,61,62,63,64,65,66,67,69] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,7,8,9,11,13,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,47,48,49,50,53,54,55,58,59,61,62,63,64,65,66,67,69] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_96ec61819475 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9d58334da97c : ¬ Clean ([1,3,4,5,6,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,76,78,80] : List Int) ∧ jumps ([1,3,4,5,6,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,76,78,80] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,76,78,80] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_03957d3f024c : ¬ Clean ([4,20] : List Int) ∧ jumps ([4,20] : List Int) = true ∧ ∃ l a b r, ([4,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2569e4a04190 : ¬ Clean ([1,2,3,14,15,16,17,18,19,20,21,22] : List Int) ∧ jumps ([1,2,3,14,15,16,17,18,19,20,21,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,14,15,16,17,18,19,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2faed720f396 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,14] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6a1eda00f669 : ¬ Clean ([1,20] : List Int) ∧ jumps ([1,20] : List Int) = true ∧ ∃ l a b r, ([1,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c1f2d4738306 : ¬ Clean ([1,2,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49] : List Int) ∧ jumps ([1,2,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49] : List Int) = true ∧ ∃ l a b r, ([1,2,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f0329e475bb8 : ¬ Clean ([1,2,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105] : List Int) ∧ jumps ([1,2,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105] : List Int) = true ∧ ∃ l a b r, ([1,2,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bb706f9872dd : ¬ Clean ([1,2,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149] : List Int) ∧ jumps ([1,2,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149] : List Int) = true ∧ ∃ l a b r, ([1,2,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_32ea55eb041c : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,18,19,20] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6d9f7032e286 : ¬ Clean ([1,2,3,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) ∧ jumps ([1,2,3,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) = true ∧ ∃ l a b r, ([1,2,3,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_41815b766e1b : ¬ Clean ([1,2,3,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62] : List Int) ∧ jumps ([1,2,3,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62] : List Int) = true ∧ ∃ l a b r, ([1,2,3,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_b9ac7c01c56d : ¬ Clean ([1,2,2,4] : List Int) ∧ doubled ([1,2,2,4] : List Int) = true ∧ ∃ l r, ([1,2,2,4] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_0c47b3b43919 : ¬ Clean ([1,6,7,9,10,11,12,16,17,18,19,20,21,22,23,24,25,26,27,28,29,38,39] : List Int) ∧ jumps ([1,6,7,9,10,11,12,16,17,18,19,20,21,22,23,24,25,26,27,28,29,38,39] : List Int) = true ∧ ∃ l a b r, ([1,6,7,9,10,11,12,16,17,18,19,20,21,22,23,24,25,26,27,28,29,38,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7633950595e1 : ¬ Clean ([1,3,6,9,10] : List Int) ∧ jumps ([1,3,6,9,10] : List Int) = true ∧ ∃ l a b r, ([1,3,6,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ce51a7ef1ef1 : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12,13] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c8ff24ee6033 : ¬ Clean ([1,2,3,4,11,12,13,14,15,16,17,18,19,20,21] : List Int) ∧ jumps ([1,2,3,4,11,12,13,14,15,16,17,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,11,12,13,14,15,16,17,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_12534d05a61d : ¬ Clean ([1,2,3,4,5,6,6,7,8,9] : List Int) ∧ doubled ([1,2,3,4,5,6,6,7,8,9] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,6,7,8,9] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_ca16aa050b4a : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,22,23,24,25] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,22,23,24,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,22,23,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_12f8aa2ccfde : ¬ Clean ([2,5,6,7,8,13,17,18,19,21,22,23,24,27,29,35,36,37,38,39,40,41,43,44,46,54,56,57,58,63,64,65,67,68,70,71,72,73,75,76,77,78,79,80,81,84,85,86,87,88,89,90,91,92,93,94,98,99,100,101,103,104,105,106,107,108,109,110,111,113,116,118,119,120,123,125,126,127,130,133,134,135,136,137,138,139,140,141,145,146,149,150,151,152,154,155] : List Int) ∧ jumps ([2,5,6,7,8,13,17,18,19,21,22,23,24,27,29,35,36,37,38,39,40,41,43,44,46,54,56,57,58,63,64,65,67,68,70,71,72,73,75,76,77,78,79,80,81,84,85,86,87,88,89,90,91,92,93,94,98,99,100,101,103,104,105,106,107,108,109,110,111,113,116,118,119,120,123,125,126,127,130,133,134,135,136,137,138,139,140,141,145,146,149,150,151,152,154,155] : List Int) = true ∧ ∃ l a b r, ([2,5,6,7,8,13,17,18,19,21,22,23,24,27,29,35,36,37,38,39,40,41,43,44,46,54,56,57,58,63,64,65,67,68,70,71,72,73,75,76,77,78,79,80,81,84,85,86,87,88,89,90,91,92,93,94,98,99,100,101,103,104,105,106,107,108,109,110,111,113,116,118,119,120,123,125,126,127,130,133,134,135,136,137,138,139,140,141,145,146,149,150,151,152,154,155] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_41dc0b839529 : ¬ Clean ([1,2,3,156] : List Int) ∧ jumps ([1,2,3,156] : List Int) = true ∧ ∃ l a b r, ([1,2,3,156] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e96f7b2f231f : ¬ Clean ([1,2,5,6,7,8,10] : List Int) ∧ jumps ([1,2,5,6,7,8,10] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,8,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_37b1ff018f75 : ¬ Clean ([1,3,4,6,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,32,33,34,35,36,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55] : List Int) ∧ jumps ([1,3,4,6,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,32,33,34,35,36,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55] : List Int) = true ∧ ∃ l a b r, ([1,3,4,6,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,32,33,34,35,36,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_91debe5cde04 : ¬ Clean ([8,11,12] : List Int) ∧ jumps ([8,11,12] : List Int) = true ∧ ∃ l a b r, ([8,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ca0f0cde0bda : ¬ Clean ([19,20,27,28] : List Int) ∧ jumps ([19,20,27,28] : List Int) = true ∧ ∃ l a b r, ([19,20,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2a9c10d07a6c : ¬ Clean ([1,4,55] : List Int) ∧ jumps ([1,4,55] : List Int) = true ∧ ∃ l a b r, ([1,4,55] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a351b02c1198 : ¬ Clean ([31,50,51] : List Int) ∧ jumps ([31,50,51] : List Int) = true ∧ ∃ l a b r, ([31,50,51] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4f7fe796dfb6 : ¬ Clean ([1,8,9] : List Int) ∧ jumps ([1,8,9] : List Int) = true ∧ ∃ l a b r, ([1,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_923caac27476 : ¬ Clean ([1,4,5,6] : List Int) ∧ jumps ([1,4,5,6] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5e0e2bf96d43 : ¬ Clean ([1,2,3,20,21,22,23] : List Int) ∧ jumps ([1,2,3,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bea95b6e2aad : ¬ Clean ([1,2,3,4,5,7,8,9,11,12,13,15,16,17,18,24,26,27,28,29] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,11,12,13,15,16,17,18,24,26,27,28,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,11,12,13,15,16,17,18,24,26,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7e326c3e66ed : ¬ Clean ([1,2,3,4,66] : List Int) ∧ jumps ([1,2,3,4,66] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,66] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8c5198aaee7a : ¬ Clean ([1,2,6,7,8,9,10,11,12] : List Int) ∧ jumps ([1,2,6,7,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,6,7,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8b1d1ffff1fc : ¬ Clean ([1,2,3,4,5,6,55,56] : List Int) ∧ jumps ([1,2,3,4,5,6,55,56] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,55,56] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_96d46f103f55 : ¬ Clean ([1,2,68] : List Int) ∧ jumps ([1,2,68] : List Int) = true ∧ ∃ l a b r, ([1,2,68] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7c9dacf73398 : ¬ Clean ([1,2,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94] : List Int) ∧ jumps ([1,2,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94] : List Int) = true ∧ ∃ l a b r, ([1,2,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_9ed4c8559a4f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,187,189,190,191,192,193,194,195,196,197,198] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,187,189,190,191,192,193,194,195,196,197,198] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,187,189,190,191,192,193,194,195,196,197,198] : List Int) = l ++ (187 : Int) :: (187 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_72040c9fe1a3 : ¬ Clean ([1,2,3,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165] : List Int) ∧ jumps ([1,2,3,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165] : List Int) = true ∧ ∃ l a b r, ([1,2,3,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_50cab737c44b : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,13] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_42de62974ae1 : ¬ Clean ([1,2,32] : List Int) ∧ jumps ([1,2,32] : List Int) = true ∧ ∃ l a b r, ([1,2,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_991c2faa7449 : ¬ Clean ([1,2,3,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146] : List Int) ∧ jumps ([1,2,3,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146] : List Int) = true ∧ ∃ l a b r, ([1,2,3,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5b85df64dced : ¬ Clean ([1,2,46] : List Int) ∧ jumps ([1,2,46] : List Int) = true ∧ ∃ l a b r, ([1,2,46] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e16ff899d64a : ¬ Clean ([1,2,13,14] : List Int) ∧ jumps ([1,2,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b303d02a888f : ¬ Clean ([1,2,18] : List Int) ∧ jumps ([1,2,18] : List Int) = true ∧ ∃ l a b r, ([1,2,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_313ed20e99cb : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bf42eb28f64b : ¬ Clean ([180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,220,221,222,223,224,225,226,227,228,229,231,232,233,234,235,236,237,238,239,240,241,242,243,244,245,246,247,248,249,250,251,252,253,254,255,256,257,258,259,260,261,262,264,265,266,267,268,269,270,271,272,273,274,275,276,277,278,279] : List Int) ∧ jumps ([180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,220,221,222,223,224,225,226,227,228,229,231,232,233,234,235,236,237,238,239,240,241,242,243,244,245,246,247,248,249,250,251,252,253,254,255,256,257,258,259,260,261,262,264,265,266,267,268,269,270,271,272,273,274,275,276,277,278,279] : List Int) = true ∧ ∃ l a b r, ([180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,220,221,222,223,224,225,226,227,228,229,231,232,233,234,235,236,237,238,239,240,241,242,243,244,245,246,247,248,249,250,251,252,253,254,255,256,257,258,259,260,261,262,264,265,266,267,268,269,270,271,272,273,274,275,276,277,278,279] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4b5a0515c7af : ¬ Clean ([1,2,3,4,5,6,7,8,9,11] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e43e625b87d4 : ¬ Clean ([1,2,3,111,112,113] : List Int) ∧ jumps ([1,2,3,111,112,113] : List Int) = true ∧ ∃ l a b r, ([1,2,3,111,112,113] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_690da290c427 : ¬ Clean ([1,2,3,114,115,116,117,118,119,120,121,122,123] : List Int) ∧ jumps ([1,2,3,114,115,116,117,118,119,120,121,122,123] : List Int) = true ∧ ∃ l a b r, ([1,2,3,114,115,116,117,118,119,120,121,122,123] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ae44c6020982 : ¬ Clean ([1,2,3,252,253,254,255,256,257,258,259] : List Int) ∧ jumps ([1,2,3,252,253,254,255,256,257,258,259] : List Int) = true ∧ ∃ l a b r, ([1,2,3,252,253,254,255,256,257,258,259] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_deb6e97758b6 : ¬ Clean ([1,2,3,191] : List Int) ∧ jumps ([1,2,3,191] : List Int) = true ∧ ∃ l a b r, ([1,2,3,191] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0e0257b967b8 : ¬ Clean ([1,2,79,80,81,82,83,84,85,86] : List Int) ∧ jumps ([1,2,79,80,81,82,83,84,85,86] : List Int) = true ∧ ∃ l a b r, ([1,2,79,80,81,82,83,84,85,86] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_c0e6588a5714 : ¬ Clean ([1,2,2,3,4,5,6,7,8,9,10,11] : List Int) ∧ doubled ([1,2,2,3,4,5,6,7,8,9,10,11] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6,7,8,9,10,11] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_5947f8d479cc : ¬ Clean ([1,2,3,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) ∧ jumps ([1,2,3,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) = true ∧ ∃ l a b r, ([1,2,3,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2a61e7288f2b : ¬ Clean ([1,2,3,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) ∧ jumps ([1,2,3,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) = true ∧ ∃ l a b r, ([1,2,3,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fc5dad7b173a : ¬ Clean ([1,2,6,7,8,9] : List Int) ∧ jumps ([1,2,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0f2c9ab865fb : ¬ Clean ([1,2,4,5,6,7,8,9,10] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b63530727367 : ¬ Clean ([1,2,3,20] : List Int) ∧ jumps ([1,2,3,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_eaa9af86b7da : ¬ Clean ([1,31,32,33,34,35,36,37,38,39,40,41,42,43,44] : List Int) ∧ jumps ([1,31,32,33,34,35,36,37,38,39,40,41,42,43,44] : List Int) = true ∧ ∃ l a b r, ([1,31,32,33,34,35,36,37,38,39,40,41,42,43,44] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_782a0ebfba28 : ¬ Clean ([1,2,3,4,5,6,7,8,10] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8427460ad19a : ¬ Clean ([1,2,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39] : List Int) ∧ jumps ([1,2,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39] : List Int) = true ∧ ∃ l a b r, ([1,2,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_33482793c694 : ¬ Clean ([36,37,38,39,40,43,44,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94] : List Int) ∧ jumps ([36,37,38,39,40,43,44,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94] : List Int) = true ∧ ∃ l a b r, ([36,37,38,39,40,43,44,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_51313fd14175 : ¬ Clean ([8,11,12,13,16,17,19,22,23] : List Int) ∧ jumps ([8,11,12,13,16,17,19,22,23] : List Int) = true ∧ ∃ l a b r, ([8,11,12,13,16,17,19,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_2e057c323e70 : ¬ Clean ([1,2,3,4,5,6,7,8,8] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,8] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,8] : List Int) = l ++ (8 : Int) :: (8 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_b3efe10eca44 : ¬ Clean ([1,3,4,5,6,7,8,9] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_afee1de60c9b : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,13,14,15,16,17,20,21,22,23] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,13,14,15,16,17,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,13,14,15,16,17,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b837a7dd2298 : ¬ Clean ([1,2,3,58,59,60,61,62,63,64,65,66] : List Int) ∧ jumps ([1,2,3,58,59,60,61,62,63,64,65,66] : List Int) = true ∧ ∃ l a b r, ([1,2,3,58,59,60,61,62,63,64,65,66] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_82d2aab06190 : ¬ Clean ([1,2,3,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214] : List Int) ∧ jumps ([1,2,3,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214] : List Int) = true ∧ ∃ l a b r, ([1,2,3,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b0cd57425060 : ¬ Clean ([1,2,14,15,16,17,18,19,20,21,22,23,24,25,26,27] : List Int) ∧ jumps ([1,2,14,15,16,17,18,19,20,21,22,23,24,25,26,27] : List Int) = true ∧ ∃ l a b r, ([1,2,14,15,16,17,18,19,20,21,22,23,24,25,26,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b19147b26ab1 : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8cc812857223 : ¬ Clean ([1,2,8,9,10,11,12,13,14,15,16,17,18] : List Int) ∧ jumps ([1,2,8,9,10,11,12,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,8,9,10,11,12,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4cd68a542906 : ¬ Clean ([1,2,3,259,260,261,262,263,264,265,266,267,268,269,270,271,272,273,274,275,276,277,278,279,280,281,282,283,284,285,286,287,288,289,290] : List Int) ∧ jumps ([1,2,3,259,260,261,262,263,264,265,266,267,268,269,270,271,272,273,274,275,276,277,278,279,280,281,282,283,284,285,286,287,288,289,290] : List Int) = true ∧ ∃ l a b r, ([1,2,3,259,260,261,262,263,264,265,266,267,268,269,270,271,272,273,274,275,276,277,278,279,280,281,282,283,284,285,286,287,288,289,290] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5bdef98435a6 : ¬ Clean ([1,2,32,33,34] : List Int) ∧ jumps ([1,2,32,33,34] : List Int) = true ∧ ∃ l a b r, ([1,2,32,33,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a6de2d39ebbf : ¬ Clean ([1,2,3,218,219,220,221,222,223,224,225,226,227,228,229] : List Int) ∧ jumps ([1,2,3,218,219,220,221,222,223,224,225,226,227,228,229] : List Int) = true ∧ ∃ l a b r, ([1,2,3,218,219,220,221,222,223,224,225,226,227,228,229] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a862a9ce60a4 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,45,46,47,48,49,50,51] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,45,46,47,48,49,50,51] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,45,46,47,48,49,50,51] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6cb9e43d0078 : ¬ Clean ([2,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56] : List Int) ∧ jumps ([2,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56] : List Int) = true ∧ ∃ l a b r, ([2,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_17d965720d73 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,26,27,28,29,30,31,32,33,34,41,42,43,44,47,48,50,52,53,54,55,56,57,60,62,64,66,70,71,73,74,77,78,79,80,81,82,83,84,91,92,93] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,26,27,28,29,30,31,32,33,34,41,42,43,44,47,48,50,52,53,54,55,56,57,60,62,64,66,70,71,73,74,77,78,79,80,81,82,83,84,91,92,93] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,26,27,28,29,30,31,32,33,34,41,42,43,44,47,48,50,52,53,54,55,56,57,60,62,64,66,70,71,73,74,77,78,79,80,81,82,83,84,91,92,93] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4f1815f4ce34 : ¬ Clean ([1,2,3,80,81,82,83,84,85,86,87,88,89,90,91,92] : List Int) ∧ jumps ([1,2,3,80,81,82,83,84,85,86,87,88,89,90,91,92] : List Int) = true ∧ ∃ l a b r, ([1,2,3,80,81,82,83,84,85,86,87,88,89,90,91,92] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_77980a44fa60 : ¬ Clean ([1,2,3,20,21] : List Int) ∧ jumps ([1,2,3,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_557a2d3f9cac : ¬ Clean ([1,2,7,8,9,10,11,12,13,14,15,16,17] : List Int) ∧ jumps ([1,2,7,8,9,10,11,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,7,8,9,10,11,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_354f59c4371e : ¬ Clean ([1,2,18,19,20] : List Int) ∧ jumps ([1,2,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bb585b303e1c : ¬ Clean ([1,2,3,4,28,29,30,31,32,33,34] : List Int) ∧ jumps ([1,2,3,4,28,29,30,31,32,33,34] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,28,29,30,31,32,33,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_52c370ca62fd : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,38,39,40] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,38,39,40] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,38,39,40] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ead5122c09e6 : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_efcc13274833 : ¬ Clean ([1,2,3,6,7,8,9,11,12] : List Int) ∧ jumps ([1,2,3,6,7,8,9,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,7,8,9,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f2bd6e5ed054 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,23,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,23,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,23,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_971606a0b5a9 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,18] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_da76e4d6a963 : ¬ Clean ([1,2,3,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) ∧ jumps ([1,2,3,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) = true ∧ ∃ l a b r, ([1,2,3,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_461c3d9d5923 : ¬ Clean ([1,2,3,4,5,6,7,8,9,32,33,34,35] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,32,33,34,35] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,32,33,34,35] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5c8640b1af25 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,220,221,222,223,224,225,226,227,228,229,230,231,232,233,234,235,236,237,244,245,246,247,248,249,250,251,252,253,254,255,256,257,258,259,260,261,262,263,264,265,266,267,268,269] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,220,221,222,223,224,225,226,227,228,229,230,231,232,233,234,235,236,237,244,245,246,247,248,249,250,251,252,253,254,255,256,257,258,259,260,261,262,263,264,265,266,267,268,269] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,220,221,222,223,224,225,226,227,228,229,230,231,232,233,234,235,236,237,244,245,246,247,248,249,250,251,252,253,254,255,256,257,258,259,260,261,262,263,264,265,266,267,268,269] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_45be9e44a54d : ¬ Clean ([79,80,81,82,83,85,86,87,88,89] : List Int) ∧ jumps ([79,80,81,82,83,85,86,87,88,89] : List Int) = true ∧ ∃ l a b r, ([79,80,81,82,83,85,86,87,88,89] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_06762490e9d9 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,53,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,120,121,122,123] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,53,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,120,121,122,123] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,53,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,120,121,122,123] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c0453efbd1cd : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,13,14] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_37fb4ccf5bd5 : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_361dfeb035da : ¬ Clean ([1,3,4,5,6,7,8,9,10,11,12,13,14] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e1156ab05901 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8def79306e71 : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12,13,14] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3ac50732dcc1 : ¬ Clean ([4,7,8] : List Int) ∧ jumps ([4,7,8] : List Int) = true ∧ ∃ l a b r, ([4,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_748904ad4c5c : ¬ Clean ([7,10] : List Int) ∧ jumps ([7,10] : List Int) = true ∧ ∃ l a b r, ([7,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9ec1b194367e : ¬ Clean ([1,3,4,5,6,7,8,9,14,16,17,18,19,20,21,22,23,24,25,26,28,29,30,31,32,33,34,35,36,37,42,43,44,45] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,14,16,17,18,19,20,21,22,23,24,25,26,28,29,30,31,32,33,34,35,36,37,42,43,44,45] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,14,16,17,18,19,20,21,22,23,24,25,26,28,29,30,31,32,33,34,35,36,37,42,43,44,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_05bcd1b4a642 : ¬ Clean ([1,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,87,88,89,90,91,92,93,94] : List Int) ∧ jumps ([1,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,87,88,89,90,91,92,93,94] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,87,88,89,90,91,92,93,94] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ce4b0171eab7 : ¬ Clean ([1,2,3,4,6,7,8,9,10,11,12] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_28945f5d3111 : ¬ Clean ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26,27,29,31,32,33,34,35,37,38,40,42,43,45,46,48,54,55,57,58,60,65,66,68] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26,27,29,31,32,33,34,35,37,38,40,42,43,45,46,48,54,55,57,58,60,65,66,68] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26,27,29,31,32,33,34,35,37,38,40,42,43,45,46,48,54,55,57,58,60,65,66,68] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e774bf041c5a : ¬ Clean ([1,2,3,4,5,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,29,30,31,32,33,34,35,36,37,38,39,40,42,53,54,55,56,66,80,88,90] : List Int) ∧ jumps ([1,2,3,4,5,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,29,30,31,32,33,34,35,36,37,38,39,40,42,53,54,55,56,66,80,88,90] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,29,30,31,32,33,34,35,36,37,38,39,40,42,53,54,55,56,66,80,88,90] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b19a65abc84c : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12,14,15,16,21,22,23,25,27,28,31,32,35,36,37,38,41] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12,14,15,16,21,22,23,25,27,28,31,32,35,36,37,38,41] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12,14,15,16,21,22,23,25,27,28,31,32,35,36,37,38,41] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1013ffbaebd3 : ¬ Clean ([2,3,6,8] : List Int) ∧ jumps ([2,3,6,8] : List Int) = true ∧ ∃ l a b r, ([2,3,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ecb819ac4f3b : ¬ Clean ([1,2,3,4,9,11,13,14,19,21,24,25,26,27,28] : List Int) ∧ jumps ([1,2,3,4,9,11,13,14,19,21,24,25,26,27,28] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,9,11,13,14,19,21,24,25,26,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9a89db36b6d2 : ¬ Clean ([1,2,3,4,5,6,8,9,10,13,16,17,22,23] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,13,16,17,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,13,16,17,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_522c414703de : ¬ Clean ([1,4,5,7,8,9] : List Int) ∧ jumps ([1,4,5,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,4,5,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c4619e537496 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5434138cc9ed : ¬ Clean ([3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,24,25,26,27,28,29,39,40,41,42,43,52,54,59,62,96,97,98] : List Int) ∧ jumps ([3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,24,25,26,27,28,29,39,40,41,42,43,52,54,59,62,96,97,98] : List Int) = true ∧ ∃ l a b r, ([3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,24,25,26,27,28,29,39,40,41,42,43,52,54,59,62,96,97,98] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_03ab2e399166 : ¬ Clean ([3,4,5,6,7,8,9,10,12,13,14,15,16] : List Int) ∧ jumps ([3,4,5,6,7,8,9,10,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([3,4,5,6,7,8,9,10,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_27bffc3b134e : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,22,23,24,25,27,29,30,31,32,33,35,36,37,38,39,40,41,43,45,46,47,48,49,51,52] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,22,23,24,25,27,29,30,31,32,33,35,36,37,38,39,40,41,43,45,46,47,48,49,51,52] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,22,23,24,25,27,29,30,31,32,33,35,36,37,38,39,40,41,43,45,46,47,48,49,51,52] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a99483aac29f : ¬ Clean ([1,2,7,26,27,28,29,30,32,34,36,37] : List Int) ∧ jumps ([1,2,7,26,27,28,29,30,32,34,36,37] : List Int) = true ∧ ∃ l a b r, ([1,2,7,26,27,28,29,30,32,34,36,37] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_924eeb700a7c : ¬ Clean ([1,2,4,5,6,7,9,15,17,18,19] : List Int) ∧ jumps ([1,2,4,5,6,7,9,15,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,9,15,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_12283938970f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,16,17,18] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f553e2737a82 : ¬ Clean ([2,3,5,6,7,8,9] : List Int) ∧ jumps ([2,3,5,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([2,3,5,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c6cd803b40fd : ¬ Clean ([1,3,4,5,6,7,9] : List Int) ∧ jumps ([1,3,4,5,6,7,9] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5098ce7cbde8 : ¬ Clean ([1,2,3,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37] : List Int) ∧ jumps ([1,2,3,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37] : List Int) = true ∧ ∃ l a b r, ([1,2,3,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8cbc906d1f40 : ¬ Clean ([1,2,3,4,5,6,8,9,10] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_65e3f08ceb7b : ¬ Clean ([114,115,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,141,142,143,144,146,147,148,149,150,151,152,153,154,155,156] : List Int) ∧ jumps ([114,115,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,141,142,143,144,146,147,148,149,150,151,152,153,154,155,156] : List Int) = true ∧ ∃ l a b r, ([114,115,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,141,142,143,144,146,147,148,149,150,151,152,153,154,155,156] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_26753340ed69 : ¬ Clean ([53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,79,80,81,82,84,85,86,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124] : List Int) ∧ jumps ([53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,79,80,81,82,84,85,86,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124] : List Int) = true ∧ ∃ l a b r, ([53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,79,80,81,82,84,85,86,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2321ae0c2099 : ¬ Clean ([126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,164,165] : List Int) ∧ jumps ([126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,164,165] : List Int) = true ∧ ∃ l a b r, ([126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,164,165] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1d2d32fe6f91 : ¬ Clean ([1,2,3,4,5,6,7,9,11,12,13,14,15,16,17,18,19,20] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,11,12,13,14,15,16,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,11,12,13,14,15,16,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fa4000d3142c : ¬ Clean ([30,31,32,33,34,36,37,38,39,40,41,42,43,44,45,46,47,48,49,51,52,53,54,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72] : List Int) ∧ jumps ([30,31,32,33,34,36,37,38,39,40,41,42,43,44,45,46,47,48,49,51,52,53,54,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72] : List Int) = true ∧ ∃ l a b r, ([30,31,32,33,34,36,37,38,39,40,41,42,43,44,45,46,47,48,49,51,52,53,54,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c4ed0daf3469 : ¬ Clean ([1,2,3,46] : List Int) ∧ jumps ([1,2,3,46] : List Int) = true ∧ ∃ l a b r, ([1,2,3,46] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f000f0865f3d : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,309,310,311,312,313,314,315,316,317,318,319,320,321,322,323,324,325,326,327,328,329,330,331,332,333,334,335,336,337,338,339,340,341,342,343,344,345,346,347,348,349,350,351,352,353,354,355,356,357,358,359,360,361,362,363,364,365,366,367,368,369,370,371,372,373,374,375,376,377,378,379,380,381,382,383,384,385,386,387,388,389,390,391,392,393,394,395,396,397,398,399,400,401,402,403,404,405,406,407,408,409,410,411,412,413,414,415,416,417,418,419,420,421,422,423,424] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,309,310,311,312,313,314,315,316,317,318,319,320,321,322,323,324,325,326,327,328,329,330,331,332,333,334,335,336,337,338,339,340,341,342,343,344,345,346,347,348,349,350,351,352,353,354,355,356,357,358,359,360,361,362,363,364,365,366,367,368,369,370,371,372,373,374,375,376,377,378,379,380,381,382,383,384,385,386,387,388,389,390,391,392,393,394,395,396,397,398,399,400,401,402,403,404,405,406,407,408,409,410,411,412,413,414,415,416,417,418,419,420,421,422,423,424] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,309,310,311,312,313,314,315,316,317,318,319,320,321,322,323,324,325,326,327,328,329,330,331,332,333,334,335,336,337,338,339,340,341,342,343,344,345,346,347,348,349,350,351,352,353,354,355,356,357,358,359,360,361,362,363,364,365,366,367,368,369,370,371,372,373,374,375,376,377,378,379,380,381,382,383,384,385,386,387,388,389,390,391,392,393,394,395,396,397,398,399,400,401,402,403,404,405,406,407,408,409,410,411,412,413,414,415,416,417,418,419,420,421,422,423,424] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ee1baa2235bd : ¬ Clean ([1,2,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61] : List Int) ∧ jumps ([1,2,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61] : List Int) = true ∧ ∃ l a b r, ([1,2,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_950c6b8ab4dc : ¬ Clean ([1,2,50,51,52,53] : List Int) ∧ jumps ([1,2,50,51,52,53] : List Int) = true ∧ ∃ l a b r, ([1,2,50,51,52,53] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_59df9f8928db : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,65,66,67] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,65,66,67] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,65,66,67] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_67c71cf43436 : ¬ Clean ([1,2,3,4,5,6,7,8,95] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,95] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,95] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d4b33fb2d9db : ¬ Clean ([1,2,3,4,5,6,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120] : List Int) ∧ jumps ([1,2,3,4,5,6,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fa7d4348fcf9 : ¬ Clean ([1,3,5] : List Int) ∧ jumps ([1,3,5] : List Int) = true ∧ ∃ l a b r, ([1,3,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_14cba0ffa281 : ¬ Clean ([27,28,29,30,31,33,34,35,36,37] : List Int) ∧ jumps ([27,28,29,30,31,33,34,35,36,37] : List Int) = true ∧ ∃ l a b r, ([27,28,29,30,31,33,34,35,36,37] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_625ef638f0d9 : ¬ Clean ([1,3,4,6,7,8] : List Int) ∧ jumps ([1,3,4,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,3,4,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f645da65d03e : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,28,29,30,31,32,33,34,35,36,37,38,39,40,41] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,28,29,30,31,32,33,34,35,36,37,38,39,40,41] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,28,29,30,31,32,33,34,35,36,37,38,39,40,41] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5e58c30ba11f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1bdc27a11d7e : ¬ Clean ([1,2,3,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41] : List Int) ∧ jumps ([1,2,3,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41] : List Int) = true ∧ ∃ l a b r, ([1,2,3,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_29e4bd3cfe62 : ¬ Clean ([1,2,3,78,79,80,81,82,83,84,85,86,87] : List Int) ∧ jumps ([1,2,3,78,79,80,81,82,83,84,85,86,87] : List Int) = true ∧ ∃ l a b r, ([1,2,3,78,79,80,81,82,83,84,85,86,87] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_938bf2db16c0 : ¬ Clean ([1,2,3,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116] : List Int) ∧ jumps ([1,2,3,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116] : List Int) = true ∧ ∃ l a b r, ([1,2,3,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_895710aa8135 : ¬ Clean ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_da9c9ab2aaa5 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,42,43,44,45,46,47,48,49,50,51,52] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,42,43,44,45,46,47,48,49,50,51,52] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,42,43,44,45,46,47,48,49,50,51,52] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_317e7203e868 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,22,23,24] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,22,23,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4b296fefef6e : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,23,24,25,26,27,28,29,33,34] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,23,24,25,26,27,28,29,33,34] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,23,24,25,26,27,28,29,33,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_80e55d1d453b : ¬ Clean ([1,2,4,5,6,7,8,11,12,13,14,15,16,17,19] : List Int) ∧ jumps ([1,2,4,5,6,7,8,11,12,13,14,15,16,17,19] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,11,12,13,14,15,16,17,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_77b4ad23fc2e : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,36,37,38,39,40,41,42,43,45,46,47,48,49] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,36,37,38,39,40,41,42,43,45,46,47,48,49] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,36,37,38,39,40,41,42,43,45,46,47,48,49] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c5b8670277db : ¬ Clean ([50,51,53,54,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81] : List Int) ∧ jumps ([50,51,53,54,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81] : List Int) = true ∧ ∃ l a b r, ([50,51,53,54,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1f2a7d4bf387 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,19,20,21,22,23,24,25,26,27,28,30,31,32,33,35,36,37,38,39,40,41] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,19,20,21,22,23,24,25,26,27,28,30,31,32,33,35,36,37,38,39,40,41] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,19,20,21,22,23,24,25,26,27,28,30,31,32,33,35,36,37,38,39,40,41] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_88c37156eab8 : ¬ Clean ([1,2,3,4,5,6,22,23,24,25] : List Int) ∧ jumps ([1,2,3,4,5,6,22,23,24,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,22,23,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5e2e8e03b5d9 : ¬ Clean ([1,2,3,42,43,44,45,46,47] : List Int) ∧ jumps ([1,2,3,42,43,44,45,46,47] : List Int) = true ∧ ∃ l a b r, ([1,2,3,42,43,44,45,46,47] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a83c405f6701 : ¬ Clean ([1,2,48,49,50,51,52,53,54,55,56,57,58] : List Int) ∧ jumps ([1,2,48,49,50,51,52,53,54,55,56,57,58] : List Int) = true ∧ ∃ l a b r, ([1,2,48,49,50,51,52,53,54,55,56,57,58] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7acc489de118 : ¬ Clean ([1,2,3,93,94,95,96,97,98,99] : List Int) ∧ jumps ([1,2,3,93,94,95,96,97,98,99] : List Int) = true ∧ ∃ l a b r, ([1,2,3,93,94,95,96,97,98,99] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3c57acacfe34 : ¬ Clean ([1,2,3,4,100] : List Int) ∧ jumps ([1,2,3,4,100] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,100] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_93a5dc0426aa : ¬ Clean ([3,6,8,10,11,13,14,15,19,20,22,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,71,72,73,74,75,76,78,79,80,81,83,84,85] : List Int) ∧ jumps ([3,6,8,10,11,13,14,15,19,20,22,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,71,72,73,74,75,76,78,79,80,81,83,84,85] : List Int) = true ∧ ∃ l a b r, ([3,6,8,10,11,13,14,15,19,20,22,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,71,72,73,74,75,76,78,79,80,81,83,84,85] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fc32ae064f1e : ¬ Clean ([1,2,5,6] : List Int) ∧ jumps ([1,2,5,6] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5423e0969380 : ¬ Clean ([5,6,7,8,9,10,11,13,14,15] : List Int) ∧ jumps ([5,6,7,8,9,10,11,13,14,15] : List Int) = true ∧ ∃ l a b r, ([5,6,7,8,9,10,11,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_de6a7543fae4 : ¬ Clean ([3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,23,24,25,26,27,29,30,31] : List Int) ∧ jumps ([3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,23,24,25,26,27,29,30,31] : List Int) = true ∧ ∃ l a b r, ([3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,23,24,25,26,27,29,30,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_81b6d0bba022 : ¬ Clean ([1,2,3,4,5,6,7,8,10,12,13,14,16,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,12,13,14,16,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,12,13,14,16,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ee295c9aa55e : ¬ Clean ([1,2,3,4,5,6,7,103,104,105,106,107,108,109,110] : List Int) ∧ jumps ([1,2,3,4,5,6,7,103,104,105,106,107,108,109,110] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,103,104,105,106,107,108,109,110] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_348422237d99 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0b12bd6f69a2 : ¬ Clean ([37,38,39,40,41,42,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,64,65,66,67,68,69,70,71,72] : List Int) ∧ jumps ([37,38,39,40,41,42,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,64,65,66,67,68,69,70,71,72] : List Int) = true ∧ ∃ l a b r, ([37,38,39,40,41,42,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,64,65,66,67,68,69,70,71,72] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b56cdbc01012 : ¬ Clean ([77,78,79,80,81,82,83,84,85,86,87,89,91,92,93,94,95,96,97,98,99,100,101,102,103,104] : List Int) ∧ jumps ([77,78,79,80,81,82,83,84,85,86,87,89,91,92,93,94,95,96,97,98,99,100,101,102,103,104] : List Int) = true ∧ ∃ l a b r, ([77,78,79,80,81,82,83,84,85,86,87,89,91,92,93,94,95,96,97,98,99,100,101,102,103,104] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cf098fbfbd70 : ¬ Clean ([1,2,3,12,13,14,15,16,17,18,19,20,21] : List Int) ∧ jumps ([1,2,3,12,13,14,15,16,17,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,12,13,14,15,16,17,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c67f26ea2b62 : ¬ Clean ([1,2,3,4,5,25,26] : List Int) ∧ jumps ([1,2,3,4,5,25,26] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_24b71c6df607 : ¬ Clean ([1,2,3,4,5,7,8,11,12,13,14,15,16,17,18,19,20,21,24,25,26,27,28,29,30,31,32,33,35,38,42] : List Int) ∧ jumps ([1,2,3,4,5,7,8,11,12,13,14,15,16,17,18,19,20,21,24,25,26,27,28,29,30,31,32,33,35,38,42] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,11,12,13,14,15,16,17,18,19,20,21,24,25,26,27,28,29,30,31,32,33,35,38,42] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4b13f34df649 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,17,18,19] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_eec53f8c3651 : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,16,17,18,19,20,21,22,23,24,25] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,16,17,18,19,20,21,22,23,24,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,16,17,18,19,20,21,22,23,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9758abf83e6d : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,33,34,36,39,40,42,43,44,45,46,47,50,51,52,53,57] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,33,34,36,39,40,42,43,44,45,46,47,50,51,52,53,57] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,33,34,36,39,40,42,43,44,45,46,47,50,51,52,53,57] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fa5d7317d9a1 : ¬ Clean ([1,2,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) ∧ jumps ([1,2,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) = true ∧ ∃ l a b r, ([1,2,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1d19fe9ae781 : ¬ Clean ([143,144,145,146,147,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197] : List Int) ∧ jumps ([143,144,145,146,147,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197] : List Int) = true ∧ ∃ l a b r, ([143,144,145,146,147,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_139020c319cb : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28,29,30,31,32,33,35,36,37,38,39,40,41,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,84,85,86] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28,29,30,31,32,33,35,36,37,38,39,40,41,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,84,85,86] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28,29,30,31,32,33,35,36,37,38,39,40,41,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,84,85,86] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cbb18d3dfc4b : ¬ Clean ([1,2,3,4,5,37,38,39,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148] : List Int) ∧ jumps ([1,2,3,4,5,37,38,39,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,37,38,39,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fd29b1a43c29 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,101,102] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,101,102] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,101,102] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_35fce4782d8e : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,95,96,97,98,99] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,95,96,97,98,99] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,95,96,97,98,99] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_952c4b12d1f4 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,79,82,83,84,85] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,79,82,83,84,85] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,79,82,83,84,85] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5a79f3ae262b : ¬ Clean ([1,2,3,4,5,6,7,10,18,19,20,21,22,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,52,53,54] : List Int) ∧ jumps ([1,2,3,4,5,6,7,10,18,19,20,21,22,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,52,53,54] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,10,18,19,20,21,22,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,52,53,54] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a49bd28bee4c : ¬ Clean ([1,2,3,4,5,9,10,11,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,54] : List Int) ∧ jumps ([1,2,3,4,5,9,10,11,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,54] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,9,10,11,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,54] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e1193eed6158 : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d3934ffd32e0 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bed637eb3f19 : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,13,14,16,18,19,20,21,22,23,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,42,43,44,45,46,47,49,50,51,52,55,56,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,97,100,101,102,103,106,107,108,110,111,114,115,116] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,13,14,16,18,19,20,21,22,23,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,42,43,44,45,46,47,49,50,51,52,55,56,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,97,100,101,102,103,106,107,108,110,111,114,115,116] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,13,14,16,18,19,20,21,22,23,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,42,43,44,45,46,47,49,50,51,52,55,56,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,97,100,101,102,103,106,107,108,110,111,114,115,116] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_66c1921a7e3b : ¬ Clean ([1,2,7,8,9,10,11,12,13,14,15] : List Int) ∧ jumps ([1,2,7,8,9,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,7,8,9,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_24ad5a5d2afb : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e54cc59561e2 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29,30,31,32,33,34,35,36,37,38,39,40,41,42] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29,30,31,32,33,34,35,36,37,38,39,40,41,42] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29,30,31,32,33,34,35,36,37,38,39,40,41,42] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4167de825d77 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,21,22,23,26,27,30] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,21,22,23,26,27,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,21,22,23,26,27,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_58af297bcbfd : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_14efb0458412 : ¬ Clean ([3,5,6,8,9,11,14,15,16] : List Int) ∧ jumps ([3,5,6,8,9,11,14,15,16] : List Int) = true ∧ ∃ l a b r, ([3,5,6,8,9,11,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a2e3aa3c1f44 : ¬ Clean ([67,68,69,74,75,76,77] : List Int) ∧ jumps ([67,68,69,74,75,76,77] : List Int) = true ∧ ∃ l a b r, ([67,68,69,74,75,76,77] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_679cabf3f2c4 : ¬ Clean ([78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161] : List Int) ∧ jumps ([78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161] : List Int) = true ∧ ∃ l a b r, ([78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2f2e1d5887f1 : ¬ Clean ([164,165,166,167,168,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,198,199,200,201,202,203,204,205,206] : List Int) ∧ jumps ([164,165,166,167,168,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,198,199,200,201,202,203,204,205,206] : List Int) = true ∧ ∃ l a b r, ([164,165,166,167,168,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,198,199,200,201,202,203,204,205,206] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4e6555ce135b : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,23,24,25,26,27,28,29,31,33] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,23,24,25,26,27,28,29,31,33] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,23,24,25,26,27,28,29,31,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8aef95465454 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,214,215,216,217,218,219,220,221,222,223,224,226,227,228,229,230,232,233,234,235,236,237,238,239,240,241,243,244,245,246,247,248,249,250,251,252,253,254,255,256,257,258,259,260,261,262,263,264,265,266,267,268,269,270,271,272,273,274,275,276,277,278,279,280,281,282,283,284,285,286,287,288,289,290,291,292,293,294,295,296,297,298,299,300,301,302,303,304,305,306,307,308,309,310,311] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,214,215,216,217,218,219,220,221,222,223,224,226,227,228,229,230,232,233,234,235,236,237,238,239,240,241,243,244,245,246,247,248,249,250,251,252,253,254,255,256,257,258,259,260,261,262,263,264,265,266,267,268,269,270,271,272,273,274,275,276,277,278,279,280,281,282,283,284,285,286,287,288,289,290,291,292,293,294,295,296,297,298,299,300,301,302,303,304,305,306,307,308,309,310,311] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,214,215,216,217,218,219,220,221,222,223,224,226,227,228,229,230,232,233,234,235,236,237,238,239,240,241,243,244,245,246,247,248,249,250,251,252,253,254,255,256,257,258,259,260,261,262,263,264,265,266,267,268,269,270,271,272,273,274,275,276,277,278,279,280,281,282,283,284,285,286,287,288,289,290,291,292,293,294,295,296,297,298,299,300,301,302,303,304,305,306,307,308,309,310,311] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_be3699011b5a : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,30,31,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,56,57,58,59,60,63,67,68,69,70,82,83,84,85,86,87,88,90,91,92,93,94,96,97,98,106,112,113,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,137,138,139] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,30,31,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,56,57,58,59,60,63,67,68,69,70,82,83,84,85,86,87,88,90,91,92,93,94,96,97,98,106,112,113,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,137,138,139] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,30,31,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,56,57,58,59,60,63,67,68,69,70,82,83,84,85,86,87,88,90,91,92,93,94,96,97,98,106,112,113,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,137,138,139] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_41f1b4fc387c : ¬ Clean ([1,3,4,10,13,16] : List Int) ∧ jumps ([1,3,4,10,13,16] : List Int) = true ∧ ∃ l a b r, ([1,3,4,10,13,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7ff24cd3a788 : ¬ Clean ([35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,220,221,222] : List Int) ∧ jumps ([35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,220,221,222] : List Int) = true ∧ ∃ l a b r, ([35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,220,221,222] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d000035cec3c : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,13,15,16,17,18,19,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,13,15,16,17,18,19,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,13,15,16,17,18,19,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1ecfea05ad65 : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_87a0b3a97000 : ¬ Clean ([1,2,3,4,5,7,8,9,10] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1af654701af1 : ¬ Clean ([1,2,3,4,18,19,20,21,22,23,24,25,26,27] : List Int) ∧ jumps ([1,2,3,4,18,19,20,21,22,23,24,25,26,27] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,18,19,20,21,22,23,24,25,26,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_dde3b47378ee : ¬ Clean ([1,2,2,3,4,4,5] : List Int) ∧ doubled ([1,2,2,3,4,4,5] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,4,5] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_ba3b30c8b482 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,25,31,32,33,34,36,37,39,40,41,42,43] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,25,31,32,33,34,36,37,39,40,41,42,43] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,25,31,32,33,34,36,37,39,40,41,42,43] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b82e036147b4 : ¬ Clean ([3,4,5,6,8,9,11,12,13,14,15,16,19,20,21,22,23,24,25,26,27,28,29,30,31,32,38,39,40,41,42,45,47,48,49,52,53,58,60,64,74,79,83,84,85] : List Int) ∧ jumps ([3,4,5,6,8,9,11,12,13,14,15,16,19,20,21,22,23,24,25,26,27,28,29,30,31,32,38,39,40,41,42,45,47,48,49,52,53,58,60,64,74,79,83,84,85] : List Int) = true ∧ ∃ l a b r, ([3,4,5,6,8,9,11,12,13,14,15,16,19,20,21,22,23,24,25,26,27,28,29,30,31,32,38,39,40,41,42,45,47,48,49,52,53,58,60,64,74,79,83,84,85] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3d0315ded53b : ¬ Clean ([1,2,3,4,5,6,7,8,12,13,14,15,16,17,18,19,20,21,22] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,12,13,14,15,16,17,18,19,20,21,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,12,13,14,15,16,17,18,19,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6ccb8a594603 : ¬ Clean ([2,8,10,11,12,13,14,15,16,20,21,22,23,24,26,27,28,29,30,31,32,33,34,35,36,37,38,39] : List Int) ∧ jumps ([2,8,10,11,12,13,14,15,16,20,21,22,23,24,26,27,28,29,30,31,32,33,34,35,36,37,38,39] : List Int) = true ∧ ∃ l a b r, ([2,8,10,11,12,13,14,15,16,20,21,22,23,24,26,27,28,29,30,31,32,33,34,35,36,37,38,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_869ffc8eaeb8 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,17,19,20,21,22,23,24,25,26,27] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,17,19,20,21,22,23,24,25,26,27] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,17,19,20,21,22,23,24,25,26,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_94efac04978f : ¬ Clean ([3,8,9,10,12,13,14,15,17,18,20,21,22,23,24,26,27,28,29,30,31,32,33,34,35,36,37,38,41,42,43,44,46,49,50,51,52,53,54,55,56,57,58,59,60,61,63,64,65,66,67,68,69,70,73,74,75,76,77,80] : List Int) ∧ jumps ([3,8,9,10,12,13,14,15,17,18,20,21,22,23,24,26,27,28,29,30,31,32,33,34,35,36,37,38,41,42,43,44,46,49,50,51,52,53,54,55,56,57,58,59,60,61,63,64,65,66,67,68,69,70,73,74,75,76,77,80] : List Int) = true ∧ ∃ l a b r, ([3,8,9,10,12,13,14,15,17,18,20,21,22,23,24,26,27,28,29,30,31,32,33,34,35,36,37,38,41,42,43,44,46,49,50,51,52,53,54,55,56,57,58,59,60,61,63,64,65,66,67,68,69,70,73,74,75,76,77,80] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_66f46818b702 : ¬ Clean ([1,2,3,5,7,8,9,12,13,14] : List Int) ∧ jumps ([1,2,3,5,7,8,9,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,7,8,9,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6bde7e7a9d8f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bfcc55c47c78 : ¬ Clean ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4aeba1c36c79 : ¬ Clean ([27,28,29,30,31,32,33,35,36,37,38,39,40,41] : List Int) ∧ jumps ([27,28,29,30,31,32,33,35,36,37,38,39,40,41] : List Int) = true ∧ ∃ l a b r, ([27,28,29,30,31,32,33,35,36,37,38,39,40,41] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_69225e1755d3 : ¬ Clean ([69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147] : List Int) ∧ jumps ([69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147] : List Int) = true ∧ ∃ l a b r, ([69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_aa26e5c04228 : ¬ Clean ([149,151,152,153,154,156,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177] : List Int) ∧ jumps ([149,151,152,153,154,156,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177] : List Int) = true ∧ ∃ l a b r, ([149,151,152,153,154,156,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dc06a5275097 : ¬ Clean ([178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,195] : List Int) ∧ jumps ([178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,195] : List Int) = true ∧ ∃ l a b r, ([178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,195] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2ddbdf587475 : ¬ Clean ([1,2,3,4,5,6,7,8,9,279,280,281,282,283,284,285,286,287,288,289,290,291,292,293,294,295,296] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,279,280,281,282,283,284,285,286,287,288,289,290,291,292,293,294,295,296] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,279,280,281,282,283,284,285,286,287,288,289,290,291,292,293,294,295,296] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_88eb0018239d : ¬ Clean ([1,2,3,4,297,298,299] : List Int) ∧ jumps ([1,2,3,4,297,298,299] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,297,298,299] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_92b475d48ec8 : ¬ Clean ([99,100,101,102,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119] : List Int) ∧ jumps ([99,100,101,102,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119] : List Int) = true ∧ ∃ l a b r, ([99,100,101,102,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cd890f8ebfa9 : ¬ Clean ([120,121,122,123,125,126,128,129,130,131,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,220,221,222,224,225,227,228,229,230,231,232,233,234,235,236,237,238,239,240,241,242,243,244,245,246,247,248,249,250,251,252,253,254,256,257,259,260,261,262,263,264,265,266,267,268,269,270,271,272,273,274,275,276,277,278,279,280,283,284,286,287,288,289,290,291,292,293,294,297,298,299,300,301,302,303,304,305,306,307,308,309,310,311,312,313,314,315,316,317,318,319,320,321,322,324,325,326,327,328,329,330,331,332,333,334,335,337,338,339,340,341,342,343,344,345,346,347,348,349,350,351,352,353,354,355,356,357,358,360,361,362,363,364,365,366,367,368,369,370,371,372,373,374,375,376,377,378,379,380,381,382,383,384,385,386,387] : List Int) ∧ jumps ([120,121,122,123,125,126,128,129,130,131,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,220,221,222,224,225,227,228,229,230,231,232,233,234,235,236,237,238,239,240,241,242,243,244,245,246,247,248,249,250,251,252,253,254,256,257,259,260,261,262,263,264,265,266,267,268,269,270,271,272,273,274,275,276,277,278,279,280,283,284,286,287,288,289,290,291,292,293,294,297,298,299,300,301,302,303,304,305,306,307,308,309,310,311,312,313,314,315,316,317,318,319,320,321,322,324,325,326,327,328,329,330,331,332,333,334,335,337,338,339,340,341,342,343,344,345,346,347,348,349,350,351,352,353,354,355,356,357,358,360,361,362,363,364,365,366,367,368,369,370,371,372,373,374,375,376,377,378,379,380,381,382,383,384,385,386,387] : List Int) = true ∧ ∃ l a b r, ([120,121,122,123,125,126,128,129,130,131,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,220,221,222,224,225,227,228,229,230,231,232,233,234,235,236,237,238,239,240,241,242,243,244,245,246,247,248,249,250,251,252,253,254,256,257,259,260,261,262,263,264,265,266,267,268,269,270,271,272,273,274,275,276,277,278,279,280,283,284,286,287,288,289,290,291,292,293,294,297,298,299,300,301,302,303,304,305,306,307,308,309,310,311,312,313,314,315,316,317,318,319,320,321,322,324,325,326,327,328,329,330,331,332,333,334,335,337,338,339,340,341,342,343,344,345,346,347,348,349,350,351,352,353,354,355,356,357,358,360,361,362,363,364,365,366,367,368,369,370,371,372,373,374,375,376,377,378,379,380,381,382,383,384,385,386,387] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d9d638346ce2 : ¬ Clean ([388,389,390,391,392,393,394,395,396,397,398,399,400,401,402,403,404,405,406,407,408,409,410,411,412,413,414,415,416,418,419,420,421,422,424,425,426,427,428,429,430,431,432,433,434,435,436,437,439,440,441,442,443,444,445,446,447,448,449,450,451,452,453,454,455,456,457,458,459,460,461,462,463,464,465,467,468,469,470,471,472,473,474,475,476,477,478,479,480,481,482,483,484,485,486,487,488,489,490,491,492,493,494,495,496,497,498,499,500,501,502,503,504,505,506,507,509,510,511,512,513,514,515,516,517,518,519,520,521,522,523,524,525,526,527,528,529,530,531,532,533,534,535,536,537,538,539] : List Int) ∧ jumps ([388,389,390,391,392,393,394,395,396,397,398,399,400,401,402,403,404,405,406,407,408,409,410,411,412,413,414,415,416,418,419,420,421,422,424,425,426,427,428,429,430,431,432,433,434,435,436,437,439,440,441,442,443,444,445,446,447,448,449,450,451,452,453,454,455,456,457,458,459,460,461,462,463,464,465,467,468,469,470,471,472,473,474,475,476,477,478,479,480,481,482,483,484,485,486,487,488,489,490,491,492,493,494,495,496,497,498,499,500,501,502,503,504,505,506,507,509,510,511,512,513,514,515,516,517,518,519,520,521,522,523,524,525,526,527,528,529,530,531,532,533,534,535,536,537,538,539] : List Int) = true ∧ ∃ l a b r, ([388,389,390,391,392,393,394,395,396,397,398,399,400,401,402,403,404,405,406,407,408,409,410,411,412,413,414,415,416,418,419,420,421,422,424,425,426,427,428,429,430,431,432,433,434,435,436,437,439,440,441,442,443,444,445,446,447,448,449,450,451,452,453,454,455,456,457,458,459,460,461,462,463,464,465,467,468,469,470,471,472,473,474,475,476,477,478,479,480,481,482,483,484,485,486,487,488,489,490,491,492,493,494,495,496,497,498,499,500,501,502,503,504,505,506,507,509,510,511,512,513,514,515,516,517,518,519,520,521,522,523,524,525,526,527,528,529,530,531,532,533,534,535,536,537,538,539] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a240a13cbe42 : ¬ Clean ([106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,140,141,142,143,144,145,152,153,154,155,156,160,161,162] : List Int) ∧ jumps ([106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,140,141,142,143,144,145,152,153,154,155,156,160,161,162] : List Int) = true ∧ ∃ l a b r, ([106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,140,141,142,143,144,145,152,153,154,155,156,160,161,162] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e9f9e54d00e2 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,20,21] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f88d6e3ac36b : ¬ Clean ([1,2,3,4,5,6,8,9,10,11,12,13,14,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11,12,13,14,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11,12,13,14,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_69a4a5b26e23 : ¬ Clean ([1,2,3,5,7] : List Int) ∧ jumps ([1,2,3,5,7] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_242bfecf86f3 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,73,74,75,76,77,78,79] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,73,74,75,76,77,78,79] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,73,74,75,76,77,78,79] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3e0d3400f9de : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,220,221,222,223,224,225,226,227,228,229,230,231,232,233,234,235,236,237,238,239,240,241,242,243,244,245,246,247,248,249,250,251,252,253,254,255,256,257,258,259,260,261,262,263,264,265,266,267,268,269,270,271,272,273,274,275,276,277,278,279,280,281,282,283,284,285,286,287,288,289,290,291,292,293,294,295,296,297,298,299,300,301,302,303,304,305] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,220,221,222,223,224,225,226,227,228,229,230,231,232,233,234,235,236,237,238,239,240,241,242,243,244,245,246,247,248,249,250,251,252,253,254,255,256,257,258,259,260,261,262,263,264,265,266,267,268,269,270,271,272,273,274,275,276,277,278,279,280,281,282,283,284,285,286,287,288,289,290,291,292,293,294,295,296,297,298,299,300,301,302,303,304,305] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,220,221,222,223,224,225,226,227,228,229,230,231,232,233,234,235,236,237,238,239,240,241,242,243,244,245,246,247,248,249,250,251,252,253,254,255,256,257,258,259,260,261,262,263,264,265,266,267,268,269,270,271,272,273,274,275,276,277,278,279,280,281,282,283,284,285,286,287,288,289,290,291,292,293,294,295,296,297,298,299,300,301,302,303,304,305] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_803903336abd : ¬ Clean ([102,103,104,105,106,109,111,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156] : List Int) ∧ jumps ([102,103,104,105,106,109,111,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156] : List Int) = true ∧ ∃ l a b r, ([102,103,104,105,106,109,111,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_46abc370fbaf : ¬ Clean ([158,159,163,164] : List Int) ∧ jumps ([158,159,163,164] : List Int) = true ∧ ∃ l a b r, ([158,159,163,164] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_de1141a1873b : ¬ Clean ([1,2,3,5,6,7,8,9,11,13] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,11,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,11,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_74d87665768c : ¬ Clean ([1,2,3,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28,29,30,31,32,33,34,35,37,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57] : List Int) ∧ jumps ([1,2,3,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28,29,30,31,32,33,34,35,37,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57] : List Int) = true ∧ ∃ l a b r, ([1,2,3,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28,29,30,31,32,33,34,35,37,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e65090e584b9 : ¬ Clean ([58,59,60,64,65,70,71,74,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92] : List Int) ∧ jumps ([58,59,60,64,65,70,71,74,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92] : List Int) = true ∧ ∃ l a b r, ([58,59,60,64,65,70,71,74,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b2c3109d4eff : ¬ Clean ([93,94,95,96,98,100,101,102,104,105] : List Int) ∧ jumps ([93,94,95,96,98,100,101,102,104,105] : List Int) = true ∧ ∃ l a b r, ([93,94,95,96,98,100,101,102,104,105] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_26e0b77b0987 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,38,39] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,38,39] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,38,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0b14e3dab87f : ¬ Clean ([1,2,3,5,6,8,9] : List Int) ∧ jumps ([1,2,3,5,6,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d307c86cd9d0 : ¬ Clean ([4,5,7,8,13,15,16,21,22] : List Int) ∧ jumps ([4,5,7,8,13,15,16,21,22] : List Int) = true ∧ ∃ l a b r, ([4,5,7,8,13,15,16,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_800d0064e40f : ¬ Clean ([1,4,5,6,7,8,9,10,11,12,13] : List Int) ∧ jumps ([1,4,5,6,7,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6,7,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e53c0d073afc : ¬ Clean ([1,2,3,4,11,12,13,14,15,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,51,52,61,62,63,64,71,72,73,81,82,83,84,90] : List Int) ∧ jumps ([1,2,3,4,11,12,13,14,15,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,51,52,61,62,63,64,71,72,73,81,82,83,84,90] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,11,12,13,14,15,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,51,52,61,62,63,64,71,72,73,81,82,83,84,90] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d4268e457598 : ¬ Clean ([1,3,5,7,8,9,10,12,13,14,15] : List Int) ∧ jumps ([1,3,5,7,8,9,10,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,3,5,7,8,9,10,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_e16b2dc0a3dd : ¬ Clean ([2,2,2,2,2,2,3] : List Int) ∧ doubled ([2,2,2,2,2,2,3] : List Int) = true ∧ ∃ l r, ([2,2,2,2,2,2,3] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_4be675660581 : ¬ Clean ([2,2,2,3] : List Int) ∧ doubled ([2,2,2,3] : List Int) = true ∧ ∃ l r, ([2,2,2,3] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_3a88d48ec7e5 : ¬ Clean ([1,2,3,4,7,8,9,10] : List Int) ∧ jumps ([1,2,3,4,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e522cc358a10 : ¬ Clean ([1,3,4,5,6,7,8] : List Int) ∧ jumps ([1,3,4,5,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_320be59c07d3 : ¬ Clean ([1,2,3,4,5,6,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) ∧ doubled ([1,2,3,4,5,6,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_51384d070df9 : ¬ Clean ([1,2,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53] : List Int) ∧ jumps ([1,2,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53] : List Int) = true ∧ ∃ l a b r, ([1,2,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e277c5749d1c : ¬ Clean ([1,2,3,4,54,55,56,57,58,59,60,61,62,63,64,65] : List Int) ∧ jumps ([1,2,3,4,54,55,56,57,58,59,60,61,62,63,64,65] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,54,55,56,57,58,59,60,61,62,63,64,65] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7eb4084fc0dc : ¬ Clean ([1,2,3,8,9] : List Int) ∧ jumps ([1,2,3,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_9ff17dc986f5 : ¬ Clean ([1,2,2,2,6] : List Int) ∧ doubled ([1,2,2,2,6] : List Int) = true ∧ ∃ l r, ([1,2,2,2,6] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_10361fc5f105 : ¬ Clean ([1,2,9,18] : List Int) ∧ jumps ([1,2,9,18] : List Int) = true ∧ ∃ l a b r, ([1,2,9,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a983f3b2a0b0 : ¬ Clean ([7,13,15] : List Int) ∧ jumps ([7,13,15] : List Int) = true ∧ ∃ l a b r, ([7,13,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e4338de29085 : ¬ Clean ([7,14] : List Int) ∧ jumps ([7,14] : List Int) = true ∧ ∃ l a b r, ([7,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_3ff8b9099752 : ¬ Clean ([1,2,3,4,5,5,5,6,7,8] : List Int) ∧ doubled ([1,2,3,4,5,5,5,6,7,8] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,5,5,6,7,8] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_042ab083b53b : ¬ Clean ([1,2,3,18,31,39] : List Int) ∧ jumps ([1,2,3,18,31,39] : List Int) = true ∧ ∃ l a b r, ([1,2,3,18,31,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0ac09950c5f0 : ¬ Clean ([1,2,14,15] : List Int) ∧ jumps ([1,2,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_24013e3a3f15 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,22] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_172caf5e3605 : ¬ Clean ([2,6] : List Int) ∧ jumps ([2,6] : List Int) = true ∧ ∃ l a b r, ([2,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_92768b000b38 : ¬ Clean ([1,2,3,4,6,7,8,9,11] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a77496c2249d : ¬ Clean ([1,2,3,4,6,7,8] : List Int) ∧ jumps ([1,2,3,4,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_31f35663ca9d : ¬ Clean ([14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78] : List Int) ∧ jumps ([14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78] : List Int) = true ∧ ∃ l a b r, ([14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_52e909fed6ba : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,44,45,46,47] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,44,45,46,47] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,44,45,46,47] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_68548ef13939 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_02b83b69b6c6 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,221,222,223,224,225,226,227,228,229,230,231,232,233,234,235,237,238,239,240,241,242,243,244,245,246,247,248,249,250,251,252,253,254,255,256,257,259,260,261,262,263,264,265,266,267,269,270,271,272,273,274,275,276,277,278,279,280,281,282,283,284,285,286,287,288,289,290,291,292,293,294,295,296,297,298,299,300,301,302,303,304,305,306,307,308,309,310,311,312,313,314,315,316,317,318,319,320,321,322,323,324,325,326,327,328,329,330,331,332,333,334,335,336,337,338,339,340,341,342,343,344,345,346,347,348,349,350,351] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,221,222,223,224,225,226,227,228,229,230,231,232,233,234,235,237,238,239,240,241,242,243,244,245,246,247,248,249,250,251,252,253,254,255,256,257,259,260,261,262,263,264,265,266,267,269,270,271,272,273,274,275,276,277,278,279,280,281,282,283,284,285,286,287,288,289,290,291,292,293,294,295,296,297,298,299,300,301,302,303,304,305,306,307,308,309,310,311,312,313,314,315,316,317,318,319,320,321,322,323,324,325,326,327,328,329,330,331,332,333,334,335,336,337,338,339,340,341,342,343,344,345,346,347,348,349,350,351] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,221,222,223,224,225,226,227,228,229,230,231,232,233,234,235,237,238,239,240,241,242,243,244,245,246,247,248,249,250,251,252,253,254,255,256,257,259,260,261,262,263,264,265,266,267,269,270,271,272,273,274,275,276,277,278,279,280,281,282,283,284,285,286,287,288,289,290,291,292,293,294,295,296,297,298,299,300,301,302,303,304,305,306,307,308,309,310,311,312,313,314,315,316,317,318,319,320,321,322,323,324,325,326,327,328,329,330,331,332,333,334,335,336,337,338,339,340,341,342,343,344,345,346,347,348,349,350,351] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_548fab87a968 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_056303d93836 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e0c1c1cfdb29 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,60,61,62,63,64,65,67,68,69,70,71,72,73] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,60,61,62,63,64,65,67,68,69,70,71,72,73] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,60,61,62,63,64,65,67,68,69,70,71,72,73] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_aec3add571cc : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19,20,22,23] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19,20,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19,20,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d8908b39938b : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_adca7261e254 : ¬ Clean ([1,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42] : List Int) ∧ jumps ([1,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0fdf1656340c : ¬ Clean ([2,3,4,5,6,7,8,10,11,12] : List Int) ∧ jumps ([2,3,4,5,6,7,8,10,11,12] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,6,7,8,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4838a0cbc00b : ¬ Clean ([3,5,7,8,9,10,11] : List Int) ∧ jumps ([3,5,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([3,5,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_459a581c4050 : ¬ Clean ([1,3,4,5,6,8,9,10,11,12,13,14,15,16,17,19,20] : List Int) ∧ jumps ([1,3,4,5,6,8,9,10,11,12,13,14,15,16,17,19,20] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,8,9,10,11,12,13,14,15,16,17,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_28203730eb06 : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5e84c13b0e85 : ¬ Clean ([1,2,3,4,5,6,7,9,10,11,12,13,14] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8fd43a9a4510 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,52,53,54,55,57,58,59,61,62,63,64,65,66,67,68,69] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,52,53,54,55,57,58,59,61,62,63,64,65,66,67,68,69] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,52,53,54,55,57,58,59,61,62,63,64,65,66,67,68,69] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_74ff42ad1f15 : ¬ Clean ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fdeb50366bbb : ¬ Clean ([1,2,3,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41] : List Int) ∧ jumps ([1,2,3,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5b035ba66781 : ¬ Clean ([1,3,4,5,6,7,8,9,11,12,13,14,15,16,17] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,11,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,11,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_42d33b89864e : ¬ Clean ([1,2,3,4,5,6,8,9,10,11,12,13] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_035e3b48b27a : ¬ Clean ([2,3,4,5,7,8,9,10] : List Int) ∧ jumps ([2,3,4,5,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b04f41a7bb11 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5f32d9f4b61f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,55,56,57,58,59,60,61,62,63,64] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,55,56,57,58,59,60,61,62,63,64] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,55,56,57,58,59,60,61,62,63,64] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bec893167c28 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,127,128] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,127,128] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,127,128] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9141cdbf4e5f : ¬ Clean ([1,2,3,4,5,6,7,8,10,11] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fd16d542cfa3 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0441354fd300 : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9c8d3a151aa5 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_598679b7362f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_75596d73e755 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19,20] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_40a4144d4d9c : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1039c2933a15 : ¬ Clean ([1,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) ∧ jumps ([1,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9e809757b8a9 : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,47,48,49,50,51,52,54,55,56,57,58,61,62,63,64,65,66,67,68,69,70,71,72,73,74] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,47,48,49,50,51,52,54,55,56,57,58,61,62,63,64,65,66,67,68,69,70,71,72,73,74] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,47,48,49,50,51,52,54,55,56,57,58,61,62,63,64,65,66,67,68,69,70,71,72,73,74] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bf2739a27854 : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e4253efa7ffe : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4248dc03b040 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_70710357e60b : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9d055f62be2e : ¬ Clean ([2,4,5,6,7,8,9,10,11] : List Int) ∧ jumps ([2,4,5,6,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([2,4,5,6,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_64c5b50ff12f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,23,24,25,26,27,28,29,30,31,32] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,23,24,25,26,27,28,29,30,31,32] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,23,24,25,26,27,28,29,30,31,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2c41c6743f86 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,54,55,56,57,58,59,60,61,62,64,65,66,67,68,69,70] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,54,55,56,57,58,59,60,61,62,64,65,66,67,68,69,70] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,54,55,56,57,58,59,60,61,62,64,65,66,67,68,69,70] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3d7585eafc8f : ¬ Clean ([1,2,3,4,5,6,8,9,10,11] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3ce785bf72f9 : ¬ Clean ([1,3,4,6,7,8,9,10,11,12,13,14] : List Int) ∧ jumps ([1,3,4,6,7,8,9,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,3,4,6,7,8,9,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3b8c2238b38f : ¬ Clean ([1,55] : List Int) ∧ jumps ([1,55] : List Int) = true ∧ ∃ l a b r, ([1,55] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d1f677df639b : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6ab2695fe9af : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6b54e2ad0c88 : ¬ Clean ([3,8] : List Int) ∧ jumps ([3,8] : List Int) = true ∧ ∃ l a b r, ([3,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8f9cd0839d10 : ¬ Clean ([1,7,8] : List Int) ∧ jumps ([1,7,8] : List Int) = true ∧ ∃ l a b r, ([1,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_959d3310efb5 : ¬ Clean ([1,2,3,4,5,6,9,10,11,12,13] : List Int) ∧ jumps ([1,2,3,4,5,6,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_aa6566f052ea : ¬ Clean ([1,2,7,8,9,10,11,12,13,14,15,16,17,18,19,27,28] : List Int) ∧ jumps ([1,2,7,8,9,10,11,12,13,14,15,16,17,18,19,27,28] : List Int) = true ∧ ∃ l a b r, ([1,2,7,8,9,10,11,12,13,14,15,16,17,18,19,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_00875f34357a : ¬ Clean ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_879c1bab9996 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,14,16,16,17,18,19,27,28] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,14,16,16,17,18,19,27,28] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,14,16,16,17,18,19,27,28] : List Int) = l ++ (16 : Int) :: (16 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_c714b66791c7 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,37,38,39,40,41,42,43,44,45,46,47,48] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,37,38,39,40,41,42,43,44,45,46,47,48] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,37,38,39,40,41,42,43,44,45,46,47,48] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5437df01e92a : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,13,14,15] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d382df5beb89 : ¬ Clean ([2,3,14,15] : List Int) ∧ jumps ([2,3,14,15] : List Int) = true ∧ ∃ l a b r, ([2,3,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_91f05947ac9b : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bb8ad6d3a723 : ¬ Clean ([3,4,10,11,13,14,15,16,17,18,19,20] : List Int) ∧ jumps ([3,4,10,11,13,14,15,16,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([3,4,10,11,13,14,15,16,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_074e57c6c7e7 : ¬ Clean ([1,23,24,25,26,27,28] : List Int) ∧ jumps ([1,23,24,25,26,27,28] : List Int) = true ∧ ∃ l a b r, ([1,23,24,25,26,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_90caf7a964d2 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9853ed0b8a4f : ¬ Clean ([1,2,4,6] : List Int) ∧ jumps ([1,2,4,6] : List Int) = true ∧ ∃ l a b r, ([1,2,4,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3788d415c90e : ¬ Clean ([1,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74] : List Int) ∧ jumps ([1,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74] : List Int) = true ∧ ∃ l a b r, ([1,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e0b3644cd1fd : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
/-- 29.2.1966 is not a Gregorian date: month 2 of 1966 has fewer than 29 days. -/
theorem date_1966_2_29 : ¬ greg 1966 2 29 ∧ monthDays 1966 2 < 29 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 29.2.1963 is not a Gregorian date: month 2 of 1963 has fewer than 29 days. -/
theorem date_1963_2_29 : ¬ greg 1963 2 29 ∧ monthDays 1963 2 < 29 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.11.1988 is not a Gregorian date: month 11 of 1988 has fewer than 31 days. -/
theorem date_1988_11_31 : ¬ greg 1988 11 31 ∧ monthDays 1988 11 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.6.1990 is not a Gregorian date: month 6 of 1990 has fewer than 31 days. -/
theorem date_1990_6_31 : ¬ greg 1990 6 31 ∧ monthDays 1990 6 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.6.2000 is not a Gregorian date: month 6 of 2000 has fewer than 31 days. -/
theorem date_2000_6_31 : ¬ greg 2000 6 31 ∧ monthDays 2000 6 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.6.2005 is not a Gregorian date: month 6 of 2005 has fewer than 31 days. -/
theorem date_2005_6_31 : ¬ greg 2005 6 31 ∧ monthDays 2005 6 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.11.1948 is not a Gregorian date: month 11 of 1948 has fewer than 31 days. -/
theorem date_1948_11_31 : ¬ greg 1948 11 31 ∧ monthDays 1948 11 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
end National.DefCZ
