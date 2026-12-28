-- proof-id: pf-118c3d2a61ad
-- Test inputs made from the question types, with no law behind them: formal/admission/repair/README.md.
import Juris
open Juris
-- Extract the proposition to the RIGHT of a proved equivalence from a Boolean program.
def verifiedClaim {b : Bool} {P : Prop} (_ : b = true ↔ P) (sign : Bool) := if sign then P else ¬ P
theorem checked {b : Bool} {P : Prop} {cert : b = true ↔ P} {sign : Bool} (h : b = sign) :
    verifiedClaim cert sign := by
  cases sign <;> simp [verifiedClaim,←cert,h]
#print axioms checked
theorem q_0e80ebb5833237a5f816e6d65e35770833445e83c2856ca053916aa83a50599c : verifiedClaim (duplicate_spec ([[49], [50], [51]] : List (List Nat))) false := by
  apply checked; decide +kernel
#print axioms q_0e80ebb5833237a5f816e6d65e35770833445e83c2856ca053916aa83a50599c
theorem q_35a5d912322dfd41efdb3d091a2b5e5056d89c751626d8c6c6027339710a95de : verifiedClaim (duplicate_spec ([[49], [50], [50], [51]] : List (List Nat))) true := by
  apply checked; decide +kernel
#print axioms q_35a5d912322dfd41efdb3d091a2b5e5056d89c751626d8c6c6027339710a95de
theorem q_f52168fb8ebbbffac2d992c64000efc6aaa32a63b38e32163272f72f42783719 : verifiedClaim (jump_spec [1, 2, 3]) false := by
  apply checked; decide +kernel
#print axioms q_f52168fb8ebbbffac2d992c64000efc6aaa32a63b38e32163272f72f42783719
theorem q_f3aaf403fede2602528fc93d047a4998815ff7e29b9b70362c2ccb69b03bbb89 : verifiedClaim (jump_spec [1, 2, 4]) true := by
  apply checked; decide +kernel
#print axioms q_f3aaf403fede2602528fc93d047a4998815ff7e29b9b70362c2ccb69b03bbb89
theorem q_e182cb77dfabe841dfdef3ec2def6387f4f7e1c744da25f3daa81a943a2cbf0b : verifiedClaim (doubled_spec ([[88], [89], [88]] : List (List Nat))) false := by
  apply checked; decide +kernel
#print axioms q_e182cb77dfabe841dfdef3ec2def6387f4f7e1c744da25f3daa81a943a2cbf0b
theorem q_5f9b50e6d200deb94dd2df373fbe93c6ee1564367a6a4595549f19f2644dc1cd : verifiedClaim (doubled_spec ([[116, 104, 101], [116, 104, 101], [108, 97, 119]] : List (List Nat))) true := by
  apply checked; decide +kernel
#print axioms q_5f9b50e6d200deb94dd2df373fbe93c6ee1564367a6a4595549f19f2644dc1cd
theorem q_11b778196b1f0218f172a9237484c10be43c307570d3e584c0813509524505e3 : verifiedClaim (omission_spec ([[109, 97, 121], [110, 111, 116]] : List (List Nat)) [[109, 97, 121], [110, 111, 116]]) false := by
  apply checked; decide +kernel
#print axioms q_11b778196b1f0218f172a9237484c10be43c307570d3e584c0813509524505e3
theorem q_edc51083eceb9de82e4217d205ba951b86afd56f75f1e00f4db654f20b3f7840 : verifiedClaim (omission_spec ([[115, 104, 97, 108, 108], [97, 112, 112, 108, 121]] : List (List Nat)) [[115, 104, 97, 108, 108], [110, 111, 116], [97, 112, 112, 108, 121]]) true := by
  apply checked; decide +kernel
#print axioms q_edc51083eceb9de82e4217d205ba951b86afd56f75f1e00f4db654f20b3f7840
theorem q_c4dcefbc1e5df880ac15fe13eefbf4b0b7091912dd6aa4d6a6e53620fe9f48bd : verifiedClaim (balance_spec [(1),(1),(-1),(-1)]) false := by
  apply checked; decide +kernel
#print axioms q_c4dcefbc1e5df880ac15fe13eefbf4b0b7091912dd6aa4d6a6e53620fe9f48bd
theorem q_cde0d0ce9387a804cab0667623ed262c4097ea4cf9cc3dcace8cfb6a31311909 : verifiedClaim (balance_spec [(1),(-1),(-1)]) true := by
  apply checked; decide +kernel
#print axioms q_cde0d0ce9387a804cab0667623ed262c4097ea4cf9cc3dcace8cfb6a31311909
theorem q_ea8d1d30a424d7b15a6943629daee7e7ffa2201b164799914d4057ed1f69f47c : verifiedClaim (compare_spec ([65] : List Nat) [65]) false := by
  apply checked; decide +kernel
#print axioms q_ea8d1d30a424d7b15a6943629daee7e7ffa2201b164799914d4057ed1f69f47c
theorem q_5aebcd6468eb7218095819a68d2b9030f9433168c92b9bfb3f66b4dc5162385e : verifiedClaim (compare_spec ([108, 105, 115, 116] : List Nat) [102, 101, 101]) true := by
  apply checked; decide +kernel
#print axioms q_5aebcd6468eb7218095819a68d2b9030f9433168c92b9bfb3f66b4dc5162385e
theorem q_dd0bb9b03521e908f562a5335ba076adf5a043ddc9280556f6ff5e9ef2e5bcad : verifiedClaim (absent_spec [(88)] ([[(88)],[(89)]] : List (List Nat))) false := by
  apply checked; decide +kernel
#print axioms q_dd0bb9b03521e908f562a5335ba076adf5a043ddc9280556f6ff5e9ef2e5bcad
theorem q_0dec99d45c864f1fb80bd8ba1fa73755342391a1e1c158a56b26ddc5b71583bd : verifiedClaim (absent_spec [(99)] ([[(97)],[(98)]] : List (List Nat))) true := by
  apply checked; decide +kernel
#print axioms q_0dec99d45c864f1fb80bd8ba1fa73755342391a1e1c158a56b26ddc5b71583bd
theorem q_669f5873c162bdb5aa4e6a541a7de8e4a4e7f536f85cfb17c6583ec6a48a1337 : verifiedClaim (compare_spec ([65] : List Nat) [65]) false := by
  apply checked; decide +kernel
#print axioms q_669f5873c162bdb5aa4e6a541a7de8e4a4e7f536f85cfb17c6583ec6a48a1337
theorem q_ac0807ca8499776bb4a39569b7f28b6201e342a5363c11fb49b139d1baef2a8a : verifiedClaim (compare_spec ([50] : List Nat) [51]) true := by
  apply checked; decide +kernel
#print axioms q_ac0807ca8499776bb4a39569b7f28b6201e342a5363c11fb49b139d1baef2a8a
theorem q_489bbf1f8b4a945db42c9e02e1f259e8e1722646e0c99ff0a3e9446da861c392 : verifiedClaim (absent_spec [(88)] ([[(88)],[(89)]] : List (List Nat))) false := by
  apply checked; decide +kernel
#print axioms q_489bbf1f8b4a945db42c9e02e1f259e8e1722646e0c99ff0a3e9446da861c392
theorem q_b022681e94c3ca983ca86eabe5af291717fc7ae8549995d226b93d4bb8cd155d : verifiedClaim (absent_spec [(111),(108),(100)] ([[(110),(101),(119)]] : List (List Nat))) true := by
  apply checked; decide +kernel
#print axioms q_b022681e94c3ca983ca86eabe5af291717fc7ae8549995d226b93d4bb8cd155d
theorem q_1571c05d550ca560ec448cbc51e089f7f44cd718a5222290eb02360077cf98e2 : verifiedClaim (compare_spec ([49, 48] : List Nat) [49, 48]) false := by
  apply checked; decide +kernel
#print axioms q_1571c05d550ca560ec448cbc51e089f7f44cd718a5222290eb02360077cf98e2
theorem q_09bf122cad45f309164b4c78d179975adeabe8640caf7026ca19abdcbce20739 : verifiedClaim (compare_spec ([51] : List Nat) [51, 48]) true := by
  apply checked; decide +kernel
#print axioms q_09bf122cad45f309164b4c78d179975adeabe8640caf7026ca19abdcbce20739
theorem q_18b7cf618481fefd2b32e100dafac9ca1462a56a4689805dace8cdaa7a07c88a : verifiedClaim (calendar_spec 2000 2 29) false := by
  apply checked; decide +kernel
#print axioms q_18b7cf618481fefd2b32e100dafac9ca1462a56a4689805dace8cdaa7a07c88a
theorem q_dfd5b125ffdb2090e4ef6a334724ed1ed5611d1b0225cb0de42a526e592c05c0 : verifiedClaim (calendar_spec 2025 2 29) true := by
  apply checked; decide +kernel
#print axioms q_dfd5b125ffdb2090e4ef6a334724ed1ed5611d1b0225cb0de42a526e592c05c0
theorem q_6bf76c9047b97e9e1421f9d4d75157c6ab0be4d5fa095b471e9580c1912f2a64 : verifiedClaim (weekday_spec (2026) (12) (16) (2) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_6bf76c9047b97e9e1421f9d4d75157c6ab0be4d5fa095b471e9580c1912f2a64
theorem q_28d5324ef42d91f0a7b4396b8bff8eb071d4fe1c23d8e5eaa4a28943cd1b2ccf : verifiedClaim (weekday_spec (2026) (12) (16) (1) (by decide)) true := by
  apply checked; decide +kernel
#print axioms q_28d5324ef42d91f0a7b4396b8bff8eb071d4fe1c23d8e5eaa4a28943cd1b2ccf
theorem q_aed227101547b9d39c1d29f7951e068619ead25b8e1ef93f847ea33afb6e87e2 : verifiedClaim (year_spec [(49),(48),(48),(48)]) false := by
  apply checked; decide +kernel
#print axioms q_aed227101547b9d39c1d29f7951e068619ead25b8e1ef93f847ea33afb6e87e2
theorem q_f7139369ba5020c3ac9e73f9316f916f8ccba6cb0aaaafbe6470c256ca54a229 : verifiedClaim (year_spec [(50),(48),(50),(53),(54)]) true := by
  apply checked; decide +kernel
#print axioms q_f7139369ba5020c3ac9e73f9316f916f8ccba6cb0aaaafbe6470c256ca54a229
theorem q_ca61930af0d665b3054d8c5bb649b7d1918e5320cba5a01cd8aa68d4aef90468 : verifiedClaim (sum_spec (100) [(60),(40)]) false := by
  apply checked; decide +kernel
#print axioms q_ca61930af0d665b3054d8c5bb649b7d1918e5320cba5a01cd8aa68d4aef90468
theorem q_e9c53b5a43d758ed1ab496377c1803864d15f9963ef1c8d302576fb015434fb8 : verifiedClaim (sum_spec (101) [(60),(40)]) true := by
  apply checked; decide +kernel
#print axioms q_e9c53b5a43d758ed1ab496377c1803864d15f9963ef1c8d302576fb015434fb8
theorem q_51a7c28cde9c048ad13ec2ecafb4017508505d8831a3cc10d5575435ad3328f9 : verifiedClaim (limit_spec (3) (4)) false := by
  apply checked; decide +kernel
#print axioms q_51a7c28cde9c048ad13ec2ecafb4017508505d8831a3cc10d5575435ad3328f9
theorem q_bcef4f3542ca8d00d65d1f2badf96b08f195e4039adc0abcf6dc0f8c0a9d6d36 : verifiedClaim (limit_spec (20) (18)) true := by
  apply checked; decide +kernel
#print axioms q_bcef4f3542ca8d00d65d1f2badf96b08f195e4039adc0abcf6dc0f8c0a9d6d36
theorem q_a783bdf6d97faeac054384b2c025af3ed158ee93c33f851e010ca79888824ef3 : verifiedClaim (product_spec (100) (11) (10) (2) (121)) false := by
  apply checked; decide +kernel
#print axioms q_a783bdf6d97faeac054384b2c025af3ed158ee93c33f851e010ca79888824ef3
theorem q_c6e6fa5bc098f9458b9f6a001ffbbe9427ad7dd7fd934e72bbfb34e228750fb7 : verifiedClaim (product_spec (100) (11) (10) (2) (120)) true := by
  apply checked; decide +kernel
#print axioms q_c6e6fa5bc098f9458b9f6a001ffbbe9427ad7dd7fd934e72bbfb34e228750fb7
theorem q_d2ffbee202348123f04fdfb56016647ae3738e8d8663d8fba2a011532cce179c : verifiedClaim (gap_verified (0,6) [(0,2), (3,6)]) false := by
  apply checked; decide +kernel
#print axioms q_d2ffbee202348123f04fdfb56016647ae3738e8d8663d8fba2a011532cce179c
theorem q_43ca5bf236ce6ee866ad3231c49cd9e8bcd311f61de2bbaebe692171bd2e3202 : verifiedClaim (gap_verified (0,9) [(0,3), (5,9)]) true := by
  apply checked; decide +kernel
#print axioms q_43ca5bf236ce6ee866ad3231c49cd9e8bcd311f61de2bbaebe692171bd2e3202
theorem q_241792acef6478b10d9aeb31ba48cba83fea1ce7280cec8775eac79e0d127aac : verifiedClaim (empty_spec [((0),(6)),((6),(9))]) false := by
  apply checked; decide +kernel
#print axioms q_241792acef6478b10d9aeb31ba48cba83fea1ce7280cec8775eac79e0d127aac
theorem q_eeab2ee4e8cf9d4eeb2bc8f190e672e3943da6d132b6f492ec2ffbb1f4e5c43d : verifiedClaim (empty_spec [((0),(4)),((5),(8))]) true := by
  apply checked; decide +kernel
#print axioms q_eeab2ee4e8cf9d4eeb2bc8f190e672e3943da6d132b6f492ec2ffbb1f4e5c43d
theorem q_40429592fed42be2e88025a8efa4403261a2e6b7deff407d8f6ac9c85142d622 : verifiedClaim (sat_spec [[(1,true)],[(1,false),(2,true)]]) false := by
  apply checked; decide +kernel
#print axioms q_40429592fed42be2e88025a8efa4403261a2e6b7deff407d8f6ac9c85142d622
theorem q_59f740b506af74c85410a298b2249c42597142a35d38462cd1e4983c25a4f5f9 : verifiedClaim (sat_spec [[(1,true)],[(1,false)]]) true := by
  apply checked; decide +kernel
#print axioms q_59f740b506af74c85410a298b2249c42597142a35d38462cd1e4983c25a4f5f9
theorem q_f685757bb4c70b297bfc9346ee16d5ca60643d088cc8dae2143db077da8da8b7 : verifiedClaim (diff_spec [((1),(2),(5)),((2),(1),(-5))]) false := by
  apply checked; decide +kernel
#print axioms q_f685757bb4c70b297bfc9346ee16d5ca60643d088cc8dae2143db077da8da8b7
theorem q_e6e598da3bee19f6d5ff2359902d59446dc1718011d17b60247986f937c8a6db : verifiedClaim (diff_spec [((0),(1),(-1)),((1),(0),(0))]) true := by
  apply checked; decide +kernel
#print axioms q_e6e598da3bee19f6d5ff2359902d59446dc1718011d17b60247986f937c8a6db
theorem q_bca73329405cddc0a404127806801527303a026af75326be0fef9ea8cd3929d1 : verifiedClaim (limit_spec (5) (5)) false := by
  apply checked; decide +kernel
#print axioms q_bca73329405cddc0a404127806801527303a026af75326be0fef9ea8cd3929d1
theorem q_cdb2fdad2fa8733a3202a5beffef6418d681ec86cfb2a2c18029bc4dc9de9e72 : verifiedClaim (limit_spec (6) (5)) true := by
  apply checked; decide +kernel
#print axioms q_cdb2fdad2fa8733a3202a5beffef6418d681ec86cfb2a2c18029bc4dc9de9e72
theorem q_ffae0cea4c5d2a1f466f587a6b184d2bd4f8ba444f3e86fc4ae7d897c5250712 : verifiedClaim (absent_spec [(88)] ([[(88)],[(89)]] : List (List Nat))) false := by
  apply checked; decide +kernel
#print axioms q_ffae0cea4c5d2a1f466f587a6b184d2bd4f8ba444f3e86fc4ae7d897c5250712
theorem q_915edba6f7586789f7f4fe1070d470d077ad9a45574f1a5eec56afa27771e836 : verifiedClaim (absent_spec [(65)] ([[(66)],[(67)]] : List (List Nat))) true := by
  apply checked; decide +kernel
#print axioms q_915edba6f7586789f7f4fe1070d470d077ad9a45574f1a5eec56afa27771e836
theorem q_47d03407c19da16ad0c293b35f67ff9f4507712d208cd8b0a2cba6bb1d36e480 : verifiedClaim (out_spec (10) (5) (20)) false := by
  apply checked; decide +kernel
#print axioms q_47d03407c19da16ad0c293b35f67ff9f4507712d208cd8b0a2cba6bb1d36e480
theorem q_d07145f2780952b8849636ba5a08a54129c48e6ffdfb9ab86954a8279dcc72df : verifiedClaim (out_spec (23) (2) (22)) true := by
  apply checked; decide +kernel
#print axioms q_d07145f2780952b8849636ba5a08a54129c48e6ffdfb9ab86954a8279dcc72df
theorem q_4bbcf33e1c4772342d005afbe47d549f9118ff63808d33bedbbc4b232d51928a : verifiedClaim (absent_spec [(88)] ([[(88)],[(89)]] : List (List Nat))) false := by
  apply checked; decide +kernel
#print axioms q_4bbcf33e1c4772342d005afbe47d549f9118ff63808d33bedbbc4b232d51928a
theorem q_0a62639d4315b2ecd23a939fe6fc0c6077021f76dc1d61ec1125adc871facb95 : verifiedClaim (absent_spec [(69),(67),(85)] ([[(69),(85),(82)]] : List (List Nat))) true := by
  apply checked; decide +kernel
#print axioms q_0a62639d4315b2ecd23a939fe6fc0c6077021f76dc1d61ec1125adc871facb95
theorem q_2e86ac56051e8ac9ecf11228d02cd46e9c539fad055607cbaf261e474e7bc375 : verifiedClaim (limit_spec (7) (7)) false := by
  apply checked; decide +kernel
#print axioms q_2e86ac56051e8ac9ecf11228d02cd46e9c539fad055607cbaf261e474e7bc375
theorem q_f92efaf78ab34c2d851be5d4ac76c4306d9206756ac726ab9d094a5b1c953e4d : verifiedClaim (limit_spec (8) (7)) true := by
  apply checked; decide +kernel
#print axioms q_f92efaf78ab34c2d851be5d4ac76c4306d9206756ac726ab9d094a5b1c953e4d
theorem q_6e2618585738626ee96ba34cbc7707464b1a553b3a768404f99d87b0b479d198 : verifiedClaim (limit_spec (7) (7)) false := by
  apply checked; decide +kernel
#print axioms q_6e2618585738626ee96ba34cbc7707464b1a553b3a768404f99d87b0b479d198
theorem q_3e6afb86570a6b128f52b1524c8cab4a7c1bd86e89c3262966e6a67dfdfd0d87 : verifiedClaim (limit_spec (15) (12)) true := by
  apply checked; decide +kernel
#print axioms q_3e6afb86570a6b128f52b1524c8cab4a7c1bd86e89c3262966e6a67dfdfd0d87
theorem q_fe86178754fe514c530cf0a0a79ec9fce821eb3793000fb69daf6c80f006a651 : verifiedClaim (reach_spec (2) (4) [((2),(3)),((3),(4))]) false := by
  apply checked; decide +kernel
#print axioms q_fe86178754fe514c530cf0a0a79ec9fce821eb3793000fb69daf6c80f006a651
theorem q_473b6ed1d561261902beace6f22ddf6cc520c0474cfa068ca1b5ce5549603936 : verifiedClaim (reach_spec (1) (4) [((1),(2)),((2),(3))]) true := by
  apply checked; decide +kernel
#print axioms q_473b6ed1d561261902beace6f22ddf6cc520c0474cfa068ca1b5ce5549603936
theorem q_b0290053cd80c182a132bd5ade57a424bd1ab9e374bb29eac1269383ad35b327 : verifiedClaim (compare_spec ([65] : List Nat) [65]) false := by
  apply checked; decide +kernel
#print axioms q_b0290053cd80c182a132bd5ade57a424bd1ab9e374bb29eac1269383ad35b327
theorem q_06658d53d6b80504e5b8fcffc57076da2eed08d2c75bd8c33f2d4dc57b54e234 : verifiedClaim (compare_spec ([51, 48] : List Nat) [57, 48]) true := by
  apply checked; decide +kernel
#print axioms q_06658d53d6b80504e5b8fcffc57076da2eed08d2c75bd8c33f2d4dc57b54e234
theorem q_6a19c57c4daddf114c67b0eb7aa724fe1a298bfc0657f9a98688a53a3125241d : verifiedClaim (compare_spec ([109, 117, 115, 116] : List Nat) [109, 117, 115, 116]) false := by
  apply checked; decide +kernel
#print axioms q_6a19c57c4daddf114c67b0eb7aa724fe1a298bfc0657f9a98688a53a3125241d
theorem q_5db50458a193d84c185809375becd4d515a54b10773d76e50f93b9226e537968 : verifiedClaim (compare_spec ([109, 117, 115, 116] : List Nat) [102, 111, 114, 98, 105, 100]) true := by
  apply checked; decide +kernel
#print axioms q_5db50458a193d84c185809375becd4d515a54b10773d76e50f93b9226e537968
theorem q_a6887444f07bb976874dbc93e972fe426237e7810dcc23793abba0389e641a0f : verifiedClaim (limit_spec (5) (5)) false := by
  apply checked; decide +kernel
#print axioms q_a6887444f07bb976874dbc93e972fe426237e7810dcc23793abba0389e641a0f
theorem q_0db254f47be785902c19fb5ed2eb968468625e359104609e0f8109ee3ef2351b : verifiedClaim (limit_spec (48) (24)) true := by
  apply checked; decide +kernel
#print axioms q_0db254f47be785902c19fb5ed2eb968468625e359104609e0f8109ee3ef2351b
theorem q_ca85e43d2cf29472f154ebeae3d947daed1ef0a6a5eca0ffed00e9504efdc5fe : verifiedClaim (lists_spec ([[(66)],[(65)]] : List (List Nat)) ([[(65)],[(66)]] : List (List Nat))) false := by
  apply checked; decide +kernel
#print axioms q_ca85e43d2cf29472f154ebeae3d947daed1ef0a6a5eca0ffed00e9504efdc5fe
theorem q_f6c8f883fdb634a7eb70e7ae98f18469d0d7c509d7c24f4adaa5f13899f1764d : verifiedClaim (lists_spec ([[(65)],[(66)]] : List (List Nat)) ([[(65)],[(67)]] : List (List Nat))) true := by
  apply checked; decide +kernel
#print axioms q_f6c8f883fdb634a7eb70e7ae98f18469d0d7c509d7c24f4adaa5f13899f1764d
theorem q_2e9501fdbab7166cd73e60306190d764d95e4903b543b7eea20177e10fd01f3e : verifiedClaim (compare_spec ([65] : List Nat) [65]) false := by
  apply checked; decide +kernel
#print axioms q_2e9501fdbab7166cd73e60306190d764d95e4903b543b7eea20177e10fd01f3e
theorem q_19253b36de3eeda9f391e631c2caf63794f8a8ae357daae755af35d3e58950b9 : verifiedClaim (compare_spec ([52] : List Nat) [53]) true := by
  apply checked; decide +kernel
#print axioms q_19253b36de3eeda9f391e631c2caf63794f8a8ae357daae755af35d3e58950b9
theorem q_cbe1e2be44435d7f6eac9213266707cb5dd34f8b153a9192bcfd92c867588ad2 : verifiedClaim (overlap_spec [((0),(3)),((4),(7))]) false := by
  apply checked; decide +kernel
#print axioms q_cbe1e2be44435d7f6eac9213266707cb5dd34f8b153a9192bcfd92c867588ad2
theorem q_2afad6484b105277d52396b5f0279faa3a7809df53840a6b59057930c3a39464 : verifiedClaim (overlap_spec [((0),(4)),((4),(8))]) true := by
  apply checked; decide +kernel
#print axioms q_2afad6484b105277d52396b5f0279faa3a7809df53840a6b59057930c3a39464
theorem q_b47ce8be355d7259181c456191d82811851d4d6dba3171f37fa274784243bee3 : verifiedClaim (compare_spec ([109, 117, 115, 116] : List Nat) [109, 117, 115, 116]) false := by
  apply checked; decide +kernel
#print axioms q_b47ce8be355d7259181c456191d82811851d4d6dba3171f37fa274784243bee3
theorem q_243128bd4b173e4aafeb847cbed89da7e28384458b894a6e5dc512451c480a2e : verifiedClaim (compare_spec ([109, 117, 115, 116] : List Nat) [102, 111, 114, 98, 105, 100]) true := by
  apply checked; decide +kernel
#print axioms q_243128bd4b173e4aafeb847cbed89da7e28384458b894a6e5dc512451c480a2e
theorem q_5f3ff91dc7d9d63d136cfba897db3aa4b4aab5b3d5cdaf8ff7d854369dea3d04 : verifiedClaim (defeat_spec [((1),true),((2),false)]) false := by
  apply checked; decide +kernel
#print axioms q_5f3ff91dc7d9d63d136cfba897db3aa4b4aab5b3d5cdaf8ff7d854369dea3d04
theorem q_580ec6925cb29408ecd5400db27b31c4c79e0f0b64843ad9b8c9a8da5e8b4e74 : verifiedClaim (defeat_spec [((3),true),((3),false),((2),true)]) true := by
  apply checked; decide +kernel
#print axioms q_580ec6925cb29408ecd5400db27b31c4c79e0f0b64843ad9b8c9a8da5e8b4e74
theorem q_9d79988e6e635f3af7a4dc32cce427d92e232f7073b8e6d5e56d979db29e85a7 : verifiedClaim (cycle_spec [((0),(1)),((1),(2))]) false := by
  apply checked; decide +kernel
#print axioms q_9d79988e6e635f3af7a4dc32cce427d92e232f7073b8e6d5e56d979db29e85a7
theorem q_0cf998b3b0633b7471698aff05d10a4755ef9912ede2a567d7e78dd37d9c7838 : verifiedClaim (cycle_spec [((1),(2)),((2),(1))]) true := by
  apply checked; decide +kernel
#print axioms q_0cf998b3b0633b7471698aff05d10a4755ef9912ede2a567d7e78dd37d9c7838
theorem q_3391b081980faf3b2757db530e566823a33e5735088cbe8d13140be0858304b7 : verifiedClaim (fixed_spec [(1,.inr (2,true)),(2,.inl false),(3,.inr (1,true))]) false := by
  apply checked; decide +kernel
#print axioms q_3391b081980faf3b2757db530e566823a33e5735088cbe8d13140be0858304b7
theorem q_c8d42d6098e4a7a6d116074156bee07c9dced268b448d542dfd1abb445cc0cfa : verifiedClaim (fixed_spec [(1,.inr (2,true)),(2,.inr (1,true))]) true := by
  apply checked; decide +kernel
#print axioms q_c8d42d6098e4a7a6d116074156bee07c9dced268b448d542dfd1abb445cc0cfa
theorem q_18e007010c7620a819535d013e0f6d875cfbb6571b67901c7b09d60251126c5d : verifiedClaim (absent_spec [(88)] ([[(88)],[(89)]] : List (List Nat))) false := by
  apply checked; decide +kernel
#print axioms q_18e007010c7620a819535d013e0f6d875cfbb6571b67901c7b09d60251126c5d
theorem q_bde34c036c6351826412a2df22aa1e19525f51b172a4cfef1c67b22c25961ee6 : verifiedClaim (absent_spec [(114),(101),(110),(116)] ([[(112),(97),(114),(107),(115)],[(114),(111),(97),(100),(115)]] : List (List Nat))) true := by
  apply checked; decide +kernel
#print axioms q_bde34c036c6351826412a2df22aa1e19525f51b172a4cfef1c67b22c25961ee6
theorem q_c308d34b2204c9b94432dd5171b39588763bf69fbfdae219c65ce5707f1a5ed8 : verifiedClaim (floor_spec (6) (6)) false := by
  apply checked; decide +kernel
#print axioms q_c308d34b2204c9b94432dd5171b39588763bf69fbfdae219c65ce5707f1a5ed8
theorem q_8835a364b614652b6d0dc9d9b55db9fc457e6dedf58ea4977021011eac8acf09 : verifiedClaim (floor_spec (9) (10)) true := by
  apply checked; decide +kernel
#print axioms q_8835a364b614652b6d0dc9d9b55db9fc457e6dedf58ea4977021011eac8acf09
theorem q_12c529a49659cb549be179b49cd2456902da3eebea459763e11c68d444d247a1 : verifiedClaim (limit_spec (5) (5)) false := by
  apply checked; decide +kernel
#print axioms q_12c529a49659cb549be179b49cd2456902da3eebea459763e11c68d444d247a1
theorem q_03eaf216de3a6b6ceb66df75b65d218fbc1887afdbfe778382c89cee00c6ac74 : verifiedClaim (limit_spec (125) (100)) true := by
  apply checked; decide +kernel
#print axioms q_03eaf216de3a6b6ceb66df75b65d218fbc1887afdbfe778382c89cee00c6ac74
theorem q_910652e9317ae28b9f87cc3692488393932e93a3583223aa64dcaabd6fce3872 : verifiedClaim (limit_spec (5) (5)) false := by
  apply checked; decide +kernel
#print axioms q_910652e9317ae28b9f87cc3692488393932e93a3583223aa64dcaabd6fce3872
theorem q_8799c48b86d7a4002c50a85e0b1fd34fac6532c9936282e90f27ff636b9a871e : verifiedClaim (limit_spec (30) (25)) true := by
  apply checked; decide +kernel
#print axioms q_8799c48b86d7a4002c50a85e0b1fd34fac6532c9936282e90f27ff636b9a871e
theorem q_a495e48f31443412d37372cf99a03e3981f388447d288ffc422ca20f3e452d40 : verifiedClaim (compare_spec ([65] : List Nat) [65]) false := by
  apply checked; decide +kernel
#print axioms q_a495e48f31443412d37372cf99a03e3981f388447d288ffc422ca20f3e452d40
theorem q_1f57f181a055bb5d5c33aa8bada42b6285eb779613200361f7474cd17618c8ea : verifiedClaim (compare_spec ([51] : List Nat) [52]) true := by
  apply checked; decide +kernel
#print axioms q_1f57f181a055bb5d5c33aa8bada42b6285eb779613200361f7474cd17618c8ea
theorem q_88e56a8c9f8a0a27bd7f7f654afc1305a230d47e744aea1ab3c71bd39217ecea : verifiedClaim (lists_spec ([[(66)],[(65)]] : List (List Nat)) ([[(65)],[(66)]] : List (List Nat))) false := by
  apply checked; decide +kernel
#print axioms q_88e56a8c9f8a0a27bd7f7f654afc1305a230d47e744aea1ab3c71bd39217ecea
theorem q_b1b02a9acc4f2ed21455358c9386c8b3aad44b6829459097facc3f63ecabf594 : verifiedClaim (lists_spec ([[(115),(101),(108),(108),(101),(114)],[(109),(97),(107),(101),(114)]] : List (List Nat)) ([[(109),(97),(107),(101),(114)]] : List (List Nat))) true := by
  apply checked; decide +kernel
#print axioms q_b1b02a9acc4f2ed21455358c9386c8b3aad44b6829459097facc3f63ecabf594
theorem q_6b67227c70ecdf09bd2e968899510955965dd50753159a03b15a51cc90469095 : verifiedClaim (omitted_spec ([[(65)],[(66)]] : List (List Nat)) ([[(65)]] : List (List Nat))) false := by
  apply checked; decide +kernel
#print axioms q_6b67227c70ecdf09bd2e968899510955965dd50753159a03b15a51cc90469095
theorem q_12a35398d77b1632461ac1cce9113e0c7766574df780fafbb8e124ea916750b8 : verifiedClaim (omitted_spec ([[(119),(111),(114),(107),(101),(114)]] : List (List Nat)) ([[(119),(111),(114),(107),(101),(114)],[(116),(114),(97),(105),(110),(101),(101)]] : List (List Nat))) true := by
  apply checked; decide +kernel
#print axioms q_12a35398d77b1632461ac1cce9113e0c7766574df780fafbb8e124ea916750b8
theorem q_1fbec9140dcb3aa5e439434a7942eb12f27864b02a267cfca0523d18c0e3262f : verifiedClaim (compare_spec ([50, 48, 48, 48, 45, 48, 49, 45, 48, 49] : List Nat) [50, 48, 48, 48, 45, 48, 49, 45, 48, 49]) false := by
  apply checked; decide +kernel
#print axioms q_1fbec9140dcb3aa5e439434a7942eb12f27864b02a267cfca0523d18c0e3262f
theorem q_40c67da1c62b3906d2398ec94a0d6f549b39b7facbe1cf171c9c555c519eac21 : verifiedClaim (compare_spec ([50, 48, 49, 48, 45, 48, 49, 45, 48, 50] : List Nat) [50, 48, 49, 48, 45, 48, 49, 45, 48, 51]) true := by
  apply checked; decide +kernel
#print axioms q_40c67da1c62b3906d2398ec94a0d6f549b39b7facbe1cf171c9c555c519eac21
theorem q_bb2a8a081e1f4441f10474a82893193152c5df528b881b2af0371333301f7819 : verifiedClaim (floor_spec (6) (6)) false := by
  apply checked; decide +kernel
#print axioms q_bb2a8a081e1f4441f10474a82893193152c5df528b881b2af0371333301f7819
theorem q_f91b1fc4b949d74ddc515990bb9979a7ae1c58499e81fe5e0d24e288ca3265cd : verifiedClaim (floor_spec (14) (15)) true := by
  apply checked; decide +kernel
#print axioms q_f91b1fc4b949d74ddc515990bb9979a7ae1c58499e81fe5e0d24e288ca3265cd
theorem q_762642bbf7c56dca287597d92d466b7696d50ab9362f90c006397873fc0e11e7 : verifiedClaim (neither_spec (0) (1)) false := by
  apply checked; decide +kernel
#print axioms q_762642bbf7c56dca287597d92d466b7696d50ab9362f90c006397873fc0e11e7
theorem q_00224df03a3030b12cefa492855fcbcc589ca5e7c4185fa389ff64e405adc0a3 : verifiedClaim (neither_spec (0) (0)) true := by
  apply checked; decide +kernel
#print axioms q_00224df03a3030b12cefa492855fcbcc589ca5e7c4185fa389ff64e405adc0a3
theorem q_9d718d3b30ddbc85f27c33f2b5fee5d36504ff9dc9dcb23abf2e9fdac650930b : verifiedClaim (both_spec (1) (0)) false := by
  apply checked; decide +kernel
#print axioms q_9d718d3b30ddbc85f27c33f2b5fee5d36504ff9dc9dcb23abf2e9fdac650930b
theorem q_16c1b9b545628219fda7edd481297b9e13fef863924451c3b90ec618755c681b : verifiedClaim (both_spec (1) (1)) true := by
  apply checked; decide +kernel
#print axioms q_16c1b9b545628219fda7edd481297b9e13fef863924451c3b90ec618755c681b
theorem q_50d4dab883cd9044fd0a69a921232e815c0b9091e9b3f079ef064496b900072b : verifiedClaim (compare_spec ([50, 48, 48, 48, 45, 48, 49, 45, 48, 49] : List Nat) [50, 48, 48, 48, 45, 48, 49, 45, 48, 49]) false := by
  apply checked; decide +kernel
#print axioms q_50d4dab883cd9044fd0a69a921232e815c0b9091e9b3f079ef064496b900072b
theorem q_167f2a4de87d1a423ba2aa69f7e7da3cf0cdd6bc289e57dbff97692efb55b53a : verifiedClaim (compare_spec ([49, 57, 55, 48, 45, 48, 53, 45, 48, 51] : List Nat) [49, 57, 55, 48, 45, 48, 53, 45, 48, 52]) true := by
  apply checked; decide +kernel
#print axioms q_167f2a4de87d1a423ba2aa69f7e7da3cf0cdd6bc289e57dbff97692efb55b53a
theorem q_5ec779a617c567aedc0b9286b45b80d2bd51829a868df2ec8b68b426bc11af1f : verifiedClaim (void_spec (1)) false := by
  apply checked; decide +kernel
#print axioms q_5ec779a617c567aedc0b9286b45b80d2bd51829a868df2ec8b68b426bc11af1f
theorem q_09f5f83cf4080ab53eff4107248560d5318033bcf7951b62b8808045c205cfb2 : verifiedClaim (void_spec (0)) true := by
  apply checked; decide +kernel
#print axioms q_09f5f83cf4080ab53eff4107248560d5318033bcf7951b62b8808045c205cfb2
theorem q_df028699ca9183bfd6a49e136a8ec5c385c9038708ff07c47ea5ff6be6d89cfb : verifiedClaim (compare_spec ([50, 48, 48, 48, 45, 48, 49, 45, 48, 49] : List Nat) [50, 48, 48, 48, 45, 48, 49, 45, 48, 49]) false := by
  apply checked; decide +kernel
#print axioms q_df028699ca9183bfd6a49e136a8ec5c385c9038708ff07c47ea5ff6be6d89cfb
theorem q_af4f9878e9d0c1219ae9d085d454cc2e3f815f6fb38be38f8f36a2b92b8e0d1c : verifiedClaim (compare_spec ([50, 48, 49, 49, 45, 48, 49, 45, 48, 49] : List Nat) [50, 48, 49, 50, 45, 48, 49, 45, 48, 49]) true := by
  apply checked; decide +kernel
#print axioms q_af4f9878e9d0c1219ae9d085d454cc2e3f815f6fb38be38f8f36a2b92b8e0d1c
