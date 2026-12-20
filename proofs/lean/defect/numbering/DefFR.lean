-- proof-id: pf-a8adc65b198a
import NatCore
import NatData
/-! Defect theorems for `fr` (check national, 17 Dec 2026): each exception of a national theorem in a
candidate class, with its witness. Statements are about the extracted labels / dates (see defects/fr.jsonl for spans). -/
namespace National.DefFR
open National Juris
open scoped National.Data
set_option maxRecDepth 100000
set_option maxHeartbeats 0
set_option Elab.async false

theorem art_repeat_9f57db25fa20 : ¬ Clean ([1,1,2,6,7,8,9,10,11,12,13,14,15,16,17,30,32,35,36,37,39,40,41,42,43,44,45,46,49,50,51,52,60,71,72,73,74,124,126,127,128,129,130,131,137,138,139,145,146,147,149,150,151,152,153,154,165,166,167,169,170,190,191,192,193,199,200,201,202,204,212,213,214,215,216,217,218,219] : List Int) ∧ doubled ([1,1,2,6,7,8,9,10,11,12,13,14,15,16,17,30,32,35,36,37,39,40,41,42,43,44,45,46,49,50,51,52,60,71,72,73,74,124,126,127,128,129,130,131,137,138,139,145,146,147,149,150,151,152,153,154,165,166,167,169,170,190,191,192,193,199,200,201,202,204,212,213,214,215,216,217,218,219] : List Int) = true ∧ ∃ l r, ([1,1,2,6,7,8,9,10,11,12,13,14,15,16,17,30,32,35,36,37,39,40,41,42,43,44,45,46,49,50,51,52,60,71,72,73,74,124,126,127,128,129,130,131,137,138,139,145,146,147,149,150,151,152,153,154,165,166,167,169,170,190,191,192,193,199,200,201,202,204,212,213,214,215,216,217,218,219] : List Int) = l ++ (1 : Int) :: (1 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_c243b5f55421 : ¬ Clean ([1,2,4,5,6,7,8,9] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e522cc358a10 : ¬ Clean ([1,3,4,5,6,7,8] : List Int) ∧ jumps ([1,3,4,5,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_11a5c5ecd37f : ¬ Clean ([1,2,4,5] : List Int) ∧ jumps ([1,2,4,5] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bfe000c5cbbb : ¬ Clean ([1,2,3,4,5,7] : List Int) ∧ jumps ([1,2,3,4,5,7] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ab0136b09fff : ¬ Clean ([1,2,3,6,7,8] : List Int) ∧ jumps ([1,2,3,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_923caac27476 : ¬ Clean ([1,4,5,6] : List Int) ∧ jumps ([1,4,5,6] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_229688a0c591 : ¬ Clean ([1,2,3,3] : List Int) ∧ doubled ([1,2,3,3] : List Int) = true ∧ ∃ l r, ([1,2,3,3] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_594ce4a888d3 : ¬ Clean ([1,2,4] : List Int) ∧ jumps ([1,2,4] : List Int) = true ∧ ∃ l a b r, ([1,2,4] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1f8e41b351ee : ¬ Clean ([1,2,3,4,5,8] : List Int) ∧ jumps ([1,2,3,4,5,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_654c974c9054 : ¬ Clean ([1,2,2] : List Int) ∧ doubled ([1,2,2] : List Int) = true ∧ ∃ l r, ([1,2,2] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_d40430729c70 : ¬ Clean ([1,3] : List Int) ∧ jumps ([1,3] : List Int) = true ∧ ∃ l a b r, ([1,3] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_88b37d05b7bc : ¬ Clean ([2,3,4,5,6,7,9] : List Int) ∧ jumps ([2,3,4,5,6,7,9] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,6,7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_061aba38e597 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fa87ec31fee9 : ¬ Clean ([1,2,3,4,6] : List Int) ∧ jumps ([1,2,3,4,6] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5e84c13b0e85 : ¬ Clean ([1,2,3,4,5,6,7,9,10,11,12,13,14] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7b1b36b202a9 : ¬ Clean ([1,2,15,16,17,18,20,21,22,24,25,26] : List Int) ∧ jumps ([1,2,15,16,17,18,20,21,22,24,25,26] : List Int) = true ∧ ∃ l a b r, ([1,2,15,16,17,18,20,21,22,24,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d7903f51b1bb : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12,13,14,19,20,21,31,39] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12,13,14,19,20,21,31,39] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12,13,14,19,20,21,31,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_56c492d96424 : ¬ Clean ([1,2,16,20,21,22,24,25,26] : List Int) ∧ jumps ([1,2,16,20,21,22,24,25,26] : List Int) = true ∧ ∃ l a b r, ([1,2,16,20,21,22,24,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8a8f3fd4d023 : ¬ Clean ([1,3,4,5,6] : List Int) ∧ jumps ([1,3,4,5,6] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7c819b16b9e2 : ¬ Clean ([1,2,3,5,6,7,8,9] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f5b101e256e2 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_34371ea6235c : ¬ Clean ([1,2,3,5,6,7] : List Int) ∧ jumps ([1,2,3,5,6,7] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e231e0bcf29f : ¬ Clean ([1,2,3,5] : List Int) ∧ jumps ([1,2,3,5] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_83fbf542c3b8 : ¬ Clean ([1,2,12] : List Int) ∧ jumps ([1,2,12] : List Int) = true ∧ ∃ l a b r, ([1,2,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_c7c3a2b316c9 : ¬ Clean ([1,2,2,21,22] : List Int) ∧ doubled ([1,2,2,21,22] : List Int) = true ∧ ∃ l r, ([1,2,2,21,22] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_c7ccd6a58c16 : ¬ Clean ([1,2,3,4,28,29] : List Int) ∧ jumps ([1,2,3,4,28,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_42de62974ae1 : ¬ Clean ([1,2,32] : List Int) ∧ jumps ([1,2,32] : List Int) = true ∧ ∃ l a b r, ([1,2,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4970d0734478 : ¬ Clean ([1,2,4,41,42] : List Int) ∧ jumps ([1,2,4,41,42] : List Int) = true ∧ ∃ l a b r, ([1,2,4,41,42] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fff4aac3340d : ¬ Clean ([1,2,5] : List Int) ∧ jumps ([1,2,5] : List Int) = true ∧ ∃ l a b r, ([1,2,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_85fa8e091b81 : ¬ Clean ([1,2,6,7] : List Int) ∧ jumps ([1,2,6,7] : List Int) = true ∧ ∃ l a b r, ([1,2,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a0cfa4ae874e : ¬ Clean ([1,2,11] : List Int) ∧ jumps ([1,2,11] : List Int) = true ∧ ∃ l a b r, ([1,2,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e16e1177c4b9 : ¬ Clean ([1,2,12,13,131,132,133] : List Int) ∧ jumps ([1,2,12,13,131,132,133] : List Int) = true ∧ ∃ l a b r, ([1,2,12,13,131,132,133] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c451fca6ced6 : ¬ Clean ([1,2,152] : List Int) ∧ jumps ([1,2,152] : List Int) = true ∧ ∃ l a b r, ([1,2,152] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8b4d695aa341 : ¬ Clean ([1,2,16,161] : List Int) ∧ jumps ([1,2,16,161] : List Int) = true ∧ ∃ l a b r, ([1,2,16,161] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f5230926261f : ¬ Clean ([1,2,162] : List Int) ∧ jumps ([1,2,162] : List Int) = true ∧ ∃ l a b r, ([1,2,162] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e0fd5e3fbdbb : ¬ Clean ([1,2,3,163] : List Int) ∧ jumps ([1,2,3,163] : List Int) = true ∧ ∃ l a b r, ([1,2,3,163] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5d7fbede6282 : ¬ Clean ([1,2,17,171] : List Int) ∧ jumps ([1,2,17,171] : List Int) = true ∧ ∃ l a b r, ([1,2,17,171] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_54681f807b4c : ¬ Clean ([1,2,172,173,174] : List Int) ∧ jumps ([1,2,172,173,174] : List Int) = true ∧ ∃ l a b r, ([1,2,172,173,174] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d6cd1ea697a6 : ¬ Clean ([1,2,18,181] : List Int) ∧ jumps ([1,2,18,181] : List Int) = true ∧ ∃ l a b r, ([1,2,18,181] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_30ee4491d272 : ¬ Clean ([1,2,182] : List Int) ∧ jumps ([1,2,182] : List Int) = true ∧ ∃ l a b r, ([1,2,182] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5cbfa522097e : ¬ Clean ([1,2,3,211] : List Int) ∧ jumps ([1,2,3,211] : List Int) = true ∧ ∃ l a b r, ([1,2,3,211] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_509b12f228cb : ¬ Clean ([1,2,3,212,213] : List Int) ∧ jumps ([1,2,3,212,213] : List Int) = true ∧ ∃ l a b r, ([1,2,3,212,213] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c88ff9c67a34 : ¬ Clean ([1,2,3,215] : List Int) ∧ jumps ([1,2,3,215] : List Int) = true ∧ ∃ l a b r, ([1,2,3,215] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5d6732739095 : ¬ Clean ([1,2,3,4,5,217] : List Int) ∧ jumps ([1,2,3,4,5,217] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,217] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0a284449911b : ¬ Clean ([1,2,3,221] : List Int) ∧ jumps ([1,2,3,221] : List Int) = true ∧ ∃ l a b r, ([1,2,3,221] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4e59da1f0af7 : ¬ Clean ([1,2,3,224] : List Int) ∧ jumps ([1,2,3,224] : List Int) = true ∧ ∃ l a b r, ([1,2,3,224] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_491fad8d68fc : ¬ Clean ([1,2,3,225] : List Int) ∧ jumps ([1,2,3,225] : List Int) = true ∧ ∃ l a b r, ([1,2,3,225] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4211d1f6198f : ¬ Clean ([1,2,3,231,232] : List Int) ∧ jumps ([1,2,3,231,232] : List Int) = true ∧ ∃ l a b r, ([1,2,3,231,232] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_474d3bbc70a0 : ¬ Clean ([1,2,313] : List Int) ∧ jumps ([1,2,313] : List Int) = true ∧ ∃ l a b r, ([1,2,313] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_48d49b3fcc1b : ¬ Clean ([1,2,314] : List Int) ∧ jumps ([1,2,314] : List Int) = true ∧ ∃ l a b r, ([1,2,314] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fe45372114e7 : ¬ Clean ([1,2,322,323] : List Int) ∧ jumps ([1,2,322,323] : List Int) = true ∧ ∃ l a b r, ([1,2,322,323] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_aac59ac8dabd : ¬ Clean ([1,2,326] : List Int) ∧ jumps ([1,2,326] : List Int) = true ∧ ∃ l a b r, ([1,2,326] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9a088faa0546 : ¬ Clean ([1,2,327,328] : List Int) ∧ jumps ([1,2,327,328] : List Int) = true ∧ ∃ l a b r, ([1,2,327,328] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f0454326caa4 : ¬ Clean ([1,2,33,331,332] : List Int) ∧ jumps ([1,2,33,331,332] : List Int) = true ∧ ∃ l a b r, ([1,2,33,331,332] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_341e7bb6d34f : ¬ Clean ([1,2,333] : List Int) ∧ jumps ([1,2,333] : List Int) = true ∧ ∃ l a b r, ([1,2,333] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3c42ddecb8fe : ¬ Clean ([1,2,41,411] : List Int) ∧ jumps ([1,2,41,411] : List Int) = true ∧ ∃ l a b r, ([1,2,41,411] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9bd9e82dbcf7 : ¬ Clean ([1,2,3,412] : List Int) ∧ jumps ([1,2,3,412] : List Int) = true ∧ ∃ l a b r, ([1,2,3,412] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d57b902d1a3b : ¬ Clean ([1,2,3,413] : List Int) ∧ jumps ([1,2,3,413] : List Int) = true ∧ ∃ l a b r, ([1,2,3,413] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b350c49b6d64 : ¬ Clean ([1,2,3,414] : List Int) ∧ jumps ([1,2,3,414] : List Int) = true ∧ ∃ l a b r, ([1,2,3,414] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7e85ec0a630c : ¬ Clean ([1,2,415] : List Int) ∧ jumps ([1,2,415] : List Int) = true ∧ ∃ l a b r, ([1,2,415] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5d64bba69dbf : ¬ Clean ([1,2,416] : List Int) ∧ jumps ([1,2,416] : List Int) = true ∧ ∃ l a b r, ([1,2,416] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_581a677012a2 : ¬ Clean ([1,2,3,417] : List Int) ∧ jumps ([1,2,3,417] : List Int) = true ∧ ∃ l a b r, ([1,2,3,417] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_95282a4ac0de : ¬ Clean ([1,2,3,418] : List Int) ∧ jumps ([1,2,3,418] : List Int) = true ∧ ∃ l a b r, ([1,2,3,418] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bfefaf98f06d : ¬ Clean ([1,2,419] : List Int) ∧ jumps ([1,2,419] : List Int) = true ∧ ∃ l a b r, ([1,2,419] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ee8fe3c73751 : ¬ Clean ([1,2,423] : List Int) ∧ jumps ([1,2,423] : List Int) = true ∧ ∃ l a b r, ([1,2,423] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b0e7c680f925 : ¬ Clean ([1,2,424] : List Int) ∧ jumps ([1,2,424] : List Int) = true ∧ ∃ l a b r, ([1,2,424] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e42d759fe6d3 : ¬ Clean ([1,2,425] : List Int) ∧ jumps ([1,2,425] : List Int) = true ∧ ∃ l a b r, ([1,2,425] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c1dd6685ed37 : ¬ Clean ([1,2,3,512] : List Int) ∧ jumps ([1,2,3,512] : List Int) = true ∧ ∃ l a b r, ([1,2,3,512] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_452a71f4623e : ¬ Clean ([1,2,3,4,5,6,7,522] : List Int) ∧ jumps ([1,2,3,4,5,6,7,522] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,522] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6e0a31c48c17 : ¬ Clean ([1,2,3,523] : List Int) ∧ jumps ([1,2,3,523] : List Int) = true ∧ ∃ l a b r, ([1,2,3,523] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4295a39d60e9 : ¬ Clean ([1,2,53,531] : List Int) ∧ jumps ([1,2,53,531] : List Int) = true ∧ ∃ l a b r, ([1,2,53,531] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3427f0743f77 : ¬ Clean ([1,2,54,541] : List Int) ∧ jumps ([1,2,54,541] : List Int) = true ∧ ∃ l a b r, ([1,2,54,541] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3acd069ed241 : ¬ Clean ([1,2,552] : List Int) ∧ jumps ([1,2,552] : List Int) = true ∧ ∃ l a b r, ([1,2,552] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6307be5d76aa : ¬ Clean ([1,2,3,553] : List Int) ∧ jumps ([1,2,3,553] : List Int) = true ∧ ∃ l a b r, ([1,2,3,553] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e83fb6c9a61a : ¬ Clean ([1,2,56,561] : List Int) ∧ jumps ([1,2,56,561] : List Int) = true ∧ ∃ l a b r, ([1,2,56,561] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1d8f70f59ab8 : ¬ Clean ([1,2,3,562] : List Int) ∧ jumps ([1,2,3,562] : List Int) = true ∧ ∃ l a b r, ([1,2,3,562] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5c9edebb1e89 : ¬ Clean ([1,2,612] : List Int) ∧ jumps ([1,2,612] : List Int) = true ∧ ∃ l a b r, ([1,2,612] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_aed1b27d6788 : ¬ Clean ([1,2,3,622] : List Int) ∧ jumps ([1,2,3,622] : List Int) = true ∧ ∃ l a b r, ([1,2,3,622] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b6b928155038 : ¬ Clean ([1,2,3,63] : List Int) ∧ jumps ([1,2,3,63] : List Int) = true ∧ ∃ l a b r, ([1,2,3,63] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8e822e63c1c5 : ¬ Clean ([1,2,3,64,641,642] : List Int) ∧ jumps ([1,2,3,64,641,642] : List Int) = true ∧ ∃ l a b r, ([1,2,3,64,641,642] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_56b10f4a88a1 : ¬ Clean ([1,2,722] : List Int) ∧ jumps ([1,2,722] : List Int) = true ∧ ∃ l a b r, ([1,2,722] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7859202425a0 : ¬ Clean ([1,2,73,731] : List Int) ∧ jumps ([1,2,73,731] : List Int) = true ∧ ∃ l a b r, ([1,2,73,731] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2509a9a8da1f : ¬ Clean ([1,2,732] : List Int) ∧ jumps ([1,2,732] : List Int) = true ∧ ∃ l a b r, ([1,2,732] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b488e1437aa3 : ¬ Clean ([1,2,3,4,74] : List Int) ∧ jumps ([1,2,3,4,74] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,74] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cd46dffb8ded : ¬ Clean ([1,2,75] : List Int) ∧ jumps ([1,2,75] : List Int) = true ∧ ∃ l a b r, ([1,2,75] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d261ce3e7cb5 : ¬ Clean ([1,2,3,76] : List Int) ∧ jumps ([1,2,3,76] : List Int) = true ∧ ∃ l a b r, ([1,2,3,76] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9209e7a12b7b : ¬ Clean ([1,2,3,77,771,772] : List Int) ∧ jumps ([1,2,3,77,771,772] : List Int) = true ∧ ∃ l a b r, ([1,2,3,77,771,772] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b749fd8bfc5c : ¬ Clean ([1,2,3,78,781] : List Int) ∧ jumps ([1,2,3,78,781] : List Int) = true ∧ ∃ l a b r, ([1,2,3,78,781] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5c5044df2e4d : ¬ Clean ([1,2,3,782] : List Int) ∧ jumps ([1,2,3,782] : List Int) = true ∧ ∃ l a b r, ([1,2,3,782] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7bbdfd700286 : ¬ Clean ([1,5,6,7,8] : List Int) ∧ jumps ([1,5,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,5,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_262e8db2315c : ¬ Clean ([1,2,2,3] : List Int) ∧ doubled ([1,2,2,3] : List Int) = true ∧ ∃ l r, ([1,2,2,3] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_f0938464d9d0 : ¬ Clean ([2,2,3] : List Int) ∧ doubled ([2,2,3] : List Int) = true ∧ ∃ l r, ([2,2,3] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_3f4eafdcc92c : ¬ Clean ([1,2,3,5,6] : List Int) ∧ jumps ([1,2,3,5,6] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_a15cefa77369 : ¬ Clean ([2,2,2] : List Int) ∧ doubled ([2,2,2] : List Int) = true ∧ ∃ l r, ([2,2,2] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_406a5e5f88f4 : ¬ Clean ([1,2,2,3,4,5,6,7,8,9] : List Int) ∧ doubled ([1,2,2,3,4,5,6,7,8,9] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6,7,8,9] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_267e6957582c : ¬ Clean ([1,2,3,4,7,10,11] : List Int) ∧ jumps ([1,2,3,4,7,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,7,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3d9d2d7328ad : ¬ Clean ([1,2,3,4,5,6,8,9,10,11,12] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4cc0632a44cb : ¬ Clean ([2,4,5] : List Int) ∧ jumps ([2,4,5] : List Int) = true ∧ ∃ l a b r, ([2,4,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_bd15908a86ae : ¬ Clean ([2,2,3,4,5] : List Int) ∧ doubled ([2,2,3,4,5] : List Int) = true ∧ ∃ l r, ([2,2,3,4,5] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_350be7aad5ec : ¬ Clean ([1,2,4,6,7,8,9] : List Int) ∧ jumps ([1,2,4,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,4,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6bd0f9f35db4 : ¬ Clean ([1,2,4,5,6,7] : List Int) ∧ jumps ([1,2,4,5,6,7] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_d3365dd661cf : ¬ Clean ([2,2] : List Int) ∧ doubled ([2,2] : List Int) = true ∧ ∃ l r, ([2,2] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_b4dac0f0bc26 : ¬ Clean ([1,2,3,4,4,5] : List Int) ∧ doubled ([1,2,3,4,4,5] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,5] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_b542a7d8d040 : ¬ Clean ([1,2,2,2] : List Int) ∧ doubled ([1,2,2,2] : List Int) = true ∧ ∃ l r, ([1,2,2,2] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_4be675660581 : ¬ Clean ([2,2,2,3] : List Int) ∧ doubled ([2,2,2,3] : List Int) = true ∧ ∃ l r, ([2,2,2,3] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_0eb45ed665af : ¬ Clean ([2,5] : List Int) ∧ jumps ([2,5] : List Int) = true ∧ ∃ l a b r, ([2,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_62c1d3f92602 : ¬ Clean ([1,2,2,3,4,5,6,7,8] : List Int) ∧ doubled ([1,2,2,3,4,5,6,7,8] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6,7,8] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_2db5b2422aed : ¬ Clean ([1,2,3,4,5,7,8,9] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5133c0bc7fcd : ¬ Clean ([1,2,3,4,6,7] : List Int) ∧ jumps ([1,2,3,4,6,7] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_60ce7d402e4e : ¬ Clean ([1,2,3,4,7,8,9,10,11,12,13,14,15,16] : List Int) ∧ jumps ([1,2,3,4,7,8,9,10,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,7,8,9,10,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_354007da07b6 : ¬ Clean ([1,3,4,5,6,7,8,9,10,11,12,13] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fc32ae064f1e : ¬ Clean ([1,2,5,6] : List Int) ∧ jumps ([1,2,5,6] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_45d7891cbf08 : ¬ Clean ([2,4] : List Int) ∧ jumps ([2,4] : List Int) = true ∧ ∃ l a b r, ([2,4] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4fbb504dc79d : ¬ Clean ([1,4] : List Int) ∧ jumps ([1,4] : List Int) = true ∧ ∃ l a b r, ([1,4] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_2c837dcdbf5c : ¬ Clean ([1,2,3,4,5,6,7,7] : List Int) ∧ doubled ([1,2,3,4,5,6,7,7] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,7] : List Int) = l ++ (7 : Int) :: (7 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_3e8454915ed0 : ¬ Clean ([1,5] : List Int) ∧ jumps ([1,5] : List Int) = true ∧ ∃ l a b r, ([1,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6b9e74241aea : ¬ Clean ([1,3,4,6,7] : List Int) ∧ jumps ([1,3,4,6,7] : List Int) = true ∧ ∃ l a b r, ([1,3,4,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dcaf830ef0b5 : ¬ Clean ([1,2,4,5,6] : List Int) ∧ jumps ([1,2,4,5,6] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f2304f9945ae : ¬ Clean ([1,2,12,13,14,15] : List Int) ∧ jumps ([1,2,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9fbde5af7d1a : ¬ Clean ([1,3,4] : List Int) ∧ jumps ([1,3,4] : List Int) = true ∧ ∃ l a b r, ([1,3,4] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fa7d4348fcf9 : ¬ Clean ([1,3,5] : List Int) ∧ jumps ([1,3,5] : List Int) = true ∧ ∃ l a b r, ([1,3,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_04f7a13d95dd : ¬ Clean ([1,2,2,3,4] : List Int) ∧ doubled ([1,2,2,3,4] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_211202aff0e4 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29,30,31,32,33,34,35,36,37,38,39,40] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29,30,31,32,33,34,35,36,37,38,39,40] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29,30,31,32,33,34,35,36,37,38,39,40] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b3efe10eca44 : ¬ Clean ([1,3,4,5,6,7,8,9] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9cd810fd060a : ¬ Clean ([1,2,3,4,6,8,9] : List Int) ∧ jumps ([1,2,3,4,6,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3250e8abec62 : ¬ Clean ([1,2,11,12,13,14,15] : List Int) ∧ jumps ([1,2,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_85edfe27704c : ¬ Clean ([1,3,4,5] : List Int) ∧ jumps ([1,3,4,5] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_82bba82f809b : ¬ Clean ([10,11,11,12] : List Int) ∧ doubled ([10,11,11,12] : List Int) = true ∧ ∃ l r, ([10,11,11,12] : List Int) = l ++ (11 : Int) :: (11 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_03f84991956e : ¬ Clean ([1,6] : List Int) ∧ jumps ([1,6] : List Int) = true ∧ ∃ l a b r, ([1,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_bd5cb1c41728 : ¬ Clean ([1,2,2,3,4,5,6] : List Int) ∧ doubled ([1,2,2,3,4,5,6] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_0635840045c5 : ¬ Clean ([2,9,13,19,26,27] : List Int) ∧ jumps ([2,9,13,19,26,27] : List Int) = true ∧ ∃ l a b r, ([2,9,13,19,26,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ef4fa7b9c972 : ¬ Clean ([2,3,5] : List Int) ∧ jumps ([2,3,5] : List Int) = true ∧ ∃ l a b r, ([2,3,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a9ddbda16322 : ¬ Clean ([48,51,52,54,55,56,57,58] : List Int) ∧ jumps ([48,51,52,54,55,56,57,58] : List Int) = true ∧ ∃ l a b r, ([48,51,52,54,55,56,57,58] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cc1752014729 : ¬ Clean ([3,7] : List Int) ∧ jumps ([3,7] : List Int) = true ∧ ∃ l a b r, ([3,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_16461ce844fe : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_03dd054904c4 : ¬ Clean ([2,3,4,5,6,7,8,9,10,11,12,13,15,16] : List Int) ∧ jumps ([2,3,4,5,6,7,8,9,10,11,12,13,15,16] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,6,7,8,9,10,11,12,13,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2d873bb861cc : ¬ Clean ([1,4,11] : List Int) ∧ jumps ([1,4,11] : List Int) = true ∧ ∃ l a b r, ([1,4,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_66f7f2ce250d : ¬ Clean ([1,2,3,4,6,9] : List Int) ∧ jumps ([1,2,3,4,6,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ef4b9a94c66a : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28,29] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ab24325bb946 : ¬ Clean ([1,2,3,4,5,6,7,9,10,11,12] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9d055f62be2e : ¬ Clean ([2,4,5,6,7,8,9,10,11] : List Int) ∧ jumps ([2,4,5,6,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([2,4,5,6,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7b294471e553 : ¬ Clean ([1,2,3,5,6,7,8] : List Int) ∧ jumps ([1,2,3,5,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7b5a2d2ea38c : ¬ Clean ([4,7,8,10,11] : List Int) ∧ jumps ([4,7,8,10,11] : List Int) = true ∧ ∃ l a b r, ([4,7,8,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_d1d9856a2d34 : ¬ Clean ([1,2,3,3,4] : List Int) ∧ doubled ([1,2,3,3,4] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_c7e250b483d9 : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b90c275aab3a : ¬ Clean ([1,2,4,5,6,7,8,9,10,12,13,14,15] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8cc42621c6ee : ¬ Clean ([1,3,4,5,6,8,9,10] : List Int) ∧ jumps ([1,3,4,5,6,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9cdf2925dfb6 : ¬ Clean ([2,3,4,5,6,8,9,10,11,12] : List Int) ∧ jumps ([2,3,4,5,6,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,6,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_210e1239fb8c : ¬ Clean ([1,3,4,5,6,7] : List Int) ∧ jumps ([1,3,4,5,6,7] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_442a34734bc3 : ¬ Clean ([1,2,5,6,7] : List Int) ∧ jumps ([1,2,5,6,7] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d35a32046741 : ¬ Clean ([2,7,8,10,11] : List Int) ∧ jumps ([2,7,8,10,11] : List Int) = true ∧ ∃ l a b r, ([2,7,8,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7f808b8d247e : ¬ Clean ([1,2,3,4,6,7,8,9,10,11] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0e3f0685d959 : ¬ Clean ([1,4,7,9,11] : List Int) ∧ jumps ([1,4,7,9,11] : List Int) = true ∧ ∃ l a b r, ([1,4,7,9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c6cd803b40fd : ¬ Clean ([1,3,4,5,6,7,9] : List Int) ∧ jumps ([1,3,4,5,6,7,9] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5b31d3b6bde4 : ¬ Clean ([3,4,6] : List Int) ∧ jumps ([3,4,6] : List Int) = true ∧ ∃ l a b r, ([3,4,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b04bc1930649 : ¬ Clean ([1,4,5,6,8,9,10,11,12,13] : List Int) ∧ jumps ([1,4,5,6,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fb952fcc7f95 : ¬ Clean ([1,2,3,4,6,7,8,9] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e90c561194de : ¬ Clean ([1,2,3,4,5,9,10,11] : List Int) ∧ jumps ([1,2,3,4,5,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_a1208f0bc529 : ¬ Clean ([1,2,2,3,4,5,6,7] : List Int) ∧ doubled ([1,2,2,3,4,5,6,7] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6,7] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_a30cf9613fa5 : ¬ Clean ([1,2,4,5,6,7,8,9,10,12,13] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_716b153f9116 : ¬ Clean ([1,2,3,4,5,8,9] : List Int) ∧ jumps ([1,2,3,4,5,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5cd6718361c8 : ¬ Clean ([1,2,3,4,5,6,7,9] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_232a3a352f25 : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12,13] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_032411250725 : ¬ Clean ([1,2,3,4,5,6,11] : List Int) ∧ jumps ([1,2,3,4,5,6,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0f2c9ab865fb : ¬ Clean ([1,2,4,5,6,7,8,9,10] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2f72eafbb616 : ¬ Clean ([1,2,3,4,5,6,11,12] : List Int) ∧ jumps ([1,2,3,4,5,6,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_976277112a3d : ¬ Clean ([1,2,3,4,4,5,6,7] : List Int) ∧ doubled ([1,2,3,4,4,5,6,7] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,5,6,7] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_963399ad0559 : ¬ Clean ([1,2,3,4,5,5,6] : List Int) ∧ doubled ([1,2,3,4,5,5,6] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,5,6] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_5245f529b9f9 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,80,81,82,83,84,85] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,80,81,82,83,84,85] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,80,81,82,83,84,85] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_41d1246c9dbb : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_030c3092ef11 : ¬ Clean ([8,9,10,14,15,17,19,22,24,25,28,29,34,36,37,40,41,43,45,48,51,52,53,56,57,58,59] : List Int) ∧ jumps ([8,9,10,14,15,17,19,22,24,25,28,29,34,36,37,40,41,43,45,48,51,52,53,56,57,58,59] : List Int) = true ∧ ∃ l a b r, ([8,9,10,14,15,17,19,22,24,25,28,29,34,36,37,40,41,43,45,48,51,52,53,56,57,58,59] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_c55ed1907efc : ¬ Clean ([1,2,3,4,4] : List Int) ∧ doubled ([1,2,3,4,4] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_bcc37ed2dfd8 : ¬ Clean ([1,2,3,6,7,8,9,10] : List Int) ∧ jumps ([1,2,3,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_78d1a160a36e : ¬ Clean ([1,3,4,5,6,7,8,9,10,11,12] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2a38d20e8c03 : ¬ Clean ([3,6,7,12] : List Int) ∧ jumps ([3,6,7,12] : List Int) = true ∧ ∃ l a b r, ([3,6,7,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_96ea0e1bdfcb : ¬ Clean ([1,2,3,4,6,7,8,9,10] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_61f49b86fd71 : ¬ Clean ([1,2,3,7,8,9] : List Int) ∧ jumps ([1,2,3,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_d61a3c21d0c9 : ¬ Clean ([2,2,2,2] : List Int) ∧ doubled ([2,2,2,2] : List Int) = true ∧ ∃ l r, ([2,2,2,2] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_38fb3078e0d8 : ¬ Clean ([2,3,4,5,12] : List Int) ∧ jumps ([2,3,4,5,12] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_e55a440b85b0 : ¬ Clean ([1,2,2,3,4,5] : List Int) ∧ doubled ([1,2,2,3,4,5] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_0b5745e4c467 : ¬ Clean ([3,3,3,3] : List Int) ∧ doubled ([3,3,3,3] : List Int) = true ∧ ∃ l r, ([3,3,3,3] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_1a409a12ec9e : ¬ Clean ([1,2,3,3,4,5,6,7] : List Int) ∧ doubled ([1,2,3,3,4,5,6,7] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,5,6,7] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_c7c6abb7e0ee : ¬ Clean ([1,2,4,5,7,8,9,10] : List Int) ∧ jumps ([1,2,4,5,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_04de8bb3d50e : ¬ Clean ([1,2,9,10,11,12,13] : List Int) ∧ jumps ([1,2,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_b9d0a5bdd890 : ¬ Clean ([1,2,3,4,5,6,6] : List Int) ∧ doubled ([1,2,3,4,5,6,6] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,6] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_dda59170e1f9 : ¬ Clean ([1,2,3,5,6,8] : List Int) ∧ jumps ([1,2,3,5,6,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_de98d95d3413 : ¬ Clean ([1,2,3,3,3,3,3,4,4,5,6,7,8,9] : List Int) ∧ doubled ([1,2,3,3,3,3,3,4,4,5,6,7,8,9] : List Int) = true ∧ ∃ l r, ([1,2,3,3,3,3,3,4,4,5,6,7,8,9] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_04eefd836eaa : ¬ Clean ([1,2,5,6,7,8,9] : List Int) ∧ jumps ([1,2,5,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ca3f13c4ccac : ¬ Clean ([1,2,3,4,5,6,8] : List Int) ∧ jumps ([1,2,3,4,5,6,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_28f72ea92531 : ¬ Clean ([1,2,6] : List Int) ∧ jumps ([1,2,6] : List Int) = true ∧ ∃ l a b r, ([1,2,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_b4e589e64273 : ¬ Clean ([1,2,3,3,3,3,3,3,3,3,3,3,3,3,3] : List Int) ∧ doubled ([1,2,3,3,3,3,3,3,3,3,3,3,3,3,3] : List Int) = true ∧ ∃ l r, ([1,2,3,3,3,3,3,3,3,3,3,3,3,3,3] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_002b8cb4749d : ¬ Clean ([1,2,4,5,6,7,8] : List Int) ∧ jumps ([1,2,4,5,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4f31ad8161ae : ¬ Clean ([1,2,5,6,7,8] : List Int) ∧ jumps ([1,2,5,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_2a71a6e8046f : ¬ Clean ([5,22,22,22,22,22,22,22,22,22,22,22,22,40,40,40,40,40,40,41,60,60,60,60,60,60,60,60,60,60,60,61,61,61,62,62,63,63,63,63,63,63,63,63,63,63,63,63,63,63,63,63,63,64,64,64,64,74,74,74,74,74,74,74,74,75,85,90,90,90,90,90,92,92,92,92,92,92,92,92,92,92,92,92,92,92,92,92,92,92,92,92,92,92,92,92,93] : List Int) ∧ doubled ([5,22,22,22,22,22,22,22,22,22,22,22,22,40,40,40,40,40,40,41,60,60,60,60,60,60,60,60,60,60,60,61,61,61,62,62,63,63,63,63,63,63,63,63,63,63,63,63,63,63,63,63,63,64,64,64,64,74,74,74,74,74,74,74,74,75,85,90,90,90,90,90,92,92,92,92,92,92,92,92,92,92,92,92,92,92,92,92,92,92,92,92,92,92,92,92,93] : List Int) = true ∧ ∃ l r, ([5,22,22,22,22,22,22,22,22,22,22,22,22,40,40,40,40,40,40,41,60,60,60,60,60,60,60,60,60,60,60,61,61,61,62,62,63,63,63,63,63,63,63,63,63,63,63,63,63,63,63,63,63,64,64,64,64,74,74,74,74,74,74,74,74,75,85,90,90,90,90,90,92,92,92,92,92,92,92,92,92,92,92,92,92,92,92,92,92,92,92,92,92,92,92,92,93] : List Int) = l ++ (22 : Int) :: (22 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_16e673203a75 : ¬ Clean ([1,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,51,51,51,51,51,51,51,51,51,51,51,51,51,51,51,51,52,52,52,52,52,52,52,52,52,52,52,52,52,52,55,55,55,55,55,55,55,55,55,55,55,55,55,63,92] : List Int) ∧ doubled ([1,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,51,51,51,51,51,51,51,51,51,51,51,51,51,51,51,51,52,52,52,52,52,52,52,52,52,52,52,52,52,52,55,55,55,55,55,55,55,55,55,55,55,55,55,63,92] : List Int) = true ∧ ∃ l r, ([1,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,51,51,51,51,51,51,51,51,51,51,51,51,51,51,51,51,52,52,52,52,52,52,52,52,52,52,52,52,52,52,55,55,55,55,55,55,55,55,55,55,55,55,55,63,92] : List Int) = l ++ (15 : Int) :: (15 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_1539bd3244a7 : ¬ Clean ([1,3,3] : List Int) ∧ doubled ([1,3,3] : List Int) = true ∧ ∃ l r, ([1,3,3] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_9b98b6c6ba1f : ¬ Clean ([4,4,4,4,4,4,4] : List Int) ∧ doubled ([4,4,4,4,4,4,4] : List Int) = true ∧ ∃ l r, ([4,4,4,4,4,4,4] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_3bf5402709d7 : ¬ Clean ([1,2,3,4,5,6,12,12,12,12,12] : List Int) ∧ doubled ([1,2,3,4,5,6,12,12,12,12,12] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,12,12,12,12,12] : List Int) = l ++ (12 : Int) :: (12 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_d4ee1287dab9 : ¬ Clean ([15,15,15,15,15] : List Int) ∧ doubled ([15,15,15,15,15] : List Int) = true ∧ ∃ l r, ([15,15,15,15,15] : List Int) = l ++ (15 : Int) :: (15 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_c60a31f8fdee : ¬ Clean ([1,2,3,5,6,7,9] : List Int) ∧ jumps ([1,2,3,5,6,7,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9a77a0611396 : ¬ Clean ([2,3,4,7,8] : List Int) ∧ jumps ([2,3,4,7,8] : List Int) = true ∧ ∃ l a b r, ([2,3,4,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_db4292daf68f : ¬ Clean ([10,11,12,13,14,73,74,75,85,91] : List Int) ∧ jumps ([10,11,12,13,14,73,74,75,85,91] : List Int) = true ∧ ∃ l a b r, ([10,11,12,13,14,73,74,75,85,91] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_eda1f64990bd : ¬ Clean ([2,3,4,5,7,8] : List Int) ∧ jumps ([2,3,4,5,7,8] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f16f0554083b : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,14,15,16,17,18] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_3bead11bc373 : ¬ Clean ([1,2,3,4,5,6,7,8,8,9,10,10,11,12,13,13] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,8,9,10,10,11,12,13,13] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,8,9,10,10,11,12,13,13] : List Int) = l ++ (8 : Int) :: (8 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_ed22dbdfd76e : ¬ Clean ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_ca7f7eeab0b0 : ¬ Clean ([1,2,3,3,3,4,5,5,6,7,8] : List Int) ∧ doubled ([1,2,3,3,3,4,5,5,6,7,8] : List Int) = true ∧ ∃ l r, ([1,2,3,3,3,4,5,5,6,7,8] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_611aa6c81c92 : ¬ Clean ([1,2,3,5,5,6,7,8,9] : List Int) ∧ doubled ([1,2,3,5,5,6,7,8,9] : List Int) = true ∧ ∃ l r, ([1,2,3,5,5,6,7,8,9] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_ba10ef255984 : ¬ Clean ([1,2,3,3,3,4,4,5,5,6,6,7] : List Int) ∧ doubled ([1,2,3,3,3,4,4,5,5,6,6,7] : List Int) = true ∧ ∃ l r, ([1,2,3,3,3,4,4,5,5,6,6,7] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_a70c972a2858 : ¬ Clean ([1,2,3,3,4,4,5,5,6,6] : List Int) ∧ doubled ([1,2,3,3,4,4,5,5,6,6] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,4,5,5,6,6] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_916e79305e58 : ¬ Clean ([4,6,7] : List Int) ∧ jumps ([4,6,7] : List Int) = true ∧ ∃ l a b r, ([4,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a01f960124dd : ¬ Clean ([3,6,7,8] : List Int) ∧ jumps ([3,6,7,8] : List Int) = true ∧ ∃ l a b r, ([3,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d2207b174b9b : ¬ Clean ([2,3,6,7] : List Int) ∧ jumps ([2,3,6,7] : List Int) = true ∧ ∃ l a b r, ([2,3,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_a5c7634c3906 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,13] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,13] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,13] : List Int) = l ++ (13 : Int) :: (13 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_de6c90ea2cfa : ¬ Clean ([1,2,3,4,5,6,7,12,13,14,15,16,17,18,19,20] : List Int) ∧ jumps ([1,2,3,4,5,6,7,12,13,14,15,16,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,12,13,14,15,16,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_57e19adc4881 : ¬ Clean ([10,11,12,13,14,73,74,75,85] : List Int) ∧ jumps ([10,11,12,13,14,73,74,75,85] : List Int) = true ∧ ∃ l a b r, ([10,11,12,13,14,73,74,75,85] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3deef848fd29 : ¬ Clean ([1,51,52,53,54] : List Int) ∧ jumps ([1,51,52,53,54] : List Int) = true ∧ ∃ l a b r, ([1,51,52,53,54] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d98eb6b4a756 : ¬ Clean ([1,55,56,57,58] : List Int) ∧ jumps ([1,55,56,57,58] : List Int) = true ∧ ∃ l a b r, ([1,55,56,57,58] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d427efcbee67 : ¬ Clean ([64,69] : List Int) ∧ jumps ([64,69] : List Int) = true ∧ ∃ l a b r, ([64,69] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8c5198aaee7a : ¬ Clean ([1,2,6,7,8,9,10,11,12] : List Int) ∧ jumps ([1,2,6,7,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,6,7,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_f9f63735c252 : ¬ Clean ([1,2,3,4,5,5] : List Int) ∧ doubled ([1,2,3,4,5,5] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,5] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_ecd687667697 : ¬ Clean ([1,2,3,4,5,6,7,8,9,12,13] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e2a3d44453d3 : ¬ Clean ([1,5,6,8,12,13,14,15,18,19,22,23,24] : List Int) ∧ jumps ([1,5,6,8,12,13,14,15,18,19,22,23,24] : List Int) = true ∧ ∃ l a b r, ([1,5,6,8,12,13,14,15,18,19,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_69d9dbfab61e : ¬ Clean ([1,9] : List Int) ∧ jumps ([1,9] : List Int) = true ∧ ∃ l a b r, ([1,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c9ea9a1893a0 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,34,35,36,37,38,39,40,41,42,43,46] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,34,35,36,37,38,39,40,41,42,43,46] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,34,35,36,37,38,39,40,41,42,43,46] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_f0832b815306 : ¬ Clean ([1,2,3,3,4,5,6,7,8,9,10] : List Int) ∧ doubled ([1,2,3,3,4,5,6,7,8,9,10] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,5,6,7,8,9,10] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_cc7f4616b9eb : ¬ Clean ([1,2,3,7] : List Int) ∧ jumps ([1,2,3,7] : List Int) = true ∧ ∃ l a b r, ([1,2,3,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_980d1c5d0829 : ¬ Clean ([1,2,9] : List Int) ∧ jumps ([1,2,9] : List Int) = true ∧ ∃ l a b r, ([1,2,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_117705a1f138 : ¬ Clean ([1,2,3,4,5,5,6,7] : List Int) ∧ doubled ([1,2,3,4,5,5,6,7] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,5,6,7] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_e18c14f05083 : ¬ Clean ([48,84] : List Int) ∧ jumps ([48,84] : List Int) = true ∧ ∃ l a b r, ([48,84] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fb3affcbb879 : ¬ Clean ([1,2,4,5,6,8] : List Int) ∧ jumps ([1,2,4,5,6,8] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a9149c976eab : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26,27,28,30,31,32,33] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26,27,28,30,31,32,33] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26,27,28,30,31,32,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_09cc1eb2d494 : ¬ Clean ([1,2,3,6,7] : List Int) ∧ jumps ([1,2,3,6,7] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_aa1f36a52218 : ¬ Clean ([1,971,972,973,974,975,976,987,988] : List Int) ∧ jumps ([1,971,972,973,974,975,976,987,988] : List Int) = true ∧ ∃ l a b r, ([1,971,972,973,974,975,976,987,988] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9b4c1d41028b : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_facfdeaec741 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2533a4cee8bb : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28,29,30,31] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28,29,30,31] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28,29,30,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_0786f9f85fde : ¬ Clean ([8,8] : List Int) ∧ doubled ([8,8] : List Int) = true ∧ ∃ l r, ([8,8] : List Int) = l ++ (8 : Int) :: (8 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_12744334bf69 : ¬ Clean ([1,3,5,6,7] : List Int) ∧ jumps ([1,3,5,6,7] : List Int) = true ∧ ∃ l a b r, ([1,3,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a0987096e29d : ¬ Clean ([1,6,7,8] : List Int) ∧ jumps ([1,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b449d91843df : ¬ Clean ([1,2,3,4,5,7,8,9,10,11] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_aa5f15a46f54 : ¬ Clean ([4,4,4] : List Int) ∧ doubled ([4,4,4] : List Int) = true ∧ ∃ l r, ([4,4,4] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_e111e03417b5 : ¬ Clean ([1,2,3,6] : List Int) ∧ jumps ([1,2,3,6] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_12987e39f4c6 : ¬ Clean ([1,2,3,9,10] : List Int) ∧ jumps ([1,2,3,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c22f4adf7c16 : ¬ Clean ([2,3,4,5,6,7,8,9,10,12,13,14,15] : List Int) ∧ jumps ([2,3,4,5,6,7,8,9,10,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,6,7,8,9,10,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fad30db158ab : ¬ Clean ([8,19] : List Int) ∧ jumps ([8,19] : List Int) = true ∧ ∃ l a b r, ([8,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_5e46f79ec133 : ¬ Clean ([1,2,3,3,4,5,6] : List Int) ∧ doubled ([1,2,3,3,4,5,6] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,5,6] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_f3319d028c92 : ¬ Clean ([1,2,2,2,2,3] : List Int) ∧ doubled ([1,2,2,2,2,3] : List Int) = true ∧ ∃ l r, ([1,2,2,2,2,3] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_d42762dbcaa5 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e2826b8277b4 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f89e5242355c : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_818531740b6a : ¬ Clean ([1,7,8,9,10] : List Int) ∧ jumps ([1,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_11ca18252f0f : ¬ Clean ([1,2,11,12,13] : List Int) ∧ jumps ([1,2,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a63739b25f9a : ¬ Clean ([1,2,3,4,17,18] : List Int) ∧ jumps ([1,2,3,4,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_2ac13cafcc4f : ¬ Clean ([1,2,3,3,3,3,3,4,4,4,5,5,6,7,8,9,9,10,11,12,13,14,15,16,17,18] : List Int) ∧ doubled ([1,2,3,3,3,3,3,4,4,4,5,5,6,7,8,9,9,10,11,12,13,14,15,16,17,18] : List Int) = true ∧ ∃ l r, ([1,2,3,3,3,3,3,4,4,4,5,5,6,7,8,9,9,10,11,12,13,14,15,16,17,18] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_45587e966a56 : ¬ Clean ([1,2,3,3,3,3,3,4,4,4,5,5,6,7,8,9,9,10,11,13,14,15,16] : List Int) ∧ doubled ([1,2,3,3,3,3,3,4,4,4,5,5,6,7,8,9,9,10,11,13,14,15,16] : List Int) = true ∧ ∃ l r, ([1,2,3,3,3,3,3,4,4,4,5,5,6,7,8,9,9,10,11,13,14,15,16] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_7d9621b62338 : ¬ Clean ([1,2,2,3,6,7,8] : List Int) ∧ doubled ([1,2,2,3,6,7,8] : List Int) = true ∧ ∃ l r, ([1,2,2,3,6,7,8] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_dc5483d88f00 : ¬ Clean ([1,2,3,4,8] : List Int) ∧ jumps ([1,2,3,4,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1da29c67f0fe : ¬ Clean ([1,2,10] : List Int) ∧ jumps ([1,2,10] : List Int) = true ∧ ∃ l a b r, ([1,2,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e980f2daccb8 : ¬ Clean ([1,3,5,6] : List Int) ∧ jumps ([1,3,5,6] : List Int) = true ∧ ∃ l a b r, ([1,3,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9a37881c4a67 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_da79226e71c7 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_346bdc447cfb : ¬ Clean ([1,2,3,9] : List Int) ∧ jumps ([1,2,3,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_0782e1d497b1 : ¬ Clean ([1,2,2,10,11,12,13] : List Int) ∧ doubled ([1,2,2,10,11,12,13] : List Int) = true ∧ ∃ l r, ([1,2,2,10,11,12,13] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_f9b53b3cf778 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,39] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,39] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,39] : List Int) = l ++ (39 : Int) :: (39 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_6c6e45e6b04e : ¬ Clean ([1,2,3,4,14] : List Int) ∧ jumps ([1,2,3,4,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7930d89bacf1 : ¬ Clean ([1,2,3,4,21] : List Int) ∧ jumps ([1,2,3,4,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_178ae822a210 : ¬ Clean ([1,2,3,4,7,8,9,10,11,12,13,14,15] : List Int) ∧ jumps ([1,2,3,4,7,8,9,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,7,8,9,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fe8d3b4ccb11 : ¬ Clean ([1,2,3,4,5,6,14,15] : List Int) ∧ jumps ([1,2,3,4,5,6,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_ca6f13bf5dc5 : ¬ Clean ([13,14,14,14,14,14,14,14,14,14] : List Int) ∧ doubled ([13,14,14,14,14,14,14,14,14,14] : List Int) = true ∧ ∃ l r, ([13,14,14,14,14,14,14,14,14,14] : List Int) = l ++ (14 : Int) :: (14 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_5a9aa3b29472 : ¬ Clean ([8,11] : List Int) ∧ jumps ([8,11] : List Int) = true ∧ ∃ l a b r, ([8,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6a29d64825d2 : ¬ Clean ([1,2,3,4,5,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) ∧ jumps ([1,2,3,4,5,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e1c30679c5f1 : ¬ Clean ([1,2,3,4,5,8,9,10] : List Int) ∧ jumps ([1,2,3,4,5,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_53bd7ece60ec : ¬ Clean ([1,2,3,4,7,7] : List Int) ∧ doubled ([1,2,3,4,7,7] : List Int) = true ∧ ∃ l r, ([1,2,3,4,7,7] : List Int) = l ++ (7 : Int) :: (7 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_b06f56a2ca9f : ¬ Clean ([1,2,3,5,7,8,9,10,12,13,14,15] : List Int) ∧ jumps ([1,2,3,5,7,8,9,10,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,7,8,9,10,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7a5cf670d764 : ¬ Clean ([1,2,3,5,6,8,9,10,12,13,14,15] : List Int) ∧ jumps ([1,2,3,5,6,8,9,10,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,8,9,10,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1bfd2397e623 : ¬ Clean ([1,3,4,5,6,7,8,9,10,12,13] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,12,13] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f7e0b8cd0dd5 : ¬ Clean ([3,4,5,6,7,8,9,10,11,12,14,15,16] : List Int) ∧ jumps ([3,4,5,6,7,8,9,10,11,12,14,15,16] : List Int) = true ∧ ∃ l a b r, ([3,4,5,6,7,8,9,10,11,12,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_81650c30f8ec : ¬ Clean ([1,2,3,4,5,5,6,7,8,9,10,11,12,13,14,15,16,17] : List Int) ∧ doubled ([1,2,3,4,5,5,6,7,8,9,10,11,12,13,14,15,16,17] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,5,6,7,8,9,10,11,12,13,14,15,16,17] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_049e7f26c710 : ¬ Clean ([9,10,11,11,13,14,15] : List Int) ∧ doubled ([9,10,11,11,13,14,15] : List Int) = true ∧ ∃ l r, ([9,10,11,11,13,14,15] : List Int) = l ++ (11 : Int) :: (11 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_4058f4d6a47f : ¬ Clean ([1,2,3,4,5,5,6,7,8,9,9,10,11,12,13,14,14,15,16,17,18,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) ∧ doubled ([1,2,3,4,5,5,6,7,8,9,9,10,11,12,13,14,14,15,16,17,18,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,5,6,7,8,9,9,10,11,12,13,14,14,15,16,17,18,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_36d6dea11a06 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_b26b3f671a4e : ¬ Clean ([1,2,2,4,5,6] : List Int) ∧ doubled ([1,2,2,4,5,6] : List Int) = true ∧ ∃ l r, ([1,2,2,4,5,6] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_f0897feb9d85 : ¬ Clean ([422,508] : List Int) ∧ jumps ([422,508] : List Int) = true ∧ ∃ l a b r, ([422,508] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a0cf3a8f9d6a : ¬ Clean ([1,2,3,5,6,7,8,9,10,11] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ad99c5c1ff9d : ¬ Clean ([1,2,3,4,5,6,8,9] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ca8f138b14a4 : ¬ Clean ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_40b07893eebc : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,18] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1e9ce53119ee : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12,13,14,15] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a74aa6441b01 : ¬ Clean ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2a207358b5ad : ¬ Clean ([1,5,6,7,11] : List Int) ∧ jumps ([1,5,6,7,11] : List Int) = true ∧ ∃ l a b r, ([1,5,6,7,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fd21c4b3b61c : ¬ Clean ([1,2,14] : List Int) ∧ jumps ([1,2,14] : List Int) = true ∧ ∃ l a b r, ([1,2,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c6ab7db83b90 : ¬ Clean ([2,3,4,5,6,10] : List Int) ∧ jumps ([2,3,4,5,6,10] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,6,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fe1124b5ee0f : ¬ Clean ([2,4,6] : List Int) ∧ jumps ([2,4,6] : List Int) = true ∧ ∃ l a b r, ([2,4,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ccae91c48279 : ¬ Clean ([11,38] : List Int) ∧ jumps ([11,38] : List Int) = true ∧ ∃ l a b r, ([11,38] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_754769773c89 : ¬ Clean ([2,2,3,3,4,5,5,6,6,7,8,9,10,11,12,14,15,16,17,22,23,24,25,27,28,29,31,31,33,34,35,36,37,37,38,39,40,42] : List Int) ∧ doubled ([2,2,3,3,4,5,5,6,6,7,8,9,10,11,12,14,15,16,17,22,23,24,25,27,28,29,31,31,33,34,35,36,37,37,38,39,40,42] : List Int) = true ∧ ∃ l r, ([2,2,3,3,4,5,5,6,6,7,8,9,10,11,12,14,15,16,17,22,23,24,25,27,28,29,31,31,33,34,35,36,37,37,38,39,40,42] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_14acda5a6b78 : ¬ Clean ([1,2,3,4,4,5,6] : List Int) ∧ doubled ([1,2,3,4,4,5,6] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,5,6] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_4d4d7919871e : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_433205d6bcc8 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c1e6c77b9c1c : ¬ Clean ([1,2,40,41,42,43,44,45,46,47,48,49] : List Int) ∧ jumps ([1,2,40,41,42,43,44,45,46,47,48,49] : List Int) = true ∧ ∃ l a b r, ([1,2,40,41,42,43,44,45,46,47,48,49] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_457db4b4e487 : ¬ Clean ([1,2,3,124,125,126,128,129,130,131,132,133,134,135,136,137,138] : List Int) ∧ jumps ([1,2,3,124,125,126,128,129,130,131,132,133,134,135,136,137,138] : List Int) = true ∧ ∃ l a b r, ([1,2,3,124,125,126,128,129,130,131,132,133,134,135,136,137,138] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_d939299fafc2 : ¬ Clean ([1,2,3,4,5,5,6,7,8] : List Int) ∧ doubled ([1,2,3,4,5,5,6,7,8] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,5,6,7,8] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_681de86b9208 : ¬ Clean ([1,2,3,4,5,6,7,7,8] : List Int) ∧ doubled ([1,2,3,4,5,6,7,7,8] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,7,8] : List Int) = l ++ (7 : Int) :: (7 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_7eaa9424c576 : ¬ Clean ([1,2,3,6,8,11,12,13,15,16,17,18,19,22,23,25,26,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,55,56,57,58] : List Int) ∧ jumps ([1,2,3,6,8,11,12,13,15,16,17,18,19,22,23,25,26,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,55,56,57,58] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,8,11,12,13,15,16,17,18,19,22,23,25,26,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,55,56,57,58] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d496d6cbb0be : ¬ Clean ([1,4,5,9,10] : List Int) ∧ jumps ([1,4,5,9,10] : List Int) = true ∧ ∃ l a b r, ([1,4,5,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_066842220acb : ¬ Clean ([5,6,12,13] : List Int) ∧ jumps ([5,6,12,13] : List Int) = true ∧ ∃ l a b r, ([5,6,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4d6b6ec896bb : ¬ Clean ([1,2,5,8] : List Int) ∧ jumps ([1,2,5,8] : List Int) = true ∧ ∃ l a b r, ([1,2,5,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_c7ef919ac9e5 : ¬ Clean ([1,2,2,2,2,3,4] : List Int) ∧ doubled ([1,2,2,2,2,3,4] : List Int) = true ∧ ∃ l r, ([1,2,2,2,2,3,4] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_f9e0aec95a35 : ¬ Clean ([2,2,2,2,2,3] : List Int) ∧ doubled ([2,2,2,2,2,3] : List Int) = true ∧ ∃ l r, ([2,2,2,2,2,3] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_ead0aa0ca064 : ¬ Clean ([2,2,3,4,5,6] : List Int) ∧ doubled ([2,2,3,4,5,6] : List Int) = true ∧ ∃ l r, ([2,2,3,4,5,6] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_7051ab62df21 : ¬ Clean ([24,31] : List Int) ∧ jumps ([24,31] : List Int) = true ∧ ∃ l a b r, ([24,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
/-- 31.9.2004 is not a Gregorian date: month 9 of 2004 has fewer than 31 days. -/
theorem date_2004_9_31 : ¬ greg 2004 9 31 ∧ monthDays 2004 9 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.9.1989 is not a Gregorian date: month 9 of 1989 has fewer than 31 days. -/
theorem date_1989_9_31 : ¬ greg 1989 9 31 ∧ monthDays 1989 9 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 29.2.1963 is not a Gregorian date: month 2 of 1963 has fewer than 29 days. -/
theorem date_1963_2_29 : ¬ greg 1963 2 29 ∧ monthDays 1963 2 < 29 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.9.2012 is not a Gregorian date: month 9 of 2012 has fewer than 31 days. -/
theorem date_2012_9_31 : ¬ greg 2012 9 31 ∧ monthDays 2012 9 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.6.2024 is not a Gregorian date: month 6 of 2024 has fewer than 31 days. -/
theorem date_2024_6_31 : ¬ greg 2024 6 31 ∧ monthDays 2024 6 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.6.1959 is not a Gregorian date: month 6 of 1959 has fewer than 31 days. -/
theorem date_1959_6_31 : ¬ greg 1959 6 31 ∧ monthDays 1959 6 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.11.2017 is not a Gregorian date: month 11 of 2017 has fewer than 31 days. -/
theorem date_2017_11_31 : ¬ greg 2017 11 31 ∧ monthDays 2017 11 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.6.2016 is not a Gregorian date: month 6 of 2016 has fewer than 31 days. -/
theorem date_2016_6_31 : ¬ greg 2016 6 31 ∧ monthDays 2016 6 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
end National.DefFR
