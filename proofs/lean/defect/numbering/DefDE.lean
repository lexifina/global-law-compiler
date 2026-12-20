-- proof-id: pf-08041523ffdd
import NatCore
import NatData
/-! Defect theorems for `de` (check national, 17 Dec 2026): each exception of a national theorem in a
candidate class, with its witness. Statements are about the extracted labels / dates (see defects/de.jsonl for spans). -/
namespace National.DefDE
open National Juris
open scoped National.Data
set_option maxRecDepth 100000
set_option maxHeartbeats 0
set_option Elab.async false

theorem par_jump_0eb45ed665af : ¬ Clean ([2,5] : List Int) ∧ jumps ([2,5] : List Int) = true ∧ ∃ l a b r, ([2,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ef4fa7b9c972 : ¬ Clean ([2,3,5] : List Int) ∧ jumps ([2,3,5] : List Int) = true ∧ ∃ l a b r, ([2,3,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9b623b26a99e : ¬ Clean ([2,3,4,6,8,9,10,11,13] : List Int) ∧ jumps ([2,3,4,6,8,9,10,11,13] : List Int) = true ∧ ∃ l a b r, ([2,3,4,6,8,9,10,11,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3d7585eafc8f : ¬ Clean ([1,2,3,4,5,6,8,9,10,11] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_85edfe27704c : ¬ Clean ([1,3,4,5] : List Int) ∧ jumps ([1,3,4,5] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_34371ea6235c : ¬ Clean ([1,2,3,5,6,7] : List Int) ∧ jumps ([1,2,3,5,6,7] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4b5a0515c7af : ¬ Clean ([1,2,3,4,5,6,7,8,9,11] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f06e2bf3a0aa : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,34,35,36,37,38,39] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,34,35,36,37,38,39] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,34,35,36,37,38,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3f4eafdcc92c : ¬ Clean ([1,2,3,5,6] : List Int) ∧ jumps ([1,2,3,5,6] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_594ce4a888d3 : ¬ Clean ([1,2,4] : List Int) ∧ jumps ([1,2,4] : List Int) = true ∧ ∃ l a b r, ([1,2,4] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e111e03417b5 : ¬ Clean ([1,2,3,6] : List Int) ∧ jumps ([1,2,3,6] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4fbb504dc79d : ¬ Clean ([1,4] : List Int) ∧ jumps ([1,4] : List Int) = true ∧ ∃ l a b r, ([1,4] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_96eb7212f427 : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,14,15,16,17] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_262e8db2315c : ¬ Clean ([1,2,2,3] : List Int) ∧ doubled ([1,2,2,3] : List Int) = true ∧ ∃ l r, ([1,2,2,3] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_11d00b3f943b : ¬ Clean ([1,2,5,6,9] : List Int) ∧ jumps ([1,2,5,6,9] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_061aba38e597 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d40430729c70 : ¬ Clean ([1,3] : List Int) ∧ jumps ([1,3] : List Int) = true ∧ ∃ l a b r, ([1,3] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d4615dcd4215 : ¬ Clean ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e231e0bcf29f : ¬ Clean ([1,2,3,5] : List Int) ∧ jumps ([1,2,3,5] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9fbde5af7d1a : ¬ Clean ([1,3,4] : List Int) ∧ jumps ([1,3,4] : List Int) = true ∧ ∃ l a b r, ([1,3,4] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_2e057c323e70 : ¬ Clean ([1,2,3,4,5,6,7,8,8] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,8] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,8] : List Int) = l ++ (8 : Int) :: (8 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_fc5dad7b173a : ¬ Clean ([1,2,6,7,8,9] : List Int) ∧ jumps ([1,2,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c4619e537496 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_89ef7ecc3247 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,42] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,42] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,42] : List Int) = l ++ (42 : Int) :: (42 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_11ca18252f0f : ¬ Clean ([1,2,11,12,13] : List Int) ∧ jumps ([1,2,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4cc0632a44cb : ¬ Clean ([2,4,5] : List Int) ∧ jumps ([2,4,5] : List Int) = true ∧ ∃ l a b r, ([2,4,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_1a409a12ec9e : ¬ Clean ([1,2,3,3,4,5,6,7] : List Int) ∧ doubled ([1,2,3,3,4,5,6,7] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,5,6,7] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_2db5b2422aed : ¬ Clean ([1,2,3,4,5,7,8,9] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8eee8661b847 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,15] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1e9ce53119ee : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12,13,14,15] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_be5a58ed13c9 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_41d1246c9dbb : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_71c2e845876d : ¬ Clean ([1,2,3,4,5,8,9,10,11] : List Int) ∧ jumps ([1,2,3,4,5,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fa87ec31fee9 : ¬ Clean ([1,2,3,4,6] : List Int) ∧ jumps ([1,2,3,4,6] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cb1f51af5a5f : ¬ Clean ([1,3,6] : List Int) ∧ jumps ([1,3,6] : List Int) = true ∧ ∃ l a b r, ([1,3,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f31123d5e52b : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,14,15,16,17,18,19,20] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,14,15,16,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,14,15,16,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5133c0bc7fcd : ¬ Clean ([1,2,3,4,6,7] : List Int) ∧ jumps ([1,2,3,4,6,7] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_254dc8eac601 : ¬ Clean ([1,2,3,4,5,5,5] : List Int) ∧ doubled ([1,2,3,4,5,5,5] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,5,5] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_210e1239fb8c : ¬ Clean ([1,3,4,5,6,7] : List Int) ∧ jumps ([1,3,4,5,6,7] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_348422237d99 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bfe000c5cbbb : ¬ Clean ([1,2,3,4,5,7] : List Int) ∧ jumps ([1,2,3,4,5,7] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
/-- 31.6.2025 is not a Gregorian date: month 6 of 2025 has fewer than 31 days. -/
theorem date_2025_6_31 : ¬ greg 2025 6 31 ∧ monthDays 2025 6 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
end National.DefDE
