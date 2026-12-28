-- proof-id: pf-d29a7eea3f3e
-- The text behind each theorem is in formal/admission/repair/README.md, table 2. The 31 whose answer is `true` are about copies altered on purpose: the law has no such fault.
import Juris
open Juris
-- Extract the proposition to the RIGHT of a proved equivalence from a Boolean program.
def verifiedClaim {b : Bool} {P : Prop} (_ : b = true ↔ P) (sign : Bool) := if sign then P else ¬ P
theorem checked {b : Bool} {P : Prop} {cert : b = true ↔ P} {sign : Bool} (h : b = sign) :
    verifiedClaim cert sign := by
  cases sign <;> simp [verifiedClaim,←cert,h]
#print axioms checked
theorem q_d6ec7f7ce68b87b5a2df48c6d995d6f156e227f67590c8a9b85707d21dfcae92 : verifiedClaim (jump_spec [117, 118, 119, 120]) false := by
  apply checked; decide +kernel
#print axioms q_d6ec7f7ce68b87b5a2df48c6d995d6f156e227f67590c8a9b85707d21dfcae92
theorem q_68c3f19a9c762b988348b06b437866ccf36a9525f832f86e1a6b56321e937aa8 : verifiedClaim (duplicate_spec ([[49, 48, 50], [49, 48, 51], [49, 48, 52], [49, 48, 53]] : List (List Nat))) false := by
  apply checked; decide +kernel
#print axioms q_68c3f19a9c762b988348b06b437866ccf36a9525f832f86e1a6b56321e937aa8
theorem q_4cd08e294e37c548be797c9d971f724614d2a1f53c86e726749ea97717120834 : verifiedClaim (doubled_spec ([[114, 97, 116, 104, 101, 114], [116, 104, 97, 110], [116, 104, 101], [112, 111, 119, 101, 114], [116, 111], [114, 117, 108, 101]] : List (List Nat))) false := by
  apply checked; decide +kernel
#print axioms q_4cd08e294e37c548be797c9d971f724614d2a1f53c86e726749ea97717120834
theorem q_779b83d20f34e16c21a9333c9da2885f4bec58dbc0b7b0b64a2c5399693ce163 : verifiedClaim (duplicate_spec ([[57, 52], [57, 53], [57, 54], [57, 55]] : List (List Nat))) false := by
  apply checked; decide +kernel
#print axioms q_779b83d20f34e16c21a9333c9da2885f4bec58dbc0b7b0b64a2c5399693ce163
theorem q_669d4f11332f584053f5d7802d08b801d0d228652770275a75b6693c61a8b82a : verifiedClaim (jump_spec [94, 95, 96, 97]) false := by
  apply checked; decide +kernel
#print axioms q_669d4f11332f584053f5d7802d08b801d0d228652770275a75b6693c61a8b82a
theorem q_01c681669ae27b3862739415c8684e09981781e61815810d6f7ddead0ebdd238 : verifiedClaim (doubled_spec ([[107, 100, 121], [115, 101], [117, 106, 97, 108], [117, 106, 97, 108], [102, 117, 110, 107, 99, 101], [115, 111, 117, 100, 99, 101], [110, 101, 98, 111], [106, 105, 110, 233], [102, 117, 110, 107, 99, 101]] : List (List Nat))) true := by
  apply checked; decide +kernel
#print axioms q_01c681669ae27b3862739415c8684e09981781e61815810d6f7ddead0ebdd238
theorem q_acd918a40a5e4ac1e7a6a22d748c517e193cec1c70dd9998b7b49877ef4a92b5 : verifiedClaim (omission_spec ([[102, 111, 114], [114, 101, 103, 117, 108, 97, 116, 105, 110, 103], [116, 104, 101], [112, 114, 97, 99, 116, 105, 99, 101], [97, 110, 100], [112, 114, 111, 99, 101, 101, 100, 105, 110, 103, 115], [111, 102], [115, 117, 99, 104]] : List (List Nat)) [[102, 111, 114], [114, 101, 103, 117, 108, 97, 116, 105, 110, 103], [116, 104, 101], [112, 114, 97, 99, 116, 105, 99, 101], [97, 110, 100], [112, 114, 111, 99, 101, 101, 100, 105, 110, 103, 115], [111, 102], [115, 117, 99, 104]]) false := by
  apply checked; decide +kernel
#print axioms q_acd918a40a5e4ac1e7a6a22d748c517e193cec1c70dd9998b7b49877ef4a92b5
theorem q_e878723b29ec13fc270d16cfe5179262db3f63df57da663f2b7c995f64054fce : verifiedClaim (jump_spec [110, 112, 113]) true := by
  apply checked; decide +kernel
#print axioms q_e878723b29ec13fc270d16cfe5179262db3f63df57da663f2b7c995f64054fce
theorem q_fdc375edbcd96aa068cec95b8353ab8c8e06f81265e7731bd9162d9953bb7364 : verifiedClaim (doubled_spec ([[1084, 1086, 1078, 1077], [1076, 1072], [1089, 1077], [1089, 1077], [1082, 1086, 1088, 1080, 1089, 1090, 1080], [1074, 1086], [1089, 1086, 1075, 1083, 1072, 1089, 1085, 1086, 1089, 1090], [1089, 1086]] : List (List Nat))) true := by
  apply checked; decide +kernel
#print axioms q_fdc375edbcd96aa068cec95b8353ab8c8e06f81265e7731bd9162d9953bb7364
theorem q_7df5ad7688c037dfe2212bb2f3193829e60ea0818085d4cb9ad5743794db922b : verifiedClaim (omission_spec ([[1084, 1086, 1078, 1077], [1076, 1072], [1089, 1077], [1082, 1086, 1088, 1080, 1089, 1090, 1080], [1074, 1086], [1089, 1086, 1075, 1083, 1072, 1089, 1085, 1086, 1089, 1090], [1089, 1086]] : List (List Nat)) [[1084, 1086, 1078, 1077], [1076, 1072], [1089, 1077], [1082, 1086, 1088, 1080, 1089, 1090, 1080], [1074, 1086], [1089, 1086, 1075, 1083, 1072, 1089, 1085, 1086, 1089, 1090], [1089, 1086]]) false := by
  apply checked; decide +kernel
#print axioms q_7df5ad7688c037dfe2212bb2f3193829e60ea0818085d4cb9ad5743794db922b
theorem q_2ef583d8fc4cb4436525cb0f6110790962394a69a8ff5ba5b107edd5d801de73 : verifiedClaim (omission_spec ([[1089, 1086, 1089, 1090, 1086, 1112, 1073, 1072], [1085, 1072, 1089, 1090, 1072, 1087, 1091, 1074, 1072], [1087, 1088, 1077, 1090, 1089, 1090, 1086, 1080], [1085, 1077, 1087, 1086, 1089, 1088, 1077, 1076, 1085, 1072], [1074, 1086, 1077, 1085, 1072], [1086, 1087, 1072, 1089, 1085, 1086, 1089, 1090], [1086, 1076]] : List (List Nat)) [[1089, 1086, 1089, 1090, 1086, 1112, 1073, 1072], [1085, 1072, 1089, 1090, 1072, 1087, 1091, 1074, 1072], [1082, 1086, 1075, 1072], [1087, 1088, 1077, 1090, 1089, 1090, 1086, 1080], [1085, 1077, 1087, 1086, 1089, 1088, 1077, 1076, 1085, 1072], [1074, 1086, 1077, 1085, 1072], [1086, 1087, 1072, 1089, 1085, 1086, 1089, 1090], [1086, 1076]]) true := by
  apply checked; decide +kernel
#print axioms q_2ef583d8fc4cb4436525cb0f6110790962394a69a8ff5ba5b107edd5d801de73
theorem q_2d382cecdfe16c75a6ad9cee13f09b71e577302a69ae47463b4dfbbf1862d115 : verifiedClaim (jump_spec [108, 109, 110, 111]) false := by
  apply checked; decide +kernel
#print axioms q_2d382cecdfe16c75a6ad9cee13f09b71e577302a69ae47463b4dfbbf1862d115
theorem q_c606fe1319ffa461612fa93d5180ed9aef320a535519b032b4581d1bd433bc38 : verifiedClaim (jump_spec [75, 77, 78]) true := by
  apply checked; decide +kernel
#print axioms q_c606fe1319ffa461612fa93d5180ed9aef320a535519b032b4581d1bd433bc38
theorem q_2d117880389b40f03542966711c3d08546cfcce790b3a6c5f2a0af9bf8209095 : verifiedClaim (doubled_spec ([[100, 101], [112, 101, 114, 99, 101, 118, 111, 105, 114], [108, 101, 115], [105, 109, 112, 244, 116, 115], [101, 116], [111, 117, 118, 114, 101], [112, 97, 114], [100, 233, 99, 114, 101, 116]] : List (List Nat))) false := by
  apply checked; decide +kernel
#print axioms q_2d117880389b40f03542966711c3d08546cfcce790b3a6c5f2a0af9bf8209095
theorem q_eed677fb9192c60187be816efd5f51907d62370dfdad26cbc1eda0e5d36e83fe : verifiedClaim (doubled_spec ([[108, 101], [97, 100, 117, 99, 101], [110, 101, 238, 110, 116, 226, 114, 122, 105, 97, 116], [110, 101, 238, 110, 116, 226, 114, 122, 105, 97, 116], [108, 97], [99, 117, 110, 111, 537, 116, 105, 110, 539, 97]] : List (List Nat))) true := by
  apply checked; decide +kernel
#print axioms q_eed677fb9192c60187be816efd5f51907d62370dfdad26cbc1eda0e5d36e83fe
theorem q_e4626079aea498f470e8bfee923e5e2db7307809aeb48086c783d2b0edf87a24 : verifiedClaim (omission_spec ([[100, 101], [112, 101, 114, 99, 101, 118, 111, 105, 114], [108, 101, 115], [105, 109, 112, 244, 116, 115], [101, 116], [111, 117, 118, 114, 101], [112, 97, 114], [100, 233, 99, 114, 101, 116]] : List (List Nat)) [[100, 101], [112, 101, 114, 99, 101, 118, 111, 105, 114], [108, 101, 115], [105, 109, 112, 244, 116, 115], [101, 116], [111, 117, 118, 114, 101], [112, 97, 114], [100, 233, 99, 114, 101, 116]]) false := by
  apply checked; decide +kernel
#print axioms q_e4626079aea498f470e8bfee923e5e2db7307809aeb48086c783d2b0edf87a24
theorem q_161b6af97b02f0e6e40b530ad1551a8bfb6cdaf8f96f6676be13035541236c6e : verifiedClaim (compare_spec ([50] : List Nat) [50]) false := by
  apply checked; decide +kernel
#print axioms q_161b6af97b02f0e6e40b530ad1551a8bfb6cdaf8f96f6676be13035541236c6e
theorem q_ef4d2a35ea42309f046bbce441e4794ed0ba630efc3e02201842d4263eda401b : verifiedClaim (compare_spec ([57, 55] : List Nat) [51, 55]) true := by
  apply checked; decide +kernel
#print axioms q_ef4d2a35ea42309f046bbce441e4794ed0ba630efc3e02201842d4263eda401b
theorem q_1e6fe97207575398cf5efb5654b13b3b8645118e7a6f2d5c041e23d17dc1d82c : verifiedClaim (calendar_spec 1987 12 31) false := by
  apply checked; decide +kernel
#print axioms q_1e6fe97207575398cf5efb5654b13b3b8645118e7a6f2d5c041e23d17dc1d82c
theorem q_80c413e4497515267d62736f19138dd910a651d6a6fe598544db4b4a2ca81702 : verifiedClaim (compare_spec ([57, 57] : List Nat) [56, 57]) true := by
  apply checked; decide +kernel
#print axioms q_80c413e4497515267d62736f19138dd910a651d6a6fe598544db4b4a2ca81702
theorem q_4c816b63a8c809180dd904d7a25ba29a379a6a6ebb06e9bc6d0b3e9a0aaad45e : verifiedClaim (compare_spec ([50, 53] : List Nat) [57, 53]) true := by
  apply checked; decide +kernel
#print axioms q_4c816b63a8c809180dd904d7a25ba29a379a6a6ebb06e9bc6d0b3e9a0aaad45e
theorem q_9f65bda2315f725bad68708c72046cee49ef07a4e677f867d2fc8ba5e62645d5 : verifiedClaim (compare_spec ([49, 49] : List Nat) [49, 49]) false := by
  apply checked; decide +kernel
#print axioms q_9f65bda2315f725bad68708c72046cee49ef07a4e677f867d2fc8ba5e62645d5
theorem q_b5877fc80b6d73dd3b96094eddb753e362d5a5ef0802b0994b3628d09e169b18 : verifiedClaim (compare_spec ([49, 49] : List Nat) [57, 49]) true := by
  apply checked; decide +kernel
#print axioms q_b5877fc80b6d73dd3b96094eddb753e362d5a5ef0802b0994b3628d09e169b18
theorem q_720f0980c74f2bf726a35c994c00225b0767292fee4e67b4e8c7a73702258ef9 : verifiedClaim (compare_spec ([50, 53] : List Nat) [50, 53]) false := by
  apply checked; decide +kernel
#print axioms q_720f0980c74f2bf726a35c994c00225b0767292fee4e67b4e8c7a73702258ef9
theorem q_fd5a99d87e54db38c2bbb6d678b79c31cd1ee496c9fc4f57baeae5edaa4a9051 : verifiedClaim (compare_spec ([57, 48] : List Nat) [56, 48]) true := by
  apply checked; decide +kernel
#print axioms q_fd5a99d87e54db38c2bbb6d678b79c31cd1ee496c9fc4f57baeae5edaa4a9051
theorem q_50a8418092b0ab972febed439cab713cad8a3c41ee1066c68df663bb48afffd9 : verifiedClaim (compare_spec ([54, 50] : List Nat) [54, 50]) false := by
  apply checked; decide +kernel
#print axioms q_50a8418092b0ab972febed439cab713cad8a3c41ee1066c68df663bb48afffd9
theorem q_34ad920dfd7c045a463be47c8ae9f9a407486acc459fa074e046477821fa5d94 : verifiedClaim (compare_spec ([54, 50] : List Nat) [57, 50]) true := by
  apply checked; decide +kernel
#print axioms q_34ad920dfd7c045a463be47c8ae9f9a407486acc459fa074e046477821fa5d94
theorem q_85392ff548f02d05b2cdda45d8fe8ee431a2cc1921a1bb2518473b0ff2f691b6 : verifiedClaim (compare_spec ([53, 48] : List Nat) [57, 48]) true := by
  apply checked; decide +kernel
#print axioms q_85392ff548f02d05b2cdda45d8fe8ee431a2cc1921a1bb2518473b0ff2f691b6
theorem q_38800435760f1cfffdf5f7872cdb114a0e110db8a3ab611e0108a64719c32a6f : verifiedClaim (compare_spec ([49, 54] : List Nat) [49, 54]) false := by
  apply checked; decide +kernel
#print axioms q_38800435760f1cfffdf5f7872cdb114a0e110db8a3ab611e0108a64719c32a6f
theorem q_0440a2939dd6c036c96b2e236ada3537fbde5608acfb32949e6a51c0df96be8c : verifiedClaim (compare_spec ([56, 56] : List Nat) [57, 56]) true := by
  apply checked; decide +kernel
#print axioms q_0440a2939dd6c036c96b2e236ada3537fbde5608acfb32949e6a51c0df96be8c
theorem q_14a0c80dadcb7645ee6f83ff538eae8b42efbf88ea5792ca9e092606e91295ed : verifiedClaim (calendar_spec 2008 7 23) false := by
  apply checked; decide +kernel
#print axioms q_14a0c80dadcb7645ee6f83ff538eae8b42efbf88ea5792ca9e092606e91295ed
theorem q_a813a9e7286b08a57b26e8736007cfbfa189ca90b92af47e1f4bb6399fd82ba3 : verifiedClaim (calendar_spec 2008 7 39) true := by
  apply checked; decide +kernel
#print axioms q_a813a9e7286b08a57b26e8736007cfbfa189ca90b92af47e1f4bb6399fd82ba3
theorem q_6ebc84b423cbb120f174186e30b4672c4149c83a265817ca7e21add500323b63 : verifiedClaim (calendar_spec 1972 8 39) true := by
  apply checked; decide +kernel
#print axioms q_6ebc84b423cbb120f174186e30b4672c4149c83a265817ca7e21add500323b63
theorem q_e705c985cec47f9daa6fdba5268305bf8ecd301f2c0bd81ce03ea4c246e8c8ee : verifiedClaim (calendar_spec 2013 11 28) false := by
  apply checked; decide +kernel
#print axioms q_e705c985cec47f9daa6fdba5268305bf8ecd301f2c0bd81ce03ea4c246e8c8ee
theorem q_9897bbcf9b0bdd06e836e5835144347b84aeff9b49a23a8114b257b2d16d2886 : verifiedClaim (calendar_spec 2025 6 16) false := by
  apply checked; decide +kernel
#print axioms q_9897bbcf9b0bdd06e836e5835144347b84aeff9b49a23a8114b257b2d16d2886
theorem q_257038c07d46a20410f2b6ec540d8f1befcdd2d139f9cd18c97dbbf4cf935094 : verifiedClaim (compare_spec ([51, 51] : List Nat) [51, 51]) false := by
  apply checked; decide +kernel
#print axioms q_257038c07d46a20410f2b6ec540d8f1befcdd2d139f9cd18c97dbbf4cf935094
theorem q_36d7e288351830097e1e5c16d7b5952ca27176dfd06cb1094918ef7353147e88 : verifiedClaim (calendar_spec 1991 9 8) false := by
  apply checked; decide +kernel
#print axioms q_36d7e288351830097e1e5c16d7b5952ca27176dfd06cb1094918ef7353147e88
theorem q_ccabce7a9b535dd49e873310dc8f30ab7cf9a5753c05bffec2a904def70d0375 : verifiedClaim (compare_spec ([55, 48] : List Nat) [55, 48]) false := by
  apply checked; decide +kernel
#print axioms q_ccabce7a9b535dd49e873310dc8f30ab7cf9a5753c05bffec2a904def70d0375
theorem q_a08897610877adbe497cb8477ca8cc828d670f912c5fa31c9157d48a76d4725e : verifiedClaim (compare_spec ([57, 48] : List Nat) [55, 48]) true := by
  apply checked; decide +kernel
#print axioms q_a08897610877adbe497cb8477ca8cc828d670f912c5fa31c9157d48a76d4725e
theorem q_bc24843295f9dc2d7e9bddf273fb46e4747ee8471d33e21b8c7434a12fef64c0 : verifiedClaim (calendar_spec 1996 6 39) true := by
  apply checked; decide +kernel
#print axioms q_bc24843295f9dc2d7e9bddf273fb46e4747ee8471d33e21b8c7434a12fef64c0
theorem q_ca4358caf9d9ab6cf9f9efb8a89cd437e8fccc0d55762bcf62e3fc3e1573e6c9 : verifiedClaim (gap_verified (80001,300000) [(80001,120000), (120001,160000), (160001,300000)]) false := by
  apply checked; decide +kernel
#print axioms q_ca4358caf9d9ab6cf9f9efb8a89cd437e8fccc0d55762bcf62e3fc3e1573e6c9
theorem q_a732835ac471cd2aa38b969c02158452c52b47feb23c5425725a275d82f1148f : verifiedClaim (gap_verified (80001,300000) [(80001,120000), (160001,300000)]) true := by
  apply checked; decide +kernel
#print axioms q_a732835ac471cd2aa38b969c02158452c52b47feb23c5425725a275d82f1148f
theorem q_54381220aea3bd6a8e17cdb41af1095c0aee535c7adc7473adbb130bfae3df74 : verifiedClaim (gap_verified (300001,750000) [(300001,450000), (600001,750000)]) true := by
  apply checked; decide +kernel
#print axioms q_54381220aea3bd6a8e17cdb41af1095c0aee535c7adc7473adbb130bfae3df74
theorem q_dc8a5f515633e9f627c1b99d8204c02b43a8ef1ebb37c87140640449bcee15b8 : verifiedClaim (gap_verified (750001,1200000) [(750001,900000), (900001,1050000), (1050001,1200000)]) false := by
  apply checked; decide +kernel
#print axioms q_dc8a5f515633e9f627c1b99d8204c02b43a8ef1ebb37c87140640449bcee15b8
theorem q_5f0e0bcca17463cce10feb20191a04870772c88dad635cde77dc2fdc9718b6b4 : verifiedClaim (gap_verified (1200001,1800000) [(1200001,1350000), (1350000,1500000), (1500001,1800000)]) false := by
  apply checked; decide +kernel
#print axioms q_5f0e0bcca17463cce10feb20191a04870772c88dad635cde77dc2fdc9718b6b4
theorem q_0b55b62af4559e9dad4f7e4dc7af685f11ba6340c334d70936dd00857f93db44 : verifiedClaim (gap_verified (1200001,1800000) [(1200001,1350000), (1500001,1800000)]) true := by
  apply checked; decide +kernel
#print axioms q_0b55b62af4559e9dad4f7e4dc7af685f11ba6340c334d70936dd00857f93db44
theorem q_331a267534dbe14a1d7732cb6cfc04bea88ae1769601e83a5152c7c1017f0f47 : verifiedClaim (gap_verified (1800001,4000000) [(1800001,2400000), (2400001,3000000), (3000001,4000000)]) false := by
  apply checked; decide +kernel
#print axioms q_331a267534dbe14a1d7732cb6cfc04bea88ae1769601e83a5152c7c1017f0f47
theorem q_29a904a8848ab23215cd2081edd5b74ead84e7327866334d768a2d4402855909 : verifiedClaim (gap_verified (4000001,7000000) [(4000001,5000000), (5000001,6000000), (6000001,7000000)]) false := by
  apply checked; decide +kernel
#print axioms q_29a904a8848ab23215cd2081edd5b74ead84e7327866334d768a2d4402855909
theorem q_f8d0a0e61f18fa59c07a203c36953ce24bcddb86de674fb0821076e34dce04df : verifiedClaim (omission_spec ([[121], [100, 101], [116, 117, 116, 111, 114], [115, 105, 110, 111], [101, 110], [101, 108]] : List (List Nat)) [[121], [100, 101], [116, 117, 116, 111, 114], [115, 105, 110, 111], [101, 110], [101, 108]]) false := by
  apply checked; decide +kernel
#print axioms q_f8d0a0e61f18fa59c07a203c36953ce24bcddb86de674fb0821076e34dce04df
theorem q_d0668ae046f5070d73ed4c98a8c861a6fb505298f3e1b3343deffc66fa9125e0 : verifiedClaim (omission_spec ([[101, 102, 101, 99, 116, 105, 118, 97], [100, 101, 108], [100, 101], [101, 115, 116, 97, 98, 105, 108, 105, 100, 97, 100], [101, 110], [115, 117, 115], [110, 111, 114, 109, 97, 115]] : List (List Nat)) [[101, 102, 101, 99, 116, 105, 118, 97], [100, 101, 108], [112, 114, 105, 110, 99, 105, 112, 105, 111], [100, 101], [101, 115, 116, 97, 98, 105, 108, 105, 100, 97, 100], [101, 110], [115, 117, 115], [110, 111, 114, 109, 97, 115]]) true := by
  apply checked; decide +kernel
#print axioms q_d0668ae046f5070d73ed4c98a8c861a6fb505298f3e1b3343deffc66fa9125e0
theorem q_f68d1566656cb06260d6a79eb85c19424ceab9708dd4552fd29c3b390c09873e : verifiedClaim (doubled_spec ([[101, 99, 111, 110, 243, 109, 105, 99, 111, 115], [121], [115, 111, 99, 105, 97, 108, 101, 115], [115, 111, 99, 105, 97, 108, 101, 115], [113, 117, 101], [108, 101, 115], [115, 111, 110]] : List (List Nat))) true := by
  apply checked; decide +kernel
#print axioms q_f68d1566656cb06260d6a79eb85c19424ceab9708dd4552fd29c3b390c09873e
theorem q_bae32d11a650e3bc2f4615a532dc21a44cee04e0e82e7674c56eca10864f8499 : verifiedClaim (doubled_spec ([[1086, 1090], [1079, 1072, 1082, 1086, 1085, 1072], [1090, 1072, 1081, 1085, 1072], [1090, 1072, 1081, 1085, 1072], [1080, 1083, 1080], [1085, 1077], [1079, 1072, 1089, 1103, 1075, 1072], [1095, 1091, 1078, 1076, 1080]] : List (List Nat))) true := by
  apply checked; decide +kernel
#print axioms q_bae32d11a650e3bc2f4615a532dc21a44cee04e0e82e7674c56eca10864f8499
theorem q_6fe13bc131c60f52367b068e17b1a34c33bf273411ff53de846f721741258e6d : verifiedClaim (duplicate_spec ([[49, 49, 53], [49, 49, 54], [49, 49, 54], [49, 49, 56]] : List (List Nat))) true := by
  apply checked; decide +kernel
#print axioms q_6fe13bc131c60f52367b068e17b1a34c33bf273411ff53de846f721741258e6d
theorem q_30c9bbb0c2be9c73d0284b76af1c9a25e0c2c01c51adbcb0818e56aaebb6d7b3 : verifiedClaim (jump_spec [115, 116, 117, 118]) false := by
  apply checked; decide +kernel
#print axioms q_30c9bbb0c2be9c73d0284b76af1c9a25e0c2c01c51adbcb0818e56aaebb6d7b3
theorem q_83a35289c3ce7ad57b45672b6c365b055e8c567b3345ff068592bf84255149af : verifiedClaim (jump_spec [115, 117, 118]) true := by
  apply checked; decide +kernel
#print axioms q_83a35289c3ce7ad57b45672b6c365b055e8c567b3345ff068592bf84255149af
theorem q_c7e244b7bb5b330265f2b2fb5fe9263cf18b17949e0c020a3d4a11cdb919f664 : verifiedClaim (jump_spec [110, 111, 112, 113]) false := by
  apply checked; decide +kernel
#print axioms q_c7e244b7bb5b330265f2b2fb5fe9263cf18b17949e0c020a3d4a11cdb919f664
theorem q_7b58b6f3be0c1102ca285192fbcc8934ada389ae54c1277fe8035c40dcf53782 : verifiedClaim (duplicate_spec ([[52, 56], [52, 57], [53, 48], [53, 49]] : List (List Nat))) false := by
  apply checked; decide +kernel
#print axioms q_7b58b6f3be0c1102ca285192fbcc8934ada389ae54c1277fe8035c40dcf53782
theorem q_5da7ddd8fb50bf874b2bdc6ae255d821a214c82899c7ba22134dbb9dcaa852de : verifiedClaim (omission_spec ([[1380, 1377, 1407, 1377, 1406, 1400, 1408, 1387], [1398, 1391, 1377, 1407, 1396, 1377, 1396, 1378], [1392, 1381, 1407, 1377, 1402, 1398, 1380, 1400, 1410, 1396], [1392, 1377, 1408, 1400, 1410, 1409, 1381, 1388, 1400, 1410], [1391, 1377, 1396], [1398, 1408, 1377, 1398], [1377, 1382, 1377, 1407, 1400, 1410, 1385, 1397, 1400, 1410, 1398, 1387, 1409]] : List (List Nat)) [[1380, 1377, 1407, 1377, 1406, 1400, 1408, 1387], [1398, 1391, 1377, 1407, 1396, 1377, 1396, 1378], [1412, 1408, 1381, 1377, 1391, 1377, 1398], [1392, 1381, 1407, 1377, 1402, 1398, 1380, 1400, 1410, 1396], [1392, 1377, 1408, 1400, 1410, 1409, 1381, 1388, 1400, 1410], [1391, 1377, 1396], [1398, 1408, 1377, 1398], [1377, 1382, 1377, 1407, 1400, 1410, 1385, 1397, 1400, 1410, 1398, 1387, 1409]]) true := by
  apply checked; decide +kernel
#print axioms q_5da7ddd8fb50bf874b2bdc6ae255d821a214c82899c7ba22134dbb9dcaa852de
theorem q_d97e9a481c95be1b883bdddf344c1af28ef004cead268593565437b0a867364a : verifiedClaim (doubled_spec ([[112, 114, 111, 115, 101, 99, 117, 116, 105, 111, 110], [111, 114], [112, 117, 110, 105, 115, 104, 109, 101, 110, 116], [111, 102], [97, 110, 121]] : List (List Nat))) false := by
  apply checked; decide +kernel
#print axioms q_d97e9a481c95be1b883bdddf344c1af28ef004cead268593565437b0a867364a
theorem q_0167b1f29e40e55dc9466368455966a1510d6395e2c1c9dcd6f8f6b420291d53 : verifiedClaim (duplicate_spec ([[57, 55], [57, 56], [57, 56], [49, 48, 48]] : List (List Nat))) true := by
  apply checked; decide +kernel
#print axioms q_0167b1f29e40e55dc9466368455966a1510d6395e2c1c9dcd6f8f6b420291d53
theorem q_324150d8476623224f88a51df20938e21121a544856565a22eae405cea61a798 : verifiedClaim (omission_spec ([[114, 101, 99, 101, 105, 116, 97, 115], [100, 101], [97, 111, 115], [100, 101, 109, 97, 105, 115]] : List (List Nat)) [[114, 101, 99, 101, 105, 116, 97, 115], [100, 101], [99, 111, 110, 116, 114, 105, 98, 117, 105, 231, 227, 111], [97, 111, 115], [100, 101, 109, 97, 105, 115]]) true := by
  apply checked; decide +kernel
#print axioms q_324150d8476623224f88a51df20938e21121a544856565a22eae405cea61a798
theorem q_19d6661ddc3a5e2e890f21c995ca3160b04f8ebfa557c4a3f9041232d2607663 : verifiedClaim (duplicate_spec ([[57, 49], [57, 50], [57, 51], [57, 52]] : List (List Nat))) false := by
  apply checked; decide +kernel
#print axioms q_19d6661ddc3a5e2e890f21c995ca3160b04f8ebfa557c4a3f9041232d2607663
theorem q_0229cca1391c45ebada6cfbeac1ad35a543aa7c058289de628923bc0c2e8b36c : verifiedClaim (duplicate_spec ([[57, 49], [57, 50], [57, 50], [57, 52]] : List (List Nat))) true := by
  apply checked; decide +kernel
#print axioms q_0229cca1391c45ebada6cfbeac1ad35a543aa7c058289de628923bc0c2e8b36c
theorem q_cbc8b4567188107244e3b2daf440378727a92af0bc1f0ba104d146f0fcb0c700 : verifiedClaim (duplicate_spec ([[55, 52], [55, 53], [55, 53], [55, 55]] : List (List Nat))) true := by
  apply checked; decide +kernel
#print axioms q_cbc8b4567188107244e3b2daf440378727a92af0bc1f0ba104d146f0fcb0c700
