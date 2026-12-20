-- proof-id: pf-a05ca6f52d0b
import NatCore
import NatData
/-! Defect theorems for `ro` (check national, 17 Dec 2026): each exception of a national theorem in a
candidate class, with its witness. Statements are about the extracted labels / dates (see defects/ro.jsonl for spans). -/
namespace National.DefRO
open National Juris
open scoped National.Data
set_option maxRecDepth 100000
set_option maxHeartbeats 0
set_option Elab.async false

theorem art_repeat_8569a6e55439 : ¬ Clean ([98,98,98,98,98,98,98,98,99,101,101,101,101,101,101,170,170,170,170,170,170,170,170,170,174,174,174,174,174,174,174] : List Int) ∧ doubled ([98,98,98,98,98,98,98,98,99,101,101,101,101,101,101,170,170,170,170,170,170,170,170,170,174,174,174,174,174,174,174] : List Int) = true ∧ ∃ l r, ([98,98,98,98,98,98,98,98,99,101,101,101,101,101,101,170,170,170,170,170,170,170,170,170,174,174,174,174,174,174,174] : List Int) = l ++ (98 : Int) :: (98 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_12bbf1642edd : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) = l ++ (38 : Int) :: (38 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_ec8f7899d95e : ¬ Clean ([5,5,5,5,5,5,5,5,5,6,8,10,11,12,13,14,17,18,20,21,26,30,32,33,34,39,41,43,50,51,55,56,58,60,61,67,75,76,78] : List Int) ∧ doubled ([5,5,5,5,5,5,5,5,5,6,8,10,11,12,13,14,17,18,20,21,26,30,32,33,34,39,41,43,50,51,55,56,58,60,61,67,75,76,78] : List Int) = true ∧ ∃ l r, ([5,5,5,5,5,5,5,5,5,6,8,10,11,12,13,14,17,18,20,21,26,30,32,33,34,39,41,43,50,51,55,56,58,60,61,67,75,76,78] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_c9ab8bee32cd : ¬ Clean ([8,8,16] : List Int) ∧ doubled ([8,8,16] : List Int) = true ∧ ∃ l r, ([8,8,16] : List Int) = l ++ (8 : Int) :: (8 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_d8cda6938bd9 : ¬ Clean ([326,326,326,326,326,326] : List Int) ∧ doubled ([326,326,326,326,326,326] : List Int) = true ∧ ∃ l r, ([326,326,326,326,326,326] : List Int) = l ++ (326 : Int) :: (326 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_dc122a6ed768 : ¬ Clean ([1,1,2,3,4,6,7,8,9,11,12,13,15,16,17,18,19,21,23,24,26,29,34,36,37,38,39,40,42,43,45,46,48,50,51,52,53,54,55,57,58,59] : List Int) ∧ doubled ([1,1,2,3,4,6,7,8,9,11,12,13,15,16,17,18,19,21,23,24,26,29,34,36,37,38,39,40,42,43,45,46,48,50,51,52,53,54,55,57,58,59] : List Int) = true ∧ ∃ l r, ([1,1,2,3,4,6,7,8,9,11,12,13,15,16,17,18,19,21,23,24,26,29,34,36,37,38,39,40,42,43,45,46,48,50,51,52,53,54,55,57,58,59] : List Int) = l ++ (1 : Int) :: (1 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_23be5aca025b : ¬ Clean ([1,2,3,3] : List Int) ∧ doubled ([1,2,3,3] : List Int) = true ∧ ∃ l r, ([1,2,3,3] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_b40fe76a7b6c : ¬ Clean ([1,1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,20,21,24,25,27,28,29,31,32,34,35,37,38,39,40,41,43,44,46,51,52,53,54,55,56,57,58,59,60,61,64,65,67,68,69,70,71,72,73,74,75,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,99,100,101,103,104,105,106,107,108,109,111,112,113,114,115,117,118,119,121,123,124,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,149,150,151,153,154,156,157,158,159,160,163,164,165,166,167,168,170,171,175,176,177,179,180,181,182,183,185,186,187,188,191,192,193,195,196,197,198,199,200,202,203,205,206,207,208,209,210,211,212,213,214,215,218,219,220,221,222,223,224,225,226,227,232,233,234,235,236,237,238,240,241,242,243,244,245,246,247,248,249,251,252,253,254,255,257,258,260,261,262,263,265,266,267,268,269] : List Int) ∧ doubled ([1,1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,20,21,24,25,27,28,29,31,32,34,35,37,38,39,40,41,43,44,46,51,52,53,54,55,56,57,58,59,60,61,64,65,67,68,69,70,71,72,73,74,75,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,99,100,101,103,104,105,106,107,108,109,111,112,113,114,115,117,118,119,121,123,124,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,149,150,151,153,154,156,157,158,159,160,163,164,165,166,167,168,170,171,175,176,177,179,180,181,182,183,185,186,187,188,191,192,193,195,196,197,198,199,200,202,203,205,206,207,208,209,210,211,212,213,214,215,218,219,220,221,222,223,224,225,226,227,232,233,234,235,236,237,238,240,241,242,243,244,245,246,247,248,249,251,252,253,254,255,257,258,260,261,262,263,265,266,267,268,269] : List Int) = true ∧ ∃ l r, ([1,1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,20,21,24,25,27,28,29,31,32,34,35,37,38,39,40,41,43,44,46,51,52,53,54,55,56,57,58,59,60,61,64,65,67,68,69,70,71,72,73,74,75,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,99,100,101,103,104,105,106,107,108,109,111,112,113,114,115,117,118,119,121,123,124,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,149,150,151,153,154,156,157,158,159,160,163,164,165,166,167,168,170,171,175,176,177,179,180,181,182,183,185,186,187,188,191,192,193,195,196,197,198,199,200,202,203,205,206,207,208,209,210,211,212,213,214,215,218,219,220,221,222,223,224,225,226,227,232,233,234,235,236,237,238,240,241,242,243,244,245,246,247,248,249,251,252,253,254,255,257,258,260,261,262,263,265,266,267,268,269] : List Int) = l ++ (1 : Int) :: (1 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_5069618ee4de : ¬ Clean ([1,2,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29] : List Int) ∧ doubled ([1,2,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_07b0062ab39d : ¬ Clean ([1,1] : List Int) ∧ doubled ([1,1] : List Int) = true ∧ ∃ l r, ([1,1] : List Int) = l ++ (1 : Int) :: (1 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_7126553ecd93 : ¬ Clean ([25,25] : List Int) ∧ doubled ([25,25] : List Int) = true ∧ ∃ l r, ([25,25] : List Int) = l ++ (25 : Int) :: (25 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_d31d153c6479 : ¬ Clean ([1,2,2,3,4,5,6,7,8,9] : List Int) ∧ doubled ([1,2,2,3,4,5,6,7,8,9] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6,7,8,9] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_e60dc3eaf12e : ¬ Clean ([9,9,9,9,9,9,9,9,9,9] : List Int) ∧ doubled ([9,9,9,9,9,9,9,9,9,9] : List Int) = true ∧ ∃ l r, ([9,9,9,9,9,9,9,9,9,9] : List Int) = l ++ (9 : Int) :: (9 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_136ca5bbd459 : ¬ Clean ([19,19,19,19] : List Int) ∧ doubled ([19,19,19,19] : List Int) = true ∧ ∃ l r, ([19,19,19,19] : List Int) = l ++ (19 : Int) :: (19 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_1c5da91315de : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40] : List Int) = l ++ (19 : Int) :: (19 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_f0ef4aab8a8f : ¬ Clean ([4,4] : List Int) ∧ doubled ([4,4] : List Int) = true ∧ ∃ l r, ([4,4] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_ac84401bada7 : ¬ Clean ([13,13,13,13,13,13,13,37] : List Int) ∧ doubled ([13,13,13,13,13,13,13,37] : List Int) = true ∧ ∃ l r, ([13,13,13,13,13,13,13,37] : List Int) = l ++ (13 : Int) :: (13 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_02dd8fc0ecd6 : ¬ Clean ([13,13,13,13,13,13,13,13,37] : List Int) ∧ doubled ([13,13,13,13,13,13,13,13,37] : List Int) = true ∧ ∃ l r, ([13,13,13,13,13,13,13,13,37] : List Int) = l ++ (13 : Int) :: (13 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_131fef6b2737 : ¬ Clean ([5,5,5,5,5] : List Int) ∧ doubled ([5,5,5,5,5] : List Int) = true ∧ ∃ l r, ([5,5,5,5,5] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_42e44715d8bf : ¬ Clean ([1,2,3,3,4,6,7,8,10,11,12,13,14,15,16,17,18,19,22,24,25,26,27,29,30,31,34,35] : List Int) ∧ doubled ([1,2,3,3,4,6,7,8,10,11,12,13,14,15,16,17,18,19,22,24,25,26,27,29,30,31,34,35] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,6,7,8,10,11,12,13,14,15,16,17,18,19,22,24,25,26,27,29,30,31,34,35] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem art_repeat_328bdf9a5efe : ¬ Clean ([5,5,5,5,9,9] : List Int) ∧ doubled ([5,5,5,5,9,9] : List Int) = true ∧ ∃ l r, ([5,5,5,5,9,9] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_1eab19c69b1d : ¬ Clean ([1,7] : List Int) ∧ jumps ([1,7] : List Int) = true ∧ ∃ l a b r, ([1,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ade449f01283 : ¬ Clean ([1,2,3,4,9,11] : List Int) ∧ jumps ([1,2,3,4,9,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_06479cd64d0b : ¬ Clean ([1,2,3,4,5,7,8] : List Int) ∧ jumps ([1,2,3,4,5,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e980f2daccb8 : ¬ Clean ([1,3,5,6] : List Int) ∧ jumps ([1,3,5,6] : List Int) = true ∧ ∃ l a b r, ([1,3,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_d3365dd661cf : ¬ Clean ([2,2] : List Int) ∧ doubled ([2,2] : List Int) = true ∧ ∃ l r, ([2,2] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_9fbde5af7d1a : ¬ Clean ([1,3,4] : List Int) ∧ jumps ([1,3,4] : List Int) = true ∧ ∃ l a b r, ([1,3,4] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c7155816d938 : ¬ Clean ([1,2,3,8] : List Int) ∧ jumps ([1,2,3,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_fd459325c4bc : ¬ Clean ([2,2,3,4] : List Int) ∧ doubled ([2,2,3,4] : List Int) = true ∧ ∃ l r, ([2,2,3,4] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_4fbb504dc79d : ¬ Clean ([1,4] : List Int) ∧ jumps ([1,4] : List Int) = true ∧ ∃ l a b r, ([1,4] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_654c974c9054 : ¬ Clean ([1,2,2] : List Int) ∧ doubled ([1,2,2] : List Int) = true ∧ ∃ l r, ([1,2,2] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_594ce4a888d3 : ¬ Clean ([1,2,4] : List Int) ∧ jumps ([1,2,4] : List Int) = true ∧ ∃ l a b r, ([1,2,4] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d40430729c70 : ¬ Clean ([1,3] : List Int) ∧ jumps ([1,3] : List Int) = true ∧ ∃ l a b r, ([1,3] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_28f72ea92531 : ¬ Clean ([1,2,6] : List Int) ∧ jumps ([1,2,6] : List Int) = true ∧ ∃ l a b r, ([1,2,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_58e7c5887213 : ¬ Clean ([1,7,11] : List Int) ∧ jumps ([1,7,11] : List Int) = true ∧ ∃ l a b r, ([1,7,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_38a6c60d9eec : ¬ Clean ([4,15] : List Int) ∧ jumps ([4,15] : List Int) = true ∧ ∃ l a b r, ([4,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_3b23f278c704 : ¬ Clean ([3,3] : List Int) ∧ doubled ([3,3] : List Int) = true ∧ ∃ l r, ([3,3] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_11a5c5ecd37f : ¬ Clean ([1,2,4,5] : List Int) ∧ jumps ([1,2,4,5] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d2268c8f599b : ¬ Clean ([1,3,5,8,9,10,11,12] : List Int) ∧ jumps ([1,3,5,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,3,5,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4e63cc3acb07 : ¬ Clean ([1,3,6,9,10,12,18,25,27,29,47,53] : List Int) ∧ jumps ([1,3,6,9,10,12,18,25,27,29,47,53] : List Int) = true ∧ ∃ l a b r, ([1,3,6,9,10,12,18,25,27,29,47,53] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dcaf830ef0b5 : ¬ Clean ([1,2,4,5,6] : List Int) ∧ jumps ([1,2,4,5,6] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_653c1059dd8d : ¬ Clean ([1,2,7,8] : List Int) ∧ jumps ([1,2,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ae09b5782222 : ¬ Clean ([2,7] : List Int) ∧ jumps ([2,7] : List Int) = true ∧ ∃ l a b r, ([2,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a8a00fe4867f : ¬ Clean ([4,8,9] : List Int) ∧ jumps ([4,8,9] : List Int) = true ∧ ∃ l a b r, ([4,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3af9f8a35114 : ¬ Clean ([4,7,10] : List Int) ∧ jumps ([4,7,10] : List Int) = true ∧ ∃ l a b r, ([4,7,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_34371ea6235c : ¬ Clean ([1,2,3,5,6,7] : List Int) ∧ jumps ([1,2,3,5,6,7] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_002b8cb4749d : ¬ Clean ([1,2,4,5,6,7,8] : List Int) ∧ jumps ([1,2,4,5,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bcdba1a14b78 : ¬ Clean ([1,2,3,4,5,6,12] : List Int) ∧ jumps ([1,2,3,4,5,6,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_08515c66b8de : ¬ Clean ([5,17,19,20] : List Int) ∧ jumps ([5,17,19,20] : List Int) = true ∧ ∃ l a b r, ([5,17,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_434b8a1486e6 : ¬ Clean ([2,2,2,2,2] : List Int) ∧ doubled ([2,2,2,2,2] : List Int) = true ∧ ∃ l r, ([2,2,2,2,2] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_12744334bf69 : ¬ Clean ([1,3,5,6,7] : List Int) ∧ jumps ([1,3,5,6,7] : List Int) = true ∧ ∃ l a b r, ([1,3,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_fe76479c07a0 : ¬ Clean ([6,6] : List Int) ∧ doubled ([6,6] : List Int) = true ∧ ∃ l r, ([6,6] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_2f1f2ee9cd48 : ¬ Clean ([1,4,5,6,7] : List Int) ∧ jumps ([1,4,5,6,7] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_28203730eb06 : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_229688a0c591 : ¬ Clean ([1,2,3,3] : List Int) ∧ doubled ([1,2,3,3] : List Int) = true ∧ ∃ l r, ([1,2,3,3] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_e16b2dc0a3dd : ¬ Clean ([2,2,2,2,2,2,3] : List Int) ∧ doubled ([2,2,2,2,2,2,3] : List Int) = true ∧ ∃ l r, ([2,2,2,2,2,2,3] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_03f84991956e : ¬ Clean ([1,6] : List Int) ∧ jumps ([1,6] : List Int) = true ∧ ∃ l a b r, ([1,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_db4a1b879937 : ¬ Clean ([1,2,3,4,9] : List Int) ∧ jumps ([1,2,3,4,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0bb4bc2df453 : ¬ Clean ([1,24] : List Int) ∧ jumps ([1,24] : List Int) = true ∧ ∃ l a b r, ([1,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4a760abc271f : ¬ Clean ([1,25,26] : List Int) ∧ jumps ([1,25,26] : List Int) = true ∧ ∃ l a b r, ([1,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5eac3a5be78c : ¬ Clean ([1,2,3,4,5,9] : List Int) ∧ jumps ([1,2,3,4,5,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f8130288942d : ¬ Clean ([3,6] : List Int) ∧ jumps ([3,6] : List Int) = true ∧ ∃ l a b r, ([3,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_02b917cdf180 : ¬ Clean ([1,2,5,6,7,8,11] : List Int) ∧ jumps ([1,2,5,6,7,8,11] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,8,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3e8454915ed0 : ¬ Clean ([1,5] : List Int) ∧ jumps ([1,5] : List Int) = true ∧ ∃ l a b r, ([1,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_69d9dbfab61e : ¬ Clean ([1,9] : List Int) ∧ jumps ([1,9] : List Int) = true ∧ ∃ l a b r, ([1,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c2d5cd8bb5fe : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_c018e9c83787 : ¬ Clean ([1,2,2,6] : List Int) ∧ doubled ([1,2,2,6] : List Int) = true ∧ ∃ l r, ([1,2,2,6] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_0764b43c3602 : ¬ Clean ([2,2,3,5,6] : List Int) ∧ doubled ([2,2,3,5,6] : List Int) = true ∧ ∃ l r, ([2,2,3,5,6] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_172caf5e3605 : ¬ Clean ([2,6] : List Int) ∧ jumps ([2,6] : List Int) = true ∧ ∃ l a b r, ([2,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1df5bbdd70b3 : ¬ Clean ([2,3,5,8] : List Int) ∧ jumps ([2,3,5,8] : List Int) = true ∧ ∃ l a b r, ([2,3,5,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e231e0bcf29f : ¬ Clean ([1,2,3,5] : List Int) ∧ jumps ([1,2,3,5] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cb8ab4275546 : ¬ Clean ([1,3,4,7,13,14,22,31,35,38] : List Int) ∧ jumps ([1,3,4,7,13,14,22,31,35,38] : List Int) = true ∧ ∃ l a b r, ([1,3,4,7,13,14,22,31,35,38] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_89069cfe9f7d : ¬ Clean ([1,2,3,4,5,22] : List Int) ∧ jumps ([1,2,3,4,5,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1b6e115350e6 : ¬ Clean ([1,2,3,4,7,8,9] : List Int) ∧ jumps ([1,2,3,4,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ab0136b09fff : ¬ Clean ([1,2,3,6,7,8] : List Int) ∧ jumps ([1,2,3,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4fb85a0959fb : ¬ Clean ([37,38,39,40,41,78] : List Int) ∧ jumps ([37,38,39,40,41,78] : List Int) = true ∧ ∃ l a b r, ([37,38,39,40,41,78] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_272f8ce4b9c9 : ¬ Clean ([1,80,95,99,107,108,112,113,115,118,130,131,133,151,177,188,198,203,219,234,235,284,288] : List Int) ∧ jumps ([1,80,95,99,107,108,112,113,115,118,130,131,133,151,177,188,198,203,219,234,235,284,288] : List Int) = true ∧ ∃ l a b r, ([1,80,95,99,107,108,112,113,115,118,130,131,133,151,177,188,198,203,219,234,235,284,288] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_f0938464d9d0 : ¬ Clean ([2,2,3] : List Int) ∧ doubled ([2,2,3] : List Int) = true ∧ ∃ l r, ([2,2,3] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_bc24ba6ee66e : ¬ Clean ([1,2,8] : List Int) ∧ jumps ([1,2,8] : List Int) = true ∧ ∃ l a b r, ([1,2,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e7bdf3ac7619 : ¬ Clean ([2,3,4,6,7,8] : List Int) ∧ jumps ([2,3,4,6,7,8] : List Int) = true ∧ ∃ l a b r, ([2,3,4,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_85edfe27704c : ¬ Clean ([1,3,4,5] : List Int) ∧ jumps ([1,3,4,5] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_00ed4dcacea0 : ¬ Clean ([1,6,7] : List Int) ∧ jumps ([1,6,7] : List Int) = true ∧ ∃ l a b r, ([1,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1437b6c9f399 : ¬ Clean ([43,45] : List Int) ∧ jumps ([43,45] : List Int) = true ∧ ∃ l a b r, ([43,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_6d9d5ab61952 : ¬ Clean ([1,2,2,2,3,3] : List Int) ∧ doubled ([1,2,2,2,3,3] : List Int) = true ∧ ∃ l r, ([1,2,2,2,3,3] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_436ab247157a : ¬ Clean ([1,2,2,3,3,4,4] : List Int) ∧ doubled ([1,2,2,3,3,4,4] : List Int) = true ∧ ∃ l r, ([1,2,2,3,3,4,4] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_2b995934a06d : ¬ Clean ([1,2,2,3,3,4,4,5] : List Int) ∧ doubled ([1,2,2,3,3,4,4,5] : List Int) = true ∧ ∃ l r, ([1,2,2,3,3,4,4,5] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_3329ff0fe282 : ¬ Clean ([1,2,2,3,3] : List Int) ∧ doubled ([1,2,2,3,3] : List Int) = true ∧ ∃ l r, ([1,2,2,3,3] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_27ac26051b5f : ¬ Clean ([1,2,42] : List Int) ∧ jumps ([1,2,42] : List Int) = true ∧ ∃ l a b r, ([1,2,42] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ae45b3568992 : ¬ Clean ([1,2,4,7] : List Int) ∧ jumps ([1,2,4,7] : List Int) = true ∧ ∃ l a b r, ([1,2,4,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_a15cefa77369 : ¬ Clean ([2,2,2] : List Int) ∧ doubled ([2,2,2] : List Int) = true ∧ ∃ l r, ([2,2,2] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_8f9cd0839d10 : ¬ Clean ([1,7,8] : List Int) ∧ jumps ([1,7,8] : List Int) = true ∧ ∃ l a b r, ([1,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b84e1cc2fa46 : ¬ Clean ([1,4,8,9] : List Int) ∧ jumps ([1,4,8,9] : List Int) = true ∧ ∃ l a b r, ([1,4,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6f4f615b8abe : ¬ Clean ([1,2,3,5,6,7,8,9,10] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ed61c90edc92 : ¬ Clean ([7,8,13] : List Int) ∧ jumps ([7,8,13] : List Int) = true ∧ ∃ l a b r, ([7,8,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fa7d4348fcf9 : ¬ Clean ([1,3,5] : List Int) ∧ jumps ([1,3,5] : List Int) = true ∧ ∃ l a b r, ([1,3,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_d2cf5b9c6590 : ¬ Clean ([3,3,4] : List Int) ∧ doubled ([3,3,4] : List Int) = true ∧ ∃ l r, ([3,3,4] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_fff4aac3340d : ¬ Clean ([1,2,5] : List Int) ∧ jumps ([1,2,5] : List Int) = true ∧ ∃ l a b r, ([1,2,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3f4eafdcc92c : ¬ Clean ([1,2,3,5,6] : List Int) ∧ jumps ([1,2,3,5,6] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b303d02a888f : ¬ Clean ([1,2,18] : List Int) ∧ jumps ([1,2,18] : List Int) = true ∧ ∃ l a b r, ([1,2,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_346bdc447cfb : ¬ Clean ([1,2,3,9] : List Int) ∧ jumps ([1,2,3,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_980d1c5d0829 : ¬ Clean ([1,2,9] : List Int) ∧ jumps ([1,2,9] : List Int) = true ∧ ∃ l a b r, ([1,2,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1b80917f5314 : ¬ Clean ([1,2,7] : List Int) ∧ jumps ([1,2,7] : List Int) = true ∧ ∃ l a b r, ([1,2,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3217346ad874 : ¬ Clean ([2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,20,21,26,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45] : List Int) ∧ jumps ([2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,20,21,26,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,20,21,26,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4b5a0515c7af : ¬ Clean ([1,2,3,4,5,6,7,8,9,11] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_37c54bbed48e : ¬ Clean ([5,10] : List Int) ∧ jumps ([5,10] : List Int) = true ∧ ∃ l a b r, ([5,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b3e94c2f40e9 : ¬ Clean ([1,30] : List Int) ∧ jumps ([1,30] : List Int) = true ∧ ∃ l a b r, ([1,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1e976d1a31e0 : ¬ Clean ([6,15,18] : List Int) ∧ jumps ([6,15,18] : List Int) = true ∧ ∃ l a b r, ([6,15,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_11af9760f2f1 : ¬ Clean ([1,3,4,5,7,8,12,13,14,15] : List Int) ∧ jumps ([1,3,4,5,7,8,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,7,8,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c968b9ee9b3f : ¬ Clean ([1,5,6,7] : List Int) ∧ jumps ([1,5,6,7] : List Int) = true ∧ ∃ l a b r, ([1,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_45d7891cbf08 : ¬ Clean ([2,4] : List Int) ∧ jumps ([2,4] : List Int) = true ∧ ∃ l a b r, ([2,4] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3bded4f9d7cd : ¬ Clean ([3,5,6,7,10,24,49,53] : List Int) ∧ jumps ([3,5,6,7,10,24,49,53] : List Int) = true ∧ ∃ l a b r, ([3,5,6,7,10,24,49,53] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_923caac27476 : ¬ Clean ([1,4,5,6] : List Int) ∧ jumps ([1,4,5,6] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_b542a7d8d040 : ¬ Clean ([1,2,2,2] : List Int) ∧ doubled ([1,2,2,2] : List Int) = true ∧ ∃ l r, ([1,2,2,2] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_4be675660581 : ¬ Clean ([2,2,2,3] : List Int) ∧ doubled ([2,2,2,3] : List Int) = true ∧ ∃ l r, ([2,2,2,3] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_ce27c0ebd45a : ¬ Clean ([4,16,17] : List Int) ∧ jumps ([4,16,17] : List Int) = true ∧ ∃ l a b r, ([4,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5a9aa3b29472 : ¬ Clean ([8,11] : List Int) ∧ jumps ([8,11] : List Int) = true ∧ ∃ l a b r, ([8,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4cc0632a44cb : ¬ Clean ([2,4,5] : List Int) ∧ jumps ([2,4,5] : List Int) = true ∧ ∃ l a b r, ([2,4,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_262e8db2315c : ¬ Clean ([1,2,2,3] : List Int) ∧ doubled ([1,2,2,3] : List Int) = true ∧ ∃ l r, ([1,2,2,3] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_ccffe7c1c875 : ¬ Clean ([2,3,4,5,6,8,9,10] : List Int) ∧ jumps ([2,3,4,5,6,8,9,10] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,6,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_446f955e7f61 : ¬ Clean ([4,6] : List Int) ∧ jumps ([4,6] : List Int) = true ∧ ∃ l a b r, ([4,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9877e6b09561 : ¬ Clean ([9,14] : List Int) ∧ jumps ([9,14] : List Int) = true ∧ ∃ l a b r, ([9,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_232a3a352f25 : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12,13] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7d2adee61637 : ¬ Clean ([1,3,4,5,6,8] : List Int) ∧ jumps ([1,3,4,5,6,8] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_197ae07b0f0d : ¬ Clean ([1,2,3,4,5,6,7,8,9,9,10,11,12] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,9,10,11,12] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,9,10,11,12] : List Int) = l ++ (9 : Int) :: (9 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_4ffa150fca09 : ¬ Clean ([2,7,9] : List Int) ∧ jumps ([2,7,9] : List Int) = true ∧ ∃ l a b r, ([2,7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cbad1aee9167 : ¬ Clean ([1,4,6,7,8] : List Int) ∧ jumps ([1,4,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,4,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_f9f63735c252 : ¬ Clean ([1,2,3,4,5,5] : List Int) ∧ doubled ([1,2,3,4,5,5] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,5] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_bf0b200386dc : ¬ Clean ([1,2,3,3,8] : List Int) ∧ doubled ([1,2,3,3,8] : List Int) = true ∧ ∃ l r, ([1,2,3,3,8] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_707e36ba3c47 : ¬ Clean ([1,4,5] : List Int) ∧ jumps ([1,4,5] : List Int) = true ∧ ∃ l a b r, ([1,4,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_aab131960f98 : ¬ Clean ([2,2,6] : List Int) ∧ doubled ([2,2,6] : List Int) = true ∧ ∃ l r, ([2,2,6] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_4595a1bbab04 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_135f947de022 : ¬ Clean ([4,8] : List Int) ∧ jumps ([4,8] : List Int) = true ∧ ∃ l a b r, ([4,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9acc98393a9c : ¬ Clean ([1,3,7] : List Int) ∧ jumps ([1,3,7] : List Int) = true ∧ ∃ l a b r, ([1,3,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_e254d4da822b : ¬ Clean ([1,2,2,2,3] : List Int) ∧ doubled ([1,2,2,2,3] : List Int) = true ∧ ∃ l r, ([1,2,2,2,3] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_ec9a3ace1a6d : ¬ Clean ([25,25] : List Int) ∧ doubled ([25,25] : List Int) = true ∧ ∃ l r, ([25,25] : List Int) = l ++ (25 : Int) :: (25 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_db8ae7335100 : ¬ Clean ([1,2,2,2,2,2] : List Int) ∧ doubled ([1,2,2,2,2,2] : List Int) = true ∧ ∃ l r, ([1,2,2,2,2,2] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_4153105efb66 : ¬ Clean ([1,4,8] : List Int) ∧ jumps ([1,4,8] : List Int) = true ∧ ∃ l a b r, ([1,4,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_499e81da9ee1 : ¬ Clean ([5,5] : List Int) ∧ doubled ([5,5] : List Int) = true ∧ ∃ l r, ([5,5] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_5772041f599b : ¬ Clean ([2,7,10,12,18] : List Int) ∧ jumps ([2,7,10,12,18] : List Int) = true ∧ ∃ l a b r, ([2,7,10,12,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6f4de2e5f7d5 : ¬ Clean ([1,2,7,11,16,22,23] : List Int) ∧ jumps ([1,2,7,11,16,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,7,11,16,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0fdddff6dbc4 : ¬ Clean ([1,2,4,5,7,8,9,10,11,14] : List Int) ∧ jumps ([1,2,4,5,7,8,9,10,11,14] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,7,8,9,10,11,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_11f9f8114f9b : ¬ Clean ([1,5,8,12,13] : List Int) ∧ jumps ([1,5,8,12,13] : List Int) = true ∧ ∃ l a b r, ([1,5,8,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fc32ae064f1e : ¬ Clean ([1,2,5,6] : List Int) ∧ jumps ([1,2,5,6] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_39b82a9482c6 : ¬ Clean ([1,4,5,7] : List Int) ∧ jumps ([1,4,5,7] : List Int) = true ∧ ∃ l a b r, ([1,4,5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4f8da28baed3 : ¬ Clean ([1,6,8,11,16] : List Int) ∧ jumps ([1,6,8,11,16] : List Int) = true ∧ ∃ l a b r, ([1,6,8,11,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0a773c1e6828 : ¬ Clean ([1,8,10,12] : List Int) ∧ jumps ([1,8,10,12] : List Int) = true ∧ ∃ l a b r, ([1,8,10,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fbd324e05383 : ¬ Clean ([1,3,4,21] : List Int) ∧ jumps ([1,3,4,21] : List Int) = true ∧ ∃ l a b r, ([1,3,4,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_1574792dbee3 : ¬ Clean ([1,2,2,2,2] : List Int) ∧ doubled ([1,2,2,2,2] : List Int) = true ∧ ∃ l r, ([1,2,2,2,2] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_42e7bf1ed337 : ¬ Clean ([1,2,3,4,5,6,17,18,22,28,29,30,32,33,35,36,37,38,40,41,42,44,45,46,48,49,50,51,52,54,55,56,57,58,59,62,64,66,67,68,69,70,72,73,74,75,78,80,81,83,85,86,87,88,89,90,91,92,93,94,95,96,97,98,100,101,102,103,104,105,106,109,111,112,113,117,118] : List Int) ∧ jumps ([1,2,3,4,5,6,17,18,22,28,29,30,32,33,35,36,37,38,40,41,42,44,45,46,48,49,50,51,52,54,55,56,57,58,59,62,64,66,67,68,69,70,72,73,74,75,78,80,81,83,85,86,87,88,89,90,91,92,93,94,95,96,97,98,100,101,102,103,104,105,106,109,111,112,113,117,118] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,17,18,22,28,29,30,32,33,35,36,37,38,40,41,42,44,45,46,48,49,50,51,52,54,55,56,57,58,59,62,64,66,67,68,69,70,72,73,74,75,78,80,81,83,85,86,87,88,89,90,91,92,93,94,95,96,97,98,100,101,102,103,104,105,106,109,111,112,113,117,118] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_356c69d3f059 : ¬ Clean ([7,8,9,10,11,12,16,17] : List Int) ∧ jumps ([7,8,9,10,11,12,16,17] : List Int) = true ∧ ∃ l a b r, ([7,8,9,10,11,12,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5ee6f22191e6 : ¬ Clean ([2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23] : List Int) ∧ jumps ([2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8b0d4e281aad : ¬ Clean ([2,3,7] : List Int) ∧ jumps ([2,3,7] : List Int) = true ∧ ∃ l a b r, ([2,3,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1dfceea4d7c7 : ¬ Clean ([1,9,15] : List Int) ∧ jumps ([1,9,15] : List Int) = true ∧ ∃ l a b r, ([1,9,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8a8f3fd4d023 : ¬ Clean ([1,3,4,5,6] : List Int) ∧ jumps ([1,3,4,5,6] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_d61a3c21d0c9 : ¬ Clean ([2,2,2,2] : List Int) ∧ doubled ([2,2,2,2] : List Int) = true ∧ ∃ l r, ([2,2,2,2] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_181d4bf62b62 : ¬ Clean ([1,8,11] : List Int) ∧ jumps ([1,8,11] : List Int) = true ∧ ∃ l a b r, ([1,8,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b3efe10eca44 : ¬ Clean ([1,3,4,5,6,7,8,9] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e58b1d1dd941 : ¬ Clean ([1,3,4,7,8] : List Int) ∧ jumps ([1,3,4,7,8] : List Int) = true ∧ ∃ l a b r, ([1,3,4,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_858e86385a1c : ¬ Clean ([3,4,5,6,7,10,13,15,17,19] : List Int) ∧ jumps ([3,4,5,6,7,10,13,15,17,19] : List Int) = true ∧ ∃ l a b r, ([3,4,5,6,7,10,13,15,17,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0e1efb55f3b2 : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_354007da07b6 : ¬ Clean ([1,3,4,5,6,7,8,9,10,11,12,13] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0d0da58f7831 : ¬ Clean ([1,2,3,14,15] : List Int) ∧ jumps ([1,2,3,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_134d369dd3d0 : ¬ Clean ([7,11] : List Int) ∧ jumps ([7,11] : List Int) = true ∧ ∃ l a b r, ([7,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_948e5be99acc : ¬ Clean ([3,9] : List Int) ∧ jumps ([3,9] : List Int) = true ∧ ∃ l a b r, ([3,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e111e03417b5 : ¬ Clean ([1,2,3,6] : List Int) ∧ jumps ([1,2,3,6] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_319cc431a558 : ¬ Clean ([6,18] : List Int) ∧ jumps ([6,18] : List Int) = true ∧ ∃ l a b r, ([6,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_55c41a2b8267 : ¬ Clean ([14,16,25] : List Int) ∧ jumps ([14,16,25] : List Int) = true ∧ ∃ l a b r, ([14,16,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_109d79d57e47 : ¬ Clean ([1,2,2,3,3,4,4,5,5] : List Int) ∧ doubled ([1,2,2,3,3,4,4,5,5] : List Int) = true ∧ ∃ l r, ([1,2,2,3,3,4,4,5,5] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_0f05f2bc3184 : ¬ Clean ([1,2,3,4,5,10,11] : List Int) ∧ jumps ([1,2,3,4,5,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_7c3ee88c15c7 : ¬ Clean ([1,2,3,3,4,5] : List Int) ∧ doubled ([1,2,3,3,4,5] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,5] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_be380ee846e2 : ¬ Clean ([1,2,2,2,2,2,2,2,2,2] : List Int) ∧ doubled ([1,2,2,2,2,2,2,2,2,2] : List Int) = true ∧ ∃ l r, ([1,2,2,2,2,2,2,2,2,2] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_89742667b47d : ¬ Clean ([1,2,3,4,5,6,7,8,8,9,10,11,12] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,8,9,10,11,12] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,8,9,10,11,12] : List Int) = l ++ (8 : Int) :: (8 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_406a5e5f88f4 : ¬ Clean ([1,2,2,3,4,5,6,7,8,9] : List Int) ∧ doubled ([1,2,2,3,4,5,6,7,8,9] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6,7,8,9] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_963399ad0559 : ¬ Clean ([1,2,3,4,5,5,6] : List Int) ∧ doubled ([1,2,3,4,5,5,6] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,5,6] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_c55ed1907efc : ¬ Clean ([1,2,3,4,4] : List Int) ∧ doubled ([1,2,3,4,4] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_6b05d7bdc168 : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12,13,14] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e1c30679c5f1 : ¬ Clean ([1,2,3,4,5,8,9,10] : List Int) ∧ jumps ([1,2,3,4,5,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_67db6e89bf0c : ¬ Clean ([2,2,4] : List Int) ∧ doubled ([2,2,4] : List Int) = true ∧ ∃ l r, ([2,2,4] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_1b1e2d589682 : ¬ Clean ([1,2,2,3,3,4,4,5,5,6,6] : List Int) ∧ doubled ([1,2,2,3,3,4,4,5,5,6,6] : List Int) = true ∧ ∃ l r, ([1,2,2,3,3,4,4,5,5,6,6] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_716b153f9116 : ¬ Clean ([1,2,3,4,5,8,9] : List Int) ∧ jumps ([1,2,3,4,5,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_10dd700a0e4a : ¬ Clean ([7,7] : List Int) ∧ doubled ([7,7] : List Int) = true ∧ ∃ l r, ([7,7] : List Int) = l ++ (7 : Int) :: (7 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_493ede03002c : ¬ Clean ([3,5] : List Int) ∧ jumps ([3,5] : List Int) = true ∧ ∃ l a b r, ([3,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_eff048c8dbeb : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,40,102,112,113,114,115,117,118,119,120,123,126,129] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,40,102,112,113,114,115,117,118,119,120,123,126,129] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,40,102,112,113,114,115,117,118,119,120,123,126,129] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_530237f5c564 : ¬ Clean ([1,2,3,4,8,9] : List Int) ∧ jumps ([1,2,3,4,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fa87ec31fee9 : ¬ Clean ([1,2,3,4,6] : List Int) ∧ jumps ([1,2,3,4,6] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5133c0bc7fcd : ¬ Clean ([1,2,3,4,6,7] : List Int) ∧ jumps ([1,2,3,4,6,7] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_854e64de4e03 : ¬ Clean ([1,2,2,2,3,4,5] : List Int) ∧ doubled ([1,2,2,2,3,4,5] : List Int) = true ∧ ∃ l r, ([1,2,2,2,3,4,5] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_04f7a13d95dd : ¬ Clean ([1,2,2,3,4] : List Int) ∧ doubled ([1,2,2,3,4] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_8ba7a5f0dc63 : ¬ Clean ([1,2,3,7,8] : List Int) ∧ jumps ([1,2,3,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_83d019433233 : ¬ Clean ([1,21,67] : List Int) ∧ jumps ([1,21,67] : List Int) = true ∧ ∃ l a b r, ([1,21,67] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_096dbc166121 : ¬ Clean ([4,4] : List Int) ∧ doubled ([4,4] : List Int) = true ∧ ∃ l r, ([4,4] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_f89a202969a4 : ¬ Clean ([2,2,2,2,4] : List Int) ∧ doubled ([2,2,2,2,4] : List Int) = true ∧ ∃ l r, ([2,2,2,2,4] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_49857c26de8b : ¬ Clean ([5,9] : List Int) ∧ jumps ([5,9] : List Int) = true ∧ ∃ l a b r, ([5,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_03e4dec8b985 : ¬ Clean ([7,15,17,18,20,33,39,41,42,52,54,59,65,68,70,72,73] : List Int) ∧ jumps ([7,15,17,18,20,33,39,41,42,52,54,59,65,68,70,72,73] : List Int) = true ∧ ∃ l a b r, ([7,15,17,18,20,33,39,41,42,52,54,59,65,68,70,72,73] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4aac140eb472 : ¬ Clean ([1,2,4,5,7] : List Int) ∧ jumps ([1,2,4,5,7] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7baef4b199d8 : ¬ Clean ([1,6,7,10,11,12] : List Int) ∧ jumps ([1,6,7,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,6,7,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_21d533574801 : ¬ Clean ([7,9,10] : List Int) ∧ jumps ([7,9,10] : List Int) = true ∧ ∃ l a b r, ([7,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bfe000c5cbbb : ¬ Clean ([1,2,3,4,5,7] : List Int) ∧ jumps ([1,2,3,4,5,7] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3a88d48ec7e5 : ¬ Clean ([1,2,3,4,7,8,9,10] : List Int) ∧ jumps ([1,2,3,4,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_39a496c13214 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12,13] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_395c9d61b6e2 : ¬ Clean ([2,3,4,6,7] : List Int) ∧ jumps ([2,3,4,6,7] : List Int) = true ∧ ∃ l a b r, ([2,3,4,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_82d69a5f6f2f : ¬ Clean ([2,2,2,2,3] : List Int) ∧ doubled ([2,2,2,2,3] : List Int) = true ∧ ∃ l r, ([2,2,2,2,3] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_60ae9225fade : ¬ Clean ([1,21,41,501] : List Int) ∧ jumps ([1,21,41,501] : List Int) = true ∧ ∃ l a b r, ([1,21,41,501] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3fc68423af40 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6bd0f9f35db4 : ¬ Clean ([1,2,4,5,6,7] : List Int) ∧ jumps ([1,2,4,5,6,7] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_061aba38e597 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7b294471e553 : ¬ Clean ([1,2,3,5,6,7,8] : List Int) ∧ jumps ([1,2,3,5,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_32db41fb6d02 : ¬ Clean ([1,2,3,4,9,10] : List Int) ∧ jumps ([1,2,3,4,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_131bcef655bf : ¬ Clean ([1,9,12,14,16,33] : List Int) ∧ jumps ([1,9,12,14,16,33] : List Int) = true ∧ ∃ l a b r, ([1,9,12,14,16,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2649d268aa2d : ¬ Clean ([2,3,9,10] : List Int) ∧ jumps ([2,3,9,10] : List Int) = true ∧ ∃ l a b r, ([2,3,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b08b98630584 : ¬ Clean ([5,9,11] : List Int) ∧ jumps ([5,9,11] : List Int) = true ∧ ∃ l a b r, ([5,9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_66adca489d6c : ¬ Clean ([6,17] : List Int) ∧ jumps ([6,17] : List Int) = true ∧ ∃ l a b r, ([6,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2c173df9fcd3 : ¬ Clean ([6,7,8,10] : List Int) ∧ jumps ([6,7,8,10] : List Int) = true ∧ ∃ l a b r, ([6,7,8,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_55365d3cea1d : ¬ Clean ([5,9,11,12,13,15,16,17,18,21] : List Int) ∧ jumps ([5,9,11,12,13,15,16,17,18,21] : List Int) = true ∧ ∃ l a b r, ([5,9,11,12,13,15,16,17,18,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9141cdbf4e5f : ¬ Clean ([1,2,3,4,5,6,7,8,10,11] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_86c731655986 : ¬ Clean ([1,6,17] : List Int) ∧ jumps ([1,6,17] : List Int) = true ∧ ∃ l a b r, ([1,6,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_b9d0a5bdd890 : ¬ Clean ([1,2,3,4,5,6,6] : List Int) ∧ doubled ([1,2,3,4,5,6,6] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,6] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_b4b8aa5f0268 : ¬ Clean ([1,3,6,7,8] : List Int) ∧ jumps ([1,3,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,3,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_87a0b3a97000 : ¬ Clean ([1,2,3,4,5,7,8,9,10] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ff2b17a15222 : ¬ Clean ([4,6,18] : List Int) ∧ jumps ([4,6,18] : List Int) = true ∧ ∃ l a b r, ([4,6,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b6e1880fd801 : ¬ Clean ([9,10,11,12,13,14,15,16,18] : List Int) ∧ jumps ([9,10,11,12,13,14,15,16,18] : List Int) = true ∧ ∃ l a b r, ([9,10,11,12,13,14,15,16,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2be036b330a5 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a64c850ae341 : ¬ Clean ([1,3,7,8,9,10,11,18,25] : List Int) ∧ jumps ([1,3,7,8,9,10,11,18,25] : List Int) = true ∧ ∃ l a b r, ([1,3,7,8,9,10,11,18,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6669d7a08767 : ¬ Clean ([1,3,4,5,6,7,8,9,10,11] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ad99c5c1ff9d : ¬ Clean ([1,2,3,4,5,6,8,9] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ead5122c09e6 : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c6d8456e840c : ¬ Clean ([2,3,6] : List Int) ∧ jumps ([2,3,6] : List Int) = true ∧ ∃ l a b r, ([2,3,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6b54e2ad0c88 : ¬ Clean ([3,8] : List Int) ∧ jumps ([3,8] : List Int) = true ∧ ∃ l a b r, ([3,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_aa5f15a46f54 : ¬ Clean ([4,4,4] : List Int) ∧ doubled ([4,4,4] : List Int) = true ∧ ∃ l r, ([4,4,4] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_d00291c5fe59 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0546f428cb3f : ¬ Clean ([1,4,5,6,7,8,9,10,11,12] : List Int) ∧ jumps ([1,4,5,6,7,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6,7,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_bd5cb1c41728 : ¬ Clean ([1,2,2,3,4,5,6] : List Int) ∧ doubled ([1,2,2,3,4,5,6] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_4dfd8779655a : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,14] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,14] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,14] : List Int) = l ++ (14 : Int) :: (14 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_8eee8661b847 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,15] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a77496c2249d : ¬ Clean ([1,2,3,4,6,7,8] : List Int) ∧ jumps ([1,2,3,4,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ef4fa7b9c972 : ¬ Clean ([2,3,5] : List Int) ∧ jumps ([2,3,5] : List Int) = true ∧ ∃ l a b r, ([2,3,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a8fbe3474f4d : ¬ Clean ([2,19] : List Int) ∧ jumps ([2,19] : List Int) = true ∧ ∃ l a b r, ([2,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_960b3f7a04c1 : ¬ Clean ([1,3,5,8,9,10,12,15,16,17,18,21,23] : List Int) ∧ jumps ([1,3,5,8,9,10,12,15,16,17,18,21,23] : List Int) = true ∧ ∃ l a b r, ([1,3,5,8,9,10,12,15,16,17,18,21,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f64687959fc2 : ¬ Clean ([4,5,10,14,18,39,40] : List Int) ∧ jumps ([4,5,10,14,18,39,40] : List Int) = true ∧ ∃ l a b r, ([4,5,10,14,18,39,40] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_993dfff1d5fe : ¬ Clean ([2,2,2,5] : List Int) ∧ doubled ([2,2,2,5] : List Int) = true ∧ ∃ l r, ([2,2,2,5] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_ab8c889485a3 : ¬ Clean ([1,2,16,17,18,19] : List Int) ∧ jumps ([1,2,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,2,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_66c1921a7e3b : ¬ Clean ([1,2,7,8,9,10,11,12,13,14,15] : List Int) ∧ jumps ([1,2,7,8,9,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,7,8,9,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_65a37d6face5 : ¬ Clean ([1,2,44] : List Int) ∧ jumps ([1,2,44] : List Int) = true ∧ ∃ l a b r, ([1,2,44] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f1af194dc4d8 : ¬ Clean ([1,8] : List Int) ∧ jumps ([1,8] : List Int) = true ∧ ∃ l a b r, ([1,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_15eb44863d25 : ¬ Clean ([1,3,6,7] : List Int) ∧ jumps ([1,3,6,7] : List Int) = true ∧ ∃ l a b r, ([1,3,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_69a4a5b26e23 : ¬ Clean ([1,2,3,5,7] : List Int) ∧ jumps ([1,2,3,5,7] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2e8a9e1d59e4 : ¬ Clean ([1,2,3,4,7] : List Int) ∧ jumps ([1,2,3,4,7] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b9c058057bbf : ¬ Clean ([1,2,3,4,5,6,13] : List Int) ∧ jumps ([1,2,3,4,5,6,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0dcce510555b : ¬ Clean ([1,5,6,7,8,9,10,12,13] : List Int) ∧ jumps ([1,5,6,7,8,9,10,12,13] : List Int) = true ∧ ∃ l a b r, ([1,5,6,7,8,9,10,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cb1f51af5a5f : ¬ Clean ([1,3,6] : List Int) ∧ jumps ([1,3,6] : List Int) = true ∧ ∃ l a b r, ([1,3,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e505942c8397 : ¬ Clean ([1,4,10] : List Int) ∧ jumps ([1,4,10] : List Int) = true ∧ ∃ l a b r, ([1,4,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6abfe7156342 : ¬ Clean ([1,5,7,13,14,15,17] : List Int) ∧ jumps ([1,5,7,13,14,15,17] : List Int) = true ∧ ∃ l a b r, ([1,5,7,13,14,15,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_66378f302386 : ¬ Clean ([1,23,24,25,26,32,33,37,38,39,40] : List Int) ∧ jumps ([1,23,24,25,26,32,33,37,38,39,40] : List Int) = true ∧ ∃ l a b r, ([1,23,24,25,26,32,33,37,38,39,40] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8162b515573b : ¬ Clean ([21,25,26] : List Int) ∧ jumps ([21,25,26] : List Int) = true ∧ ∃ l a b r, ([21,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_09cc1eb2d494 : ¬ Clean ([1,2,3,6,7] : List Int) ∧ jumps ([1,2,3,6,7] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_39d8f5d78237 : ¬ Clean ([1,9,16,17] : List Int) ∧ jumps ([1,9,16,17] : List Int) = true ∧ ∃ l a b r, ([1,9,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c530f36ba402 : ¬ Clean ([1,3,5,6,7,8,10,11,12] : List Int) ∧ jumps ([1,3,5,6,7,8,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,3,5,6,7,8,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1929a2efc009 : ¬ Clean ([1,4,7] : List Int) ∧ jumps ([1,4,7] : List Int) = true ∧ ∃ l a b r, ([1,4,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_1539bd3244a7 : ¬ Clean ([1,3,3] : List Int) ∧ doubled ([1,3,3] : List Int) = true ∧ ∃ l r, ([1,3,3] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_2f78e82d0e2c : ¬ Clean ([1,2,3,6,7,8,9] : List Int) ∧ jumps ([1,2,3,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c243b5f55421 : ¬ Clean ([1,2,4,5,6,7,8,9] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_e6bc3e6128ea : ¬ Clean ([1,2,3,4,4,5,6,7,8,9] : List Int) ∧ doubled ([1,2,3,4,4,5,6,7,8,9] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,5,6,7,8,9] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_bbf55a92c4bf : ¬ Clean ([5,5,5] : List Int) ∧ doubled ([5,5,5] : List Int) = true ∧ ∃ l r, ([5,5,5] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_c8d0ee6b358b : ¬ Clean ([1,5,6,8] : List Int) ∧ jumps ([1,5,6,8] : List Int) = true ∧ ∃ l a b r, ([1,5,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7bbdfd700286 : ¬ Clean ([1,5,6,7,8] : List Int) ∧ jumps ([1,5,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,5,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_f708440d0cd1 : ¬ Clean ([3,3,3] : List Int) ∧ doubled ([3,3,3] : List Int) = true ∧ ∃ l r, ([3,3,3] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_d1c6f9f82929 : ¬ Clean ([6,7,8,13] : List Int) ∧ jumps ([6,7,8,13] : List Int) = true ∧ ∃ l a b r, ([6,7,8,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d458228f785f : ¬ Clean ([4,8,12] : List Int) ∧ jumps ([4,8,12] : List Int) = true ∧ ∃ l a b r, ([4,8,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2c5bc48f7cb6 : ¬ Clean ([1,4,5,6,7,8] : List Int) ∧ jumps ([1,4,5,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6ba602f5a7b5 : ¬ Clean ([6,13] : List Int) ∧ jumps ([6,13] : List Int) = true ∧ ∃ l a b r, ([6,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b88f7ed59e9f : ¬ Clean ([17,18,22,24,25,44,45,46,47,58,59,60] : List Int) ∧ jumps ([17,18,22,24,25,44,45,46,47,58,59,60] : List Int) = true ∧ ∃ l a b r, ([17,18,22,24,25,44,45,46,47,58,59,60] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2315392baca5 : ¬ Clean ([1,2,318] : List Int) ∧ jumps ([1,2,318] : List Int) = true ∧ ∃ l a b r, ([1,2,318] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1fd5df3223e6 : ¬ Clean ([1,3,6,8,9] : List Int) ∧ jumps ([1,3,6,8,9] : List Int) = true ∧ ∃ l a b r, ([1,3,6,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_10571043082d : ¬ Clean ([1,4,5,5,6] : List Int) ∧ doubled ([1,4,5,5,6] : List Int) = true ∧ ∃ l r, ([1,4,5,5,6] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_c4a88de2c1cd : ¬ Clean ([1,2,4,7,8,12,13,15,16,19,23,24,27] : List Int) ∧ jumps ([1,2,4,7,8,12,13,15,16,19,23,24,27] : List Int) = true ∧ ∃ l a b r, ([1,2,4,7,8,12,13,15,16,19,23,24,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cf8696747f70 : ¬ Clean ([1,2,3,4,5,6,7,9,10] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0cddd48f2958 : ¬ Clean ([5,6,7,10,11,13,14] : List Int) ∧ jumps ([5,6,7,10,11,13,14] : List Int) = true ∧ ∃ l a b r, ([5,6,7,10,11,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0bca164780b3 : ¬ Clean ([1,2,5,8,9,10,11] : List Int) ∧ jumps ([1,2,5,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,5,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_038382bd594b : ¬ Clean ([1,9,11] : List Int) ∧ jumps ([1,9,11] : List Int) = true ∧ ∃ l a b r, ([1,9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0eb45ed665af : ¬ Clean ([2,5] : List Int) ∧ jumps ([2,5] : List Int) = true ∧ ∃ l a b r, ([2,5] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_96ea0e1bdfcb : ¬ Clean ([1,2,3,4,6,7,8,9,10] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cd0a66abe039 : ¬ Clean ([10,11,23,34] : List Int) ∧ jumps ([10,11,23,34] : List Int) = true ∧ ∃ l a b r, ([10,11,23,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9cdd47bccdca : ¬ Clean ([1,5,7] : List Int) ∧ jumps ([1,5,7] : List Int) = true ∧ ∃ l a b r, ([1,5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f92512471bb3 : ¬ Clean ([3,4,5,8,10,12] : List Int) ∧ jumps ([3,4,5,8,10,12] : List Int) = true ∧ ∃ l a b r, ([3,4,5,8,10,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_59a601b879bd : ¬ Clean ([1,5,13] : List Int) ∧ jumps ([1,5,13] : List Int) = true ∧ ∃ l a b r, ([1,5,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_97f8ec80497f : ¬ Clean ([7,11,13,19,22,23] : List Int) ∧ jumps ([7,11,13,19,22,23] : List Int) = true ∧ ∃ l a b r, ([7,11,13,19,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_e55a440b85b0 : ¬ Clean ([1,2,2,3,4,5] : List Int) ∧ doubled ([1,2,2,3,4,5] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_6fc0df3a81ef : ¬ Clean ([5,7,8] : List Int) ∧ jumps ([5,7,8] : List Int) = true ∧ ∃ l a b r, ([5,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f274d2769e30 : ¬ Clean ([1,47] : List Int) ∧ jumps ([1,47] : List Int) = true ∧ ∃ l a b r, ([1,47] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5692225a8e04 : ¬ Clean ([1,49] : List Int) ∧ jumps ([1,49] : List Int) = true ∧ ∃ l a b r, ([1,49] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0b3965458d6a : ¬ Clean ([1,2,3,4,6,7,8,9,10,11,12,13,14,15] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3d7585eafc8f : ¬ Clean ([1,2,3,4,5,6,8,9,10,11] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2f6bbaa1b0b2 : ¬ Clean ([1,3,4,5,7,8,9,10,11,14,15,16,20,26,27,38,40,41,44,45,46,48,50,52,53,54,55,56,58,59,60,61,62,63,64,65,67,69,70,71,72,73,74,75,77,78,79,80,82,83,85,86,87,88,89,90,91,92,94,95,96,98,99,100,101,103,104,106,108,109,110,113,114,116,118,119,120,123,125,126,128,129,130,131,132,134] : List Int) ∧ jumps ([1,3,4,5,7,8,9,10,11,14,15,16,20,26,27,38,40,41,44,45,46,48,50,52,53,54,55,56,58,59,60,61,62,63,64,65,67,69,70,71,72,73,74,75,77,78,79,80,82,83,85,86,87,88,89,90,91,92,94,95,96,98,99,100,101,103,104,106,108,109,110,113,114,116,118,119,120,123,125,126,128,129,130,131,132,134] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,7,8,9,10,11,14,15,16,20,26,27,38,40,41,44,45,46,48,50,52,53,54,55,56,58,59,60,61,62,63,64,65,67,69,70,71,72,73,74,75,77,78,79,80,82,83,85,86,87,88,89,90,91,92,94,95,96,98,99,100,101,103,104,106,108,109,110,113,114,116,118,119,120,123,125,126,128,129,130,131,132,134] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4221cf36eff6 : ¬ Clean ([2,9] : List Int) ∧ jumps ([2,9] : List Int) = true ∧ ∃ l a b r, ([2,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_afef5c1951cc : ¬ Clean ([1,3,4,5,6,9] : List Int) ∧ jumps ([1,3,4,5,6,9] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7a98e4adf29c : ¬ Clean ([5,7,10,12,14,16,17,18,20,21,22,23,25] : List Int) ∧ jumps ([5,7,10,12,14,16,17,18,20,21,22,23,25] : List Int) = true ∧ ∃ l a b r, ([5,7,10,12,14,16,17,18,20,21,22,23,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b920a923ffd8 : ¬ Clean ([2,3,7,8] : List Int) ∧ jumps ([2,3,7,8] : List Int) = true ∧ ∃ l a b r, ([2,3,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2672dcafb023 : ¬ Clean ([1,5,6] : List Int) ∧ jumps ([1,5,6] : List Int) = true ∧ ∃ l a b r, ([1,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4f31ad8161ae : ¬ Clean ([1,2,5,6,7,8] : List Int) ∧ jumps ([1,2,5,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_822edcf644cc : ¬ Clean ([1,2,3,4,5,10] : List Int) ∧ jumps ([1,2,3,4,5,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_66663af2c23e : ¬ Clean ([1,2,3,11,12,13,14,15] : List Int) ∧ jumps ([1,2,3,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f22be28718dc : ¬ Clean ([1,2,3,4,16,17] : List Int) ∧ jumps ([1,2,3,4,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5880be2f7bc1 : ¬ Clean ([1,3,4,5,7,8,9] : List Int) ∧ jumps ([1,3,4,5,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2db5b2422aed : ¬ Clean ([1,2,3,4,5,7,8,9] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_d4d711eb40ea : ¬ Clean ([1,3,3,4] : List Int) ∧ doubled ([1,3,3,4] : List Int) = true ∧ ∃ l r, ([1,3,3,4] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_ead0aa0ca064 : ¬ Clean ([2,2,3,4,5,6] : List Int) ∧ doubled ([2,2,3,4,5,6] : List Int) = true ∧ ∃ l r, ([2,2,3,4,5,6] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_7551d20d0b17 : ¬ Clean ([2,3,4,5,6,7,8,9,10,11,12,13,15] : List Int) ∧ jumps ([2,3,4,5,6,7,8,9,10,11,12,13,15] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,6,7,8,9,10,11,12,13,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0cfa028f24e7 : ¬ Clean ([2,3,4,5,6,7,14,15] : List Int) ∧ jumps ([2,3,4,5,6,7,14,15] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,6,7,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_54c6178566d8 : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,14,15,16,17,18,19,20] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,14,15,16,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,14,15,16,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f31fa60b34a6 : ¬ Clean ([1,2,4,6,7,8] : List Int) ∧ jumps ([1,2,4,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,4,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_885ce7a7c2c0 : ¬ Clean ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dd113577faa5 : ¬ Clean ([2,8,21,28] : List Int) ∧ jumps ([2,8,21,28] : List Int) = true ∧ ∃ l a b r, ([2,8,21,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7f808b8d247e : ¬ Clean ([1,2,3,4,6,7,8,9,10,11] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_916e79305e58 : ¬ Clean ([4,6,7] : List Int) ∧ jumps ([4,6,7] : List Int) = true ∧ ∃ l a b r, ([4,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_59f0acc6f9ed : ¬ Clean ([1,2,2,2,3,4,5,6] : List Int) ∧ doubled ([1,2,2,2,3,4,5,6] : List Int) = true ∧ ∃ l r, ([1,2,2,2,3,4,5,6] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_8be4a7f11187 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,26,27,28,29,30] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,26,27,28,29,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,26,27,28,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_44d2f60b0108 : ¬ Clean ([3,5,6] : List Int) ∧ jumps ([3,5,6] : List Int) = true ∧ ∃ l a b r, ([3,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dc8d226f27c6 : ¬ Clean ([4,6,7,8,9,11] : List Int) ∧ jumps ([4,6,7,8,9,11] : List Int) = true ∧ ∃ l a b r, ([4,6,7,8,9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5cce0db20734 : ¬ Clean ([5,8] : List Int) ∧ jumps ([5,8] : List Int) = true ∧ ∃ l a b r, ([5,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_228473e9d801 : ¬ Clean ([1,2,2,3,4,5,6,7,8,9,10,11,12] : List Int) ∧ doubled ([1,2,2,3,4,5,6,7,8,9,10,11,12] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6,7,8,9,10,11,12] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_e2e2ebfba2d4 : ¬ Clean ([1,2,6,8,10,11,14,15] : List Int) ∧ jumps ([1,2,6,8,10,11,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,6,8,10,11,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_413c32837250 : ¬ Clean ([2,12] : List Int) ∧ jumps ([2,12] : List Int) = true ∧ ∃ l a b r, ([2,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_568121739398 : ¬ Clean ([1,2,3,6,10,12,13,14,15,16] : List Int) ∧ jumps ([1,2,3,6,10,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,10,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_210e1239fb8c : ¬ Clean ([1,3,4,5,6,7] : List Int) ∧ jumps ([1,3,4,5,6,7] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_d854aefeac3c : ¬ Clean ([2,2,4,6,6] : List Int) ∧ doubled ([2,2,4,6,6] : List Int) = true ∧ ∃ l r, ([2,2,4,6,6] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_5e46f79ec133 : ¬ Clean ([1,2,3,3,4,5,6] : List Int) ∧ doubled ([1,2,3,3,4,5,6] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,5,6] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_5cd6718361c8 : ¬ Clean ([1,2,3,4,5,6,7,9] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_71459ff9cf2c : ¬ Clean ([1,5,8] : List Int) ∧ jumps ([1,5,8] : List Int) = true ∧ ∃ l a b r, ([1,5,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b449d91843df : ¬ Clean ([1,2,3,4,5,7,8,9,10,11] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_05c52797effc : ¬ Clean ([1,6,7,8,9,11,12,13,14,15,18,21,23] : List Int) ∧ jumps ([1,6,7,8,9,11,12,13,14,15,18,21,23] : List Int) = true ∧ ∃ l a b r, ([1,6,7,8,9,11,12,13,14,15,18,21,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1ecfea05ad65 : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4238a5c37fb4 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8574c692ec0e : ¬ Clean ([1,2,13] : List Int) ∧ jumps ([1,2,13] : List Int) = true ∧ ∃ l a b r, ([1,2,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ca3f13c4ccac : ¬ Clean ([1,2,3,4,5,6,8] : List Int) ∧ jumps ([1,2,3,4,5,6,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_083ce1614497 : ¬ Clean ([1,2,3,6,7,9,10,11] : List Int) ∧ jumps ([1,2,3,6,7,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,7,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_065ec994529f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_4390f1273273 : ¬ Clean ([1,2,3,4,4,5,5,6] : List Int) ∧ doubled ([1,2,3,4,4,5,5,6] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,5,5,6] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_a8c1d439546c : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ccca7921f5b9 : ¬ Clean ([1,2,3,5,6,7,8,10,11,12,14,15,17] : List Int) ∧ jumps ([1,2,3,5,6,7,8,10,11,12,14,15,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,10,11,12,14,15,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a1c7a1b439de : ¬ Clean ([1,2,3,4,5,6,9] : List Int) ∧ jumps ([1,2,3,4,5,6,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4b1fb0968db4 : ¬ Clean ([1,2,4,5,6,7,8,9,11] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,11] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8287d0589ae3 : ¬ Clean ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2c727c62d20e : ¬ Clean ([1,2,3,4,5,6,8,9,10,11,12,13,15,16,17,18,19,20] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11,12,13,15,16,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11,12,13,15,16,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f49ce16570ad : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12,13,14,16,17,18,19,20] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12,13,14,16,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12,13,14,16,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9853ed0b8a4f : ¬ Clean ([1,2,4,6] : List Int) ∧ jumps ([1,2,4,6] : List Int) = true ∧ ∃ l a b r, ([1,2,4,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_10485bb409e1 : ¬ Clean ([1,3,4,5,6,7,8,9,10,12,13,14] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2f293d3d4774 : ¬ Clean ([1,2,14,127,128] : List Int) ∧ jumps ([1,2,14,127,128] : List Int) = true ∧ ∃ l a b r, ([1,2,14,127,128] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_48c0d50fe910 : ¬ Clean ([2,3,4,4,5,6,7,8,9,10] : List Int) ∧ doubled ([2,3,4,4,5,6,7,8,9,10] : List Int) = true ∧ ∃ l r, ([2,3,4,4,5,6,7,8,9,10] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_01895947e94c : ¬ Clean ([1,2,3,4,6,7,9,10,11,12,13] : List Int) ∧ jumps ([1,2,3,4,6,7,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5dd221fa7370 : ¬ Clean ([1,4,6,7] : List Int) ∧ jumps ([1,4,6,7] : List Int) = true ∧ ∃ l a b r, ([1,4,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_431c465441d9 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_79c3d6f5d798 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,17,19] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,17,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,17,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_420a2fb0cbbb : ¬ Clean ([1,2,3,6,7,9] : List Int) ∧ jumps ([1,2,3,6,7,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2c09ef1edcf9 : ¬ Clean ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,30,31,32,33,34,35,37,39,40,41,43,44,45,46,47,48,50,51,53,55,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,74,75,77,78,80,82] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,30,31,32,33,34,35,37,39,40,41,43,44,45,46,47,48,50,51,53,55,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,74,75,77,78,80,82] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,30,31,32,33,34,35,37,39,40,41,43,44,45,46,47,48,50,51,53,55,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,74,75,77,78,80,82] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ec15ae392fd7 : ¬ Clean ([1,2,3,4,5,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f587c9e96878 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_87fc87f85b68 : ¬ Clean ([1,500] : List Int) ∧ jumps ([1,500] : List Int) = true ∧ ∃ l a b r, ([1,500] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c3556ba44747 : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,13,14,15,16] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0f6888043868 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6b9e74241aea : ¬ Clean ([1,3,4,6,7] : List Int) ∧ jumps ([1,3,4,6,7] : List Int) = true ∧ ∃ l a b r, ([1,3,4,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d84934819345 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cd1941d4a9e5 : ¬ Clean ([19,34,35,75,82] : List Int) ∧ jumps ([19,34,35,75,82] : List Int) = true ∧ ∃ l a b r, ([19,34,35,75,82] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8db4701463b8 : ¬ Clean ([1,3,4,5,6,8,9,10,11,13,14,15,16] : List Int) ∧ jumps ([1,3,4,5,6,8,9,10,11,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,8,9,10,11,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_50cab737c44b : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,13] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_351aef33d7c6 : ¬ Clean ([1,2,15,17,19,26,28,30,31,32] : List Int) ∧ jumps ([1,2,15,17,19,26,28,30,31,32] : List Int) = true ∧ ∃ l a b r, ([1,2,15,17,19,26,28,30,31,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bfcc55c47c78 : ¬ Clean ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5c3e0331d133 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,22,23,24,25,27,28,29,30,31,32,33,34,35,36] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,22,23,24,25,27,28,29,30,31,32,33,34,35,36] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,22,23,24,25,27,28,29,30,31,32,33,34,35,36] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b798ce7c60a7 : ¬ Clean ([1,3,5,6,7,8] : List Int) ∧ jumps ([1,3,5,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,3,5,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8384277a0b64 : ¬ Clean ([21,41] : List Int) ∧ jumps ([21,41] : List Int) = true ∧ ∃ l a b r, ([21,41] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b4266a45163e : ¬ Clean ([12,20] : List Int) ∧ jumps ([12,20] : List Int) = true ∧ ∃ l a b r, ([12,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_eb1e73593860 : ¬ Clean ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,24,25,26,27,28,29,30,31,32,33,34,35,36,38,39,40] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,24,25,26,27,28,29,30,31,32,33,34,35,36,38,39,40] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,24,25,26,27,28,29,30,31,32,33,34,35,36,38,39,40] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3a605f860578 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,26,27,28,29,30,32,33,34,35,36] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,26,27,28,29,30,32,33,34,35,36] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,26,27,28,29,30,32,33,34,35,36] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6a39abe5cdcd : ¬ Clean ([1,2,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) ∧ jumps ([1,2,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) = true ∧ ∃ l a b r, ([1,2,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0f2c9ab865fb : ¬ Clean ([1,2,4,5,6,7,8,9,10] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_99b7bc16014d : ¬ Clean ([1,2,3,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) ∧ jumps ([1,2,3,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d2f5b64d83ae : ¬ Clean ([1,2,3,5,7,8,9,10,11,12,13,14,15,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36] : List Int) ∧ jumps ([1,2,3,5,7,8,9,10,11,12,13,14,15,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,7,8,9,10,11,12,13,14,15,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f899c0b26047 : ¬ Clean ([1,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) ∧ jumps ([1,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_38287b7a934a : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_0d4f5e65faf9 : ¬ Clean ([3,4,5,5] : List Int) ∧ doubled ([3,4,5,5] : List Int) = true ∧ ∃ l r, ([3,4,5,5] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_20c6bc129b94 : ¬ Clean ([1,3,4,6] : List Int) ∧ jumps ([1,3,4,6] : List Int) = true ∧ ∃ l a b r, ([1,3,4,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_28e5aac9b4bc : ¬ Clean ([1,2,3,4,5,6,8,10,11,13] : List Int) ∧ jumps ([1,2,3,4,5,6,8,10,11,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,10,11,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bb1224980f96 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a5402e1f3885 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12,14,16,17,18,19] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12,14,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12,14,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8fbaccd7e94a : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,47,48,49,50,51,52,53,54,55] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,47,48,49,50,51,52,53,54,55] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,47,48,49,50,51,52,53,54,55] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8d472ce95fc3 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33,34,35,36,38,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33,34,35,36,38,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33,34,35,36,38,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_45eaa2b6714d : ¬ Clean ([1,2,4,5,7,9] : List Int) ∧ jumps ([1,2,4,5,7,9] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ef4b9a94c66a : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28,29] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_399db021c121 : ¬ Clean ([1,2,4,5,9,10] : List Int) ∧ jumps ([1,2,4,5,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fac8fc4725d1 : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_6850ad5118dc : ¬ Clean ([1,2,4,5,6,7,7,8,9,10] : List Int) ∧ doubled ([1,2,4,5,6,7,7,8,9,10] : List Int) = true ∧ ∃ l r, ([1,2,4,5,6,7,7,8,9,10] : List Int) = l ++ (7 : Int) :: (7 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_b9bce12b6596 : ¬ Clean ([1,2,4,6,7,9,10,11,13,14,15,16] : List Int) ∧ jumps ([1,2,4,6,7,9,10,11,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,4,6,7,9,10,11,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_20f038c97d55 : ¬ Clean ([2,2,4,5,6] : List Int) ∧ doubled ([2,2,4,5,6] : List Int) = true ∧ ∃ l r, ([2,2,4,5,6] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_aae58dacbc0e : ¬ Clean ([3,8,11] : List Int) ∧ jumps ([3,8,11] : List Int) = true ∧ ∃ l a b r, ([3,8,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f3f06a374eb8 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e9b58e4476a4 : ¬ Clean ([10,63,73] : List Int) ∧ jumps ([10,63,73] : List Int) = true ∧ ∃ l a b r, ([10,63,73] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ceb1d6c3e5b0 : ¬ Clean ([1,2,3,4,5,6,9,10,11,12,13,14,15] : List Int) ∧ jumps ([1,2,3,4,5,6,9,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,9,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ab8dd6dd91e9 : ¬ Clean ([1,2,51] : List Int) ∧ jumps ([1,2,51] : List Int) = true ∧ ∃ l a b r, ([1,2,51] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_15ae2a157b2d : ¬ Clean ([1,2,6,7,8] : List Int) ∧ jumps ([1,2,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6e437732d58c : ¬ Clean ([1,2,3,25] : List Int) ∧ jumps ([1,2,3,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b28a009e4fbe : ¬ Clean ([2,4,5,6,7] : List Int) ∧ jumps ([2,4,5,6,7] : List Int) = true ∧ ∃ l a b r, ([2,4,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dceb2ab61509 : ¬ Clean ([26,31,40,74,96,103,104,110,118] : List Int) ∧ jumps ([26,31,40,74,96,103,104,110,118] : List Int) = true ∧ ∃ l a b r, ([26,31,40,74,96,103,104,110,118] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_193cd9f13cb9 : ¬ Clean ([32,37,46,53,91,95,101,124,135,136,142,154] : List Int) ∧ jumps ([32,37,46,53,91,95,101,124,135,136,142,154] : List Int) = true ∧ ∃ l a b r, ([32,37,46,53,91,95,101,124,135,136,142,154] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c4619e537496 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1cb30675b50a : ¬ Clean ([1,2,3,4,5,6,8,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,30,31,33,34,35,36,37,38,39,41,42,43,44,45,46,47,48,49,50,51] : List Int) ∧ jumps ([1,2,3,4,5,6,8,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,30,31,33,34,35,36,37,38,39,41,42,43,44,45,46,47,48,49,50,51] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,30,31,33,34,35,36,37,38,39,41,42,43,44,45,46,47,48,49,50,51] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4f33222273ac : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,24,26,28,29,31,32,33,34,35,36,37,38,39,40,41,43,44,45,46,47,48,49,50,51,52,53,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,24,26,28,29,31,32,33,34,35,36,37,38,39,40,41,43,44,45,46,47,48,49,50,51,52,53,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,24,26,28,29,31,32,33,34,35,36,37,38,39,40,41,43,44,45,46,47,48,49,50,51,52,53,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5a00af5257a4 : ¬ Clean ([1,2,3,4,5,6,13,14] : List Int) ∧ jumps ([1,2,3,4,5,6,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4f7fe796dfb6 : ¬ Clean ([1,8,9] : List Int) ∧ jumps ([1,8,9] : List Int) = true ∧ ∃ l a b r, ([1,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b61368d9988f : ¬ Clean ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_526b67ecf1c2 : ¬ Clean ([1,26,27,28,29,30,31,32,33,34,35] : List Int) ∧ jumps ([1,26,27,28,29,30,31,32,33,34,35] : List Int) = true ∧ ∃ l a b r, ([1,26,27,28,29,30,31,32,33,34,35] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0b9432bde3cd : ¬ Clean ([3,7,8,9,10] : List Int) ∧ jumps ([3,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([3,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7516907d0a70 : ¬ Clean ([1,2,3,4,7,8,9,10,11,12,13] : List Int) ∧ jumps ([1,2,3,4,7,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,7,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_2a00b282c150 : ¬ Clean ([2,3,3] : List Int) ∧ doubled ([2,3,3] : List Int) = true ∧ ∃ l r, ([2,3,3] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_a2fb15d012c6 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_acfb1df1d114 : ¬ Clean ([1,2,3,4,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28,29,30,32] : List Int) ∧ jumps ([1,2,3,4,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28,29,30,32] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28,29,30,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b432b654abc0 : ¬ Clean ([1,2,10,11,12,13] : List Int) ∧ jumps ([1,2,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_87797a425bf7 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,33,34,35] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,33,34,35] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,33,34,35] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_250946bf5e4c : ¬ Clean ([1,2,3,9,10,11] : List Int) ∧ jumps ([1,2,3,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d742da8141ff : ¬ Clean ([1,2,3,5,6,7,9,10,12,13] : List Int) ∧ jumps ([1,2,3,5,6,7,9,10,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,9,10,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cd97378278a7 : ¬ Clean ([1,2,3,4,5,6,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36] : List Int) ∧ jumps ([1,2,3,4,5,6,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_abba0d432db8 : ¬ Clean ([1,3,4,5,7,8,9,11,13,14,15,16,17,18,27,28] : List Int) ∧ jumps ([1,3,4,5,7,8,9,11,13,14,15,16,17,18,27,28] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,7,8,9,11,13,14,15,16,17,18,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9e785cd7bee4 : ¬ Clean ([1,2,3,4,29] : List Int) ∧ jumps ([1,2,3,4,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_667821303542 : ¬ Clean ([1,31,33] : List Int) ∧ jumps ([1,31,33] : List Int) = true ∧ ∃ l a b r, ([1,31,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f636c599a572 : ¬ Clean ([2,4,5,6] : List Int) ∧ jumps ([2,4,5,6] : List Int) = true ∧ ∃ l a b r, ([2,4,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8cbc906d1f40 : ¬ Clean ([1,2,3,4,5,6,8,9,10] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_49f2d00c3d18 : ¬ Clean ([1,2,3,4,38] : List Int) ∧ jumps ([1,2,3,4,38] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,38] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_34f5ef493d6e : ¬ Clean ([1,22,23] : List Int) ∧ jumps ([1,22,23] : List Int) = true ∧ ∃ l a b r, ([1,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_d2e73124708c : ¬ Clean ([1,2,2,3,4,5,6,8] : List Int) ∧ doubled ([1,2,2,3,4,5,6,8] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6,8] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_fef615667bf0 : ¬ Clean ([2,2,2,3,4] : List Int) ∧ doubled ([2,2,2,3,4] : List Int) = true ∧ ∃ l r, ([2,2,2,3,4] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_0ccc73719f4c : ¬ Clean ([1,2,3,4,5,6,7,9,10,11] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4323b96a8241 : ¬ Clean ([1,3,4,8] : List Int) ∧ jumps ([1,3,4,8] : List Int) = true ∧ ∃ l a b r, ([1,3,4,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_713766512690 : ¬ Clean ([1,2,3,5,12] : List Int) ∧ jumps ([1,2,3,5,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8c2a8a6aea15 : ¬ Clean ([1,2,3,4,7,8] : List Int) ∧ jumps ([1,2,3,4,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a1b5fc60dd98 : ¬ Clean ([1,5,6,8,9] : List Int) ∧ jumps ([1,5,6,8,9] : List Int) = true ∧ ∃ l a b r, ([1,5,6,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_99b36655d2a0 : ¬ Clean ([1,8,10,11,12,13,14,15] : List Int) ∧ jumps ([1,8,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,8,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_652cb348dc37 : ¬ Clean ([7,9] : List Int) ∧ jumps ([7,9] : List Int) = true ∧ ∃ l a b r, ([7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6e1fe95d793e : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,41,42] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,41,42] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,41,42] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_39565ea295f4 : ¬ Clean ([358,764,779,780] : List Int) ∧ jumps ([358,764,779,780] : List Int) = true ∧ ∃ l a b r, ([358,764,779,780] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_199a28528a78 : ¬ Clean ([1,2,3,4,5,7,9] : List Int) ∧ jumps ([1,2,3,4,5,7,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_26b14d13d2d6 : ¬ Clean ([1,2,3,4,31,32,33,34,35,39] : List Int) ∧ jumps ([1,2,3,4,31,32,33,34,35,39] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,31,32,33,34,35,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_1a409a12ec9e : ¬ Clean ([1,2,3,3,4,5,6,7] : List Int) ∧ doubled ([1,2,3,3,4,5,6,7] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,5,6,7] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_a60ac9b39cc5 : ¬ Clean ([1,2,3,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) ∧ jumps ([1,2,3,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2e85aeb3db7e : ¬ Clean ([1,2,3,4,5,6,24,25] : List Int) ∧ jumps ([1,2,3,4,5,6,24,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4cd66fda0939 : ¬ Clean ([1,2,3,4,26,27,28,29] : List Int) ∧ jumps ([1,2,3,4,26,27,28,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,26,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b7a9e4875a55 : ¬ Clean ([1,2,3,4,5,6,7,8,30,31,32,33,34,35] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,30,31,32,33,34,35] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,30,31,32,33,34,35] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_11f23e23a7cd : ¬ Clean ([1,36] : List Int) ∧ jumps ([1,36] : List Int) = true ∧ ∃ l a b r, ([1,36] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4858bfed26fc : ¬ Clean ([1,2,37,38,39,40,41,42,43] : List Int) ∧ jumps ([1,2,37,38,39,40,41,42,43] : List Int) = true ∧ ∃ l a b r, ([1,2,37,38,39,40,41,42,43] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1d714608c9e6 : ¬ Clean ([1,2,44,45] : List Int) ∧ jumps ([1,2,44,45] : List Int) = true ∧ ∃ l a b r, ([1,2,44,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d70734141822 : ¬ Clean ([1,2,3,46,47] : List Int) ∧ jumps ([1,2,3,46,47] : List Int) = true ∧ ∃ l a b r, ([1,2,3,46,47] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_75db39f9996b : ¬ Clean ([1,4,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) ∧ doubled ([1,4,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) = true ∧ ∃ l r, ([1,4,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_f70a0a82a9d7 : ¬ Clean ([1,2,8,10,11,12,13,14,15] : List Int) ∧ jumps ([1,2,8,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,8,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b6a096415b39 : ¬ Clean ([1,2,3,4,5,6,7,10,11] : List Int) ∧ jumps ([1,2,3,4,5,6,7,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_a7c67eb4f1b6 : ¬ Clean ([2,2,3,6] : List Int) ∧ doubled ([2,2,3,6] : List Int) = true ∧ ∃ l r, ([2,2,3,6] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_08c2e4fd8e6f : ¬ Clean ([1,2,3,4,5,6,7,24,25] : List Int) ∧ jumps ([1,2,3,4,5,6,7,24,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_eb7d07a11475 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,103,104,105,106,107,108] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,103,104,105,106,107,108] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,103,104,105,106,107,108] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b7a579e19e59 : ¬ Clean ([1,2,5,7] : List Int) ∧ jumps ([1,2,5,7] : List Int) = true ∧ ∃ l a b r, ([1,2,5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_baf0ec202b1f : ¬ Clean ([14,17] : List Int) ∧ jumps ([14,17] : List Int) = true ∧ ∃ l a b r, ([14,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e889cfdea25b : ¬ Clean ([1,2,3,6,7,8,9,10,11,12,13] : List Int) ∧ jumps ([1,2,3,6,7,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,7,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_206eac830fa6 : ¬ Clean ([2,2,5] : List Int) ∧ doubled ([2,2,5] : List Int) = true ∧ ∃ l r, ([2,2,5] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_2ae2ee497438 : ¬ Clean ([1,2,3,4,5,7,8,10,11,12,13,14,15,16,17,18,19,21,22] : List Int) ∧ jumps ([1,2,3,4,5,7,8,10,11,12,13,14,15,16,17,18,19,21,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,10,11,12,13,14,15,16,17,18,19,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_71784dacb0f6 : ¬ Clean ([1,2,2,4,5,7,8,10,13,15,16,18,19,21,22] : List Int) ∧ doubled ([1,2,2,4,5,7,8,10,13,15,16,18,19,21,22] : List Int) = true ∧ ∃ l r, ([1,2,2,4,5,7,8,10,13,15,16,18,19,21,22] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_d608c5e9378d : ¬ Clean ([1,9,35,36,37,46] : List Int) ∧ jumps ([1,9,35,36,37,46] : List Int) = true ∧ ∃ l a b r, ([1,9,35,36,37,46] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_09f835d939b9 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,88,89,90,91,92,93,94,95,96,97] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,88,89,90,91,92,93,94,95,96,97] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,88,89,90,91,92,93,94,95,96,97] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4a854a1c7229 : ¬ Clean ([1,2,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44] : List Int) ∧ jumps ([1,2,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5989b9607809 : ¬ Clean ([2,5,6,8,9] : List Int) ∧ jumps ([2,5,6,8,9] : List Int) = true ∧ ∃ l a b r, ([2,5,6,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_117705a1f138 : ¬ Clean ([1,2,3,4,5,5,6,7] : List Int) ∧ doubled ([1,2,3,4,5,5,6,7] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,5,6,7] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_fc3d73b26d0e : ¬ Clean ([1,2,4,6,9,10,11] : List Int) ∧ jumps ([1,2,4,6,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,4,6,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_bd15908a86ae : ¬ Clean ([2,2,3,4,5] : List Int) ∧ doubled ([2,2,3,4,5] : List Int) = true ∧ ∃ l r, ([2,2,3,4,5] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_2ac05aa55db4 : ¬ Clean ([1,2,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,40,41,42,43,44,45] : List Int) ∧ jumps ([1,2,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,40,41,42,43,44,45] : List Int) = true ∧ ∃ l a b r, ([1,2,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,40,41,42,43,44,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bd8d1f296206 : ¬ Clean ([1,2,5,6,7,8,9,10,12,13] : List Int) ∧ jumps ([1,2,5,6,7,8,9,10,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,8,9,10,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3e965ef568e4 : ¬ Clean ([1,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18] : List Int) ∧ jumps ([1,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_73c844139413 : ¬ Clean ([1,3,4,7,8,9,10] : List Int) ∧ jumps ([1,3,4,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,3,4,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_9fd23e06a0b5 : ¬ Clean ([2,3,3,3] : List Int) ∧ doubled ([2,3,3,3] : List Int) = true ∧ ∃ l r, ([2,3,3,3] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_981ada954c23 : ¬ Clean ([1,3,4,5,7,9] : List Int) ∧ jumps ([1,3,4,5,7,9] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_b64051f7229d : ¬ Clean ([1,3,4,4,5] : List Int) ∧ doubled ([1,3,4,4,5] : List Int) = true ∧ ∃ l r, ([1,3,4,4,5] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_9482a09b2ec0 : ¬ Clean ([1,2,3,5,6,7,8,9,11,13,14,15,16,17,18,19,20,22] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,11,13,14,15,16,17,18,19,20,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,11,13,14,15,16,17,18,19,20,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_64702f074757 : ¬ Clean ([1,2,3,5,6,7,9,10,11,12] : List Int) ∧ jumps ([1,2,3,5,6,7,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_599455dc4607 : ¬ Clean ([1,2,5,6,7,8,9,10,11,12,13,14,15] : List Int) ∧ jumps ([1,2,5,6,7,8,9,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,8,9,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_78d1a160a36e : ¬ Clean ([1,3,4,5,6,7,8,9,10,11,12] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_68576e83a8c5 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d51c3cbe9134 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_1a4ae2beb6bc : ¬ Clean ([3,3,6] : List Int) ∧ doubled ([3,3,6] : List Int) = true ∧ ∃ l r, ([3,3,6] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_49171666aa7e : ¬ Clean ([1,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40] : List Int) ∧ jumps ([1,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40] : List Int) = true ∧ ∃ l a b r, ([1,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_68affccbb071 : ¬ Clean ([1,2,3,4,5,6,7,8,9,13,14,15] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_355112a570c2 : ¬ Clean ([2,2,3,4,5,6,7,8,9,10,11,12,13] : List Int) ∧ doubled ([2,2,3,4,5,6,7,8,9,10,11,12,13] : List Int) = true ∧ ∃ l r, ([2,2,3,4,5,6,7,8,9,10,11,12,13] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_fc6475c3e770 : ¬ Clean ([1,3,4,5,6,7,8,10,11,12] : List Int) ∧ jumps ([1,3,4,5,6,7,8,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cbdfc7ae87f9 : ¬ Clean ([1,2,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69] : List Int) ∧ jumps ([1,2,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69] : List Int) = true ∧ ∃ l a b r, ([1,2,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_390caf859047 : ¬ Clean ([1,2,3,4,5,6,8,10,12,13] : List Int) ∧ jumps ([1,2,3,4,5,6,8,10,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,10,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_d1d9856a2d34 : ¬ Clean ([1,2,3,3,4] : List Int) ∧ doubled ([1,2,3,3,4] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_9572043911cb : ¬ Clean ([1,6,7,8,10] : List Int) ∧ jumps ([1,6,7,8,10] : List Int) = true ∧ ∃ l a b r, ([1,6,7,8,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_295bd42d0d6b : ¬ Clean ([1,29] : List Int) ∧ jumps ([1,29] : List Int) = true ∧ ∃ l a b r, ([1,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5f3dfdb43942 : ¬ Clean ([13,15,16] : List Int) ∧ jumps ([13,15,16] : List Int) = true ∧ ∃ l a b r, ([13,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a0cfa4ae874e : ¬ Clean ([1,2,11] : List Int) ∧ jumps ([1,2,11] : List Int) = true ∧ ∃ l a b r, ([1,2,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fb952fcc7f95 : ¬ Clean ([1,2,3,4,6,7,8,9] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5558b5117f81 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,19,24,25,26,27,28,30,32,33,34,35,36,37,39,41,42,43,44,45,46,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,66,67] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,19,24,25,26,27,28,30,32,33,34,35,36,37,39,41,42,43,44,45,46,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,66,67] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,19,24,25,26,27,28,30,32,33,34,35,36,37,39,41,42,43,44,45,46,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,66,67] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_53e1ead03003 : ¬ Clean ([1,2,2,3,4,6,7] : List Int) ∧ doubled ([1,2,2,3,4,6,7] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,6,7] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_545445726d74 : ¬ Clean ([2,3,4,5,5,6] : List Int) ∧ doubled ([2,3,4,5,5,6] : List Int) = true ∧ ∃ l r, ([2,3,4,5,5,6] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_c71c62f02882 : ¬ Clean ([1,3,4,5,10,11,12,13,14] : List Int) ∧ jumps ([1,3,4,5,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_18855eb39c2d : ¬ Clean ([1,2,7,8,9] : List Int) ∧ jumps ([1,2,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2951f5a62db7 : ¬ Clean ([1,26,27,28] : List Int) ∧ jumps ([1,26,27,28] : List Int) = true ∧ ∃ l a b r, ([1,26,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_25744fd97979 : ¬ Clean ([1,29,30] : List Int) ∧ jumps ([1,29,30] : List Int) = true ∧ ∃ l a b r, ([1,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7b661d0ae2e9 : ¬ Clean ([1,2,8,9,11] : List Int) ∧ jumps ([1,2,8,9,11] : List Int) = true ∧ ∃ l a b r, ([1,2,8,9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_90032f4f0134 : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,32,33,34,35,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,59,60,61,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,32,33,34,35,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,59,60,61,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,32,33,34,35,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,59,60,61,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9bf56c53e3e8 : ¬ Clean ([1,2,7,8,9,10,12] : List Int) ∧ jumps ([1,2,7,8,9,10,12] : List Int) = true ∧ ∃ l a b r, ([1,2,7,8,9,10,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8c2b1a4d210d : ¬ Clean ([2,3,4,7,8,9] : List Int) ∧ jumps ([2,3,4,7,8,9] : List Int) = true ∧ ∃ l a b r, ([2,3,4,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_714aa840c311 : ¬ Clean ([1,2,4,5,6,8,9,12] : List Int) ∧ jumps ([1,2,4,5,6,8,9,12] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,8,9,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_361dfeb035da : ¬ Clean ([1,3,4,5,6,7,8,9,10,11,12,13,14] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d1b210e8df96 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_994434f9d3ba : ¬ Clean ([1,2,6,7,8,9,10,11] : List Int) ∧ jumps ([1,2,6,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,6,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f832d1e96b0a : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,14] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_15e001d26df4 : ¬ Clean ([1,2,3,4,19,20,21] : List Int) ∧ jumps ([1,2,3,4,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_0b70ac647243 : ¬ Clean ([2,2,5,6,7,8] : List Int) ∧ doubled ([2,2,5,6,7,8] : List Int) = true ∧ ∃ l r, ([2,2,5,6,7,8] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_0df74c82e6fb : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7c61d533a939 : ¬ Clean ([1,2,173] : List Int) ∧ jumps ([1,2,173] : List Int) = true ∧ ∃ l a b r, ([1,2,173] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5d40699163f5 : ¬ Clean ([67,172] : List Int) ∧ jumps ([67,172] : List Int) = true ∧ ∃ l a b r, ([67,172] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1de6db88370a : ¬ Clean ([1,58,59] : List Int) ∧ jumps ([1,58,59] : List Int) = true ∧ ∃ l a b r, ([1,58,59] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e522cc358a10 : ¬ Clean ([1,3,4,5,6,7,8] : List Int) ∧ jumps ([1,3,4,5,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1e118a7f40eb : ¬ Clean ([1,3,5,7,8,9,10,11,14,16] : List Int) ∧ jumps ([1,3,5,7,8,9,10,11,14,16] : List Int) = true ∧ ∃ l a b r, ([1,3,5,7,8,9,10,11,14,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_76c3bf6108ba : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,14,15] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_025e9afaa262 : ¬ Clean ([1,2,3,4,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,25,26,27,29,30] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,25,26,27,29,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,25,26,27,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_de1141a1873b : ¬ Clean ([1,2,3,5,6,7,8,9,11,13] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,11,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,11,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_36b177676caf : ¬ Clean ([1,7,9,24,25,29,33,37] : List Int) ∧ jumps ([1,7,9,24,25,29,33,37] : List Int) = true ∧ ∃ l a b r, ([1,7,9,24,25,29,33,37] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_54168b922a41 : ¬ Clean ([1,2,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46] : List Int) ∧ jumps ([1,2,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_978b7b671663 : ¬ Clean ([1,2,3,5,6,7,8,10] : List Int) ∧ jumps ([1,2,3,5,6,7,8,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4421ac42192b : ¬ Clean ([9,12,13,14,17] : List Int) ∧ jumps ([9,12,13,14,17] : List Int) = true ∧ ∃ l a b r, ([9,12,13,14,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_6f6432cac810 : ¬ Clean ([1,2,2,3,4,5,6,7,8,9,10,11,12,13,14,15] : List Int) ∧ doubled ([1,2,2,3,4,5,6,7,8,9,10,11,12,13,14,15] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6,7,8,9,10,11,12,13,14,15] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_a0d5aa53fbc0 : ¬ Clean ([1,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76] : List Int) ∧ jumps ([1,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76] : List Int) = true ∧ ∃ l a b r, ([1,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_52c663a2be8c : ¬ Clean ([1,2,5,6,7,8,9,10,11,12] : List Int) ∧ jumps ([1,2,5,6,7,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_c0e6588a5714 : ¬ Clean ([1,2,2,3,4,5,6,7,8,9,10,11] : List Int) ∧ doubled ([1,2,2,3,4,5,6,7,8,9,10,11] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6,7,8,9,10,11] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_92c9827fe0fc : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,45,46,47,48,49,50] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,45,46,47,48,49,50] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,45,46,47,48,49,50] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bb4dc2c07d62 : ¬ Clean ([1,2,10,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) ∧ jumps ([1,2,10,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) = true ∧ ∃ l a b r, ([1,2,10,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1ec7402b5684 : ¬ Clean ([1,2,3,65] : List Int) ∧ jumps ([1,2,3,65] : List Int) = true ∧ ∃ l a b r, ([1,2,3,65] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fe687fe12457 : ¬ Clean ([1,2,3,4,7,9,10,11,12,14] : List Int) ∧ jumps ([1,2,3,4,7,9,10,11,12,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,7,9,10,11,12,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7b1804bb8004 : ¬ Clean ([1,2,3,7,8,9,10,11] : List Int) ∧ jumps ([1,2,3,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_de4274bd80ca : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,36,37,38] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,36,37,38] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,36,37,38] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_625ef638f0d9 : ¬ Clean ([1,3,4,6,7,8] : List Int) ∧ jumps ([1,3,4,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,3,4,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_67f5e7fa0add : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_011bc554549c : ¬ Clean ([1,2,3,4,5,6,10,11,12,13,14,15,16,17,19,20,21,22,23,24,25,26,27,28,31,32,34,35,37,38,39,41,42,43,44,45,46,47] : List Int) ∧ jumps ([1,2,3,4,5,6,10,11,12,13,14,15,16,17,19,20,21,22,23,24,25,26,27,28,31,32,34,35,37,38,39,41,42,43,44,45,46,47] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,10,11,12,13,14,15,16,17,19,20,21,22,23,24,25,26,27,28,31,32,34,35,37,38,39,41,42,43,44,45,46,47] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_dfadff0c192c : ¬ Clean ([1,2,3,4,5,5,6,7,8,9] : List Int) ∧ doubled ([1,2,3,4,5,5,6,7,8,9] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,5,6,7,8,9] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_164719695caf : ¬ Clean ([1,2,3,4,26] : List Int) ∧ jumps ([1,2,3,4,26] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ec05954300d8 : ¬ Clean ([1,4,5,8,9,10] : List Int) ∧ jumps ([1,4,5,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,4,5,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_0e450b47ae98 : ¬ Clean ([1,2,3,4,4,5,6,7,8,9,10,11,12,13,14] : List Int) ∧ doubled ([1,2,3,4,4,5,6,7,8,9,10,11,12,13,14] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,5,6,7,8,9,10,11,12,13,14] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_9781102a2d8a : ¬ Clean ([1,6,7,8,9,10,11] : List Int) ∧ jumps ([1,6,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,6,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bb3a5435c909 : ¬ Clean ([1,2,66] : List Int) ∧ jumps ([1,2,66] : List Int) = true ∧ ∃ l a b r, ([1,2,66] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0cbdf309158d : ¬ Clean ([2,6,7] : List Int) ∧ jumps ([2,6,7] : List Int) = true ∧ ∃ l a b r, ([2,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_d77e22418294 : ¬ Clean ([1,2,3,4,4,12,13] : List Int) ∧ doubled ([1,2,3,4,4,12,13] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,12,13] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_1f6c118f921b : ¬ Clean ([1,2,3,4,5,6,7,8,14,15,16,17,18,19] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,14,15,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,14,15,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c57ce581a900 : ¬ Clean ([1,2,3,15,16] : List Int) ∧ jumps ([1,2,3,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_75c388f7ea49 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cbbb50dbe455 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d8908b39938b : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f84add9574d6 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12,13,14,15] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6e31958b3eb5 : ¬ Clean ([1,2,3,4,5,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) ∧ jumps ([1,2,3,4,5,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_116ab892fb7a : ¬ Clean ([1,2,3,4,5,6,27] : List Int) ∧ jumps ([1,2,3,4,5,6,27] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ba67b76404a3 : ¬ Clean ([1,2,3,4,5,28,29,30] : List Int) ∧ jumps ([1,2,3,4,5,28,29,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,28,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_354460509960 : ¬ Clean ([1,2,3,4,5,9,12,14] : List Int) ∧ jumps ([1,2,3,4,5,9,12,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,9,12,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2f82ef66380d : ¬ Clean ([1,2,4,5,7,8] : List Int) ∧ jumps ([1,2,4,5,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9477bee81a9a : ¬ Clean ([1,2,3,4,5,6,7,8,45] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,45] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d41c0e2eab8f : ¬ Clean ([1,2,3,4,52] : List Int) ∧ jumps ([1,2,3,4,52] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,52] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5f7afa95d596 : ¬ Clean ([1,2,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) ∧ jumps ([1,2,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) = true ∧ ∃ l a b r, ([1,2,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_319743d498eb : ¬ Clean ([1,2,3,5,6,7,8,9,11,12,14,16,18,19,20,22,23,24,25] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,11,12,14,16,18,19,20,22,23,24,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,11,12,14,16,18,19,20,22,23,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8facec27006b : ¬ Clean ([1,2,3,4,5,7,8,11,12,13,14,15,16,17] : List Int) ∧ jumps ([1,2,3,4,5,7,8,11,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,11,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_79510ddd7eb6 : ¬ Clean ([2,2,3,4,5,6,7,8,9,10,11,12,13,14] : List Int) ∧ doubled ([2,2,3,4,5,6,7,8,9,10,11,12,13,14] : List Int) = true ∧ ∃ l r, ([2,2,3,4,5,6,7,8,9,10,11,12,13,14] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_c2f92bb00b53 : ¬ Clean ([3,4,4] : List Int) ∧ doubled ([3,4,4] : List Int) = true ∧ ∃ l r, ([3,4,4] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_c9cdb874469f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8121b59e80ed : ¬ Clean ([1,2,3,4,5,7,8,9,10,12,13,14,15,16,18] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,12,13,14,15,16,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,12,13,14,15,16,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a6f260a1b04a : ¬ Clean ([1,5,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) ∧ jumps ([1,5,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,5,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5ba150c51cbb : ¬ Clean ([12,14,16,18,19,21,22,23,24,25,28,29,30] : List Int) ∧ jumps ([12,14,16,18,19,21,22,23,24,25,28,29,30] : List Int) = true ∧ ∃ l a b r, ([12,14,16,18,19,21,22,23,24,25,28,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_42d33b89864e : ¬ Clean ([1,2,3,4,5,6,8,9,10,11,12,13] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_38bbb294acd0 : ¬ Clean ([1,3,5,11,12,13,14] : List Int) ∧ jumps ([1,3,5,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,3,5,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9d5eeb58c414 : ¬ Clean ([1,2,3,4,5,6,7,8,27,28,29,30,31,32,33,34,35,36,37] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,27,28,29,30,31,32,33,34,35,36,37] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,27,28,29,30,31,32,33,34,35,36,37] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_24cacf513bdd : ¬ Clean ([1,2,36] : List Int) ∧ jumps ([1,2,36] : List Int) = true ∧ ∃ l a b r, ([1,2,36] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4534dece0c67 : ¬ Clean ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_44e5793c4732 : ¬ Clean ([1,2,9,10,11,12,13,14,15,16,17] : List Int) ∧ jumps ([1,2,9,10,11,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,9,10,11,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_41b903cc5ecf : ¬ Clean ([3,6,8] : List Int) ∧ jumps ([3,6,8] : List Int) = true ∧ ∃ l a b r, ([3,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6d23e624aa82 : ¬ Clean ([1,2,6,7,9,11,12] : List Int) ∧ jumps ([1,2,6,7,9,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,6,7,9,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8b6a7df9d96f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e14cb77d534a : ¬ Clean ([4,7] : List Int) ∧ jumps ([4,7] : List Int) = true ∧ ∃ l a b r, ([4,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ec449233463f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_089d0f778241 : ¬ Clean ([1,2,3,4,5,6,8,9,10,12,13,14,15,16,17,18,20,22,23,24,25,26] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,12,13,14,15,16,17,18,20,22,23,24,25,26] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,12,13,14,15,16,17,18,20,22,23,24,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_53de1635ba1c : ¬ Clean ([1,4,5,8,9,13] : List Int) ∧ jumps ([1,4,5,8,9,13] : List Int) = true ∧ ∃ l a b r, ([1,4,5,8,9,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ec9177b49984 : ¬ Clean ([3,4,10,11] : List Int) ∧ jumps ([3,4,10,11] : List Int) = true ∧ ∃ l a b r, ([3,4,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_25601aebbc08 : ¬ Clean ([1,4,7,8,9] : List Int) ∧ jumps ([1,4,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,4,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2169ca5588b9 : ¬ Clean ([1,2,3,4,5,6,7,8,9,37,38,39] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,37,38,39] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,37,38,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0f1f973e46ef : ¬ Clean ([1,3,6,7,8,9,10] : List Int) ∧ jumps ([1,3,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,3,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_42d35e66de1a : ¬ Clean ([1,2,3,4,5,6,36] : List Int) ∧ jumps ([1,2,3,4,5,6,36] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,36] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_147e29662a3b : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f15d91d0ba5b : ¬ Clean ([1,2,3,6,8] : List Int) ∧ jumps ([1,2,3,6,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_5deb65d103a0 : ¬ Clean ([2,3,4,5,5,6,7] : List Int) ∧ doubled ([2,3,4,5,5,6,7] : List Int) = true ∧ ∃ l r, ([2,3,4,5,5,6,7] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_6b2e730ab326 : ¬ Clean ([3,5,5] : List Int) ∧ doubled ([3,5,5] : List Int) = true ∧ ∃ l r, ([3,5,5] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_ffc786ab4614 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_cf28acef20f1 : ¬ Clean ([2,2,2,4] : List Int) ∧ doubled ([2,2,2,4] : List Int) = true ∧ ∃ l r, ([2,2,2,4] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_85c9502c86e9 : ¬ Clean ([3,9,10] : List Int) ∧ jumps ([3,9,10] : List Int) = true ∧ ∃ l a b r, ([3,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_b4dac0f0bc26 : ¬ Clean ([1,2,3,4,4,5] : List Int) ∧ doubled ([1,2,3,4,4,5] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,5] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_fee4b0503ac7 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3e2089587cf7 : ¬ Clean ([1,2,3,7,8,9,10] : List Int) ∧ jumps ([1,2,3,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ecd9ad1d5997 : ¬ Clean ([1,2,3,4,11] : List Int) ∧ jumps ([1,2,3,4,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_aad9183a439e : ¬ Clean ([1,4,8,14,15,16,18,19,20] : List Int) ∧ jumps ([1,4,8,14,15,16,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,4,8,14,15,16,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e0c9acad7a1b : ¬ Clean ([2,3,5,6] : List Int) ∧ jumps ([2,3,5,6] : List Int) = true ∧ ∃ l a b r, ([2,3,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a2154932b51d : ¬ Clean ([3,10] : List Int) ∧ jumps ([3,10] : List Int) = true ∧ ∃ l a b r, ([3,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cc7f4616b9eb : ¬ Clean ([1,2,3,7] : List Int) ∧ jumps ([1,2,3,7] : List Int) = true ∧ ∃ l a b r, ([1,2,3,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_d092af7b53ee : ¬ Clean ([2,4,4,5] : List Int) ∧ doubled ([2,4,4,5] : List Int) = true ∧ ∃ l r, ([2,4,4,5] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_8b0f2b7d9f1f : ¬ Clean ([1,4,9] : List Int) ∧ jumps ([1,4,9] : List Int) = true ∧ ∃ l a b r, ([1,4,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_209a99e32240 : ¬ Clean ([1,2,11,12] : List Int) ∧ jumps ([1,2,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_976277112a3d : ¬ Clean ([1,2,3,4,4,5,6,7] : List Int) ∧ doubled ([1,2,3,4,4,5,6,7] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,5,6,7] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_1cd5fa25cd29 : ¬ Clean ([2,3,43] : List Int) ∧ jumps ([2,3,43] : List Int) = true ∧ ∃ l a b r, ([2,3,43] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_2631a35d2fb2 : ¬ Clean ([1,2,3,3,4,7,9] : List Int) ∧ doubled ([1,2,3,3,4,7,9] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,7,9] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_fc5dad7b173a : ¬ Clean ([1,2,6,7,8,9] : List Int) ∧ jumps ([1,2,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_1c8f82d3d0de : ¬ Clean ([1,2,2,13] : List Int) ∧ doubled ([1,2,2,13] : List Int) = true ∧ ∃ l r, ([1,2,2,13] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_b9ac7c01c56d : ¬ Clean ([1,2,2,4] : List Int) ∧ doubled ([1,2,2,4] : List Int) = true ∧ ∃ l r, ([1,2,2,4] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_b63530727367 : ¬ Clean ([1,2,3,20] : List Int) ∧ jumps ([1,2,3,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e28b2c305ba6 : ¬ Clean ([27,44,45] : List Int) ∧ jumps ([27,44,45] : List Int) = true ∧ ∃ l a b r, ([27,44,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1aa419386a81 : ¬ Clean ([1,6,9] : List Int) ∧ jumps ([1,6,9] : List Int) = true ∧ ∃ l a b r, ([1,6,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_f2792a0fb682 : ¬ Clean ([1,3,3,3] : List Int) ∧ doubled ([1,3,3,3] : List Int) = true ∧ ∃ l r, ([1,3,3,3] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_cc0af402a532 : ¬ Clean ([1,2,10,12,14,16,19] : List Int) ∧ jumps ([1,2,10,12,14,16,19] : List Int) = true ∧ ∃ l a b r, ([1,2,10,12,14,16,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_c4fad9eec393 : ¬ Clean ([7,10,10] : List Int) ∧ doubled ([7,10,10] : List Int) = true ∧ ∃ l r, ([7,10,10] : List Int) = l ++ (10 : Int) :: (10 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_941df31ddad0 : ¬ Clean ([1,2,3,4,5,14,15,16,17,18] : List Int) ∧ jumps ([1,2,3,4,5,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4e56bfbee2fa : ¬ Clean ([3,4,10] : List Int) ∧ jumps ([3,4,10] : List Int) = true ∧ ∃ l a b r, ([3,4,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_d70f79cd6a72 : ¬ Clean ([1,4,4,6,9] : List Int) ∧ doubled ([1,4,4,6,9] : List Int) = true ∧ ∃ l r, ([1,4,4,6,9] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_61f49b86fd71 : ¬ Clean ([1,2,3,7,8,9] : List Int) ∧ jumps ([1,2,3,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_c25f2f7e82ad : ¬ Clean ([1,2,2,3,5] : List Int) ∧ doubled ([1,2,2,3,5] : List Int) = true ∧ ∃ l r, ([1,2,2,3,5] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_1b5f23941930 : ¬ Clean ([1,2,3,3,5] : List Int) ∧ doubled ([1,2,3,3,5] : List Int) = true ∧ ∃ l r, ([1,2,3,3,5] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_3e5b82354847 : ¬ Clean ([1,2,3,4,5,6,24] : List Int) ∧ jumps ([1,2,3,4,5,6,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2c18938eba96 : ¬ Clean ([1,2,3,4,5,25,26,27,28,29] : List Int) ∧ jumps ([1,2,3,4,5,25,26,27,28,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,25,26,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_7d93904bde79 : ¬ Clean ([1,2,3,4,4,6] : List Int) ∧ doubled ([1,2,3,4,4,6] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,6] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_faf6fd9a0dde : ¬ Clean ([1,2,3,43] : List Int) ∧ jumps ([1,2,3,43] : List Int) = true ∧ ∃ l a b r, ([1,2,3,43] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c80c1e0a5181 : ¬ Clean ([1,2,43] : List Int) ∧ jumps ([1,2,43] : List Int) = true ∧ ∃ l a b r, ([1,2,43] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_3dd18f98535e : ¬ Clean ([1,2,3,4,4,9] : List Int) ∧ doubled ([1,2,3,4,4,9] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,9] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_c4813ebb777d : ¬ Clean ([3,4,9,10,11] : List Int) ∧ jumps ([3,4,9,10,11] : List Int) = true ∧ ∃ l a b r, ([3,4,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0ffb20301766 : ¬ Clean ([1,4,6] : List Int) ∧ jumps ([1,4,6] : List Int) = true ∧ ∃ l a b r, ([1,4,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ab45c070558a : ¬ Clean ([1,2,3,4,17] : List Int) ∧ jumps ([1,2,3,4,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_506d4d0a28ed : ¬ Clean ([1,2,7,9] : List Int) ∧ jumps ([1,2,7,9] : List Int) = true ∧ ∃ l a b r, ([1,2,7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ba43bd0a0725 : ¬ Clean ([1,2,3,4,8,12] : List Int) ∧ jumps ([1,2,3,4,8,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,8,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_67fc320941b3 : ¬ Clean ([1,4,4] : List Int) ∧ doubled ([1,4,4] : List Int) = true ∧ ∃ l r, ([1,4,4] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_438f159077a2 : ¬ Clean ([1,2,2,5] : List Int) ∧ doubled ([1,2,2,5] : List Int) = true ∧ ∃ l r, ([1,2,2,5] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_9e2214d040ae : ¬ Clean ([36,43,83,90,94,99] : List Int) ∧ jumps ([36,43,83,90,94,99] : List Int) = true ∧ ∃ l a b r, ([36,43,83,90,94,99] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_258125ceccc1 : ¬ Clean ([39,42] : List Int) ∧ jumps ([39,42] : List Int) = true ∧ ∃ l a b r, ([39,42] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_6d9f51e820d7 : ¬ Clean ([1,2,3,4,5,6,6,7] : List Int) ∧ doubled ([1,2,3,4,5,6,6,7] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,6,7] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_2d938464d007 : ¬ Clean ([1,2,3,3,3,4] : List Int) ∧ doubled ([1,2,3,3,3,4] : List Int) = true ∧ ∃ l r, ([1,2,3,3,3,4] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_42e28b5f1060 : ¬ Clean ([1,3,9] : List Int) ∧ jumps ([1,3,9] : List Int) = true ∧ ∃ l a b r, ([1,3,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9ef43a186b94 : ¬ Clean ([2,11,17] : List Int) ∧ jumps ([2,11,17] : List Int) = true ∧ ∃ l a b r, ([2,11,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_85fa8e091b81 : ¬ Clean ([1,2,6,7] : List Int) ∧ jumps ([1,2,6,7] : List Int) = true ∧ ∃ l a b r, ([1,2,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_3bfccfdfbb49 : ¬ Clean ([1,2,2,2,4] : List Int) ∧ doubled ([1,2,2,2,4] : List Int) = true ∧ ∃ l r, ([1,2,2,2,4] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_e86ad2940036 : ¬ Clean ([1,2,2,3,4,5,5,6,6,7,7] : List Int) ∧ doubled ([1,2,2,3,4,5,5,6,6,7,7] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,5,6,6,7,7] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_ff6329516223 : ¬ Clean ([1,8,9,10] : List Int) ∧ jumps ([1,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8a333c615f07 : ¬ Clean ([1,2,6,15,17] : List Int) ∧ jumps ([1,2,6,15,17] : List Int) = true ∧ ∃ l a b r, ([1,2,6,15,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_20194855af84 : ¬ Clean ([5,6,8] : List Int) ∧ jumps ([5,6,8] : List Int) = true ∧ ∃ l a b r, ([5,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_438fc159ce25 : ¬ Clean ([3,11] : List Int) ∧ jumps ([3,11] : List Int) = true ∧ ∃ l a b r, ([3,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f02a65bc7903 : ¬ Clean ([1,3,6,8,9,11] : List Int) ∧ jumps ([1,3,6,8,9,11] : List Int) = true ∧ ∃ l a b r, ([1,3,6,8,9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bee393ca6d25 : ¬ Clean ([1,2,3,4,5,6,16] : List Int) ∧ jumps ([1,2,3,4,5,6,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9725db668f1e : ¬ Clean ([1,2,4,22] : List Int) ∧ jumps ([1,2,4,22] : List Int) = true ∧ ∃ l a b r, ([1,2,4,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cb609341ec64 : ¬ Clean ([1,8,12,13,25,26,27] : List Int) ∧ jumps ([1,8,12,13,25,26,27] : List Int) = true ∧ ∃ l a b r, ([1,8,12,13,25,26,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_354670399929 : ¬ Clean ([27,49] : List Int) ∧ jumps ([27,49] : List Int) = true ∧ ∃ l a b r, ([27,49] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ec17768ae3f9 : ¬ Clean ([1,2,3,4,16] : List Int) ∧ jumps ([1,2,3,4,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_442a34734bc3 : ¬ Clean ([1,2,5,6,7] : List Int) ∧ jumps ([1,2,5,6,7] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_58ea6958aa5b : ¬ Clean ([1,2,3,4,5,10,11,12] : List Int) ∧ jumps ([1,2,3,4,5,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cf63e84a7ac4 : ¬ Clean ([1,50] : List Int) ∧ jumps ([1,50] : List Int) = true ∧ ∃ l a b r, ([1,50] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_3f0ecd3bce0a : ¬ Clean ([1,2,2,12] : List Int) ∧ doubled ([1,2,2,12] : List Int) = true ∧ ∃ l r, ([1,2,2,12] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_70ab9fd30802 : ¬ Clean ([1,2,3,15] : List Int) ∧ jumps ([1,2,3,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_2ba735b243cb : ¬ Clean ([1,2,3,3,4,5,6,7,8,16] : List Int) ∧ doubled ([1,2,3,3,4,5,6,7,8,16] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,5,6,7,8,16] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_7233cfebe9b8 : ¬ Clean ([1,2,2,4,6,10,11] : List Int) ∧ doubled ([1,2,2,4,6,10,11] : List Int) = true ∧ ∃ l r, ([1,2,2,4,6,10,11] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_c337c49cef90 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,15] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_0e6b813244e9 : ¬ Clean ([1,2,3,3,12,13,14] : List Int) ∧ doubled ([1,2,3,3,12,13,14] : List Int) = true ∧ ∃ l r, ([1,2,3,3,12,13,14] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_555a595ee0ed : ¬ Clean ([1,3,8] : List Int) ∧ jumps ([1,3,8] : List Int) = true ∧ ∃ l a b r, ([1,3,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_3a8e5b64eeb7 : ¬ Clean ([2,2,9] : List Int) ∧ doubled ([2,2,9] : List Int) = true ∧ ∃ l r, ([2,2,9] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_553724da89ea : ¬ Clean ([1,2,18,19,20,21,22,23,24,25,26] : List Int) ∧ jumps ([1,2,18,19,20,21,22,23,24,25,26] : List Int) = true ∧ ∃ l a b r, ([1,2,18,19,20,21,22,23,24,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7c587ac967e1 : ¬ Clean ([3,5,9] : List Int) ∧ jumps ([3,5,9] : List Int) = true ∧ ∃ l a b r, ([3,5,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1f8e41b351ee : ¬ Clean ([1,2,3,4,5,8] : List Int) ∧ jumps ([1,2,3,4,5,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3a54476868b1 : ¬ Clean ([1,2,3,10] : List Int) ∧ jumps ([1,2,3,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ac546b876dd3 : ¬ Clean ([1,2,8,9,11,12] : List Int) ∧ jumps ([1,2,8,9,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,8,9,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7cfcc9ea12e1 : ¬ Clean ([1,2,3,8,9,11,12,13,16,17,18,19,20,21,22,23,24,25] : List Int) ∧ jumps ([1,2,3,8,9,11,12,13,16,17,18,19,20,21,22,23,24,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,8,9,11,12,13,16,17,18,19,20,21,22,23,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fd0fbf686c8f : ¬ Clean ([6,8] : List Int) ∧ jumps ([6,8] : List Int) = true ∧ ∃ l a b r, ([6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5d3ddd45d424 : ¬ Clean ([3,6,12] : List Int) ∧ jumps ([3,6,12] : List Int) = true ∧ ∃ l a b r, ([3,6,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3250e8abec62 : ¬ Clean ([1,2,11,12,13,14,15] : List Int) ∧ jumps ([1,2,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d8e8f2da84ec : ¬ Clean ([1,2,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67] : List Int) ∧ jumps ([1,2,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67] : List Int) = true ∧ ∃ l a b r, ([1,2,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d83686236d16 : ¬ Clean ([1,8,10] : List Int) ∧ jumps ([1,8,10] : List Int) = true ∧ ∃ l a b r, ([1,8,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_82f6cce0871a : ¬ Clean ([1,3,5,5] : List Int) ∧ doubled ([1,3,5,5] : List Int) = true ∧ ∃ l r, ([1,3,5,5] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_ab42486bab02 : ¬ Clean ([1,2,3,6,7,8,9,10,12] : List Int) ∧ jumps ([1,2,3,6,7,8,9,10,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,7,8,9,10,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4ea1f5cb25b6 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_538b8ed31165 : ¬ Clean ([1,2,3,4,5,8,9,11,12,13] : List Int) ∧ jumps ([1,2,3,4,5,8,9,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,8,9,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b0cd57425060 : ¬ Clean ([1,2,14,15,16,17,18,19,20,21,22,23,24,25,26,27] : List Int) ∧ jumps ([1,2,14,15,16,17,18,19,20,21,22,23,24,25,26,27] : List Int) = true ∧ ∃ l a b r, ([1,2,14,15,16,17,18,19,20,21,22,23,24,25,26,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_814ba9546f75 : ¬ Clean ([1,3,11] : List Int) ∧ jumps ([1,3,11] : List Int) = true ∧ ∃ l a b r, ([1,3,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e68203952bb7 : ¬ Clean ([1,9,10,11] : List Int) ∧ jumps ([1,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bf9a3f78fd8d : ¬ Clean ([1,3,5,6,8] : List Int) ∧ jumps ([1,3,5,6,8] : List Int) = true ∧ ∃ l a b r, ([1,3,5,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_850611600e26 : ¬ Clean ([1,2,3,4,15,16] : List Int) ∧ jumps ([1,2,3,4,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a50f845ff5a1 : ¬ Clean ([2,6,7,8,9,10,11] : List Int) ∧ jumps ([2,6,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([2,6,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_ea35ae6968a1 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,12] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,12] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,12] : List Int) = l ++ (12 : Int) :: (12 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_7ff4a12c40ba : ¬ Clean ([1,9,10] : List Int) ∧ jumps ([1,9,10] : List Int) = true ∧ ∃ l a b r, ([1,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_a9892206e523 : ¬ Clean ([1,3,3,6,6,7] : List Int) ∧ doubled ([1,3,3,6,6,7] : List Int) = true ∧ ∃ l r, ([1,3,3,6,6,7] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_910aef332cf2 : ¬ Clean ([1,2,6,8] : List Int) ∧ jumps ([1,2,6,8] : List Int) = true ∧ ∃ l a b r, ([1,2,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ee18e28e5cb2 : ¬ Clean ([1,4,6,7,9] : List Int) ∧ jumps ([1,4,6,7,9] : List Int) = true ∧ ∃ l a b r, ([1,4,6,7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_12534d05a61d : ¬ Clean ([1,2,3,4,5,6,6,7,8,9] : List Int) ∧ doubled ([1,2,3,4,5,6,6,7,8,9] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,6,7,8,9] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_f7026313eb7e : ¬ Clean ([26,27,40,69,71,72,73,74,79,84,86,102,103,104,105,107,108] : List Int) ∧ jumps ([26,27,40,69,71,72,73,74,79,84,86,102,103,104,105,107,108] : List Int) = true ∧ ∃ l a b r, ([26,27,40,69,71,72,73,74,79,84,86,102,103,104,105,107,108] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_40419b0387ea : ¬ Clean ([1,5,5,7] : List Int) ∧ doubled ([1,5,5,7] : List Int) = true ∧ ∃ l r, ([1,5,5,7] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_b49df6fd50ad : ¬ Clean ([8,8,15,16,17,18,19,20,21,22] : List Int) ∧ doubled ([8,8,15,16,17,18,19,20,21,22] : List Int) = true ∧ ∃ l r, ([8,8,15,16,17,18,19,20,21,22] : List Int) = l ++ (8 : Int) :: (8 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_ce1ff896e5d2 : ¬ Clean ([1,2,3,4,12] : List Int) ∧ jumps ([1,2,3,4,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7930d89bacf1 : ¬ Clean ([1,2,3,4,21] : List Int) ∧ jumps ([1,2,3,4,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_09504fab9aeb : ¬ Clean ([1,22] : List Int) ∧ jumps ([1,22] : List Int) = true ∧ ∃ l a b r, ([1,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_57ed775ae208 : ¬ Clean ([1,2,30] : List Int) ∧ jumps ([1,2,30] : List Int) = true ∧ ∃ l a b r, ([1,2,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ff756c45798b : ¬ Clean ([1,2,31,32,33,34,35,36,37,38] : List Int) ∧ jumps ([1,2,31,32,33,34,35,36,37,38] : List Int) = true ∧ ∃ l a b r, ([1,2,31,32,33,34,35,36,37,38] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9eb7df9e2232 : ¬ Clean ([1,2,3,4,5,6,7,22] : List Int) ∧ jumps ([1,2,3,4,5,6,7,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f1a34fb51908 : ¬ Clean ([1,3,9,10] : List Int) ∧ jumps ([1,3,9,10] : List Int) = true ∧ ∃ l a b r, ([1,3,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3a3fbaa9fcaf : ¬ Clean ([1,2,3,6,7,18] : List Int) ∧ jumps ([1,2,3,6,7,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,7,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4a58b4190bd3 : ¬ Clean ([1,2,698] : List Int) ∧ jumps ([1,2,698] : List Int) = true ∧ ∃ l a b r, ([1,2,698] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bef7434f8a35 : ¬ Clean ([1,3,5,6,7,8,10,11] : List Int) ∧ jumps ([1,3,5,6,7,8,10,11] : List Int) = true ∧ ∃ l a b r, ([1,3,5,6,7,8,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_70d67e5237db : ¬ Clean ([5,7,8,9,10] : List Int) ∧ jumps ([5,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([5,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_ce5d18613ff4 : ¬ Clean ([1,2,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) ∧ doubled ([1,2,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_04de8bb3d50e : ¬ Clean ([1,2,9,10,11,12,13] : List Int) ∧ jumps ([1,2,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dc5483d88f00 : ¬ Clean ([1,2,3,4,8] : List Int) ∧ jumps ([1,2,3,4,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7e18a49967fd : ¬ Clean ([1,5,6,7,8,9,10,11] : List Int) ∧ jumps ([1,5,6,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,5,6,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2e7c44a11c55 : ¬ Clean ([1,3,10] : List Int) ∧ jumps ([1,3,10] : List Int) = true ∧ ∃ l a b r, ([1,3,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_318a695c2295 : ¬ Clean ([11,16] : List Int) ∧ jumps ([11,16] : List Int) = true ∧ ∃ l a b r, ([11,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9207e433d3fd : ¬ Clean ([1,3,4,7] : List Int) ∧ jumps ([1,3,4,7] : List Int) = true ∧ ∃ l a b r, ([1,3,4,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_95dcd7289663 : ¬ Clean ([3,4,12] : List Int) ∧ jumps ([3,4,12] : List Int) = true ∧ ∃ l a b r, ([3,4,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6f0b7d4adf55 : ¬ Clean ([2,5,6,7,8,9,16,17] : List Int) ∧ jumps ([2,5,6,7,8,9,16,17] : List Int) = true ∧ ∃ l a b r, ([2,5,6,7,8,9,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c99984fe7c38 : ¬ Clean ([6,16] : List Int) ∧ jumps ([6,16] : List Int) = true ∧ ∃ l a b r, ([6,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_61b64c424d87 : ¬ Clean ([2,3,3,4] : List Int) ∧ doubled ([2,3,3,4] : List Int) = true ∧ ∃ l r, ([2,3,3,4] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_2aa07ed631f0 : ¬ Clean ([4,5,8,9,13,14,15,16,19,20] : List Int) ∧ jumps ([4,5,8,9,13,14,15,16,19,20] : List Int) = true ∧ ∃ l a b r, ([4,5,8,9,13,14,15,16,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_945bccb33bf2 : ¬ Clean ([1,4,13] : List Int) ∧ jumps ([1,4,13] : List Int) = true ∧ ∃ l a b r, ([1,4,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bc12a2e8fa2c : ¬ Clean ([1,2,3,8,9,11,12,13,14] : List Int) ∧ jumps ([1,2,3,8,9,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,8,9,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_aa69738adf69 : ¬ Clean ([1,2,7,9,15] : List Int) ∧ jumps ([1,2,7,9,15] : List Int) = true ∧ ∃ l a b r, ([1,2,7,9,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_313ed20e99cb : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e6930fd117b0 : ¬ Clean ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,25,26,27,28,29] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,25,26,27,28,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,25,26,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_46346abd1196 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,28] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,28] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3da94d17c802 : ¬ Clean ([1,6,7,12] : List Int) ∧ jumps ([1,6,7,12] : List Int) = true ∧ ∃ l a b r, ([1,6,7,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_14556609112f : ¬ Clean ([2,2,3,4,5,6,7,8,9,10] : List Int) ∧ doubled ([2,2,3,4,5,6,7,8,9,10] : List Int) = true ∧ ∃ l r, ([2,2,3,4,5,6,7,8,9,10] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_c82e8d365c29 : ¬ Clean ([3,6,7,8,9] : List Int) ∧ jumps ([3,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([3,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c4d00adecb03 : ¬ Clean ([2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18] : List Int) ∧ jumps ([2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_f7010fe8dd89 : ¬ Clean ([1,2,3,3,25] : List Int) ∧ doubled ([1,2,3,3,25] : List Int) = true ∧ ∃ l r, ([1,2,3,3,25] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_777f4e5b664e : ¬ Clean ([1,25] : List Int) ∧ jumps ([1,25] : List Int) = true ∧ ∃ l a b r, ([1,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_55046ffbf521 : ¬ Clean ([1,2,3,4,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) ∧ jumps ([1,2,3,4,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e9aa11ca4384 : ¬ Clean ([1,9,23,28,32,43,45,46,49,57] : List Int) ∧ jumps ([1,9,23,28,32,43,45,46,49,57] : List Int) = true ∧ ∃ l a b r, ([1,9,23,28,32,43,45,46,49,57] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_034b3b6c128f : ¬ Clean ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_3706ef93a3bb : ¬ Clean ([1,2,3,4,5,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56] : List Int) ∧ doubled ([1,2,3,4,5,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_d1026bbb8b23 : ¬ Clean ([11,21,23] : List Int) ∧ jumps ([11,21,23] : List Int) = true ∧ ∃ l a b r, ([11,21,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bd75dbeca52a : ¬ Clean ([1,2,3,16,17] : List Int) ∧ jumps ([1,2,3,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_09ce61371ad5 : ¬ Clean ([1,3,3,4,5] : List Int) ∧ doubled ([1,3,3,4,5] : List Int) = true ∧ ∃ l r, ([1,3,3,4,5] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_111522b6a76e : ¬ Clean ([1,2,16] : List Int) ∧ jumps ([1,2,16] : List Int) = true ∧ ∃ l a b r, ([1,2,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3e45f51a3c55 : ¬ Clean ([1,2,3,4,5,8,9,13,14,15,16,17,18,21,22,23,24,25,26,27] : List Int) ∧ jumps ([1,2,3,4,5,8,9,13,14,15,16,17,18,21,22,23,24,25,26,27] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,8,9,13,14,15,16,17,18,21,22,23,24,25,26,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5b76dd706b93 : ¬ Clean ([1,2,4,11] : List Int) ∧ jumps ([1,2,4,11] : List Int) = true ∧ ∃ l a b r, ([1,2,4,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a408690d3dd3 : ¬ Clean ([1,3,4,6,7,8,12,14,15,16,17,19] : List Int) ∧ jumps ([1,3,4,6,7,8,12,14,15,16,17,19] : List Int) = true ∧ ∃ l a b r, ([1,3,4,6,7,8,12,14,15,16,17,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_214fbd8b0226 : ¬ Clean ([2,3,4,5,6,7,10,11] : List Int) ∧ jumps ([2,3,4,5,6,7,10,11] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,6,7,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_520aa5fba593 : ¬ Clean ([2,7,9,10] : List Int) ∧ jumps ([2,7,9,10] : List Int) = true ∧ ∃ l a b r, ([2,7,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6ca9b4e14270 : ¬ Clean ([4,5,8,9,10,11,12,13,15,16,17,19,20,21,23,24,29] : List Int) ∧ jumps ([4,5,8,9,10,11,12,13,15,16,17,19,20,21,23,24,29] : List Int) = true ∧ ∃ l a b r, ([4,5,8,9,10,11,12,13,15,16,17,19,20,21,23,24,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_49c096107f04 : ¬ Clean ([1,30,32,33,36] : List Int) ∧ jumps ([1,30,32,33,36] : List Int) = true ∧ ∃ l a b r, ([1,30,32,33,36] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8a2283791c10 : ¬ Clean ([3,5,6,7,9,10,12,14,17,19,20,21,22,24] : List Int) ∧ jumps ([3,5,6,7,9,10,12,14,17,19,20,21,22,24] : List Int) = true ∧ ∃ l a b r, ([3,5,6,7,9,10,12,14,17,19,20,21,22,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_f63fa11274f0 : ¬ Clean ([1,2,3,4,5,5,6,7,8,9,10,11] : List Int) ∧ doubled ([1,2,3,4,5,5,6,7,8,9,10,11] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,5,6,7,8,9,10,11] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_0a936ea20e17 : ¬ Clean ([1,2,12,13] : List Int) ∧ jumps ([1,2,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cc1752014729 : ¬ Clean ([3,7] : List Int) ∧ jumps ([3,7] : List Int) = true ∧ ∃ l a b r, ([3,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7170084c58f4 : ¬ Clean ([9,19,23,25,29,40,42,64,125,127] : List Int) ∧ jumps ([9,19,23,25,29,40,42,64,125,127] : List Int) = true ∧ ∃ l a b r, ([9,19,23,25,29,40,42,64,125,127] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ad8be137ba5a : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,153,161] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,153,161] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,153,161] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6e345857ca78 : ¬ Clean ([1,3,5,7,9,15,16,20,24] : List Int) ∧ jumps ([1,3,5,7,9,15,16,20,24] : List Int) = true ∧ ∃ l a b r, ([1,3,5,7,9,15,16,20,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7e4ef7dc4d35 : ¬ Clean ([7,17] : List Int) ∧ jumps ([7,17] : List Int) = true ∧ ∃ l a b r, ([7,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_525a69d146c8 : ¬ Clean ([18,49,113] : List Int) ∧ jumps ([18,49,113] : List Int) = true ∧ ∃ l a b r, ([18,49,113] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e35bdd2a2264 : ¬ Clean ([11,14,29,35,38,48,52] : List Int) ∧ jumps ([11,14,29,35,38,48,52] : List Int) = true ∧ ∃ l a b r, ([11,14,29,35,38,48,52] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0369e0a2085c : ¬ Clean ([12,77,96,155,215,222] : List Int) ∧ jumps ([12,77,96,155,215,222] : List Int) = true ∧ ∃ l a b r, ([12,77,96,155,215,222] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2e6cc91e78b2 : ¬ Clean ([1,3,8,9,10,11,12,13,14,19,21,26,33,35,37,40,44] : List Int) ∧ jumps ([1,3,8,9,10,11,12,13,14,19,21,26,33,35,37,40,44] : List Int) = true ∧ ∃ l a b r, ([1,3,8,9,10,11,12,13,14,19,21,26,33,35,37,40,44] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ec937fb214b6 : ¬ Clean ([15,23,45] : List Int) ∧ jumps ([15,23,45] : List Int) = true ∧ ∃ l a b r, ([15,23,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_556546065f34 : ¬ Clean ([1,9,16,17,20,21,22,36,38,41,50,57,61,62,72,76,109,113] : List Int) ∧ jumps ([1,9,16,17,20,21,22,36,38,41,50,57,61,62,72,76,109,113] : List Int) = true ∧ ∃ l a b r, ([1,9,16,17,20,21,22,36,38,41,50,57,61,62,72,76,109,113] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b3298b05722d : ¬ Clean ([54,59] : List Int) ∧ jumps ([54,59] : List Int) = true ∧ ∃ l a b r, ([54,59] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5c4dd2cfd190 : ¬ Clean ([1,2,5,8,15,20] : List Int) ∧ jumps ([1,2,5,8,15,20] : List Int) = true ∧ ∃ l a b r, ([1,2,5,8,15,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ec079c14d8e4 : ¬ Clean ([1,6,11,18,22,25,26] : List Int) ∧ jumps ([1,6,11,18,22,25,26] : List Int) = true ∧ ∃ l a b r, ([1,6,11,18,22,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_82976d0ac487 : ¬ Clean ([1,5,6,7,10,11,13,15,16,19,21,26,34,35,36,37] : List Int) ∧ jumps ([1,5,6,7,10,11,13,15,16,19,21,26,34,35,36,37] : List Int) = true ∧ ∃ l a b r, ([1,5,6,7,10,11,13,15,16,19,21,26,34,35,36,37] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4a0e300b5695 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_58be7cbbd52a : ¬ Clean ([1,2,2,3,5,6,7,8,9] : List Int) ∧ doubled ([1,2,2,3,5,6,7,8,9] : List Int) = true ∧ ∃ l r, ([1,2,2,3,5,6,7,8,9] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_851ae2c117cb : ¬ Clean ([2,4,5,6,7,8] : List Int) ∧ jumps ([2,4,5,6,7,8] : List Int) = true ∧ ∃ l a b r, ([2,4,5,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d023b54bf628 : ¬ Clean ([1,2,3,4,5,6,8,9,10,11,12,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11,12,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11,12,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_93371f26ccfd : ¬ Clean ([3,3,3,3,3,3] : List Int) ∧ doubled ([3,3,3,3,3,3] : List Int) = true ∧ ∃ l r, ([3,3,3,3,3,3] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_1b8cbb316130 : ¬ Clean ([1,2,2,3,4,5,7,9] : List Int) ∧ doubled ([1,2,2,3,4,5,7,9] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,7,9] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_1cf7c47016a2 : ¬ Clean ([4,11] : List Int) ∧ jumps ([4,11] : List Int) = true ∧ ∃ l a b r, ([4,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9c9073854f2c : ¬ Clean ([1,4,5,6,8] : List Int) ∧ jumps ([1,4,5,6,8] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9ce080f4e137 : ¬ Clean ([2,15] : List Int) ∧ jumps ([2,15] : List Int) = true ∧ ∃ l a b r, ([2,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2fee2c2b6135 : ¬ Clean ([1,9,10,11,13,17,18,20,21,25] : List Int) ∧ jumps ([1,9,10,11,13,17,18,20,21,25] : List Int) = true ∧ ∃ l a b r, ([1,9,10,11,13,17,18,20,21,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5c11617e9dd1 : ¬ Clean ([1,2,6,7,8,13,19] : List Int) ∧ jumps ([1,2,6,7,8,13,19] : List Int) = true ∧ ∃ l a b r, ([1,2,6,7,8,13,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5c40227019e0 : ¬ Clean ([1,2,3,4,6,7,10] : List Int) ∧ jumps ([1,2,3,4,6,7,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_782a0ebfba28 : ¬ Clean ([1,2,3,4,5,6,7,8,10] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_be1056eca6db : ¬ Clean ([1,2,62,63,64,65,66,67,68,69,70] : List Int) ∧ jumps ([1,2,62,63,64,65,66,67,68,69,70] : List Int) = true ∧ ∃ l a b r, ([1,2,62,63,64,65,66,67,68,69,70] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cdeb52afabc4 : ¬ Clean ([1,2,3,4,5,6,7,8,9,71] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,71] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,71] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bfbc9ec21235 : ¬ Clean ([1,2,3,4,5,6,72] : List Int) ∧ jumps ([1,2,3,4,5,6,72] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,72] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_476b8e6916ed : ¬ Clean ([1,2,3,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,95,96,97] : List Int) ∧ jumps ([1,2,3,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,95,96,97] : List Int) = true ∧ ∃ l a b r, ([1,2,3,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,95,96,97] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e049c7716394 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,17,18] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_20cec8812ffc : ¬ Clean ([1,2,3,4,5,25,26,27,28,29,30,31,32,33,35,36,37,38,39,40,41,42,43] : List Int) ∧ jumps ([1,2,3,4,5,25,26,27,28,29,30,31,32,33,35,36,37,38,39,40,41,42,43] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,25,26,27,28,29,30,31,32,33,35,36,37,38,39,40,41,42,43] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_096c31e5f549 : ¬ Clean ([1,5,6,7,8,9,11,13] : List Int) ∧ jumps ([1,5,6,7,8,9,11,13] : List Int) = true ∧ ∃ l a b r, ([1,5,6,7,8,9,11,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4fbe8c57dc32 : ¬ Clean ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18,20,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,45,47,48,49,50,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,70,71,72,73,74,75,76,77,78,79,80,81,82,83,85,86,87,88,90,91,92,93,94,95,97,98,99,100,101,102,103,104,106,107,108,109,110,111,112,113,114,116,117,118,119,121,122,123,125,127,128,130] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18,20,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,45,47,48,49,50,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,70,71,72,73,74,75,76,77,78,79,80,81,82,83,85,86,87,88,90,91,92,93,94,95,97,98,99,100,101,102,103,104,106,107,108,109,110,111,112,113,114,116,117,118,119,121,122,123,125,127,128,130] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18,20,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,45,47,48,49,50,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,70,71,72,73,74,75,76,77,78,79,80,81,82,83,85,86,87,88,90,91,92,93,94,95,97,98,99,100,101,102,103,104,106,107,108,109,110,111,112,113,114,116,117,118,119,121,122,123,125,127,128,130] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_666b3a823ce8 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,45,46,47,48,49,51,52,53,55,56,58,59,61,62,63,64,65,66,67,68,69,70,71,72,73,75,76,77,78,79,80,81,82,83,84,86,87,88,89,90] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,45,46,47,48,49,51,52,53,55,56,58,59,61,62,63,64,65,66,67,68,69,70,71,72,73,75,76,77,78,79,80,81,82,83,84,86,87,88,89,90] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,45,46,47,48,49,51,52,53,55,56,58,59,61,62,63,64,65,66,67,68,69,70,71,72,73,75,76,77,78,79,80,81,82,83,84,86,87,88,89,90] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8d949973ab25 : ¬ Clean ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_07b6669dec2c : ¬ Clean ([1,2,3,4,5,8,10,11,12,13,16,28,41,45,46,48,51,53] : List Int) ∧ jumps ([1,2,3,4,5,8,10,11,12,13,16,28,41,45,46,48,51,53] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,8,10,11,12,13,16,28,41,45,46,48,51,53] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_396bdb757994 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a83dcaa278cc : ¬ Clean ([1,2,3,4,5,6,7,8,10,12,13,15,16,17,18,19,20,22,23,25,26,27,28,29] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,12,13,15,16,17,18,19,20,22,23,25,26,27,28,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,12,13,15,16,17,18,19,20,22,23,25,26,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4652b4ff0613 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_17ee14c2f430 : ¬ Clean ([1,5,6,8,10,12,13] : List Int) ∧ jumps ([1,5,6,8,10,12,13] : List Int) = true ∧ ∃ l a b r, ([1,5,6,8,10,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_160c635ccc3d : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,19] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e8e6f009dcf1 : ¬ Clean ([1,2,4,5,6,7,8,10,11,12,13,14,15] : List Int) ∧ jumps ([1,2,4,5,6,7,8,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b7009d977296 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9f6ba67c284b : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2ae922deec3f : ¬ Clean ([3,8,10] : List Int) ∧ jumps ([3,8,10] : List Int) = true ∧ ∃ l a b r, ([3,8,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_24ad5a5d2afb : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2e33a80bdcc9 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,19,20,21,22,23,25,26,28,29,30] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,19,20,21,22,23,25,26,28,29,30] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,19,20,21,22,23,25,26,28,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_695c95d162ba : ¬ Clean ([1,2,3,5,7,8,9,10] : List Int) ∧ jumps ([1,2,3,5,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_74ab6a896aff : ¬ Clean ([1,2,3,4,9,10,11,12,13,14,15,16,17,18,19] : List Int) ∧ jumps ([1,2,3,4,9,10,11,12,13,14,15,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,9,10,11,12,13,14,15,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_73a1ba387945 : ¬ Clean ([1,2,3,4,5,6,7,9,10,11,12,13,14,16] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11,12,13,14,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11,12,13,14,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_61d04d79c509 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,18,19,21,25,27,29,31,32,34,36,40,41,43,45,47,49,51,52,57,59,60,62,64,66,67,69,70,71] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,18,19,21,25,27,29,31,32,34,36,40,41,43,45,47,49,51,52,57,59,60,62,64,66,67,69,70,71] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,18,19,21,25,27,29,31,32,34,36,40,41,43,45,47,49,51,52,57,59,60,62,64,66,67,69,70,71] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8b5d296af910 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,23] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6c659197b350 : ¬ Clean ([1,2,3,4,6,7,8,10,11,12,13,14,15,17,18,19,21,22,23,24] : List Int) ∧ jumps ([1,2,3,4,6,7,8,10,11,12,13,14,15,17,18,19,21,22,23,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,10,11,12,13,14,15,17,18,19,21,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b071fca4149a : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_20241618b345 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,19,20,21,22,23,25,26,27,28,29,30] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,19,20,21,22,23,25,26,27,28,29,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,19,20,21,22,23,25,26,27,28,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ce9efe3ba3e9 : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_35c3183e5783 : ¬ Clean ([1,2,3,4,5,7,8,10,11,12,13,14,15,17,18,19,20,21,22] : List Int) ∧ jumps ([1,2,3,4,5,7,8,10,11,12,13,14,15,17,18,19,20,21,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,10,11,12,13,14,15,17,18,19,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e9e133e24253 : ¬ Clean ([1,2,3,14,16,17,18,19,20,21,22,23,24,25,27,28,29,30,31,32,33,34,35,36,37,39,40,41,42,44,45,46,47,48,49,51,52,53,55,57,58,59,60,62,63,64,65,67,68,69,70,71,72,73,74,75,76,77,79] : List Int) ∧ jumps ([1,2,3,14,16,17,18,19,20,21,22,23,24,25,27,28,29,30,31,32,33,34,35,36,37,39,40,41,42,44,45,46,47,48,49,51,52,53,55,57,58,59,60,62,63,64,65,67,68,69,70,71,72,73,74,75,76,77,79] : List Int) = true ∧ ∃ l a b r, ([1,2,3,14,16,17,18,19,20,21,22,23,24,25,27,28,29,30,31,32,33,34,35,36,37,39,40,41,42,44,45,46,47,48,49,51,52,53,55,57,58,59,60,62,63,64,65,67,68,69,70,71,72,73,74,75,76,77,79] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9108dd47fdad : ¬ Clean ([1,2,3,5,6,8,9,11,12,14,15,16] : List Int) ∧ jumps ([1,2,3,5,6,8,9,11,12,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,8,9,11,12,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_57105911c3bd : ¬ Clean ([2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) ∧ jumps ([2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8def79306e71 : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12,13,14] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d4615dcd4215 : ¬ Clean ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7ddf89e9fdf1 : ¬ Clean ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c2469e70a03a : ¬ Clean ([1,2,3,26] : List Int) ∧ jumps ([1,2,3,26] : List Int) = true ∧ ∃ l a b r, ([1,2,3,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a6c1feddfd77 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,42,43] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,42,43] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,42,43] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bbfbc787d23e : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,17,18,19] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6cb51fda5cff : ¬ Clean ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a5cb5f1560e7 : ¬ Clean ([1,2,3,4,5,6,8,10,11,12,13,14] : List Int) ∧ jumps ([1,2,3,4,5,6,8,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4c430be479b4 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,33,34,35,36,38,39,40,42] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,33,34,35,36,38,39,40,42] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,33,34,35,36,38,39,40,42] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_03ac292706ed : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,63] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,63] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,63] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ab9d7f7fe5af : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,64,65] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,64,65] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,64,65] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5ba0c83904d9 : ¬ Clean ([1,2,3,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36,37,38,39] : List Int) ∧ jumps ([1,2,3,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36,37,38,39] : List Int) = true ∧ ∃ l a b r, ([1,2,3,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36,37,38,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_25150daef3fb : ¬ Clean ([1,2,3,4,6,7,8,9,10,11,12,14,15,16,17,18,19,20,21,22,23,24,26,28,29,31,32,33,34,35,37] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,10,11,12,14,15,16,17,18,19,20,21,22,23,24,26,28,29,31,32,33,34,35,37] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,10,11,12,14,15,16,17,18,19,20,21,22,23,24,26,28,29,31,32,33,34,35,37] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dd31f146a64d : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9df53212b257 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ca89ad24e6b0 : ¬ Clean ([1,2,3,5,6,9,10,11,12] : List Int) ∧ jumps ([1,2,3,5,6,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1fff08ab7044 : ¬ Clean ([1,2,3,4,5,6,8,9,10,11,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4248dc03b040 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d3c6d4578f31 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36,37,39,40,41,42] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36,37,39,40,41,42] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36,37,39,40,41,42] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5ef9e1dab4c6 : ¬ Clean ([1,2,3,5,6,7,8,10,11,13] : List Int) ∧ jumps ([1,2,3,5,6,7,8,10,11,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,10,11,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8bdd304919b0 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7d5b032f25ef : ¬ Clean ([1,2,3,5,7,8,9,10,11,12,13] : List Int) ∧ jumps ([1,2,3,5,7,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,7,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_350be7aad5ec : ¬ Clean ([1,2,4,6,7,8,9] : List Int) ∧ jumps ([1,2,4,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,4,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cfa22e25d92b : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12,14,16,17] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12,14,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12,14,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0b4d427d7f49 : ¬ Clean ([1,2,3,5,6,8,9,10,11,13,14,15,17,18,19,21,23,24,26,28,29,30,31,33,35,36,37,39,41,43,45,46,47,48,50,52,54,55] : List Int) ∧ jumps ([1,2,3,5,6,8,9,10,11,13,14,15,17,18,19,21,23,24,26,28,29,30,31,33,35,36,37,39,41,43,45,46,47,48,50,52,54,55] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,8,9,10,11,13,14,15,17,18,19,21,23,24,26,28,29,30,31,33,35,36,37,39,41,43,45,46,47,48,50,52,54,55] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3d9d2d7328ad : ¬ Clean ([1,2,3,4,5,6,8,9,10,11,12] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_65970cc17304 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,34,35,36,37,38,39,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,34,35,36,37,38,39,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,34,35,36,37,38,39,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4d433064e16d : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,29,30,31,32,33,34,35,36,37,38,39,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,29,30,31,32,33,34,35,36,37,38,39,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,29,30,31,32,33,34,35,36,37,38,39,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ea719d63e005 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,46,47,49,50,51] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,46,47,49,50,51] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,46,47,49,50,51] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1241f11505d3 : ¬ Clean ([1,2,3,4,5,60,61,62,63] : List Int) ∧ jumps ([1,2,3,4,5,60,61,62,63] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,60,61,62,63] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f5b101e256e2 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_8168b8029c9f : ¬ Clean ([1,2,3,3,17] : List Int) ∧ doubled ([1,2,3,3,17] : List Int) = true ∧ ∃ l r, ([1,2,3,3,17] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_ae6327b57cbc : ¬ Clean ([1,2,3,4,24,25,26] : List Int) ∧ jumps ([1,2,3,4,24,25,26] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,24,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_eb07f584c210 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26,27,28,30,31,32,33,34,35,36,37,38,39,40,41,42,43,45,46,47] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26,27,28,30,31,32,33,34,35,36,37,38,39,40,41,42,43,45,46,47] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26,27,28,30,31,32,33,34,35,36,37,38,39,40,41,42,43,45,46,47] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_830799ae4c3f : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_09793644ae17 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,21,22,23] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9efb0ca51286 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,26,27,29,30,31,32,33,35,36,39,40,41,42,43,44,45,47,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,66,67,68,70,71,72,73,74,75,76,77,78,79,81,82,83,84,85,87,88,89,91,92,93,94,95,96,97,98,99,100,103,104,105,106,107,108,109,110,111,112,113,115,117,118,119,120,121,122,124,125,126,128,129,130,132,134,135,136,137,138,139,140,141,142,143,144,146,147,149,151,152] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,26,27,29,30,31,32,33,35,36,39,40,41,42,43,44,45,47,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,66,67,68,70,71,72,73,74,75,76,77,78,79,81,82,83,84,85,87,88,89,91,92,93,94,95,96,97,98,99,100,103,104,105,106,107,108,109,110,111,112,113,115,117,118,119,120,121,122,124,125,126,128,129,130,132,134,135,136,137,138,139,140,141,142,143,144,146,147,149,151,152] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,26,27,29,30,31,32,33,35,36,39,40,41,42,43,44,45,47,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,66,67,68,70,71,72,73,74,75,76,77,78,79,81,82,83,84,85,87,88,89,91,92,93,94,95,96,97,98,99,100,103,104,105,106,107,108,109,110,111,112,113,115,117,118,119,120,121,122,124,125,126,128,129,130,132,134,135,136,137,138,139,140,141,142,143,144,146,147,149,151,152] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e51c4794a251 : ¬ Clean ([1,2,3,4,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,30,31,32,33,34,35] : List Int) ∧ jumps ([1,2,3,4,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,30,31,32,33,34,35] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,30,31,32,33,34,35] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f5bc44fa6521 : ¬ Clean ([1,2,3,4,5,6,7,9,10,11,12,13,14,15] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_ccf2a9470bf7 : ¬ Clean ([2,3,4,5,6,6] : List Int) ∧ doubled ([2,3,4,5,6,6] : List Int) = true ∧ ∃ l r, ([2,3,4,5,6,6] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_f5a4d106ff9c : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12,14,15,16,17,18] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0c8729699ee8 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,49,50,51,52,53] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,49,50,51,52,53] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,49,50,51,52,53] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_facfdeaec741 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7e9f595bc550 : ¬ Clean ([1,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,34] : List Int) ∧ jumps ([1,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,34] : List Int) = true ∧ ∃ l a b r, ([1,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cecfc04b3084 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,23,24,25,26,27,28,29,32,33] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,23,24,25,26,27,28,29,32,33] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,23,24,25,26,27,28,29,32,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9915b120a804 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,23,24,25,26,27,28,29,31,32,33,34,35,36,37,38,39] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,23,24,25,26,27,28,29,31,32,33,34,35,36,37,38,39] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,23,24,25,26,27,28,29,31,32,33,34,35,36,37,38,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ae8e636cee3c : ¬ Clean ([1,2,40] : List Int) ∧ jumps ([1,2,40] : List Int) = true ∧ ∃ l a b r, ([1,2,40] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_79c9a1f357e6 : ¬ Clean ([1,41,42,43,44,45,46,47,48,49] : List Int) ∧ jumps ([1,41,42,43,44,45,46,47,48,49] : List Int) = true ∧ ∃ l a b r, ([1,41,42,43,44,45,46,47,48,49] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c7e250b483d9 : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_423de9b6081b : ¬ Clean ([1,2,3,4,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,39,40,41,42,43,45,47,48,49,50,51,52,53,54,55,56,57,58] : List Int) ∧ jumps ([1,2,3,4,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,39,40,41,42,43,45,47,48,49,50,51,52,53,54,55,56,57,58] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,39,40,41,42,43,45,47,48,49,50,51,52,53,54,55,56,57,58] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2254d05aecf3 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4f357b38b02f : ¬ Clean ([1,2,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48] : List Int) ∧ jumps ([1,2,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48] : List Int) = true ∧ ∃ l a b r, ([1,2,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_01b5fe416f89 : ¬ Clean ([3,7,8] : List Int) ∧ jumps ([3,7,8] : List Int) = true ∧ ∃ l a b r, ([3,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a7b821a75802 : ¬ Clean ([1,2,3,5,6,7,9,10,11,12,13,15,16,17,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47] : List Int) ∧ jumps ([1,2,3,5,6,7,9,10,11,12,13,15,16,17,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,9,10,11,12,13,15,16,17,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4ffb61f0faa6 : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_09222b1661dd : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,17] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dd1fbaf44ded : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6a7521606a17 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,23,25,26,27,28,29,30,31,32,33,35,37,38,39,40,41,42] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,23,25,26,27,28,29,30,31,32,33,35,37,38,39,40,41,42] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,23,25,26,27,28,29,30,31,32,33,35,37,38,39,40,41,42] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_71cf952a824a : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_80831153211a : ¬ Clean ([1,2,3,4,5,7,9,10,11,12] : List Int) ∧ jumps ([1,2,3,4,5,7,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a942e6ab96fd : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,17,18,19,20,21,22,23,24,25,28] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,17,18,19,20,21,22,23,24,25,28] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,17,18,19,20,21,22,23,24,25,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6cd1fad74bd7 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b4c5086d5f4e : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_44f9656c6c92 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,28,29,30,31,32] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,28,29,30,31,32] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,28,29,30,31,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_56f4e7ce19c0 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,17,18,19] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1ef23eeea4ca : ¬ Clean ([1,2,3,4,5,19] : List Int) ∧ jumps ([1,2,3,4,5,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_77980a44fa60 : ¬ Clean ([1,2,3,20,21] : List Int) ∧ jumps ([1,2,3,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f9964721e493 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f472efd019a6 : ¬ Clean ([1,2,3,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45] : List Int) ∧ jumps ([1,2,3,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45] : List Int) = true ∧ ∃ l a b r, ([1,2,3,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b60d3f2266b2 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19,20,21,22,23,24,25,26,28,29,30,31,32,33,34,35,36,37,39,40] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19,20,21,22,23,24,25,26,28,29,30,31,32,33,34,35,36,37,39,40] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19,20,21,22,23,24,25,26,28,29,30,31,32,33,34,35,36,37,39,40] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fa279244ab08 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,46,47,48,49] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,46,47,48,49] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,46,47,48,49] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3c7205341c3e : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,54,55,56,57,58] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,54,55,56,57,58] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,54,55,56,57,58] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f9888ae540da : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,51,52,53] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,51,52,53] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,51,52,53] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_3872493863df : ¬ Clean ([1,2,2,3,4,7] : List Int) ∧ doubled ([1,2,2,3,4,7] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,7] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_b20e14ea6398 : ¬ Clean ([1,2,3,4,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) ∧ jumps ([1,2,3,4,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f000ea3b5075 : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,14,15] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fa0c26cf097b : ¬ Clean ([2,5,8,9] : List Int) ∧ jumps ([2,5,8,9] : List Int) = true ∧ ∃ l a b r, ([2,5,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ed22dbdfd76e : ¬ Clean ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d123ea44ad58 : ¬ Clean ([1,2,4,5,6,7,8,10,11,12,13,14,15,16,17] : List Int) ∧ jumps ([1,2,4,5,6,7,8,10,11,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,10,11,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dd280310527f : ¬ Clean ([1,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7387e3e871f4 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_ab90ee81892e : ¬ Clean ([1,2,3,4,5,6,7,8,8,9,9] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,8,9,9] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,8,9,9] : List Int) = l ++ (8 : Int) :: (8 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_c68967065514 : ¬ Clean ([1,2,3,4,6,7,9,10] : List Int) ∧ jumps ([1,2,3,4,6,7,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6ef8047c4ffa : ¬ Clean ([1,2,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) ∧ jumps ([1,2,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) = true ∧ ∃ l a b r, ([1,2,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a3a34198610a : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2ce3ee8b3b8f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,71,72,73,74,75] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,71,72,73,74,75] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,71,72,73,74,75] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_42cb10d256cd : ¬ Clean ([1,2,76,77] : List Int) ∧ jumps ([1,2,76,77] : List Int) = true ∧ ∃ l a b r, ([1,2,76,77] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9fa0fec0ce0c : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_932236ca1f9c : ¬ Clean ([1,2,3,4,15] : List Int) ∧ jumps ([1,2,3,4,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b3dd6f92cb0a : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c592dd4d39ce : ¬ Clean ([1,2,3,13,14,15,16,17,18] : List Int) ∧ jumps ([1,2,3,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ec6de35cc3fe : ¬ Clean ([1,2,3,19,20,21,22,23] : List Int) ∧ jumps ([1,2,3,19,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,19,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_72b7900c0275 : ¬ Clean ([1,2,3,4,5,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63] : List Int) ∧ jumps ([1,2,3,4,5,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_db7963f321a6 : ¬ Clean ([1,2,5,7,8,9,10,12,13,14,15,16,17,18,19] : List Int) ∧ jumps ([1,2,5,7,8,9,10,12,13,14,15,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,2,5,7,8,9,10,12,13,14,15,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_4dda6dbf8b4e : ¬ Clean ([2,2,2,2,3,4,5,6,7,8,9] : List Int) ∧ doubled ([2,2,2,2,3,4,5,6,7,8,9] : List Int) = true ∧ ∃ l r, ([2,2,2,2,3,4,5,6,7,8,9] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_5264a225cd91 : ¬ Clean ([1,2,3,4,5,6,17,18,19,20] : List Int) ∧ jumps ([1,2,3,4,5,6,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7928d8d0ab1d : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,34,35,36,37,38,39] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,34,35,36,37,38,39] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,34,35,36,37,38,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_221431c70af2 : ¬ Clean ([1,2,3,4,5,6,7,8,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) = l ++ (8 : Int) :: (8 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_17debecffd32 : ¬ Clean ([1,2,3,4,5,6,16,17,18,19,20,21,22,23,24] : List Int) ∧ jumps ([1,2,3,4,5,6,16,17,18,19,20,21,22,23,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,16,17,18,19,20,21,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_df91ed8a0d5a : ¬ Clean ([1,2,3,4,25,26] : List Int) ∧ jumps ([1,2,3,4,25,26] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_96b0adfafb01 : ¬ Clean ([1,2,34,35] : List Int) ∧ jumps ([1,2,34,35] : List Int) = true ∧ ∃ l a b r, ([1,2,34,35] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a0cf3a8f9d6a : ¬ Clean ([1,2,3,5,6,7,8,9,10,11] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d39718bd5c81 : ¬ Clean ([1,2,3,5,6,7,8,9,11,12,13,14] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_e9f3bc262b40 : ¬ Clean ([4,5,5,6] : List Int) ∧ doubled ([4,5,5,6] : List Int) = true ∧ ∃ l r, ([4,5,5,6] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_0e15dbd9fdac : ¬ Clean ([1,2,3,5,6,7,8,9,11,12,14] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,11,12,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,11,12,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e47cccfe7a78 : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,26,27,28,29,30,31,32,33,34,35,36,37] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,26,27,28,29,30,31,32,33,34,35,36,37] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,26,27,28,29,30,31,32,33,34,35,36,37] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9d896d70bb70 : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c0df93688591 : ¬ Clean ([2,3,4,5,7] : List Int) ∧ jumps ([2,3,4,5,7] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_d7262f90db49 : ¬ Clean ([2,2,3,4,8] : List Int) ∧ doubled ([2,2,3,4,8] : List Int) = true ∧ ∃ l r, ([2,2,3,4,8] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_d4c02cd5e703 : ¬ Clean ([18,21] : List Int) ∧ jumps ([18,21] : List Int) = true ∧ ∃ l a b r, ([18,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_07e7018868d0 : ¬ Clean ([2,3,5,7] : List Int) ∧ jumps ([2,3,5,7] : List Int) = true ∧ ∃ l a b r, ([2,3,5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_17ee327c36e2 : ¬ Clean ([1,2,3,4,5,6,7,8,12,13,15,17,18] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,12,13,15,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,12,13,15,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5b6da9d3b80c : ¬ Clean ([1,6,7,8,9,10] : List Int) ∧ jumps ([1,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_14008342da70 : ¬ Clean ([1,4,6,7,8,9] : List Int) ∧ jumps ([1,4,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,4,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e2a9b787a27e : ¬ Clean ([1,2,3,4,7,10,11,12,13,14,15,16,17] : List Int) ∧ jumps ([1,2,3,4,7,10,11,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,7,10,11,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_19f9caaab053 : ¬ Clean ([1,3,4,6,7,8,9,10] : List Int) ∧ jumps ([1,3,4,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,3,4,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_ed70bd417bb5 : ¬ Clean ([1,2,3,4,4,6,7,9,10,11] : List Int) ∧ doubled ([1,2,3,4,4,6,7,9,10,11] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,6,7,9,10,11] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_f5b2943df494 : ¬ Clean ([1,2,3,4,5,6,11,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) ∧ jumps ([1,2,3,4,5,6,11,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,11,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c9c12dd6ef44 : ¬ Clean ([1,2,3,5,7,8] : List Int) ∧ jumps ([1,2,3,5,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e828c1df4710 : ¬ Clean ([1,2,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58] : List Int) ∧ jumps ([1,2,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58] : List Int) = true ∧ ∃ l a b r, ([1,2,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0d0fffb4048f : ¬ Clean ([1,2,3,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78] : List Int) ∧ jumps ([1,2,3,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78] : List Int) = true ∧ ∃ l a b r, ([1,2,3,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_8174c5b86bd6 : ¬ Clean ([1,2,4,5,5,6] : List Int) ∧ doubled ([1,2,4,5,5,6] : List Int) = true ∧ ∃ l r, ([1,2,4,5,5,6] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_7e62ff5b441f : ¬ Clean ([1,2,70,71,72,73,74,75,76,77,78,79,80] : List Int) ∧ jumps ([1,2,70,71,72,73,74,75,76,77,78,79,80] : List Int) = true ∧ ∃ l a b r, ([1,2,70,71,72,73,74,75,76,77,78,79,80] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a7d5c98cdc84 : ¬ Clean ([29,51] : List Int) ∧ jumps ([29,51] : List Int) = true ∧ ∃ l a b r, ([29,51] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_55326cf2035f : ¬ Clean ([3,6,9,11,12,13,14] : List Int) ∧ jumps ([3,6,9,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([3,6,9,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_1a596626411d : ¬ Clean ([1,2,3,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53] : List Int) ∧ doubled ([1,2,3,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_7af56ab3af20 : ¬ Clean ([1,2,8,10,13,15,18,20] : List Int) ∧ jumps ([1,2,8,10,13,15,18,20] : List Int) = true ∧ ∃ l a b r, ([1,2,8,10,13,15,18,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_a1208f0bc529 : ¬ Clean ([1,2,2,3,4,5,6,7] : List Int) ∧ doubled ([1,2,2,3,4,5,6,7] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6,7] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_ebd17b8287f4 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e91e82b9b2ef : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7e62f69023e9 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,21] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_11c9303d8415 : ¬ Clean ([1,2,4,6,7] : List Int) ∧ jumps ([1,2,4,6,7] : List Int) = true ∧ ∃ l a b r, ([1,2,4,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_57b2197cdcc1 : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,24,25,27,28,29,30,32,33,34,35,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,24,25,27,28,29,30,32,33,34,35,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,24,25,27,28,29,30,32,33,34,35,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_62c1d3f92602 : ¬ Clean ([1,2,2,3,4,5,6,7,8] : List Int) ∧ doubled ([1,2,2,3,4,5,6,7,8] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6,7,8] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_88f4c3b1e780 : ¬ Clean ([1,2,13,14,15,16,17,18,19,20,21] : List Int) ∧ jumps ([1,2,13,14,15,16,17,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,13,14,15,16,17,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a342449c2103 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7397c821e6d4 : ¬ Clean ([1,2,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79] : List Int) ∧ jumps ([1,2,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79] : List Int) = true ∧ ∃ l a b r, ([1,2,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_00d5e5447a3a : ¬ Clean ([1,2,3,80,81,82,83,84] : List Int) ∧ jumps ([1,2,3,80,81,82,83,84] : List Int) = true ∧ ∃ l a b r, ([1,2,3,80,81,82,83,84] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_07dc29e03126 : ¬ Clean ([1,2,3,85] : List Int) ∧ jumps ([1,2,3,85] : List Int) = true ∧ ∃ l a b r, ([1,2,3,85] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_229414ad5689 : ¬ Clean ([1,2,3,4,86,87,88,89,90,91,92,93,94] : List Int) ∧ jumps ([1,2,3,4,86,87,88,89,90,91,92,93,94] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,86,87,88,89,90,91,92,93,94] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_beee9a644424 : ¬ Clean ([1,2,3,95,96] : List Int) ∧ jumps ([1,2,3,95,96] : List Int) = true ∧ ∃ l a b r, ([1,2,3,95,96] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_63b149024303 : ¬ Clean ([1,2,97,98,99,100,101,102,103,104,105,106,107,108,109] : List Int) ∧ jumps ([1,2,97,98,99,100,101,102,103,104,105,106,107,108,109] : List Int) = true ∧ ∃ l a b r, ([1,2,97,98,99,100,101,102,103,104,105,106,107,108,109] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6317e256ddaf : ¬ Clean ([1,2,3,4,110,111] : List Int) ∧ jumps ([1,2,3,4,110,111] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,110,111] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a22c3692c342 : ¬ Clean ([1,2,112] : List Int) ∧ jumps ([1,2,112] : List Int) = true ∧ ∃ l a b r, ([1,2,112] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_deada9cd3fff : ¬ Clean ([1,2,3,4,5,6,7,8,113,114,115] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,113,114,115] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,113,114,115] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b043e5f5558e : ¬ Clean ([1,2,116] : List Int) ∧ jumps ([1,2,116] : List Int) = true ∧ ∃ l a b r, ([1,2,116] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1d8ff4fb4ef4 : ¬ Clean ([1,2,3,4,117,118,119] : List Int) ∧ jumps ([1,2,3,4,117,118,119] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,117,118,119] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_849914c3e22f : ¬ Clean ([1,2,120,121] : List Int) ∧ jumps ([1,2,120,121] : List Int) = true ∧ ∃ l a b r, ([1,2,120,121] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_68da83581866 : ¬ Clean ([1,2,3,122,123,124,125,126] : List Int) ∧ jumps ([1,2,3,122,123,124,125,126] : List Int) = true ∧ ∃ l a b r, ([1,2,3,122,123,124,125,126] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f8ef3fa140b5 : ¬ Clean ([1,2,3,4,127,128] : List Int) ∧ jumps ([1,2,3,4,127,128] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,127,128] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ff750ac2eeea : ¬ Clean ([1,2,129,130,131] : List Int) ∧ jumps ([1,2,129,130,131] : List Int) = true ∧ ∃ l a b r, ([1,2,129,130,131] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d72ec4a8029c : ¬ Clean ([1,2,132,133,134,135,136,137,138,139,140,141] : List Int) ∧ jumps ([1,2,132,133,134,135,136,137,138,139,140,141] : List Int) = true ∧ ∃ l a b r, ([1,2,132,133,134,135,136,137,138,139,140,141] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_eeca960b6578 : ¬ Clean ([1,2,142,143,144,145,146,147,148,149,150,151,152] : List Int) ∧ jumps ([1,2,142,143,144,145,146,147,148,149,150,151,152] : List Int) = true ∧ ∃ l a b r, ([1,2,142,143,144,145,146,147,148,149,150,151,152] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ed9e3723f7d9 : ¬ Clean ([1,2,153,154] : List Int) ∧ jumps ([1,2,153,154] : List Int) = true ∧ ∃ l a b r, ([1,2,153,154] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7b132c55ea06 : ¬ Clean ([1,2,155,156,157,158,159,160,161,162,163] : List Int) ∧ jumps ([1,2,155,156,157,158,159,160,161,162,163] : List Int) = true ∧ ∃ l a b r, ([1,2,155,156,157,158,159,160,161,162,163] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0109b042e62a : ¬ Clean ([1,2,164,165] : List Int) ∧ jumps ([1,2,164,165] : List Int) = true ∧ ∃ l a b r, ([1,2,164,165] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_15d55d80b144 : ¬ Clean ([1,2,3,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214] : List Int) ∧ jumps ([1,2,3,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214] : List Int) = true ∧ ∃ l a b r, ([1,2,3,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a90c04b6cf89 : ¬ Clean ([1,2,3,4,5,215,216,217,218,219] : List Int) ∧ jumps ([1,2,3,4,5,215,216,217,218,219] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,215,216,217,218,219] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8b81fa4286bf : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,220,221,222,223,224,225,226,227,228,229,230,231,232,233,234,235,236,237,238,239,240] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,220,221,222,223,224,225,226,227,228,229,230,231,232,233,234,235,236,237,238,239,240] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,220,221,222,223,224,225,226,227,228,229,230,231,232,233,234,235,236,237,238,239,240] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_406c687ac069 : ¬ Clean ([1,2,3,4,5,6,7,8,241,242,243,244,245,246,247,248,249,250,251,252,253,254,255,256,257,258,259,260,261,262,263] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,241,242,243,244,245,246,247,248,249,250,251,252,253,254,255,256,257,258,259,260,261,262,263] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,241,242,243,244,245,246,247,248,249,250,251,252,253,254,255,256,257,258,259,260,261,262,263] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e7b5b7c77bfb : ¬ Clean ([1,4,6,8] : List Int) ∧ jumps ([1,4,6,8] : List Int) = true ∧ ∃ l a b r, ([1,4,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_511a61903f40 : ¬ Clean ([5,7] : List Int) ∧ jumps ([5,7] : List Int) = true ∧ ∃ l a b r, ([5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6236f1890108 : ¬ Clean ([1,2,3,4,6,7,9,10,11,12,14,16,18,20,21,22,23,24,25] : List Int) ∧ jumps ([1,2,3,4,6,7,9,10,11,12,14,16,18,20,21,22,23,24,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,9,10,11,12,14,16,18,20,21,22,23,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e71cb74365a8 : ¬ Clean ([1,2,3,4,7,9,10,12,13,14,15,16,17] : List Int) ∧ jumps ([1,2,3,4,7,9,10,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,7,9,10,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2c23a9aff905 : ¬ Clean ([1,2,3,4,187] : List Int) ∧ jumps ([1,2,3,4,187] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,187] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c5431deacf10 : ¬ Clean ([1,2,188,189] : List Int) ∧ jumps ([1,2,188,189] : List Int) = true ∧ ∃ l a b r, ([1,2,188,189] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_a8702a1ec819 : ¬ Clean ([1,2,2,3,4,4] : List Int) ∧ doubled ([1,2,2,3,4,4] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,4] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_a3347e14b5cc : ¬ Clean ([1,2,9,10,11] : List Int) ∧ jumps ([1,2,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0aeff286f091 : ¬ Clean ([6,9] : List Int) ∧ jumps ([6,9] : List Int) = true ∧ ∃ l a b r, ([6,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_879d66f0c794 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1f9c9d471579 : ¬ Clean ([1,2,3,5,6,7,8,9,10,12,13] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_81a8164e319f : ¬ Clean ([1,2,3,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) ∧ jumps ([1,2,3,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_eaffe5521914 : ¬ Clean ([1,4,6,8,9,10,11] : List Int) ∧ jumps ([1,4,6,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,4,6,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_95194143becc : ¬ Clean ([4,9] : List Int) ∧ jumps ([4,9] : List Int) = true ∧ ∃ l a b r, ([4,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_74ff42ad1f15 : ¬ Clean ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4f99e1e83196 : ¬ Clean ([1,2,3,4,5,6,7,8,11,12,13,15,16] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,11,12,13,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,11,12,13,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_6ac474fa3ec9 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,33,35,36,37,38] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,33,35,36,37,38] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,33,35,36,37,38] : List Int) = l ++ (33 : Int) :: (33 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_f62ae774ccc2 : ¬ Clean ([1,2,3,4,5,7,8,11,13,14,15,16,17,18,19,20,21,22,23] : List Int) ∧ jumps ([1,2,3,4,5,7,8,11,13,14,15,16,17,18,19,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,11,13,14,15,16,17,18,19,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9f951202f2b6 : ¬ Clean ([1,2,4,5,7,8,9,10,11,12,13] : List Int) ∧ jumps ([1,2,4,5,7,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,7,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_219959c21ce2 : ¬ Clean ([1,2,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41] : List Int) ∧ jumps ([1,2,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41] : List Int) = true ∧ ∃ l a b r, ([1,2,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2d524e4bd669 : ¬ Clean ([1,2,3,4,5,6,7,8,42,43,44,45,46,47,48] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,42,43,44,45,46,47,48] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,42,43,44,45,46,47,48] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c412cb3b7fd2 : ¬ Clean ([1,2,49] : List Int) ∧ jumps ([1,2,49] : List Int) = true ∧ ∃ l a b r, ([1,2,49] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fff95f092795 : ¬ Clean ([1,2,50,51,52,53,54,55,56] : List Int) ∧ jumps ([1,2,50,51,52,53,54,55,56] : List Int) = true ∧ ∃ l a b r, ([1,2,50,51,52,53,54,55,56] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ab24325bb946 : ¬ Clean ([1,2,3,4,5,6,7,9,10,11,12] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_6423497bb4d9 : ¬ Clean ([1,2,2,3,4,5,6,7,8,9,10,11,12,13,14] : List Int) ∧ doubled ([1,2,2,3,4,5,6,7,8,9,10,11,12,13,14] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6,7,8,9,10,11,12,13,14] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_164763549558 : ¬ Clean ([1,2,3,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41] : List Int) ∧ jumps ([1,2,3,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41] : List Int) = true ∧ ∃ l a b r, ([1,2,3,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_df5f9a56edab : ¬ Clean ([1,2,3,4,6,7,9,11,12,13] : List Int) ∧ jumps ([1,2,3,4,6,7,9,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,9,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_87e28159c895 : ¬ Clean ([1,3,8,9] : List Int) ∧ jumps ([1,3,8,9] : List Int) = true ∧ ∃ l a b r, ([1,3,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4de6072cd072 : ¬ Clean ([1,4,5,6,7,8,9,10] : List Int) ∧ jumps ([1,4,5,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c3c1e11f5de0 : ¬ Clean ([1,5,11] : List Int) ∧ jumps ([1,5,11] : List Int) = true ∧ ∃ l a b r, ([1,5,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fceb560033e9 : ¬ Clean ([1,3,5,11] : List Int) ∧ jumps ([1,3,5,11] : List Int) = true ∧ ∃ l a b r, ([1,3,5,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5b0dcdfdd31d : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d45530270d8e : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29,30,31,32] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29,30,31,32] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,29,30,31,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b3773d40f1a9 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,22,23,24,25,26,27,28,29,30,31,32,66] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,22,23,24,25,26,27,28,29,30,31,32,66] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,22,23,24,25,26,27,28,29,30,31,32,66] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5b9ff56bb0f7 : ¬ Clean ([1,2,3,4,6,8,9,10,12,13,15,17,18,20,21,22,23,24,25,26,27,28,29,30] : List Int) ∧ jumps ([1,2,3,4,6,8,9,10,12,13,15,17,18,20,21,22,23,24,25,26,27,28,29,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,8,9,10,12,13,15,17,18,20,21,22,23,24,25,26,27,28,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_31b84eb95988 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_1ef3bc568e0a : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,10,11] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,10,11] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,10,11] : List Int) = l ++ (10 : Int) :: (10 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_36b0e8cdbded : ¬ Clean ([1,2,3,4,7,8,9,10,11] : List Int) ∧ jumps ([1,2,3,4,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8cc42621c6ee : ¬ Clean ([1,3,4,5,6,8,9,10] : List Int) ∧ jumps ([1,3,4,5,6,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cfc826429756 : ¬ Clean ([1,2,4,5,6,7,8,10] : List Int) ∧ jumps ([1,2,4,5,6,7,8,10] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_50f794b2c5f4 : ¬ Clean ([11,13,32,33] : List Int) ∧ jumps ([11,13,32,33] : List Int) = true ∧ ∃ l a b r, ([11,13,32,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_2d76c9f30891 : ¬ Clean ([1,2,2,4,5] : List Int) ∧ doubled ([1,2,2,4,5] : List Int) = true ∧ ∃ l r, ([1,2,2,4,5] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_317a64f2a1f8 : ¬ Clean ([1,2,3,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39] : List Int) ∧ jumps ([1,2,3,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39] : List Int) = true ∧ ∃ l a b r, ([1,2,3,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e60278c7a7cd : ¬ Clean ([1,2,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58] : List Int) ∧ jumps ([1,2,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58] : List Int) = true ∧ ∃ l a b r, ([1,2,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d0630f599b16 : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,13,14] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_433205d6bcc8 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ee7a101ae66f : ¬ Clean ([1,3,4,6,8,9,10,11,12] : List Int) ∧ jumps ([1,3,4,6,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,3,4,6,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_83fbf542c3b8 : ¬ Clean ([1,2,12] : List Int) ∧ jumps ([1,2,12] : List Int) = true ∧ ∃ l a b r, ([1,2,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_10a20e13d58e : ¬ Clean ([1,2,3,4,5,13,14,15,16,17,18,19,20,21,22] : List Int) ∧ jumps ([1,2,3,4,5,13,14,15,16,17,18,19,20,21,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,13,14,15,16,17,18,19,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_58fad77f8ecd : ¬ Clean ([1,2,3,4,5,37,38,39,40,41,42,43,44,45,46,47] : List Int) ∧ jumps ([1,2,3,4,5,37,38,39,40,41,42,43,44,45,46,47] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,37,38,39,40,41,42,43,44,45,46,47] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b8fd92b4d6d1 : ¬ Clean ([13,36,43] : List Int) ∧ jumps ([13,36,43] : List Int) = true ∧ ∃ l a b r, ([13,36,43] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_151ffefd80de : ¬ Clean ([1,2,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) ∧ jumps ([1,2,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) = true ∧ ∃ l a b r, ([1,2,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7a4e43d779a1 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,124,125,126,127,128,129] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,124,125,126,127,128,129] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,124,125,126,127,128,129] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2c732ab49072 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,22,23,24,25,26] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,22,23,24,25,26] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,22,23,24,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_66987a5c1117 : ¬ Clean ([1,2,3,5,8,9,11,12] : List Int) ∧ jumps ([1,2,3,5,8,9,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,8,9,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1b4c9adbfe7c : ¬ Clean ([1,5,7,8,9] : List Int) ∧ jumps ([1,5,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,5,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3b230b5b5331 : ¬ Clean ([1,4,6,7,9,10,12,13,14,15,18,19,20,21,22,23,24,25,26,28,29,30,31,32,33,34,36,38,40,41,42,43,45] : List Int) ∧ jumps ([1,4,6,7,9,10,12,13,14,15,18,19,20,21,22,23,24,25,26,28,29,30,31,32,33,34,36,38,40,41,42,43,45] : List Int) = true ∧ ∃ l a b r, ([1,4,6,7,9,10,12,13,14,15,18,19,20,21,22,23,24,25,26,28,29,30,31,32,33,34,36,38,40,41,42,43,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2daea785691c : ¬ Clean ([1,33] : List Int) ∧ jumps ([1,33] : List Int) = true ∧ ∃ l a b r, ([1,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_8c0496867b35 : ¬ Clean ([1,5,5] : List Int) ∧ doubled ([1,5,5] : List Int) = true ∧ ∃ l r, ([1,5,5] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_4f6a8b7210bb : ¬ Clean ([1,4,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,220,221] : List Int) ∧ jumps ([1,4,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,220,221] : List Int) = true ∧ ∃ l a b r, ([1,4,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,220,221] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_ffc3d5381713 : ¬ Clean ([1,2,3,3,3] : List Int) ∧ doubled ([1,2,3,3,3] : List Int) = true ∧ ∃ l r, ([1,2,3,3,3] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_fc0efa5d3ac9 : ¬ Clean ([1,3,3,3,5,7] : List Int) ∧ doubled ([1,3,3,3,5,7] : List Int) = true ∧ ∃ l r, ([1,3,3,3,5,7] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_e36578ecc227 : ¬ Clean ([1,5,7,9] : List Int) ∧ jumps ([1,5,7,9] : List Int) = true ∧ ∃ l a b r, ([1,5,7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7c819b16b9e2 : ¬ Clean ([1,2,3,5,6,7,8,9] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bf4eafed07cf : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,57,58] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,57,58] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,57,58] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ba56937d0b0d : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_82cdd667bfa3 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_efdd1f6a7576 : ¬ Clean ([1,3,4,5,6,7,8,9,11] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,11] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6f8f99810121 : ¬ Clean ([1,2,12,14,15,16,17,18,19,20,21,22] : List Int) ∧ jumps ([1,2,12,14,15,16,17,18,19,20,21,22] : List Int) = true ∧ ∃ l a b r, ([1,2,12,14,15,16,17,18,19,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_55fb2874f1a2 : ¬ Clean ([2,2,3,4,5,6,7] : List Int) ∧ doubled ([2,2,3,4,5,6,7] : List Int) = true ∧ ∃ l r, ([2,2,3,4,5,6,7] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_a67cec00b624 : ¬ Clean ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8fcab528948f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_713e0f7909e9 : ¬ Clean ([1,73,74,75,76] : List Int) ∧ jumps ([1,73,74,75,76] : List Int) = true ∧ ∃ l a b r, ([1,73,74,75,76] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_60e18c810d1c : ¬ Clean ([1,3,4,8,9] : List Int) ∧ jumps ([1,3,4,8,9] : List Int) = true ∧ ∃ l a b r, ([1,3,4,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0f03866e042b : ¬ Clean ([1,3,6,7,9,10,11,12,15] : List Int) ∧ jumps ([1,3,6,7,9,10,11,12,15] : List Int) = true ∧ ∃ l a b r, ([1,3,6,7,9,10,11,12,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_ebfbec04178c : ¬ Clean ([1,3,4,4] : List Int) ∧ doubled ([1,3,4,4] : List Int) = true ∧ ∃ l r, ([1,3,4,4] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_7af0140cc7d9 : ¬ Clean ([2,2,3,4,5,6,7,8] : List Int) ∧ doubled ([2,2,3,4,5,6,7,8] : List Int) = true ∧ ∃ l r, ([2,2,3,4,5,6,7,8] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_cb1a1ad2778f : ¬ Clean ([6,7,8,10,11] : List Int) ∧ jumps ([6,7,8,10,11] : List Int) = true ∧ ∃ l a b r, ([6,7,8,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cfec6000fdad : ¬ Clean ([1,2,167,168,169,170] : List Int) ∧ jumps ([1,2,167,168,169,170] : List Int) = true ∧ ∃ l a b r, ([1,2,167,168,169,170] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b90da2093784 : ¬ Clean ([1,2,3,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189] : List Int) ∧ jumps ([1,2,3,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189] : List Int) = true ∧ ∃ l a b r, ([1,2,3,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1ce5f740f324 : ¬ Clean ([1,2,3,4,5,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,220,221,222,223,224,225,226,227,228,229,230,231,232,233,234,235,236,237,238,239,240,241,242,243,244,245,246,247,248,249,250,251,252,253,254,255,256,257,258,259,260,261,262,263,264,265,266,267,268,269,270,271,272,273,274,275,276,277,278,279,280,281,282,283,284,285,286,287,288,289,290,291,292,293,294,295,296,297,298,299,300,301,302,303,304,305,306,307,308,309,310,311,312,313,314,315,316,317,318,319,320,321,322,323,324,325,326,327,328,329,330,331] : List Int) ∧ jumps ([1,2,3,4,5,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,220,221,222,223,224,225,226,227,228,229,230,231,232,233,234,235,236,237,238,239,240,241,242,243,244,245,246,247,248,249,250,251,252,253,254,255,256,257,258,259,260,261,262,263,264,265,266,267,268,269,270,271,272,273,274,275,276,277,278,279,280,281,282,283,284,285,286,287,288,289,290,291,292,293,294,295,296,297,298,299,300,301,302,303,304,305,306,307,308,309,310,311,312,313,314,315,316,317,318,319,320,321,322,323,324,325,326,327,328,329,330,331] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,220,221,222,223,224,225,226,227,228,229,230,231,232,233,234,235,236,237,238,239,240,241,242,243,244,245,246,247,248,249,250,251,252,253,254,255,256,257,258,259,260,261,262,263,264,265,266,267,268,269,270,271,272,273,274,275,276,277,278,279,280,281,282,283,284,285,286,287,288,289,290,291,292,293,294,295,296,297,298,299,300,301,302,303,304,305,306,307,308,309,310,311,312,313,314,315,316,317,318,319,320,321,322,323,324,325,326,327,328,329,330,331] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_803c04318f59 : ¬ Clean ([3,4,4,5] : List Int) ∧ doubled ([3,4,4,5] : List Int) = true ∧ ∃ l r, ([3,4,4,5] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_4decf4b0ff49 : ¬ Clean ([13,15] : List Int) ∧ jumps ([13,15] : List Int) = true ∧ ∃ l a b r, ([13,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_55d88bff08ae : ¬ Clean ([3,13] : List Int) ∧ jumps ([3,13] : List Int) = true ∧ ∃ l a b r, ([3,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fd7ef731dae6 : ¬ Clean ([1,2,3,4,5,6,7,38,39,40,41,42,43] : List Int) ∧ jumps ([1,2,3,4,5,6,7,38,39,40,41,42,43] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,38,39,40,41,42,43] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_93e4c9755dc9 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,44,45,46,47] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,44,45,46,47] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,44,45,46,47] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_27a42da797d9 : ¬ Clean ([1,2,3,4,5,6,7,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115] : List Int) ∧ jumps ([1,2,3,4,5,6,7,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ab9087c583f1 : ¬ Clean ([1,2,3,4,5,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) ∧ jumps ([1,2,3,4,5,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2c699abd2127 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,24] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4bac3abb73de : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_eb1f2a09c992 : ¬ Clean ([2,3,8,9,10] : List Int) ∧ jumps ([2,3,8,9,10] : List Int) = true ∧ ∃ l a b r, ([2,3,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_135213f57da0 : ¬ Clean ([1,2,7,10] : List Int) ∧ jumps ([1,2,7,10] : List Int) = true ∧ ∃ l a b r, ([1,2,7,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_bf7610005503 : ¬ Clean ([1,2,3,4,5,6,7,7,8,9] : List Int) ∧ doubled ([1,2,3,4,5,6,7,7,8,9] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,7,8,9] : List Int) = l ++ (7 : Int) :: (7 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_681de86b9208 : ¬ Clean ([1,2,3,4,5,6,7,7,8] : List Int) ∧ doubled ([1,2,3,4,5,6,7,7,8] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,7,8] : List Int) = l ++ (7 : Int) :: (7 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_bb4c28555376 : ¬ Clean ([1,2,8,10,11,12] : List Int) ∧ jumps ([1,2,8,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,8,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e63b0b2071a0 : ¬ Clean ([1,2,3,4,5,6,22] : List Int) ∧ jumps ([1,2,3,4,5,6,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_bbf64f4a63d3 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,11] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,11] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,11] : List Int) = l ++ (11 : Int) :: (11 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_8bdda31fc920 : ¬ Clean ([1,2,3,4,5,6,7,8,9,68] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,68] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,68] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_918ca0f31143 : ¬ Clean ([1,2,3,4,69] : List Int) ∧ jumps ([1,2,3,4,69] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,69] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_601e8345ef78 : ¬ Clean ([1,2,3,4,70] : List Int) ∧ jumps ([1,2,3,4,70] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,70] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d280e78d4014 : ¬ Clean ([1,2,3,4,71] : List Int) ∧ jumps ([1,2,3,4,71] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,71] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3577bcd34a15 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,48,49] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,48,49] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,48,49] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dc12f675a942 : ¬ Clean ([1,2,3,9,11] : List Int) ∧ jumps ([1,2,3,9,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_14f106aa6d3a : ¬ Clean ([1,2,3,3,4,5,6,7,8] : List Int) ∧ doubled ([1,2,3,3,4,5,6,7,8] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,5,6,7,8] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_e22001f1011f : ¬ Clean ([1,2,3,4,5,6,14] : List Int) ∧ jumps ([1,2,3,4,5,6,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2fa14a4b726c : ¬ Clean ([1,2,3,4,5,6,7,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69] : List Int) ∧ jumps ([1,2,3,4,5,6,7,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_24930cb9eca7 : ¬ Clean ([1,2,4,5,6,7,8,9,10,11,12,13,16,18,19,22,23,24,25,26,28] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,11,12,13,16,18,19,22,23,24,25,26,28] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,11,12,13,16,18,19,22,23,24,25,26,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_0e1691b9da3f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,15,16,17] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,15,16,17] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,15,16,17] : List Int) = l ++ (15 : Int) :: (15 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_901408bad398 : ¬ Clean ([1,22,23,24,25,26,27,28] : List Int) ∧ jumps ([1,22,23,24,25,26,27,28] : List Int) = true ∧ ∃ l a b r, ([1,22,23,24,25,26,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b7e73d7544a3 : ¬ Clean ([1,2,3,4,5,6,8,9,10,13,14,15,16,18,19,21,22,25] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,13,14,15,16,18,19,21,22,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,13,14,15,16,18,19,21,22,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2d873bb861cc : ¬ Clean ([1,4,11] : List Int) ∧ jumps ([1,4,11] : List Int) = true ∧ ∃ l a b r, ([1,4,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_68bbae68ca2f : ¬ Clean ([1,4,5,8,9,10,11] : List Int) ∧ jumps ([1,4,5,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,4,5,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_800d0064e40f : ¬ Clean ([1,4,5,6,7,8,9,10,11,12,13] : List Int) ∧ jumps ([1,4,5,6,7,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6,7,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0fe05addec59 : ¬ Clean ([1,3,4,7,8,9,10,11] : List Int) ∧ jumps ([1,3,4,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,3,4,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_d65895d1694a : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41] : List Int) = l ++ (26 : Int) :: (26 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_9925b50c2140 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e29a9a54d30b : ¬ Clean ([1,2,3,4,10,11] : List Int) ∧ jumps ([1,2,3,4,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ec3ec06443c5 : ¬ Clean ([1,2,3,4,5,6,7,8,9,24] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a2b7f22cf607 : ¬ Clean ([1,2,3,4,5,25,26,27,28,29,30] : List Int) ∧ jumps ([1,2,3,4,5,25,26,27,28,29,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,25,26,27,28,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8ac6fcff69ed : ¬ Clean ([1,2,4,7,9,10,11] : List Int) ∧ jumps ([1,2,4,7,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,4,7,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_fc01915a5ea5 : ¬ Clean ([3,3,4,5] : List Int) ∧ doubled ([3,3,4,5] : List Int) = true ∧ ∃ l r, ([3,3,4,5] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_c8c6d967edea : ¬ Clean ([1,2,36,37,38,39,40,41,42,43,44,45,46] : List Int) ∧ jumps ([1,2,36,37,38,39,40,41,42,43,44,45,46] : List Int) = true ∧ ∃ l a b r, ([1,2,36,37,38,39,40,41,42,43,44,45,46] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_72f8bc928ef3 : ¬ Clean ([1,2,3,11,12,15,16,17,18] : List Int) ∧ jumps ([1,2,3,11,12,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,11,12,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fe1124b5ee0f : ¬ Clean ([2,4,6] : List Int) ∧ jumps ([2,4,6] : List Int) = true ∧ ∃ l a b r, ([2,4,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_12987e39f4c6 : ¬ Clean ([1,2,3,9,10] : List Int) ∧ jumps ([1,2,3,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5d984667218b : ¬ Clean ([1,3,4,5,7,10] : List Int) ∧ jumps ([1,3,4,5,7,10] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,7,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_23fb1c180327 : ¬ Clean ([1,2,3,3,4,6,7] : List Int) ∧ doubled ([1,2,3,3,4,6,7] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,6,7] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_4c0b1a2c3109 : ¬ Clean ([1,3,4,5,6,7,8,9,10] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ba60656c8fbe : ¬ Clean ([1,2,3,13,14] : List Int) ∧ jumps ([1,2,3,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_af86ac923cc5 : ¬ Clean ([1,2,38] : List Int) ∧ jumps ([1,2,38] : List Int) = true ∧ ∃ l a b r, ([1,2,38] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_091336f24187 : ¬ Clean ([1,8,8,9,12] : List Int) ∧ doubled ([1,8,8,9,12] : List Int) = true ∧ ∃ l r, ([1,8,8,9,12] : List Int) = l ++ (8 : Int) :: (8 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_c8193c5d74b2 : ¬ Clean ([5,6,11] : List Int) ∧ jumps ([5,6,11] : List Int) = true ∧ ∃ l a b r, ([5,6,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_25b39690a44e : ¬ Clean ([1,2,3,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) ∧ jumps ([1,2,3,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_d94fb263f2e1 : ¬ Clean ([1,2,2,4,5,6,7] : List Int) ∧ doubled ([1,2,2,4,5,6,7] : List Int) = true ∧ ∃ l r, ([1,2,2,4,5,6,7] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_6989fbff40b9 : ¬ Clean ([1,2,3,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44] : List Int) ∧ jumps ([1,2,3,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44] : List Int) = true ∧ ∃ l a b r, ([1,2,3,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cee987378e5b : ¬ Clean ([1,2,5,13] : List Int) ∧ jumps ([1,2,5,13] : List Int) = true ∧ ∃ l a b r, ([1,2,5,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e0911fa8af25 : ¬ Clean ([1,2,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31] : List Int) ∧ jumps ([1,2,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31] : List Int) = true ∧ ∃ l a b r, ([1,2,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_252c4db26b0e : ¬ Clean ([6,6,6] : List Int) ∧ doubled ([6,6,6] : List Int) = true ∧ ∃ l r, ([6,6,6] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_ed93efcb8f5a : ¬ Clean ([1,2,3,4,19] : List Int) ∧ jumps ([1,2,3,4,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5b31d3b6bde4 : ¬ Clean ([3,4,6] : List Int) ∧ jumps ([3,4,6] : List Int) = true ∧ ∃ l a b r, ([3,4,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dcb569db9fe8 : ¬ Clean ([1,3,5,6,7,9,11,12] : List Int) ∧ jumps ([1,3,5,6,7,9,11,12] : List Int) = true ∧ ∃ l a b r, ([1,3,5,6,7,9,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b64605d93296 : ¬ Clean ([1,4,5,6,7,8,9] : List Int) ∧ jumps ([1,4,5,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f5550bd77467 : ¬ Clean ([1,2,8,9] : List Int) ∧ jumps ([1,2,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_40d292e193ed : ¬ Clean ([1,2,3,4,5,6,7,7,8,9,10,11,12,13,14,14,15,16] : List Int) ∧ doubled ([1,2,3,4,5,6,7,7,8,9,10,11,12,13,14,14,15,16] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,7,8,9,10,11,12,13,14,14,15,16] : List Int) = l ++ (7 : Int) :: (7 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_b0f777b7a8a1 : ¬ Clean ([1,2,3,4,6,7,9,11,13,13,13,13,14,15,16] : List Int) ∧ doubled ([1,2,3,4,6,7,9,11,13,13,13,13,14,15,16] : List Int) = true ∧ ∃ l r, ([1,2,3,4,6,7,9,11,13,13,13,13,14,15,16] : List Int) = l ++ (13 : Int) :: (13 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_5a6feef91dc3 : ¬ Clean ([1,2,3,6,8,9] : List Int) ∧ jumps ([1,2,3,6,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2eae4a297a4c : ¬ Clean ([2,18] : List Int) ∧ jumps ([2,18] : List Int) = true ∧ ∃ l a b r, ([2,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_598ec2507155 : ¬ Clean ([1,2,3,4,5,6,7,23,24] : List Int) ∧ jumps ([1,2,3,4,5,6,7,23,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_13f9ddfa7e44 : ¬ Clean ([1,2,3,4,5,6,6,7,9] : List Int) ∧ doubled ([1,2,3,4,5,6,6,7,9] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,6,7,9] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_efa364b37bd3 : ¬ Clean ([4,5,7,8] : List Int) ∧ jumps ([4,5,7,8] : List Int) = true ∧ ∃ l a b r, ([4,5,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dd04303db3b3 : ¬ Clean ([4,10,16] : List Int) ∧ jumps ([4,10,16] : List Int) = true ∧ ∃ l a b r, ([4,10,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_e302ca5ba4e2 : ¬ Clean ([2,3,6,6] : List Int) ∧ doubled ([2,3,6,6] : List Int) = true ∧ ∃ l r, ([2,3,6,6] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_9268eb1007fd : ¬ Clean ([1,2,6,8,10,11] : List Int) ∧ jumps ([1,2,6,8,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,6,8,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_f69cf9e9051a : ¬ Clean ([1,2,2,7] : List Int) ∧ doubled ([1,2,2,7] : List Int) = true ∧ ∃ l r, ([1,2,2,7] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_e90c561194de : ¬ Clean ([1,2,3,4,5,9,10,11] : List Int) ∧ jumps ([1,2,3,4,5,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_37a4dcf1b2b7 : ¬ Clean ([1,2,3,16] : List Int) ∧ jumps ([1,2,3,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_642d254896c6 : ¬ Clean ([1,4,5,6,7,9,10] : List Int) ∧ jumps ([1,4,5,6,7,9,10] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6,7,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d72190da698b : ¬ Clean ([1,5,6,7,9] : List Int) ∧ jumps ([1,5,6,7,9] : List Int) = true ∧ ∃ l a b r, ([1,5,6,7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a3eedc7c4e7d : ¬ Clean ([1,2,7,8,9,10] : List Int) ∧ jumps ([1,2,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_348005518c81 : ¬ Clean ([1,2,2,4,5,6,7,8] : List Int) ∧ doubled ([1,2,2,4,5,6,7,8] : List Int) = true ∧ ∃ l r, ([1,2,2,4,5,6,7,8] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_d9b1738b3e08 : ¬ Clean ([1,2,3,12,13] : List Int) ∧ jumps ([1,2,3,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f2aa68ba6b4f : ¬ Clean ([2,4,5,7] : List Int) ∧ jumps ([2,4,5,7] : List Int) = true ∧ ∃ l a b r, ([2,4,5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_05bb208f121c : ¬ Clean ([4,8,10,11] : List Int) ∧ jumps ([4,8,10,11] : List Int) = true ∧ ∃ l a b r, ([4,8,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_6e94ba063bd5 : ¬ Clean ([1,2,2,5,8] : List Int) ∧ doubled ([1,2,2,5,8] : List Int) = true ∧ ∃ l r, ([1,2,2,5,8] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_87160efa30a7 : ¬ Clean ([1,2,3,4,5,6,7,8,9,9] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,9] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,9] : List Int) = l ++ (9 : Int) :: (9 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_e0a42a39e666 : ¬ Clean ([2,14,15,16] : List Int) ∧ jumps ([2,14,15,16] : List Int) = true ∧ ∃ l a b r, ([2,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8027ded90ebb : ¬ Clean ([2,6,7,10,29,30,32,34] : List Int) ∧ jumps ([2,6,7,10,29,30,32,34] : List Int) = true ∧ ∃ l a b r, ([2,6,7,10,29,30,32,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ed9117689f06 : ¬ Clean ([1,2,6,8,9] : List Int) ∧ jumps ([1,2,6,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,6,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_be2136416b22 : ¬ Clean ([1,2,3,4,5,6,12,13] : List Int) ∧ jumps ([1,2,3,4,5,6,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1b815d664fba : ¬ Clean ([9,10,17] : List Int) ∧ jumps ([9,10,17] : List Int) = true ∧ ∃ l a b r, ([9,10,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_74a344f431f7 : ¬ Clean ([1,2,3,11,12] : List Int) ∧ jumps ([1,2,3,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_07fe63fc1b35 : ¬ Clean ([1,2,4,4] : List Int) ∧ doubled ([1,2,4,4] : List Int) = true ∧ ∃ l r, ([1,2,4,4] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_8d31eb205371 : ¬ Clean ([1,2,3,4,5,18] : List Int) ∧ jumps ([1,2,3,4,5,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_8b32fb6336ed : ¬ Clean ([1,2,3,4,5,6,7,7,8,9,10,11] : List Int) ∧ doubled ([1,2,3,4,5,6,7,7,8,9,10,11] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,7,8,9,10,11] : List Int) = l ++ (7 : Int) :: (7 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_714a9e56bc8a : ¬ Clean ([1,3,4,5,7,8] : List Int) ∧ jumps ([1,3,4,5,7,8] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_0786f9f85fde : ¬ Clean ([8,8] : List Int) ∧ doubled ([8,8] : List Int) = true ∧ ∃ l r, ([8,8] : List Int) = l ++ (8 : Int) :: (8 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_98ec36117297 : ¬ Clean ([1,2,19] : List Int) ∧ jumps ([1,2,19] : List Int) = true ∧ ∃ l a b r, ([1,2,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c3ee96cb9312 : ¬ Clean ([1,2,3,6,8,11,14] : List Int) ∧ jumps ([1,2,3,6,8,11,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,8,11,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_edd4dd161dc4 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_18d74ac03f42 : ¬ Clean ([3,4,4,5,6,7] : List Int) ∧ doubled ([3,4,4,5,6,7] : List Int) = true ∧ ∃ l r, ([3,4,4,5,6,7] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_e7ad1ca2a324 : ¬ Clean ([1,2,4,5,6,7,12,14] : List Int) ∧ jumps ([1,2,4,5,6,7,12,14] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,12,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bf53a95331a3 : ¬ Clean ([29,30,32] : List Int) ∧ jumps ([29,30,32] : List Int) = true ∧ ∃ l a b r, ([29,30,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0c3b5643af5f : ¬ Clean ([1,45] : List Int) ∧ jumps ([1,45] : List Int) = true ∧ ∃ l a b r, ([1,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c4ed0daf3469 : ¬ Clean ([1,2,3,46] : List Int) ∧ jumps ([1,2,3,46] : List Int) = true ∧ ∃ l a b r, ([1,2,3,46] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_20ec8257aac5 : ¬ Clean ([1,5,6,7,8,9] : List Int) ∧ jumps ([1,5,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,5,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fd21c4b3b61c : ¬ Clean ([1,2,14] : List Int) ∧ jumps ([1,2,14] : List Int) = true ∧ ∃ l a b r, ([1,2,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c0c3843f212e : ¬ Clean ([1,3,5,6,7,8,9,13] : List Int) ∧ jumps ([1,3,5,6,7,8,9,13] : List Int) = true ∧ ∃ l a b r, ([1,3,5,6,7,8,9,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_99cff745bb48 : ¬ Clean ([2,4,9] : List Int) ∧ jumps ([2,4,9] : List Int) = true ∧ ∃ l a b r, ([2,4,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_17d90f81a3ca : ¬ Clean ([3,5,6,7] : List Int) ∧ jumps ([3,5,6,7] : List Int) = true ∧ ∃ l a b r, ([3,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_589f15821274 : ¬ Clean ([1,2,3,4,5,9,11,14] : List Int) ∧ jumps ([1,2,3,4,5,9,11,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,9,11,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0ede2b8f16ef : ¬ Clean ([1,2,3,4,5,6,7,8,12,13,14,15,16] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_498805c893ab : ¬ Clean ([2,6,7,8,9,12,13,14,15,16,17] : List Int) ∧ jumps ([2,6,7,8,9,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([2,6,7,8,9,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_12bde8579363 : ¬ Clean ([1,2,3,3,6] : List Int) ∧ doubled ([1,2,3,3,6] : List Int) = true ∧ ∃ l r, ([1,2,3,3,6] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_f7fc04ec50e7 : ¬ Clean ([2,8,9] : List Int) ∧ jumps ([2,8,9] : List Int) = true ∧ ∃ l a b r, ([2,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_13f54f3bb9f4 : ¬ Clean ([3,5,6,7,8] : List Int) ∧ jumps ([3,5,6,7,8] : List Int) = true ∧ ∃ l a b r, ([3,5,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7d834871f838 : ¬ Clean ([1,5,6,7,8,9,10,11,12] : List Int) ∧ jumps ([1,5,6,7,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,5,6,7,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1da29c67f0fe : ¬ Clean ([1,2,10] : List Int) ∧ jumps ([1,2,10] : List Int) = true ∧ ∃ l a b r, ([1,2,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b9a511ab843e : ¬ Clean ([1,6,9,29,30,34] : List Int) ∧ jumps ([1,6,9,29,30,34] : List Int) = true ∧ ∃ l a b r, ([1,6,9,29,30,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_416403f20210 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,17,18] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_089ea99a62ab : ¬ Clean ([2,3,7,9] : List Int) ∧ jumps ([2,3,7,9] : List Int) = true ∧ ∃ l a b r, ([2,3,7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_feccbae64c46 : ¬ Clean ([1,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77] : List Int) ∧ jumps ([1,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77] : List Int) = true ∧ ∃ l a b r, ([1,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_db4fc399754d : ¬ Clean ([1,2,3,3,3,8] : List Int) ∧ doubled ([1,2,3,3,3,8] : List Int) = true ∧ ∃ l r, ([1,2,3,3,3,8] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_f3a578996f20 : ¬ Clean ([1,2,3,24] : List Int) ∧ jumps ([1,2,3,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d57ca07f2a38 : ¬ Clean ([8,10] : List Int) ∧ jumps ([8,10] : List Int) = true ∧ ∃ l a b r, ([8,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5fd383fa714d : ¬ Clean ([1,2,3,52,53,54,55,56] : List Int) ∧ jumps ([1,2,3,52,53,54,55,56] : List Int) = true ∧ ∃ l a b r, ([1,2,3,52,53,54,55,56] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d6613b420043 : ¬ Clean ([1,2,3,4,5,6,71,72,73,74,75,76,77,78] : List Int) ∧ jumps ([1,2,3,4,5,6,71,72,73,74,75,76,77,78] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,71,72,73,74,75,76,77,78] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9c443f0be725 : ¬ Clean ([1,3,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39] : List Int) ∧ jumps ([1,3,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39] : List Int) = true ∧ ∃ l a b r, ([1,3,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a0987096e29d : ¬ Clean ([1,6,7,8] : List Int) ∧ jumps ([1,6,7,8] : List Int) = true ∧ ∃ l a b r, ([1,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_f446b5e37924 : ¬ Clean ([1,2,2,11] : List Int) ∧ doubled ([1,2,2,11] : List Int) = true ∧ ∃ l r, ([1,2,2,11] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_ab0c601f5519 : ¬ Clean ([1,2,3,7,13,14] : List Int) ∧ jumps ([1,2,3,7,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,7,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_88250325d07a : ¬ Clean ([1,4,7,11,12] : List Int) ∧ jumps ([1,4,7,11,12] : List Int) = true ∧ ∃ l a b r, ([1,4,7,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_de5b8864226b : ¬ Clean ([2,5,6,7] : List Int) ∧ jumps ([2,5,6,7] : List Int) = true ∧ ∃ l a b r, ([2,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c04c4a739b7f : ¬ Clean ([1,2,3,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57] : List Int) ∧ jumps ([1,2,3,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57] : List Int) = true ∧ ∃ l a b r, ([1,2,3,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_eaaf62378880 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,22,23,24] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,22,23,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c6303d68ec69 : ¬ Clean ([1,2,3,4,5,11,12,13] : List Int) ∧ jumps ([1,2,3,4,5,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3e2b9fbf282f : ¬ Clean ([1,6,10] : List Int) ∧ jumps ([1,6,10] : List Int) = true ∧ ∃ l a b r, ([1,6,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_592856e2ea6f : ¬ Clean ([1,2,3,3,4,4] : List Int) ∧ doubled ([1,2,3,3,4,4] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,4] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_b0c30ab786f9 : ¬ Clean ([4,14] : List Int) ∧ jumps ([4,14] : List Int) = true ∧ ∃ l a b r, ([4,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_46926580c5f7 : ¬ Clean ([1,2,3,3,37] : List Int) ∧ doubled ([1,2,3,3,37] : List Int) = true ∧ ∃ l r, ([1,2,3,3,37] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_8889573a0f37 : ¬ Clean ([1,2,3,5,6,7,9,10,12] : List Int) ∧ jumps ([1,2,3,5,6,7,9,10,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,9,10,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f77acadca70b : ¬ Clean ([1,2,3,5,9,12] : List Int) ∧ jumps ([1,2,3,5,9,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,9,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_800d00fda976 : ¬ Clean ([2,10] : List Int) ∧ jumps ([2,10] : List Int) = true ∧ ∃ l a b r, ([2,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d77854d50c34 : ¬ Clean ([5,7,9,11] : List Int) ∧ jumps ([5,7,9,11] : List Int) = true ∧ ∃ l a b r, ([5,7,9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6c6e45e6b04e : ¬ Clean ([1,2,3,4,14] : List Int) ∧ jumps ([1,2,3,4,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e4796608684b : ¬ Clean ([1,2,9,10] : List Int) ∧ jumps ([1,2,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cfdf4fb68cae : ¬ Clean ([1,5,6,11] : List Int) ∧ jumps ([1,5,6,11] : List Int) = true ∧ ∃ l a b r, ([1,5,6,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9719be2293fc : ¬ Clean ([1,5,6,8,9,10] : List Int) ∧ jumps ([1,5,6,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,5,6,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c14afb0beb7c : ¬ Clean ([1,2,3,5,7,9,10] : List Int) ∧ jumps ([1,2,3,5,7,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,7,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cc28e9d34be3 : ¬ Clean ([1,6,11,12] : List Int) ∧ jumps ([1,6,11,12] : List Int) = true ∧ ∃ l a b r, ([1,6,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d6fd66904394 : ¬ Clean ([3,4,7] : List Int) ∧ jumps ([3,4,7] : List Int) = true ∧ ∃ l a b r, ([3,4,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9ec7d6b73fef : ¬ Clean ([4,24] : List Int) ∧ jumps ([4,24] : List Int) = true ∧ ∃ l a b r, ([4,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_31487d01a64c : ¬ Clean ([4,6,7,8] : List Int) ∧ jumps ([4,6,7,8] : List Int) = true ∧ ∃ l a b r, ([4,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_caa5b4dc591f : ¬ Clean ([1,8,11,12,13] : List Int) ∧ jumps ([1,8,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,8,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6a52e09d312d : ¬ Clean ([2,5,6] : List Int) ∧ jumps ([2,5,6] : List Int) = true ∧ ∃ l a b r, ([2,5,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d502347b2bd0 : ¬ Clean ([2,8,11] : List Int) ∧ jumps ([2,8,11] : List Int) = true ∧ ∃ l a b r, ([2,8,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ded32c35eaba : ¬ Clean ([1,2,5,6,8] : List Int) ∧ jumps ([1,2,5,6,8] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9107c21b02ff : ¬ Clean ([1,2,3,40] : List Int) ∧ jumps ([1,2,3,40] : List Int) = true ∧ ∃ l a b r, ([1,2,3,40] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8eb29cfe188f : ¬ Clean ([4,7,8,9,10,12] : List Int) ∧ jumps ([4,7,8,9,10,12] : List Int) = true ∧ ∃ l a b r, ([4,7,8,9,10,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0ac09950c5f0 : ¬ Clean ([1,2,14,15] : List Int) ∧ jumps ([1,2,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6cfd0b5af828 : ¬ Clean ([2,4,5,7,8] : List Int) ∧ jumps ([2,4,5,7,8] : List Int) = true ∧ ∃ l a b r, ([2,4,5,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_70c319c3de9e : ¬ Clean ([1,4,5,6,7,8,10,12,16] : List Int) ∧ jumps ([1,4,5,6,7,8,10,12,16] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6,7,8,10,12,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_47ead46e4a46 : ¬ Clean ([1,2,3,9,10,11,12,13,14] : List Int) ∧ jumps ([1,2,3,9,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,9,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b784b7b1f535 : ¬ Clean ([1,2,3,17,18,19,20] : List Int) ∧ jumps ([1,2,3,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_eac9612f2879 : ¬ Clean ([1,4,5,6,7,8,9,10,11,12,13,14,15,16,17] : List Int) ∧ jumps ([1,4,5,6,7,8,9,10,11,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6,7,8,9,10,11,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6ddee7881788 : ¬ Clean ([1,2,3,4,6,11] : List Int) ∧ jumps ([1,2,3,4,6,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_0328174adc85 : ¬ Clean ([1,3,4,4,5,6,7] : List Int) ∧ doubled ([1,3,4,4,5,6,7] : List Int) = true ∧ ∃ l r, ([1,3,4,4,5,6,7] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_8a477fa2f3f5 : ¬ Clean ([2,3,5,7,11,12] : List Int) ∧ jumps ([2,3,5,7,11,12] : List Int) = true ∧ ∃ l a b r, ([2,3,5,7,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6db440515af2 : ¬ Clean ([4,8,9,10,11,12] : List Int) ∧ jumps ([4,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([4,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a2882803d014 : ¬ Clean ([1,2,3,4,15,16,17,18,19,20] : List Int) ∧ jumps ([1,2,3,4,15,16,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,15,16,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_2e057c323e70 : ¬ Clean ([1,2,3,4,5,6,7,8,8] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,8] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,8] : List Int) = l ++ (8 : Int) :: (8 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_0dc9b88ac7c0 : ¬ Clean ([4,6,7,8,9,10] : List Int) ∧ jumps ([4,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([4,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_6329c9db5af7 : ¬ Clean ([1,2,2,4,5,5] : List Int) ∧ doubled ([1,2,2,4,5,5] : List Int) = true ∧ ∃ l r, ([1,2,2,4,5,5] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_60ee1a4ff069 : ¬ Clean ([2,4,7] : List Int) ∧ jumps ([2,4,7] : List Int) = true ∧ ∃ l a b r, ([2,4,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0e1fac361931 : ¬ Clean ([1,2,5,7,8] : List Int) ∧ jumps ([1,2,5,7,8] : List Int) = true ∧ ∃ l a b r, ([1,2,5,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0b3bd465e7ac : ¬ Clean ([1,2,3,4,9,10,11,12] : List Int) ∧ jumps ([1,2,3,4,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ba5445bb2fd8 : ¬ Clean ([1,2,3,4,5,6,7,8,9,39] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,39] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0287ad06ccb0 : ¬ Clean ([1,2,3,5,10] : List Int) ∧ jumps ([1,2,3,5,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bf099d00caea : ¬ Clean ([9,11] : List Int) ∧ jumps ([9,11] : List Int) = true ∧ ∃ l a b r, ([9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_86ab951be5ac : ¬ Clean ([4,10] : List Int) ∧ jumps ([4,10] : List Int) = true ∧ ∃ l a b r, ([4,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8c0fa42bd981 : ¬ Clean ([1,2,43,44,45,46,47,48,49,50] : List Int) ∧ jumps ([1,2,43,44,45,46,47,48,49,50] : List Int) = true ∧ ∃ l a b r, ([1,2,43,44,45,46,47,48,49,50] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2112978cb686 : ¬ Clean ([1,6,11] : List Int) ∧ jumps ([1,6,11] : List Int) = true ∧ ∃ l a b r, ([1,6,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_717e34a85ce9 : ¬ Clean ([1,5,6,7,8,9,10,11,12,13,14,15] : List Int) ∧ jumps ([1,5,6,7,8,9,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,5,6,7,8,9,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2a731c7a3e8d : ¬ Clean ([1,2,3,4,10] : List Int) ∧ jumps ([1,2,3,4,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4e80f771314e : ¬ Clean ([1,5,9,10] : List Int) ∧ jumps ([1,5,9,10] : List Int) = true ∧ ∃ l a b r, ([1,5,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b2cf73d6f7de : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,34,35,36,37,38,39] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,34,35,36,37,38,39] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,34,35,36,37,38,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fc3d45c035c1 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_ccdf4a9e413c : ¬ Clean ([3,5,6,6,8] : List Int) ∧ doubled ([3,5,6,6,8] : List Int) = true ∧ ∃ l r, ([3,5,6,6,8] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_dde1f40a05ba : ¬ Clean ([11,16,17] : List Int) ∧ jumps ([11,16,17] : List Int) = true ∧ ∃ l a b r, ([11,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fc75e7d13124 : ¬ Clean ([1,5,8,9,10,13,15] : List Int) ∧ jumps ([1,5,8,9,10,13,15] : List Int) = true ∧ ∃ l a b r, ([1,5,8,9,10,13,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_88403a2948e7 : ¬ Clean ([2,3,5,6,7] : List Int) ∧ jumps ([2,3,5,6,7] : List Int) = true ∧ ∃ l a b r, ([2,3,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_503c64553186 : ¬ Clean ([1,31,32,33,34,35,36,37,38] : List Int) ∧ jumps ([1,31,32,33,34,35,36,37,38] : List Int) = true ∧ ∃ l a b r, ([1,31,32,33,34,35,36,37,38] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8962415081c1 : ¬ Clean ([1,3,4,11] : List Int) ∧ jumps ([1,3,4,11] : List Int) = true ∧ ∃ l a b r, ([1,3,4,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cbd578eb87ee : ¬ Clean ([2,8] : List Int) ∧ jumps ([2,8] : List Int) = true ∧ ∃ l a b r, ([2,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_92c5f19d67ca : ¬ Clean ([15,31] : List Int) ∧ jumps ([15,31] : List Int) = true ∧ ∃ l a b r, ([15,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_265353deba8c : ¬ Clean ([1,10,10,10,10,10,10] : List Int) ∧ doubled ([1,10,10,10,10,10,10] : List Int) = true ∧ ∃ l r, ([1,10,10,10,10,10,10] : List Int) = l ++ (10 : Int) :: (10 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_7b52ca85033f : ¬ Clean ([1,2,34] : List Int) ∧ jumps ([1,2,34] : List Int) = true ∧ ∃ l a b r, ([1,2,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f4facb8b04be : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_845293fd5162 : ¬ Clean ([1,2,2,3,5,6,7,8] : List Int) ∧ doubled ([1,2,2,3,5,6,7,8] : List Int) = true ∧ ∃ l r, ([1,2,2,3,5,6,7,8] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_9b4c1d41028b : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9f44e2fbf914 : ¬ Clean ([1,4,5,7,8] : List Int) ∧ jumps ([1,4,5,7,8] : List Int) = true ∧ ∃ l a b r, ([1,4,5,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_b030cddfa64b : ¬ Clean ([2,2,2,3,4,5,6] : List Int) ∧ doubled ([2,2,2,3,4,5,6] : List Int) = true ∧ ∃ l r, ([2,2,2,3,4,5,6] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_09de3157917a : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12,13,14,15] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_e1a2fdff2187 : ¬ Clean ([1,2,2,3,3,4] : List Int) ∧ doubled ([1,2,2,3,3,4] : List Int) = true ∧ ∃ l r, ([1,2,2,3,3,4] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_b9b2f38673f6 : ¬ Clean ([1,2,3,4,5,6,6,7,8,9,10,11,12,13] : List Int) ∧ doubled ([1,2,3,4,5,6,6,7,8,9,10,11,12,13] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,6,7,8,9,10,11,12,13] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_0f0bd7e5261a : ¬ Clean ([1,2,3,4,5,6,6,7,8,9,10,11,12,13,14] : List Int) ∧ doubled ([1,2,3,4,5,6,6,7,8,9,10,11,12,13,14] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,6,7,8,9,10,11,12,13,14] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_52fde69c05e9 : ¬ Clean ([1,4,5,6,9,10,11,12,13] : List Int) ∧ jumps ([1,4,5,6,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_abd8a1a98f76 : ¬ Clean ([1,3,4,12] : List Int) ∧ jumps ([1,3,4,12] : List Int) = true ∧ ∃ l a b r, ([1,3,4,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b3f8cb849433 : ¬ Clean ([1,7,9] : List Int) ∧ jumps ([1,7,9] : List Int) = true ∧ ∃ l a b r, ([1,7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5f6845e0f89f : ¬ Clean ([2,6,10,12] : List Int) ∧ jumps ([2,6,10,12] : List Int) = true ∧ ∃ l a b r, ([2,6,10,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e62a69307504 : ¬ Clean ([1,3,4,5,7] : List Int) ∧ jumps ([1,3,4,5,7] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d9afc033b54d : ¬ Clean ([1,2,3,4,5,6,7,9,11] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_631ef1386c38 : ¬ Clean ([1,2,3,5,8] : List Int) ∧ jumps ([1,2,3,5,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9d763c95e3aa : ¬ Clean ([1,2,3,4,5,6,8,9,11] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_baf9c9968776 : ¬ Clean ([1,44] : List Int) ∧ jumps ([1,44] : List Int) = true ∧ ∃ l a b r, ([1,44] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_2c837dcdbf5c : ¬ Clean ([1,2,3,4,5,6,7,7] : List Int) ∧ doubled ([1,2,3,4,5,6,7,7] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,7] : List Int) = l ++ (7 : Int) :: (7 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_1c047202e08d : ¬ Clean ([1,2,5,111] : List Int) ∧ jumps ([1,2,5,111] : List Int) = true ∧ ∃ l a b r, ([1,2,5,111] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_b70e4112d064 : ¬ Clean ([1,2,2,3,3,4,5,5] : List Int) ∧ doubled ([1,2,2,3,3,4,5,5] : List Int) = true ∧ ∃ l r, ([1,2,2,3,3,4,5,5] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_74a14cc4f864 : ¬ Clean ([16,18,20,21,26,27,36,39] : List Int) ∧ jumps ([16,18,20,21,26,27,36,39] : List Int) = true ∧ ∃ l a b r, ([16,18,20,21,26,27,36,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_13fc8ffd5395 : ¬ Clean ([0,3,4,5,6,7] : List Int) ∧ jumps ([0,3,4,5,6,7] : List Int) = true ∧ ∃ l a b r, ([0,3,4,5,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_0c49224c038c : ¬ Clean ([0,0] : List Int) ∧ doubled ([0,0] : List Int) = true ∧ ∃ l r, ([0,0] : List Int) = l ++ (0 : Int) :: (0 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_f60c42e726e3 : ¬ Clean ([0,0,0,0,0,0,0,0,0,0] : List Int) ∧ doubled ([0,0,0,0,0,0,0,0,0,0] : List Int) = true ∧ ∃ l r, ([0,0,0,0,0,0,0,0,0,0] : List Int) = l ++ (0 : Int) :: (0 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_8d60222530f9 : ¬ Clean ([0,3] : List Int) ∧ jumps ([0,3] : List Int) = true ∧ ∃ l a b r, ([0,3] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_b817153dca75 : ¬ Clean ([0,0,0,0,0,0] : List Int) ∧ doubled ([0,0,0,0,0,0] : List Int) = true ∧ ∃ l r, ([0,0,0,0,0,0] : List Int) = l ++ (0 : Int) :: (0 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_df489da03eda : ¬ Clean ([0,0,0,0] : List Int) ∧ doubled ([0,0,0,0] : List Int) = true ∧ ∃ l r, ([0,0,0,0] : List Int) = l ++ (0 : Int) :: (0 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_8909df1d4216 : ¬ Clean ([0,0,3,4,5,6,7] : List Int) ∧ doubled ([0,0,3,4,5,6,7] : List Int) = true ∧ ∃ l r, ([0,0,3,4,5,6,7] : List Int) = l ++ (0 : Int) :: (0 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_fbe378bae719 : ¬ Clean ([0,0,0] : List Int) ∧ doubled ([0,0,0] : List Int) = true ∧ ∃ l r, ([0,0,0] : List Int) = l ++ (0 : Int) :: (0 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_b5487eb5b7a7 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,19] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_acdc5363321b : ¬ Clean ([19,20,21,22,24,25,25,26,26,27,27,28,28,29] : List Int) ∧ doubled ([19,20,21,22,24,25,25,26,26,27,27,28,28,29] : List Int) = true ∧ ∃ l r, ([19,20,21,22,24,25,25,26,26,27,27,28,28,29] : List Int) = l ++ (25 : Int) :: (25 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_d68f3841c4ac : ¬ Clean ([1,2,2,29,30,31,32,33,33] : List Int) ∧ doubled ([1,2,2,29,30,31,32,33,33] : List Int) = true ∧ ∃ l r, ([1,2,2,29,30,31,32,33,33] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_c2abb2cfc033 : ¬ Clean ([34,34,35,35] : List Int) ∧ doubled ([34,34,35,35] : List Int) = true ∧ ∃ l r, ([34,34,35,35] : List Int) = l ++ (34 : Int) :: (34 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_da9d6df21ca1 : ¬ Clean ([1,2,2,38,38] : List Int) ∧ doubled ([1,2,2,38,38] : List Int) = true ∧ ∃ l r, ([1,2,2,38,38] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_9b7d9a32eec1 : ¬ Clean ([1,2,3,4,5,5,6,7,8,9,10,39,40,41] : List Int) ∧ doubled ([1,2,3,4,5,5,6,7,8,9,10,39,40,41] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,5,6,7,8,9,10,39,40,41] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_dd3450c7b4f8 : ¬ Clean ([28,30,31,32,41,44,45,46] : List Int) ∧ jumps ([28,30,31,32,41,44,45,46] : List Int) = true ∧ ∃ l a b r, ([28,30,31,32,41,44,45,46] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_1134ffa85a8b : ¬ Clean ([1,2,3,4,5,6,6,7,8,8,9,10] : List Int) ∧ doubled ([1,2,3,4,5,6,6,7,8,8,9,10] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,6,7,8,8,9,10] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_f08667838ccf : ¬ Clean ([1,2,2,3,3,12,12,13,14] : List Int) ∧ doubled ([1,2,2,3,3,12,12,13,14] : List Int) = true ∧ ∃ l r, ([1,2,2,3,3,12,12,13,14] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_14afb9eab138 : ¬ Clean ([1,2,3,4,5,6,7,10] : List Int) ∧ jumps ([1,2,3,4,5,6,7,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_81be44b225e3 : ¬ Clean ([1,2,3,4,5,6,7,11] : List Int) ∧ jumps ([1,2,3,4,5,6,7,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_68756630a3a8 : ¬ Clean ([1,2,3,4,5,6,7,13] : List Int) ∧ jumps ([1,2,3,4,5,6,7,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_f796fcde9285 : ¬ Clean ([1,2,2,3,3,4,4,5,5,6] : List Int) ∧ doubled ([1,2,2,3,3,4,4,5,5,6] : List Int) = true ∧ ∃ l r, ([1,2,2,3,3,4,4,5,5,6] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_4c66216ce870 : ¬ Clean ([1,2,3,3,4,4,5,6,6] : List Int) ∧ doubled ([1,2,3,3,4,4,5,6,6] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,4,5,6,6] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_460bfc043d60 : ¬ Clean ([1,2,2,3,4,5,5,6,6,7,7,8,8,9,9,11,11,12,12] : List Int) ∧ doubled ([1,2,2,3,4,5,5,6,6,7,7,8,8,9,9,11,11,12,12] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,5,6,6,7,7,8,8,9,9,11,11,12,12] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_e2c6dceb4077 : ¬ Clean ([1,2,2,3,3,4,4,5,5,6,6,7,7,8,8,9,9,11,12] : List Int) ∧ doubled ([1,2,2,3,3,4,4,5,5,6,6,7,7,8,8,9,9,11,12] : List Int) = true ∧ ∃ l r, ([1,2,2,3,3,4,4,5,5,6,6,7,7,8,8,9,9,11,12] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_3677c0021635 : ¬ Clean ([1,2,2,3,3,4,4,5,5,6,6,7,7,8,8,9,9,10,12,12] : List Int) ∧ doubled ([1,2,2,3,3,4,4,5,5,6,6,7,7,8,8,9,9,10,12,12] : List Int) = true ∧ ∃ l r, ([1,2,2,3,3,4,4,5,5,6,6,7,7,8,8,9,9,10,12,12] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_cc00f22a19b2 : ¬ Clean ([1,2,2,3,3,4,4,5,5,6,6,7,9] : List Int) ∧ doubled ([1,2,2,3,3,4,4,5,5,6,6,7,9] : List Int) = true ∧ ∃ l r, ([1,2,2,3,3,4,4,5,5,6,6,7,9] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_5d03bf14dc1a : ¬ Clean ([1,2,3,4,4,5,5,6,6,7,7,8,8,9,9] : List Int) ∧ doubled ([1,2,3,4,4,5,5,6,6,7,7,8,8,9,9] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,5,5,6,6,7,7,8,8,9,9] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_cdb4437fd3e5 : ¬ Clean ([2,2,3,3,4,4,5,6] : List Int) ∧ doubled ([2,2,3,3,4,4,5,6] : List Int) = true ∧ ∃ l r, ([2,2,3,3,4,4,5,6] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_cefd33a7a3f6 : ¬ Clean ([1,2,2,3,3,4,4,5,5,6,7] : List Int) ∧ doubled ([1,2,2,3,3,4,4,5,5,6,7] : List Int) = true ∧ ∃ l r, ([1,2,2,3,3,4,4,5,5,6,7] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_57c099a6bfa5 : ¬ Clean ([1,2,2,3,4,4,5,5,6,6,7,8] : List Int) ∧ doubled ([1,2,2,3,4,4,5,5,6,6,7,8] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,4,5,5,6,6,7,8] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_683356ab07ee : ¬ Clean ([1,2,2,3,3,4,5,5,6] : List Int) ∧ doubled ([1,2,2,3,3,4,5,5,6] : List Int) = true ∧ ∃ l r, ([1,2,2,3,3,4,5,5,6] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_381bde5a6aee : ¬ Clean ([9,9] : List Int) ∧ doubled ([9,9] : List Int) = true ∧ ∃ l r, ([9,9] : List Int) = l ++ (9 : Int) :: (9 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_2f2b24ad9dbc : ¬ Clean ([1,5,6,12] : List Int) ∧ jumps ([1,5,6,12] : List Int) = true ∧ ∃ l a b r, ([1,5,6,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8f912745fb09 : ¬ Clean ([1,2,3,4,5,14] : List Int) ∧ jumps ([1,2,3,4,5,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_1f51f0c95119 : ¬ Clean ([1,2,2,2,3,3,3] : List Int) ∧ doubled ([1,2,2,2,3,3,3] : List Int) = true ∧ ∃ l r, ([1,2,2,2,3,3,3] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_710e1c77342a : ¬ Clean ([1,2,3,17] : List Int) ∧ jumps ([1,2,3,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6111bb0bd0eb : ¬ Clean ([1,2,4,5,18] : List Int) ∧ jumps ([1,2,4,5,18] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_67480bd9fb4d : ¬ Clean ([1,2,3,21] : List Int) ∧ jumps ([1,2,3,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_b19bd7e351be : ¬ Clean ([1,2,2,3,4,5,23] : List Int) ∧ doubled ([1,2,2,3,4,5,23] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,23] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_2b68d7d1b42d : ¬ Clean ([1,5,6,7,8,9,10] : List Int) ∧ jumps ([1,5,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,5,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_cc39189567c3 : ¬ Clean ([1,2,3,4,4,5,5,24] : List Int) ∧ doubled ([1,2,3,4,4,5,5,24] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,5,5,24] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_636867ba0067 : ¬ Clean ([1,2,2,2,3,25] : List Int) ∧ doubled ([1,2,2,2,3,25] : List Int) = true ∧ ∃ l r, ([1,2,2,2,3,25] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_d26f282e45d5 : ¬ Clean ([1,2,3,6,7,8,9,10,11,12] : List Int) ∧ jumps ([1,2,3,6,7,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,7,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_bb0efce81e29 : ¬ Clean ([1,2,2,2,28] : List Int) ∧ doubled ([1,2,2,2,28] : List Int) = true ∧ ∃ l r, ([1,2,2,2,28] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_80f6453fb182 : ¬ Clean ([1,2,31] : List Int) ∧ jumps ([1,2,31] : List Int) = true ∧ ∃ l a b r, ([1,2,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_26c7090b60fe : ¬ Clean ([1,2,2,2,7,8] : List Int) ∧ doubled ([1,2,2,2,7,8] : List Int) = true ∧ ∃ l r, ([1,2,2,2,7,8] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_cb8daf295b66 : ¬ Clean ([1,2,3,4,37] : List Int) ∧ jumps ([1,2,3,4,37] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,37] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2082b125494f : ¬ Clean ([1,2,39] : List Int) ∧ jumps ([1,2,39] : List Int) = true ∧ ∃ l a b r, ([1,2,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dbdb96f57a03 : ¬ Clean ([1,2,41] : List Int) ∧ jumps ([1,2,41] : List Int) = true ∧ ∃ l a b r, ([1,2,41] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cb8ce99ea1bb : ¬ Clean ([1,2,45] : List Int) ∧ jumps ([1,2,45] : List Int) = true ∧ ∃ l a b r, ([1,2,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3d43b947f77f : ¬ Clean ([1,2,47] : List Int) ∧ jumps ([1,2,47] : List Int) = true ∧ ∃ l a b r, ([1,2,47] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ac8be25ca060 : ¬ Clean ([1,2,50] : List Int) ∧ jumps ([1,2,50] : List Int) = true ∧ ∃ l a b r, ([1,2,50] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_97e17ad739f0 : ¬ Clean ([1,2,52] : List Int) ∧ jumps ([1,2,52] : List Int) = true ∧ ∃ l a b r, ([1,2,52] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ad6be1bec969 : ¬ Clean ([1,2,53] : List Int) ∧ jumps ([1,2,53] : List Int) = true ∧ ∃ l a b r, ([1,2,53] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c61625e5496a : ¬ Clean ([1,2,54] : List Int) ∧ jumps ([1,2,54] : List Int) = true ∧ ∃ l a b r, ([1,2,54] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c8f3de92f2ef : ¬ Clean ([1,2,55] : List Int) ∧ jumps ([1,2,55] : List Int) = true ∧ ∃ l a b r, ([1,2,55] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bd9c9e2b39f2 : ¬ Clean ([1,2,56] : List Int) ∧ jumps ([1,2,56] : List Int) = true ∧ ∃ l a b r, ([1,2,56] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a09fdf441448 : ¬ Clean ([1,2,57] : List Int) ∧ jumps ([1,2,57] : List Int) = true ∧ ∃ l a b r, ([1,2,57] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_82eb1a790455 : ¬ Clean ([1,2,61] : List Int) ∧ jumps ([1,2,61] : List Int) = true ∧ ∃ l a b r, ([1,2,61] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_45147cc4690b : ¬ Clean ([1,2,3,62] : List Int) ∧ jumps ([1,2,3,62] : List Int) = true ∧ ∃ l a b r, ([1,2,3,62] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_364c970b1469 : ¬ Clean ([1,2,63] : List Int) ∧ jumps ([1,2,63] : List Int) = true ∧ ∃ l a b r, ([1,2,63] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ca9d9a08bd51 : ¬ Clean ([1,2,3,64] : List Int) ∧ jumps ([1,2,3,64] : List Int) = true ∧ ∃ l a b r, ([1,2,3,64] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3711e0eb6ba2 : ¬ Clean ([1,2,67] : List Int) ∧ jumps ([1,2,67] : List Int) = true ∧ ∃ l a b r, ([1,2,67] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_d7b6ccf51f06 : ¬ Clean ([1,2,2,68] : List Int) ∧ doubled ([1,2,2,68] : List Int) = true ∧ ∃ l r, ([1,2,2,68] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_483fc86383da : ¬ Clean ([1,2,69] : List Int) ∧ jumps ([1,2,69] : List Int) = true ∧ ∃ l a b r, ([1,2,69] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6c8a042e5794 : ¬ Clean ([1,2,71] : List Int) ∧ jumps ([1,2,71] : List Int) = true ∧ ∃ l a b r, ([1,2,71] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_17a3501fd6da : ¬ Clean ([1,2,72] : List Int) ∧ jumps ([1,2,72] : List Int) = true ∧ ∃ l a b r, ([1,2,72] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b4dbe2296ed3 : ¬ Clean ([1,2,74] : List Int) ∧ jumps ([1,2,74] : List Int) = true ∧ ∃ l a b r, ([1,2,74] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_1d3451113226 : ¬ Clean ([1,2,2,3,75] : List Int) ∧ doubled ([1,2,2,3,75] : List Int) = true ∧ ∃ l r, ([1,2,2,3,75] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_d261ce3e7cb5 : ¬ Clean ([1,2,3,76] : List Int) ∧ jumps ([1,2,3,76] : List Int) = true ∧ ∃ l a b r, ([1,2,3,76] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c13812b69377 : ¬ Clean ([1,2,3,77] : List Int) ∧ jumps ([1,2,3,77] : List Int) = true ∧ ∃ l a b r, ([1,2,3,77] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_681b61b7d5f0 : ¬ Clean ([1,2,79] : List Int) ∧ jumps ([1,2,79] : List Int) = true ∧ ∃ l a b r, ([1,2,79] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_b000ff781c47 : ¬ Clean ([1,2,2,3,80] : List Int) ∧ doubled ([1,2,2,3,80] : List Int) = true ∧ ∃ l r, ([1,2,2,3,80] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_182178d42eab : ¬ Clean ([1,2,3,81] : List Int) ∧ jumps ([1,2,3,81] : List Int) = true ∧ ∃ l a b r, ([1,2,3,81] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2586029defdf : ¬ Clean ([1,2,3,82] : List Int) ∧ jumps ([1,2,3,82] : List Int) = true ∧ ∃ l a b r, ([1,2,3,82] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_12d645ddf945 : ¬ Clean ([1,2,3,83] : List Int) ∧ jumps ([1,2,3,83] : List Int) = true ∧ ∃ l a b r, ([1,2,3,83] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4ad73f9cba40 : ¬ Clean ([1,2,3,84] : List Int) ∧ jumps ([1,2,3,84] : List Int) = true ∧ ∃ l a b r, ([1,2,3,84] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_de81f62ccd5a : ¬ Clean ([1,2,3,86] : List Int) ∧ jumps ([1,2,3,86] : List Int) = true ∧ ∃ l a b r, ([1,2,3,86] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3cda734d911c : ¬ Clean ([1,2,87] : List Int) ∧ jumps ([1,2,87] : List Int) = true ∧ ∃ l a b r, ([1,2,87] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a64568f19afd : ¬ Clean ([1,2,88] : List Int) ∧ jumps ([1,2,88] : List Int) = true ∧ ∃ l a b r, ([1,2,88] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f9bc8c8d4515 : ¬ Clean ([1,2,3,89] : List Int) ∧ jumps ([1,2,3,89] : List Int) = true ∧ ∃ l a b r, ([1,2,3,89] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7dd65d325af0 : ¬ Clean ([1,2,90] : List Int) ∧ jumps ([1,2,90] : List Int) = true ∧ ∃ l a b r, ([1,2,90] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4fdab929c1dc : ¬ Clean ([1,2,91] : List Int) ∧ jumps ([1,2,91] : List Int) = true ∧ ∃ l a b r, ([1,2,91] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_40f08a120366 : ¬ Clean ([1,2,92] : List Int) ∧ jumps ([1,2,92] : List Int) = true ∧ ∃ l a b r, ([1,2,92] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_66260cbfb4fd : ¬ Clean ([1,2,93] : List Int) ∧ jumps ([1,2,93] : List Int) = true ∧ ∃ l a b r, ([1,2,93] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5f70b177c43b : ¬ Clean ([1,2,94] : List Int) ∧ jumps ([1,2,94] : List Int) = true ∧ ∃ l a b r, ([1,2,94] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ee815da0dd0e : ¬ Clean ([1,2,95] : List Int) ∧ jumps ([1,2,95] : List Int) = true ∧ ∃ l a b r, ([1,2,95] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_64e4cfb602c4 : ¬ Clean ([1,2,96] : List Int) ∧ jumps ([1,2,96] : List Int) = true ∧ ∃ l a b r, ([1,2,96] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f5d095d325d7 : ¬ Clean ([1,97] : List Int) ∧ jumps ([1,97] : List Int) = true ∧ ∃ l a b r, ([1,97] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_05e5d46affc7 : ¬ Clean ([1,2,98] : List Int) ∧ jumps ([1,2,98] : List Int) = true ∧ ∃ l a b r, ([1,2,98] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cc0e26b7fea1 : ¬ Clean ([1,2,99] : List Int) ∧ jumps ([1,2,99] : List Int) = true ∧ ∃ l a b r, ([1,2,99] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d1eae0bdbc02 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,18,19,20,23,24] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,18,19,20,23,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,18,19,20,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d3bc0d7a947e : ¬ Clean ([2,3,4,6] : List Int) ∧ jumps ([2,3,4,6] : List Int) = true ∧ ∃ l a b r, ([2,3,4,6] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c9f728227c28 : ¬ Clean ([2,5,6,7,8] : List Int) ∧ jumps ([2,5,6,7,8] : List Int) = true ∧ ∃ l a b r, ([2,5,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_09a9e782b6b4 : ¬ Clean ([2,11] : List Int) ∧ jumps ([2,11] : List Int) = true ∧ ∃ l a b r, ([2,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_ca5579853e09 : ¬ Clean ([2,3,3,7] : List Int) ∧ doubled ([2,3,3,7] : List Int) = true ∧ ∃ l r, ([2,3,3,7] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_44b3d63f20aa : ¬ Clean ([1,3,7,8] : List Int) ∧ jumps ([1,3,7,8] : List Int) = true ∧ ∃ l a b r, ([1,3,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_1ebc1887b0a0 : ¬ Clean ([1,2,2,3,3,5] : List Int) ∧ doubled ([1,2,2,3,3,5] : List Int) = true ∧ ∃ l r, ([1,2,2,3,3,5] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_ba3b57c20c0b : ¬ Clean ([1,2,3,3,7,11] : List Int) ∧ doubled ([1,2,3,3,7,11] : List Int) = true ∧ ∃ l r, ([1,2,3,3,7,11] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_38072ed77343 : ¬ Clean ([1,2,2,9] : List Int) ∧ doubled ([1,2,2,9] : List Int) = true ∧ ∃ l r, ([1,2,2,9] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_f8b9bf75f331 : ¬ Clean ([1,2,3,4,11,12,13] : List Int) ∧ jumps ([1,2,3,4,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_11ca18252f0f : ¬ Clean ([1,2,11,12,13] : List Int) ∧ jumps ([1,2,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5e41f59bc5d8 : ¬ Clean ([1,2,3,19] : List Int) ∧ jumps ([1,2,3,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e56f8ba5874f : ¬ Clean ([1,6,7,8,11,12,17] : List Int) ∧ jumps ([1,6,7,8,11,12,17] : List Int) = true ∧ ∃ l a b r, ([1,6,7,8,11,12,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_002717240d1e : ¬ Clean ([1,3,5,10] : List Int) ∧ jumps ([1,3,5,10] : List Int) = true ∧ ∃ l a b r, ([1,3,5,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c55f16009edb : ¬ Clean ([1,2,4,7,9,10,13] : List Int) ∧ jumps ([1,2,4,7,9,10,13] : List Int) = true ∧ ∃ l a b r, ([1,2,4,7,9,10,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e0e0d150af0f : ¬ Clean ([1,3,6,12,13,17,20,27,29,31] : List Int) ∧ jumps ([1,3,6,12,13,17,20,27,29,31] : List Int) = true ∧ ∃ l a b r, ([1,3,6,12,13,17,20,27,29,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ccd9934f0c9b : ¬ Clean ([1,3,7,11] : List Int) ∧ jumps ([1,3,7,11] : List Int) = true ∧ ∃ l a b r, ([1,3,7,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_688b01142783 : ¬ Clean ([1,2,3,4,5,6,7,8,10,12] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9ed2eff3d2d4 : ¬ Clean ([1,2,3,4,6,7,8,9,10,11,12,13] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fbd28649c892 : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,18,21] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,18,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,18,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bb8a3671ed49 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,21,23] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,21,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,21,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9203ce0ed478 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_db4bf628d8db : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_87ad84d9754e : ¬ Clean ([1,3,5,7,8] : List Int) ∧ jumps ([1,3,5,7,8] : List Int) = true ∧ ∃ l a b r, ([1,3,5,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1b5b4d0f986c : ¬ Clean ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_351ee163e835 : ¬ Clean ([1,2,3,5,5] : List Int) ∧ doubled ([1,2,3,5,5] : List Int) = true ∧ ∃ l r, ([1,2,3,5,5] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_72cedab76c80 : ¬ Clean ([13,16] : List Int) ∧ jumps ([13,16] : List Int) = true ∧ ∃ l a b r, ([13,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5dd5ceafc7fb : ¬ Clean ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cde15c1bc13e : ¬ Clean ([1,2,3,4,7,9,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48] : List Int) ∧ jumps ([1,2,3,4,7,9,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,7,9,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_63f3fa5bd874 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e3e6a2e5af77 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a1f7be003afd : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_512e61ef926d : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c55833cee2e1 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_30a1260dc3a9 : ¬ Clean ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b9db70d1e338 : ¬ Clean ([1,2,3,4,5,23] : List Int) ∧ jumps ([1,2,3,4,5,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6892e99431b7 : ¬ Clean ([5,7,10,15] : List Int) ∧ jumps ([5,7,10,15] : List Int) = true ∧ ∃ l a b r, ([5,7,10,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_430a4352cfe9 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_20848b160b37 : ¬ Clean ([1,2,3,4,5,6,7,8,9,12] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cd1e6d8f6d40 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_25501c574451 : ¬ Clean ([1,3,4,5,6,8,9,10,11,12,13,14,17,18,19,20,21,23,24,25,26,27,28] : List Int) ∧ jumps ([1,3,4,5,6,8,9,10,11,12,13,14,17,18,19,20,21,23,24,25,26,27,28] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,8,9,10,11,12,13,14,17,18,19,20,21,23,24,25,26,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_305378c22fad : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8122f963f5d5 : ¬ Clean ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_12f6a8af3dc1 : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_15af07b0e37a : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_de0ece936306 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,10] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,10] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,10] : List Int) = l ++ (10 : Int) :: (10 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_40d804480930 : ¬ Clean ([2,2,3,4,5,6,7,8,9] : List Int) ∧ doubled ([2,2,3,4,5,6,7,8,9] : List Int) = true ∧ ∃ l r, ([2,2,3,4,5,6,7,8,9] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_6a5662da0130 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,49,50,51,52,53] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,49,50,51,52,53] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,49,50,51,52,53] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_2c244f5475bb : ¬ Clean ([2,2,2,2,2,3,4] : List Int) ∧ doubled ([2,2,2,2,2,3,4] : List Int) = true ∧ ∃ l r, ([2,2,2,2,2,3,4] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_460cd41d0c6a : ¬ Clean ([1,2,4,6,8,9,10,11,13,14] : List Int) ∧ jumps ([1,2,4,6,8,9,10,11,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,4,6,8,9,10,11,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_99b530b21df7 : ¬ Clean ([1,2,3,4,5,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38] : List Int) ∧ jumps ([1,2,3,4,5,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5fd12345d642 : ¬ Clean ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_691ad3520b87 : ¬ Clean ([1,4,5,6,7,8,11,13,14,15,16,17,18,20,21,22,23] : List Int) ∧ jumps ([1,4,5,6,7,8,11,13,14,15,16,17,18,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6,7,8,11,13,14,15,16,17,18,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4d0bc0e275ae : ¬ Clean ([1,2,3,4,5,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) ∧ jumps ([1,2,3,4,5,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2b466726ec14 : ¬ Clean ([1,2,3,4,5,6,25,26] : List Int) ∧ jumps ([1,2,3,4,5,6,25,26] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_420008145d9f : ¬ Clean ([1,2,3,4,4,5,6,7,8,9,10,11] : List Int) ∧ doubled ([1,2,3,4,4,5,6,7,8,9,10,11] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,5,6,7,8,9,10,11] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_dcedd8d773c5 : ¬ Clean ([6,13,18,19,20,22,23,25,27,29,30,31,32,33] : List Int) ∧ jumps ([6,13,18,19,20,22,23,25,27,29,30,31,32,33] : List Int) = true ∧ ∃ l a b r, ([6,13,18,19,20,22,23,25,27,29,30,31,32,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_59a22c60b1fa : ¬ Clean ([1,2,33,34,35,36] : List Int) ∧ jumps ([1,2,33,34,35,36] : List Int) = true ∧ ∃ l a b r, ([1,2,33,34,35,36] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e090f07fb49b : ¬ Clean ([6,13,18,19,20,23,24,26,28,30,31,32,33,34] : List Int) ∧ jumps ([6,13,18,19,20,23,24,26,28,30,31,32,33,34] : List Int) = true ∧ ∃ l a b r, ([6,13,18,19,20,23,24,26,28,30,31,32,33,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5c8ba8663dcc : ¬ Clean ([1,2,4,5,6,7,9] : List Int) ∧ jumps ([1,2,4,5,6,7,9] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_49ffde4fef86 : ¬ Clean ([1,2,3,4,5,6,9,10,11,12] : List Int) ∧ jumps ([1,2,3,4,5,6,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1fbbf6856ab8 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19,20,21,23,25,26] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19,20,21,23,25,26] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,17,18,19,20,21,23,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_b5f7e0646868 : ¬ Clean ([1,2,3,4,5,7,8,9,9,10,11,12] : List Int) ∧ doubled ([1,2,3,4,5,7,8,9,9,10,11,12] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,7,8,9,9,10,11,12] : List Int) = l ++ (9 : Int) :: (9 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_526cda8a5ded : ¬ Clean ([7,18] : List Int) ∧ jumps ([7,18] : List Int) = true ∧ ∃ l a b r, ([7,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5f419f7ccdb2 : ¬ Clean ([2,4,5,6,7,8,10,11,12,13,14,15,16,17,18,20,21,22,23] : List Int) ∧ jumps ([2,4,5,6,7,8,10,11,12,13,14,15,16,17,18,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([2,4,5,6,7,8,10,11,12,13,14,15,16,17,18,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_74e6cf71cfe7 : ¬ Clean ([1,3,4,5,8,9] : List Int) ∧ jumps ([1,3,4,5,8,9] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fcf06f256338 : ¬ Clean ([2,3,14,17,26] : List Int) ∧ jumps ([2,3,14,17,26] : List Int) = true ∧ ∃ l a b r, ([2,3,14,17,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3553170d5f31 : ¬ Clean ([1,3,10,15,21,26,27] : List Int) ∧ jumps ([1,3,10,15,21,26,27] : List Int) = true ∧ ∃ l a b r, ([1,3,10,15,21,26,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7a6f3ce1ddc7 : ¬ Clean ([1,3,5,9,10,14,18] : List Int) ∧ jumps ([1,3,5,9,10,14,18] : List Int) = true ∧ ∃ l a b r, ([1,3,5,9,10,14,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_032411250725 : ¬ Clean ([1,2,3,4,5,6,11] : List Int) ∧ jumps ([1,2,3,4,5,6,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ff450136eb36 : ¬ Clean ([6,12,13,15,46] : List Int) ∧ jumps ([6,12,13,15,46] : List Int) = true ∧ ∃ l a b r, ([6,12,13,15,46] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_faed21eeb3db : ¬ Clean ([1,2,3,4,5,6,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44] : List Int) ∧ jumps ([1,2,3,4,5,6,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f4e2306dafea : ¬ Clean ([1,2,3,4,5,6,16,17,18,19,20,21,22] : List Int) ∧ jumps ([1,2,3,4,5,6,16,17,18,19,20,21,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,16,17,18,19,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4a6cc3925002 : ¬ Clean ([1,2,15] : List Int) ∧ jumps ([1,2,15] : List Int) = true ∧ ∃ l a b r, ([1,2,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_25fe660f8517 : ¬ Clean ([15,17,18,21,22,26] : List Int) ∧ jumps ([15,17,18,21,22,26] : List Int) = true ∧ ∃ l a b r, ([15,17,18,21,22,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ea29666fddf5 : ¬ Clean ([1,21] : List Int) ∧ jumps ([1,21] : List Int) = true ∧ ∃ l a b r, ([1,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_1b251ba0bff9 : ¬ Clean ([2,2,14,17,26] : List Int) ∧ doubled ([2,2,14,17,26] : List Int) = true ∧ ∃ l r, ([2,2,14,17,26] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_1b81b4216363 : ¬ Clean ([12,19] : List Int) ∧ jumps ([12,19] : List Int) = true ∧ ∃ l a b r, ([12,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f47f0565a6f2 : ¬ Clean ([1,2,3,4,24] : List Int) ∧ jumps ([1,2,3,4,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a0df7260cdd4 : ¬ Clean ([1,2,5,6,8,9,10,12] : List Int) ∧ jumps ([1,2,5,6,8,9,10,12] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,8,9,10,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_187a62c0f126 : ¬ Clean ([23,29,30,31,33] : List Int) ∧ jumps ([23,29,30,31,33] : List Int) = true ∧ ∃ l a b r, ([23,29,30,31,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_820d8abcd881 : ¬ Clean ([7,24] : List Int) ∧ jumps ([7,24] : List Int) = true ∧ ∃ l a b r, ([7,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8ddc51644575 : ¬ Clean ([6,8,9,21,24] : List Int) ∧ jumps ([6,8,9,21,24] : List Int) = true ∧ ∃ l a b r, ([6,8,9,21,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_96f94b67cbe7 : ¬ Clean ([2,3,6,7,8] : List Int) ∧ jumps ([2,3,6,7,8] : List Int) = true ∧ ∃ l a b r, ([2,3,6,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_90aad58adc45 : ¬ Clean ([1,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) ∧ jumps ([1,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_586be85390dd : ¬ Clean ([1,2,3,5,11] : List Int) ∧ jumps ([1,2,3,5,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a63b62b4aafc : ¬ Clean ([1,3,5,6,7,10] : List Int) ∧ jumps ([1,3,5,6,7,10] : List Int) = true ∧ ∃ l a b r, ([1,3,5,6,7,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2c0a3b2975db : ¬ Clean ([5,6,7,8,9,13,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) ∧ jumps ([5,6,7,8,9,13,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) = true ∧ ∃ l a b r, ([5,6,7,8,9,13,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_87253043c4fe : ¬ Clean ([1,2,5,6,7,8,9,10] : List Int) ∧ jumps ([1,2,5,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4c86b6ed9ae4 : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_57c356dc2ca1 : ¬ Clean ([1,2,4,5,6,8,9,11] : List Int) ∧ jumps ([1,2,4,5,6,8,9,11] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,8,9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c4e410564ff2 : ¬ Clean ([1,70,71] : List Int) ∧ jumps ([1,70,71] : List Int) = true ∧ ∃ l a b r, ([1,70,71] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_053ead2fb9f1 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,17,18] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4a23ef8444b3 : ¬ Clean ([1,2,3,4,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) ∧ jumps ([1,2,3,4,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_06eca77d527b : ¬ Clean ([1,2,4,5,5] : List Int) ∧ doubled ([1,2,4,5,5] : List Int) = true ∧ ∃ l r, ([1,2,4,5,5] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_6c39d2c28bc9 : ¬ Clean ([1,3,4,13,14,15,16,17,18] : List Int) ∧ jumps ([1,3,4,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,3,4,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ceec3f6deee1 : ¬ Clean ([1,2,10,11] : List Int) ∧ jumps ([1,2,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_a663150978a8 : ¬ Clean ([2,2,3,4,5,6,7,8,9,10,11] : List Int) ∧ doubled ([2,2,3,4,5,6,7,8,9,10,11] : List Int) = true ∧ ∃ l r, ([2,2,3,4,5,6,7,8,9,10,11] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_63b2119712e9 : ¬ Clean ([1,2,3,4,5,11,111] : List Int) ∧ jumps ([1,2,3,4,5,11,111] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,11,111] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_25079defddad : ¬ Clean ([1,2,3,4,5,111] : List Int) ∧ jumps ([1,2,3,4,5,111] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,111] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_4165cdd5f4d1 : ¬ Clean ([1,2,2,2,3,4,5,6,7,8] : List Int) ∧ doubled ([1,2,2,2,3,4,5,6,7,8] : List Int) = true ∧ ∃ l r, ([1,2,2,2,3,4,5,6,7,8] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_35d5eb6ee4c4 : ¬ Clean ([1,3,4,10] : List Int) ∧ jumps ([1,3,4,10] : List Int) = true ∧ ∃ l a b r, ([1,3,4,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3416cf6bb801 : ¬ Clean ([1,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) ∧ jumps ([1,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a37711e4b652 : ¬ Clean ([1,3,5,14,21,23,25,27,34,37,39,40,45,51,57,59,62,66,74,75,92,101,102,103,108,109,111,113,117,118,122,124,131,138] : List Int) ∧ jumps ([1,3,5,14,21,23,25,27,34,37,39,40,45,51,57,59,62,66,74,75,92,101,102,103,108,109,111,113,117,118,122,124,131,138] : List Int) = true ∧ ∃ l a b r, ([1,3,5,14,21,23,25,27,34,37,39,40,45,51,57,59,62,66,74,75,92,101,102,103,108,109,111,113,117,118,122,124,131,138] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6a1eda00f669 : ¬ Clean ([1,20] : List Int) ∧ jumps ([1,20] : List Int) = true ∧ ∃ l a b r, ([1,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f72584b7aad7 : ¬ Clean ([1,2,3,8,9,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) ∧ jumps ([1,2,3,8,9,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,8,9,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7b63c73b5789 : ¬ Clean ([1,2,3,4,9,10,11,12,13] : List Int) ∧ jumps ([1,2,3,4,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_5b72716ca876 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,13,15] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,13,15] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,13,15] : List Int) = l ++ (13 : Int) :: (13 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_34d20c68150d : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,16,18,20,21,22,23,24,25,26,27,28,29] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,16,18,20,21,22,23,24,25,26,27,28,29] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,16,18,20,21,22,23,24,25,26,27,28,29] : List Int) = l ++ (16 : Int) :: (16 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_0d7ec299f6ee : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,52,53,55,56] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,52,53,55,56] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,52,53,55,56] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c7cc6bc91e8f : ¬ Clean ([1,2,3,5,6,8,9,10,11,12,13,14,15,18,19,20,22,23,25,26,27,28] : List Int) ∧ jumps ([1,2,3,5,6,8,9,10,11,12,13,14,15,18,19,20,22,23,25,26,27,28] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,8,9,10,11,12,13,14,15,18,19,20,22,23,25,26,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_80149bf9c550 : ¬ Clean ([1,2,3,4,5,6,7,8,10,12,17,19] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,12,17,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,12,17,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4602a7128ce2 : ¬ Clean ([1,2,3,4,5,6,7,8,10,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a50cf3bfb736 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,26,27,28,29] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,26,27,28,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,26,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6b39b961c656 : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,44,45,46,47,48,50,51] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,44,45,46,47,48,50,51] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,44,45,46,47,48,50,51] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_3e9de03b35e5 : ¬ Clean ([1,2,3,3,4,5,6,7,8,9,10,11] : List Int) ∧ doubled ([1,2,3,3,4,5,6,7,8,9,10,11] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,5,6,7,8,9,10,11] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_48b755a9049f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,22,23] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_89d5426176aa : ¬ Clean ([1,2,3,4,21,22,23,24,25] : List Int) ∧ jumps ([1,2,3,4,21,22,23,24,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,21,22,23,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_92778840f621 : ¬ Clean ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_629941592328 : ¬ Clean ([1,2,3,4,5,6,9,11,17] : List Int) ∧ jumps ([1,2,3,4,5,6,9,11,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,9,11,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_83bbb42242ca : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,30,31,32,34,35,36,37,38,39] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,30,31,32,34,35,36,37,38,39] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,30,31,32,34,35,36,37,38,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f16a6ec5f2e2 : ¬ Clean ([1,2,3,40,41,42,44,46] : List Int) ∧ jumps ([1,2,3,40,41,42,44,46] : List Int) = true ∧ ∃ l a b r, ([1,2,3,40,41,42,44,46] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ddd50788393f : ¬ Clean ([1,2,4,5,6,7,8,9,10,12,13,15,16] : List Int) ∧ jumps ([1,2,4,5,6,7,8,9,10,12,13,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,8,9,10,12,13,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9d10c0807a9e : ¬ Clean ([1,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111] : List Int) ∧ jumps ([1,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111] : List Int) = true ∧ ∃ l a b r, ([1,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8d160507bf16 : ¬ Clean ([1,2,3,10,11,13,14,15,16] : List Int) ∧ jumps ([1,2,3,10,11,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,10,11,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3b4fb4781914 : ¬ Clean ([1,2,3,4,5,6,8,9,10,13,14,15] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_aa32516321db : ¬ Clean ([1,2,5,6,7,8,9,10,11,12,14,15,17,18,19,20,22,24,25,26,29,30,31,32,33,34,35,36,37,40,41,42,43,45,46,48,49] : List Int) ∧ jumps ([1,2,5,6,7,8,9,10,11,12,14,15,17,18,19,20,22,24,25,26,29,30,31,32,33,34,35,36,37,40,41,42,43,45,46,48,49] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,8,9,10,11,12,14,15,17,18,19,20,22,24,25,26,29,30,31,32,33,34,35,36,37,40,41,42,43,45,46,48,49] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_db0479366244 : ¬ Clean ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fea1721fa711 : ¬ Clean ([2,3,8] : List Int) ∧ jumps ([2,3,8] : List Int) = true ∧ ∃ l a b r, ([2,3,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b80751cf8c16 : ¬ Clean ([1,2,10,11,12,13,14] : List Int) ∧ jumps ([1,2,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_889542b61164 : ¬ Clean ([1,2,3,4,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) ∧ doubled ([1,2,3,4,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_1b837ba25a50 : ¬ Clean ([1,2,3,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41] : List Int) ∧ jumps ([1,2,3,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41] : List Int) = true ∧ ∃ l a b r, ([1,2,3,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_d26bba169dab : ¬ Clean ([2,2,4,6,7] : List Int) ∧ doubled ([2,2,4,6,7] : List Int) = true ∧ ∃ l r, ([2,2,4,6,7] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_4419ec65f30e : ¬ Clean ([1,2,3,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31] : List Int) ∧ jumps ([1,2,3,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31] : List Int) = true ∧ ∃ l a b r, ([1,2,3,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_5b42957a8b87 : ¬ Clean ([2,3,3,4,5] : List Int) ∧ doubled ([2,3,3,4,5] : List Int) = true ∧ ∃ l r, ([2,3,3,4,5] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_39fd61befd49 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b2ae226ebd8f : ¬ Clean ([2,3,4,7,10] : List Int) ∧ jumps ([2,3,4,7,10] : List Int) = true ∧ ∃ l a b r, ([2,3,4,7,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9d332fb9a3ae : ¬ Clean ([3,8,9,10,11] : List Int) ∧ jumps ([3,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([3,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_abbe914b683a : ¬ Clean ([6,6,13] : List Int) ∧ doubled ([6,6,13] : List Int) = true ∧ ∃ l r, ([6,6,13] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_9e9015c4b855 : ¬ Clean ([1,2,3,4,5,6,6,7,8,9,10,11,12,13,14,15] : List Int) ∧ doubled ([1,2,3,4,5,6,6,7,8,9,10,11,12,13,14,15] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,6,7,8,9,10,11,12,13,14,15] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_55bb19dc2235 : ¬ Clean ([1,2,3,4,5,6,7,8,11,12,14,15,16,18] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,11,12,14,15,16,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,11,12,14,15,16,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ccdd778ecce4 : ¬ Clean ([1,5,10] : List Int) ∧ jumps ([1,5,10] : List Int) = true ∧ ∃ l a b r, ([1,5,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0dd9990d9909 : ¬ Clean ([1,3,6,13] : List Int) ∧ jumps ([1,3,6,13] : List Int) = true ∧ ∃ l a b r, ([1,3,6,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_23692902ad4f : ¬ Clean ([2,2,4,5] : List Int) ∧ doubled ([2,2,4,5] : List Int) = true ∧ ∃ l r, ([2,2,4,5] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_aecaf53861d0 : ¬ Clean ([1,2,15,16,17,18,19,20,21,22,23,24] : List Int) ∧ jumps ([1,2,15,16,17,18,19,20,21,22,23,24] : List Int) = true ∧ ∃ l a b r, ([1,2,15,16,17,18,19,20,21,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_69995b7ca22d : ¬ Clean ([1,2,3,4,25,26,27,28,29] : List Int) ∧ jumps ([1,2,3,4,25,26,27,28,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,25,26,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9a7725d93528 : ¬ Clean ([6,12] : List Int) ∧ jumps ([6,12] : List Int) = true ∧ ∃ l a b r, ([6,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ab5e56a46d1b : ¬ Clean ([1,2,3,4,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47] : List Int) ∧ jumps ([1,2,3,4,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_71d8caee173d : ¬ Clean ([1,2,3,48] : List Int) ∧ jumps ([1,2,3,48] : List Int) = true ∧ ∃ l a b r, ([1,2,3,48] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fb5f1ac78f9e : ¬ Clean ([1,2,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94] : List Int) ∧ jumps ([1,2,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94] : List Int) = true ∧ ∃ l a b r, ([1,2,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_3f1ee3f0b648 : ¬ Clean ([1,2,3,3,4,5,6,7,8,9,10,11,12] : List Int) ∧ doubled ([1,2,3,3,4,5,6,7,8,9,10,11,12] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,5,6,7,8,9,10,11,12] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_dc181d74d9cb : ¬ Clean ([1,2,3,4,5,12] : List Int) ∧ jumps ([1,2,3,4,5,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b8954eb56f9e : ¬ Clean ([5,14] : List Int) ∧ jumps ([5,14] : List Int) = true ∧ ∃ l a b r, ([5,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_04eefd836eaa : ¬ Clean ([1,2,5,6,7,8,9] : List Int) ∧ jumps ([1,2,5,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e16ff899d64a : ¬ Clean ([1,2,13,14] : List Int) ∧ jumps ([1,2,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_46fcbf8aaad8 : ¬ Clean ([1,2,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37] : List Int) ∧ jumps ([1,2,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37] : List Int) = true ∧ ∃ l a b r, ([1,2,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_3359cc29af20 : ¬ Clean ([5,5,7,8] : List Int) ∧ doubled ([5,5,7,8] : List Int) = true ∧ ∃ l r, ([5,5,7,8] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_7370ad879607 : ¬ Clean ([2,5,9] : List Int) ∧ jumps ([2,5,9] : List Int) = true ∧ ∃ l a b r, ([2,5,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_0277a1faab68 : ¬ Clean ([1,4,4,12] : List Int) ∧ doubled ([1,4,4,12] : List Int) = true ∧ ∃ l r, ([1,4,4,12] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_2670673c9a32 : ¬ Clean ([1,2,2,8] : List Int) ∧ doubled ([1,2,2,8] : List Int) = true ∧ ∃ l r, ([1,2,2,8] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_1014439892e2 : ¬ Clean ([2,2,10] : List Int) ∧ doubled ([2,2,10] : List Int) = true ∧ ∃ l r, ([2,2,10] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_b14a0f7d3db2 : ¬ Clean ([9,11,12] : List Int) ∧ jumps ([9,11,12] : List Int) = true ∧ ∃ l a b r, ([9,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_978e211f08fe : ¬ Clean ([1,2,3,74,75] : List Int) ∧ jumps ([1,2,3,74,75] : List Int) = true ∧ ∃ l a b r, ([1,2,3,74,75] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_061956cfa353 : ¬ Clean ([1,2,2,5,6] : List Int) ∧ doubled ([1,2,2,5,6] : List Int) = true ∧ ∃ l r, ([1,2,2,5,6] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_243633cb3631 : ¬ Clean ([1,2,3,4,12,13,14,15,16,17,18] : List Int) ∧ jumps ([1,2,3,4,12,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,12,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_187ddee309b1 : ¬ Clean ([1,2,8,9,10] : List Int) ∧ jumps ([1,2,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_46845eb97940 : ¬ Clean ([1,2,11,12,13,14,15,16] : List Int) ∧ jumps ([1,2,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_711b8f2dd15f : ¬ Clean ([1,2,3,6,6] : List Int) ∧ doubled ([1,2,3,6,6] : List Int) = true ∧ ∃ l r, ([1,2,3,6,6] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_6808971a9e15 : ¬ Clean ([1,2,4,9] : List Int) ∧ jumps ([1,2,4,9] : List Int) = true ∧ ∃ l a b r, ([1,2,4,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_37d137171102 : ¬ Clean ([1,3,3,13,14,15] : List Int) ∧ doubled ([1,3,3,13,14,15] : List Int) = true ∧ ∃ l r, ([1,3,3,13,14,15] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_2cb6260fec15 : ¬ Clean ([1,2,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27] : List Int) ∧ doubled ([1,2,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_234c5b2566d7 : ¬ Clean ([1,2,3,4,5,9,10,11,12,13] : List Int) ∧ jumps ([1,2,3,4,5,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_8b45197e41b4 : ¬ Clean ([1,2,7,7] : List Int) ∧ doubled ([1,2,7,7] : List Int) = true ∧ ∃ l r, ([1,2,7,7] : List Int) = l ++ (7 : Int) :: (7 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_0f837e5d606e : ¬ Clean ([1,2,8,17] : List Int) ∧ jumps ([1,2,8,17] : List Int) = true ∧ ∃ l a b r, ([1,2,8,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0d2d42067d1f : ¬ Clean ([2,3,4,5,7,8,9] : List Int) ∧ jumps ([2,3,4,5,7,8,9] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4267f0e0a1c7 : ¬ Clean ([1,6,14,15] : List Int) ∧ jumps ([1,6,14,15] : List Int) = true ∧ ∃ l a b r, ([1,6,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f5c107d50f57 : ¬ Clean ([1,2,3,5,9] : List Int) ∧ jumps ([1,2,3,5,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dae5861bc6b5 : ¬ Clean ([2,14] : List Int) ∧ jumps ([2,14] : List Int) = true ∧ ∃ l a b r, ([2,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3123a6b31c84 : ¬ Clean ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8e4e92838a82 : ¬ Clean ([5,12] : List Int) ∧ jumps ([5,12] : List Int) = true ∧ ∃ l a b r, ([5,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_4f661a9a17f5 : ¬ Clean ([5,7,7,8,9] : List Int) ∧ doubled ([5,7,7,8,9] : List Int) = true ∧ ∃ l r, ([5,7,7,8,9] : List Int) = l ++ (7 : Int) :: (7 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_05483f7562a8 : ¬ Clean ([1,2,12,13,14] : List Int) ∧ jumps ([1,2,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0de63a663351 : ¬ Clean ([1,2,3,25,26,27,28,29,30] : List Int) ∧ jumps ([1,2,3,25,26,27,28,29,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,25,26,27,28,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_97cf6c4b56ba : ¬ Clean ([2,9,10] : List Int) ∧ jumps ([2,9,10] : List Int) = true ∧ ∃ l a b r, ([2,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_02964be85daa : ¬ Clean ([1,2,2,4,5,7] : List Int) ∧ doubled ([1,2,2,4,5,7] : List Int) = true ∧ ∃ l r, ([1,2,2,4,5,7] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_d4cac30042a6 : ¬ Clean ([4,9,10,14] : List Int) ∧ jumps ([4,9,10,14] : List Int) = true ∧ ∃ l a b r, ([4,9,10,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_278da58c81d1 : ¬ Clean ([1,2,19,20,21,22,23,24,25,26,27] : List Int) ∧ jumps ([1,2,19,20,21,22,23,24,25,26,27] : List Int) = true ∧ ∃ l a b r, ([1,2,19,20,21,22,23,24,25,26,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_34dc7b242704 : ¬ Clean ([1,2,6,8,11] : List Int) ∧ jumps ([1,2,6,8,11] : List Int) = true ∧ ∃ l a b r, ([1,2,6,8,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7a88b80e7bc3 : ¬ Clean ([14,20] : List Int) ∧ jumps ([14,20] : List Int) = true ∧ ∃ l a b r, ([14,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4e17e0c44b1c : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_253e0315e26f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_677372f94dc1 : ¬ Clean ([1,3,4,5,6,9,10,11,12,13] : List Int) ∧ jumps ([1,3,4,5,6,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bf288c839b50 : ¬ Clean ([1,2,3,4,5,6,21] : List Int) ∧ jumps ([1,2,3,4,5,6,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fb58927af6d6 : ¬ Clean ([1,2,3,4,6,7,8,9,12] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b37b5e929c50 : ¬ Clean ([5,7,9] : List Int) ∧ jumps ([5,7,9] : List Int) = true ∧ ∃ l a b r, ([5,7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_773dcb4f4b2c : ¬ Clean ([1,2,3,11] : List Int) ∧ jumps ([1,2,3,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d74ec2ddff26 : ¬ Clean ([1,2,3,4,5,13] : List Int) ∧ jumps ([1,2,3,4,5,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3ce24aa939e6 : ¬ Clean ([1,2,3,18] : List Int) ∧ jumps ([1,2,3,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1e9155e14bb0 : ¬ Clean ([1,2,3,4,30] : List Int) ∧ jumps ([1,2,3,4,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c45e18757327 : ¬ Clean ([1,2,3,4,5,34] : List Int) ∧ jumps ([1,2,3,4,5,34] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_beb62a312771 : ¬ Clean ([1,2,3,4,13,15] : List Int) ∧ jumps ([1,2,3,4,13,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,13,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d9d5e349ccb6 : ¬ Clean ([43,46,47] : List Int) ∧ jumps ([43,46,47] : List Int) = true ∧ ∃ l a b r, ([43,46,47] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1be4d8c09cbb : ¬ Clean ([1,2,57,58,59] : List Int) ∧ jumps ([1,2,57,58,59] : List Int) = true ∧ ∃ l a b r, ([1,2,57,58,59] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7e8f6b5a3094 : ¬ Clean ([1,2,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112] : List Int) ∧ jumps ([1,2,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112] : List Int) = true ∧ ∃ l a b r, ([1,2,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f9b33feed697 : ¬ Clean ([113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,135,136,137,138,139,140,141,142,143] : List Int) ∧ jumps ([113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,135,136,137,138,139,140,141,142,143] : List Int) = true ∧ ∃ l a b r, ([113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,135,136,137,138,139,140,141,142,143] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_5697fd2bf07d : ¬ Clean ([1,2,3,4,5,6,7,8,9,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) = l ++ (9 : Int) :: (9 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_d6ffa415636f : ¬ Clean ([1,4,206,207,208,209,210,211,212,213,214,215,216,217,218] : List Int) ∧ jumps ([1,4,206,207,208,209,210,211,212,213,214,215,216,217,218] : List Int) = true ∧ ∃ l a b r, ([1,4,206,207,208,209,210,211,212,213,214,215,216,217,218] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6465d75f46f4 : ¬ Clean ([254,255,256,257,258,260,261] : List Int) ∧ jumps ([254,255,256,257,258,260,261] : List Int) = true ∧ ∃ l a b r, ([254,255,256,257,258,260,261] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d9e6952bf96c : ¬ Clean ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c24a41a606ab : ¬ Clean ([1,3,4,6,7,8,9,10,11] : List Int) ∧ jumps ([1,3,4,6,7,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,3,4,6,7,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_351496a470c5 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,14,16] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,14,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,14,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c7879e1ad30f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,20] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_34d3be550c72 : ¬ Clean ([1,7,8,9] : List Int) ∧ jumps ([1,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f2aa1b8a51ab : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,18] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,14,15,16,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_78a4bd2455c1 : ¬ Clean ([1,5,6,7,8,9,10,11,12,13,14] : List Int) ∧ jumps ([1,5,6,7,8,9,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,5,6,7,8,9,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_21d5c6d548a4 : ¬ Clean ([1,2,3,4,5,6,7,7,8,8,9,9] : List Int) ∧ doubled ([1,2,3,4,5,6,7,7,8,8,9,9] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,7,8,8,9,9] : List Int) = l ++ (7 : Int) :: (7 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_65906234626d : ¬ Clean ([1,5,9] : List Int) ∧ jumps ([1,5,9] : List Int) = true ∧ ∃ l a b r, ([1,5,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_220247e08647 : ¬ Clean ([5,11] : List Int) ∧ jumps ([5,11] : List Int) = true ∧ ∃ l a b r, ([5,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1bb90278ac51 : ¬ Clean ([9,10,11,12,15] : List Int) ∧ jumps ([9,10,11,12,15] : List Int) = true ∧ ∃ l a b r, ([9,10,11,12,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c6bc69eabc92 : ¬ Clean ([1,2,3,4,6,12] : List Int) ∧ jumps ([1,2,3,4,6,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_e854a9c96bfd : ¬ Clean ([1,5,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) ∧ doubled ([1,5,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) = true ∧ ∃ l r, ([1,5,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_5b5bd97f9feb : ¬ Clean ([7,12] : List Int) ∧ jumps ([7,12] : List Int) = true ∧ ∃ l a b r, ([7,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_edcb8fd795d6 : ¬ Clean ([1,2,3,8,9,10,11] : List Int) ∧ jumps ([1,2,3,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1c560a60b7f5 : ¬ Clean ([1,2,3,7,8,9,10,11,12] : List Int) ∧ jumps ([1,2,3,7,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,7,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c1b7ca81aa62 : ¬ Clean ([1,2,19,20,21] : List Int) ∧ jumps ([1,2,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_b7cf35f9421e : ¬ Clean ([2,2,3,3] : List Int) ∧ doubled ([2,2,3,3] : List Int) = true ∧ ∃ l r, ([2,2,3,3] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_2ecc293d1491 : ¬ Clean ([1,2,3,4,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) ∧ jumps ([1,2,3,4,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_d945e7ecc784 : ¬ Clean ([1,2,3,4,4,8] : List Int) ∧ doubled ([1,2,3,4,4,8] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,8] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_80779beea4fb : ¬ Clean ([1,6,8] : List Int) ∧ jumps ([1,6,8] : List Int) = true ∧ ∃ l a b r, ([1,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_c8cd4d726537 : ¬ Clean ([1,2,5,5] : List Int) ∧ doubled ([1,2,5,5] : List Int) = true ∧ ∃ l r, ([1,2,5,5] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_5b85df64dced : ¬ Clean ([1,2,46] : List Int) ∧ jumps ([1,2,46] : List Int) = true ∧ ∃ l a b r, ([1,2,46] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d62663b08614 : ¬ Clean ([1,2,47,48,49,50,51,52] : List Int) ∧ jumps ([1,2,47,48,49,50,51,52] : List Int) = true ∧ ∃ l a b r, ([1,2,47,48,49,50,51,52] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_62a5fba150ed : ¬ Clean ([1,2,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89] : List Int) ∧ jumps ([1,2,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89] : List Int) = true ∧ ∃ l a b r, ([1,2,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d2b5970f2f8e : ¬ Clean ([1,2,3,8,11,14,15] : List Int) ∧ jumps ([1,2,3,8,11,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,8,11,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5bd06c8f672b : ¬ Clean ([1,2,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83] : List Int) ∧ jumps ([1,2,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83] : List Int) = true ∧ ∃ l a b r, ([1,2,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7437bdc02a98 : ¬ Clean ([1,2,3,4,6,8,10,11,15,19,20,21] : List Int) ∧ jumps ([1,2,3,4,6,8,10,11,15,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,8,10,11,15,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9a62bf81879d : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ceb65db70e2e : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,15,16,17,18,19] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,15,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,15,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_379505ee93c5 : ¬ Clean ([1,2,3,54] : List Int) ∧ jumps ([1,2,3,54] : List Int) = true ∧ ∃ l a b r, ([1,2,3,54] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fe412cc37387 : ¬ Clean ([1,2,3,28] : List Int) ∧ jumps ([1,2,3,28] : List Int) = true ∧ ∃ l a b r, ([1,2,3,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_7eaf95388011 : ¬ Clean ([1,2,2,3,28] : List Int) ∧ doubled ([1,2,2,3,28] : List Int) = true ∧ ∃ l r, ([1,2,2,3,28] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_d184a33a3e76 : ¬ Clean ([1,2,3,4,5,6,7,35] : List Int) ∧ jumps ([1,2,3,4,5,6,7,35] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,35] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_33185529673e : ¬ Clean ([2,4,4] : List Int) ∧ doubled ([2,4,4] : List Int) = true ∧ ∃ l r, ([2,4,4] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_61de50ea3a77 : ¬ Clean ([1,2,63,64] : List Int) ∧ jumps ([1,2,63,64] : List Int) = true ∧ ∃ l a b r, ([1,2,63,64] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0875e7e6528f : ¬ Clean ([1,2,65,66,67,68,69,70,71,72,73] : List Int) ∧ jumps ([1,2,65,66,67,68,69,70,71,72,73] : List Int) = true ∧ ∃ l a b r, ([1,2,65,66,67,68,69,70,71,72,73] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8c10b7606da4 : ¬ Clean ([1,2,10,12,13] : List Int) ∧ jumps ([1,2,10,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,10,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9e576896175d : ¬ Clean ([4,5,6,8,9,11,16,17,21,22,23] : List Int) ∧ jumps ([4,5,6,8,9,11,16,17,21,22,23] : List Int) = true ∧ ∃ l a b r, ([4,5,6,8,9,11,16,17,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_21bbc4d1d804 : ¬ Clean ([1,2,17,18,21,25,26,27,28,29,30,32,48,54,117,119] : List Int) ∧ jumps ([1,2,17,18,21,25,26,27,28,29,30,32,48,54,117,119] : List Int) = true ∧ ∃ l a b r, ([1,2,17,18,21,25,26,27,28,29,30,32,48,54,117,119] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_2528cb61d7a7 : ¬ Clean ([1,6,6,7,7,8,9] : List Int) ∧ doubled ([1,6,6,7,7,8,9] : List Int) = true ∧ ∃ l r, ([1,6,6,7,7,8,9] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_dcc85baa71e7 : ¬ Clean ([2,2,2,2,2,2] : List Int) ∧ doubled ([2,2,2,2,2,2] : List Int) = true ∧ ∃ l r, ([2,2,2,2,2,2] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_c0453efbd1cd : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,13,14] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dfa4af22cb4a : ¬ Clean ([1,4,5,6,8,9] : List Int) ∧ jumps ([1,4,5,6,8,9] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_bc934301425b : ¬ Clean ([1,2,3,4,4,6,7] : List Int) ∧ doubled ([1,2,3,4,4,6,7] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,6,7] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_d121b552dc3e : ¬ Clean ([2,2,3,11] : List Int) ∧ doubled ([2,2,3,11] : List Int) = true ∧ ∃ l r, ([2,2,3,11] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_1b12980d0851 : ¬ Clean ([1,2,3,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42] : List Int) ∧ jumps ([1,2,3,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42] : List Int) = true ∧ ∃ l a b r, ([1,2,3,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6907b57adea7 : ¬ Clean ([8,10,11] : List Int) ∧ jumps ([8,10,11] : List Int) = true ∧ ∃ l a b r, ([8,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d63fb6e72988 : ¬ Clean ([1,2,43,44] : List Int) ∧ jumps ([1,2,43,44] : List Int) = true ∧ ∃ l a b r, ([1,2,43,44] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_50922bcd50d9 : ¬ Clean ([1,2,3,45] : List Int) ∧ jumps ([1,2,3,45] : List Int) = true ∧ ∃ l a b r, ([1,2,3,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4e269be2331c : ¬ Clean ([2,5,6,7,8,9,10] : List Int) ∧ jumps ([2,5,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([2,5,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_006bb25335c2 : ¬ Clean ([1,2,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) ∧ doubled ([1,2,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_bfb1bff4335d : ¬ Clean ([1,52,53] : List Int) ∧ jumps ([1,52,53] : List Int) = true ∧ ∃ l a b r, ([1,52,53] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cdf1373c67fa : ¬ Clean ([1,54] : List Int) ∧ jumps ([1,54] : List Int) = true ∧ ∃ l a b r, ([1,54] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3b8c2238b38f : ¬ Clean ([1,55] : List Int) ∧ jumps ([1,55] : List Int) = true ∧ ∃ l a b r, ([1,55] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9eecd6dcd2b3 : ¬ Clean ([1,56] : List Int) ∧ jumps ([1,56] : List Int) = true ∧ ∃ l a b r, ([1,56] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cdf1bd1c2095 : ¬ Clean ([1,57,58] : List Int) ∧ jumps ([1,57,58] : List Int) = true ∧ ∃ l a b r, ([1,57,58] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_216f6873b2f8 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_78456742a3cb : ¬ Clean ([1,2,4,8,9,10] : List Int) ∧ jumps ([1,2,4,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,4,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_d719165fc508 : ¬ Clean ([4,4,5,6,7] : List Int) ∧ doubled ([4,4,5,6,7] : List Int) = true ∧ ∃ l r, ([4,4,5,6,7] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_c8e14ddea573 : ¬ Clean ([1,2,3,12] : List Int) ∧ jumps ([1,2,3,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d238e17c04d7 : ¬ Clean ([1,2,3,4,25] : List Int) ∧ jumps ([1,2,3,4,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_84a2af3a4f02 : ¬ Clean ([1,2,4,5,8,8] : List Int) ∧ doubled ([1,2,4,5,8,8] : List Int) = true ∧ ∃ l r, ([1,2,4,5,8,8] : List Int) = l ++ (8 : Int) :: (8 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_3cfb5da037b7 : ¬ Clean ([1,2,5,45,46,47,48,49,50,51,52,53] : List Int) ∧ jumps ([1,2,5,45,46,47,48,49,50,51,52,53] : List Int) = true ∧ ∃ l a b r, ([1,2,5,45,46,47,48,49,50,51,52,53] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_fb9c8e848947 : ¬ Clean ([1,2,3,4,4,5,7] : List Int) ∧ doubled ([1,2,3,4,4,5,7] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,5,7] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_84c224c9dbf0 : ¬ Clean ([1,9,10,11,12,13] : List Int) ∧ jumps ([1,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_b26b3f671a4e : ¬ Clean ([1,2,2,4,5,6] : List Int) ∧ doubled ([1,2,2,4,5,6] : List Int) = true ∧ ∃ l r, ([1,2,2,4,5,6] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_39e9af8908f6 : ¬ Clean ([2,3,3,5,6,7] : List Int) ∧ doubled ([2,3,3,5,6,7] : List Int) = true ∧ ∃ l r, ([2,3,3,5,6,7] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_64f71bd76ea3 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66] : List Int) = l ++ (31 : Int) :: (31 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_3e33287b7017 : ¬ Clean ([3,4,6,7] : List Int) ∧ jumps ([3,4,6,7] : List Int) = true ∧ ∃ l a b r, ([3,4,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_87c703afcbb7 : ¬ Clean ([1,2,3,4,5,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35] : List Int) ∧ doubled ([1,2,3,4,5,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_7c186e42afa0 : ¬ Clean ([1,2,3,7,8,9,10,11,12,13] : List Int) ∧ jumps ([1,2,3,7,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,7,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_903ca5d88d11 : ¬ Clean ([1,2,2,3,5,6,7,12] : List Int) ∧ doubled ([1,2,2,3,5,6,7,12] : List Int) = true ∧ ∃ l r, ([1,2,2,3,5,6,7,12] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_8802a9bcb8f1 : ¬ Clean ([1,3,4,5,6,7,9,10,11,12] : List Int) ∧ jumps ([1,3,4,5,6,7,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6d8b37dfe9cd : ¬ Clean ([1,2,4,8] : List Int) ∧ jumps ([1,2,4,8] : List Int) = true ∧ ∃ l a b r, ([1,2,4,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_81cdc7eaec93 : ¬ Clean ([1,2,3,4,5,11] : List Int) ∧ jumps ([1,2,3,4,5,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d939b2c53b20 : ¬ Clean ([1,2,3,4,5,15,16,17,18,19] : List Int) ∧ jumps ([1,2,3,4,5,15,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,15,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c31a303aec93 : ¬ Clean ([1,2,3,4,20] : List Int) ∧ jumps ([1,2,3,4,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ab8bf6344b60 : ¬ Clean ([1,2,3,4,5,6,8,9,10,11,13] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_294ff2ac8a65 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,23] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_aa4aabeb29fa : ¬ Clean ([1,2,3,4,4,4] : List Int) ∧ doubled ([1,2,3,4,4,4] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,4] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_407e5ecef1ff : ¬ Clean ([1,2,2,3,3,4,4,5,5,6,6,7,7,8,8,9,9,10,10,11,11] : List Int) ∧ doubled ([1,2,2,3,3,4,4,5,5,6,6,7,7,8,8,9,9,10,10,11,11] : List Int) = true ∧ ∃ l r, ([1,2,2,3,3,4,4,5,5,6,6,7,7,8,8,9,9,10,10,11,11] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_18a89205ab1f : ¬ Clean ([3,9,10,11,14,17,18,19,20] : List Int) ∧ jumps ([3,9,10,11,14,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([3,9,10,11,14,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ffc0d506eff3 : ¬ Clean ([1,2,17] : List Int) ∧ jumps ([1,2,17] : List Int) = true ∧ ∃ l a b r, ([1,2,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6a75985b1afb : ¬ Clean ([1,2,3,4,5,24] : List Int) ∧ jumps ([1,2,3,4,5,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0fa236e199f7 : ¬ Clean ([1,35] : List Int) ∧ jumps ([1,35] : List Int) = true ∧ ∃ l a b r, ([1,35] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ca8f138b14a4 : ¬ Clean ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_9bc3611aeb6c : ¬ Clean ([1,2,3,4,5,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) ∧ doubled ([1,2,3,4,5,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_88c37156eab8 : ¬ Clean ([1,2,3,4,5,6,22,23,24,25] : List Int) ∧ jumps ([1,2,3,4,5,6,22,23,24,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,22,23,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2c443d665388 : ¬ Clean ([1,2,3,27] : List Int) ∧ jumps ([1,2,3,27] : List Int) = true ∧ ∃ l a b r, ([1,2,3,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_778ee15ee026 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,29,30,32,33,34] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,29,30,32,33,34] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,29,30,32,33,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_a6a0433e5481 : ¬ Clean ([3,3,5] : List Int) ∧ doubled ([3,3,5] : List Int) = true ∧ ∃ l r, ([3,3,5] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_8ec450faafcb : ¬ Clean ([5,5,6] : List Int) ∧ doubled ([5,5,6] : List Int) = true ∧ ∃ l r, ([5,5,6] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_bd861e8e3829 : ¬ Clean ([1,2,7,8,9,10,11,12,13,14,15,16] : List Int) ∧ jumps ([1,2,7,8,9,10,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,7,8,9,10,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c2f12b998b5b : ¬ Clean ([1,2,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) ∧ jumps ([1,2,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) = true ∧ ∃ l a b r, ([1,2,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4203858410bc : ¬ Clean ([7,8,10] : List Int) ∧ jumps ([7,8,10] : List Int) = true ∧ ∃ l a b r, ([7,8,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4d23a615a1df : ¬ Clean ([1,2,3,4,5,8,9,37] : List Int) ∧ jumps ([1,2,3,4,5,8,9,37] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,8,9,37] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_830648ba3663 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,10,11,12,13] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,10,11,12,13] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,10,11,12,13] : List Int) = l ++ (10 : Int) :: (10 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_f7b5639b19c1 : ¬ Clean ([1,2,3,4,5,23,24] : List Int) ∧ jumps ([1,2,3,4,5,23,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c30c9e0258a0 : ¬ Clean ([1,2,3,4,5,6,7,8,16] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1463e4d2915e : ¬ Clean ([1,2,3,4,5,14,17] : List Int) ∧ jumps ([1,2,3,4,5,14,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,14,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d61a25e74d74 : ¬ Clean ([1,2,3,4,5,14,18,19] : List Int) ∧ jumps ([1,2,3,4,5,14,18,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,14,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fd7d0f0e2864 : ¬ Clean ([1,2,12,19] : List Int) ∧ jumps ([1,2,12,19] : List Int) = true ∧ ∃ l a b r, ([1,2,12,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7b3fbeb561e2 : ¬ Clean ([1,2,13,39] : List Int) ∧ jumps ([1,2,13,39] : List Int) = true ∧ ∃ l a b r, ([1,2,13,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_02ab73e3219d : ¬ Clean ([1,2,3,3,4,10] : List Int) ∧ doubled ([1,2,3,3,4,10] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,10] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_6cebcaace524 : ¬ Clean ([1,2,3,4,4,5,6,7,8,9,10,11,12,13,14,15] : List Int) ∧ doubled ([1,2,3,4,4,5,6,7,8,9,10,11,12,13,14,15] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,5,6,7,8,9,10,11,12,13,14,15] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_99e31637f254 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,16] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f4f38929b543 : ¬ Clean ([1,2,3,4,5,17,18,19,20,21,22] : List Int) ∧ jumps ([1,2,3,4,5,17,18,19,20,21,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,17,18,19,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7cce945ede88 : ¬ Clean ([1,2,3,23,24,25,26,27] : List Int) ∧ jumps ([1,2,3,23,24,25,26,27] : List Int) = true ∧ ∃ l a b r, ([1,2,3,23,24,25,26,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_76ef902370e3 : ¬ Clean ([1,2,3,4,28] : List Int) ∧ jumps ([1,2,3,4,28] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_69488fd4bffd : ¬ Clean ([1,28] : List Int) ∧ jumps ([1,28] : List Int) = true ∧ ∃ l a b r, ([1,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a02b28c405c9 : ¬ Clean ([1,2,34,35,36] : List Int) ∧ jumps ([1,2,34,35,36] : List Int) = true ∧ ∃ l a b r, ([1,2,34,35,36] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7f49c82cc43d : ¬ Clean ([1,2,3,4,5,6,37] : List Int) ∧ jumps ([1,2,3,4,5,6,37] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,37] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_839f26eb1228 : ¬ Clean ([1,2,3,4,5,6,7,8,11,12] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a63739b25f9a : ¬ Clean ([1,2,3,4,17,18] : List Int) ∧ jumps ([1,2,3,4,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bab51dfd6018 : ¬ Clean ([1,2,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54] : List Int) ∧ jumps ([1,2,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54] : List Int) = true ∧ ∃ l a b r, ([1,2,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4f7d9d345417 : ¬ Clean ([3,4,9,10] : List Int) ∧ jumps ([3,4,9,10] : List Int) = true ∧ ∃ l a b r, ([3,4,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b22337fdd8c9 : ¬ Clean ([1,2,3,9,10,11,12,13,14,15,16,17] : List Int) ∧ jumps ([1,2,3,9,10,11,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,9,10,11,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_248072f284f0 : ¬ Clean ([3,5,5,10,14] : List Int) ∧ doubled ([3,5,5,10,14] : List Int) = true ∧ ∃ l r, ([3,5,5,10,14] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_d8a98f623755 : ¬ Clean ([2,8,12,13] : List Int) ∧ jumps ([2,8,12,13] : List Int) = true ∧ ∃ l a b r, ([2,8,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e2940f6a44d3 : ¬ Clean ([1,2,3,4,16,17,18,19,20,21] : List Int) ∧ jumps ([1,2,3,4,16,17,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,16,17,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_dcf5809e5120 : ¬ Clean ([1,2,3,3,4,9] : List Int) ∧ doubled ([1,2,3,3,4,9] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,9] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_2b744fcb9159 : ¬ Clean ([1,2,2,3,3,4,5,6,7,8] : List Int) ∧ doubled ([1,2,2,3,3,4,5,6,7,8] : List Int) = true ∧ ∃ l r, ([1,2,2,3,3,4,5,6,7,8] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_dde5ec95cdaf : ¬ Clean ([1,2,2,3,3,4,5,6,7,8,9,10] : List Int) ∧ doubled ([1,2,2,3,3,4,5,6,7,8,9,10] : List Int) = true ∧ ∃ l r, ([1,2,2,3,3,4,5,6,7,8,9,10] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_12a9ab04a715 : ¬ Clean ([3,3,4,5,6] : List Int) ∧ doubled ([3,3,4,5,6] : List Int) = true ∧ ∃ l r, ([3,3,4,5,6] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_8ab1e8f531ed : ¬ Clean ([1,4,14,15] : List Int) ∧ jumps ([1,4,14,15] : List Int) = true ∧ ∃ l a b r, ([1,4,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ef573e94db79 : ¬ Clean ([1,2,3,4,5,6,7,31] : List Int) ∧ jumps ([1,2,3,4,5,6,7,31] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ae3f23b730a7 : ¬ Clean ([1,6,8,9] : List Int) ∧ jumps ([1,6,8,9] : List Int) = true ∧ ∃ l a b r, ([1,6,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_7cee463bdb5e : ¬ Clean ([1,2,2,7,9] : List Int) ∧ doubled ([1,2,2,7,9] : List Int) = true ∧ ∃ l r, ([1,2,2,7,9] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_7e50a2b73796 : ¬ Clean ([3,5,8] : List Int) ∧ jumps ([3,5,8] : List Int) = true ∧ ∃ l a b r, ([3,5,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_39c95f7f4abc : ¬ Clean ([1,2,3,4,5,6,6,7,7,8,9] : List Int) ∧ doubled ([1,2,3,4,5,6,6,7,7,8,9] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,6,7,7,8,9] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_05469c65d4a4 : ¬ Clean ([1,2,2,3,4,5,6,6,7,7,8,9,10,11,12,13,14,15] : List Int) ∧ doubled ([1,2,2,3,4,5,6,6,7,7,8,9,10,11,12,13,14,15] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6,6,7,7,8,9,10,11,12,13,14,15] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_2ae72f7cd560 : ¬ Clean ([1,2,3,5,8,9] : List Int) ∧ jumps ([1,2,3,5,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_21ac9fc0f875 : ¬ Clean ([3,5,7,8,9] : List Int) ∧ jumps ([3,5,7,8,9] : List Int) = true ∧ ∃ l a b r, ([3,5,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_4d4696ba9c17 : ¬ Clean ([1,2,2,3,4,8] : List Int) ∧ doubled ([1,2,2,3,4,8] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,8] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_05230a653f8d : ¬ Clean ([1,4,7,10,11,16,20,21,22,23,24] : List Int) ∧ jumps ([1,4,7,10,11,16,20,21,22,23,24] : List Int) = true ∧ ∃ l a b r, ([1,4,7,10,11,16,20,21,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9b9cf4fd8d16 : ¬ Clean ([2,3,6,7,8,9,10] : List Int) ∧ jumps ([2,3,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([2,3,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c88a26fe7453 : ¬ Clean ([1,2,3,4,34,35,36,37,38,39,40] : List Int) ∧ jumps ([1,2,3,4,34,35,36,37,38,39,40] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,34,35,36,37,38,39,40] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fb608e1f5c90 : ¬ Clean ([3,6,8,10] : List Int) ∧ jumps ([3,6,8,10] : List Int) = true ∧ ∃ l a b r, ([3,6,8,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4d95c7d3a7b7 : ¬ Clean ([1,2,7,14] : List Int) ∧ jumps ([1,2,7,14] : List Int) = true ∧ ∃ l a b r, ([1,2,7,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0d97711f9563 : ¬ Clean ([4,5,7] : List Int) ∧ jumps ([4,5,7] : List Int) = true ∧ ∃ l a b r, ([4,5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2faed720f396 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,13,14] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_30b91627a56c : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_930b4b89bbb4 : ¬ Clean ([1,2,3,4,5,6,7,8,9,14] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3ef459a64129 : ¬ Clean ([6,10,11] : List Int) ∧ jumps ([6,10,11] : List Int) = true ∧ ∃ l a b r, ([6,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5dab667f5d9e : ¬ Clean ([7,15] : List Int) ∧ jumps ([7,15] : List Int) = true ∧ ∃ l a b r, ([7,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_db2c2416cd09 : ¬ Clean ([1,3,5,7,9,11,13,15,17,19,21] : List Int) ∧ jumps ([1,3,5,7,9,11,13,15,17,19,21] : List Int) = true ∧ ∃ l a b r, ([1,3,5,7,9,11,13,15,17,19,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f52587a418f0 : ¬ Clean ([1,2,3,4,10,11,12] : List Int) ∧ jumps ([1,2,3,4,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fbb987923884 : ¬ Clean ([11,16,34,42,48] : List Int) ∧ jumps ([11,16,34,42,48] : List Int) = true ∧ ∃ l a b r, ([11,16,34,42,48] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9e4bc145cf5e : ¬ Clean ([1,2,9,10,11,12,13,14] : List Int) ∧ jumps ([1,2,9,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,9,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2611918969a5 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,14,15] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fb47e35e09bc : ¬ Clean ([1,2,3,4,566] : List Int) ∧ jumps ([1,2,3,4,566] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,566] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_32705f3c4a36 : ¬ Clean ([2,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) ∧ doubled ([2,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) = true ∧ ∃ l r, ([2,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_c4a04aa63400 : ¬ Clean ([2,6,7,8,15] : List Int) ∧ jumps ([2,6,7,8,15] : List Int) = true ∧ ∃ l a b r, ([2,6,7,8,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f95b31cb772d : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,20] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e01cc4a56f0e : ¬ Clean ([1,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73] : List Int) ∧ jumps ([1,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73] : List Int) = true ∧ ∃ l a b r, ([1,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_fc26d13be4b1 : ¬ Clean ([1,2,3,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) ∧ doubled ([1,2,3,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_4ea00495a5ba : ¬ Clean ([1,2,3,4,5,7,11,12,13,14,15] : List Int) ∧ jumps ([1,2,3,4,5,7,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_abdec3427d88 : ¬ Clean ([11,12,18] : List Int) ∧ jumps ([11,12,18] : List Int) = true ∧ ∃ l a b r, ([11,12,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_918230735f14 : ¬ Clean ([2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2] : List Int) ∧ doubled ([2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2] : List Int) = true ∧ ∃ l r, ([2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_e30bb5e06fab : ¬ Clean ([1,2,3,4,5,6,25] : List Int) ∧ jumps ([1,2,3,4,5,6,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2123c4a090aa : ¬ Clean ([1,2,3,4,5,26] : List Int) ∧ jumps ([1,2,3,4,5,26] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b7d7e66f58c6 : ¬ Clean ([1,2,3,4,5,28] : List Int) ∧ jumps ([1,2,3,4,5,28] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7c4c4326c8eb : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,39,40,41,42,43,44,45] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,39,40,41,42,43,44,45] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,39,40,41,42,43,44,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0eb9e2877bbe : ¬ Clean ([1,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69] : List Int) ∧ jumps ([1,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69] : List Int) = true ∧ ∃ l a b r, ([1,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f373562c43e5 : ¬ Clean ([1,2,16,17,18,19,20,21,22] : List Int) ∧ jumps ([1,2,16,17,18,19,20,21,22] : List Int) = true ∧ ∃ l a b r, ([1,2,16,17,18,19,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0a169ab7c630 : ¬ Clean ([3,6,7] : List Int) ∧ jumps ([3,6,7] : List Int) = true ∧ ∃ l a b r, ([3,6,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b7c84fda82ec : ¬ Clean ([1,45,46,47,48,49,50,51,52,53] : List Int) ∧ jumps ([1,45,46,47,48,49,50,51,52,53] : List Int) = true ∧ ∃ l a b r, ([1,45,46,47,48,49,50,51,52,53] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_421919a2a617 : ¬ Clean ([1,2,3,12,13,14] : List Int) ∧ jumps ([1,2,3,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9e748751c937 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2cb979da5eee : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,22] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_77ed00774e0d : ¬ Clean ([2,9,14] : List Int) ∧ jumps ([2,9,14] : List Int) = true ∧ ∃ l a b r, ([2,9,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f1a8cb8b4046 : ¬ Clean ([1,2,3,5,8,9,10] : List Int) ∧ jumps ([1,2,3,5,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_9937ecbdd489 : ¬ Clean ([1,2,3,4,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) ∧ doubled ([1,2,3,4,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_147d1d600669 : ¬ Clean ([1,3,8,8] : List Int) ∧ doubled ([1,3,8,8] : List Int) = true ∧ ∃ l r, ([1,3,8,8] : List Int) = l ++ (8 : Int) :: (8 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_78c86a16ba87 : ¬ Clean ([1,6,7,11] : List Int) ∧ jumps ([1,6,7,11] : List Int) = true ∧ ∃ l a b r, ([1,6,7,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f6bd413f1f31 : ¬ Clean ([13,14,15,16,17,18,19,21,22,23,24,25,26,28,29,30] : List Int) ∧ jumps ([13,14,15,16,17,18,19,21,22,23,24,25,26,28,29,30] : List Int) = true ∧ ∃ l a b r, ([13,14,15,16,17,18,19,21,22,23,24,25,26,28,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_21b6aae86a1c : ¬ Clean ([1,2,5,6,7,8,10,11,13,15] : List Int) ∧ jumps ([1,2,5,6,7,8,10,11,13,15] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,8,10,11,13,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_59f6ba44c05b : ¬ Clean ([1,2,3,4,8,9,10,11,12] : List Int) ∧ jumps ([1,2,3,4,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_366aa7afbaeb : ¬ Clean ([1,2,3,4,5,6,6,7,8,9,10,11,12] : List Int) ∧ doubled ([1,2,3,4,5,6,6,7,8,9,10,11,12] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,6,7,8,9,10,11,12] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_c3105c1806a5 : ¬ Clean ([1,2,3,4,5,6,7,8,20,21,22] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,20,21,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_96b2790c4c13 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,15,16,17,18] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_b83d74b61065 : ¬ Clean ([2,3,4,4,9,10,11] : List Int) ∧ doubled ([2,3,4,4,9,10,11] : List Int) = true ∧ ∃ l r, ([2,3,4,4,9,10,11] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_186356d2555a : ¬ Clean ([15,17,20] : List Int) ∧ jumps ([15,17,20] : List Int) = true ∧ ∃ l a b r, ([15,17,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e36e575dc6b9 : ¬ Clean ([1,2,3,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56] : List Int) ∧ jumps ([1,2,3,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56] : List Int) = true ∧ ∃ l a b r, ([1,2,3,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7106def0e151 : ¬ Clean ([1,2,10,11,12,13,14,15,16] : List Int) ∧ jumps ([1,2,10,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,10,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4c1085270f42 : ¬ Clean ([4,6,8] : List Int) ∧ jumps ([4,6,8] : List Int) = true ∧ ∃ l a b r, ([4,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_035ed042e50e : ¬ Clean ([6,11] : List Int) ∧ jumps ([6,11] : List Int) = true ∧ ∃ l a b r, ([6,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4e4803a24d38 : ¬ Clean ([1,5,8,16] : List Int) ∧ jumps ([1,5,8,16] : List Int) = true ∧ ∃ l a b r, ([1,5,8,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_df41c06b55e1 : ¬ Clean ([1,3,5,6,7,8,9,10] : List Int) ∧ jumps ([1,3,5,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,3,5,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_e571576dfdab : ¬ Clean ([1,2,3,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41] : List Int) ∧ doubled ([1,2,3,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_5e8873d14f41 : ¬ Clean ([1,2,3,3,4,8] : List Int) ∧ doubled ([1,2,3,3,4,8] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,8] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_98fd373e0309 : ¬ Clean ([10,11,13] : List Int) ∧ jumps ([10,11,13] : List Int) = true ∧ ∃ l a b r, ([10,11,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5e3e8edc14ed : ¬ Clean ([2,3,4,5,6,19,20,21,22,23,24,25,26,27,31] : List Int) ∧ jumps ([2,3,4,5,6,19,20,21,22,23,24,25,26,27,31] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,6,19,20,21,22,23,24,25,26,27,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_71c2e845876d : ¬ Clean ([1,2,3,4,5,8,9,10,11] : List Int) ∧ jumps ([1,2,3,4,5,8,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,8,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5e58c30ba11f : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,29,30,31,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_9ec7c238b1fb : ¬ Clean ([1,2,2,3,7,8] : List Int) ∧ doubled ([1,2,2,3,7,8] : List Int) = true ∧ ∃ l r, ([1,2,2,3,7,8] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_800089c22b66 : ¬ Clean ([10,19] : List Int) ∧ jumps ([10,19] : List Int) = true ∧ ∃ l a b r, ([10,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_80b80b3ccda0 : ¬ Clean ([1,2,2,3,3,4,5,5,6,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) ∧ doubled ([1,2,2,3,3,4,5,5,6,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) = true ∧ ∃ l r, ([1,2,2,3,3,4,5,5,6,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_f0b6da5f3fcf : ¬ Clean ([1,2,3,10,12,13,14,15] : List Int) ∧ jumps ([1,2,3,10,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,10,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3f6385058bf3 : ¬ Clean ([1,2,3,4,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38] : List Int) ∧ jumps ([1,2,3,4,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c09fb32f558f : ¬ Clean ([2,3,19] : List Int) ∧ jumps ([2,3,19] : List Int) = true ∧ ∃ l a b r, ([2,3,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2f1618bc75cf : ¬ Clean ([3,7,25] : List Int) ∧ jumps ([3,7,25] : List Int) = true ∧ ∃ l a b r, ([3,7,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_389406fc79f8 : ¬ Clean ([1,2,3,3,4,5,6,7,8,9] : List Int) ∧ doubled ([1,2,3,3,4,5,6,7,8,9] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,5,6,7,8,9] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_a42c5778130b : ¬ Clean ([20,22,232,234] : List Int) ∧ jumps ([20,22,232,234] : List Int) = true ∧ ∃ l a b r, ([20,22,232,234] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_20775886daf9 : ¬ Clean ([1,2,3,14] : List Int) ∧ jumps ([1,2,3,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_756eaa4b2b51 : ¬ Clean ([1,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,23,24,26,28,30,31,33,34,35,37,38] : List Int) ∧ jumps ([1,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,23,24,26,28,30,31,33,34,35,37,38] : List Int) = true ∧ ∃ l a b r, ([1,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,21,23,24,26,28,30,31,33,34,35,37,38] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_73cc7197a19a : ¬ Clean ([1,2,3,4,13] : List Int) ∧ jumps ([1,2,3,4,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0860bddb723c : ¬ Clean ([1,2,14,15,16] : List Int) ∧ jumps ([1,2,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b1e5dc9d5aaa : ¬ Clean ([1,2,3,4,5,15] : List Int) ∧ jumps ([1,2,3,4,5,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b07142c1a244 : ¬ Clean ([1,2,3,4,5,6,7,8,38] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,38] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,38] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ae190abe0217 : ¬ Clean ([1,2,3,50] : List Int) ∧ jumps ([1,2,3,50] : List Int) = true ∧ ∃ l a b r, ([1,2,3,50] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_aac8cef3ceac : ¬ Clean ([1,3,12] : List Int) ∧ jumps ([1,3,12] : List Int) = true ∧ ∃ l a b r, ([1,3,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_82057abf280b : ¬ Clean ([1,53] : List Int) ∧ jumps ([1,53] : List Int) = true ∧ ∃ l a b r, ([1,53] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_d6dc9b2d283d : ¬ Clean ([2,2,2,2,3,4] : List Int) ∧ doubled ([2,2,2,2,3,4] : List Int) = true ∧ ∃ l r, ([2,2,2,2,3,4] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_8cc812857223 : ¬ Clean ([1,2,8,9,10,11,12,13,14,15,16,17,18] : List Int) ∧ jumps ([1,2,8,9,10,11,12,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,8,9,10,11,12,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bb03a1e0a815 : ¬ Clean ([1,2,3,4,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) ∧ jumps ([1,2,3,4,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a59d4ffea709 : ¬ Clean ([3,8,14] : List Int) ∧ jumps ([3,8,14] : List Int) = true ∧ ∃ l a b r, ([3,8,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_81961feb7495 : ¬ Clean ([1,2,3,4,22,23,24,25,26,27,28,29,30] : List Int) ∧ jumps ([1,2,3,4,22,23,24,25,26,27,28,29,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,22,23,24,25,26,27,28,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_54935049f0cf : ¬ Clean ([7,10,12] : List Int) ∧ jumps ([7,10,12] : List Int) = true ∧ ∃ l a b r, ([7,10,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_420b2d6d9578 : ¬ Clean ([10,11,14] : List Int) ∧ jumps ([10,11,14] : List Int) = true ∧ ∃ l a b r, ([10,11,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6c3065747173 : ¬ Clean ([1,3,5,8] : List Int) ∧ jumps ([1,3,5,8] : List Int) = true ∧ ∃ l a b r, ([1,3,5,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_497905d85a48 : ¬ Clean ([1,3,7,8,9,13] : List Int) ∧ jumps ([1,3,7,8,9,13] : List Int) = true ∧ ∃ l a b r, ([1,3,7,8,9,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8f967cf74162 : ¬ Clean ([1,2,9,11] : List Int) ∧ jumps ([1,2,9,11] : List Int) = true ∧ ∃ l a b r, ([1,2,9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_add49b6b249d : ¬ Clean ([1,2,3,3,5,11] : List Int) ∧ doubled ([1,2,3,3,5,11] : List Int) = true ∧ ∃ l r, ([1,2,3,3,5,11] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_c18e48d43cef : ¬ Clean ([1,2,3,3,4,7] : List Int) ∧ doubled ([1,2,3,3,4,7] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,7] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_0e258e0c1966 : ¬ Clean ([4,4,6,7] : List Int) ∧ doubled ([4,4,6,7] : List Int) = true ∧ ∃ l r, ([4,4,6,7] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_0438a88e0222 : ¬ Clean ([4,13] : List Int) ∧ jumps ([4,13] : List Int) = true ∧ ∃ l a b r, ([4,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_06930a269117 : ¬ Clean ([40,41,42,43,49,58] : List Int) ∧ jumps ([40,41,42,43,49,58] : List Int) = true ∧ ∃ l a b r, ([40,41,42,43,49,58] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2faeac643168 : ¬ Clean ([10,13] : List Int) ∧ jumps ([10,13] : List Int) = true ∧ ∃ l a b r, ([10,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2aa7675c8dd0 : ¬ Clean ([5,10,11] : List Int) ∧ jumps ([5,10,11] : List Int) = true ∧ ∃ l a b r, ([5,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_51ad124b5aad : ¬ Clean ([3,10,11,12] : List Int) ∧ jumps ([3,10,11,12] : List Int) = true ∧ ∃ l a b r, ([3,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1b7295e2db59 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5318724709c7 : ¬ Clean ([3,4,6,7,8,10,12,13,17,23,25,29] : List Int) ∧ jumps ([3,4,6,7,8,10,12,13,17,23,25,29] : List Int) = true ∧ ∃ l a b r, ([3,4,6,7,8,10,12,13,17,23,25,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_a298676e824e : ¬ Clean ([1,2,3,3,4,6] : List Int) ∧ doubled ([1,2,3,3,4,6] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,6] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_a2007040d43e : ¬ Clean ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0e16bcb080d2 : ¬ Clean ([1,6,7,10,14] : List Int) ∧ jumps ([1,6,7,10,14] : List Int) = true ∧ ∃ l a b r, ([1,6,7,10,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dda59170e1f9 : ¬ Clean ([1,2,3,5,6,8] : List Int) ∧ jumps ([1,2,3,5,6,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cc840afc5dee : ¬ Clean ([1,2,66,67,68,69,70,71,72,73] : List Int) ∧ jumps ([1,2,66,67,68,69,70,71,72,73] : List Int) = true ∧ ∃ l a b r, ([1,2,66,67,68,69,70,71,72,73] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e8499fed2dc4 : ¬ Clean ([1,3,80,81] : List Int) ∧ jumps ([1,3,80,81] : List Int) = true ∧ ∃ l a b r, ([1,3,80,81] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_95d8a6ba4e6e : ¬ Clean ([1,2,3,4,6,10,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29,30] : List Int) ∧ jumps ([1,2,3,4,6,10,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,10,12,13,14,15,16,17,18,19,21,22,23,24,25,26,27,28,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_12f6ffbb78f0 : ¬ Clean ([26,27,28,32] : List Int) ∧ jumps ([26,27,28,32] : List Int) = true ∧ ∃ l a b r, ([26,27,28,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_52182c354485 : ¬ Clean ([1,3,11,12,13,14,15,16] : List Int) ∧ jumps ([1,3,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,3,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3d0b1f19ac09 : ¬ Clean ([1,29,32,33,35,36,37] : List Int) ∧ jumps ([1,29,32,33,35,36,37] : List Int) = true ∧ ∃ l a b r, ([1,29,32,33,35,36,37] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_17906efa156f : ¬ Clean ([1,2,57,61] : List Int) ∧ jumps ([1,2,57,61] : List Int) = true ∧ ∃ l a b r, ([1,2,57,61] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3b26b32f448b : ¬ Clean ([1,6,7,8,9] : List Int) ∧ jumps ([1,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ad2c430f6074 : ¬ Clean ([1,9,13] : List Int) ∧ jumps ([1,9,13] : List Int) = true ∧ ∃ l a b r, ([1,9,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_32827c3e0779 : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0b2cdc66f9f1 : ¬ Clean ([11,14] : List Int) ∧ jumps ([11,14] : List Int) = true ∧ ∃ l a b r, ([11,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9ab41166afd3 : ¬ Clean ([1,2,3,4,5,6,9,10,11,12,13,14,15,16,17] : List Int) ∧ jumps ([1,2,3,4,5,6,9,10,11,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,9,10,11,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_807c04619824 : ¬ Clean ([1,2,3,599] : List Int) ∧ jumps ([1,2,3,599] : List Int) = true ∧ ∃ l a b r, ([1,2,3,599] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8972807b2628 : ¬ Clean ([1,2,3,4,5,600] : List Int) ∧ jumps ([1,2,3,4,5,600] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,600] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1827c0b4c8b1 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,601] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,601] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,601] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7a5d3ac067b6 : ¬ Clean ([1,4,15,16] : List Int) ∧ jumps ([1,4,15,16] : List Int) = true ∧ ∃ l a b r, ([1,4,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9fcc26e2114d : ¬ Clean ([3,6,8,9] : List Int) ∧ jumps ([3,6,8,9] : List Int) = true ∧ ∃ l a b r, ([3,6,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_42f42b946291 : ¬ Clean ([1,2,3,4,602] : List Int) ∧ jumps ([1,2,3,4,602] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,602] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ba140a90d51e : ¬ Clean ([1,2,355] : List Int) ∧ jumps ([1,2,355] : List Int) = true ∧ ∃ l a b r, ([1,2,355] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_818531740b6a : ¬ Clean ([1,7,8,9,10] : List Int) ∧ jumps ([1,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f507c71a8cdc : ¬ Clean ([3,4,6,7,8,9,10,11,12,13,14,15] : List Int) ∧ jumps ([3,4,6,7,8,9,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([3,4,6,7,8,9,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_814fcc388a80 : ¬ Clean ([3,4,12,14,15,16,17,18] : List Int) ∧ jumps ([3,4,12,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([3,4,12,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_e06c07b0ab87 : ¬ Clean ([4,4,5] : List Int) ∧ doubled ([4,4,5] : List Int) = true ∧ ∃ l r, ([4,4,5] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_3d47e7fe4c2d : ¬ Clean ([1,2,3,4,5,6,7,8,9,12,13,14,15] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4cf4a0981970 : ¬ Clean ([2,3,4,5,7,9] : List Int) ∧ jumps ([2,3,4,5,7,9] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_da545abbc679 : ¬ Clean ([2,2,2,2,2,2,2,2,3] : List Int) ∧ doubled ([2,2,2,2,2,2,2,2,3] : List Int) = true ∧ ∃ l r, ([2,2,2,2,2,2,2,2,3] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_b90cf1115629 : ¬ Clean ([1,2,3,4,5,6,6,7,7] : List Int) ∧ doubled ([1,2,3,4,5,6,6,7,7] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,6,7,7] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_ad594a28cac4 : ¬ Clean ([1,4,5,8] : List Int) ∧ jumps ([1,4,5,8] : List Int) = true ∧ ∃ l a b r, ([1,4,5,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_a01a39d4c621 : ¬ Clean ([1,3,4,4,5,6,6,7] : List Int) ∧ doubled ([1,3,4,4,5,6,6,7] : List Int) = true ∧ ∃ l r, ([1,3,4,4,5,6,6,7] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_5c5f91a4d163 : ¬ Clean ([1,4,351] : List Int) ∧ jumps ([1,4,351] : List Int) = true ∧ ∃ l a b r, ([1,4,351] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_0d6f5fa06b26 : ¬ Clean ([1,2,3,3,7] : List Int) ∧ doubled ([1,2,3,3,7] : List Int) = true ∧ ∃ l r, ([1,2,3,3,7] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_ee0c12cff22e : ¬ Clean ([3,22,23] : List Int) ∧ jumps ([3,22,23] : List Int) = true ∧ ∃ l a b r, ([3,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8642dc36e527 : ¬ Clean ([1,4,13,15] : List Int) ∧ jumps ([1,4,13,15] : List Int) = true ∧ ∃ l a b r, ([1,4,13,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bcf36f2203d2 : ¬ Clean ([1,2,4,5,24] : List Int) ∧ jumps ([1,2,4,5,24] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_30c6770968d3 : ¬ Clean ([1,2,2,3,4,4,5,5,6,7] : List Int) ∧ doubled ([1,2,2,3,4,4,5,5,6,7] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,4,5,5,6,7] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_68e7e3844d90 : ¬ Clean ([3,5,7] : List Int) ∧ jumps ([3,5,7] : List Int) = true ∧ ∃ l a b r, ([3,5,7] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9358f4b7f729 : ¬ Clean ([1,2,3,4,5,9,10,11,12,13,14,15] : List Int) ∧ jumps ([1,2,3,4,5,9,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,9,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5c1760a8cd87 : ¬ Clean ([1,2,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) ∧ jumps ([1,2,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,10,11,12,13,14,15,16,17,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_af7538bb60bc : ¬ Clean ([1,2,2,3,3,4,5,6,7,8,9,10,11,12] : List Int) ∧ doubled ([1,2,2,3,3,4,5,6,7,8,9,10,11,12] : List Int) = true ∧ ∃ l r, ([1,2,2,3,3,4,5,6,7,8,9,10,11,12] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_f9e0aec95a35 : ¬ Clean ([2,2,2,2,2,3] : List Int) ∧ doubled ([2,2,2,2,2,3] : List Int) = true ∧ ∃ l r, ([2,2,2,2,2,3] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_b0a560f441cd : ¬ Clean ([1,2,3,8,9,10,11,12,13] : List Int) ∧ jumps ([1,2,3,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5ae62cbbc219 : ¬ Clean ([1,2,3,4,5,14,15,16] : List Int) ∧ jumps ([1,2,3,4,5,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9d261511402a : ¬ Clean ([1,22,24,25,28] : List Int) ∧ jumps ([1,22,24,25,28] : List Int) = true ∧ ∃ l a b r, ([1,22,24,25,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9ea2f5fe2a74 : ¬ Clean ([1,2,3,11,12,13,14,15,16] : List Int) ∧ jumps ([1,2,3,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9bd132af09d8 : ¬ Clean ([1,2,3,4,5,17] : List Int) ∧ jumps ([1,2,3,4,5,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e11e51b6472b : ¬ Clean ([1,2,3,4,5,6,7,8,9,18,19,20,21,22,23,24,25,26] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,18,19,20,21,22,23,24,25,26] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,18,19,20,21,22,23,24,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2951add7000b : ¬ Clean ([1,2,3,14,21] : List Int) ∧ jumps ([1,2,3,14,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,14,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_05c483dd18d2 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,19,20,21,22,23,24] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,19,20,21,22,23,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,19,20,21,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_efbc224c5cf3 : ¬ Clean ([8,25,31] : List Int) ∧ jumps ([8,25,31] : List Int) = true ∧ ∃ l a b r, ([8,25,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_442a4d7449cb : ¬ Clean ([1,2,39,40,41,42,43,44,45,46] : List Int) ∧ jumps ([1,2,39,40,41,42,43,44,45,46] : List Int) = true ∧ ∃ l a b r, ([1,2,39,40,41,42,43,44,45,46] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d537195cad4f : ¬ Clean ([1,2,3,4,5,6,7,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53] : List Int) ∧ jumps ([1,2,3,4,5,6,7,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_f017b6556ddb : ¬ Clean ([2,2,4,5,8,9] : List Int) ∧ doubled ([2,2,4,5,8,9] : List Int) = true ∧ ∃ l r, ([2,2,4,5,8,9] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_bd6d68a79962 : ¬ Clean ([1,2,3,4,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) ∧ jumps ([1,2,3,4,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_767914175a71 : ¬ Clean ([1,2,3,9,30] : List Int) ∧ jumps ([1,2,3,9,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,9,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fc37807ac036 : ¬ Clean ([1,2,3,4,5,6,8,9,10,11,12,13,14,16,17,18] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,10,11,12,13,14,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,10,11,12,13,14,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b651a0536ed0 : ¬ Clean ([1,2,3,4,19,20,21,22,23,24,25,26,27,28] : List Int) ∧ jumps ([1,2,3,4,19,20,21,22,23,24,25,26,27,28] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,19,20,21,22,23,24,25,26,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_da5a364540b2 : ¬ Clean ([1,2,3,4,5,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) ∧ jumps ([1,2,3,4,5,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b7bb3cd15a86 : ¬ Clean ([1,2,3,4,5,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182] : List Int) ∧ jumps ([1,2,3,4,5,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ea57a149ee88 : ¬ Clean ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0e9280ea1d3f : ¬ Clean ([1,2,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,36,38,39,40,41,42,43,44,47,48,52,53,54,55,56] : List Int) ∧ jumps ([1,2,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,36,38,39,40,41,42,43,44,47,48,52,53,54,55,56] : List Int) = true ∧ ∃ l a b r, ([1,2,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,36,38,39,40,41,42,43,44,47,48,52,53,54,55,56] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c7186a92b118 : ¬ Clean ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_df9c0c569632 : ¬ Clean ([1,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) ∧ jumps ([1,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3f664640672a : ¬ Clean ([1,3,4,7,8,9,10,11,18,20,23,25] : List Int) ∧ jumps ([1,3,4,7,8,9,10,11,18,20,23,25] : List Int) = true ∧ ∃ l a b r, ([1,3,4,7,8,9,10,11,18,20,23,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_f1a34343512e : ¬ Clean ([1,2,3,4,5,6,6,6] : List Int) ∧ doubled ([1,2,3,4,5,6,6,6] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,6,6] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_249927cc89d6 : ¬ Clean ([2,2,2,3,3,4] : List Int) ∧ doubled ([2,2,2,3,3,4] : List Int) = true ∧ ∃ l r, ([2,2,2,3,3,4] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_811efec7989c : ¬ Clean ([3,7,8,16,20] : List Int) ∧ jumps ([3,7,8,16,20] : List Int) = true ∧ ∃ l a b r, ([3,7,8,16,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_877142c1101d : ¬ Clean ([1,5,6,7,8,10,11,12,13,20] : List Int) ∧ jumps ([1,5,6,7,8,10,11,12,13,20] : List Int) = true ∧ ∃ l a b r, ([1,5,6,7,8,10,11,12,13,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_76307c5f5f75 : ¬ Clean ([1,4,4,11] : List Int) ∧ doubled ([1,4,4,11] : List Int) = true ∧ ∃ l r, ([1,4,4,11] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_2953168bc08c : ¬ Clean ([1,5,6,7,8,10,11,13,20] : List Int) ∧ jumps ([1,5,6,7,8,10,11,13,20] : List Int) = true ∧ ∃ l a b r, ([1,5,6,7,8,10,11,13,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1da9a6faa4f9 : ¬ Clean ([1,4,7,8] : List Int) ∧ jumps ([1,4,7,8] : List Int) = true ∧ ∃ l a b r, ([1,4,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_157bd5fe476c : ¬ Clean ([1,2,3,8,9,10] : List Int) ∧ jumps ([1,2,3,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d8a308943593 : ¬ Clean ([1,2,3,4,33] : List Int) ∧ jumps ([1,2,3,4,33] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d7dce44ef765 : ¬ Clean ([1,2,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) ∧ jumps ([1,2,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) = true ∧ ∃ l a b r, ([1,2,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5a369f757112 : ¬ Clean ([1,31] : List Int) ∧ jumps ([1,31] : List Int) = true ∧ ∃ l a b r, ([1,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7a24d3fe9924 : ¬ Clean ([1,32] : List Int) ∧ jumps ([1,32] : List Int) = true ∧ ∃ l a b r, ([1,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_141e9b2ad650 : ¬ Clean ([1,34] : List Int) ∧ jumps ([1,34] : List Int) = true ∧ ∃ l a b r, ([1,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_56fdbb820233 : ¬ Clean ([1,2,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) ∧ jumps ([1,2,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) = true ∧ ∃ l a b r, ([1,2,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2217fec65fee : ¬ Clean ([1,2,3,4,8,10] : List Int) ∧ jumps ([1,2,3,4,8,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,8,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f806766818ef : ¬ Clean ([1,2,3,5,11,21,22] : List Int) ∧ jumps ([1,2,3,5,11,21,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,11,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_882abc6bcb21 : ¬ Clean ([1,2,3,5,6,8,9,11,12,13,16] : List Int) ∧ jumps ([1,2,3,5,6,8,9,11,12,13,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,8,9,11,12,13,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_12ad0b44a54f : ¬ Clean ([4,5,6,7,14] : List Int) ∧ jumps ([4,5,6,7,14] : List Int) = true ∧ ∃ l a b r, ([4,5,6,7,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b5d1f1a1c2cc : ¬ Clean ([1,2,3,4,5,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) ∧ jumps ([1,2,3,4,5,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_82b5dc25f31b : ¬ Clean ([1,2,3,13] : List Int) ∧ jumps ([1,2,3,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9aab7f4c5ab3 : ¬ Clean ([2,7,8] : List Int) ∧ jumps ([2,7,8] : List Int) = true ∧ ∃ l a b r, ([2,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f53d2ee024bd : ¬ Clean ([1,2,3,4,5,6,7,8,20] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9d32918b0d0f : ¬ Clean ([1,2,3,4,16,17,18,19,20,21,22] : List Int) ∧ jumps ([1,2,3,4,16,17,18,19,20,21,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,16,17,18,19,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_299fda14e303 : ¬ Clean ([1,3,6,10] : List Int) ∧ jumps ([1,3,6,10] : List Int) = true ∧ ∃ l a b r, ([1,3,6,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_d41448152766 : ¬ Clean ([1,2,3,4,5,6,7,7,8,9,10,11,12,13,14,15,16,17] : List Int) ∧ doubled ([1,2,3,4,5,6,7,7,8,9,10,11,12,13,14,15,16,17] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,7,8,9,10,11,12,13,14,15,16,17] : List Int) = l ++ (7 : Int) :: (7 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_e9d58244bae2 : ¬ Clean ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5e39262da237 : ¬ Clean ([1,2,48] : List Int) ∧ jumps ([1,2,48] : List Int) = true ∧ ∃ l a b r, ([1,2,48] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c0b915aed1e5 : ¬ Clean ([1,3,4,5,6,7,11,12] : List Int) ∧ jumps ([1,3,4,5,6,7,11,12] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_88cc0328fd57 : ¬ Clean ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) ∧ jumps ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_678a3e858f38 : ¬ Clean ([1,2,2,5,8,9] : List Int) ∧ doubled ([1,2,2,5,8,9] : List Int) = true ∧ ∃ l r, ([1,2,2,5,8,9] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_f6e3160dd4c8 : ¬ Clean ([1,2,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) ∧ doubled ([1,2,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_9ed65232eff3 : ¬ Clean ([1,8,9,10,12,19,21,22,23] : List Int) ∧ jumps ([1,8,9,10,12,19,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,8,9,10,12,19,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_cf7859924f22 : ¬ Clean ([1,2,4,5,6,7,7,8,9] : List Int) ∧ doubled ([1,2,4,5,6,7,7,8,9] : List Int) = true ∧ ∃ l r, ([1,2,4,5,6,7,7,8,9] : List Int) = l ++ (7 : Int) :: (7 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_c7ef919ac9e5 : ¬ Clean ([1,2,2,2,2,3,4] : List Int) ∧ doubled ([1,2,2,2,2,3,4] : List Int) = true ∧ ∃ l r, ([1,2,2,2,2,3,4] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_c6e6cca6a0e2 : ¬ Clean ([13,18] : List Int) ∧ jumps ([13,18] : List Int) = true ∧ ∃ l a b r, ([13,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d5b3bde298df : ¬ Clean ([1,2,4,5,6,8,9,10,11,12,13,14,15,16,17,19,20,21,22,23,25,26,28] : List Int) ∧ jumps ([1,2,4,5,6,8,9,10,11,12,13,14,15,16,17,19,20,21,22,23,25,26,28] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,8,9,10,11,12,13,14,15,16,17,19,20,21,22,23,25,26,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_fdcfebdfa1d1 : ¬ Clean ([1,2,3,4,5,5,6,6,7,8,9,10,11,12,13] : List Int) ∧ doubled ([1,2,3,4,5,5,6,6,7,8,9,10,11,12,13] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,5,6,6,7,8,9,10,11,12,13] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_edc851ed0c73 : ¬ Clean ([79,80,81,83,84] : List Int) ∧ jumps ([79,80,81,83,84] : List Int) = true ∧ ∃ l a b r, ([79,80,81,83,84] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3a594e94e483 : ¬ Clean ([2,6,8,10] : List Int) ∧ jumps ([2,6,8,10] : List Int) = true ∧ ∃ l a b r, ([2,6,8,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_102367fa4535 : ¬ Clean ([21,22,24] : List Int) ∧ jumps ([21,22,24] : List Int) = true ∧ ∃ l a b r, ([21,22,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7da61fd7ee19 : ¬ Clean ([1,2,3,4,5,10,11,12,13,14,15,16,17,18,19,21,22,23,24] : List Int) ∧ jumps ([1,2,3,4,5,10,11,12,13,14,15,16,17,18,19,21,22,23,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,10,11,12,13,14,15,16,17,18,19,21,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3afdbbc0d2c4 : ¬ Clean ([1,25,26,27,28,29,30,31] : List Int) ∧ jumps ([1,25,26,27,28,29,30,31] : List Int) = true ∧ ∃ l a b r, ([1,25,26,27,28,29,30,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0a1f6953182b : ¬ Clean ([1,2,3,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44] : List Int) ∧ jumps ([1,2,3,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44] : List Int) = true ∧ ∃ l a b r, ([1,2,3,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_674a7b60c98d : ¬ Clean ([1,2,17,18,19,20,21,22,23,24,25] : List Int) ∧ jumps ([1,2,17,18,19,20,21,22,23,24,25] : List Int) = true ∧ ∃ l a b r, ([1,2,17,18,19,20,21,22,23,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9462a2ab40d0 : ¬ Clean ([1,2,3,4,5,26,27] : List Int) ∧ jumps ([1,2,3,4,5,26,27] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,26,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c454abb58175 : ¬ Clean ([1,28,29,30,31,32,34,35,36] : List Int) ∧ jumps ([1,28,29,30,31,32,34,35,36] : List Int) = true ∧ ∃ l a b r, ([1,28,29,30,31,32,34,35,36] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9044ecd754de : ¬ Clean ([1,37,38,39,40,41,42,43] : List Int) ∧ jumps ([1,37,38,39,40,41,42,43] : List Int) = true ∧ ∃ l a b r, ([1,37,38,39,40,41,42,43] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_37d0e17aecff : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,44,45] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,44,45] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,44,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_6665cb22b070 : ¬ Clean ([1,2,3,4,5,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) ∧ doubled ([1,2,3,4,5,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_006015dbbebd : ¬ Clean ([1,6,7,21] : List Int) ∧ jumps ([1,6,7,21] : List Int) = true ∧ ∃ l a b r, ([1,6,7,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_273fee897b76 : ¬ Clean ([1,2,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37] : List Int) ∧ jumps ([1,2,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37] : List Int) = true ∧ ∃ l a b r, ([1,2,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2295e2cfb786 : ¬ Clean ([1,2,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) ∧ jumps ([1,2,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) = true ∧ ∃ l a b r, ([1,2,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d1ee702e4ddd : ¬ Clean ([1,8,13] : List Int) ∧ jumps ([1,8,13] : List Int) = true ∧ ∃ l a b r, ([1,8,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ccc7d6e66540 : ¬ Clean ([1,2,14,15,16,17] : List Int) ∧ jumps ([1,2,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_91b9b6c7dec3 : ¬ Clean ([1,2,3,5,7,40] : List Int) ∧ jumps ([1,2,3,5,7,40] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,7,40] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b3ae7edb37a9 : ¬ Clean ([1,2,161,162,163,164,165,166,167,168,169,170,171,172] : List Int) ∧ jumps ([1,2,161,162,163,164,165,166,167,168,169,170,171,172] : List Int) = true ∧ ∃ l a b r, ([1,2,161,162,163,164,165,166,167,168,169,170,171,172] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0681482507f8 : ¬ Clean ([1,2,3,4,5,6,10,11,12,13,14] : List Int) ∧ jumps ([1,2,3,4,5,6,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3c95eb6b30c3 : ¬ Clean ([1,2,3,11,32] : List Int) ∧ jumps ([1,2,3,11,32] : List Int) = true ∧ ∃ l a b r, ([1,2,3,11,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_da2af93361c5 : ¬ Clean ([1,2,3,28,29,30,31,32] : List Int) ∧ jumps ([1,2,3,28,29,30,31,32] : List Int) = true ∧ ∃ l a b r, ([1,2,3,28,29,30,31,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fc0d06781857 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,38,39,40,41] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,38,39,40,41] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,38,39,40,41] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d7cca99cf3c8 : ¬ Clean ([1,2,3,4,5,8,9,10,13,14,15,16,17,18] : List Int) ∧ jumps ([1,2,3,4,5,8,9,10,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,8,9,10,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1d8c905ae9e3 : ¬ Clean ([1,2,3,4,19,20,21,22,23,24] : List Int) ∧ jumps ([1,2,3,4,19,20,21,22,23,24] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,19,20,21,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8e2d3fabace1 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5b06096a4c5b : ¬ Clean ([3,4,7,8] : List Int) ∧ jumps ([3,4,7,8] : List Int) = true ∧ ∃ l a b r, ([3,4,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_38dbbaa6fe60 : ¬ Clean ([1,2,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) ∧ jumps ([1,2,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) = true ∧ ∃ l a b r, ([1,2,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_53a632bdeba1 : ¬ Clean ([1,2,34,35,36,37,38,39,40] : List Int) ∧ jumps ([1,2,34,35,36,37,38,39,40] : List Int) = true ∧ ∃ l a b r, ([1,2,34,35,36,37,38,39,40] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c017fa7dae9b : ¬ Clean ([1,2,65] : List Int) ∧ jumps ([1,2,65] : List Int) = true ∧ ∃ l a b r, ([1,2,65] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b0a3bd617088 : ¬ Clean ([1,2,66,67,68,69,70,71,72,73,74,75] : List Int) ∧ jumps ([1,2,66,67,68,69,70,71,72,73,74,75] : List Int) = true ∧ ∃ l a b r, ([1,2,66,67,68,69,70,71,72,73,74,75] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1e3162416381 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,76,77,78] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,76,77,78] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,76,77,78] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e14cf5913604 : ¬ Clean ([1,2,3,4,37,39,40] : List Int) ∧ jumps ([1,2,3,4,37,39,40] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,37,39,40] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2dcb0f356ab5 : ¬ Clean ([1,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99] : List Int) ∧ jumps ([1,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99] : List Int) = true ∧ ∃ l a b r, ([1,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_760aee6fc257 : ¬ Clean ([1,2,3,4,5,6,7,8,8,9,10] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,8,9,10] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,8,9,10] : List Int) = l ++ (8 : Int) :: (8 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_3ac50732dcc1 : ¬ Clean ([4,7,8] : List Int) ∧ jumps ([4,7,8] : List Int) = true ∧ ∃ l a b r, ([4,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_28708451ff0c : ¬ Clean ([1,2,3,4,35,36,37,38,39,40,41,42,43,44,45,46,47,48] : List Int) ∧ jumps ([1,2,3,4,35,36,37,38,39,40,41,42,43,44,45,46,47,48] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,35,36,37,38,39,40,41,42,43,44,45,46,47,48] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f4d47245d48f : ¬ Clean ([4,5,10,18,20,22,31,32,33,38,41] : List Int) ∧ jumps ([4,5,10,18,20,22,31,32,33,38,41] : List Int) = true ∧ ∃ l a b r, ([4,5,10,18,20,22,31,32,33,38,41] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_e7b8e42258c9 : ¬ Clean ([1,2,3,4,4,23] : List Int) ∧ doubled ([1,2,3,4,4,23] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,23] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_464aa7b848e5 : ¬ Clean ([1,2,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) ∧ jumps ([1,2,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) = true ∧ ∃ l a b r, ([1,2,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_92edfe7ecacd : ¬ Clean ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e4fed98a02a9 : ¬ Clean ([1,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73] : List Int) ∧ jumps ([1,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73] : List Int) = true ∧ ∃ l a b r, ([1,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_0c3a2d7ffc16 : ¬ Clean ([4,5,5] : List Int) ∧ doubled ([4,5,5] : List Int) = true ∧ ∃ l r, ([4,5,5] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_cfa351225f1b : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,22,23,24,25,26,27] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,22,23,24,25,26,27] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,22,23,24,25,26,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_24afbcde66fe : ¬ Clean ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19,20,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_17fc15f2e619 : ¬ Clean ([5,9,14,17,20,22,25,33,37,43,45,51] : List Int) ∧ jumps ([5,9,14,17,20,22,25,33,37,43,45,51] : List Int) = true ∧ ∃ l a b r, ([5,9,14,17,20,22,25,33,37,43,45,51] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3a73213fd435 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,17,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,17,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,17,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_99e7aed4dda5 : ¬ Clean ([1,2,7,12,19,22,27,34,42,52] : List Int) ∧ jumps ([1,2,7,12,19,22,27,34,42,52] : List Int) = true ∧ ∃ l a b r, ([1,2,7,12,19,22,27,34,42,52] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3d67cf9e74bc : ¬ Clean ([1,2,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) ∧ jumps ([1,2,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) = true ∧ ∃ l a b r, ([1,2,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b32e6506ed0d : ¬ Clean ([1,2,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86] : List Int) ∧ jumps ([1,2,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86] : List Int) = true ∧ ∃ l a b r, ([1,2,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_709d769bfa75 : ¬ Clean ([1,2,16,17,18,19,20,21,22,23] : List Int) ∧ jumps ([1,2,16,17,18,19,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,16,17,18,19,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_82c955488ded : ¬ Clean ([1,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) ∧ jumps ([1,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_13b33c0ddc51 : ¬ Clean ([1,2,8,9,10,11,12,13,14,15,16,17] : List Int) ∧ jumps ([1,2,8,9,10,11,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,8,9,10,11,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d57f96c7a1ef : ¬ Clean ([1,2,3,4,5,6,7,8,106,107] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,106,107] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,106,107] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a614e768608d : ¬ Clean ([1,2,3,4,5,9,10] : List Int) ∧ jumps ([1,2,3,4,5,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6ce7ed027596 : ¬ Clean ([2,3,9,11] : List Int) ∧ jumps ([2,3,9,11] : List Int) = true ∧ ∃ l a b r, ([2,3,9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_44dfcd6166bc : ¬ Clean ([1,4,4,5,6,6,11] : List Int) ∧ doubled ([1,4,4,5,6,6,11] : List Int) = true ∧ ∃ l r, ([1,4,4,5,6,6,11] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_ffa715f15f45 : ¬ Clean ([2,2,2,2,5] : List Int) ∧ doubled ([2,2,2,2,5] : List Int) = true ∧ ∃ l r, ([2,2,2,2,5] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_be4945be9d74 : ¬ Clean ([1,2,2,3,4,5,6,7,20] : List Int) ∧ doubled ([1,2,2,3,4,5,6,7,20] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6,7,20] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_2e69887c3694 : ¬ Clean ([20,45,52] : List Int) ∧ jumps ([20,45,52] : List Int) = true ∧ ∃ l a b r, ([20,45,52] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_0264064ddebd : ¬ Clean ([1,2,2,5,5,5,8] : List Int) ∧ doubled ([1,2,2,5,5,5,8] : List Int) = true ∧ ∃ l r, ([1,2,2,5,5,5,8] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_21b1eb6dcdb9 : ¬ Clean ([1,3,15] : List Int) ∧ jumps ([1,3,15] : List Int) = true ∧ ∃ l a b r, ([1,3,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6d86347e338c : ¬ Clean ([1,2,3,4,5,22,23] : List Int) ∧ jumps ([1,2,3,4,5,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_27149dbb0f33 : ¬ Clean ([1,2,3,4,5,6,13,14,15,16,17] : List Int) ∧ jumps ([1,2,3,4,5,6,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f5184a5e95a7 : ¬ Clean ([1,2,3,4,5,6,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40] : List Int) ∧ jumps ([1,2,3,4,5,6,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_052b831c6a5d : ¬ Clean ([1,3,4,6,8] : List Int) ∧ jumps ([1,3,4,6,8] : List Int) = true ∧ ∃ l a b r, ([1,3,4,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_49f057cff89b : ¬ Clean ([5,12,13] : List Int) ∧ jumps ([5,12,13] : List Int) = true ∧ ∃ l a b r, ([5,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a404673190f6 : ¬ Clean ([1,7,8,11,16,17,18,19] : List Int) ∧ jumps ([1,7,8,11,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,7,8,11,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_34564e4ee754 : ¬ Clean ([1,2,8,9,10,11,12,13] : List Int) ∧ jumps ([1,2,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,2,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e2626fe7ed1d : ¬ Clean ([2,5,7,15,20] : List Int) ∧ jumps ([2,5,7,15,20] : List Int) = true ∧ ∃ l a b r, ([2,5,7,15,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_36ef7f74ca97 : ¬ Clean ([6,32] : List Int) ∧ jumps ([6,32] : List Int) = true ∧ ∃ l a b r, ([6,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_34729a026ef3 : ¬ Clean ([18,32,36,39] : List Int) ∧ jumps ([18,32,36,39] : List Int) = true ∧ ∃ l a b r, ([18,32,36,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bd895212a005 : ¬ Clean ([7,25] : List Int) ∧ jumps ([7,25] : List Int) = true ∧ ∃ l a b r, ([7,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_73b4c0c60fe0 : ¬ Clean ([1,3,12,38] : List Int) ∧ jumps ([1,3,12,38] : List Int) = true ∧ ∃ l a b r, ([1,3,12,38] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1cfa35ef7af5 : ¬ Clean ([4,15,19] : List Int) ∧ jumps ([4,15,19] : List Int) = true ∧ ∃ l a b r, ([4,15,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_f28146ebb2b2 : ¬ Clean ([1,2,2,5,10,12,16,23,38,40] : List Int) ∧ doubled ([1,2,2,5,10,12,16,23,38,40] : List Int) = true ∧ ∃ l r, ([1,2,2,5,10,12,16,23,38,40] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_a670cc83e864 : ¬ Clean ([1,23,24] : List Int) ∧ jumps ([1,23,24] : List Int) = true ∧ ∃ l a b r, ([1,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_10e4626bf3c1 : ¬ Clean ([1,2,3,5,13] : List Int) ∧ jumps ([1,2,3,5,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a12a09f4e0b4 : ¬ Clean ([11,13,23,32] : List Int) ∧ jumps ([11,13,23,32] : List Int) = true ∧ ∃ l a b r, ([11,13,23,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_12584777fad0 : ¬ Clean ([6,7,7] : List Int) ∧ doubled ([6,7,7] : List Int) = true ∧ ∃ l r, ([6,7,7] : List Int) = l ++ (7 : Int) :: (7 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_510bcc9b24a7 : ¬ Clean ([4,27,32] : List Int) ∧ jumps ([4,27,32] : List Int) = true ∧ ∃ l a b r, ([4,27,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_7f62f4c827f6 : ¬ Clean ([1,2,2,3,6] : List Int) ∧ doubled ([1,2,2,3,6] : List Int) = true ∧ ∃ l r, ([1,2,2,3,6] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_37798eb7ed8d : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,17,18,19,20] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_07e44286b1b8 : ¬ Clean ([1,21,22,23,24] : List Int) ∧ jumps ([1,21,22,23,24] : List Int) = true ∧ ∃ l a b r, ([1,21,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_625575bf7dd9 : ¬ Clean ([4,5,9] : List Int) ∧ jumps ([4,5,9] : List Int) = true ∧ ∃ l a b r, ([4,5,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ea8ce70a606b : ¬ Clean ([3,5,6,9] : List Int) ∧ jumps ([3,5,6,9] : List Int) = true ∧ ∃ l a b r, ([3,5,6,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_176837b42fd8 : ¬ Clean ([1,2,3,4,4,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) ∧ doubled ([1,2,3,4,4,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_1adc3a7f8d84 : ¬ Clean ([1,2,3,4,5,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) ∧ doubled ([1,2,3,4,5,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_3651137b569d : ¬ Clean ([1,26,27,28,29,30,31,32,33,34] : List Int) ∧ jumps ([1,26,27,28,29,30,31,32,33,34] : List Int) = true ∧ ∃ l a b r, ([1,26,27,28,29,30,31,32,33,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9087c5f60afc : ¬ Clean ([1,2,3,4,5,15,16] : List Int) ∧ jumps ([1,2,3,4,5,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5ae138cea049 : ¬ Clean ([1,2,13,14,15] : List Int) ∧ jumps ([1,2,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ad8e076465ec : ¬ Clean ([1,2,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) ∧ jumps ([1,2,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) = true ∧ ∃ l a b r, ([1,2,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5aec91e93375 : ¬ Clean ([1,8,9,11,12,13,14] : List Int) ∧ jumps ([1,8,9,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,8,9,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d7800242982b : ¬ Clean ([77,98] : List Int) ∧ jumps ([77,98] : List Int) = true ∧ ∃ l a b r, ([77,98] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e8e51e89906b : ¬ Clean ([1,2,3,4,5,6,32] : List Int) ∧ jumps ([1,2,3,4,5,6,32] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1e73574aef66 : ¬ Clean ([1,2,3,4,11,12] : List Int) ∧ jumps ([1,2,3,4,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9a77a0611396 : ¬ Clean ([2,3,4,7,8] : List Int) ∧ jumps ([2,3,4,7,8] : List Int) = true ∧ ∃ l a b r, ([2,3,4,7,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_0b8de293b012 : ¬ Clean ([1,2,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31] : List Int) ∧ doubled ([1,2,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_54ef7839fddb : ¬ Clean ([9,9,9,9,10,10,10,10,10,10,10] : List Int) ∧ doubled ([9,9,9,9,10,10,10,10,10,10,10] : List Int) = true ∧ ∃ l r, ([9,9,9,9,10,10,10,10,10,10,10] : List Int) = l ++ (9 : Int) :: (9 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_e6266e123028 : ¬ Clean ([1,8,9,10,11,12,13,14,15,16] : List Int) ∧ jumps ([1,8,9,10,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,8,9,10,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_864ce2221670 : ¬ Clean ([1,45,46,47,48,49,50,51,52,53,54,55,56,57,58] : List Int) ∧ jumps ([1,45,46,47,48,49,50,51,52,53,54,55,56,57,58] : List Int) = true ∧ ∃ l a b r, ([1,45,46,47,48,49,50,51,52,53,54,55,56,57,58] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7d263aadd7ab : ¬ Clean ([1,2,3,4,5,6,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56] : List Int) ∧ jumps ([1,2,3,4,5,6,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_65f211297fde : ¬ Clean ([2,4,8] : List Int) ∧ jumps ([2,4,8] : List Int) = true ∧ ∃ l a b r, ([2,4,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1434fef18c5d : ¬ Clean ([11,18] : List Int) ∧ jumps ([11,18] : List Int) = true ∧ ∃ l a b r, ([11,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6541b27b22e6 : ¬ Clean ([1,2,3,4,5,6,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59] : List Int) ∧ jumps ([1,2,3,4,5,6,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_09a48c8cc313 : ¬ Clean ([4,5,10] : List Int) ∧ jumps ([4,5,10] : List Int) = true ∧ ∃ l a b r, ([4,5,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0f2a2db81fc6 : ¬ Clean ([1,8,9,10,11,12,13,14,15,16,17] : List Int) ∧ jumps ([1,8,9,10,11,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,8,9,10,11,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c90993032a64 : ¬ Clean ([1,34,35,36,37,38,39,40] : List Int) ∧ jumps ([1,34,35,36,37,38,39,40] : List Int) = true ∧ ∃ l a b r, ([1,34,35,36,37,38,39,40] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_6b7fc23b2c19 : ¬ Clean ([3,4,5,5,8,15,16,17,18] : List Int) ∧ doubled ([3,4,5,5,8,15,16,17,18] : List Int) = true ∧ ∃ l r, ([3,4,5,5,8,15,16,17,18] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_5e6ff919b8dd : ¬ Clean ([1,2,3,12,13,14,15,16,17,18] : List Int) ∧ jumps ([1,2,3,12,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,12,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_24cb065575bb : ¬ Clean ([30,37] : List Int) ∧ jumps ([30,37] : List Int) = true ∧ ∃ l a b r, ([30,37] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f78c6dc6f1b8 : ¬ Clean ([1,2,3,4,5,6,7,8,12] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3e043c757e6f : ¬ Clean ([6,7,18] : List Int) ∧ jumps ([6,7,18] : List Int) = true ∧ ∃ l a b r, ([6,7,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_f3dc1d6e5caf : ¬ Clean ([6,6,6,6,6,6,6,6] : List Int) ∧ doubled ([6,6,6,6,6,6,6,6] : List Int) = true ∧ ∃ l r, ([6,6,6,6,6,6,6,6] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_13cf0fc3b6e3 : ¬ Clean ([1,42,43,44] : List Int) ∧ jumps ([1,42,43,44] : List Int) = true ∧ ∃ l a b r, ([1,42,43,44] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_60453748e803 : ¬ Clean ([1,2,11,12,13,14] : List Int) ∧ jumps ([1,2,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2a92258fdb6f : ¬ Clean ([1,2,3,4,5,7,8,9,11] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5e28a076d480 : ¬ Clean ([1,2,30,31,32,33] : List Int) ∧ jumps ([1,2,30,31,32,33] : List Int) = true ∧ ∃ l a b r, ([1,2,30,31,32,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_863523ac26a1 : ¬ Clean ([1,2,6,7,12,12] : List Int) ∧ doubled ([1,2,6,7,12,12] : List Int) = true ∧ ∃ l r, ([1,2,6,7,12,12] : List Int) = l ++ (12 : Int) :: (12 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_9d3a2f573541 : ¬ Clean ([1,2,4,9,12,13,14,15,16,17] : List Int) ∧ jumps ([1,2,4,9,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,4,9,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_96c11f677563 : ¬ Clean ([1,2,3,4,5,6,7,8,27] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,27] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_be92b913046d : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,36,37] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,36,37] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,36,37] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_df1737c444ef : ¬ Clean ([1,2,3,4,11,12,13,14,15,16,17] : List Int) ∧ jumps ([1,2,3,4,11,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,11,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_df4091d6e84c : ¬ Clean ([1,2,3,4,18] : List Int) ∧ jumps ([1,2,3,4,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_52813f2af408 : ¬ Clean ([1,2,3,4,5,19,20] : List Int) ∧ jumps ([1,2,3,4,5,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_59289d039711 : ¬ Clean ([1,2,3,21,22] : List Int) ∧ jumps ([1,2,3,21,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,21,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2162557eb950 : ¬ Clean ([1,2,3,4,5,6,17,18] : List Int) ∧ jumps ([1,2,3,4,5,6,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_93af57cad3b4 : ¬ Clean ([1,2,2,3,4,5,6,7,8,9,10] : List Int) ∧ doubled ([1,2,2,3,4,5,6,7,8,9,10] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,6,7,8,9,10] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_1b44c8274f1b : ¬ Clean ([1,4,5,6,7,10] : List Int) ∧ jumps ([1,4,5,6,7,10] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6,7,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9dbae959dea6 : ¬ Clean ([1,2,15,16] : List Int) ∧ jumps ([1,2,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c0c703a7634f : ¬ Clean ([1,2,3,4,5,17,18] : List Int) ∧ jumps ([1,2,3,4,5,17,18] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1de755282a42 : ¬ Clean ([1,2,3,5,20,21,22,23] : List Int) ∧ jumps ([1,2,3,5,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7d80d064c6cf : ¬ Clean ([1,2,3,4,5,6,7,8,9,25,26,27,28,29,30,31] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,25,26,27,28,29,30,31] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,25,26,27,28,29,30,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ba3608b3fadc : ¬ Clean ([1,7,10] : List Int) ∧ jumps ([1,7,10] : List Int) = true ∧ ∃ l a b r, ([1,7,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5ebd2136cbe5 : ¬ Clean ([1,2,8,9,10,11,12,13,14] : List Int) ∧ jumps ([1,2,8,9,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,8,9,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a3458933d7a1 : ¬ Clean ([2,17] : List Int) ∧ jumps ([2,17] : List Int) = true ∧ ∃ l a b r, ([2,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0ce8c64c4efe : ¬ Clean ([4,5,7,10,12] : List Int) ∧ jumps ([4,5,7,10,12] : List Int) = true ∧ ∃ l a b r, ([4,5,7,10,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ed86e612f1d2 : ¬ Clean ([2,8,9,14] : List Int) ∧ jumps ([2,8,9,14] : List Int) = true ∧ ∃ l a b r, ([2,8,9,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_518f632080be : ¬ Clean ([1,41] : List Int) ∧ jumps ([1,41] : List Int) = true ∧ ∃ l a b r, ([1,41] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_469696298e32 : ¬ Clean ([1,2,63,75,76,79,80,81] : List Int) ∧ jumps ([1,2,63,75,76,79,80,81] : List Int) = true ∧ ∃ l a b r, ([1,2,63,75,76,79,80,81] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3d5915a2479b : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a673313128ea : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,31] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,31] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f96d4ec3eac2 : ¬ Clean ([1,2,3,5,6,12,13,14,15,17] : List Int) ∧ jumps ([1,2,3,5,6,12,13,14,15,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,12,13,14,15,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_699876d2d6f9 : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,14] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1c117c5e6534 : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,12,13,15,16,18,22] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,12,13,15,16,18,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,12,13,15,16,18,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7fc07c44262e : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,19] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a93fa131f8f2 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bf30d2587509 : ¬ Clean ([1,2,3,4,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,68,69,70,71,72,73] : List Int) ∧ jumps ([1,2,3,4,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,68,69,70,71,72,73] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,68,69,70,71,72,73] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a7bbd6b10924 : ¬ Clean ([1,2,3,4,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131] : List Int) ∧ jumps ([1,2,3,4,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1a80fa5a1f2a : ¬ Clean ([1,2,3,4,132,133,134,135,136,137,138,139,140,141,142,143] : List Int) ∧ jumps ([1,2,3,4,132,133,134,135,136,137,138,139,140,141,142,143] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,132,133,134,135,136,137,138,139,140,141,142,143] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0019fb0346b0 : ¬ Clean ([1,2,3,4,144,145,146,147,148,149,150] : List Int) ∧ jumps ([1,2,3,4,144,145,146,147,148,149,150] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,144,145,146,147,148,149,150] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dc71b60a168f : ¬ Clean ([1,2,3,4,5,6,151] : List Int) ∧ jumps ([1,2,3,4,5,6,151] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,151] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_39a11e77da2a : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,209,210,211,212,213,214,215,216,217,218] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,209,210,211,212,213,214,215,216,217,218] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,209,210,211,212,213,214,215,216,217,218] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e8737ac14ebc : ¬ Clean ([1,2,3,219,220,221,222,223,224,225,226,227] : List Int) ∧ jumps ([1,2,3,219,220,221,222,223,224,225,226,227] : List Int) = true ∧ ∃ l a b r, ([1,2,3,219,220,221,222,223,224,225,226,227] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3f42ce85b3cf : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,37,38,39,40] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,37,38,39,40] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,37,38,39,40] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e6ee18346ab4 : ¬ Clean ([1,2,3,4,6,7,9,11] : List Int) ∧ jumps ([1,2,3,4,6,7,9,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,7,9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a040bceb9693 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,30,31,32,33,34,35,36] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,30,31,32,33,34,35,36] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,30,31,32,33,34,35,36] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_74a3543e3192 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,22,24,25,26,27,28,29,31,32,33,34,35,36,37,39,40,41,42,43,44,45,46,47,48,49,50,51] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,22,24,25,26,27,28,29,31,32,33,34,35,36,37,39,40,41,42,43,44,45,46,47,48,49,50,51] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19,20,21,22,24,25,26,27,28,29,31,32,33,34,35,36,37,39,40,41,42,43,44,45,46,47,48,49,50,51] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9710fdf36ad9 : ¬ Clean ([1,2,3,4,5,8,9,10,11,13,14,17,19,20,21,22,24,26,27,28,29,30,31,32] : List Int) ∧ jumps ([1,2,3,4,5,8,9,10,11,13,14,17,19,20,21,22,24,26,27,28,29,30,31,32] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,8,9,10,11,13,14,17,19,20,21,22,24,26,27,28,29,30,31,32] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_19e8886823dc : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_32ea55eb041c : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,18,19,20] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_98522bb83fbd : ¬ Clean ([1,2,4,6,7,8,10] : List Int) ∧ jumps ([1,2,4,6,7,8,10] : List Int) = true ∧ ∃ l a b r, ([1,2,4,6,7,8,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e40194e9f975 : ¬ Clean ([1,2,3,4,5,6,7,8,10,11,13,14,16,18,19,21,25,26,28,29,30,31,32,33,34,35,36,37,39,40,42,43,44,45,47,48] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,10,11,13,14,16,18,19,21,25,26,28,29,30,31,32,33,34,35,36,37,39,40,42,43,44,45,47,48] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,10,11,13,14,16,18,19,21,25,26,28,29,30,31,32,33,34,35,36,37,39,40,42,43,44,45,47,48] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ba20ae1ddc1c : ¬ Clean ([1,2,4,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) ∧ jumps ([1,2,4,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,4,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c52755024de5 : ¬ Clean ([1,2,3,9,11,12,13,14,15,16,17] : List Int) ∧ jumps ([1,2,3,9,11,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,9,11,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bee190065472 : ¬ Clean ([1,2,3,4,5,6,7,8,9,18,19,20,21] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e90d8fd4fb90 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,12,14,15,16,17] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,12,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,12,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_11bada0e1cfb : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_2080045cd5f6 : ¬ Clean ([4,4,5,6] : List Int) ∧ doubled ([4,4,5,6] : List Int) = true ∧ ∃ l r, ([4,4,5,6] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_d81acb0e2680 : ¬ Clean ([1,2,3,5,7,8,10,11,12,13,14,15,16,17,18,19,20,22,23,25,26,27] : List Int) ∧ jumps ([1,2,3,5,7,8,10,11,12,13,14,15,16,17,18,19,20,22,23,25,26,27] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,7,8,10,11,12,13,14,15,16,17,18,19,20,22,23,25,26,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_281bb0cab177 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,61,62,63,64,65,66,67] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,61,62,63,64,65,66,67] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,61,62,63,64,65,66,67] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_843753cb5119 : ¬ Clean ([1,2,68,69,70,71,72,73,75,76,77,78,79,80,81,82,83,84,85,86] : List Int) ∧ jumps ([1,2,68,69,70,71,72,73,75,76,77,78,79,80,81,82,83,84,85,86] : List Int) = true ∧ ∃ l a b r, ([1,2,68,69,70,71,72,73,75,76,77,78,79,80,81,82,83,84,85,86] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_ec8853ce62d8 : ¬ Clean ([1,2,3,4,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69] : List Int) ∧ doubled ([1,2,3,4,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_7357c993024b : ¬ Clean ([1,2,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27] : List Int) ∧ jumps ([1,2,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_04c366ccc683 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_5a6e24b377fc : ¬ Clean ([1,2,3,4,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) ∧ doubled ([1,2,3,4,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_39008681937e : ¬ Clean ([1,2,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104] : List Int) ∧ jumps ([1,2,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104] : List Int) = true ∧ ∃ l a b r, ([1,2,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_0e8e4cda76b4 : ¬ Clean ([2,2,4,4,6] : List Int) ∧ doubled ([2,2,4,4,6] : List Int) = true ∧ ∃ l r, ([2,2,4,4,6] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_3f9e66027a09 : ¬ Clean ([1,2,3,4,5,6,51,52,53] : List Int) ∧ jumps ([1,2,3,4,5,6,51,52,53] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,51,52,53] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1cb47598529b : ¬ Clean ([1,2,3,4,5,6,7,8,55,56,57,58] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,55,56,57,58] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,55,56,57,58] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8eaf862b5f84 : ¬ Clean ([1,59,60,61,62,63,64] : List Int) ∧ jumps ([1,59,60,61,62,63,64] : List Int) = true ∧ ∃ l a b r, ([1,59,60,61,62,63,64] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b2d92f3eabb7 : ¬ Clean ([1,2,3,4,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97] : List Int) ∧ jumps ([1,2,3,4,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2155db0db4bf : ¬ Clean ([3,5,7,9,11] : List Int) ∧ jumps ([3,5,7,9,11] : List Int) = true ∧ ∃ l a b r, ([3,5,7,9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3de4fe7b4514 : ¬ Clean ([1,2,8,10] : List Int) ∧ jumps ([1,2,8,10] : List Int) = true ∧ ∃ l a b r, ([1,2,8,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2f090c653b2c : ¬ Clean ([1,2,17,18,19,20,21,22,23] : List Int) ∧ jumps ([1,2,17,18,19,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,17,18,19,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1f7a77c7dcbc : ¬ Clean ([1,3,7,9,10,11,12,13,14] : List Int) ∧ jumps ([1,3,7,9,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,3,7,9,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d2baed2752b4 : ¬ Clean ([1,2,3,4,5,6,7,9,11,12] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_98c7037ca51a : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_ec6d4b31127c : ¬ Clean ([1,3,3,8] : List Int) ∧ doubled ([1,3,3,8] : List Int) = true ∧ ∃ l r, ([1,3,3,8] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_befe1b7990e4 : ¬ Clean ([1,2,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) ∧ jumps ([1,2,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fd49741b5679 : ¬ Clean ([1,5,8,12,26,27,29,30] : List Int) ∧ jumps ([1,5,8,12,26,27,29,30] : List Int) = true ∧ ∃ l a b r, ([1,5,8,12,26,27,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_16c3cb59ef5c : ¬ Clean ([1,2,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31] : List Int) ∧ jumps ([1,2,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31] : List Int) = true ∧ ∃ l a b r, ([1,2,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_e5d26c596260 : ¬ Clean ([1,2,2,3,4,5,10] : List Int) ∧ doubled ([1,2,2,3,4,5,10] : List Int) = true ∧ ∃ l r, ([1,2,2,3,4,5,10] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_d87183fc0ffc : ¬ Clean ([1,2,3,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41] : List Int) ∧ jumps ([1,2,3,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41] : List Int) = true ∧ ∃ l a b r, ([1,2,3,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4476946b214d : ¬ Clean ([1,2,42,43,44,45,46,47] : List Int) ∧ jumps ([1,2,42,43,44,45,46,47] : List Int) = true ∧ ∃ l a b r, ([1,2,42,43,44,45,46,47] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_1afde87a8cfc : ¬ Clean ([1,2,2,2,3,4] : List Int) ∧ doubled ([1,2,2,2,3,4] : List Int) = true ∧ ∃ l r, ([1,2,2,2,3,4] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_dc8790dd6ccd : ¬ Clean ([1,2,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48] : List Int) ∧ jumps ([1,2,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48] : List Int) = true ∧ ∃ l a b r, ([1,2,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2ca5279a314f : ¬ Clean ([1,2,3,5,6,7,8,9,10,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e9e074c1b5f3 : ¬ Clean ([1,2,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61] : List Int) ∧ jumps ([1,2,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61] : List Int) = true ∧ ∃ l a b r, ([1,2,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_16d787628e0a : ¬ Clean ([1,2,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82] : List Int) ∧ jumps ([1,2,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82] : List Int) = true ∧ ∃ l a b r, ([1,2,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4aa67c1a0167 : ¬ Clean ([1,2,3,97] : List Int) ∧ jumps ([1,2,3,97] : List Int) = true ∧ ∃ l a b r, ([1,2,3,97] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_54bc48e22800 : ¬ Clean ([1,2,3,4,5,98,99,100,101,102,103,104,105,106] : List Int) ∧ jumps ([1,2,3,4,5,98,99,100,101,102,103,104,105,106] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,98,99,100,101,102,103,104,105,106] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9d769492705e : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,107,108,109,110] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,107,108,109,110] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,107,108,109,110] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_91e3acc30a47 : ¬ Clean ([1,2,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125] : List Int) ∧ jumps ([1,2,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125] : List Int) = true ∧ ∃ l a b r, ([1,2,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a0bf2983f342 : ¬ Clean ([1,2,3,126,127,128,129,130,131,132,133] : List Int) ∧ jumps ([1,2,3,126,127,128,129,130,131,132,133] : List Int) = true ∧ ∃ l a b r, ([1,2,3,126,127,128,129,130,131,132,133] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5d169fac0168 : ¬ Clean ([1,2,3,4,134,135] : List Int) ∧ jumps ([1,2,3,4,134,135] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,134,135] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8825f6604524 : ¬ Clean ([1,2,136,137,138,139,140,141,142,143,144,145,146,147,148] : List Int) ∧ jumps ([1,2,136,137,138,139,140,141,142,143,144,145,146,147,148] : List Int) = true ∧ ∃ l a b r, ([1,2,136,137,138,139,140,141,142,143,144,145,146,147,148] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_235dabe4fecd : ¬ Clean ([1,2,3,149,150,151,152,153] : List Int) ∧ jumps ([1,2,3,149,150,151,152,153] : List Int) = true ∧ ∃ l a b r, ([1,2,3,149,150,151,152,153] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_0cef29dddb2c : ¬ Clean ([2,2,4,8] : List Int) ∧ doubled ([2,2,4,8] : List Int) = true ∧ ∃ l r, ([2,2,4,8] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_756e8f021d33 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1a74f76ddd8e : ¬ Clean ([1,2,3,4,5,8,9,10,11,12] : List Int) ∧ jumps ([1,2,3,4,5,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_4468a709f9d2 : ¬ Clean ([2,5,5,6] : List Int) ∧ doubled ([2,5,5,6] : List Int) = true ∧ ∃ l r, ([2,5,5,6] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_47c1a99f24d3 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,35] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,35] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,35] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f32f6765765b : ¬ Clean ([1,2,3,95,96,97,98,99] : List Int) ∧ jumps ([1,2,3,95,96,97,98,99] : List Int) = true ∧ ∃ l a b r, ([1,2,3,95,96,97,98,99] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_987f055d25fb : ¬ Clean ([13,27] : List Int) ∧ jumps ([13,27] : List Int) = true ∧ ∃ l a b r, ([13,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b48a5dbb417b : ¬ Clean ([1,2,3,4,5,8,11,12] : List Int) ∧ jumps ([1,2,3,4,5,8,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,8,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_38bff8297f79 : ¬ Clean ([4,6,7,8,9,10,11,12,13,14] : List Int) ∧ jumps ([4,6,7,8,9,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([4,6,7,8,9,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c436cb39302d : ¬ Clean ([4,7,8,9,11,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,39] : List Int) ∧ jumps ([4,7,8,9,11,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,39] : List Int) = true ∧ ∃ l a b r, ([4,7,8,9,11,13,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_eebe6186c585 : ¬ Clean ([1,2,105] : List Int) ∧ jumps ([1,2,105] : List Int) = true ∧ ∃ l a b r, ([1,2,105] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_103991ff17e5 : ¬ Clean ([1,2,3,4,106] : List Int) ∧ jumps ([1,2,3,4,106] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,106] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3e9fa3ede6d7 : ¬ Clean ([1,5,6,31,62,63,64] : List Int) ∧ jumps ([1,5,6,31,62,63,64] : List Int) = true ∧ ∃ l a b r, ([1,5,6,31,62,63,64] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c5c1709e2399 : ¬ Clean ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59] : List Int) ∧ jumps ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_818661414b45 : ¬ Clean ([1,2,3,14,15,16,17,18,19,20,21,22,23] : List Int) ∧ jumps ([1,2,3,14,15,16,17,18,19,20,21,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,14,15,16,17,18,19,20,21,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_28413abeb1d3 : ¬ Clean ([1,2,3,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66] : List Int) ∧ jumps ([1,2,3,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66] : List Int) = true ∧ ∃ l a b r, ([1,2,3,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f816df7eac25 : ¬ Clean ([1,2,67,68,69,70,71,72,73] : List Int) ∧ jumps ([1,2,67,68,69,70,71,72,73] : List Int) = true ∧ ∃ l a b r, ([1,2,67,68,69,70,71,72,73] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_578fe905c0ba : ¬ Clean ([1,2,3,4,5,99,100,101,102,103,104,105,106,107,108,109] : List Int) ∧ jumps ([1,2,3,4,5,99,100,101,102,103,104,105,106,107,108,109] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,99,100,101,102,103,104,105,106,107,108,109] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b1a59df857f1 : ¬ Clean ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_14d1b3360cea : ¬ Clean ([1,2,3,4,5,6,7,8,9,34,35] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,34,35] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,34,35] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3be2d8697018 : ¬ Clean ([1,2,3,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44] : List Int) ∧ jumps ([1,2,3,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44] : List Int) = true ∧ ∃ l a b r, ([1,2,3,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_788c33006f58 : ¬ Clean ([1,2,3,5,6,7,8,9,10,11,12,16,17] : List Int) ∧ jumps ([1,2,3,5,6,7,8,9,10,11,12,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,9,10,11,12,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ed7346c9b59a : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_67d812b3b96d : ¬ Clean ([1,2,3,4,5,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) ∧ jumps ([1,2,3,4,5,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b81c0152863a : ¬ Clean ([1,2,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60] : List Int) ∧ jumps ([1,2,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60] : List Int) = true ∧ ∃ l a b r, ([1,2,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b81776ee6d32 : ¬ Clean ([1,2,3,61,62,63,64,65,66,67,68,69] : List Int) ∧ jumps ([1,2,3,61,62,63,64,65,66,67,68,69] : List Int) = true ∧ ∃ l a b r, ([1,2,3,61,62,63,64,65,66,67,68,69] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b54610eeb73a : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_416195823ab6 : ¬ Clean ([1,3,7,9] : List Int) ∧ jumps ([1,3,7,9] : List Int) = true ∧ ∃ l a b r, ([1,3,7,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4459aca41859 : ¬ Clean ([2,3,4,5,6,7,8,9,10,12] : List Int) ∧ jumps ([2,3,4,5,6,7,8,9,10,12] : List Int) = true ∧ ∃ l a b r, ([2,3,4,5,6,7,8,9,10,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2a2a32bcefa6 : ¬ Clean ([1,2,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39] : List Int) ∧ jumps ([1,2,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39] : List Int) = true ∧ ∃ l a b r, ([1,2,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c1e6c77b9c1c : ¬ Clean ([1,2,40,41,42,43,44,45,46,47,48,49] : List Int) ∧ jumps ([1,2,40,41,42,43,44,45,46,47,48,49] : List Int) = true ∧ ∃ l a b r, ([1,2,40,41,42,43,44,45,46,47,48,49] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_83aa9cb7ba81 : ¬ Clean ([4,5,6,12,13] : List Int) ∧ jumps ([4,5,6,12,13] : List Int) = true ∧ ∃ l a b r, ([4,5,6,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cc026cf4d1ae : ¬ Clean ([1,2,3,4,184,185,186,187,188,189,190,191,192,193,194,195,196] : List Int) ∧ jumps ([1,2,3,4,184,185,186,187,188,189,190,191,192,193,194,195,196] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,184,185,186,187,188,189,190,191,192,193,194,195,196] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ba3161ca4c85 : ¬ Clean ([1,2,11,14] : List Int) ∧ jumps ([1,2,11,14] : List Int) = true ∧ ∃ l a b r, ([1,2,11,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_678fde474f2e : ¬ Clean ([1,2,3,59] : List Int) ∧ jumps ([1,2,3,59] : List Int) = true ∧ ∃ l a b r, ([1,2,3,59] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e8f7b796288c : ¬ Clean ([2,4,5,6,7,8,9,10] : List Int) ∧ jumps ([2,4,5,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([2,4,5,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_6bcb0b3877cc : ¬ Clean ([6,6,6,7,8] : List Int) ∧ doubled ([6,6,6,7,8] : List Int) = true ∧ ∃ l r, ([6,6,6,7,8] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_c44c3882bb76 : ¬ Clean ([1,2,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71] : List Int) ∧ jumps ([1,2,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71] : List Int) = true ∧ ∃ l a b r, ([1,2,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bdabc5e289b1 : ¬ Clean ([1,2,137] : List Int) ∧ jumps ([1,2,137] : List Int) = true ∧ ∃ l a b r, ([1,2,137] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ed85c0fc3549 : ¬ Clean ([4,15,16,18] : List Int) ∧ jumps ([4,15,16,18] : List Int) = true ∧ ∃ l a b r, ([4,15,16,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f44fe6277de1 : ¬ Clean ([3,4,11,18] : List Int) ∧ jumps ([3,4,11,18] : List Int) = true ∧ ∃ l a b r, ([3,4,11,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_137cb0b17255 : ¬ Clean ([3,16,17] : List Int) ∧ jumps ([3,16,17] : List Int) = true ∧ ∃ l a b r, ([3,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4ba0eaa03298 : ¬ Clean ([1,2,3,6,12] : List Int) ∧ jumps ([1,2,3,6,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_648dfe5b7fd7 : ¬ Clean ([1,2,5,7,8,9,10] : List Int) ∧ jumps ([1,2,5,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,5,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6c2ffbdfee47 : ¬ Clean ([1,2,4,10,11,12] : List Int) ∧ jumps ([1,2,4,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,4,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_4defc46b9aab : ¬ Clean ([1,3,4,5,5,6] : List Int) ∧ doubled ([1,3,4,5,5,6] : List Int) = true ∧ ∃ l r, ([1,3,4,5,5,6] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_e742343b6d7d : ¬ Clean ([1,8,10,11,12] : List Int) ∧ jumps ([1,8,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,8,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7f835af414e9 : ¬ Clean ([1,2,3,4,5,6,22,23] : List Int) ∧ jumps ([1,2,3,4,5,6,22,23] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,22,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e9cb08dc8950 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,13,14,15,16,17,18,19,20,21,22,23,24,25] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a3e539d96636 : ¬ Clean ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19] : List Int) ∧ jumps ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9642c7d73356 : ¬ Clean ([1,2,3,4,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) ∧ jumps ([1,2,3,4,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2940031eaafc : ¬ Clean ([1,2,3,4,5,6,7,28,29,30,31,32,33,34,35,36,37,38] : List Int) ∧ jumps ([1,2,3,4,5,6,7,28,29,30,31,32,33,34,35,36,37,38] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,28,29,30,31,32,33,34,35,36,37,38] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_7dd0c7930fd5 : ¬ Clean ([1,2,3,4,5,6,7,8,9,9,9] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,9,9] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,9,9] : List Int) = l ++ (9 : Int) :: (9 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_a0f7cb7f55c8 : ¬ Clean ([1,2,6,7,11] : List Int) ∧ jumps ([1,2,6,7,11] : List Int) = true ∧ ∃ l a b r, ([1,2,6,7,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bea861c26aae : ¬ Clean ([1,2,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21] : List Int) ∧ jumps ([1,2,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bf0e99dfe862 : ¬ Clean ([1,2,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69] : List Int) ∧ jumps ([1,2,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69] : List Int) = true ∧ ∃ l a b r, ([1,2,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_7802c493bc62 : ¬ Clean ([1,7,8,9,10,11,12,13] : List Int) ∧ jumps ([1,7,8,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([1,7,8,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_57c2f42c767e : ¬ Clean ([1,2,3,6,9] : List Int) ∧ jumps ([1,2,3,6,9] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_d08ae0cdcca5 : ¬ Clean ([1,3,3,5,6] : List Int) ∧ doubled ([1,3,3,5,6] : List Int) = true ∧ ∃ l r, ([1,3,3,5,6] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_aa5a84daee13 : ¬ Clean ([1,2,3,11,16,17,18,19,20] : List Int) ∧ jumps ([1,2,3,11,16,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,11,16,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_57142552998e : ¬ Clean ([1,2,2,3,3,4,5,6] : List Int) ∧ doubled ([1,2,2,3,3,4,5,6] : List Int) = true ∧ ∃ l r, ([1,2,2,3,3,4,5,6] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_802f230bba6c : ¬ Clean ([1,3,4,5,8] : List Int) ∧ jumps ([1,3,4,5,8] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_09b4338adeb9 : ¬ Clean ([7,8,11,12] : List Int) ∧ jumps ([7,8,11,12] : List Int) = true ∧ ∃ l a b r, ([7,8,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d5b41d9e7186 : ¬ Clean ([2,10,11] : List Int) ∧ jumps ([2,10,11] : List Int) = true ∧ ∃ l a b r, ([2,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0473faff4c7a : ¬ Clean ([4,5,13] : List Int) ∧ jumps ([4,5,13] : List Int) = true ∧ ∃ l a b r, ([4,5,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e40bfb760e7e : ¬ Clean ([39,40,55] : List Int) ∧ jumps ([39,40,55] : List Int) = true ∧ ∃ l a b r, ([39,40,55] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_e44dd0c1d05b : ¬ Clean ([1,3,4,5,6,7,8,10,12,15,18] : List Int) ∧ jumps ([1,3,4,5,6,7,8,10,12,15,18] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,10,12,15,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_551285bf63cf : ¬ Clean ([1,2,5,6,9,10,11] : List Int) ∧ jumps ([1,2,5,6,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fd3a8be7a891 : ¬ Clean ([1,2,7,13] : List Int) ∧ jumps ([1,2,7,13] : List Int) = true ∧ ∃ l a b r, ([1,2,7,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cbf6c071f1f3 : ¬ Clean ([1,5,8,9] : List Int) ∧ jumps ([1,5,8,9] : List Int) = true ∧ ∃ l a b r, ([1,5,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_5a743342b892 : ¬ Clean ([2,3,3,4,5,6,7] : List Int) ∧ doubled ([2,3,3,4,5,6,7] : List Int) = true ∧ ∃ l r, ([2,3,3,4,5,6,7] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_6f161c4fca1a : ¬ Clean ([1,3,3,4,5,6] : List Int) ∧ doubled ([1,3,3,4,5,6] : List Int) = true ∧ ∃ l r, ([1,3,3,4,5,6] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_cbc48825d722 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,15,16] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6a764923f801 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,17,18,19,20,21,22,23,24,25,26] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,17,18,19,20,21,22,23,24,25,26] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,17,18,19,20,21,22,23,24,25,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_12a0cb8fc422 : ¬ Clean ([3,3,9] : List Int) ∧ doubled ([3,3,9] : List Int) = true ∧ ∃ l r, ([3,3,9] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_ca54ca6b8265 : ¬ Clean ([1,2,3,4,5,9,11] : List Int) ∧ jumps ([1,2,3,4,5,9,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3a934727541e : ¬ Clean ([1,2,3,6,7,8,11,12] : List Int) ∧ jumps ([1,2,3,6,7,8,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,3,6,7,8,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_f29c9b44e050 : ¬ Clean ([1,2,2,5,8,9,10] : List Int) ∧ doubled ([1,2,2,5,8,9,10] : List Int) = true ∧ ∃ l r, ([1,2,2,5,8,9,10] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_5d2c912c664c : ¬ Clean ([1,3,3,9] : List Int) ∧ doubled ([1,3,3,9] : List Int) = true ∧ ∃ l r, ([1,3,3,9] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_01f4240d8dcd : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,54] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,54] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,54] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1d92e851ce0e : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0e1b0d780c10 : ¬ Clean ([2,6,7,8,9,12,13,14,15,16] : List Int) ∧ jumps ([2,6,7,8,9,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([2,6,7,8,9,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4165b1436aa6 : ¬ Clean ([1,3,4,5,10,13] : List Int) ∧ jumps ([1,3,4,5,10,13] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,10,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3b75061649db : ¬ Clean ([1,3,6,7,8,9] : List Int) ∧ jumps ([1,3,6,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,3,6,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1d103f6068a2 : ¬ Clean ([2,6,14] : List Int) ∧ jumps ([2,6,14] : List Int) = true ∧ ∃ l a b r, ([2,6,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_72da76486cbc : ¬ Clean ([1,2,3,4,5,7,9,11] : List Int) ∧ jumps ([1,2,3,4,5,7,9,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,7,9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1ac7c1bafb84 : ¬ Clean ([2,9,10,11,12,13] : List Int) ∧ jumps ([2,9,10,11,12,13] : List Int) = true ∧ ∃ l a b r, ([2,9,10,11,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d71dcc60f560 : ¬ Clean ([1,2,3,4,5,6,35,36] : List Int) ∧ jumps ([1,2,3,4,5,6,35,36] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,35,36] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bafca0914b1e : ¬ Clean ([1,2,3,4,5,6,7,37,38,39] : List Int) ∧ jumps ([1,2,3,4,5,6,7,37,38,39] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,37,38,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_f368726e9022 : ¬ Clean ([1,2,3,3,5,6,7] : List Int) ∧ doubled ([1,2,3,3,5,6,7] : List Int) = true ∧ ∃ l r, ([1,2,3,3,5,6,7] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_5211fe45f49f : ¬ Clean ([1,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) ∧ jumps ([1,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1688027daf97 : ¬ Clean ([3,5,9,10] : List Int) ∧ jumps ([3,5,9,10] : List Int) = true ∧ ∃ l a b r, ([3,5,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_1c05dc5b9c0f : ¬ Clean ([1,5,5,12,14,16] : List Int) ∧ doubled ([1,5,5,12,14,16] : List Int) = true ∧ ∃ l r, ([1,5,5,12,14,16] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_4b3dd4583412 : ¬ Clean ([1,2,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) ∧ jumps ([1,2,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,7,8,9,10,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c89aa90416b4 : ¬ Clean ([1,2,4,6,8,9,10] : List Int) ∧ jumps ([1,2,4,6,8,9,10] : List Int) = true ∧ ∃ l a b r, ([1,2,4,6,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8b6acd30f91d : ¬ Clean ([3,4,6,7,8,9,10] : List Int) ∧ jumps ([3,4,6,7,8,9,10] : List Int) = true ∧ ∃ l a b r, ([3,4,6,7,8,9,10] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_041ae81d818f : ¬ Clean ([3,4,5,9] : List Int) ∧ jumps ([3,4,5,9] : List Int) = true ∧ ∃ l a b r, ([3,4,5,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_86a4c1ec2a57 : ¬ Clean ([1,2,3,4,9,10,11,12,13,14] : List Int) ∧ jumps ([1,2,3,4,9,10,11,12,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,9,10,11,12,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_8d42a7589fda : ¬ Clean ([1,2,3,4,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59] : List Int) ∧ doubled ([1,2,3,4,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_463b54bbbd9c : ¬ Clean ([1,3,6,7,8,10,11,11] : List Int) ∧ doubled ([1,3,6,7,8,10,11,11] : List Int) = true ∧ ∃ l r, ([1,3,6,7,8,10,11,11] : List Int) = l ++ (11 : Int) :: (11 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_e29183db1d07 : ¬ Clean ([1,2,3,4,5,30,31] : List Int) ∧ jumps ([1,2,3,4,5,30,31] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,30,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4ebc3064063c : ¬ Clean ([8,9,10,12] : List Int) ∧ jumps ([8,9,10,12] : List Int) = true ∧ ∃ l a b r, ([8,9,10,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_77b49bd4ff7c : ¬ Clean ([1,2,3,61,62,63] : List Int) ∧ jumps ([1,2,3,61,62,63] : List Int) = true ∧ ∃ l a b r, ([1,2,3,61,62,63] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_34c6ae2919c0 : ¬ Clean ([1,2,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49] : List Int) ∧ jumps ([1,2,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49] : List Int) = true ∧ ∃ l a b r, ([1,2,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6c11f1086e6c : ¬ Clean ([1,2,50,51,52,53,54,55,56,57,58,59,60] : List Int) ∧ jumps ([1,2,50,51,52,53,54,55,56,57,58,59,60] : List Int) = true ∧ ∃ l a b r, ([1,2,50,51,52,53,54,55,56,57,58,59,60] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d15f4b527742 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,24,25,26,27] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,24,25,26,27] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,24,25,26,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_12babd82c77d : ¬ Clean ([1,2,3,4,5,6,33] : List Int) ∧ jumps ([1,2,3,4,5,6,33] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2fbb8b95d927 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,61] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,61] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,61] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4ac6ba1ed645 : ¬ Clean ([10,12] : List Int) ∧ jumps ([10,12] : List Int) = true ∧ ∃ l a b r, ([10,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c72618e84aa8 : ¬ Clean ([1,7,9,10,11] : List Int) ∧ jumps ([1,7,9,10,11] : List Int) = true ∧ ∃ l a b r, ([1,7,9,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_27f0d7db0da6 : ¬ Clean ([1,2,3,3,4,5,6,7,8,9,10,11,12,13,14] : List Int) ∧ doubled ([1,2,3,3,4,5,6,7,8,9,10,11,12,13,14] : List Int) = true ∧ ∃ l r, ([1,2,3,3,4,5,6,7,8,9,10,11,12,13,14] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_9dd97b52cc9e : ¬ Clean ([1,2,3,5,6,7,8,14,15] : List Int) ∧ jumps ([1,2,3,5,6,7,8,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,6,7,8,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9a6194278de5 : ¬ Clean ([3,12,15,16,17] : List Int) ∧ jumps ([3,12,15,16,17] : List Int) = true ∧ ∃ l a b r, ([3,12,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_875f2f48bc79 : ¬ Clean ([1,2,3,71,72,73,74] : List Int) ∧ jumps ([1,2,3,71,72,73,74] : List Int) = true ∧ ∃ l a b r, ([1,2,3,71,72,73,74] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_89c15aa5f6a3 : ¬ Clean ([1,2,3,4,5,75] : List Int) ∧ jumps ([1,2,3,4,5,75] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,75] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4750a6a6e536 : ¬ Clean ([1,2,3,4,5,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103] : List Int) ∧ jumps ([1,2,3,4,5,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_26a939ec0c53 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,104] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,104] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,104] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_0f9c5f618521 : ¬ Clean ([1,2,3,3,5,7,9,10,11] : List Int) ∧ doubled ([1,2,3,3,5,7,9,10,11] : List Int) = true ∧ ∃ l r, ([1,2,3,3,5,7,9,10,11] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_c422d3ebf006 : ¬ Clean ([1,3,6,11,12,13,14,15,16] : List Int) ∧ jumps ([1,3,6,11,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,3,6,11,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a930b75d702b : ¬ Clean ([1,2,3,4,5,6,10,11] : List Int) ∧ jumps ([1,2,3,4,5,6,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fb3ab42f0719 : ¬ Clean ([1,3,10,11,12,13,14,15,16,17,18] : List Int) ∧ jumps ([1,3,10,11,12,13,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,3,10,11,12,13,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a33de88f5993 : ¬ Clean ([1,2,3,5,22] : List Int) ∧ jumps ([1,2,3,5,22] : List Int) = true ∧ ∃ l a b r, ([1,2,3,5,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dea2c2434e59 : ¬ Clean ([1,2,3,9,10,11,12,13,14,15] : List Int) ∧ jumps ([1,2,3,9,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,9,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fbb6ed30c1a9 : ¬ Clean ([1,2,19,20,21,22,23,24] : List Int) ∧ jumps ([1,2,19,20,21,22,23,24] : List Int) = true ∧ ∃ l a b r, ([1,2,19,20,21,22,23,24] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_26b4ad04071c : ¬ Clean ([2,4,12,13,16,26] : List Int) ∧ jumps ([2,4,12,13,16,26] : List Int) = true ∧ ∃ l a b r, ([2,4,12,13,16,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_12bf7c9d8919 : ¬ Clean ([7,8,15] : List Int) ∧ jumps ([7,8,15] : List Int) = true ∧ ∃ l a b r, ([7,8,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_3ae5b66e92fb : ¬ Clean ([1,2,2,3,8,9] : List Int) ∧ doubled ([1,2,2,3,8,9] : List Int) = true ∧ ∃ l r, ([1,2,2,3,8,9] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_d5dfaab6dc9c : ¬ Clean ([21,26] : List Int) ∧ jumps ([21,26] : List Int) = true ∧ ∃ l a b r, ([21,26] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_9568a5c11128 : ¬ Clean ([1,4,5,8,9] : List Int) ∧ jumps ([1,4,5,8,9] : List Int) = true ∧ ∃ l a b r, ([1,4,5,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1aa54a7abd22 : ¬ Clean ([8,14] : List Int) ∧ jumps ([8,14] : List Int) = true ∧ ∃ l a b r, ([8,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_77b1cd3ae498 : ¬ Clean ([1,2,3,7,11,12,13,14,15,16,17,18,19] : List Int) ∧ jumps ([1,2,3,7,11,12,13,14,15,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,7,11,12,13,14,15,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3c7a0fcdbac0 : ¬ Clean ([3,5,8,9] : List Int) ∧ jumps ([3,5,8,9] : List Int) = true ∧ ∃ l a b r, ([3,5,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8d67210d45cc : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,50] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,50] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,50] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_96b8d2001ee6 : ¬ Clean ([1,2,5,6,7,8,9,9] : List Int) ∧ doubled ([1,2,5,6,7,8,9,9] : List Int) = true ∧ ∃ l r, ([1,2,5,6,7,8,9,9] : List Int) = l ++ (9 : Int) :: (9 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_2e32e27db349 : ¬ Clean ([4,4,6] : List Int) ∧ doubled ([4,4,6] : List Int) = true ∧ ∃ l r, ([4,4,6] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_dfefaf38a359 : ¬ Clean ([4,6,7,8,8] : List Int) ∧ doubled ([4,6,7,8,8] : List Int) = true ∧ ∃ l r, ([4,6,7,8,8] : List Int) = l ++ (8 : Int) :: (8 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_8c30673ac9c7 : ¬ Clean ([1,2,3,4,29,30,31,32,33,34,35,36,37,38,39,40,41] : List Int) ∧ jumps ([1,2,3,4,29,30,31,32,33,34,35,36,37,38,39,40,41] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,29,30,31,32,33,34,35,36,37,38,39,40,41] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_584acf43c8f5 : ¬ Clean ([1,2,4,10,11] : List Int) ∧ jumps ([1,2,4,10,11] : List Int) = true ∧ ∃ l a b r, ([1,2,4,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_976e3079c112 : ¬ Clean ([1,4,5,8,12,16,18] : List Int) ∧ jumps ([1,4,5,8,12,16,18] : List Int) = true ∧ ∃ l a b r, ([1,4,5,8,12,16,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ab6bfeac1f78 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,51] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,51] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,51] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_3861b029e8fc : ¬ Clean ([3,4,4,4,5] : List Int) ∧ doubled ([3,4,4,4,5] : List Int) = true ∧ ∃ l r, ([3,4,4,4,5] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_8a8c42dc997a : ¬ Clean ([1,5,6,14,15,16,17,18] : List Int) ∧ jumps ([1,5,6,14,15,16,17,18] : List Int) = true ∧ ∃ l a b r, ([1,5,6,14,15,16,17,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_bd687a1bd69b : ¬ Clean ([1,4,5,6,7,8,10,12] : List Int) ∧ jumps ([1,4,5,6,7,8,10,12] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6,7,8,10,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3942d460682d : ¬ Clean ([1,3,4,5,7,10,11] : List Int) ∧ jumps ([1,3,4,5,7,10,11] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,7,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_692abf48ad5e : ¬ Clean ([2,7,12] : List Int) ∧ jumps ([2,7,12] : List Int) = true ∧ ∃ l a b r, ([2,7,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c071ac78f99d : ¬ Clean ([24,43] : List Int) ∧ jumps ([24,43] : List Int) = true ∧ ∃ l a b r, ([24,43] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ff80ea63c999 : ¬ Clean ([1,2,3,4,8,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) ∧ jumps ([1,2,3,4,8,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,8,9,10,11,12,13,14,15,16,17,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_eee2a5af1fc1 : ¬ Clean ([1,3,3,4,4,5,6,7,8,9,10,11,12,13,14] : List Int) ∧ doubled ([1,3,3,4,4,5,6,7,8,9,10,11,12,13,14] : List Int) = true ∧ ∃ l r, ([1,3,3,4,4,5,6,7,8,9,10,11,12,13,14] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_e12ce47d865d : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_21724700681a : ¬ Clean ([3,15,17] : List Int) ∧ jumps ([3,15,17] : List Int) = true ∧ ∃ l a b r, ([3,15,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_60c9ec45946e : ¬ Clean ([4,21] : List Int) ∧ jumps ([4,21] : List Int) = true ∧ ∃ l a b r, ([4,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0e331820f547 : ¬ Clean ([1,5,11,13] : List Int) ∧ jumps ([1,5,11,13] : List Int) = true ∧ ∃ l a b r, ([1,5,11,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ea3cd29455e5 : ¬ Clean ([1,4,19] : List Int) ∧ jumps ([1,4,19] : List Int) = true ∧ ∃ l a b r, ([1,4,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_50192349716a : ¬ Clean ([1,2,3,4,5,6,28,29,30,31,32,33,34,35,36,37,38,39] : List Int) ∧ jumps ([1,2,3,4,5,6,28,29,30,31,32,33,34,35,36,37,38,39] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,28,29,30,31,32,33,34,35,36,37,38,39] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_8e0dce775108 : ¬ Clean ([1,2,4,4,5] : List Int) ∧ doubled ([1,2,4,4,5] : List Int) = true ∧ ∃ l r, ([1,2,4,4,5] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_d47b544c588f : ¬ Clean ([1,5,12] : List Int) ∧ jumps ([1,5,12] : List Int) = true ∧ ∃ l a b r, ([1,5,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_6ae5ea64b0e8 : ¬ Clean ([1,2,3,4,5,6,6,7,8] : List Int) ∧ doubled ([1,2,3,4,5,6,6,7,8] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,6,7,8] : List Int) = l ++ (6 : Int) :: (6 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_76b4577d3f64 : ¬ Clean ([1,4,5,8,10,15,17] : List Int) ∧ jumps ([1,4,5,8,10,15,17] : List Int) = true ∧ ∃ l a b r, ([1,4,5,8,10,15,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ef4edc6bfe52 : ¬ Clean ([1,2,10,11,13,14,15] : List Int) ∧ jumps ([1,2,10,11,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,10,11,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3caa1b80d964 : ¬ Clean ([9,10,13] : List Int) ∧ jumps ([9,10,13] : List Int) = true ∧ ∃ l a b r, ([9,10,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3995ee1b6bd8 : ¬ Clean ([1,3,18,19,21] : List Int) ∧ jumps ([1,3,18,19,21] : List Int) = true ∧ ∃ l a b r, ([1,3,18,19,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_840c57a40435 : ¬ Clean ([2,6,9,13] : List Int) ∧ jumps ([2,6,9,13] : List Int) = true ∧ ∃ l a b r, ([2,6,9,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_955e60650270 : ¬ Clean ([7,10,12,13] : List Int) ∧ jumps ([7,10,12,13] : List Int) = true ∧ ∃ l a b r, ([7,10,12,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_39d458262704 : ¬ Clean ([27,31] : List Int) ∧ jumps ([27,31] : List Int) = true ∧ ∃ l a b r, ([27,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_33a7fbea6798 : ¬ Clean ([2,2,2,3,4,5,6,7,8,9,10] : List Int) ∧ doubled ([2,2,2,3,4,5,6,7,8,9,10] : List Int) = true ∧ ∃ l r, ([2,2,2,3,4,5,6,7,8,9,10] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_6152f34652cc : ¬ Clean ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) ∧ jumps ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_e6beb564c64a : ¬ Clean ([2,3,4,4] : List Int) ∧ doubled ([2,3,4,4] : List Int) = true ∧ ∃ l r, ([2,3,4,4] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_aa677dba0e2b : ¬ Clean ([13,36] : List Int) ∧ jumps ([13,36] : List Int) = true ∧ ∃ l a b r, ([13,36] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cf6151e42bce : ¬ Clean ([1,2,12,13,14,15,16,17] : List Int) ∧ jumps ([1,2,12,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,12,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1e94bdcd704f : ¬ Clean ([1,2,3,4,12,13,14,15,16,17,18,19] : List Int) ∧ jumps ([1,2,3,4,12,13,14,15,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,12,13,14,15,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b9f2597ed907 : ¬ Clean ([1,2,3,10,11,12,13,14,15] : List Int) ∧ jumps ([1,2,3,10,11,12,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,10,11,12,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cbdb53dac3ba : ¬ Clean ([1,3,4,6,7,8,9,10,11,12,13,14,15,16,18] : List Int) ∧ jumps ([1,3,4,6,7,8,9,10,11,12,13,14,15,16,18] : List Int) = true ∧ ∃ l a b r, ([1,3,4,6,7,8,9,10,11,12,13,14,15,16,18] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_152458b305b6 : ¬ Clean ([1,2,3,4,5,13,14] : List Int) ∧ jumps ([1,2,3,4,5,13,14] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,13,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5be1a134a180 : ¬ Clean ([1,2,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45] : List Int) ∧ jumps ([1,2,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45] : List Int) = true ∧ ∃ l a b r, ([1,2,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_aa7bab1e5c9c : ¬ Clean ([1,2,3,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68] : List Int) ∧ jumps ([1,2,3,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68] : List Int) = true ∧ ∃ l a b r, ([1,2,3,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_573938cac953 : ¬ Clean ([1,2,2,2,4,5] : List Int) ∧ doubled ([1,2,2,2,4,5] : List Int) = true ∧ ∃ l r, ([1,2,2,2,4,5] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_da3150d7fe8f : ¬ Clean ([1,2,3,4,28,29,30] : List Int) ∧ jumps ([1,2,3,4,28,29,30] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,28,29,30] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b87cd02889a8 : ¬ Clean ([1,2,63,64,65,66] : List Int) ∧ jumps ([1,2,63,64,65,66] : List Int) = true ∧ ∃ l a b r, ([1,2,63,64,65,66] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_209734149157 : ¬ Clean ([1,2,67,68,69,70,71,72] : List Int) ∧ jumps ([1,2,67,68,69,70,71,72] : List Int) = true ∧ ∃ l a b r, ([1,2,67,68,69,70,71,72] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_c98a4c1fb6f4 : ¬ Clean ([1,2,2,4,11,12] : List Int) ∧ doubled ([1,2,2,4,11,12] : List Int) = true ∧ ∃ l r, ([1,2,2,4,11,12] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_2150fda0fb78 : ¬ Clean ([1,3,3,10] : List Int) ∧ doubled ([1,3,3,10] : List Int) = true ∧ ∃ l r, ([1,3,3,10] : List Int) = l ++ (3 : Int) :: (3 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_d0b872e0a84d : ¬ Clean ([1,2,51,52,53,54] : List Int) ∧ jumps ([1,2,51,52,53,54] : List Int) = true ∧ ∃ l a b r, ([1,2,51,52,53,54] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a37a536aba88 : ¬ Clean ([1,2,3,42,43,44,45] : List Int) ∧ jumps ([1,2,3,42,43,44,45] : List Int) = true ∧ ∃ l a b r, ([1,2,3,42,43,44,45] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_72f4d354703b : ¬ Clean ([1,2,46,47] : List Int) ∧ jumps ([1,2,46,47] : List Int) = true ∧ ∃ l a b r, ([1,2,46,47] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a0fe07c9f5ee : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,49] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,49] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,49] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_21922ba44a6b : ¬ Clean ([1,2,60,61,62] : List Int) ∧ jumps ([1,2,60,61,62] : List Int) = true ∧ ∃ l a b r, ([1,2,60,61,62] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_558e5b45cb10 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,63] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,11,12,63] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,11,12,63] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_56fae1000510 : ¬ Clean ([1,2,77,78] : List Int) ∧ jumps ([1,2,77,78] : List Int) = true ∧ ∃ l a b r, ([1,2,77,78] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ec9b553fd1cf : ¬ Clean ([1,2,3,4,79] : List Int) ∧ jumps ([1,2,3,4,79] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,79] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_b47e281b86f5 : ¬ Clean ([1,2,3,80] : List Int) ∧ jumps ([1,2,3,80] : List Int) = true ∧ ∃ l a b r, ([1,2,3,80] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2c1d1f36ed2c : ¬ Clean ([1,2,3,4,5,81] : List Int) ∧ jumps ([1,2,3,4,5,81] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,81] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_85f885371588 : ¬ Clean ([1,2,3,12,13,14,15,16,17,18,19] : List Int) ∧ jumps ([1,2,3,12,13,14,15,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,12,13,14,15,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d5ab259cc489 : ¬ Clean ([1,2,3,4,6,8] : List Int) ∧ jumps ([1,2,3,4,6,8] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,6,8] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_cec50e03c41a : ¬ Clean ([1,2,3,4,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58] : List Int) ∧ jumps ([1,2,3,4,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c14fdfe9aba7 : ¬ Clean ([1,2,3,4,18,19,20] : List Int) ∧ jumps ([1,2,3,4,18,19,20] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,18,19,20] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_5c540ab53446 : ¬ Clean ([1,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113] : List Int) ∧ jumps ([1,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113] : List Int) = true ∧ ∃ l a b r, ([1,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_269775363174 : ¬ Clean ([1,7,15,18,23] : List Int) ∧ jumps ([1,7,15,18,23] : List Int) = true ∧ ∃ l a b r, ([1,7,15,18,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3191bd6895e9 : ¬ Clean ([1,4,5,6,9,10,11,18,19,20,23] : List Int) ∧ jumps ([1,4,5,6,9,10,11,18,19,20,23] : List Int) = true ∧ ∃ l a b r, ([1,4,5,6,9,10,11,18,19,20,23] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a1badbeca9be : ¬ Clean ([1,7,8,9,14,17,26,27] : List Int) ∧ jumps ([1,7,8,9,14,17,26,27] : List Int) = true ∧ ∃ l a b r, ([1,7,8,9,14,17,26,27] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_3b3299b19500 : ¬ Clean ([1,4,28,29] : List Int) ∧ jumps ([1,4,28,29] : List Int) = true ∧ ∃ l a b r, ([1,4,28,29] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_dfb3b814a56f : ¬ Clean ([1,2,4,5,6,7,10,11,12] : List Int) ∧ jumps ([1,2,4,5,6,7,10,11,12] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8a4e5725ddf0 : ¬ Clean ([1,2,13,14,15,16] : List Int) ∧ jumps ([1,2,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_d085f25a6987 : ¬ Clean ([1,3,4,5,6,10,11] : List Int) ∧ jumps ([1,3,4,5,6,10,11] : List Int) = true ∧ ∃ l a b r, ([1,3,4,5,6,10,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6ccc0b8da9bd : ¬ Clean ([1,2,3,4,13,14,15,16,17] : List Int) ∧ jumps ([1,2,3,4,13,14,15,16,17] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,13,14,15,16,17] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_91a733ee2be3 : ¬ Clean ([1,2,5,6,8,9] : List Int) ∧ jumps ([1,2,5,6,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,5,6,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_413256ed027d : ¬ Clean ([6,7,8,9,10,12] : List Int) ∧ jumps ([6,7,8,9,10,12] : List Int) = true ∧ ∃ l a b r, ([6,7,8,9,10,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_603bfacf7557 : ¬ Clean ([1,2,3,4,12,13,14,15,16] : List Int) ∧ jumps ([1,2,3,4,12,13,14,15,16] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,12,13,14,15,16] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_c45e896ac3b6 : ¬ Clean ([1,2,3,4,5,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193] : List Int) ∧ jumps ([1,2,3,4,5,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_2f8e02f9c9ed : ¬ Clean ([1,2,3,13,14,15] : List Int) ∧ jumps ([1,2,3,13,14,15] : List Int) = true ∧ ∃ l a b r, ([1,2,3,13,14,15] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_acc79dba213c : ¬ Clean ([3,9,19] : List Int) ∧ jumps ([3,9,19] : List Int) = true ∧ ∃ l a b r, ([3,9,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_91debe5cde04 : ¬ Clean ([8,11,12] : List Int) ∧ jumps ([8,11,12] : List Int) = true ∧ ∃ l a b r, ([8,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_66dea89cedad : ¬ Clean ([1,2,3,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36] : List Int) ∧ jumps ([1,2,3,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36] : List Int) = true ∧ ∃ l a b r, ([1,2,3,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_0472e401bf95 : ¬ Clean ([1,30,31,34] : List Int) ∧ jumps ([1,30,31,34] : List Int) = true ∧ ∃ l a b r, ([1,30,31,34] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6c5dd4593d55 : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6a83ea3d0e9d : ¬ Clean ([1,2,3,4,5,6,7,36,37,38,39,40,41,42,43,44,45,46,47,48] : List Int) ∧ jumps ([1,2,3,4,5,6,7,36,37,38,39,40,41,42,43,44,45,46,47,48] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,36,37,38,39,40,41,42,43,44,45,46,47,48] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f917a0edaacd : ¬ Clean ([4,5,6,7,8,9,10,11,14] : List Int) ∧ jumps ([4,5,6,7,8,9,10,11,14] : List Int) = true ∧ ∃ l a b r, ([4,5,6,7,8,9,10,11,14] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_6fcd706c8aeb : ¬ Clean ([4,6,12] : List Int) ∧ jumps ([4,6,12] : List Int) = true ∧ ∃ l a b r, ([4,6,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_4f8e1814040e : ¬ Clean ([14,15,16,17,18,19,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36,37,39,41,42,45,46,48,51,52,53,54,58,59,61,62,63,64,65,66,67,68,69,71,72,73,74,75,76,77,78,79,81,82,83,84,85,86] : List Int) ∧ jumps ([14,15,16,17,18,19,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36,37,39,41,42,45,46,48,51,52,53,54,58,59,61,62,63,64,65,66,67,68,69,71,72,73,74,75,76,77,78,79,81,82,83,84,85,86] : List Int) = true ∧ ∃ l a b r, ([14,15,16,17,18,19,21,22,23,24,25,26,27,28,29,31,32,33,34,35,36,37,39,41,42,45,46,48,51,52,53,54,58,59,61,62,63,64,65,66,67,68,69,71,72,73,74,75,76,77,78,79,81,82,83,84,85,86] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8d4e104d95e4 : ¬ Clean ([1,88,89,91,92,93,94,95,96,97,98,99] : List Int) ∧ jumps ([1,88,89,91,92,93,94,95,96,97,98,99] : List Int) = true ∧ ∃ l a b r, ([1,88,89,91,92,93,94,95,96,97,98,99] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_fc2e82788eb6 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,13] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,10,13] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,10,13] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_b69af6fba0de : ¬ Clean ([1,2,3,4,4,5,6,7,8,9,10] : List Int) ∧ doubled ([1,2,3,4,4,5,6,7,8,9,10] : List Int) = true ∧ ∃ l r, ([1,2,3,4,4,5,6,7,8,9,10] : List Int) = l ++ (4 : Int) :: (4 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_67af9c82f3f4 : ¬ Clean ([1,2,3,4,5,6,8,9,11,12,13,14,15,16,17,18,19] : List Int) ∧ jumps ([1,2,3,4,5,6,8,9,11,12,13,14,15,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,8,9,11,12,13,14,15,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_1a7e09f55ddd : ¬ Clean ([1,2,4,5,6,7,9,11] : List Int) ∧ jumps ([1,2,4,5,6,7,9,11] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,6,7,9,11] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_400a741413c6 : ¬ Clean ([1,2,4,5,7,8,9] : List Int) ∧ jumps ([1,2,4,5,7,8,9] : List Int) = true ∧ ∃ l a b r, ([1,2,4,5,7,8,9] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_83cdcdd5c39a : ¬ Clean ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19] : List Int) ∧ jumps ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([1,2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_f02fa1d877d9 : ¬ Clean ([2,3,5,6,8,9,10,11,12] : List Int) ∧ jumps ([2,3,5,6,8,9,10,11,12] : List Int) = true ∧ ∃ l a b r, ([2,3,5,6,8,9,10,11,12] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_ecf888999366 : ¬ Clean ([1,2,7,70] : List Int) ∧ jumps ([1,2,7,70] : List Int) = true ∧ ∃ l a b r, ([1,2,7,70] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_734e46352402 : ¬ Clean ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,45,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120] : List Int) ∧ doubled ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,45,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120] : List Int) = true ∧ ∃ l r, ([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,45,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120] : List Int) = l ++ (45 : Int) :: (45 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_b7ee6c7500cb : ¬ Clean ([10,11,12,13,14,15,16,17,18,19,20,21,47,48,49,50,52,53,54,55,56,57,58,59,60,61] : List Int) ∧ jumps ([10,11,12,13,14,15,16,17,18,19,20,21,47,48,49,50,52,53,54,55,56,57,58,59,60,61] : List Int) = true ∧ ∃ l a b r, ([10,11,12,13,14,15,16,17,18,19,20,21,47,48,49,50,52,53,54,55,56,57,58,59,60,61] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_408e147d4e0a : ¬ Clean ([1,22,59,97,134,169,202,238,274,310,347,384,421] : List Int) ∧ jumps ([1,22,59,97,134,169,202,238,274,310,347,384,421] : List Int) = true ∧ ∃ l a b r, ([1,22,59,97,134,169,202,238,274,310,347,384,421] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_8763d022e1aa : ¬ Clean ([60,61,84,94,102,114,183] : List Int) ∧ jumps ([60,61,84,94,102,114,183] : List Int) = true ∧ ∃ l a b r, ([60,61,84,94,102,114,183] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_628e6b3f82f1 : ¬ Clean ([63,69,73,90] : List Int) ∧ jumps ([63,69,73,90] : List Int) = true ∧ ∃ l a b r, ([63,69,73,90] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_a561823db360 : ¬ Clean ([74,80] : List Int) ∧ jumps ([74,80] : List Int) = true ∧ ∃ l a b r, ([74,80] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_02ed86805783 : ¬ Clean ([76,107] : List Int) ∧ jumps ([76,107] : List Int) = true ∧ ∃ l a b r, ([76,107] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_436511fbd4ff : ¬ Clean ([5,5,5,5,5,5,5] : List Int) ∧ doubled ([5,5,5,5,5,5,5] : List Int) = true ∧ ∃ l r, ([5,5,5,5,5,5,5] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_repeat_462c028e6d4e : ¬ Clean ([2,3,4,5,5] : List Int) ∧ doubled ([2,3,4,5,5] : List Int) = true ∧ ∃ l r, ([2,3,4,5,5] : List Int) = l ++ (5 : Int) :: (5 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_46ed4cc09847 : ¬ Clean ([2,3,20,22] : List Int) ∧ jumps ([2,3,20,22] : List Int) = true ∧ ∃ l a b r, ([2,3,20,22] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_repeat_6064628adf7f : ¬ Clean ([1,2,2,2,3,5] : List Int) ∧ doubled ([1,2,2,2,3,5] : List Int) = true ∧ ∃ l r, ([1,2,2,2,3,5] : List Int) = l ++ (2 : Int) :: (2 : Int) :: r :=
  repeat_defect _ _ (by decide +kernel)
theorem par_jump_e9a6b6986a99 : ¬ Clean ([1,5,9,13,14,22,24,27,31] : List Int) ∧ jumps ([1,5,9,13,14,22,24,27,31] : List Int) = true ∧ ∃ l a b r, ([1,5,9,13,14,22,24,27,31] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
theorem par_jump_296b3a169075 : ¬ Clean ([6,10,11,12,13,14,15,16,17,18,19] : List Int) ∧ jumps ([6,10,11,12,13,14,15,16,17,18,19] : List Int) = true ∧ ∃ l a b r, ([6,10,11,12,13,14,15,16,17,18,19] : List Int) = l ++ a :: b :: r ∧ ∃ z, a < z ∧ z < b :=
  jump_defect _ (by decide +kernel)
/-- 31.4.2015 is not a Gregorian date: month 4 of 2015 has fewer than 31 days. -/
theorem date_2015_4_31 : ¬ greg 2015 4 31 ∧ monthDays 2015 4 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.9.2001 is not a Gregorian date: month 9 of 2001 has fewer than 31 days. -/
theorem date_2001_9_31 : ¬ greg 2001 9 31 ∧ monthDays 2001 9 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 30.2.1990 is not a Gregorian date: month 2 of 1990 has fewer than 30 days. -/
theorem date_1990_2_30 : ¬ greg 1990 2 30 ∧ monthDays 1990 2 < 30 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.9.2002 is not a Gregorian date: month 9 of 2002 has fewer than 31 days. -/
theorem date_2002_9_31 : ¬ greg 2002 9 31 ∧ monthDays 2002 9 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.6.2000 is not a Gregorian date: month 6 of 2000 has fewer than 31 days. -/
theorem date_2000_6_31 : ¬ greg 2000 6 31 ∧ monthDays 2000 6 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.4.2006 is not a Gregorian date: month 4 of 2006 has fewer than 31 days. -/
theorem date_2006_4_31 : ¬ greg 2006 4 31 ∧ monthDays 2006 4 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.6.2020 is not a Gregorian date: month 6 of 2020 has fewer than 31 days. -/
theorem date_2020_6_31 : ¬ greg 2020 6 31 ∧ monthDays 2020 6 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.6.2014 is not a Gregorian date: month 6 of 2014 has fewer than 31 days. -/
theorem date_2014_6_31 : ¬ greg 2014 6 31 ∧ monthDays 2014 6 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.4.1996 is not a Gregorian date: month 4 of 1996 has fewer than 31 days. -/
theorem date_1996_4_31 : ¬ greg 1996 4 31 ∧ monthDays 1996 4 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.9.2009 is not a Gregorian date: month 9 of 2009 has fewer than 31 days. -/
theorem date_2009_9_31 : ¬ greg 2009 9 31 ∧ monthDays 2009 9 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.11.2017 is not a Gregorian date: month 11 of 2017 has fewer than 31 days. -/
theorem date_2017_11_31 : ¬ greg 2017 11 31 ∧ monthDays 2017 11 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.6.1999 is not a Gregorian date: month 6 of 1999 has fewer than 31 days. -/
theorem date_1999_6_31 : ¬ greg 1999 6 31 ∧ monthDays 1999 6 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.9.2010 is not a Gregorian date: month 9 of 2010 has fewer than 31 days. -/
theorem date_2010_9_31 : ¬ greg 2010 9 31 ∧ monthDays 2010 9 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.6.2006 is not a Gregorian date: month 6 of 2006 has fewer than 31 days. -/
theorem date_2006_6_31 : ¬ greg 2006 6 31 ∧ monthDays 2006 6 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.6.2016 is not a Gregorian date: month 6 of 2016 has fewer than 31 days. -/
theorem date_2016_6_31 : ¬ greg 2016 6 31 ∧ monthDays 2016 6 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.6.2005 is not a Gregorian date: month 6 of 2005 has fewer than 31 days. -/
theorem date_2005_6_31 : ¬ greg 2005 6 31 ∧ monthDays 2005 6 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.6.1997 is not a Gregorian date: month 6 of 1997 has fewer than 31 days. -/
theorem date_1997_6_31 : ¬ greg 1997 6 31 ∧ monthDays 1997 6 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.9.2006 is not a Gregorian date: month 9 of 2006 has fewer than 31 days. -/
theorem date_2006_9_31 : ¬ greg 2006 9 31 ∧ monthDays 2006 9 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.9.2011 is not a Gregorian date: month 9 of 2011 has fewer than 31 days. -/
theorem date_2011_9_31 : ¬ greg 2011 9 31 ∧ monthDays 2011 9 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.11.2010 is not a Gregorian date: month 11 of 2010 has fewer than 31 days. -/
theorem date_2010_11_31 : ¬ greg 2010 11 31 ∧ monthDays 2010 11 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.9.2014 is not a Gregorian date: month 9 of 2014 has fewer than 31 days. -/
theorem date_2014_9_31 : ¬ greg 2014 9 31 ∧ monthDays 2014 9 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
/-- 31.11.2018 is not a Gregorian date: month 11 of 2018 has fewer than 31 days. -/
theorem date_2018_11_31 : ¬ greg 2018 11 31 ∧ monthDays 2018 11 < 31 := ⟨(calendar_spec _ _ _).mp (by decide), by decide⟩
end National.DefRO
