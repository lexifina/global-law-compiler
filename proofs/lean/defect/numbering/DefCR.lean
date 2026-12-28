-- proof-id: pf-d4787a81bcb4
import SeqFaults
import DateFaults
/-!
# Costa Rica: numbered lists and dates that depart from the plain order

7 of the 1183 theorems are the proof of a published error record. The other 1176 were each compared with the held
text of the provision named above them. In 60 the numbers are printed as stated and the law itself explains the
repeat or the gap: a true statement about the printed numbering, not a fault. In 214 they are printed as stated and
the held text does not explain it: every one was read with its surrounding text, and none is claimed
here as an error. 902 are withdrawn: the list had been read wrongly from the text, so the
statement says nothing about the law. The withdrawn and the explained ones were first sorted by rule. Then each was
read once, in the provision named above it, from an extract of the held text at the places concerned, and the full
text was opened where the extract did not settle the matter: 102 of 9,081 over all ten countries changed class. Where
a comment only counts further provisions, those were sorted by rule. In 40 the list was corrected against the text;
the comment says how. Where one theorem stands for several provisions, the comment names one of the strongest class
and counts the others.

A list is written by its runs of consecutive numbers: `[(1, 3), (3, 7)]` is 1, 2, 3, 3, 4, 5, 6, 7. `RepeatDefect`
and `JumpDefect` (lib/SeqFaults.lean) give every place, counted from 0, where a number repeats or numbers are left
out; `NoSuchDate y m d n` (lib/DateFaults.lean) says that month `m` has `n` days. Encoded: the numbers as printed, in
document order; a list may start after its first number when that stands in the heading line. The line above each
names the provision (act#place), except where the text explains nothing. -/
namespace National.DefCR
open SeqFaults DateFaults

/-! ## Carried by a published error record (7)

Each is the proof behind the error record named above it (`errors/`): two items of one list of the law bear the same
number, or a printed date does not exist. -/
-- error record e10c84958d4fec4d64f2b18d828c: leyes/1994/7472#art:73
theorem date_1975_2_29 : NoSuchDate 1975 2 29 28 := noSuchDate (by decide)
-- error record 83cbf90916b4b2e2b9842ae00d83: resoluciones/2015/14-2015-10-09#art:1
theorem date_2015_4_31 : NoSuchDate 2015 4 31 30 := noSuchDate (by decide)
-- acuerdos/2009/2-2009-06-30#art:1 (and 62 more)
-- error record 306f888828ae1e5f415ea9faa4df: reglamentos/federacion-occidental-de-municipalidades-de-alajue/2018/reglamento-para-el-reconocimiento-y-pago-de-pluses-salariale#art:1
-- error record eda9ca7eeea1098f2da5de525ba6: reglamentos/instituto-nacional-de-aprendizaje/2022/reglamento-autonomo-de-servicio-del-instituto-nacional-de-ap#art:142
theorem par_repeat_654c974c9054 : RepeatDefect [(1, 2), (2, 2)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- acuerdos/2011/3-2011-02-21#art:1 (and 16 more)
-- error record d9eca74d10eccc9f13f595e6b90f: reglamentos/colegio-de-medicos-y-cirujanos/2018/perfil-profesional-del-medico-subespecialista-en-medicina-de#art:1
theorem par_repeat_04f7a13d95dd : RepeatDefect [(1, 2), (2, 4)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2000/28861#art:17 (and 1 more)
-- error record b5c492dc07964007213d7981abb7: decretos-ejecutivos/2000/28861#art:17
theorem par_repeat_49e70883c595 : RepeatDefect [(1, 4), (4, 4), (6, 11)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- reglamentos/comite-cantonal-de-deportes-y-recreacion-de-siquir/2023/reglamento-para-el-desarrollo-de-los-procesos-de-contratacio#art:30
-- error record a4bad2b9ebb386781fb5549cefa9: reglamentos/comite-cantonal-de-deportes-y-recreacion-de-siquir/2023/reglamento-para-el-desarrollo-de-los-procesos-de-contratacio#art:30
theorem par_repeat_b70d6dba72cc : RepeatDefect [(1, 2), (2, 23)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- resoluciones/2015/139-2015-07-27#art:1 (and 4 more)
-- error record 07b1806cbb45a7f3b5c6478a62aa: resoluciones/2022/15#art:4
theorem par_repeat_6d9f51e820d7 : RepeatDefect [(1, 6), (6, 7)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)

/-! ## Printed twice, and not explained by the text (31)

The number stands twice in one list or in two articles in a row, and nothing in the held text explains it. All were
read in place. No error is
claimed, and the provisions are not named. -/
theorem par_repeat_1a409a12ec9e : RepeatDefect [(1, 3), (3, 7)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_b9d0a5bdd890 : RepeatDefect [(1, 6), (6, 6)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_229688a0c591 : RepeatDefect [(1, 3), (3, 3)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_7c3ee88c15c7 : RepeatDefect [(1, 3), (3, 5)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_e55a440b85b0 : RepeatDefect [(1, 2), (2, 5)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_2d76c9f30891 : RepeatDefect [(1, 2), (2, 2), (4, 5)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_3e9de03b35e5 : RepeatDefect [(1, 3), (3, 11)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_2c837dcdbf5c : RepeatDefect [(1, 7), (7, 7)]
    [(6, 7)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_649d9a89b2ca : RepeatDefect [(1, 7), (7, 13), (15, 16)]
    [(6, 7)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_f56584a874a5 : RepeatDefect [(1, 14), (14, 17)]
    [(13, 14)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_c934bfde9ec6 : RepeatDefect [(1, 13), (13, 17)]
    [(12, 13)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_5e46f79ec133 : RepeatDefect [(1, 3), (3, 6)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_976277112a3d : RepeatDefect [(1, 4), (4, 7)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_6ae5ea64b0e8 : RepeatDefect [(1, 6), (6, 8)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_2777dda7b807 : RepeatDefect [(1, 4), (4, 4), (6, 8)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_404dca6e9908 : RepeatDefect [(1, 5), (5, 7), (10, 11)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_c15fa0fc01df : RepeatDefect [(1, 3), (3, 3), (5, 8)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_bc934301425b : RepeatDefect [(1, 4), (4, 4), (6, 7)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_98940a9cf068 : RepeatDefect [(1, 10), (10, 18)]
    [(9, 10)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_d3365dd661cf : RepeatDefect [(2, 2), (2, 2)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_a86b01cf6775 : RepeatDefect [(1, 9), (9, 10)]
    [(8, 9)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_7f4dc6572c05 : RepeatDefect [(1, 4), (6, 6), (6, 12)]
    [(4, 6)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_b89de727bd16 : RepeatDefect [(1, 22), (22, 22), (24, 45)]
    [(21, 22)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_1539bd3244a7 : RepeatDefect [(1, 1), (3, 3), (3, 3)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_524e480fdcac : RepeatDefect [(1, 15), (15, 37)]
    [(14, 15)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_bd5cb1c41728 : RepeatDefect [(1, 2), (2, 6)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_c55ed1907efc : RepeatDefect [(1, 4), (4, 4)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_2e057c323e70 : RepeatDefect [(1, 8), (8, 8)]
    [(7, 8)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_d7e08e0d1bc1 : RepeatDefect [(1, 1), (3, 4), (6, 7), (9, 12), (14, 40), (42, 56), (58, 58), (58, 65), (67, 84), (86, 96), (98, 100)]
    [(51, 58)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_7bcc84493a14 : RepeatDefect [(2, 6), (6, 12)]
    [(4, 6)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_889542b61164 : RepeatDefect [(1, 4), (4, 20)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)

/-! ## Numbers left out, and not explained by the text (162)

The numbers are printed as stated and the held text does not say why some are missing. All were read in place. Mostly
the held text is the law as in force, or a translation, where a repealed item can vanish without a mark; the held
copy may also have lost a line. No error is claimed,
and the provisions are not named. -/
theorem par_jump_6bd0f9f35db4 : JumpDefect [(1, 2), (4, 7)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_fa87ec31fee9 : JumpDefect [(1, 4), (6, 6)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_81be44b225e3 : JumpDefect [(1, 7), (11, 11)]
    [(6, 7, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_8ad5ab6dde4c : JumpDefect [(1, 8), (14, 14)]
    [(7, 8, 14)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_a77496c2249d : JumpDefect [(1, 4), (6, 8)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_d4f2a86a05fd : JumpDefect [(1, 46), (48, 66)]
    [(45, 46, 48)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_d55c6bc6a6d9 : JumpDefect [(67, 68), (70, 122)]
    [(1, 68, 70)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_ca3f13c4ccac : JumpDefect [(1, 6), (8, 8)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_594ce4a888d3 : JumpDefect [(1, 2), (4, 4)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_c8e14ddea573 : JumpDefect [(1, 3), (12, 12)]
    [(2, 3, 12)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_11a5c5ecd37f : JumpDefect [(1, 2), (4, 5)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_d40430729c70 : JumpDefect [(1, 1), (3, 3)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_c968b9ee9b3f : JumpDefect [(1, 1), (5, 7)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_bfe000c5cbbb : JumpDefect [(1, 5), (7, 7)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_ce51a7ef1ef1 : JumpDefect [(1, 8), (10, 13)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_28f72ea92531 : JumpDefect [(1, 2), (6, 6)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_85edfe27704c : JumpDefect [(1, 1), (3, 5)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_dcaf830ef0b5 : JumpDefect [(1, 2), (4, 6)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_7b294471e553 : JumpDefect [(1, 3), (5, 8)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_210e1239fb8c : JumpDefect [(1, 1), (3, 7)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_e231e0bcf29f : JumpDefect [(1, 3), (5, 5)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_a1d5c41fce11 : JumpDefect [(1, 13), (16, 23)]
    [(12, 13, 16)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_34371ea6235c : JumpDefect [(1, 3), (5, 7)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_2e8a9e1d59e4 : JumpDefect [(1, 4), (7, 7)]
    [(3, 4, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_fff4aac3340d : JumpDefect [(1, 2), (5, 5)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_4c0b1a2c3109 : JumpDefect [(1, 1), (3, 10)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_3f4eafdcc92c : JumpDefect [(1, 3), (5, 6)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_5687d53ae257 : JumpDefect [(1, 13), (17, 17), (21, 61)]
    [(12, 13, 17), (13, 17, 21)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_cc7f4616b9eb : JumpDefect [(1, 3), (7, 7)]
    [(2, 3, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_cc1752014729 : JumpDefect [(3, 3), (7, 7)]
    [(0, 3, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_ad99c5c1ff9d : JumpDefect [(1, 6), (8, 9)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_39a496c13214 : JumpDefect [(1, 2), (4, 13)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_06479cd64d0b : JumpDefect [(1, 5), (7, 8)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_570deafedac7 : JumpDefect [(14, 15), (17, 17)]
    [(1, 15, 17)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_652cb348dc37 : JumpDefect [(7, 7), (9, 9)]
    [(0, 7, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_a354bb3e8aa9 : JumpDefect [(2, 10), (12, 16)]
    [(8, 10, 12)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_9fbde5af7d1a : JumpDefect [(1, 1), (3, 4)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_5133c0bc7fcd : JumpDefect [(1, 4), (6, 7)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_5eac3a5be78c : JumpDefect [(1, 5), (9, 9)]
    [(4, 5, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_707e36ba3c47 : JumpDefect [(1, 1), (4, 5)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_36163ef30ce5 : JumpDefect [(1, 8), (11, 11)]
    [(7, 8, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_e111e03417b5 : JumpDefect [(1, 3), (6, 6)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_b449d91843df : JumpDefect [(1, 5), (7, 11)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_42d33b89864e : JumpDefect [(1, 6), (8, 13)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_c7155816d938 : JumpDefect [(1, 3), (8, 8)]
    [(2, 3, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_7c819b16b9e2 : JumpDefect [(1, 3), (5, 9)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_d8908b39938b : JumpDefect [(1, 10), (12, 13)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_73be36df87ac : JumpDefect [(1, 34), (37, 49)]
    [(33, 34, 37)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_ef4fa7b9c972 : JumpDefect [(2, 3), (5, 5)]
    [(1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_8a8f3fd4d023 : JumpDefect [(1, 1), (3, 6)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_ab2f5708ca05 : JumpDefect [(1, 8), (10, 43)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_85d851ea58bc : JumpDefect [(12, 12), (14, 14)]
    [(0, 12, 14)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_822edcf644cc : JumpDefect [(1, 5), (10, 10)]
    [(4, 5, 10)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_b3efe10eca44 : JumpDefect [(1, 1), (3, 9)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_267d7ea74adb : JumpDefect [(2, 3), (6, 6), (9, 9)]
    [(1, 3, 6), (2, 6, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_4b5a0515c7af : JumpDefect [(1, 9), (11, 11)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_923caac27476 : JumpDefect [(1, 1), (4, 6)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_4cc0632a44cb : JumpDefect [(2, 2), (4, 5)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_814ba9546f75 : JumpDefect [(1, 1), (3, 11)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_f06e2bf3a0aa : JumpDefect [(1, 32), (34, 39)]
    [(31, 32, 34)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_172caf5e3605 : JumpDefect [(2, 2), (6, 6)]
    [(0, 2, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_c13b9494ae1f : JumpDefect [(40, 40), (46, 46)]
    [(0, 40, 46)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_0f2c9ab865fb : JumpDefect [(1, 2), (4, 10)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_3e8454915ed0 : JumpDefect [(1, 1), (5, 5)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_49271294f690 : JumpDefect [(14, 14), (45, 45)]
    [(0, 14, 45)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_232a3a352f25 : JumpDefect [(1, 5), (7, 13)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_3d7585eafc8f : JumpDefect [(1, 6), (8, 11)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_2db5b2422aed : JumpDefect [(1, 5), (7, 9)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_4bff63ab7052 : JumpDefect [(8, 36), (38, 51)]
    [(28, 36, 38)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_03f84991956e : JumpDefect [(1, 1), (6, 6)]
    [(0, 1, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_72475e3fdd22 : JumpDefect [(1, 4), (6, 31)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_ffc786ab4614 : JumpDefect [(1, 2), (4, 18)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_f1af194dc4d8 : JumpDefect [(1, 1), (8, 8)]
    [(0, 1, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_de46189d3aa0 : JumpDefect [(19, 19), (22, 22)]
    [(0, 19, 22)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_fe50eff56672 : JumpDefect [(1, 21), (23, 32)]
    [(20, 21, 23)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_0c3b5643af5f : JumpDefect [(1, 1), (45, 45)]
    [(0, 1, 45)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_57ed775ae208 : JumpDefect [(1, 2), (30, 30)]
    [(1, 2, 30)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_00875f34357a : JumpDefect [(1, 7), (9, 33)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_9ed2eff3d2d4 : JumpDefect [(1, 4), (6, 13)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_69798c08602f : JumpDefect [(12, 12), (14, 14), (18, 19), (25, 26), (37, 39), (44, 44), (46, 46), (48, 48)]
    [(0, 12, 14), (1, 14, 18), (3, 19, 25), (5, 26, 37), (8, 39, 44), (9, 44, 46), (10, 46, 48)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_473c58ef1fcb : JumpDefect [(41, 41), (43, 43), (47, 47)]
    [(0, 41, 43), (1, 43, 47)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_9293cfc803cc : JumpDefect [(1, 17), (25, 25), (28, 35), (37, 37)]
    [(16, 17, 25), (17, 25, 28), (25, 35, 37)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_e14cb77d534a : JumpDefect [(4, 4), (7, 7)]
    [(0, 4, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_203ccebdd713 : JumpDefect [(1, 8), (10, 25)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_492ad771ce7e : JumpDefect [(1, 14), (16, 25)]
    [(13, 14, 16)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_3457d6dfa6bd : JumpDefect [(16, 16), (20, 21)]
    [(0, 16, 20)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_66289c483319 : JumpDefect [(1, 4), (7, 7), (11, 11), (25, 25), (38, 38)]
    [(3, 4, 7), (4, 7, 11), (5, 11, 25), (6, 25, 38)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_adcb6b50638f : JumpDefect [(1, 1), (3, 3), (7, 7), (37, 37)]
    [(0, 1, 3), (1, 3, 7), (2, 7, 37)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_9acc98393a9c : JumpDefect [(1, 3), (7, 7)]
    [(2, 3, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_45eaa2b6714d : JumpDefect [(1, 2), (4, 5), (7, 7), (9, 9)]
    [(1, 2, 4), (3, 5, 7), (4, 7, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_bf9a3f78fd8d : JumpDefect [(1, 3), (5, 6), (8, 8)]
    [(2, 3, 5), (4, 6, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_2d96bf944537 : JumpDefect [(1, 4), (6, 25)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_8bf47595ddc0 : JumpDefect [(2, 2), (4, 4), (12, 12)]
    [(0, 2, 4), (1, 4, 12)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_7f808b8d247e : JumpDefect [(1, 4), (6, 11)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_1fad0a963452 : JumpDefect [(1, 1), (3, 6), (8, 9)]
    [(0, 1, 3), (4, 6, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_cac6fbeede45 : JumpDefect [(14, 14), (27, 27), (32, 32), (49, 49), (54, 54), (60, 60), (65, 65)]
    [(0, 14, 27), (1, 27, 32), (2, 32, 49), (3, 49, 54), (4, 54, 60), (5, 60, 65)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_4c1de8a30d97 : JumpDefect [(4, 4), (11, 11), (32, 32), (44, 46), (49, 49), (75, 75)]
    [(0, 4, 11), (1, 11, 32), (2, 32, 44), (5, 46, 49), (6, 49, 75)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_5437df01e92a : JumpDefect [(1, 3), (5, 15)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_8e59c2fb8888 : JumpDefect [(1, 3), (7, 7), (11, 11)]
    [(2, 3, 7), (3, 7, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_c3ec82acda63 : JumpDefect [(1, 2), (6, 6), (10, 17)]
    [(1, 2, 6), (2, 6, 10)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_d732e47e37a5 : JumpDefect [(1, 13), (15, 25)]
    [(12, 13, 15)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_7423905c0bc8 : JumpDefect [(3, 3), (6, 7), (17, 19)]
    [(0, 3, 6), (2, 7, 17)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_ab0136b09fff : JumpDefect [(1, 3), (6, 8)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_69fc7765b301 : JumpDefect [(1, 30), (32, 36)]
    [(29, 30, 32)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_faae433724ca : JumpDefect [(1, 3), (10, 12)]
    [(2, 3, 10)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_f255df8a6892 : JumpDefect [(1, 1), (5, 5), (12, 13)]
    [(0, 1, 5), (1, 5, 12)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_7fbc14c12e58 : JumpDefect [(1, 8), (23, 30)]
    [(7, 8, 23)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_1e9ce53119ee : JumpDefect [(1, 5), (7, 15)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_825b44010ef2 : JumpDefect [(1, 1), (5, 5), (7, 8)]
    [(0, 1, 5), (1, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_dd04ec815cd1 : JumpDefect [(1, 6), (8, 21)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_682d73d78384 : JumpDefect [(1, 5), (7, 34)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_2c3d93c7b95e : JumpDefect [(1, 1), (40, 40)]
    [(0, 1, 40)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_6618b407d52c : JumpDefect [(1, 7), (13, 51)]
    [(6, 7, 13)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_7346a5f56c29 : JumpDefect [(8, 8), (14, 18), (21, 22), (28, 29)]
    [(0, 8, 14), (5, 18, 21), (7, 22, 28)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_b3c0a6ede34a : JumpDefect [(1, 8), (11, 25)]
    [(7, 8, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_eaab8c84a01a : JumpDefect [(1, 5), (40, 40)]
    [(4, 5, 40)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_7cca1d95c21e : JumpDefect [(1, 6), (9, 11)]
    [(5, 6, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_cb3f23bd3408 : JumpDefect [(101, 107), (201, 210), (301, 308), (401, 405), (501, 504)]
    [(6, 107, 201), (16, 210, 301), (24, 308, 401), (29, 405, 501)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_bf6fce6a8e4b : JumpDefect [(1, 4), (6, 9), (28, 28), (30, 57), (60, 69)]
    [(3, 4, 6), (7, 9, 28), (8, 28, 30), (36, 57, 60)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_9f596144976e : JumpDefect [(1, 8), (10, 19), (21, 24)]
    [(7, 8, 10), (17, 19, 21)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_afef5c1951cc : JumpDefect [(3, 6), (9, 9)]
    [(3, 6, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_792fbe764684 : JumpDefect [(1, 7), (9, 23)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_7d680f588605 : JumpDefect [(1, 43), (46, 82)]
    [(42, 43, 46)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_d0fb27ed0526 : JumpDefect [(1, 7), (9, 31)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_354007da07b6 : JumpDefect [(1, 1), (3, 13)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_00ed4dcacea0 : JumpDefect [(1, 1), (6, 7)]
    [(0, 1, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_4271936a1c7d : JumpDefect [(6, 6), (8, 9)]
    [(0, 6, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_9925b50c2140 : JumpDefect [(1, 11), (13, 13)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_b6abf577371a : JumpDefect [(1, 11), (13, 16)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_442a34734bc3 : JumpDefect [(1, 2), (5, 7)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_b432b654abc0 : JumpDefect [(1, 2), (10, 13)]
    [(1, 2, 10)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_a3347e14b5cc : JumpDefect [(1, 2), (9, 11)]
    [(1, 2, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_efa845bf4528 : JumpDefect [(8, 15), (17, 32)]
    [(7, 15, 17)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_4595a1bbab04 : JumpDefect [(1, 9), (11, 18)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_3451b87adaf3 : JumpDefect [(1, 15), (17, 38)]
    [(14, 15, 17)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_4055dff5d14f : JumpDefect [(1, 26), (30, 59)]
    [(25, 26, 30)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_f4331434ddbe : JumpDefect [(1, 485), (487, 999)]
    [(484, 485, 487)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_557a2d3f9cac : JumpDefect [(1, 2), (7, 17)]
    [(1, 2, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_cf9ab64fcff5 : JumpDefect [(2, 2), (13, 15)]
    [(0, 2, 13)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_6b05d7bdc168 : JumpDefect [(1, 5), (7, 14)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_09cc1eb2d494 : JumpDefect [(1, 3), (6, 7)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_85fa8e091b81 : JumpDefect [(1, 2), (6, 7)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_05443db337ab : JumpDefect [(1, 10), (110, 110)]
    [(9, 10, 110)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_2e010df7aa3e : JumpDefect [(1, 3), (6, 6)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_c6803cf8b194 : JumpDefect [(1, 4), (6, 7)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_3a3fbaa9fcaf : JumpDefect [(1, 3), (6, 7)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_bc4c3d393821 : JumpDefect [(1, 4), (6, 6)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_38bea6a725eb : JumpDefect [(1, 3), (6, 7)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_c51c5d0edbcb : JumpDefect [(1, 4), (6, 7)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_e971cbd2fe3c : JumpDefect [(1, 3), (7, 7)]
    [(2, 3, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_10be00385597 : JumpDefect [(1, 4), (7, 7)]
    [(3, 4, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_57f83b06dff9 : JumpDefect [(1, 2), (6, 7)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_645aeb3b007a : JumpDefect [(1, 2), (4, 4), (6, 7)]
    [(1, 2, 4), (2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_2a9cd7192f9c : JumpDefect [(1, 4), (6, 7)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_a79a11241b7e : JumpDefect [(1, 4), (6, 7)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_9c44a7dae718 : JumpDefect [(1, 3), (7, 7)]
    [(2, 3, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_b3866b38b049 : JumpDefect [(1, 2), (4, 7)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_a614e768608d : JumpDefect [(1, 5), (9, 10)]
    [(4, 5, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_e62a69307504 : JumpDefect [(1, 5), (7, 7)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_a2e4b91f26fa : JumpDefect [(1, 6), (9, 11)]
    [(5, 6, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_145cb686f8f3 : JumpDefect [(1, 1), (4, 20)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_d0be40b4434a : JumpDefect [(1, 2), (4, 4), (6, 7), (9, 9), (11, 18), (20, 24), (26, 28), (30, 33), (36, 36), (39, 39), (41, 41), (43, 43), (45, 45)]
    [(1, 2, 4), (2, 4, 6), (4, 7, 9), (5, 9, 11), (13, 18, 20), (18, 24, 26), (21, 28, 30), (25, 33, 36), (26, 36, 39), (27, 39, 41), (28, 41, 43), (29, 43, 45)] := jumpDefect _ _ (by decide +kernel)

/-! ## Printed as stated, and explained by the law (60)

True statements about the printed numbering, not faults. Repealed or reserved item: the text says so in place of the
item. Amending text: only the changed items are printed, or the new text is quoted beside the old. Suffix or variant:
5bis, 5a or 5/1 follows 5, or two alternatives share a number. Annex and second text: each has its own numbering.
Versions: the wordings for two regions, dates or languages follow each other. Budget headings: only the headings that
receive money are listed. -/
-- decretos-ejecutivos/2005/32734#art:1: repealed or reserved item
theorem par_repeat_efb4f225ee3b : RepeatDefect [(3, 3), (12, 12), (23, 23), (26, 26), (34, 34), (34, 34), (51, 51)]
    [(4, 34)] := repeatDefect _ _ (by decide +kernel)
-- reglamentos/banco-popular-y-desarrollo-comunal/2010/reglamento-operativo-del-fondo-de-la-micro-pequena-y-mediana#art:2:
--   suffix or variant
theorem par_repeat_7d1602b3401e : RepeatDefect [(1, 40), (42, 43), (43, 47), (47, 55), (57, 62)]
    [(41, 43), (46, 47)] := repeatDefect _ _ (by decide +kernel)
-- reglamentos/instituto-costarricense-de-acueductos-y-alcantaril/2020/reglamento-para-la-prestacion-de-servicios-de-acueductos-y-a#art:7:
--   suffix or variant
theorem par_repeat_e9c3f0237335 : RepeatDefect [(1, 21), (21, 47), (47, 62), (64, 135)]
    [(20, 21), (47, 47)] := repeatDefect _ _ (by decide +kernel)
-- resoluciones/2025/130#art:1: repealed or reserved item (+ 1 read wrongly)
theorem par_jump_8bc33dbd835b : JumpDefect [(1, 6), (9, 10)]
    [(5, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/banco-de-costa-rica/2021/reforma-reglamento-de-tarifas-y-condiciones-para-los-servici-2021-06-15#art:1:
--   repealed or reserved item (+ 1 more, 6 read wrongly)
theorem par_jump_2a731c7a3e8d : JumpDefect [(1, 4), (10, 10)]
    [(3, 4, 10)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2008/reforma-procedimiento-general-de-evaluacion-y-acreditacion#art:7: amending text
theorem par_jump_748904ad4c5c : JumpDefect [(7, 7), (10, 10)]
    [(0, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2018/117#art:1: repealed or reserved item
theorem par_jump_0d38f6f44bdd : JumpDefect [(3, 6), (8, 8)]
    [(3, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2018/41366#art:11: repealed or reserved item (+ 5 read wrongly)
theorem par_jump_2f1f2ee9cd48 : JumpDefect [(1, 1), (4, 7)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/1996/25061#art:2: amending text
theorem par_jump_cbe295826451 : JumpDefect [(17, 17), (27, 28), (37, 37)]
    [(0, 17, 27), (2, 28, 37)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2018/41366#art:5: repealed or reserved item (+ 3 read wrongly)
theorem par_jump_4307b26a1b0f : JumpDefect [(1, 7), (12, 12)]
    [(6, 7, 12)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2008/34409#art:2: amending text
theorem par_jump_5d7057f27358 : JumpDefect [(8, 8), (30, 31)]
    [(0, 8, 30)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2018/41366#art:10: repealed or reserved item (+ 1 read wrongly)
theorem par_jump_0074ec56a6ad : JumpDefect [(1, 1), (3, 4), (8, 9), (12, 13), (15, 15)]
    [(0, 1, 3), (2, 4, 8), (4, 9, 12), (6, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2017/40365#art:2: repealed or reserved item (+ 6 more, 12 read wrongly)
theorem par_jump_4fbb504dc79d : JumpDefect [(1, 1), (4, 4)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2011/36917#art:1: repealed or reserved item
theorem par_jump_1373d0cbff73 : JumpDefect [(3, 4), (9, 9)]
    [(1, 4, 9)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2016/39950#art:1: repealed or reserved item
theorem par_jump_59a601b879bd : JumpDefect [(1, 1), (5, 5), (13, 13)]
    [(0, 1, 5), (1, 5, 13)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2018/41366#art:2: repealed or reserved item
theorem par_jump_538fef5142a4 : JumpDefect [(5, 5), (11, 12), (15, 15), (18, 18)]
    [(0, 5, 11), (2, 12, 15), (3, 15, 18)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2018/41366#art:6: repealed or reserved item
theorem par_jump_437979b38ee2 : JumpDefect [(6, 6), (8, 8), (13, 13)]
    [(0, 6, 8), (1, 8, 13)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2019/41663#art:1: repealed or reserved item
theorem par_jump_de2ae1006a5b : JumpDefect [(6, 7), (9, 9)]
    [(1, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2020/42790#art:1: repealed or reserved item
theorem par_jump_8c9b7fd1696e : JumpDefect [(1, 1), (6, 6), (33, 33)]
    [(0, 1, 6), (1, 6, 33)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2021/43207#art:1: repealed or reserved item
theorem par_jump_4064676a082d : JumpDefect [(28, 28), (31, 31)]
    [(0, 28, 31)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2022/43673#art:1: repealed or reserved item (+ 1 more)
theorem par_jump_37c54bbed48e : JumpDefect [(5, 5), (10, 10)]
    [(0, 5, 10)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2022/43855#art:2: repealed or reserved item
theorem par_jump_9a5600932eb6 : JumpDefect [(8, 8), (14, 14), (22, 22), (27, 27)]
    [(0, 8, 14), (1, 14, 22), (2, 22, 27)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2023/44073#art:1: repealed or reserved item (+ 1 more)
theorem par_jump_948e5be99acc : JumpDefect [(3, 3), (9, 9)]
    [(0, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2024/44378#art:1: repealed or reserved item
theorem par_jump_94221104d02c : JumpDefect [(9, 10), (12, 12), (14, 15), (31, 32), (38, 39)]
    [(1, 10, 12), (2, 12, 14), (4, 15, 31), (6, 32, 38)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2024/44727#art:1: amending text
theorem par_jump_2787408e7a3a : JumpDefect [(7, 8), (10, 12), (26, 26), (29, 30)]
    [(1, 8, 10), (4, 12, 26), (5, 26, 29)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2025/44910#art:1: repealed or reserved item (+ 1 read wrongly)
theorem par_jump_0eb45ed665af : JumpDefect [(2, 2), (5, 5)]
    [(0, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2025/45305#art:1: repealed or reserved item
theorem par_jump_9216a720a172 : JumpDefect [(1, 8), (14, 14)]
    [(7, 8, 14)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2026/45679#art:3: repealed or reserved item
theorem par_jump_38a6c60d9eec : JumpDefect [(4, 4), (15, 15)]
    [(0, 4, 15)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1946/540#art:1: amending text
theorem par_jump_69488fd4bffd : JumpDefect [(1, 1), (28, 28)]
    [(0, 1, 28)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1952/1455#art:1: amending text (+ 1 more, 1 read wrongly)
theorem par_jump_f8130288942d : JumpDefect [(3, 3), (6, 6)]
    [(0, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1970/4646#art:1: amending text
theorem par_jump_5c0618d998cb : JumpDefect [(1, 2), (4, 6), (10, 10)]
    [(1, 2, 4), (4, 6, 10)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1980/6450#art:1: amending text
theorem par_jump_7848fb025833 : JumpDefect [(12, 15), (28, 28)]
    [(3, 15, 28)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1988/7107#art:4: repealed or reserved item
theorem par_jump_61f49b86fd71 : JumpDefect [(1, 3), (7, 9)]
    [(2, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2019/9710#art:17: repealed or reserved item
theorem par_jump_1cf7c47016a2 : JumpDefect [(4, 4), (11, 11)]
    [(0, 4, 11)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2024/10459#art:4: amending text
theorem par_jump_800d00fda976 : JumpDefect [(2, 2), (10, 10)]
    [(0, 2, 10)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/banco-de-costa-rica/2017/reforma-reglamento-de-tarifas-y-condiciones-para-los-servici#art:1: repealed
--   or reserved item
theorem par_jump_81248826ccc4 : JumpDefect [(3, 3), (5, 6), (8, 10)]
    [(0, 3, 5), (2, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/banco-de-costa-rica/2018/reforma-reglamento-de-tarifas-y-condiciones-para-los-servici-2018-09-24#art:1:
--   repealed or reserved item
theorem par_jump_b7e445b88099 : JumpDefect [(2, 2), (4, 4), (10, 10)]
    [(0, 2, 4), (1, 4, 10)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/banco-de-costa-rica/2023/reforma-reglamento-de-tarifas-y-condiciones-para-los-servici#art:1: repealed
--   or reserved item; list corrected: numbers printed inside a line put back
theorem par_jump_2ae922deec3f : JumpDefect [(3, 3), (8, 10)]
    [(0, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/comision-nacional-de-prevencion-de-riesgos-y-atenc/2022/reforma-reglamento-autonomo-de-organizacion-y-servicio-de-la-2022-07-07#art:2:
--   repealed or reserved item
theorem par_jump_d9ec39494bfc : JumpDefect [(6, 8), (32, 32)]
    [(2, 8, 32)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-costarricense-de-electricidad/2023/reforma-reglamento-interno-del-comite-de-auditoria-y-riesgo-2023-11-14#art:1:
--   repealed or reserved item (+ 1 more)
theorem par_jump_2e7c44a11c55 : JumpDefect [(1, 1), (3, 3), (10, 10)]
    [(0, 1, 3), (1, 3, 10)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-costarricense-de-electricidad/2023/reforma-reglamento-interno-del-comite-de-auditoria-y-riesgo-2023-11-14#art:1:
--   repealed or reserved item
theorem par_jump_9cdd47bccdca : JumpDefect [(1, 1), (5, 5), (7, 7)]
    [(0, 1, 5), (1, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/junta-de-pensiones-y-jubilaciones-del-magisterio-n/2019/reforma-reglamento-de-creditos-de-vivienda#art:1:
--   repealed or reserved item (+ 1 read wrongly)
theorem par_jump_cdf83e131a22 : JumpDefect [(5, 7), (9, 9), (12, 17)]
    [(2, 7, 9), (3, 9, 12)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/junta-de-pensiones-y-jubilaciones-del-magisterio-n/2016/reforma-reglamento-de-prestamos-para-vivienda-del-regimen-de#art:1:
--   repealed or reserved item
theorem par_jump_5a9aa3b29472 : JumpDefect [(8, 8), (11, 11)]
    [(0, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/junta-de-pensiones-y-jubilaciones-del-magisterio-n/2023/reforma-reglamento-de-credito-del-fondo-especial-administrat#art:1:
--   repealed or reserved item
theorem par_jump_5cce0db20734 : JumpDefect [(5, 5), (8, 8)]
    [(0, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/junta-de-pensiones-y-jubilaciones-del-magisterio-n/2026/reforma-reglamento-de-credito-del-fondo-especial-administrat#art:1:
--   repealed or reserved item
theorem par_jump_eda1f64990bd : JumpDefect [(2, 5), (7, 8)]
    [(3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2012/212#art:1: repealed or reserved item
theorem par_jump_2e4d194c73f4 : JumpDefect [(1, 143), (153, 160)]
    [(142, 143, 153)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2012/223#art:1: repealed or reserved item; list corrected: numbers printed inside a line put back
theorem par_jump_3b90f60a369e : JumpDefect [(1, 50), (96, 100)]
    [(49, 50, 96)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2020/34#art:1: repealed or reserved item
theorem par_jump_4221cf36eff6 : JumpDefect [(2, 2), (9, 9)]
    [(0, 2, 9)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2020/64#art:1: amending text
theorem par_jump_3121f3e17853 : JumpDefect [(10, 10), (13, 13), (15, 15), (19, 19)]
    [(0, 10, 13), (1, 13, 15), (2, 15, 19)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2021/207#art:1: repealed or reserved item; list corrected: cut where another list begins
theorem par_jump_e16930a1805d : JumpDefect [(115, 116), (120, 120)]
    [(1, 116, 120)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2021/207#art:1: repealed or reserved item; list corrected: cut where another list begins
theorem par_jump_310dee91e0c8 : JumpDefect [(7, 8), (10, 10)]
    [(1, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2021/8-2021-03-24#art:1: repealed or reserved item
theorem par_jump_bbaa4b8a20a3 : JumpDefect [(16, 16), (19, 19)]
    [(0, 16, 19)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2024/38-2024-05-28#art:1: repealed or reserved item; list corrected: numbers printed inside a line
--   put back and cut where another list begins
theorem par_jump_b81b69bf8295 : JumpDefect [(9, 13), (15, 15)]
    [(4, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1965/3504#art:54~2: suffix or variant
theorem art_repeat_bc65e915e774 : RepeatDefect [(1, 54), (54, 115)]
    [(53, 54)] := repeatDefect _ _ (by decide +kernel)
-- reglamentos/colegio-de-licenciados-y-profesores-en-letras-filo/2016/reforma-manual-de-politicas-y-procedimientos-del-departament#art:1:
--   amending text
theorem par_jump_627b34058610 : JumpDefect [(8, 9), (21, 21)]
    [(1, 9, 21)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/comision-nacional-de-prestamos-para-la-educacion/2023/reforma-reglamento-de-credito-2023-09-07#art:1:
--   amending text; list corrected: cut where another list begins
theorem par_jump_b30d053c53dd : JumpDefect [(9, 10), (16, 17), (20, 20)]
    [(1, 10, 16), (3, 17, 20)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-costarricense-de-puertos-del-pacifico/2010/reforma-reglamento-general-de-servicios-portuarios-del-insti#art:1:
--   amending text
theorem par_jump_141e9b2ad650 : JumpDefect [(1, 1), (34, 34)]
    [(0, 1, 34)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1991/7223#art:4: suffix or variant
theorem par_repeat_dd9aa1fa9434 : RepeatDefect [(1, 2), (2, 2), (2, 3), (3, 4), (4, 5)]
    [(1, 2), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- leyes/1998/7808#art:1: suffix or variant
theorem par_repeat_d5eb2e553c88 : RepeatDefect [(1, 2), (2, 3), (3, 4), (4, 5), (8, 9)]
    [(1, 2), (3, 3), (5, 4)] := repeatDefect _ _ (by decide +kernel)
-- reglamentos/comision-nacional-de-prestamos-para-la-educacion/2023/reforma-reglamento-de-credito-2023-11-09#art:1:
--   amending text
theorem par_jump_ce595b0bc13d : JumpDefect [(23, 23), (29, 29), (31, 31), (55, 55)]
    [(0, 23, 29), (1, 29, 31), (2, 31, 55)] := jumpDefect _ _ (by decide +kernel)

/-! ## Dates that do not exist, without a linked error record (21)

The date is printed as stated and is not in the calendar. No error is claimed here: the slip may be in the held copy,
or the text quotes the date to correct it. The provisions are not named. -/
theorem date_2017_11_31 : NoSuchDate 2017 11 31 30 := noSuchDate (by decide)
theorem date_2018_2_31 : NoSuchDate 2018 2 31 28 := noSuchDate (by decide)
theorem date_2024_9_31 : NoSuchDate 2024 9 31 30 := noSuchDate (by decide)
theorem date_2022_11_31 : NoSuchDate 2022 11 31 30 := noSuchDate (by decide)
theorem date_2003_9_31 : NoSuchDate 2003 9 31 30 := noSuchDate (by decide)
theorem date_2025_6_31 : NoSuchDate 2025 6 31 30 := noSuchDate (by decide)
theorem date_1953_2_29 : NoSuchDate 1953 2 29 28 := noSuchDate (by decide)
theorem date_1995_11_31 : NoSuchDate 1995 11 31 30 := noSuchDate (by decide)
theorem date_2007_11_31 : NoSuchDate 2007 11 31 30 := noSuchDate (by decide)
theorem date_2009_2_29 : NoSuchDate 2009 2 29 28 := noSuchDate (by decide)
theorem date_1992_4_31 : NoSuchDate 1992 4 31 30 := noSuchDate (by decide)
theorem date_1963_9_31 : NoSuchDate 1963 9 31 30 := noSuchDate (by decide)
theorem date_2008_9_31 : NoSuchDate 2008 9 31 30 := noSuchDate (by decide)
theorem date_2020_4_31 : NoSuchDate 2020 4 31 30 := noSuchDate (by decide)
theorem date_2017_2_29 : NoSuchDate 2017 2 29 28 := noSuchDate (by decide)
theorem date_2000_9_31 : NoSuchDate 2000 9 31 30 := noSuchDate (by decide)
theorem date_2009_6_31 : NoSuchDate 2009 6 31 30 := noSuchDate (by decide)
theorem date_2011_11_31 : NoSuchDate 2011 11 31 30 := noSuchDate (by decide)
theorem date_2016_11_31 : NoSuchDate 2016 11 31 30 := noSuchDate (by decide)
theorem date_2016_2_30 : NoSuchDate 2016 2 30 29 := noSuchDate (by decide)
theorem date_2018_6_31 : NoSuchDate 2018 6 31 30 := noSuchDate (by decide)

/-! ## Withdrawn: the list was read wrongly (902)

The theorem is true of its own numbers, but the law does not print them as one list, so it says nothing about the
law. Two lists; outer and inner list: numbers of different lists were joined. New heading: another list begins there.
Two columns: a table or two languages side by side. Number in the line: the number said to be missing is printed
inside a line or in another form. Not an item number: part of a longer label, an amount, a reference. Items between:
items with those numbers stand between the two and were missed, or belong to another list. Another series; broken
line; printed range: the next number is not the next item. -/
-- acuerdos/2016/115#art:1: new heading (+ 15 more, also read wrongly)
theorem par_repeat_262e8db2315c : RepeatDefect [(1, 2), (2, 3)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- resoluciones/2006/4-2006-07-07#art:1: outer and inner list
theorem par_jump_0a169ab7c630 : JumpDefect [(3, 3), (6, 7)]
    [(0, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- circulares/1988/manual-de-normas-tecnicas-sobre-presupuesto-que-deben-observ#art:1: not an item number, number in
--   the line
theorem par_jump_e7ad762fc05f : JumpDefect [(500, 512), (550, 557), (559, 560), (563, 568), (600, 609), (650, 656), (660, 664), (700, 710), (750, 752)]
    [(12, 512, 550), (20, 557, 559), (22, 560, 563), (28, 568, 600), (38, 609, 650), (45, 656, 660), (50, 664, 700), (61, 710, 750)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1989/7123#art:3: not an item number
theorem par_jump_ae6ed91919f8 : JumpDefect [(1, 8), (15, 15), (30, 30)]
    [(7, 8, 15), (8, 15, 30)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1994/7388#art:4: broken line
theorem par_jump_513e965fa7bf : JumpDefect [(4, 4), (30, 30), (360, 360)]
    [(0, 4, 30), (1, 30, 360)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2002/requisitos-por-area-de-servicios-del-instituto-nacional-de-v#art:1: two lists (+ 1 more, also read
--   wrongly)
theorem par_repeat_62c1d3f92602 : RepeatDefect [(1, 2), (2, 8)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/1972/2425#art:1: two lists (+ 1 more, also read wrongly)
theorem par_repeat_10dd700a0e4a : RepeatDefect [(7, 7), (7, 7)]
    [(0, 7)] := repeatDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2020/42784#art:5: outer and inner list
theorem par_repeat_963399ad0559 : RepeatDefect [(1, 5), (5, 6)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2022/43843#art:1: two lists
theorem par_repeat_fa66d8801c93 : RepeatDefect [(1, 3), (3, 3), (11, 11)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- leyes/2002/8240#art:1: two lists
theorem par_repeat_a1208f0bc529 : RepeatDefect [(1, 2), (2, 7)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- reglamentos/consejo-nacional-de-supervision-del-sistema-financ/2002/reforma-a-varias-normas-y-reglamentos#art:2:
--   outer and inner list
theorem par_repeat_206eac830fa6 : RepeatDefect [(2, 2), (2, 2), (5, 5)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- resoluciones/2022/2540#art:3: outer and inner list
theorem par_repeat_12a9ab04a715 : RepeatDefect [(3, 3), (3, 6)]
    [(0, 3)] := repeatDefect _ _ (by decide +kernel)
-- resoluciones/2023/294#art:1: two lists
theorem par_repeat_438f159077a2 : RepeatDefect [(1, 2), (2, 2), (5, 5)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- resoluciones/2024/8#art:1: two lists
theorem par_repeat_60f6ec5d0e8f : RepeatDefect [(1, 2), (2, 2), (2, 9)]
    [(1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- acuerdos/2002/requisitos-por-area-de-servicios-del-instituto-nacional-de-v#art:1: outer and inner list (+ 19 more,
--   also read wrongly)
theorem par_jump_782a0ebfba28 : JumpDefect [(1, 8), (10, 10)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2010/normativa-tecnica-aplicable-al-seguro-de-riesgos-del-trabajo#art:17: not an item number (+ 3 more,
--   also read wrongly)
theorem par_jump_710e1c77342a : JumpDefect [(1, 3), (17, 17)]
    [(2, 3, 17)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2011/15-2011-12-19#art:1: outer and inner list (+ 7 more, also read wrongly)
theorem par_jump_773dcb4f4b2c : JumpDefect [(1, 3), (11, 11)]
    [(2, 3, 11)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2021/manual-para-la-elaboracion-de-planes-reguladores-costeros-en#art:1: outer and inner list (+ 4 more,
--   also read wrongly)
theorem par_jump_bc24ba6ee66e : JumpDefect [(1, 2), (8, 8)]
    [(1, 2, 8)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2024/275#art:1: outer and inner list (+ 2 more, also read wrongly)
theorem par_jump_2b68d7d1b42d : JumpDefect [(1, 1), (5, 10)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2016/39702#art:1: two lists
theorem par_jump_77ef89ca99b1 : JumpDefect [(10, 10), (31, 31)]
    [(0, 10, 31)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2022/43442#art:1: two lists
theorem par_jump_c2a2c78fbdee : JumpDefect [(1, 8), (13, 13)]
    [(7, 8, 13)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1988/7097#art:19: two lists
theorem par_jump_89d096ab03e5 : JumpDefect [(2, 2), (46, 46)]
    [(0, 2, 46)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1988/7099#art:1: not an item number
theorem par_jump_d084a35335d8 : JumpDefect [(10, 10), (45, 45)]
    [(0, 10, 45)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1989/7123#art:6: not an item number
theorem par_jump_30aa31374b31 : JumpDefect [(1, 8), (30, 30)]
    [(7, 8, 30)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1993/7371#art:1: broken line
theorem par_jump_72bc71d9590d : JumpDefect [(30, 30), (90, 90)]
    [(0, 30, 90)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/banco-de-costa-rica/2021/reforma-reglamento-de-tarifas-y-condiciones-para-los-servici#art:1: outer and
--   inner list
theorem par_jump_1da29c67f0fe : JumpDefect [(1, 2), (10, 10)]
    [(1, 2, 10)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2017/225#art:1: two lists
theorem par_jump_111522b6a76e : JumpDefect [(1, 2), (16, 16)]
    [(1, 2, 16)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2017/29#art:1: two lists (+ 1 more, also read wrongly)
theorem par_jump_69d9dbfab61e : JumpDefect [(1, 1), (9, 9)]
    [(0, 1, 9)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2022/6#art:1: two lists
theorem par_jump_37aa30ae0afd : JumpDefect [(1, 6), (28, 28)]
    [(5, 6, 28)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2023/20#art:1: outer and inner list
theorem par_jump_9a4364b79faf : JumpDefect [(1, 6), (18, 18)]
    [(5, 6, 18)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2025/14#art:1: outer and inner list
theorem par_jump_7b63c73b5789 : JumpDefect [(1, 4), (9, 13)]
    [(3, 4, 9)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2010/4#art:1: two lists (+ 8 more, also read wrongly)
theorem par_repeat_b4dac0f0bc26 : RepeatDefect [(1, 4), (4, 5)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- acuerdos/1999/norma-tecnica-del-seguro-obligatorio-de-riesgos-del-trabajo#art:1: two lists (+ 8 more, also read
--   wrongly)
theorem par_repeat_d1d9856a2d34 : RepeatDefect [(1, 3), (3, 4)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- acuerdos/2005/distinciones-que-otorga-la-junta-directiva-del-colegio-de-fa#art:4: outer and inner list (+ 1 more,
--   also read wrongly)
theorem par_repeat_f9f63735c252 : RepeatDefect [(1, 5), (5, 5)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- acuerdos/2006/24-2006-12-15#art:1: two columns (+ 1 more, also read wrongly)
theorem par_repeat_d1bfee561019 : RepeatDefect [(1, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2)]
    [(1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2), (8, 2), (9, 2), (10, 2), (11, 2), (12, 2), (13, 2), (14, 2), (15, 2), (16, 2), (17, 2)] := repeatDefect _ _ (by decide +kernel)
-- acuerdos/2006/acuerdos-de-interes-publico-meses-noviembre-y-diciembre-ano#art:1: not an item number
theorem par_repeat_fbe378bae719 : RepeatDefect [(0, 0), (0, 0), (0, 0)]
    [(0, 0), (1, 0)] := repeatDefect _ _ (by decide +kernel)
-- acuerdos/2006/guia-con-los-requisitos-minimos-para-confeccionar-un-perfil#art:1: not an item number
theorem par_repeat_b817153dca75 : RepeatDefect [(0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0)]
    [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0)] := repeatDefect _ _ (by decide +kernel)
-- acuerdos/2012/417#art:1: two columns
theorem par_repeat_1777b3d333fc : RepeatDefect [(1, 2), (2, 2), (2, 3), (3, 17)]
    [(1, 2), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- acuerdos/2015/eca-mc-c12-criterios-para-la-guia-de-aplicacion-de-la-norma#art:1: two lists (+ 3 more, also read
--   wrongly)
theorem par_repeat_4e0ccf549a43 : RepeatDefect [(3, 5), (5, 6)]
    [(2, 5)] := repeatDefect _ _ (by decide +kernel)
-- acuerdos/2015/eca-mc-c12-criterios-para-la-guia-de-aplicacion-de-la-norma#art:1: two columns (+ 3 more, also read
--   wrongly)
theorem par_repeat_5b3a7b6cab79 : RepeatDefect [(1, 1), (6, 6), (6, 7), (7, 8), (8, 8), (8, 8), (8, 8), (8, 8)]
    [(1, 6), (3, 7), (5, 8), (6, 8), (7, 8), (8, 8)] := repeatDefect _ _ (by decide +kernel)
-- acuerdos/2017/1021#art:3: two lists
theorem par_repeat_be0fe16628b0 : RepeatDefect [(1, 2), (2, 2), (2, 2), (6, 7)]
    [(1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- acuerdos/2018/procedimiento-eca-mc-c-18-criterios-para-evaluacion-y-acredi#art:1: two lists (+ 2 more, also read
--   wrongly)
theorem par_repeat_117705a1f138 : RepeatDefect [(1, 5), (5, 7)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- acuerdos/2020/1577p#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_repeat_14acda5a6b78 : RepeatDefect [(1, 4), (4, 6)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- circulares/2022/1-2022-03-24#art:1: two lists
theorem par_repeat_a15cefa77369 : RepeatDefect [(2, 2), (2, 2), (2, 2)]
    [(0, 2), (1, 2)] := repeatDefect _ _ (by decide +kernel)
-- circulares/2024/194#art:1: two lists
theorem par_repeat_3b23f278c704 : RepeatDefect [(3, 3), (3, 3)]
    [(0, 3)] := repeatDefect _ _ (by decide +kernel)
-- circulares/2024/213#art:1: outer and inner list
theorem par_repeat_420008145d9f : RepeatDefect [(1, 4), (4, 11)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/1994/23423#art:1: two lists
theorem par_repeat_8b9f6bfa0c4e : RepeatDefect [(1, 2), (5, 5), (5, 6)]
    [(2, 5)] := repeatDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2006/33371#art:1: two lists (+ 1 more, also read wrongly)
theorem par_repeat_8678d94433f6 : RepeatDefect [(1, 2), (2, 3), (3, 7)]
    [(1, 2), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2012/37081#art:1: not an item number (+ 1 more, also read wrongly)
theorem par_repeat_0c49224c038c : RepeatDefect [(0, 0), (0, 0)]
    [(0, 0)] := repeatDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2012/37347#art:1: two lists
theorem par_repeat_0b5745e4c467 : RepeatDefect [(3, 3), (3, 3), (3, 3), (3, 3)]
    [(0, 3), (1, 3), (2, 3)] := repeatDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2015/39508#art:19: two lists (+ 2 more, also read wrongly)
theorem par_repeat_fd459325c4bc : RepeatDefect [(2, 2), (2, 4)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2016/39946#art:1: not an item number
theorem par_repeat_491e404911ca : RepeatDefect [(2, 7), (7, 10)]
    [(5, 7)] := repeatDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2017/40623#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_repeat_bd15908a86ae : RepeatDefect [(2, 2), (2, 5)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2021/43015#art:1: two lists
theorem par_repeat_c2ef6ce4651e : RepeatDefect [(1, 5), (9, 9), (16, 16), (16, 16)]
    [(6, 16)] := repeatDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2026/45811#art:1: two lists, not an item number (+ 1 more, also read wrongly)
theorem par_repeat_b542a7d8d040 : RepeatDefect [(1, 2), (2, 2), (2, 2)]
    [(1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2022/43839#art:1: two columns, not an item number
theorem par_repeat_aa4aabeb29fa : RepeatDefect [(1, 4), (4, 4), (4, 4)]
    [(3, 4), (4, 4)] := repeatDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2023/44252#art:23: two columns, outer and inner list
theorem par_repeat_3bfccfdfbb49 : RepeatDefect [(1, 2), (2, 2), (2, 2), (4, 4)]
    [(1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2024/44523#art:1: two lists
theorem par_repeat_93af57cad3b4 : RepeatDefect [(1, 2), (2, 10)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2024/44844#art:1: two lists
theorem par_repeat_1423620a381e : RepeatDefect [(1, 8), (8, 17)]
    [(7, 8)] := repeatDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2025/45247#art:1: two lists
theorem par_repeat_7ed5c239b936 : RepeatDefect [(1, 2), (2, 4), (6, 6)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- directrices/2014/11#art:6: two lists
theorem par_repeat_98c9fbe391eb : RepeatDefect [(1, 4), (4, 4), (4, 5)]
    [(3, 4), (4, 4)] := repeatDefect _ _ (by decide +kernel)
-- directrices/2014/11#art:6: outer and inner list
theorem par_repeat_87160efa30a7 : RepeatDefect [(1, 9), (9, 9)]
    [(8, 9)] := repeatDefect _ _ (by decide +kernel)
-- directrices/2014/11#art:6: outer and inner list
theorem par_repeat_0ddfb462642c : RepeatDefect [(1, 4), (10, 10), (10, 10)]
    [(4, 10)] := repeatDefect _ _ (by decide +kernel)
-- leyes/1941/2-1941-04-08#art:1: two lists
theorem par_repeat_0dd0984d39da : RepeatDefect [(2, 2), (2, 4), (90, 90)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- leyes/1969/4364#art:1: two lists
theorem par_repeat_49c8566f4da7 : RepeatDefect [(1, 2), (2, 2), (5, 5), (7, 9), (12, 13)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- leyes/1986/7036#art:1: two lists (+ 1 more, also read wrongly)
theorem par_repeat_f0938464d9d0 : RepeatDefect [(2, 2), (2, 3)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- leyes/1988/7096#art:1: two lists
theorem par_repeat_85e3df37e755 : RepeatDefect [(1, 2), (2, 2), (30, 30)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- leyes/1989/7123#art:1: new heading
theorem par_repeat_d70fd74c5cd9 : RepeatDefect [(30, 30), (30, 30)]
    [(0, 30)] := repeatDefect _ _ (by decide +kernel)
-- leyes/1991/7237#art:1: new heading
theorem par_repeat_e0cc3406a7b5 : RepeatDefect [(18, 18), (30, 30), (30, 30)]
    [(1, 30)] := repeatDefect _ _ (by decide +kernel)
-- leyes/1994/7475#art:1: two lists
theorem par_repeat_8ec450faafcb : RepeatDefect [(5, 5), (5, 6)]
    [(0, 5)] := repeatDefect _ _ (by decide +kernel)
-- leyes/2002/8269#art:1: not an item number
theorem par_repeat_22338760aed2 : RepeatDefect [(506, 506), (506, 506)]
    [(0, 506)] := repeatDefect _ _ (by decide +kernel)
-- reglamentos/banco-de-costa-rica/2008/reforma-integral-reglamento-de-tarifas-y-condiciones-para-lo#art:1: outer and
--   inner list
theorem par_repeat_fb1ab82c1312 : RepeatDefect [(1, 2), (2, 2), (4, 7), (12, 20), (22, 25)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- reglamentos/caja-costarricense-de-seguro-social/2003/normativa-en-materia-de-recursos-humanos-que-posibilita-la-i#art:10:
--   two lists
theorem par_repeat_b796642f1991 : RepeatDefect [(10, 10), (10, 10)]
    [(0, 10)] := repeatDefect _ _ (by decide +kernel)
-- reglamentos/caja-costarricense-de-seguro-social/2014/reforma-reglamento-de-concursos-para-el-nombramiento-en-prop#art:1:
--   outer and inner list (+ 1 more, also read wrongly)
theorem par_repeat_f0832b815306 : RepeatDefect [(1, 3), (3, 10)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- reglamentos/comision-nacional-de-prestamos-para-la-educacion/2024/reforma-reglamento-de-credito#art:1: two columns
theorem par_repeat_1ee94f46a05b : RepeatDefect [(14, 14), (14, 14), (22, 22), (22, 22), (25, 25), (25, 25), (31, 31), (31, 32), (36, 36), (36, 36), (40, 40), (40, 41), (41, 41), (45, 45), (45, 46), (46, 47), (47, 47), (55, 55), (55, 55)]
    [(0, 14), (2, 22), (4, 25), (6, 31), (9, 36), (11, 40), (13, 41), (15, 45), (17, 46), (19, 47), (21, 55)] := repeatDefect _ _ (by decide +kernel)
-- reglamentos/consejo-nacional-de-supervision-del-sistema-financ/2013/reforma-normativa-contable-aplicable-a-los-entes-supervisado#art:2:
--   two lists
theorem par_repeat_c05b7a9e5e45 : RepeatDefect [(1, 2), (2, 2), (13, 18)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- reglamentos/consejo-nacional-de-supervision-del-sistema-financ/2018/reglamento-de-informacion-financiera#art:41:
--   two lists
theorem par_repeat_8fc980f91892 : RepeatDefect [(3, 3), (3, 10)]
    [(0, 3)] := repeatDefect _ _ (by decide +kernel)
-- reglamentos/consejo-nacional-de-supervision-del-sistema-financ/2018/reglamento-de-informacion-financiera#art:41:
--   two lists
theorem par_repeat_0b3bb6bd351a : RepeatDefect [(1, 2), (2, 3), (188, 188)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- reglamentos/defensoria-de-los-habitantes-de-la-republica/2021/reglamento-la-gestion-autorizacion-control-y-fiscalizacion-d#art:31:
--   two columns, not an item number
theorem par_repeat_ef778ce3c6f3 : RepeatDefect [(1, 3), (3, 3), (3, 3), (3, 9)]
    [(2, 3), (3, 3), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- reglamentos/instituto-costarricense-de-electricidad/2022/instructivo-para-facilitar-el-acceso-a-tramites-de-telecomun#art:1:
--   two lists (+ 1 more, also read wrongly)
theorem par_repeat_c25f2f7e82ad : RepeatDefect [(1, 2), (2, 3), (5, 5)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- reglamentos/instituto-costarricense-de-turismo/2013/reglamento-del-fondo-de-jubilaciones-de-los-funcionarios-y-e#art:26:
--   two columns, not an item number (+ 1 more, also read wrongly)
theorem par_repeat_003c280fcec1 : RepeatDefect [(1, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 6), (6, 6), (6, 6), (6, 6), (6, 6), (6, 6), (6, 6), (6, 6)]
    [(2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (7, 3), (9, 4), (10, 4), (11, 4), (12, 4), (13, 4), (14, 4), (15, 4), (16, 4), (17, 4), (18, 4), (21, 6), (22, 6), (23, 6), (24, 6), (25, 6), (26, 6), (27, 6)] := repeatDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-aprendizaje/2022/manual-de-clases-institucional-marzo-2022#art:1: outer and
--   inner list
theorem par_repeat_2dc5b6e468c0 : RepeatDefect [(1, 2), (5, 7), (7, 7)]
    [(4, 7)] := repeatDefect _ _ (by decide +kernel)
-- resoluciones/2001/1832#art:1: two lists
theorem par_repeat_681de86b9208 : RepeatDefect [(1, 7), (7, 8)]
    [(6, 7)] := repeatDefect _ _ (by decide +kernel)
-- resoluciones/2005/203#art:1: two lists
theorem par_repeat_6423497bb4d9 : RepeatDefect [(1, 2), (2, 14)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- resoluciones/2011/429a#art:5: two lists (+ 1 more, also read wrongly)
theorem par_repeat_499e81da9ee1 : RepeatDefect [(5, 5), (5, 5)]
    [(0, 5)] := repeatDefect _ _ (by decide +kernel)
-- resoluciones/2012/199#art:1: two columns (+ 1 more, also read wrongly)
theorem par_repeat_06c489f47d42 : RepeatDefect [(1, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2)]
    [(1, 2), (2, 2), (3, 2), (4, 2), (5, 2)] := repeatDefect _ _ (by decide +kernel)
-- resoluciones/2014/151#art:1: two lists
theorem par_repeat_4f454a800743 : RepeatDefect [(2, 4), (4, 4), (6, 12)]
    [(2, 4)] := repeatDefect _ _ (by decide +kernel)
-- resoluciones/2022/7853#art:1: two lists
theorem par_repeat_462c028e6d4e : RepeatDefect [(2, 5), (5, 5)]
    [(3, 5)] := repeatDefect _ _ (by decide +kernel)
-- resoluciones/2023/106#art:1: two lists
theorem par_repeat_c8cd4d726537 : RepeatDefect [(1, 2), (5, 5), (5, 5)]
    [(2, 5)] := repeatDefect _ _ (by decide +kernel)
-- resoluciones/2023/234#art:1: two lists
theorem par_repeat_b26b3f671a4e : RepeatDefect [(1, 2), (2, 2), (4, 6)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- resoluciones/2023/36#art:1: two lists
theorem par_repeat_532fa66119d0 : RepeatDefect [(2, 6), (6, 8)]
    [(4, 6)] := repeatDefect _ _ (by decide +kernel)
-- resoluciones/2023/5-2023-04-17#art:1: outer and inner list
theorem par_repeat_ca3436871e0f : RepeatDefect [(1, 1), (3, 9), (11, 11), (11, 30)]
    [(8, 11)] := repeatDefect _ _ (by decide +kernel)
-- resoluciones/2025/68#art:1: two lists
theorem par_repeat_261e65d0509d : RepeatDefect [(1, 6), (9, 9), (9, 9)]
    [(6, 9)] := repeatDefect _ _ (by decide +kernel)
-- tratados/1994/tratado-de-libre-comercio-con-mexico-tlc-f23341#art:1: two columns
theorem par_repeat_e745f4a27b91 : RepeatDefect [(1, 20), (20, 20), (20, 20), (20, 21), (21, 22), (22, 22), (24, 24), (24, 27), (29, 36)]
    [(19, 20), (20, 20), (21, 20), (23, 21), (25, 22), (27, 24)] := repeatDefect _ _ (by decide +kernel)
-- tratados/2008/codigo-internacional-para-la-construccion-y-el-equipo-de#art:15: not an item number
theorem par_repeat_294a86c1faa6 : RepeatDefect [(15, 15), (15, 15), (15, 15)]
    [(0, 15), (1, 15)] := repeatDefect _ _ (by decide +kernel)
-- tratados/2013/tratado-de-libre-comercio-con-la-republica-del-peru#art:3: two lists
theorem par_repeat_99628f9d930b : RepeatDefect [(1, 2), (10, 10), (10, 10)]
    [(2, 10)] := repeatDefect _ _ (by decide +kernel)
-- tratados/2023/aprueba-enmienda-al-tratado-de-libre-comercio-entre-los#art:1: two lists
theorem par_repeat_f6e3160dd4c8 : RepeatDefect [(1, 2), (2, 24)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- acuerdos/1998/norma-tecnica-del-seguro-riesgos-del-trabajo-y-salud-ocupaci#art:1: number in the line
theorem par_jump_46e2da11d25e : JumpDefect [(1, 4), (6, 6), (11, 14), (17, 17), (19, 19)]
    [(3, 4, 6), (4, 6, 11), (8, 14, 17), (9, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/1999/norma-tecnica-del-seguro-obligatorio-de-riesgos-del-trabajo#art:1: number in the line
theorem par_jump_cf3a275ee2d8 : JumpDefect [(1, 4), (12, 13)]
    [(3, 4, 12)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2000/norma-tecnica-del-seguro-riesgos-del-trabajo-y-salud-ocupaci#art:1: number in the line (+ 4 more,
--   also read wrongly)
theorem par_jump_2672dcafb023 : JumpDefect [(1, 1), (5, 6)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2000/norma-tecnica-del-seguro-riesgos-del-trabajo-y-salud-ocupaci#art:1: outer and inner list (+ 1 more,
--   also read wrongly)
theorem par_jump_60453748e803 : JumpDefect [(1, 2), (11, 14)]
    [(1, 2, 11)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2002/requisitos-por-area-de-servicios-del-instituto-nacional-de-v#art:1: number in the line
theorem par_jump_cb931c6ac819 : JumpDefect [(1, 9), (11, 13), (15, 29)]
    [(8, 9, 11), (11, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2002/requisitos-por-area-de-servicios-del-instituto-nacional-de-v#art:1: outer and inner list
theorem par_jump_1f8e41b351ee : JumpDefect [(1, 5), (8, 8)]
    [(4, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2002/requisitos-por-area-de-servicios-del-instituto-nacional-de-v#art:1: outer and inner list
theorem par_jump_81cdc7eaec93 : JumpDefect [(1, 5), (11, 11)]
    [(4, 5, 11)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2002/requisitos-por-area-de-servicios-del-instituto-nacional-de-v#art:1: outer and inner list
theorem par_jump_bcdba1a14b78 : JumpDefect [(1, 6), (12, 12)]
    [(5, 6, 12)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2002/requisitos-por-area-de-servicios-del-instituto-nacional-de-v#art:1: outer and inner list
theorem par_jump_932236ca1f9c : JumpDefect [(1, 4), (15, 15)]
    [(3, 4, 15)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2002/tramites-y-procedimientos-del-ministerio-de-ciencia-y-tecnol#art:1: number in the line, outer and
--   inner list
theorem par_jump_6f194d5f5f2f : JumpDefect [(1, 3), (5, 8), (10, 12)]
    [(2, 3, 5), (6, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2002/tramites-y-procedimientos-del-ministerio-de-ciencia-y-tecnol#art:1: number in the line (+ 6 more,
--   also read wrongly)
theorem par_jump_9b4c1d41028b : JumpDefect [(1, 9), (11, 12)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2002/tramites-y-procedimientos-del-ministerio-de-ciencia-y-tecnol#art:1: number in the line
theorem par_jump_d5ab259cc489 : JumpDefect [(1, 4), (6, 6), (8, 8)]
    [(3, 4, 6), (4, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2003/listado-oficial-de-la-cartera-de-servicios-tramites-y-requis#art:1: number in the line
theorem par_jump_1c041147e686 : JumpDefect [(1, 5), (7, 25), (27, 28)]
    [(4, 5, 7), (23, 25, 27)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2003/tramites-varios#art:1: number in the line (+ 2 more, also read wrongly)
theorem par_jump_38287b7a934a : JumpDefect [(1, 9), (11, 14)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2004/11#art:1: number in the line
theorem par_jump_6db17802929a : JumpDefect [(2, 2), (15, 17)]
    [(0, 2, 15)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2004/12#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_456f99e5dc89 : JumpDefect [(1, 1), (9, 16)]
    [(0, 1, 9)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2004/1330#art:1: number in the line
theorem par_jump_8e92cd601413 : JumpDefect [(2, 9), (11, 12)]
    [(7, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2004/requisitos-procedimientos-y-tramites-del-banco-central-de-co#art:1: number in the line (+ 1 more,
--   also read wrongly)
theorem par_jump_40b07893eebc : JumpDefect [(1, 15), (17, 18)]
    [(14, 15, 17)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2005/normas-tecnicas-del-seguro-de-riesgos-de-trabajo#art:1: items between
theorem par_jump_9bd9b97021f7 : JumpDefect [(1, 4), (83, 83)]
    [(3, 4, 83)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2006/norma-tecnica-del-seguro-de-riesgos-de-trabajo#art:1: number in the line (+ 7 more, also read
--   wrongly)
theorem par_jump_dc5483d88f00 : JumpDefect [(1, 4), (8, 8)]
    [(3, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2006/norma-tecnica-del-seguro-de-riesgos-de-trabajo#art:1: number in the line
theorem par_jump_a1c7a1b439de : JumpDefect [(1, 6), (9, 9)]
    [(5, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2006/norma-tecnica-del-seguro-de-riesgos-de-trabajo#art:1: outer and inner list (+ 2 more, also read
--   wrongly)
theorem par_jump_a0cfa4ae874e : JumpDefect [(1, 2), (11, 11)]
    [(1, 2, 11)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2006/norma-tecnica-del-seguro-de-riesgos-de-trabajo#art:1: outer and inner list
theorem par_jump_d9b1738b3e08 : JumpDefect [(1, 3), (12, 13)]
    [(2, 3, 12)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2006/norma-tecnica-del-seguro-de-riesgos-de-trabajo#art:1: outer and inner list (+ 2 more, also read
--   wrongly)
theorem par_jump_fd21c4b3b61c : JumpDefect [(1, 2), (14, 14)]
    [(1, 2, 14)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2006/norma-tecnica-del-seguro-de-riesgos-de-trabajo#art:1: outer and inner list
theorem par_jump_25981125d0c2 : JumpDefect [(1, 4), (15, 19)]
    [(3, 4, 15)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2007/26#art:1: number in the line
theorem par_jump_a4ba989bb528 : JumpDefect [(1, 3), (5, 7), (9, 10)]
    [(2, 3, 5), (5, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2007/26#art:1: number in the line
theorem par_jump_135f947de022 : JumpDefect [(4, 4), (8, 8)]
    [(0, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2007/norma-tecnica-del-seguro-de-riesgos-del-trabajo#art:1: number in the line
theorem par_jump_032411250725 : JumpDefect [(1, 6), (11, 11)]
    [(5, 6, 11)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2009/4724#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_8a49e9358331 : JumpDefect [(1, 1), (3, 3), (5, 5), (7, 7), (9, 9), (11, 11), (13, 13)]
    [(0, 1, 3), (1, 3, 5), (2, 5, 7), (3, 7, 9), (4, 9, 11), (5, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2009/4902#art:1: number in the line
theorem par_jump_2fa18e1ce8e5 : JumpDefect [(1, 1), (3, 3), (5, 5), (7, 7), (9, 9), (11, 11), (13, 13), (15, 15), (17, 17), (19, 19), (21, 21), (23, 23), (25, 25), (27, 27), (29, 29), (31, 31), (33, 33), (35, 35), (37, 37), (39, 39), (41, 41), (43, 43), (45, 45), (47, 47), (49, 49), (51, 51), (53, 53), (55, 55), (57, 57), (59, 59), (61, 61), (63, 63), (65, 65), (67, 67)]
    [(0, 1, 3), (1, 3, 5), (2, 5, 7), (3, 7, 9), (4, 9, 11), (5, 11, 13), (6, 13, 15), (7, 15, 17), (8, 17, 19), (9, 19, 21), (10, 21, 23), (11, 23, 25), (12, 25, 27), (13, 27, 29), (14, 29, 31), (15, 31, 33), (16, 33, 35), (17, 35, 37), (18, 37, 39), (19, 39, 41), (20, 41, 43), (21, 43, 45), (22, 45, 47), (23, 47, 49), (24, 49, 51), (25, 51, 53), (26, 53, 55), (27, 55, 57), (28, 57, 59), (29, 59, 61), (30, 61, 63), (31, 63, 65), (32, 65, 67)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2009/4902#art:1: number in the line
theorem par_jump_c02b3ab02bf5 : JumpDefect [(1, 1), (3, 3), (5, 5), (7, 7), (9, 9), (11, 11), (13, 13), (15, 15), (17, 17), (19, 19), (21, 21), (23, 23), (25, 25), (27, 27), (29, 29), (31, 31), (33, 33), (35, 35), (37, 37), (39, 39), (41, 41), (43, 43), (45, 45), (47, 47), (49, 49), (51, 51), (53, 53), (55, 55), (57, 57), (59, 59), (61, 61)]
    [(0, 1, 3), (1, 3, 5), (2, 5, 7), (3, 7, 9), (4, 9, 11), (5, 11, 13), (6, 13, 15), (7, 15, 17), (8, 17, 19), (9, 19, 21), (10, 21, 23), (11, 23, 25), (12, 25, 27), (13, 27, 29), (14, 29, 31), (15, 31, 33), (16, 33, 35), (17, 35, 37), (18, 37, 39), (19, 39, 41), (20, 41, 43), (21, 43, 45), (22, 45, 47), (23, 47, 49), (24, 49, 51), (25, 51, 53), (26, 53, 55), (27, 55, 57), (28, 57, 59), (29, 59, 61)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2009/4903#art:1: number in the line
theorem par_jump_6d76ac837b41 : JumpDefect [(1, 1), (3, 3), (5, 5), (7, 7), (9, 9), (11, 11), (13, 13), (15, 15), (17, 17), (19, 19), (21, 21), (23, 23), (25, 25), (27, 27)]
    [(0, 1, 3), (1, 3, 5), (2, 5, 7), (3, 7, 9), (4, 9, 11), (5, 11, 13), (6, 13, 15), (7, 15, 17), (8, 17, 19), (9, 19, 21), (10, 21, 23), (11, 23, 25), (12, 25, 27)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2009/guia-tecnica-para-la-presentacion-y-evaluacion-de-los-estudi#art:1: number in the line
theorem par_jump_5dcb12d37e87 : JumpDefect [(1, 1), (9, 19)]
    [(0, 1, 9)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2009/norma-tecnica-del-seguro-de-riesgos-del-trabajo#art:1: outer and inner list
theorem par_jump_d939b2c53b20 : JumpDefect [(1, 5), (15, 19)]
    [(4, 5, 15)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2010/5-2010-12-03#art:9: number in the line (+ 1 more, also read wrongly)
theorem par_jump_8fc5ac4639ee : JumpDefect [(1, 27), (29, 37)]
    [(26, 27, 29)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2010/politica-de-validacion-de-metodos-codigo-eca-mc-po01#art:1: not an item number (+ 2 more, also read
--   wrongly)
theorem par_jump_3fc68423af40 : JumpDefect [(1, 2), (4, 12)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2010/politica-de-validacion-de-metodos-codigo-eca-mc-po01#art:1: outer and inner list (+ 19 more, also
--   read wrongly)
theorem par_jump_061aba38e597 : JumpDefect [(1, 2), (4, 11)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2010/reforma-formularios-bn-servicios-bancarios-para-persona-fisi#art:1: number in the line (+ 1 more,
--   also read wrongly)
theorem par_jump_8671c87da2c2 : JumpDefect [(1, 2), (4, 27), (29, 43), (45, 66)]
    [(1, 2, 4), (25, 27, 29), (40, 43, 45)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2011/15-2011-12-19#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_15ae2a157b2d : JumpDefect [(1, 2), (6, 8)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2011/15-2011-12-19#art:1: outer and inner list
theorem par_jump_e4796608684b : JumpDefect [(1, 2), (9, 10)]
    [(1, 2, 9)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2011/15-2011-12-19#art:1: outer and inner list
theorem par_jump_152458b305b6 : JumpDefect [(1, 5), (13, 14)]
    [(4, 5, 13)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2011/15-2011-12-19#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_4a6cc3925002 : JumpDefect [(1, 2), (15, 15)]
    [(1, 2, 15)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2011/15-2011-12-19#art:1: outer and inner list
theorem par_jump_404a5db39d61 : JumpDefect [(1, 2), (16, 21)]
    [(1, 2, 16)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2011/1868#art:1: number in the line (+ 6 more, also read wrongly)
theorem par_jump_f5bc44fa6521 : JumpDefect [(1, 7), (9, 15)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2011/5#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_1ee6b2b34e26 : JumpDefect [(3, 5), (7, 7)]
    [(2, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2011/7#art:1: number in the line
theorem par_jump_39b64d611e21 : JumpDefect [(7, 7), (10, 10), (12, 13), (16, 16)]
    [(0, 7, 10), (1, 10, 12), (3, 13, 16)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2011/condiciones-generales-particulares-y-requerimientos-tecnicos#art:1: number in the line
theorem par_jump_5dc9cae3f606 : JumpDefect [(1, 9), (11, 12), (14, 21)]
    [(8, 9, 11), (10, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2011/condiciones-generales-particulares-y-requerimientos-tecnicos#art:2: number in the line
theorem par_jump_6809cbce85ba : JumpDefect [(1, 8), (10, 22)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2011/politica-eca-mc-p20-politica-de-trazabilidad-v04#art:1: not an item number (+ 2 more, also read
--   wrongly)
theorem par_jump_96807dd4527f : JumpDefect [(1, 5), (7, 8), (11, 12), (16, 16)]
    [(4, 5, 7), (6, 8, 11), (8, 12, 16)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2011/politica-eca-mc-p20-politica-de-trazabilidad-v04#art:1: outer and inner list, number in the line (+
--   2 more, also read wrongly)
theorem par_jump_3be2326c506a : JumpDefect [(1, 2), (6, 9), (11, 12)]
    [(1, 2, 6), (5, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2012/procedimiento-eca-mc-p16-procedimiento-de-investigacion-vers#art:1: not an item number (+ 1 more,
--   also read wrongly)
theorem par_jump_fadd6e652dbf : JumpDefect [(1, 14), (16, 17)]
    [(13, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2012/procedimiento-eca-mc-p16-procedimiento-de-investigacion-vers#art:1: outer and inner list (+ 2 more,
--   also read wrongly)
theorem par_jump_ecd687667697 : JumpDefect [(1, 9), (12, 13)]
    [(8, 9, 12)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2012/procedimiento-eca-mc-p16-procedimiento-de-investigacion-vers#art:1: outer and inner list (+ 1 more,
--   also read wrongly)
theorem par_jump_0d63f730c658 : JumpDefect [(1, 4), (14, 16)]
    [(3, 4, 14)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2012/reforma-procedimiento-eca-mc-p17-politica-y-criterios-para-l#art:1: not an item number (+ 9 more,
--   also read wrongly)
theorem par_jump_b99ac1ddfc60 : JumpDefect [(1, 10), (12, 15)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2012/reforma-procedimiento-eca-mc-p21-reclutamiento-seleccion-inc#art:1: outer and inner list (+ 9 more,
--   also read wrongly)
theorem par_jump_1b80917f5314 : JumpDefect [(1, 2), (7, 7)]
    [(1, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2013/14#art:1: outer and inner list
theorem par_jump_20f49c784258 : JumpDefect [(1, 2), (8, 11)]
    [(1, 2, 8)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2014/18#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_187ddee309b1 : JumpDefect [(1, 2), (8, 10)]
    [(1, 2, 8)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2014/318#art:1: number in the line
theorem par_jump_39fd61befd49 : JumpDefect [(1, 19), (21, 21)]
    [(18, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2014/72#art:1: number in the line
theorem par_jump_f51a5d9f86f5 : JumpDefect [(1, 10), (12, 13), (15, 16), (18, 20)]
    [(9, 10, 12), (11, 13, 15), (13, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2014/reforma-procedimiento-eca-mc-p11-procedimiento-de-evaluacion#art:1: not an item number (+ 3 more,
--   also read wrongly)
theorem par_jump_ead5122c09e6 : JumpDefect [(1, 5), (7, 12)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2015/aprueba-programa-macroeconomico-del-banco-central-de-costa-r#art:1: number in the line (+ 1 more,
--   also read wrongly)
theorem par_jump_b28a009e4fbe : JumpDefect [(2, 2), (4, 7)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2015/aprueba-programa-macroeconomico-del-banco-central-de-costa-r#art:2: number in the line
theorem par_jump_e3547e48121c : JumpDefect [(8, 25), (29, 38)]
    [(17, 25, 29)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2015/eca-mc-c05-criterios-para-la-evaluacion-de-la-norma-inte-iso#art:1: number in the line (+ 3 more,
--   also read wrongly)
theorem par_jump_8c2a8a6aea15 : JumpDefect [(1, 4), (7, 8)]
    [(3, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2015/reforma-procedimiento-eca-mc-p21-gestion-de-cee-version-11#art:1: outer and inner list, number in
--   the line (+ 1 more, also read wrongly)
theorem par_jump_7a8bc87ae400 : JumpDefect [(1, 2), (5, 11), (13, 13)]
    [(1, 2, 5), (8, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2015/reforma-procedimiento-eca-mc-p21-procedimiento-de-gestion-de#art:1: number in the line (+ 1 more,
--   also read wrongly)
theorem par_jump_52c663a2be8c : JumpDefect [(1, 2), (5, 12)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2015/reforma-procedimiento-eca-mc-p23-conformacion-y-sesion-de-lo#art:1: outer and inner list, number in
--   the line
theorem par_jump_7c61e91a4b76 : JumpDefect [(1, 2), (6, 8), (10, 10)]
    [(1, 2, 6), (4, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2016/12b#art:1: outer and inner list (+ 3 more, also read wrongly)
theorem par_jump_7c961efe0cf5 : JumpDefect [(1, 4), (9, 11)]
    [(3, 4, 9)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2017/8403#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_ff6329516223 : JumpDefect [(1, 1), (8, 10)]
    [(0, 1, 8)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2017/politica-institucional-para-los-procesos-de-contratacion-adm#art:1: number in the line (+ 4 more,
--   also read wrongly)
theorem par_jump_147e29662a3b : JumpDefect [(1, 3), (5, 12)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2017/reforma-procedimiento-eca-mc-005-criterios-para-la-evaluacio-2017-02-10#art:1: number in the line (+
--   2 more, also read wrongly)
theorem par_jump_6669d7a08767 : JumpDefect [(1, 1), (3, 11)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2018/6a#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_b6a096415b39 : JumpDefect [(1, 7), (10, 11)]
    [(6, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2020/157724#art:1: outer and inner list
theorem par_jump_83fbf542c3b8 : JumpDefect [(1, 2), (12, 12)]
    [(1, 2, 12)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2020/157724#art:1: outer and inner list
theorem par_jump_8574c692ec0e : JumpDefect [(1, 2), (13, 13)]
    [(1, 2, 13)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2020/1577i#art:1: outer and inner list
theorem par_jump_7443cfd12a5a : JumpDefect [(1, 3), (26, 29)]
    [(2, 3, 26)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2020/160#art:1: number in the line (+ 4 more, also read wrongly)
theorem par_jump_fc32ae064f1e : JumpDefect [(1, 2), (5, 6)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2020/5b#art:1: not an item number, number in the line
theorem par_jump_19f9caaab053 : JumpDefect [(1, 1), (3, 4), (6, 10)]
    [(0, 1, 3), (2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2020/5b#art:1: number in the line (+ 4 more, also read wrongly)
theorem par_jump_96ea0e1bdfcb : JumpDefect [(1, 4), (6, 10)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2020/8-2020-12-01#art:1: outer and inner list
theorem par_jump_edcb8fd795d6 : JumpDefect [(1, 3), (8, 11)]
    [(2, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2021/11b#art:1: outer and inner list
theorem par_jump_14afb9eab138 : JumpDefect [(1, 7), (10, 10)]
    [(6, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2021/12-f96051#art:1: outer and inner list
theorem par_jump_11b89947d2bf : JumpDefect [(1, 10), (15, 16)]
    [(9, 10, 15)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2021/21#art:1: outer and inner list (+ 4 more, also read wrongly)
theorem par_jump_7eb4084fc0dc : JumpDefect [(1, 3), (8, 9)]
    [(2, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2021/9b#art:1: outer and inner list (+ 4 more, also read wrongly)
theorem par_jump_1eab19c69b1d : JumpDefect [(1, 1), (7, 7)]
    [(0, 1, 7)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2021/manual-para-la-elaboracion-de-planes-reguladores-costeros-en#art:1: outer and inner list (+ 3 more,
--   also read wrongly)
theorem par_jump_3a54476868b1 : JumpDefect [(1, 3), (10, 10)]
    [(2, 3, 10)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2021/manual-para-la-elaboracion-de-planes-reguladores-costeros-en#art:1: outer and inner list (+ 1 more,
--   also read wrongly)
theorem par_jump_421919a2a617 : JumpDefect [(1, 3), (12, 14)]
    [(2, 3, 12)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2021/requisitos-para-formar-parte-de-las-empresas-interesadas-en#art:1: number in the line (+ 7 more,
--   also read wrongly)
theorem par_jump_e522cc358a10 : JumpDefect [(1, 1), (3, 8)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2022/261#art:1: another series
theorem par_jump_d751395e86f7 : JumpDefect [(1, 6), (158, 158)]
    [(5, 6, 158)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2022/262#art:1: another series
theorem par_jump_c99e612c721d : JumpDefect [(1, 9), (182, 182)]
    [(8, 9, 182)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2022/263#art:1: number in the line (+ 8 more, also read wrongly)
theorem par_jump_5cd6718361c8 : JumpDefect [(1, 7), (9, 9)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2022/264#art:1: another series
theorem par_jump_466e55a6dcef : JumpDefect [(1, 8), (257, 257)]
    [(7, 8, 257)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2022/2a#art:1: number in the line
theorem par_jump_1b6e115350e6 : JumpDefect [(1, 4), (7, 9)]
    [(3, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2022/instructivo-para-facilitar-el-acceso-a-tramites-de-telecomun#art:1: outer and inner list (+ 1 more,
--   also read wrongly)
theorem par_jump_346bdc447cfb : JumpDefect [(1, 3), (9, 9)]
    [(2, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2022/instructivo-para-facilitar-el-acceso-a-tramites-de-telecomun#art:1: outer and inner list (+ 2 more,
--   also read wrongly)
theorem par_jump_82b5dc25f31b : JumpDefect [(1, 3), (13, 13)]
    [(2, 3, 13)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2022/instructivo-para-facilitar-el-acceso-a-tramites-de-telecomun#art:1: outer and inner list (+ 2 more,
--   also read wrongly)
theorem par_jump_20775886daf9 : JumpDefect [(1, 3), (14, 14)]
    [(2, 3, 14)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2022/instructivo-para-facilitar-el-acceso-a-tramites-de-telecomun#art:1: outer and inner list (+ 3 more,
--   also read wrongly)
theorem par_jump_70ab9fd30802 : JumpDefect [(1, 3), (15, 15)]
    [(2, 3, 15)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2022/instructivo-para-facilitar-el-acceso-a-tramites-de-telecomun#art:1: outer and inner list (+ 1 more,
--   also read wrongly)
theorem par_jump_37a4dcf1b2b7 : JumpDefect [(1, 3), (16, 16)]
    [(2, 3, 16)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2022/instructivo-para-facilitar-el-acceso-a-tramites-de-telecomun#art:1: outer and inner list (+ 1 more,
--   also read wrongly)
theorem par_jump_3ce24aa939e6 : JumpDefect [(1, 3), (18, 18)]
    [(2, 3, 18)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2022/instructivo-para-facilitar-el-acceso-a-tramites-de-telecomun#art:1: outer and inner list (+ 1 more,
--   also read wrongly)
theorem par_jump_5e41f59bc5d8 : JumpDefect [(1, 3), (19, 19)]
    [(2, 3, 19)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2022/instructivo-para-facilitar-el-acceso-a-tramites-de-telecomun#art:1: outer and inner list (+ 17 more,
--   also read wrongly)
theorem par_jump_b63530727367 : JumpDefect [(1, 3), (20, 20)]
    [(2, 3, 20)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2022/instructivo-para-facilitar-el-acceso-a-tramites-de-telecomun#art:1: outer and inner list (+ 2 more,
--   also read wrongly)
theorem par_jump_67480bd9fb4d : JumpDefect [(1, 3), (21, 21)]
    [(2, 3, 21)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2022/instructivo-para-facilitar-el-acceso-a-tramites-de-telecomun#art:1: outer and inner list (+ 1 more,
--   also read wrongly)
theorem par_jump_0c5e56d18fa4 : JumpDefect [(1, 3), (22, 22)]
    [(2, 3, 22)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2022/instructivo-para-facilitar-el-acceso-a-tramites-de-telecomun#art:1: outer and inner list (+ 1 more,
--   also read wrongly)
theorem par_jump_d4976ef30d6a : JumpDefect [(1, 3), (23, 23)]
    [(2, 3, 23)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2022/instructivo-para-facilitar-el-acceso-a-tramites-de-telecomun#art:1: outer and inner list (+ 2 more,
--   also read wrongly)
theorem par_jump_f3a578996f20 : JumpDefect [(1, 3), (24, 24)]
    [(2, 3, 24)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2022/instructivo-para-facilitar-el-acceso-a-tramites-de-telecomun#art:1: outer and inner list (+ 2 more,
--   also read wrongly)
theorem par_jump_6e437732d58c : JumpDefect [(1, 3), (25, 25)]
    [(2, 3, 25)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2022/instructivo-para-facilitar-el-acceso-a-tramites-de-telecomun#art:1: outer and inner list (+ 1 more,
--   also read wrongly)
theorem par_jump_c2469e70a03a : JumpDefect [(1, 3), (26, 26)]
    [(2, 3, 26)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2022/instructivo-para-facilitar-el-acceso-a-tramites-de-telecomun#art:1: outer and inner list (+ 2 more,
--   also read wrongly)
theorem par_jump_2c443d665388 : JumpDefect [(1, 3), (27, 27)]
    [(2, 3, 27)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2022/instructivo-para-facilitar-el-acceso-a-tramites-de-telecomun#art:1: outer and inner list (+ 1 more,
--   also read wrongly)
theorem par_jump_fe412cc37387 : JumpDefect [(1, 3), (28, 28)]
    [(2, 3, 28)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2022/instructivo-para-facilitar-el-acceso-a-tramites-de-telecomun#art:1: outer and inner list (+ 1 more,
--   also read wrongly)
theorem par_jump_68f7907ddd4d : JumpDefect [(1, 3), (29, 29)]
    [(2, 3, 29)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2022/tramite-y-requisitos-para-la-solicitud-de-ingreso-al-regimen#art:1: number in the line
theorem par_jump_fc2e82788eb6 : JumpDefect [(1, 10), (13, 13)]
    [(9, 10, 13)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2023/2b#art:1: number in the line (+ 2 more, also read wrongly)
theorem par_jump_f4f5e727bb83 : JumpDefect [(1, 6), (10, 10)]
    [(5, 6, 10)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2023/89#art:2: not an item number (+ 8 more, also read wrongly)
theorem par_jump_c243b5f55421 : JumpDefect [(1, 2), (4, 9)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2024/8#art:1: outer and inner list
theorem par_jump_8bcba0f54e11 : JumpDefect [(1, 8), (16, 17)]
    [(7, 8, 16)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2024/estandar-cst-version-2024#art:1: number in the line
theorem par_jump_535eba33c6fe : JumpDefect [(2, 2), (5, 7), (13, 13)]
    [(0, 2, 5), (3, 7, 13)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2026/147#art:3: number in the line (+ 1 more, also read wrongly)
theorem par_jump_c0df93688591 : JumpDefect [(2, 5), (7, 7)]
    [(3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- circulares/2005/163#art:1: number in the line
theorem par_jump_8540306b1e3b : JumpDefect [(2, 13), (15, 24)]
    [(11, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- circulares/2006/56#art:1: another series
theorem par_jump_c0b68d849e4e : JumpDefect [(69, 69), (170, 175)]
    [(0, 69, 170)] := jumpDefect _ _ (by decide +kernel)
-- circulares/2008/81#art:1: number in the line
theorem par_jump_310e8376d6a0 : JumpDefect [(4, 4), (7, 7), (12, 19), (22, 23), (25, 26), (29, 29), (32, 32), (34, 34)]
    [(0, 4, 7), (1, 7, 12), (9, 19, 22), (11, 23, 25), (13, 26, 29), (14, 29, 32), (15, 32, 34)] := jumpDefect _ _ (by decide +kernel)
-- circulares/2013/173#art:1: outer and inner list
theorem par_jump_7ff4a12c40ba : JumpDefect [(1, 1), (9, 10)]
    [(0, 1, 9)] := jumpDefect _ _ (by decide +kernel)
-- circulares/2017/180#art:1: number in the line (+ 8 more, also read wrongly)
theorem par_jump_fb952fcc7f95 : JumpDefect [(1, 4), (6, 9)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- circulares/2018/113#art:1: outer and inner list (+ 2 more, also read wrongly)
theorem par_jump_50cab737c44b : JumpDefect [(1, 3), (5, 13)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- circulares/2019/173#art:1: number in the line
theorem par_jump_e95c9c9ff4c6 : JumpDefect [(5, 5), (8, 8), (13, 13), (66, 66)]
    [(0, 5, 8), (1, 8, 13), (2, 13, 66)] := jumpDefect _ _ (by decide +kernel)
-- circulares/2020/166d#art:1: number in the line
theorem par_jump_4d6b6ec896bb : JumpDefect [(1, 2), (5, 5), (8, 8)]
    [(1, 2, 5), (2, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- circulares/2020/228#art:1: outer and inner list (+ 2 more, also read wrongly)
theorem par_jump_565b15bd4d3e : JumpDefect [(1, 6), (8, 14)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- circulares/2020/228#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_103137011dbb : JumpDefect [(1, 8), (15, 17)]
    [(7, 8, 15)] := jumpDefect _ _ (by decide +kernel)
-- circulares/2020/228#art:1: outer and inner list
theorem par_jump_621dccc4a745 : JumpDefect [(1, 2), (18, 23)]
    [(1, 2, 18)] := jumpDefect _ _ (by decide +kernel)
-- circulares/2020/228#art:1: outer and inner list
theorem par_jump_0ab07b8cd3c3 : JumpDefect [(1, 12), (24, 25)]
    [(11, 12, 24)] := jumpDefect _ _ (by decide +kernel)
-- circulares/2020/228#art:1: outer and inner list, number in the line
theorem par_jump_f3cf9cc0eed8 : JumpDefect [(1, 11), (29, 29), (31, 33)]
    [(10, 11, 29), (11, 29, 31)] := jumpDefect _ _ (by decide +kernel)
-- circulares/2020/228#art:1: outer and inner list
theorem par_jump_d20e84053bfd : JumpDefect [(1, 9), (36, 36)]
    [(8, 9, 36)] := jumpDefect _ _ (by decide +kernel)
-- circulares/2020/228#art:1: outer and inner list
theorem par_jump_d2dbce44740f : JumpDefect [(1, 4), (37, 42)]
    [(3, 4, 37)] := jumpDefect _ _ (by decide +kernel)
-- circulares/2020/844#art:1: outer and inner list
theorem par_jump_a0987096e29d : JumpDefect [(1, 1), (6, 8)]
    [(0, 1, 6)] := jumpDefect _ _ (by decide +kernel)
-- circulares/2022/12-2022-06-07#art:1: outer and inner list
theorem par_jump_94a05e7b90a0 : JumpDefect [(1, 3), (9, 16)]
    [(2, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- circulares/2022/76#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_87253043c4fe : JumpDefect [(1, 2), (5, 10)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- circulares/2023/117#art:1: number in the line
theorem par_jump_32827c3e0779 : JumpDefect [(1, 5), (7, 31)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- circulares/2024/153#art:1: number in the line
theorem par_jump_1f6dc1b79982 : JumpDefect [(2, 3), (5, 5), (7, 11)]
    [(1, 3, 5), (2, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- circulares/2025/69#art:1: number in the line
theorem par_jump_5a7e29ac22e7 : JumpDefect [(1, 2), (4, 14)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- circulares/2026/36-2026-05-05#art:1: number in the line
theorem par_jump_e69c90c148a8 : JumpDefect [(1, 4), (6, 10), (13, 13)]
    [(3, 4, 6), (8, 10, 13)] := jumpDefect _ _ (by decide +kernel)
-- codigos/codigo-de-trabajo#art:224: number in the line
theorem par_jump_3d1c1b3348d2 : JumpDefect [(302, 302), (304, 306)]
    [(0, 302, 304)] := jumpDefect _ _ (by decide +kernel)
-- codigos/codigo-procesal-de-familia#art:31: number in the line (+ 13 more, also read wrongly)
theorem par_jump_09de3157917a : JumpDefect [(1, 8), (10, 15)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/1906/12-1906-12-24#art:40: number in the line
theorem par_jump_c795eb33205d : JumpDefect [(12, 12), (14, 18), (20, 21)]
    [(0, 12, 14), (5, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/1970/39#art:2: number in the line (+ 1 more, also read wrongly)
theorem par_jump_361dfeb035da : JumpDefect [(1, 1), (3, 14)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/1975/4637#art:72: number in the line
theorem par_jump_dbca9a424098 : JumpDefect [(2, 2), (4, 4), (6, 9)]
    [(0, 2, 4), (1, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/1975/4637#art:75: number in the line (+ 2 more, also read wrongly)
theorem par_jump_facfdeaec741 : JumpDefect [(1, 10), (12, 12)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/1983/14584#art:65: outer and inner list
theorem par_jump_e2a5ec84c5ce : JumpDefect [(1, 4), (13, 31)]
    [(3, 4, 13)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/1983/14979#art:2: number in the line
theorem par_jump_6614aacd2956 : JumpDefect [(1, 1), (5, 5), (9, 9), (13, 13), (17, 17)]
    [(0, 1, 5), (1, 5, 9), (2, 9, 13), (3, 13, 17)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/1986/16815#art:1: not an item number
theorem par_jump_41e82290f43f : JumpDefect [(15, 19), (26, 26), (34, 39), (42, 48), (55, 65)]
    [(4, 19, 26), (5, 26, 34), (11, 39, 42), (18, 48, 55)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/1986/16853#art:1: not an item number
theorem par_jump_97e833ecf116 : JumpDefect [(6, 16), (22, 25), (27, 29)]
    [(10, 16, 22), (14, 25, 27)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/1988/18157#art:1: another series (+ 2 more, also read wrongly)
theorem par_jump_8f6b4b9878bc : JumpDefect [(3, 3), (18, 18)]
    [(0, 3, 18)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/1989/19032#art:2: number in the line
theorem par_jump_c66853c8f61b : JumpDefect [(1, 46), (48, 55)]
    [(45, 46, 48)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/1990/19610#art:3: number in the line
theorem par_jump_22f05d915d33 : JumpDefect [(1, 2), (5, 8), (11, 12), (14, 15), (17, 17)]
    [(1, 2, 5), (5, 8, 11), (7, 12, 14), (9, 15, 17)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/1991/20855#art:2: number in the line
theorem par_jump_630f5f983c80 : JumpDefect [(1, 2), (4, 13), (15, 29)]
    [(1, 2, 4), (11, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/1994/23709#art:1: number in the line (+ 2 more, also read wrongly)
theorem par_jump_e980f2daccb8 : JumpDefect [(1, 1), (3, 3), (5, 6)]
    [(0, 1, 3), (1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/1994/23788#art:3: number in the line (+ 1 more, also read wrongly)
theorem par_jump_aaa129544925 : JumpDefect [(1, 10), (12, 20)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/1995/24570#art:3: number in the line
theorem par_jump_d26f282e45d5 : JumpDefect [(1, 3), (6, 12)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/1995/24735#art:2: number in the line
theorem par_jump_5d58dea65cfa : JumpDefect [(1, 10), (12, 82)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/1995/24735#art:2: outer and inner list
theorem par_jump_47e4b0689eb6 : JumpDefect [(1, 5), (83, 126)]
    [(4, 5, 83)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/1996/25129#art:2: number in the line
theorem par_jump_f7fc04ec50e7 : JumpDefect [(2, 2), (8, 9)]
    [(0, 2, 8)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/1996/25271#art:109: number in the line
theorem par_jump_d26a7a475480 : JumpDefect [(1, 36), (38, 38)]
    [(35, 36, 38)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/1996/25663#art:3: number in the line (+ 1 more, also read wrongly)
theorem par_jump_69a4a5b26e23 : JumpDefect [(1, 3), (5, 5), (7, 7)]
    [(2, 3, 5), (3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/1997/25785#art:24: number in the line
theorem par_jump_c471f078c099 : JumpDefect [(1, 9), (11, 12), (14, 14)]
    [(8, 9, 11), (10, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/1997/25785#art:40: number in the line (+ 7 more, also read wrongly)
theorem par_jump_396bdb757994 : JumpDefect [(1, 9), (11, 15)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/1997/25986#art:1: number in the line
theorem par_jump_67562c6203f8 : JumpDefect [(4, 4), (12, 12)]
    [(0, 4, 12)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/1997/26095#art:107: number in the line
theorem par_jump_ca8f138b14a4 : JumpDefect [(1, 6), (8, 16)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2023/44244#art:3: outer and inner list
theorem par_jump_fe7b64fd4437 : JumpDefect [(1, 7), (14, 18)]
    [(6, 7, 14)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2000/28642#art:1: number in the line (+ 15 more, also read wrongly)
theorem par_jump_83cdcdd5c39a : JumpDefect [(1, 9), (11, 19)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2000/29210#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_78d1a160a36e : JumpDefect [(1, 1), (3, 12)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2001/29659#art:1: number in the line
theorem par_jump_29cc2fe95fef : JumpDefect [(4, 5), (11, 11)]
    [(1, 5, 11)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2001/29782#art:75: number in the line (+ 7 more, also read wrongly)
theorem par_jump_002b8cb4749d : JumpDefect [(1, 2), (4, 8)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2001/30031#art:2: number in the line (+ 7 more, also read wrongly)
theorem par_jump_6f4f615b8abe : JumpDefect [(1, 3), (5, 10)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2002/30941#art:108: outer and inner list
theorem par_jump_a326a8e368f3 : JumpDefect [(1, 5), (14, 33)]
    [(4, 5, 14)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2004/31841#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_d27d110d124b : JumpDefect [(1, 1), (4, 11)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2004/31928#art:1: number in the line
theorem par_jump_4c1085270f42 : JumpDefect [(4, 4), (6, 6), (8, 8)]
    [(0, 4, 6), (1, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2004/32060#art:1: number in the line
theorem par_jump_b1a98c52d6b3 : JumpDefect [(1, 11), (13, 13), (16, 16), (18, 18)]
    [(10, 11, 13), (11, 13, 16), (12, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2004/32204#art:41: number in the line
theorem par_jump_7d004ff07a5f : JumpDefect [(1, 11), (15, 15)]
    [(10, 11, 15)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2005/32586#art:2: number in the line
theorem par_jump_4df7fbc7647f : JumpDefect [(1, 1), (4, 5), (13, 15)]
    [(0, 1, 4), (2, 5, 13)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2005/32921#art:1: number in the line (+ 4 more, also read wrongly)
theorem par_jump_4a0e300b5695 : JumpDefect [(1, 9), (11, 16)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2005/32921#art:1: outer and inner list
theorem par_jump_11376531021a : JumpDefect [(1, 4), (11, 16)]
    [(3, 4, 11)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2006/33116#art:1: number in the line
theorem par_jump_3af13300a3a8 : JumpDefect [(1, 2), (4, 4), (6, 6), (8, 9)]
    [(1, 2, 4), (2, 4, 6), (3, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2006/33116#art:1: number in the line
theorem par_jump_42509da4a24a : JumpDefect [(3, 3), (5, 5), (7, 7), (10, 10)]
    [(0, 3, 5), (1, 5, 7), (2, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2006/33203#art:11: number in the line (+ 2 more, also read wrongly)
theorem par_jump_a0cf3a8f9d6a : JumpDefect [(1, 3), (5, 11)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2006/33270#art:2: number in the line
theorem par_jump_d23fe7ed7705 : JumpDefect [(4, 7), (9, 12), (14, 15)]
    [(3, 7, 9), (7, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2006/33270#art:14: number in the line (+ 2 more, also read wrongly)
theorem par_jump_ed268fb2202e : JumpDefect [(1, 28), (30, 37)]
    [(27, 28, 30)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2006/33270#art:17: number in the line
theorem par_jump_1a793672e51c : JumpDefect [(1, 24), (27, 34), (36, 40), (42, 66)]
    [(23, 24, 27), (31, 34, 36), (36, 40, 42)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2006/33270#art:18: number in the line (+ 3 more, also read wrongly)
theorem par_jump_cf8696747f70 : JumpDefect [(1, 7), (9, 10)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2009/35152#art:1: number in the line
theorem par_jump_664a36307679 : JumpDefect [(4, 12), (14, 15)]
    [(8, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2010/36134#art:1: number in the line
theorem par_jump_d56beca4f15f : JumpDefect [(9, 9), (12, 12)]
    [(0, 9, 12)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2010/36366#art:87: number in the line
theorem par_jump_8df186b64f34 : JumpDefect [(1, 11), (13, 17), (19, 19)]
    [(10, 11, 13), (15, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2010/36366#art:87: number in the line
theorem par_jump_181bf7849844 : JumpDefect [(12, 12), (18, 18)]
    [(0, 12, 18)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2010/36366#art:95: number in the line
theorem par_jump_b6e6200f5c0a : JumpDefect [(8, 11), (13, 13)]
    [(3, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2010/36366#art:96: number in the line
theorem par_jump_b83fe50b70c9 : JumpDefect [(1, 5), (7, 7), (9, 13)]
    [(4, 5, 7), (5, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2010/36366#art:96: number in the line (+ 2 more, also read wrongly)
theorem par_jump_fd0fbf686c8f : JumpDefect [(6, 6), (8, 8)]
    [(0, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2010/36366#art:98: number in the line
theorem par_jump_28c51e92aba8 : JumpDefect [(1, 2), (5, 5), (9, 9), (11, 11)]
    [(1, 2, 5), (2, 5, 9), (3, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2010/36366#art:98: number in the line
theorem par_jump_83d0a3f9ad71 : JumpDefect [(3, 4), (6, 8), (10, 10)]
    [(1, 4, 6), (4, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2010/36366#art:100: number in the line
theorem par_jump_02a60da27f96 : JumpDefect [(2, 2), (5, 7), (10, 11), (14, 14), (16, 16)]
    [(0, 2, 5), (3, 7, 10), (5, 11, 14), (6, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2010/36366#art:101: number in the line
theorem par_jump_fea1721fa711 : JumpDefect [(2, 3), (8, 8)]
    [(1, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2010/36366#art:217: number in the line
theorem par_jump_70b18be047e7 : JumpDefect [(1, 11), (13, 28)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2010/36366#art:260: number in the line (+ 4 more, also read wrongly)
theorem par_jump_313ed20e99cb : JumpDefect [(1, 11), (13, 14)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2011/36675a#art:3: number in the line
theorem par_jump_2b15dd16a0c1 : JumpDefect [(12, 12), (14, 16), (19, 22)]
    [(0, 12, 14), (3, 16, 19)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2011/36782#art:89: number in the line (+ 3 more, also read wrongly)
theorem par_jump_87a0b3a97000 : JumpDefect [(1, 5), (7, 10)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2011/37006#art:1: number in the line
theorem par_jump_839f26eb1228 : JumpDefect [(1, 8), (11, 12)]
    [(7, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2012/37073#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_6403755d9bd3 : JumpDefect [(1, 15), (17, 17), (20, 20), (22, 22), (24, 24), (28, 30), (34, 200)]
    [(14, 15, 17), (15, 17, 20), (16, 20, 22), (17, 22, 24), (18, 24, 28), (21, 30, 34)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2012/37154#art:5: number in the line (+ 2 more, also read wrongly)
theorem par_jump_253e0315e26f : JumpDefect [(1, 10), (12, 18)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2012/37185#art:1: number in the line
theorem par_jump_b64a8f84a240 : JumpDefect [(1, 3), (5, 6), (8, 9), (11, 11), (13, 13)]
    [(2, 3, 5), (4, 6, 8), (6, 9, 11), (7, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2012/37188#art:20: number in the line (+ 4 more, also read wrongly)
theorem par_jump_8cbc906d1f40 : JumpDefect [(1, 6), (8, 10)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2012/37369#art:181: number in the line
theorem par_jump_3d1fb24ac038 : JumpDefect [(1, 24), (27, 34), (36, 40), (42, 68)]
    [(23, 24, 27), (31, 34, 36), (36, 40, 42)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2012/37463#art:1: number in the line
theorem par_jump_55848d58f1c7 : JumpDefect [(1, 6), (8, 8), (10, 10)]
    [(5, 6, 8), (6, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2012/37477#art:1: number in the line
theorem par_jump_576e9af62b2f : JumpDefect [(1, 24), (26, 37)]
    [(23, 24, 26)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2013/37560a#art:15: number in the line
theorem par_jump_1ecfea05ad65 : JumpDefect [(1, 8), (10, 21)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2013/37909#art:3: outer and inner list
theorem par_jump_47ead46e4a46 : JumpDefect [(1, 3), (9, 14)]
    [(2, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2013/38102#art:10: number in the line (+ 1 more, also read wrongly)
theorem par_jump_f1cfe3810e5a : JumpDefect [(1, 18), (20, 23)]
    [(17, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2014/38401#art:3: outer and inner list
theorem par_jump_12987e39f4c6 : JumpDefect [(1, 3), (9, 10)]
    [(2, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2014/38401#art:3: outer and inner list
theorem par_jump_1e73574aef66 : JumpDefect [(1, 4), (11, 12)]
    [(3, 4, 11)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2014/38415#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_68c759ebfb9b : JumpDefect [(1, 1), (8, 8), (14, 15)]
    [(0, 1, 8), (1, 8, 14)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2014/38415#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_bec0de997836 : JumpDefect [(1, 1), (4, 4), (19, 19), (21, 21)]
    [(0, 1, 4), (1, 4, 19), (2, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2014/38415#art:1: two lists (+ 1 more, also read wrongly)
theorem par_jump_b1bf102e6fd0 : JumpDefect [(1, 17), (19, 24)]
    [(16, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2014/38434#art:1: number in the line
theorem par_jump_069ef2119c1f : JumpDefect [(5, 6), (8, 13)]
    [(1, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2014/38732#art:1: number in the line
theorem par_jump_b23de7b31bee : JumpDefect [(1, 12), (14, 14), (16, 17), (19, 19)]
    [(11, 12, 14), (12, 14, 16), (14, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2014/38756-mgp#art:47: number in the line
theorem par_jump_1dea2a87896a : JumpDefect [(1, 3), (6, 43)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2015/39061#art:3: number in the line
theorem par_jump_b52d22cc295b : JumpDefect [(2, 2), (10, 10), (16, 16), (56, 57), (62, 62)]
    [(0, 2, 10), (1, 10, 16), (2, 16, 56), (4, 57, 62)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2011/9019#art:2: number in the line
theorem par_jump_c9a9fb3809c8 : JumpDefect [(1, 2), (4, 4), (6, 6), (8, 8)]
    [(1, 2, 4), (2, 4, 6), (3, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2015/39173#art:8: number in the line
theorem par_jump_361550ccfd47 : JumpDefect [(1, 26), (29, 29), (31, 38)]
    [(25, 26, 29), (26, 29, 31)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2015/39476#art:10: number in the line
theorem par_jump_c42d3f40b75b : JumpDefect [(19, 19), (23, 24)]
    [(0, 19, 23)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2016/39437#art:1: number in the line
theorem par_jump_23e284eb2c5b : JumpDefect [(3, 3), (6, 6), (9, 9), (12, 12), (15, 15)]
    [(0, 3, 6), (1, 6, 9), (2, 9, 12), (3, 12, 15)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2016/39675#art:1: not an item number
theorem par_jump_ace32eae341a : JumpDefect [(1, 6), (11, 11), (111, 111)]
    [(5, 6, 11), (6, 11, 111)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2016/39785#art:37: number in the line
theorem par_jump_24e97bc4fe0b : JumpDefect [(1, 9), (11, 35)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2016/39885#art:1: number in the line
theorem par_jump_b746fdd811cf : JumpDefect [(2, 9), (12, 12)]
    [(7, 9, 12)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2016/40083#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_851ae2c117cb : JumpDefect [(2, 2), (4, 8)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2016/40090#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_0ccc73719f4c : JumpDefect [(1, 7), (9, 11)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2016/40341#art:1: number in the line
theorem par_jump_157bd5fe476c : JumpDefect [(1, 3), (8, 10)]
    [(2, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2017/40244#art:1: number in the line
theorem par_jump_b4c5086d5f4e : JumpDefect [(1, 3), (5, 16)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2017/40375#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_395c9d61b6e2 : JumpDefect [(2, 4), (6, 7)]
    [(2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2017/40388#art:1: outer and inner list
theorem par_jump_2d1c18a39ad4 : JumpDefect [(1, 3), (11, 13)]
    [(2, 3, 11)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2017/40548#art:4: number in the line
theorem par_jump_70ac639ab41c : JumpDefect [(1, 9), (14, 60)]
    [(8, 9, 14)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2017/40599#art:3: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_6c8af8b4522d : JumpDefect [(1, 9), (24, 32)]
    [(8, 9, 24)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2017/40705#art:1: outer and inner list, number in the line
theorem par_jump_3d11265fbbb6 : JumpDefect [(1, 2), (8, 14), (16, 16)]
    [(1, 2, 8), (8, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2017/40793#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_04e3cf7fe8b7 : JumpDefect [(1, 3), (6, 11)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2017/40797#art:3: number in the line
theorem par_jump_14ff81955dbd : JumpDefect [(1, 9), (11, 11), (13, 13), (15, 20), (22, 26), (30, 32), (34, 38), (40, 40), (42, 44)]
    [(8, 9, 11), (9, 11, 13), (10, 13, 15), (16, 20, 22), (21, 26, 30), (24, 32, 34), (29, 38, 40), (30, 40, 42)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2018/40955#art:1: number in the line
theorem par_jump_2a21f89b917c : JumpDefect [(1, 9), (15, 16)]
    [(8, 9, 15)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2018/41054#art:1: number in the line
theorem par_jump_9aa08f029393 : JumpDefect [(1, 16), (18, 50)]
    [(15, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2018/41088#art:3: number in the line
theorem par_jump_6761e90d4552 : JumpDefect [(1, 16), (18, 19), (21, 21)]
    [(15, 16, 18), (17, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2018/41109-jp#art:15: number in the line (+ 1 more, also read wrongly)
theorem par_jump_bdb60ae540c3 : JumpDefect [(1, 9), (13, 13)]
    [(8, 9, 13)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2018/41112#art:8: number in the line
theorem par_jump_39b82a9482c6 : JumpDefect [(1, 1), (4, 5), (7, 7)]
    [(0, 1, 4), (2, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2018/41150#art:3: number in the line (+ 1 more, also read wrongly)
theorem par_jump_45094956d6eb : JumpDefect [(1, 11), (16, 16)]
    [(10, 11, 16)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2018/41150#art:4: number in the line
theorem par_jump_e13d4ed83398 : JumpDefect [(1, 10), (12, 13), (16, 19), (21, 25)]
    [(9, 10, 12), (11, 13, 16), (15, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2018/41385#art:4: number in the line
theorem par_jump_45382b3ad5f0 : JumpDefect [(1, 7), (26, 27)]
    [(6, 7, 26)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2018/41386#art:4: number in the line
theorem par_jump_b78cb09583a9 : JumpDefect [(1, 11), (13, 35)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2018/41417#art:6: number in the line (+ 13 more, also read wrongly)
theorem par_jump_a8c1d439546c : JumpDefect [(1, 9), (11, 24)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2018/41417#art:17: number in the line (+ 1 more, also read wrongly)
theorem par_jump_e0a0e6bb5060 : JumpDefect [(1, 12), (14, 21)]
    [(11, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2018/41417#art:27: number in the line
theorem par_jump_40c7d224f001 : JumpDefect [(1, 7), (9, 29)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2018/41485#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_fa7d4348fcf9 : JumpDefect [(1, 1), (3, 3), (5, 5)]
    [(0, 1, 3), (1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2018/41485#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_2f78e82d0e2c : JumpDefect [(1, 3), (6, 9)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2019/41779#art:1: number in the line
theorem par_jump_27c95ea6321c : JumpDefect [(1, 25), (27, 45), (47, 55)]
    [(24, 25, 27), (43, 45, 47)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2019/42015#art:4: number in the line
theorem par_jump_9385ce90ac9e : JumpDefect [(1, 10), (14, 19)]
    [(9, 10, 14)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2019/42082#art:1: number in the line
theorem par_jump_0d2d42067d1f : JumpDefect [(2, 5), (7, 9)]
    [(3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2020/42301#art:3: number in the line
theorem par_jump_85368cf58324 : JumpDefect [(1, 20), (22, 31)]
    [(19, 20, 22)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2020/42395#art:1: number in the line (+ 13 more, also read wrongly)
theorem par_jump_c6c7ce82445d : JumpDefect [(1, 18), (20, 22)]
    [(17, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2020/42404#art:1: number in the line
theorem par_jump_2986c139ae43 : JumpDefect [(1, 9), (15, 16), (25, 25), (28, 30)]
    [(8, 9, 15), (10, 16, 25), (11, 25, 28)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2020/42667#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_4958d099fea5 : JumpDefect [(1, 11), (13, 14), (17, 17)]
    [(10, 11, 13), (12, 14, 17)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2020/42745#art:1: number in the line (+ 2 more, also read wrongly)
theorem par_jump_ebc9d871fc12 : JumpDefect [(1, 11), (13, 15)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2021/42932#art:1: outer and inner list
theorem par_jump_b9f2597ed907 : JumpDefect [(1, 3), (10, 15)]
    [(2, 3, 10)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2021/42944#art:1: broken line
theorem par_jump_035fa4f3060a : JumpDefect [(1, 11), (13, 15), (17, 21)]
    [(10, 11, 13), (13, 15, 17)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2021/42944#art:1: broken line
theorem par_jump_650f1fdac191 : JumpDefect [(1, 13), (16, 16), (18, 20), (22, 26)]
    [(12, 13, 16), (13, 16, 18), (16, 20, 22)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2021/42965#art:1: outer and inner list
theorem par_jump_c7fcbd47d625 : JumpDefect [(1, 5), (18, 19)]
    [(4, 5, 18)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2021/42965#art:1: outer and inner list
theorem par_jump_d4a3a80f284a : JumpDefect [(1, 6), (20, 20)]
    [(5, 6, 20)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2021/42993#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_8f9cd0839d10 : JumpDefect [(1, 1), (7, 8)]
    [(0, 1, 7)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2021/43057#art:3: number in the line
theorem par_jump_5eae4b8e92d3 : JumpDefect [(1, 37), (39, 42)]
    [(36, 37, 39)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2021/43057#art:11: number in the line (+ 1 more, also read wrongly)
theorem par_jump_3f88b2851392 : JumpDefect [(1, 26), (28, 31)]
    [(25, 26, 28)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2021/43102#art:1: number in the line
theorem par_jump_4fa0b0fc0d98 : JumpDefect [(1, 9), (22, 23), (35, 35)]
    [(8, 9, 22), (10, 23, 35)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2021/43159#art:1: number in the line (+ 2 more, also read wrongly)
theorem par_jump_3d9d2d7328ad : JumpDefect [(1, 6), (8, 12)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2021/43261#art:4: number in the line
theorem par_jump_08649f01c177 : JumpDefect [(1, 6), (8, 10), (13, 21)]
    [(5, 6, 8), (8, 10, 13)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2021/43270#art:3: number in the line
theorem par_jump_1c4e0a7275f9 : JumpDefect [(1, 9), (14, 14), (22, 22), (27, 27)]
    [(8, 9, 14), (9, 14, 22), (10, 22, 27)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2022/43411#art:58: number in the line
theorem par_jump_12f6a8af3dc1 : JumpDefect [(1, 8), (10, 32)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2022/43440#art:3: number in the line
theorem par_jump_8bdd304919b0 : JumpDefect [(1, 14), (16, 16)]
    [(13, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2022/43515#art:1: number in the line
theorem par_jump_5dd221fa7370 : JumpDefect [(1, 1), (4, 4), (6, 7)]
    [(0, 1, 4), (1, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2022/43523#art:3: number in the line
theorem par_jump_6c2d9998ea4e : JumpDefect [(1, 27), (29, 30)]
    [(26, 27, 29)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2022/43616#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_34564e4ee754 : JumpDefect [(1, 2), (8, 13)]
    [(1, 2, 8)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2022/43790#art:5: number in the line (+ 2 more, also read wrongly)
theorem par_jump_830799ae4c3f : JumpDefect [(1, 3), (5, 18)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2022/43790#art:5: number in the line
theorem par_jump_4e119303c85b : JumpDefect [(1, 4), (6, 17)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2022/43794#art:2: number in the line
theorem par_jump_baac66d78054 : JumpDefect [(1, 35), (37, 61)]
    [(34, 35, 37)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2022/43838#art:1: number in the line
theorem par_jump_4b440ff93e99 : JumpDefect [(1, 3), (6, 19)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2022/43839#art:1: number in the line
theorem par_jump_02987f96d335 : JumpDefect [(1, 9), (11, 11), (16, 16), (19, 19), (24, 24)]
    [(8, 9, 11), (9, 11, 16), (10, 16, 19), (11, 19, 24)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2022/43839#art:1: number in the line
theorem par_jump_13db93ca4ac5 : JumpDefect [(1, 10), (12, 13), (16, 18), (21, 21), (23, 25), (29, 29), (31, 32)]
    [(9, 10, 12), (11, 13, 16), (14, 18, 21), (15, 21, 23), (18, 25, 29), (19, 29, 31)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2022/43839#art:1: number in the line
theorem par_jump_73da0bcd556b : JumpDefect [(1, 100), (102, 108), (110, 129)]
    [(99, 100, 102), (106, 108, 110)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2022/43843#art:1: number in the line, another series
theorem par_jump_bff8deb080b1 : JumpDefect [(1, 3), (8, 9), (23, 24), (125, 125)]
    [(2, 3, 8), (4, 9, 23), (6, 24, 125)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2022/43898#art:11: number in the line
theorem par_jump_6486b492c9ed : JumpDefect [(2, 6), (8, 9)]
    [(4, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2022/43898#art:25: number in the line (+ 1 more, also read wrongly)
theorem par_jump_698477a5ab0b : JumpDefect [(2, 4), (6, 9)]
    [(2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2022/43898#art:29: number in the line
theorem par_jump_0dd305b0cfc4 : JumpDefect [(1, 8), (14, 17)]
    [(7, 8, 14)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2023/43984#art:3: number in the line
theorem par_jump_7cd45253e62f : JumpDefect [(1, 7), (9, 32)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2023/43887#art:1: number in the line
theorem par_jump_0546f428cb3f : JumpDefect [(1, 1), (4, 12)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2023/43994#art:1: number in the line (+ 3 more, also read wrongly)
theorem par_jump_a1f7be003afd : JumpDefect [(1, 9), (11, 13)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2023/44029#art:4: number in the line
theorem par_jump_57e2ced87dea : JumpDefect [(1, 36), (38, 43)]
    [(35, 36, 38)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2023/44029#art:6: items between
theorem par_jump_fe4dbba417f4 : JumpDefect [(14, 14), (39, 42)]
    [(0, 14, 39)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2023/44084#art:2: number in the line
theorem par_jump_9f6ba67c284b : JumpDefect [(1, 5), (7, 19)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2023/44188#art:13: number in the line
theorem par_jump_b3e64119da69 : JumpDefect [(1, 7), (9, 11), (13, 16), (18, 18), (20, 23), (25, 45)]
    [(6, 7, 9), (9, 11, 13), (13, 16, 18), (14, 18, 20), (18, 23, 25)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2023/44246#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_d8ac9293d588 : JumpDefect [(1, 10), (15, 17)]
    [(9, 10, 15)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2023/44284#art:19: number in the line
theorem par_jump_3cdd22eeba84 : JumpDefect [(1, 9), (11, 11), (13, 13), (15, 17), (19, 21)]
    [(8, 9, 11), (9, 11, 13), (10, 13, 15), (13, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2023/44284#art:20: number in the line
theorem par_jump_2d0af6deecbb : JumpDefect [(1, 9), (11, 13), (15, 15), (19, 19), (21, 22)]
    [(8, 9, 11), (11, 13, 15), (12, 15, 19), (13, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2023/44318#art:1: number in the line
theorem par_jump_ede870457d36 : JumpDefect [(1, 2), (4, 20)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2023/44379#art:3: outer and inner list
theorem par_jump_aec7d92c48c0 : JumpDefect [(1, 2), (5, 11)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2023/44385#art:5: number in the line
theorem par_jump_41dfd45f69d9 : JumpDefect [(1, 6), (8, 9), (11, 16)]
    [(5, 6, 8), (7, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2023/44615#art:1: number in the line
theorem par_jump_87a4ec8bfc03 : JumpDefect [(1, 48), (51, 62)]
    [(47, 48, 51)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2023/44615#art:1: number in the line (+ 13 more, also read wrongly)
theorem par_jump_f84add9574d6 : JumpDefect [(1, 2), (4, 15)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2024/44393#art:1: number in the line
theorem par_jump_d4286a31d497 : JumpDefect [(6, 6), (15, 15)]
    [(0, 6, 15)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2024/44393#art:2: number in the line
theorem par_jump_261d81dda7be : JumpDefect [(1, 9), (11, 22), (24, 26)]
    [(8, 9, 11), (20, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2024/44481#art:8: number in the line
theorem par_jump_d130065896ca : JumpDefect [(1, 8), (10, 50)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2024/44481#art:8: number in the line
theorem par_jump_aa657a4c3a34 : JumpDefect [(1, 9), (11, 30), (32, 39)]
    [(8, 9, 11), (28, 30, 32)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2024/44481#art:8: number in the line
theorem par_jump_687c0c01643f : JumpDefect [(1, 10), (12, 29)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2024/44487#art:1: number in the line
theorem par_jump_d0630f599b16 : JumpDefect [(1, 3), (5, 11), (13, 14)]
    [(2, 3, 5), (9, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2024/44497#art:1: not an item number, number in the line
theorem par_jump_57b41ad2e9f2 : JumpDefect [(4, 4), (6, 6), (8, 8), (10, 11)]
    [(0, 4, 6), (1, 6, 8), (2, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2024/44498#art:1: number in the line
theorem par_jump_c697d4487bf7 : JumpDefect [(1, 13), (15, 55)]
    [(12, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2024/44629#art:1: not an item number
theorem par_jump_a31c62fdd689 : JumpDefect [(1, 1), (3, 5), (7, 9), (11, 16)]
    [(0, 1, 3), (3, 5, 7), (6, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2024/44629#art:1: outer and inner list
theorem par_jump_e16ff899d64a : JumpDefect [(1, 2), (13, 14)]
    [(1, 2, 13)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2024/44629#art:1: outer and inner list
theorem par_jump_850611600e26 : JumpDefect [(1, 4), (15, 16)]
    [(3, 4, 15)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2024/44637-mp#art:11: number in the line
theorem par_jump_ed7346c9b59a : JumpDefect [(1, 18), (20, 21)]
    [(17, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2024/44675#art:1: not an item number
theorem par_jump_4f3ea59beebc : JumpDefect [(1, 7), (11, 11), (111, 111)]
    [(6, 7, 11), (7, 11, 111)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2024/44696#art:2: number in the line
theorem par_jump_8ed86b8d7b8c : JumpDefect [(1, 36), (38, 41)]
    [(35, 36, 38)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2024/44739#art:13: number in the line (+ 1 more, also read wrongly)
theorem par_jump_9df53212b257 : JumpDefect [(1, 16), (18, 18)]
    [(15, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- tratados/2026/adhesion-al-acuerdo-de-asociacion-de-economia-digital-al#art:2: number in the line
theorem par_jump_818531740b6a : JumpDefect [(1, 1), (7, 10)]
    [(0, 1, 7)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2024/44814#art:1: number in the line
theorem par_jump_c311af744f1f : JumpDefect [(1, 10), (12, 14), (16, 16), (18, 22)]
    [(9, 10, 12), (12, 14, 16), (13, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2025/44917#art:1: number in the line
theorem par_jump_b68a4746668d : JumpDefect [(7, 7), (14, 15)]
    [(0, 7, 14)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2025/44937#art:4: number in the line
theorem par_jump_1163b52a9048 : JumpDefect [(1, 11), (17, 17), (41, 41), (52, 52), (54, 54)]
    [(10, 11, 17), (11, 17, 41), (12, 41, 52), (13, 52, 54)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2025/44941#art:39: number in the line
theorem par_jump_7fc07c44262e : JumpDefect [(1, 15), (17, 17), (19, 19)]
    [(14, 15, 17), (15, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2025/45282#art:35: number in the line
theorem par_jump_978821963526 : JumpDefect [(1, 21), (23, 24), (26, 29)]
    [(20, 21, 23), (22, 24, 26)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2025/45282#art:38: number in the line
theorem par_jump_112db9b3da97 : JumpDefect [(1, 5), (7, 18)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2025/45400#art:1: number in the line
theorem par_jump_751baf5bd379 : JumpDefect [(1, 6), (8, 10), (12, 21)]
    [(5, 6, 8), (8, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2025/45445#art:1: number in the line
theorem par_jump_178ae822a210 : JumpDefect [(1, 4), (7, 15)]
    [(3, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2026/45762#art:2: number in the line
theorem par_jump_7c42f1031156 : JumpDefect [(1, 36), (38, 74)]
    [(35, 36, 38)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2026/45780#art:1: number in the line
theorem par_jump_6858419d3622 : JumpDefect [(1, 23), (26, 27)]
    [(22, 23, 26)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2026/45781#art:27: number in the line (+ 1 more, also read wrongly)
theorem par_jump_5d9e7f0bef80 : JumpDefect [(1, 11), (13, 22)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2026/45782#art:1: number in the line
theorem par_jump_ba172ddc907c : JumpDefect [(1, 31), (33, 35)]
    [(30, 31, 33)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2026/45885#art:1: number in the line
theorem par_jump_a93f1205540f : JumpDefect [(1, 19), (21, 40)]
    [(18, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2026/45938#art:3: number in the line (+ 1 more, also read wrongly)
theorem par_jump_34d3be550c72 : JumpDefect [(1, 1), (7, 9)]
    [(0, 1, 7)] := jumpDefect _ _ (by decide +kernel)
-- directrices/2012/6b#art:3: not an item number (+ 1 more, also read wrongly)
theorem par_jump_f31fa60b34a6 : JumpDefect [(1, 2), (4, 4), (6, 8)]
    [(1, 2, 4), (2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- directrices/2012/6b#art:3: outer and inner list, not an item number
theorem par_jump_1641a62effb5 : JumpDefect [(1, 2), (5, 5), (99, 99)]
    [(1, 2, 5), (2, 5, 99)] := jumpDefect _ _ (by decide +kernel)
-- directrices/2012/6b#art:3: not an item number
theorem par_jump_cc0e26b7fea1 : JumpDefect [(1, 2), (99, 99)]
    [(1, 2, 99)] := jumpDefect _ _ (by decide +kernel)
-- directrices/2014/11#art:6: outer and inner list
theorem par_jump_4f31ad8161ae : JumpDefect [(1, 2), (5, 8)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- directrices/2019/64#art:3: number in the line
theorem par_jump_530e199cebb9 : JumpDefect [(2, 8), (10, 15)]
    [(6, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1939/26-1939-06-01#art:1-2: another series
theorem par_jump_8a29c3470eff : JumpDefect [(8, 8), (45, 45)]
    [(0, 8, 45)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1941/2-1941-04-08#art:1: not an item number, broken line
theorem par_jump_edaca8d6bc82 : JumpDefect [(1, 5), (24, 24), (30, 30)]
    [(4, 5, 24), (5, 24, 30)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1952/1482#art:1: number in the line
theorem par_jump_d85260ec0de1 : JumpDefect [(1, 4), (6, 6), (8, 16)]
    [(3, 4, 6), (4, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1960/2561#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_db0479366244 : JumpDefect [(1, 1), (3, 28)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1961/2825#art:30: number in the line
theorem par_jump_c968c112ba77 : JumpDefect [(1, 19), (21, 23)]
    [(18, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1971/4736#art:1: outer and inner list, not an item number
theorem par_jump_fa68ba803e5b : JumpDefect [(1, 4), (11, 14), (19, 40), (51, 52), (61, 64), (71, 73), (81, 84), (90, 90)]
    [(3, 4, 11), (7, 14, 19), (29, 40, 51), (31, 52, 61), (35, 64, 71), (38, 73, 81), (42, 84, 90)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1973/5332#art:1: broken line
theorem par_jump_f4d28d264ddc : JumpDefect [(1, 4), (59, 59)]
    [(3, 4, 59)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1976/5968-a#art:14: number in the line
theorem par_jump_8313d0174fc6 : JumpDefect [(1, 5), (12, 14), (16, 16)]
    [(4, 5, 12), (7, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1986/7040#art:39: number in the line
theorem par_jump_b193a4269137 : JumpDefect [(34, 34), (46, 46)]
    [(0, 34, 46)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1987/7089#art:61: number in the line
theorem par_jump_54f677940d00 : JumpDefect [(2, 19), (21, 28)]
    [(17, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1988/7097#art:16: items between
theorem par_jump_4e93aa6e30b5 : JumpDefect [(18, 18), (65, 65)]
    [(0, 18, 65)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1988/7108#art:15: number in the line
theorem par_jump_844f90b11259 : JumpDefect [(1, 4), (6, 14)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1988/7108#art:23: number in the line
theorem par_jump_17f86994c8d9 : JumpDefect [(1, 4), (8, 34)]
    [(3, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1988/7111#art:33: number in the line
theorem par_jump_e2a775d7aeb5 : JumpDefect [(1, 27), (29, 29)]
    [(26, 27, 29)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1988/7111#art:34: number in the line
theorem par_jump_c070bcb60327 : JumpDefect [(1, 3), (5, 11), (13, 15)]
    [(2, 3, 5), (9, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1989/7123#art:1: number in the line, another series
theorem par_jump_9f87e312deb9 : JumpDefect [(1, 1), (3, 3), (45, 45)]
    [(0, 1, 3), (1, 3, 45)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1990/7170#art:1: another series
theorem par_jump_cc05ce30977c : JumpDefect [(30, 30), (60, 60)]
    [(0, 30, 60)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1990/7199#art:1: number in the line (+ 3 more, also read wrongly)
theorem par_jump_8eee8661b847 : JumpDefect [(1, 13), (15, 15)]
    [(12, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1993/7336#art:1: not an item number
theorem par_jump_4a29036dd988 : JumpDefect [(91, 91), (506, 506)]
    [(0, 91, 506)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1994/7449#art:12: number in the line
theorem par_jump_fd742693b9fe : JumpDefect [(9, 9), (14, 14), (17, 17)]
    [(0, 9, 14), (1, 14, 17)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1994/7475#art:1: number in the line
theorem par_jump_1dd37f169fb5 : JumpDefect [(1, 1), (5, 6), (11, 14), (16, 18), (20, 22), (24, 24)]
    [(0, 1, 5), (2, 6, 11), (6, 14, 16), (9, 18, 20), (12, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1994/7475-h#art:2: number in the line
theorem par_jump_6ee7c175a06a : JumpDefect [(2, 3), (5, 8)]
    [(1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1996/7649#art:11: number in the line
theorem par_jump_dd0435949a68 : JumpDefect [(20, 20), (25, 26)]
    [(0, 20, 25)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1997/7732#art:157: number in the line
theorem par_jump_25f76a9702e2 : JumpDefect [(12, 12), (17, 17)]
    [(0, 12, 17)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1998/7836#art:14: number in the line (+ 3 more, also read wrongly)
theorem par_jump_45d7891cbf08 : JumpDefect [(2, 2), (4, 4)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1998/7836#art:31: number in the line
theorem par_jump_3d4b27c8e887 : JumpDefect [(1, 1), (3, 3), (5, 5), (7, 7)]
    [(0, 1, 3), (1, 3, 5), (2, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1998/7836#art:53: number in the line
theorem par_jump_f193dfd77944 : JumpDefect [(3, 4), (7, 10), (12, 12)]
    [(1, 4, 7), (5, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1998/7836#art:54: number in the line
theorem par_jump_45b4e20027dd : JumpDefect [(1, 1), (3, 4), (9, 10)]
    [(0, 1, 3), (2, 4, 9)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1998/7836#art:56: number in the line
theorem par_jump_714a9e56bc8a : JumpDefect [(1, 1), (3, 5), (7, 8)]
    [(0, 1, 3), (3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1998/7836#art:57: number in the line
theorem par_jump_58cdda5c4386 : JumpDefect [(2, 4), (6, 6), (9, 9)]
    [(2, 4, 6), (3, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1998/7836#art:64: number in the line (+ 1 more, also read wrongly)
theorem par_jump_511a61903f40 : JumpDefect [(5, 5), (7, 7)]
    [(0, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- leyes/1999/7952#art:3: number in the line
theorem par_jump_b323b0354ac9 : JumpDefect [(1, 2), (4, 10), (12, 42)]
    [(1, 2, 4), (8, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2000/8040#art:12: number in the line
theorem par_jump_b4377700f5b6 : JumpDefect [(1, 25), (27, 46), (48, 51)]
    [(24, 25, 27), (44, 46, 48)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2000/8040#art:12: number in the line
theorem par_jump_4119a3177aa3 : JumpDefect [(1, 9), (11, 55), (57, 67), (69, 94)]
    [(8, 9, 11), (53, 55, 57), (64, 67, 69)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2002/8341#art:8: number in the line
theorem par_jump_6262fffdee51 : JumpDefect [(6, 6), (8, 9), (21, 21), (28, 28)]
    [(0, 6, 8), (2, 9, 21), (3, 21, 28)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2003/8373#art:1: outer and inner list
theorem par_jump_c084a9b8ec32 : JumpDefect [(1, 3), (5, 30)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2003/8373#art:1: outer and inner list
theorem par_jump_fec2658321b3 : JumpDefect [(1, 29), (81, 91)]
    [(28, 29, 81)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2007/8593#art:4: number in the line
theorem par_jump_d9580fe8015f : JumpDefect [(3, 3), (10, 10), (23, 23), (28, 29), (32, 32)]
    [(0, 3, 10), (1, 10, 23), (2, 23, 28), (4, 29, 32)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2008/8691#art:6: number in the line
theorem par_jump_3fa3eb952e06 : JumpDefect [(9, 10), (18, 18)]
    [(1, 10, 18)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2009/8779#art:1: number in the line (+ 11 more, also read wrongly)
theorem par_jump_02ed7b39b80b : JumpDefect [(1, 17), (19, 33)]
    [(16, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2010/8887-c#art:2: outer and inner list
theorem par_jump_e898b2a10c60 : JumpDefect [(1, 8), (19, 21)]
    [(7, 8, 19)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2010/8887-c#art:2: outer and inner list
theorem par_jump_c3105c1806a5 : JumpDefect [(1, 8), (20, 22)]
    [(7, 8, 20)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2010/8900#art:4: number in the line
theorem par_jump_89155c365b82 : JumpDefect [(1, 14), (16, 17), (24, 39)]
    [(13, 14, 16), (15, 17, 24)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2011/9019#art:6: number in the line
theorem par_jump_8215696f282c : JumpDefect [(1, 6), (10, 10), (12, 16)]
    [(5, 6, 10), (6, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2015/9304#art:4: number in the line
theorem par_jump_e881b3512362 : JumpDefect [(1, 23), (27, 28)]
    [(22, 23, 27)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2016/9385#art:5: number in the line
theorem par_jump_f9f92392c183 : JumpDefect [(1, 36), (38, 42)]
    [(35, 36, 38)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2017/9451#art:1: number in the line
theorem par_jump_c1487aa73802 : JumpDefect [(1, 19), (21, 67)]
    [(18, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2019/9723#art:1: not an item number (+ 1 more, also read wrongly)
theorem par_jump_00d20c70cc82 : JumpDefect [(2, 9), (11, 15)]
    [(7, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2020/9833#art:1: not an item number
theorem par_jump_c752edcf0b2b : JumpDefect [(2, 2), (33, 33)]
    [(0, 2, 33)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2020/9846#art:6: number in the line
theorem par_jump_2051965e2f39 : JumpDefect [(5, 5), (7, 7), (13, 15), (17, 18)]
    [(0, 5, 7), (1, 7, 13), (4, 15, 17)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2020/9879#art:8: number in the line
theorem par_jump_27ec4beb7855 : JumpDefect [(1, 19), (21, 43)]
    [(18, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2020/9899-a#art:2: number in the line
theorem par_jump_89de9c810b6b : JumpDefect [(1, 41), (43, 83)]
    [(40, 41, 43)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2020/9926#art:8: number in the line
theorem par_jump_2544fa347e08 : JumpDefect [(1, 4), (6, 28)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2020/9926#art:8: number in the line (+ 1 more, also read wrongly)
theorem par_jump_33e07717b112 : JumpDefect [(1, 16), (18, 26), (28, 63)]
    [(15, 16, 18), (24, 26, 28)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2021/10037#art:1: number in the line
theorem par_jump_c51f5792f780 : JumpDefect [(1, 24), (26, 110)]
    [(23, 24, 26)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2022/10207#art:1: number in the line
theorem par_jump_1d73afc45e06 : JumpDefect [(1, 6), (8, 32)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2022/10207#art:1: number in the line
theorem par_jump_52843c3dc61e : JumpDefect [(1, 47), (49, 107)]
    [(46, 47, 49)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2022/10230#art:1: number in the line
theorem par_jump_ab42486bab02 : JumpDefect [(1, 3), (6, 10), (12, 12)]
    [(2, 3, 6), (7, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2022/10271#art:1: outer and inner list
theorem par_jump_7e83fcc5ee50 : JumpDefect [(1, 9), (18, 18)]
    [(8, 9, 18)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2022/10271#art:1: outer and inner list
theorem par_jump_13354eb1adc5 : JumpDefect [(1, 11), (19, 20)]
    [(10, 11, 19)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2022/10271#art:2: outer and inner list
theorem par_jump_c9e55d4aa9d2 : JumpDefect [(1, 7), (40, 40)]
    [(6, 7, 40)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2022/10271#art:2: outer and inner list
theorem par_jump_f5d5a4bfe76a : JumpDefect [(1, 8), (42, 42)]
    [(7, 8, 42)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2022/10271#art:2: outer and inner list
theorem par_jump_76cbaed17995 : JumpDefect [(1, 3), (43, 48)]
    [(2, 3, 43)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2022/10331#art:8: number in the line (+ 3 more, also read wrongly)
theorem par_jump_0056b6c357f3 : JumpDefect [(1, 9), (16, 16)]
    [(8, 9, 16)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2023/10427#art:7: number in the line
theorem par_jump_8f23f8f7b4a7 : JumpDefect [(1, 1), (3, 27)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2024/10620#art:7: number in the line
theorem par_jump_f9b5b182f1dc : JumpDefect [(1, 9), (30, 30)]
    [(8, 9, 30)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2024/10622-a#art:1~2: another series
theorem par_jump_d6005b5421f1 : JumpDefect [(1, 2), (106, 107)]
    [(1, 2, 106)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2026/10955-a#art:1~2: number in the line
theorem par_jump_7bbdfd700286 : JumpDefect [(1, 1), (5, 8)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
-- leyes/2026/10955-b#art:1~2: number in the line
theorem par_jump_5ed4fe0eacf3 : JumpDefect [(1, 71), (73, 82), (84, 87), (89, 106)]
    [(70, 71, 73), (80, 82, 84), (84, 87, 89)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/autoridad-reguladora-de-los-servicios-publicos/2008/reglamento-autonomo-de-las-relaciones-de-servicio-entre-la-a#art:28bis:
--   number in the line (+ 2 more, also read wrongly)
theorem par_jump_20c6bc129b94 : JumpDefect [(1, 1), (3, 4), (6, 6)]
    [(0, 1, 3), (2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/autoridad-reguladora-de-los-servicios-publicos/2009/plan-tecnico-fundamental-de-transmision#art:4:
--   number in the line
theorem par_jump_2183c16eb993 : JumpDefect [(1, 33), (36, 52), (58, 59)]
    [(32, 33, 36), (49, 52, 58)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/autoridad-reguladora-de-los-servicios-publicos/2009/plan-tecnico-fundamental-de-transmision#art:4:
--   number in the line
theorem par_jump_77d270d99ee9 : JumpDefect [(34, 35), (53, 57), (60, 68)]
    [(1, 35, 53), (6, 57, 60)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/autoridad-reguladora-de-los-servicios-publicos/2014/reglamento-para-el-uso-de-los-recursos-de-tecnologias-de-inf#art:3:
--   number in the line
theorem par_jump_410e58920c39 : JumpDefect [(1, 9), (11, 37)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/autoridad-reguladora-de-los-servicios-publicos/2016/reglamento-para-el-control-de-la-propiedad-planta-y-equipo-y#art:9:
--   number in the line
theorem par_jump_c2d5cd8bb5fe : JumpDefect [(1, 8), (10, 12)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/autoridad-reguladora-de-los-servicios-publicos/2023/reglamento-del-sistema-institucional-de-archivos-de-la-autor#art:2:
--   number in the line
theorem par_jump_20f400f811a2 : JumpDefect [(1, 10), (21, 50)]
    [(9, 10, 21)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/banco-credito-agricola-de-cartago/2015/reglamento-de-cobro-judicial#art:25: number in the line
theorem par_jump_2e1c44ec5086 : JumpDefect [(1, 15), (17, 19), (21, 32)]
    [(14, 15, 17), (17, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/banco-credito-agricola-de-cartago/2015/reglamento-de-cobro-judicial#art:25: number in the line
theorem par_jump_f4cbec74803a : JumpDefect [(16, 16), (20, 20)]
    [(0, 16, 20)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/banco-de-costa-rica/2008/reforma-integral-reglamento-de-tarifas-y-condiciones-para-lo#art:1: number in
--   the line
theorem par_jump_7c7d97be835c : JumpDefect [(1, 2), (6, 7), (11, 16), (18, 23), (26, 26), (28, 28), (33, 33), (36, 36)]
    [(1, 2, 6), (3, 7, 11), (9, 16, 18), (15, 23, 26), (16, 26, 28), (17, 28, 33), (18, 33, 36)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/banco-de-costa-rica/2008/reforma-integral-reglamento-de-tarifas-y-condiciones-para-lo#art:1: number in
--   the line
theorem par_jump_806f398e35a3 : JumpDefect [(1, 2), (5, 12), (16, 16)]
    [(1, 2, 5), (9, 12, 16)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/banco-de-costa-rica/2009/reforma-reglamento-de-tarifas-y-condiciones-para-los-servici#art:1: number in
--   the line
theorem par_jump_04eefd836eaa : JumpDefect [(1, 2), (5, 9)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/banco-de-costa-rica/2012/reglamento-de-tarifas-y-condiciones-para-los-servicios-del-b#art:1: outer and
--   inner list (+ 3 more, also read wrongly)
theorem par_jump_fc5dad7b173a : JumpDefect [(1, 2), (6, 9)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/banco-popular-y-desarrollo-comunal/2016/instructivo-para-la-contratacion-de-corresponsales-no-bancar#art:1:
--   number in the line
theorem par_jump_de3c2e8c5071 : JumpDefect [(1, 12), (15, 15)]
    [(11, 12, 15)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/banco-popular-y-desarrollo-comunal/2018/reforma-integral-reglamento-operativo-del-fondo-de-la-micro#art:1:
--   number in the line
theorem par_jump_3d5196cb2466 : JumpDefect [(1, 35), (37, 40), (42, 59), (61, 65)]
    [(34, 35, 37), (38, 40, 42), (56, 59, 61)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/banco-popular-y-desarrollo-comunal/2020/reglamento-de-contratacion-de-bienes-y-servicios-fideicomiso#art:7:
--   number in the line
theorem par_jump_20ec8257aac5 : JumpDefect [(1, 1), (5, 9)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/banco-popular-y-desarrollo-comunal/2026/reglamento-autonomo-de-trabajo-del-banco-popular-y-de-desarr#art:56:
--   number in the line
theorem par_jump_056a090f4c5f : JumpDefect [(1, 9), (11, 12), (14, 30)]
    [(8, 9, 11), (10, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/banco-popular-y-desarrollo-comunal/2026/reglamento-autonomo-de-trabajo-del-banco-popular-y-de-desarr#art:57:
--   number in the line
theorem par_jump_530237f5c564 : JumpDefect [(1, 4), (8, 9)]
    [(3, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/banco-popular-y-desarrollo-comunal/2026/reglamento-autonomo-de-trabajo-del-banco-popular-y-de-desarr#art:58:
--   number in the line
theorem par_jump_c90d722e8099 : JumpDefect [(1, 4), (6, 6), (8, 9), (12, 13), (15, 16), (19, 23)]
    [(3, 4, 6), (4, 6, 8), (6, 9, 12), (8, 13, 15), (10, 16, 19)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/banco-popular-y-desarrollo-comunal/2026/reglamento-autonomo-de-trabajo-del-banco-popular-y-de-desarr#art:83:
--   number in the line
theorem par_jump_4aac140eb472 : JumpDefect [(1, 2), (4, 5), (7, 7)]
    [(1, 2, 4), (3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/banco-popular-y-desarrollo-comunal/2026/reglamento-operativo-del-fondo-especial-para-el-desarrollo-d#art:3:
--   number in the line
theorem par_jump_5415e24b205f : JumpDefect [(1, 25), (27, 69)]
    [(24, 25, 27)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/caja-costarricense-de-seguro-social/2004/reglamento-para-el-otorgamiento-de-incapacidades-y-licencias#art:21:
--   number in the line
theorem par_jump_cbbb50dbe455 : JumpDefect [(1, 9), (11, 28)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/caja-costarricense-de-seguro-social/2011/manual-de-organizacion-de-la-direccion-actuarial-y-economica#art:1:
--   number in the line
theorem par_jump_cbad1aee9167 : JumpDefect [(1, 1), (4, 4), (6, 8)]
    [(0, 1, 4), (1, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/caja-costarricense-de-seguro-social/2025/guia-para-la-implementacion-de-acciones-afirmativas-en-mater#art:1:
--   number in the line
theorem par_jump_ce4b0171eab7 : JumpDefect [(1, 4), (6, 12)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/caja-costarricense-de-seguro-social/2025/guia-para-la-implementacion-de-acciones-afirmativas-en-mater#art:1:
--   outer and inner list
theorem par_jump_7b1804bb8004 : JumpDefect [(1, 3), (7, 11)]
    [(2, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/colegio-de-ciencias-economicas-de-costa-rica/2024/perfil-profesional-planificacion-economica-y-social#art:1:
--   number in the line
theorem par_jump_22d9c54e6381 : JumpDefect [(2, 15), (17, 20)]
    [(13, 15, 17)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/colegio-de-cirujanos-dentistas/2021/reglamento-general-del-centro-de-resolucion-alterna-de-confl#art:9:
--   number in the line (+ 1 more, also read wrongly)
theorem par_jump_a83304b12e6f : JumpDefect [(1, 9), (12, 14)]
    [(8, 9, 12)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/colegio-de-enfermeras-de-costa-rica/2015/reglamento-para-el-ejercicio-de-los-profesionales-en-enferme#art:7:
--   number in the line
theorem par_jump_d14f1b3d97cc : JumpDefect [(1, 43), (45, 45)]
    [(42, 43, 45)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/colegio-de-farmaceuticos-de-costa-rica/2023/reforma-reglamento-de-especialidades-farmaceuticas#art:1:
--   number in the line
theorem par_jump_35b67815b25c : JumpDefect [(1, 11), (13, 53)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/colegio-de-licenciados-y-profesores-en-letras-filo/2021/reglamento-especial-de-viajes-al-exterior#art:10:
--   number in the line (+ 2 more, also read wrongly)
theorem par_jump_bcc37ed2dfd8 : JumpDefect [(1, 3), (6, 10)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/colegio-de-profesionales-en-nutricion-de-costa-ric/2019/codigo-de-etica-profesional-del-colegio-de-profesionales-en#art:1:
--   number in the line
theorem par_jump_8d7e433b36cf : JumpDefect [(3, 4), (11, 11)]
    [(1, 4, 11)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/colegio-universitario-de-alajuela/2003/reglamento-autonomo-de-organizacion-y-servicio-del-colegio-u#art:120:
--   number in the line
theorem par_jump_29b35fee9f8f : JumpDefect [(1, 23), (25, 30)]
    [(22, 23, 25)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/colegio-universitario-de-limon/2024/reglamento-autonomo-de-organizacion-y-servicio-del-colegio-u#art:140:
--   number in the line (+ 1 more, also read wrongly)
theorem par_jump_7bdde9a86b0d : JumpDefect [(1, 1), (3, 15)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/comision-nacional-de-prestamos-para-la-educacion/2023/reforma-reglamento-de-credito-2023-09-07#art:1:
--   outer and inner list, new heading
theorem par_jump_50c4c9519f9f : JumpDefect [(1, 6), (70, 70), (72, 72), (75, 75)]
    [(5, 6, 70), (6, 70, 72), (7, 72, 75)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/comision-nacional-de-prestamos-para-la-educacion/2023/reforma-reglamento-de-credito-2023-09-07#art:1:
--   outer and inner list
theorem par_jump_a9a665c7339a : JumpDefect [(1, 4), (76, 77)]
    [(3, 4, 76)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/consejo-nacional-de-cooperativas/2005/reglamento-de-organizacion-y-funcionamiento-de-la-auditoria#art:7:
--   number in the line
theorem par_jump_be5a58ed13c9 : JumpDefect [(1, 11), (13, 18)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/consejo-nacional-de-investigaciones-cientificas-y/2017/reglamento-para-la-gestion-uso-y-control-de-las-tecnologias#art:4:
--   number in the line
theorem par_jump_20771d8deed0 : JumpDefect [(1, 32), (34, 41)]
    [(31, 32, 34)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/consejo-nacional-de-supervision-del-sistema-financ/2010/reglamento-sobre-administracion-integral-de-riesgos-acuerdo#art:1:
--   number in the line
theorem par_jump_cbd23ac4f92d : JumpDefect [(1, 22), (24, 43), (45, 53), (55, 65)]
    [(21, 22, 24), (41, 43, 45), (50, 53, 55)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/consejo-nacional-de-supervision-del-sistema-financ/2013/reforma-normativa-contable-aplicable-a-los-entes-supervisado#art:2:
--   outer and inner list
theorem par_jump_3fb05e415aed : JumpDefect [(1, 1), (9, 12)]
    [(0, 1, 9)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/consejo-nacional-de-supervision-del-sistema-financ/2013/reforma-normativa-contable-aplicable-a-los-entes-supervisado#art:3:
--   outer and inner list
theorem par_jump_e68203952bb7 : JumpDefect [(1, 1), (9, 11)]
    [(0, 1, 9)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/consejo-nacional-de-supervision-del-sistema-financ/2013/reforma-normativa-contable-aplicable-a-los-entes-supervisado#art:3:
--   outer and inner list
theorem par_jump_cf6151e42bce : JumpDefect [(1, 2), (12, 17)]
    [(1, 2, 12)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/consejo-nacional-de-supervision-del-sistema-financ/2016/reglamento-para-la-determinacion-y-el-registro-de-estimacion#art:3:
--   number in the line
theorem par_jump_ae09b5782222 : JumpDefect [(2, 2), (7, 7)]
    [(0, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/consejo-nacional-de-supervision-del-sistema-financ/2021/reforma-reglamento-comercializacion-de-seguros-reglamento-re#art:1:
--   outer and inner list, number in the line (+ 1 more, also read wrongly)
theorem par_jump_35fca2134d92 : JumpDefect [(1, 4), (23, 23), (25, 25)]
    [(3, 4, 23), (4, 23, 25)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/consejo-nacional-de-supervision-del-sistema-financ/2021/reforma-reglamento-sobre-administracion-integral-de-riesgos#art:1:
--   number in the line
theorem par_jump_d37fc3605a44 : JumpDefect [(1, 3), (7, 16)]
    [(2, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/consejo-nacional-de-supervision-del-sistema-financ/2021/reforma-reglamento-suficiencia-patrimonial-de-entidades-fina#art:1:
--   number in the line
theorem par_jump_dcbbdfe06860 : JumpDefect [(1, 16), (18, 66)]
    [(15, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/consejo-nacional-de-supervision-del-sistema-financ/2021/reforma-reglamento-suficiencia-patrimonial-de-entidades-fina#art:1:
--   outer and inner list
theorem par_jump_02eda1166028 : JumpDefect [(1, 13), (16, 16)]
    [(12, 13, 16)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/consejo-nacional-de-supervision-del-sistema-financ/2021/reforma-reglamento-suficiencia-patrimonial-de-entidades-fina#art:1:
--   number in the line, outer and inner list
theorem par_jump_0e1343d9886c : JumpDefect [(1, 5), (8, 9), (17, 17)]
    [(4, 5, 8), (6, 9, 17)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/consejo-nacional-de-supervision-del-sistema-financ/2023/reforma-reglamento-de-informacion-financiera-2023-11-27#art:1:
--   two lists
theorem par_jump_89c18f31c579 : JumpDefect [(1, 2), (188, 188)]
    [(1, 2, 188)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/consejo-nacional-de-supervision-del-sistema-financ/2023/reforma-reglamento-para-la-inscripcion-y-desinscripcion-ante#art:1:
--   outer and inner list
theorem par_jump_3f55e3a795cb : JumpDefect [(1, 2), (7, 27)]
    [(1, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/consejo-tecnico-de-aviacion-civil/2023/reglamento-interno-de-contratacion-publica-de-la-direccion-g#art:17:
--   number in the line
theorem par_jump_9116d5fdca6a : JumpDefect [(1, 11), (13, 14), (17, 19), (21, 22), (24, 24), (26, 30), (32, 37), (39, 39), (41, 41), (43, 43), (45, 47)]
    [(10, 11, 13), (12, 14, 17), (15, 19, 21), (17, 22, 24), (18, 24, 26), (23, 30, 32), (29, 37, 39), (30, 39, 41), (31, 41, 43), (32, 43, 45)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/consejo-tecnico-de-aviacion-civil/2023/reglamento-interno-de-contratacion-publica-de-la-direccion-g#art:18:
--   number in the line
theorem par_jump_eb31c3183125 : JumpDefect [(1, 13), (17, 17), (19, 24)]
    [(12, 13, 17), (13, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/consejo-tecnico-de-aviacion-civil/2023/reglamento-interno-de-contratacion-publica-de-la-direccion-g#art:19:
--   number in the line
theorem par_jump_c1b50923a117 : JumpDefect [(1, 16), (18, 21), (23, 28), (30, 30), (32, 32), (34, 35), (38, 38)]
    [(15, 16, 18), (19, 21, 23), (25, 28, 30), (26, 30, 32), (27, 32, 34), (29, 35, 38)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/consejo-tecnico-de-aviacion-civil/2023/reglamento-interno-de-contratacion-publica-de-la-direccion-g#art:20:
--   number in the line (+ 3 more, also read wrongly)
theorem par_jump_fd16d542cfa3 : JumpDefect [(1, 13), (15, 16)]
    [(12, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/consejo-tecnico-de-aviacion-civil/2025/reglamento-interno-para-prevenir-investigar-y-sancionar-las#art:26:
--   number in the line
theorem par_jump_493898ae152e : JumpDefect [(1, 9), (11, 18), (20, 30)]
    [(8, 9, 11), (16, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/cuerpo-de-bomberos-de-costa-rica/2023/reforma-reglamento-nacional-de-proteccion-contra-incendios#art:1:
--   number in the line
theorem par_jump_c187e6c66a57 : JumpDefect [(1, 6), (15, 21)]
    [(5, 6, 15)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/direccion-nacional-de-notariado/2022/reglamento-de-fiscalizacion-notarial-de-la-direccion-naciona#art:3:
--   number in the line
theorem par_jump_8bcd54c59be1 : JumpDefect [(1, 9), (12, 17), (20, 20), (25, 25)]
    [(8, 9, 12), (14, 17, 20), (15, 20, 25)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/empresa-de-servicios-publicos-de-heredia/2012/reglamento-para-las-dotaciones-de-servicios-y-urbanizaciones#art:2:
--   number in the line
theorem par_jump_fd5b5365c151 : JumpDefect [(1, 2), (4, 26)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/federacion-de-municipalidades-de-guanacaste/2012/reglamento-de-regulacion-y-comercializacion-de-bebidas-con-c-f76688#art:30:
--   number in the line
theorem par_jump_31223323f16b : JumpDefect [(1, 3), (5, 8), (10, 11)]
    [(2, 3, 5), (6, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/federacion-de-municipalidades-de-guanacaste/2012/reglamento-de-regulacion-y-comercializacion-de-bebidas-con-c-f76688#art:30:
--   number in the line
theorem par_jump_95194143becc : JumpDefect [(4, 4), (9, 9)]
    [(0, 4, 9)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/federacion-de-municipalidades-de-guanacaste/2012/reglamento-de-regulacion-y-comercializacion-de-bebidas-con-c-f76688#art:31:
--   number in the line
theorem par_jump_dda59170e1f9 : JumpDefect [(1, 3), (5, 6), (8, 8)]
    [(2, 3, 5), (4, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/fondo-nacional-de-financiamiento-forestal/2006/reforma-manual-de-procedimientos-para-el-pago-de-servicios-a#art:1:
--   number in the line
theorem par_jump_eb83904833ab : JumpDefect [(5, 7), (9, 9)]
    [(2, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/fondo-nacional-de-financiamiento-forestal/2006/reforma-manual-de-procedimientos-para-el-pago-de-servicios-a#art:1:
--   number in the line
theorem par_jump_d5263e51f9b0 : JumpDefect [(8, 8), (10, 15)]
    [(0, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/imprenta-nacional/2023/reglamento-interno-para-la-contratacion-publica-de-la-junta#art:4: number in
--   the line
theorem par_jump_f721eff3d96a : JumpDefect [(1, 3), (5, 22)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-costarricense-de-acueductos-y-alcantaril/2015/reglamento-de-la-junta-directiva-presidencia-ejecutiva-y-org#art:4:
--   number in the line
theorem par_jump_b4ac51c920fc : JumpDefect [(1, 18), (20, 28)]
    [(17, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-costarricense-de-acueductos-y-alcantaril/2023/reforma-reglamento-para-la-prestacion-de-servicios-de-acuedu-2023-04-18#art:1:
--   new heading
theorem par_jump_6c51ca0b8a9b : JumpDefect [(1, 7), (117, 117)]
    [(6, 7, 117)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-costarricense-de-acueductos-y-alcantaril/2025/codigo-de-gobierno-corporativo#art:1: number
--   in the line
theorem par_jump_0d97711f9563 : JumpDefect [(4, 5), (7, 7)]
    [(1, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-costarricense-de-acueductos-y-alcantaril/2025/reglamento-para-la-aplicacion-del-art-38-de-la-ley-de-planif#art:4:
--   number in the line
theorem par_jump_a52b81765627 : JumpDefect [(1, 14), (16, 29)]
    [(13, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-costarricense-de-electricidad/2020/reglamento-interno-de-contratacion-administrativa#art:8:
--   number in the line (+ 1 more, also read wrongly)
theorem par_jump_09504fab9aeb : JumpDefect [(1, 1), (22, 22)]
    [(0, 1, 22)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-costarricense-de-electricidad/2023/disposiciones-generales-del-pliego-de-condiciones-tipo-proce#art:1:
--   number in the line
theorem par_jump_e5ca24a85450 : JumpDefect [(2, 18), (20, 25)]
    [(16, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-costarricense-de-electricidad/2024/cartel-tipo-de-condiciones-para-procesos-de-contratacion-adm#art:1:
--   number in the line
theorem par_jump_369ad9115439 : JumpDefect [(2, 19), (21, 25)]
    [(17, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-costarricense-de-electricidad/2024/cartel-tipo-de-condiciones-para-procesos-de-contratacion-adm#art:2:
--   number in the line
theorem par_jump_f7324749b0b3 : JumpDefect [(1, 6), (10, 22)]
    [(5, 6, 10)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-costarricense-de-electricidad/2024/procedimiento-de-proteccion-contra-caidas-para-trabajos-en-a#art:1:
--   outer and inner list (+ 4 more, also read wrongly)
theorem par_jump_36b0e8cdbded : JumpDefect [(1, 4), (7, 11)]
    [(3, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-costarricense-de-electricidad/2025/reforma-reglamento-para-la-operacion-del-fondo-de-garantias#art:1:
--   new heading
theorem par_jump_0f123ab8cbbf : JumpDefect [(1, 9), (27, 27)]
    [(8, 9, 27)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-costarricense-de-electricidad/2026/prcedimiento-para-nombramiento-de-gerentes-en-el-ice#art:1:
--   number in the line
theorem par_jump_1263795801f8 : JumpDefect [(2, 3), (6, 9)]
    [(1, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-costarricense-de-electricidad/2026/reglamento-autonomo-de-organizacion-del-instituto-costarrice#art:22:
--   number in the line
theorem par_jump_402cf3522b15 : JumpDefect [(1, 18), (20, 28), (30, 45)]
    [(17, 18, 20), (26, 28, 30)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-costarricense-de-turismo/2004/declaracion-maestra-de-estipulaciones-condiciones-restriccio-2004-08-13#art:2:
--   number in the line
theorem par_jump_81ee4ae36df1 : JumpDefect [(1, 5), (7, 29)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-costarricense-de-turismo/2004/declaracion-maestra-de-estipulaciones-condiciones-restriccio-2004-08-13#art:2:
--   outer and inner list, number in the line
theorem par_jump_31f1a6c3a125 : JumpDefect [(1, 2), (30, 38), (40, 127)]
    [(1, 2, 30), (10, 38, 40)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-costarricense-de-turismo/2026/reglamento-interno-de-contratacion-publica-del-instituto-cos#art:2:
--   number in the line
theorem par_jump_4dfc43f553e8 : JumpDefect [(1, 20), (22, 26), (28, 45)]
    [(19, 20, 22), (24, 26, 28)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-costarricense-del-deporte-y-la-recreacio/2016/reglamento-para-el-uso-de-las-tecnologias-de-informacion-y-c#art:3:
--   number in the line
theorem par_jump_5303c19c7f93 : JumpDefect [(1, 9), (21, 23), (26, 26)]
    [(8, 9, 21), (11, 23, 26)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-costarricense-del-deporte-y-la-recreacio/2018/codigo-de-etica-deportiva-del-instituto-costarricense-del-de#art:12:
--   number in the line
theorem par_jump_0f010c8b6991 : JumpDefect [(2, 10), (13, 14)]
    [(8, 10, 13)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-del-cafe/2020/reglamento-de-contratacion-administrativa-del-instituto-del#art:175: number in
--   the line
theorem par_jump_d2f073d068ce : JumpDefect [(1, 29), (31, 35)]
    [(28, 29, 31)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-del-cafe/2020/reglamento-de-contratacion-administrativa-del-instituto-del#art:178: number in
--   the line
theorem par_jump_c40f3613f8a1 : JumpDefect [(1, 17), (19, 20)]
    [(16, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-mixto-de-ayuda-social/2026/politica-institucional-de-gestion-ambiental-del-instituto-mi#art:1:
--   not an item number (+ 1 more, also read wrongly)
theorem par_jump_5e84c13b0e85 : JumpDefect [(1, 7), (9, 14)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-aprendizaje/2008/reglamento-de-participantes-en-servicios-de-capacitacion-y-f#art:70:
--   number in the line (+ 3 more, also read wrongly)
theorem par_jump_6a52e09d312d : JumpDefect [(2, 2), (5, 6)]
    [(0, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-aprendizaje/2019/reforma-reglamento-autonomo-de-servicio-del-instituto-nacion#art:1:
--   number in the line (+ 14 more, also read wrongly)
theorem par_jump_433205d6bcc8 : JumpDefect [(1, 10), (12, 17)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-aprendizaje/2021/manual-de-clases-institucionales-de-puestos-del-nacional-de#art:1:
--   number in the line, outer and inner list
theorem par_jump_db02a0236367 : JumpDefect [(1, 2), (7, 7), (26, 26)]
    [(1, 2, 7), (2, 7, 26)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-aprendizaje/2022/manual-de-clases-institucional-marzo-2022#art:1: number in the
--   line, outer and inner list
theorem par_jump_429a47f59a6f : JumpDefect [(1, 2), (5, 7), (9, 9)]
    [(1, 2, 5), (4, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-aprendizaje/2022/manual-de-clases-institucional-marzo-2022#art:1: number in the
--   line, outer and inner list
theorem par_jump_5654acdee087 : JumpDefect [(1, 2), (5, 7), (10, 10)]
    [(1, 2, 5), (4, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-aprendizaje/2022/manual-de-clases-institucional-marzo-2022#art:1: number in the
--   line, outer and inner list
theorem par_jump_01b6669069ae : JumpDefect [(1, 2), (5, 7), (13, 13)]
    [(1, 2, 5), (4, 7, 13)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-aprendizaje/2022/manual-de-clases-institucional-marzo-2022#art:1: number in the
--   line, outer and inner list
theorem par_jump_0fae8b05a143 : JumpDefect [(1, 2), (5, 7), (14, 14)]
    [(1, 2, 5), (4, 7, 14)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-aprendizaje/2022/manual-de-clases-institucional-marzo-2022#art:1: number in the
--   line, outer and inner list
theorem par_jump_16e2e8cd3bd6 : JumpDefect [(1, 2), (5, 7), (15, 15)]
    [(1, 2, 5), (4, 7, 15)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-aprendizaje/2022/manual-de-clases-institucional-marzo-2022#art:1: number in the
--   line, outer and inner list
theorem par_jump_2cf4cf4cbf23 : JumpDefect [(1, 2), (5, 7), (16, 16)]
    [(1, 2, 5), (4, 7, 16)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-aprendizaje/2022/manual-de-clases-institucional-marzo-2022#art:1: number in the
--   line, outer and inner list
theorem par_jump_c709d2cc8a33 : JumpDefect [(1, 2), (5, 5), (7, 7), (17, 17)]
    [(1, 2, 5), (2, 5, 7), (3, 7, 17)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-aprendizaje/2022/manual-de-clases-institucional-marzo-2022#art:1: number in the
--   line, outer and inner list
theorem par_jump_191dbfe1f717 : JumpDefect [(1, 2), (4, 7), (18, 18)]
    [(1, 2, 4), (5, 7, 18)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-aprendizaje/2022/manual-de-clases-institucional-marzo-2022#art:1: number in the
--   line, outer and inner list
theorem par_jump_2fa9451b3656 : JumpDefect [(1, 2), (5, 7), (19, 19)]
    [(1, 2, 5), (4, 7, 19)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-aprendizaje/2022/manual-de-clases-institucional-marzo-2022#art:1: number in the
--   line, outer and inner list
theorem par_jump_1241e0133a89 : JumpDefect [(1, 2), (5, 7), (20, 20)]
    [(1, 2, 5), (4, 7, 20)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-aprendizaje/2022/manual-de-clases-institucional-marzo-2022#art:1: outer and
--   inner list
theorem par_jump_e63b0b2071a0 : JumpDefect [(1, 6), (22, 22)]
    [(5, 6, 22)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-aprendizaje/2022/manual-de-clases-institucional-marzo-2022#art:1: number in the
--   line, outer and inner list
theorem par_jump_a2f9b496ab3e : JumpDefect [(1, 2), (4, 7), (23, 23)]
    [(1, 2, 4), (5, 7, 23)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-aprendizaje/2022/manual-de-clases-institucional-marzo-2022#art:1: number in the
--   line, outer and inner list
theorem par_jump_d55b56b0c710 : JumpDefect [(1, 2), (4, 7), (24, 24)]
    [(1, 2, 4), (5, 7, 24)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-aprendizaje/2022/manual-de-clases-institucional-marzo-2022#art:1: number in the
--   line, outer and inner list
theorem par_jump_51f392deb8e8 : JumpDefect [(1, 2), (4, 7), (25, 25)]
    [(1, 2, 4), (5, 7, 25)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-aprendizaje/2022/manual-de-clases-institucional-marzo-2022#art:1: number in the
--   line, outer and inner list
theorem par_jump_030369ac99cc : JumpDefect [(1, 2), (4, 7), (26, 26)]
    [(1, 2, 4), (5, 7, 26)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-aprendizaje/2022/manual-de-clases-institucional-marzo-2022#art:1: number in the
--   line, outer and inner list
theorem par_jump_6c53ebef619d : JumpDefect [(1, 2), (5, 7), (27, 27)]
    [(1, 2, 5), (4, 7, 27)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-aprendizaje/2022/manual-de-clases-institucional-marzo-2022#art:1: number in the
--   line, outer and inner list
theorem par_jump_93555544577a : JumpDefect [(1, 2), (5, 7), (28, 28)]
    [(1, 2, 5), (4, 7, 28)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-aprendizaje/2022/manual-de-clases-institucional-marzo-2022#art:1: number in the
--   line, outer and inner list
theorem par_jump_842f2d183beb : JumpDefect [(1, 2), (5, 7), (29, 29)]
    [(1, 2, 5), (4, 7, 29)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-aprendizaje/2022/manual-de-clases-institucional-marzo-2022#art:1: number in the
--   line, outer and inner list
theorem par_jump_93a5230e030d : JumpDefect [(1, 2), (5, 7), (30, 30)]
    [(1, 2, 5), (4, 7, 30)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-aprendizaje/2022/manual-de-clases-institucional-marzo-2022#art:1: number in the
--   line, outer and inner list
theorem par_jump_b39b11419fa7 : JumpDefect [(1, 2), (5, 7), (31, 31)]
    [(1, 2, 5), (4, 7, 31)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-aprendizaje/2022/manual-de-clases-institucional-marzo-2022#art:1: number in the
--   line, outer and inner list
theorem par_jump_48d17d83ff47 : JumpDefect [(1, 2), (5, 7), (32, 32)]
    [(1, 2, 5), (4, 7, 32)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-aprendizaje/2022/manual-de-clases-institucional-marzo-2022#art:1: number in the
--   line, outer and inner list
theorem par_jump_afae42acca09 : JumpDefect [(1, 2), (5, 7), (34, 34)]
    [(1, 2, 5), (4, 7, 34)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-aprendizaje/2022/manual-de-clases-institucional-marzo-2022#art:1: number in the
--   line, outer and inner list
theorem par_jump_2067ecae2145 : JumpDefect [(1, 2), (5, 7), (35, 35)]
    [(1, 2, 5), (4, 7, 35)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-aprendizaje/2022/manual-de-clases-institucional-marzo-2022#art:1: number in the
--   line, outer and inner list
theorem par_jump_39a139bd6a64 : JumpDefect [(1, 2), (5, 7), (36, 36)]
    [(1, 2, 5), (4, 7, 36)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-aprendizaje/2022/manual-de-clases-institucional-marzo-2022#art:1: number in the
--   line, outer and inner list
theorem par_jump_bf0b0ddbba6a : JumpDefect [(1, 2), (5, 7), (37, 37)]
    [(1, 2, 5), (4, 7, 37)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-aprendizaje/2022/manual-de-clases-institucional-marzo-2022#art:1: number in the
--   line, outer and inner list
theorem par_jump_fb598f6565dc : JumpDefect [(1, 2), (5, 7), (38, 38)]
    [(1, 2, 5), (4, 7, 38)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-aprendizaje/2023/reglamento-para-personas-estudiantes-en-los-servicios-de-cap#art:4:
--   number in the line
theorem par_jump_160ea8f4c149 : JumpDefect [(1, 5), (7, 44), (46, 60)]
    [(4, 5, 7), (42, 44, 46)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-aprendizaje/2024/reglamento-autonomo-de-servicio-del-instituto-nacional-de-ap#art:54:
--   number in the line
theorem par_jump_e5cf2ecaa595 : JumpDefect [(1, 23), (29, 34)]
    [(22, 23, 29)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-fomento-cooperativo/2008/reglamento-para-el-programa-de-mejoramiento-administrativo-f#art:1:
--   number in the line
theorem par_jump_6e13e2910559 : JumpDefect [(1, 2), (4, 6), (8, 11)]
    [(1, 2, 4), (4, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-fomento-cooperativo/2024/procedimiento-financiero-contable-y-cobro-administrativo-de#art:1:
--   not an item number
theorem par_jump_07ccd0c27791 : JumpDefect [(1, 8), (33, 33)]
    [(7, 8, 33)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-fomento-cooperativo/2024/procedimiento-financiero-contable-y-cobro-administrativo-de#art:1:
--   number in the line
theorem par_jump_0989c09bbb27 : JumpDefect [(1, 33), (35, 39)]
    [(32, 33, 35)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-vivienda-y-urbanismo/2017/manual-de-planes-reguladores-como-instrumento-de-ordenamient#art:1:
--   number in the line (+ 1 more, also read wrongly)
theorem par_jump_76ef902370e3 : JumpDefect [(1, 4), (28, 28)]
    [(3, 4, 28)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-vivienda-y-urbanismo/2018/reglamento-de-construcciones-del-instituto-nacional-de-vivie#art:3:
--   number in the line
theorem par_jump_9a0f092068c5 : JumpDefect [(1, 63), (65, 86), (88, 99), (101, 135), (137, 174), (176, 181), (183, 196)]
    [(62, 63, 65), (84, 86, 88), (96, 99, 101), (131, 135, 137), (169, 174, 176), (175, 181, 183)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/instituto-nacional-de-vivienda-y-urbanismo/2018/reglamento-de-construcciones-del-instituto-nacional-de-vivie#art:447:
--   number in the line
theorem par_jump_7f06b17708e0 : JumpDefect [(1, 9), (21, 21)]
    [(8, 9, 21)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/junta-de-administracion-portuaria-y-de-desarrollo/2025/reglamento-de-operaciones-portuarias#art:1:
--   number in the line
theorem par_jump_40fd83b40802 : JumpDefect [(1, 17), (19, 21), (24, 39), (41, 62), (65, 65), (70, 79)]
    [(16, 17, 19), (19, 21, 24), (35, 39, 41), (57, 62, 65), (58, 65, 70)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/junta-de-proteccion-social/2020/manual-de-criterios-para-la-distribucion-de-recursos-de-la-l#art:1:
--   outer and inner list
theorem par_jump_74a344f431f7 : JumpDefect [(1, 3), (11, 12)]
    [(2, 3, 11)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/junta-de-proteccion-social/2020/manual-de-criterios-para-la-distribucion-de-recursos-de-la-l#art:2:
--   number in the line
theorem par_jump_80831153211a : JumpDefect [(1, 5), (7, 7), (9, 12)]
    [(4, 5, 7), (5, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/patronato-nacional-de-la-infancia/2007/manual-de-funciones-y-procedimientos-archivos-de-gestion#art:2:
--   number in the line
theorem par_jump_370ade0dd62f : JumpDefect [(2, 6), (9, 11)]
    [(4, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/patronato-nacional-de-la-infancia/2018/reglamento-para-la-prevencion-denuncia-y-sancion-del-hostiga#art:10:
--   number in the line
theorem par_jump_2be036b330a5 : JumpDefect [(1, 9), (11, 22)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/patronato-nacional-de-la-infancia/2022/reglamento-de-reclutamiento-seleccion-y-nombramientos-por-co-2022-11-07#art:24:
--   number in the line (+ 4 more, also read wrongly)
theorem par_jump_e940d1601684 : JumpDefect [(1, 9), (11, 11), (13, 14)]
    [(8, 9, 11), (9, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/patronato-nacional-de-la-infancia/2025/reglamento-autonomo-de-trabajo-del-patronato-nacional-de-la#art:57:
--   number in the line (+ 1 more, also read wrongly)
theorem par_jump_20848b160b37 : JumpDefect [(1, 9), (12, 12)]
    [(8, 9, 12)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/promotora-de-comercio-exterior/2018/reforma-integral-reglamento-para-el-uso-de-la-marca-pais-de#art:1:
--   number in the line
theorem par_jump_2c5bc48f7cb6 : JumpDefect [(1, 1), (4, 8)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/promotora-de-comercio-exterior/2021/reforma-integral-manual-de-auditorias-de-procomer-para-las-e#art:1:
--   number in the line (+ 1 more, also read wrongly)
theorem par_jump_9141cdbf4e5f : JumpDefect [(1, 8), (10, 11)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/refinadora-costarricense-de-petroleo/2022/reglamento-de-junta-directiva-de-la-refinadora-costarricense#art:4:
--   number in the line
theorem par_jump_92778840f621 : JumpDefect [(1, 6), (8, 17)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/sistema-nacional-de-areas-de-conservacion/2024/protocolo-de-actuacion-conjunta-entre-los-diferentes-cuerpos#art:1:
--   number in the line
theorem par_jump_4ee7d810ea41 : JumpDefect [(1, 1), (3, 4), (7, 17)]
    [(0, 1, 3), (2, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-nacional/2015/reforma-politicas-de-admision-de-la-universidad-nacional#art:1: number in
--   the line
theorem par_jump_fbb7181b7408 : JumpDefect [(1, 10), (13, 16)]
    [(9, 10, 13)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 6 more, also read wrongly)
theorem par_jump_2251dad7565f : JumpDefect [(1, 56), (58, 59)]
    [(55, 56, 58)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_b51cdb0469ca : JumpDefect [(1, 14), (16, 55), (57, 96), (98, 103), (105, 113)]
    [(13, 14, 16), (53, 55, 57), (93, 96, 98), (99, 103, 105)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_61b4bbc43883 : JumpDefect [(1, 8), (10, 31)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_d40856b13aa5 : JumpDefect [(1, 26), (28, 34)]
    [(25, 26, 28)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_f832d1e96b0a : JumpDefect [(1, 12), (14, 14)]
    [(11, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_dabe8a922804 : JumpDefect [(1, 17), (19, 59), (61, 72)]
    [(16, 17, 19), (57, 59, 61)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_b43743f9a697 : JumpDefect [(1, 13), (15, 29)]
    [(12, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_26cb96ae9dd5 : JumpDefect [(1, 86), (88, 120)]
    [(85, 86, 88)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 25 more, also read wrongly)
theorem par_jump_6344dd53905a : JumpDefect [(1, 46), (48, 49)]
    [(45, 46, 48)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_c0a7d850fd03 : JumpDefect [(1, 12), (14, 54), (56, 62)]
    [(11, 12, 14), (52, 54, 56)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 13 more, also read wrongly)
theorem par_jump_7b7aa162ae52 : JumpDefect [(1, 25), (27, 27)]
    [(24, 25, 27)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_6e31e910e0ac : JumpDefect [(1, 22), (24, 94)]
    [(21, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_da79226e71c7 : JumpDefect [(1, 13), (15, 21)]
    [(12, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_5f4b72f10a9c : JumpDefect [(1, 29), (31, 73), (75, 83)]
    [(28, 29, 31), (71, 73, 75)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_c59f9e6c6d1e : JumpDefect [(1, 50), (52, 107)]
    [(49, 50, 52)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_431c465441d9 : JumpDefect [(1, 19), (21, 35)]
    [(18, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_542ae4851def : JumpDefect [(1, 14), (16, 58)]
    [(13, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_e4e0713dd646 : JumpDefect [(1, 32), (34, 98)]
    [(31, 32, 34)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_7c646d6fe289 : JumpDefect [(1, 6), (8, 26)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_85b1831048db : JumpDefect [(1, 39), (41, 83), (85, 89)]
    [(38, 39, 41), (81, 83, 85)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_7340e9321d27 : JumpDefect [(1, 13), (15, 35), (37, 45)]
    [(12, 13, 15), (33, 35, 37)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_1d1959b04c81 : JumpDefect [(1, 19), (21, 38)]
    [(18, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_f62993e64e83 : JumpDefect [(1, 11), (13, 51)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_99c1e658bd45 : JumpDefect [(1, 44), (46, 83), (85, 148)]
    [(43, 44, 46), (81, 83, 85)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_7b0b4a8e7276 : JumpDefect [(1, 16), (18, 53)]
    [(15, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_b582d3fb5a9d : JumpDefect [(1, 45), (47, 69)]
    [(44, 45, 47)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_221491531ffe : JumpDefect [(1, 16), (18, 58), (60, 96), (98, 132)]
    [(15, 16, 18), (56, 58, 60), (93, 96, 98)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 10 more, also read wrongly)
theorem par_jump_1a5810ba05c5 : JumpDefect [(1, 55), (57, 91), (93, 114)]
    [(54, 55, 57), (89, 91, 93)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 10 more, also read wrongly)
theorem par_jump_d69c5ea41aba : JumpDefect [(1, 10), (12, 33)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_3a67e21a709c : JumpDefect [(1, 20), (22, 23)]
    [(19, 20, 22)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_78bce1b12d39 : JumpDefect [(1, 54), (56, 61), (63, 65)]
    [(53, 54, 56), (59, 61, 63)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 3 more, also read wrongly)
theorem par_jump_a66006d48539 : JumpDefect [(1, 9), (11, 25)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 3 more, also read wrongly)
theorem par_jump_ed61a7a6ffd7 : JumpDefect [(1, 23), (25, 53)]
    [(22, 23, 25)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 3 more, also read wrongly)
theorem par_jump_ba1fcc4fe927 : JumpDefect [(1, 9), (12, 23)]
    [(8, 9, 12)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 3 more, also read wrongly)
theorem par_jump_4d4d7919871e : JumpDefect [(1, 16), (18, 36)]
    [(15, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 3 more, also read wrongly)
theorem par_jump_b6a5d804b147 : JumpDefect [(1, 15), (31, 65)]
    [(14, 15, 31)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 3 more, also read wrongly)
theorem par_jump_c8af2bb152a2 : JumpDefect [(1, 8), (75, 80)]
    [(7, 8, 75)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 15 more, also read wrongly)
theorem par_jump_663d7d23484e : JumpDefect [(1, 9), (51, 51)]
    [(8, 9, 51)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_c30c9e0258a0 : JumpDefect [(1, 8), (16, 16)]
    [(7, 8, 16)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 15 more, also read wrongly)
theorem par_jump_b6d8b412ef7d : JumpDefect [(1, 9), (14, 15)]
    [(8, 9, 14)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 15 more, also read wrongly)
theorem par_jump_5c8be369cefd : JumpDefect [(1, 9), (32, 34)]
    [(8, 9, 32)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 3 more, also read wrongly)
theorem par_jump_57c2932a9865 : JumpDefect [(1, 25), (27, 40), (43, 43)]
    [(24, 25, 27), (38, 40, 43)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 3 more, also read wrongly)
theorem par_jump_24cb569c4a7f : JumpDefect [(1, 23), (26, 70), (72, 137), (139, 160)]
    [(22, 23, 26), (67, 70, 72), (133, 137, 139)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 3 more, also read wrongly)
theorem par_jump_6fb739e19f2f : JumpDefect [(1, 4), (6, 9), (11, 11), (54, 54), (63, 64)]
    [(3, 4, 6), (7, 9, 11), (8, 11, 54), (9, 54, 63)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 11 more, also read wrongly)
theorem par_jump_53429d5738a9 : JumpDefect [(1, 9), (11, 11), (31, 31), (34, 34), (43, 44)]
    [(8, 9, 11), (9, 11, 31), (10, 31, 34), (11, 34, 43)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 6 more, also read wrongly)
theorem par_jump_43fb99799616 : JumpDefect [(1, 50), (52, 65)]
    [(49, 50, 52)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 6 more, also read wrongly)
theorem par_jump_339309d40f33 : JumpDefect [(1, 23), (25, 51)]
    [(22, 23, 25)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 6 more, also read wrongly)
theorem par_jump_a1e4a7a96035 : JumpDefect [(1, 13), (15, 17)]
    [(12, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 6 more, also read wrongly)
theorem par_jump_5f7585adc38e : JumpDefect [(1, 34), (36, 36)]
    [(33, 34, 36)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_e1156ab05901 : JumpDefect [(1, 9), (11, 17)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_2196edcee6e9 : JumpDefect [(1, 13), (15, 32)]
    [(12, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_f3f788baf02b : JumpDefect [(1, 29), (31, 36)]
    [(28, 29, 31)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_63f3fa5bd874 : JumpDefect [(1, 9), (11, 52)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_6c855c838ff8 : JumpDefect [(1, 43), (45, 56)]
    [(42, 43, 45)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 13 more, also read wrongly)
theorem par_jump_7220f272aa78 : JumpDefect [(1, 27), (29, 31)]
    [(26, 27, 29)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 18 more, also read wrongly)
theorem par_jump_a6d50d67c174 : JumpDefect [(1, 25), (27, 39)]
    [(24, 25, 27)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_8e1f96cb1ad4 : JumpDefect [(1, 12), (14, 43)]
    [(11, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_75596d73e755 : JumpDefect [(1, 12), (14, 20)]
    [(11, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_267d9f5775d7 : JumpDefect [(1, 26), (28, 74)]
    [(25, 26, 28)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_625ccecd8d77 : JumpDefect [(1, 23), (25, 26)]
    [(22, 23, 25)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_2cfac2617570 : JumpDefect [(1, 7), (9, 13), (15, 24)]
    [(6, 7, 9), (11, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_3de7464a7c1d : JumpDefect [(1, 13), (15, 98)]
    [(12, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_73613fd26531 : JumpDefect [(1, 11), (13, 56)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_a7ba61c8dc67 : JumpDefect [(1, 20), (22, 42), (44, 47)]
    [(19, 20, 22), (40, 42, 44)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_eae63985de18 : JumpDefect [(1, 17), (19, 27)]
    [(16, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_cfd5a66c0cd6 : JumpDefect [(1, 14), (17, 18)]
    [(13, 14, 17)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 14 more, also read wrongly)
theorem par_jump_c3cff6944127 : JumpDefect [(1, 22), (24, 33)]
    [(21, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_1ce88c6fd7f9 : JumpDefect [(1, 26), (28, 43)]
    [(25, 26, 28)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_39667a74694a : JumpDefect [(1, 14), (16, 54), (56, 92), (94, 141)]
    [(13, 14, 16), (52, 54, 56), (89, 92, 94)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_f841b887bdab : JumpDefect [(1, 15), (17, 58), (60, 63)]
    [(14, 15, 17), (56, 58, 60)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_70f05719cc68 : JumpDefect [(1, 24), (26, 29)]
    [(23, 24, 26)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 4 more, also read wrongly)
theorem par_jump_4501327ca012 : JumpDefect [(1, 25), (27, 32)]
    [(24, 25, 27)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 4 more, also read wrongly)
theorem par_jump_b4e12003353c : JumpDefect [(1, 41), (43, 43)]
    [(40, 41, 43)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 4 more, also read wrongly)
theorem par_jump_e7cdfefb2915 : JumpDefect [(1, 27), (29, 35)]
    [(26, 27, 29)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 1 more, also read wrongly)
theorem par_jump_56ed84a1ba1f : JumpDefect [(1, 9), (11, 32)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 1 more, also read wrongly)
theorem par_jump_268e96a345c5 : JumpDefect [(1, 20), (22, 67), (69, 78)]
    [(19, 20, 22), (65, 67, 69)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 1 more, also read wrongly)
theorem par_jump_671874462141 : JumpDefect [(1, 41), (43, 49), (51, 54)]
    [(40, 41, 43), (47, 49, 51)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 1 more, also read wrongly)
theorem par_jump_d60d720efab7 : JumpDefect [(1, 22), (24, 24)]
    [(21, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 1 more, also read wrongly)
theorem par_jump_3f42ce85b3cf : JumpDefect [(1, 35), (37, 40)]
    [(34, 35, 37)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 1 more, also read wrongly)
theorem par_jump_ae836591c77f : JumpDefect [(1, 19), (22, 22)]
    [(18, 19, 22)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 4 more, also read wrongly)
theorem par_jump_a2f726883d61 : JumpDefect [(1, 34), (36, 54)]
    [(33, 34, 36)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 3 more, also read wrongly)
theorem par_jump_87a07796d403 : JumpDefect [(1, 22), (24, 60)]
    [(21, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 10 more, also read wrongly)
theorem par_jump_8cb7cbab970a : JumpDefect [(1, 23), (25, 25)]
    [(22, 23, 25)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_64bff44989f1 : JumpDefect [(1, 14), (16, 51)]
    [(13, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_63f52c30949c : JumpDefect [(1, 36), (39, 41)]
    [(35, 36, 39)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_13ccb895ce83 : JumpDefect [(1, 49), (52, 65)]
    [(48, 49, 52)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 7 more, also read wrongly)
theorem par_jump_e3bb5f617b9e : JumpDefect [(1, 66), (69, 98), (100, 121)]
    [(65, 66, 69), (95, 98, 100)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_1c8c7e0ffdd7 : JumpDefect [(1, 30), (32, 57)]
    [(29, 30, 32)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_d89cfde0de46 : JumpDefect [(1, 14), (16, 56), (58, 98), (100, 104)]
    [(13, 14, 16), (54, 56, 58), (95, 98, 100)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_24013e3a3f15 : JumpDefect [(1, 17), (19, 22)]
    [(16, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_8e2d3fabace1 : JumpDefect [(1, 11), (13, 29)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_606f78f10c33 : JumpDefect [(1, 44), (46, 83), (86, 99)]
    [(43, 44, 46), (81, 83, 86)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_a579137a584e : JumpDefect [(1, 25), (27, 63), (65, 90)]
    [(24, 25, 27), (61, 63, 65)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_50823331b41c : JumpDefect [(1, 14), (16, 53), (55, 56)]
    [(13, 14, 16), (51, 53, 55)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_7778d5b8ac6f : JumpDefect [(1, 9), (11, 54), (56, 85), (87, 98), (100, 149)]
    [(8, 9, 11), (52, 54, 56), (82, 85, 87), (94, 98, 100)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_99d7f0b36266 : JumpDefect [(1, 38), (40, 78), (80, 91)]
    [(37, 38, 40), (76, 78, 80)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 14 more, also read wrongly)
theorem par_jump_9ddd2b6fd99f : JumpDefect [(1, 28), (30, 36)]
    [(27, 28, 30)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 12 more, also read wrongly)
theorem par_jump_6bc73df896d7 : JumpDefect [(1, 33), (35, 38)]
    [(32, 33, 35)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/manual-de-atinencias-y-especialidades-docentes#art:1: number in the
--   line (+ 3 more, also read wrongly)
theorem par_jump_a410d76c799c : JumpDefect [(1, 10), (12, 16)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/reforma-integral-manual-de-atinencias-y-especialidades-docen-2022-12-08#art:1:
--   number in the line (+ 2 more, also read wrongly)
theorem par_jump_d2ad8d45b87b : JumpDefect [(1, 4), (9, 120)]
    [(3, 4, 9)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/reforma-integral-manual-de-atinencias-y-especialidades-docen-2022-12-08#art:1:
--   number in the line (+ 2 more, also read wrongly)
theorem par_jump_12b47de9fe34 : JumpDefect [(1, 2), (4, 5), (10, 24)]
    [(1, 2, 4), (3, 5, 10)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/reforma-integral-manual-de-atinencias-y-especialidades-docen-2022-12-08#art:1:
--   number in the line (+ 2 more, also read wrongly)
theorem par_jump_2b9c1cc69e58 : JumpDefect [(1, 9), (11, 12), (18, 19), (21, 23), (25, 27)]
    [(8, 9, 11), (10, 12, 18), (12, 19, 21), (15, 23, 25)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/reforma-integral-manual-de-atinencias-y-especialidades-docen-2022-12-08#art:1:
--   number in the line (+ 1 more, also read wrongly)
theorem par_jump_6b9e74241aea : JumpDefect [(1, 1), (3, 4), (6, 7)]
    [(0, 1, 3), (2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/reforma-integral-manual-de-atinencias-y-especialidades-docen-2022-12-08#art:1:
--   number in the line (+ 1 more, also read wrongly)
theorem par_jump_97d17868150a : JumpDefect [(1, 2), (4, 4), (6, 7), (9, 9), (12, 14), (17, 17), (19, 20), (22, 24), (26, 26), (28, 29), (31, 31), (34, 36), (38, 38), (40, 40), (42, 42), (44, 44), (46, 47), (50, 51), (54, 54), (56, 56), (58, 58), (60, 61), (63, 65)]
    [(1, 2, 4), (2, 4, 6), (4, 7, 9), (5, 9, 12), (8, 14, 17), (9, 17, 19), (11, 20, 22), (14, 24, 26), (15, 26, 28), (17, 29, 31), (18, 31, 34), (21, 36, 38), (22, 38, 40), (23, 40, 42), (24, 42, 44), (25, 44, 46), (27, 47, 50), (29, 51, 54), (30, 54, 56), (31, 56, 58), (32, 58, 60), (34, 61, 63)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/reforma-integral-manual-de-atinencias-y-especialidades-docen-2022-12-08#art:1:
--   number in the line (+ 1 more, also read wrongly)
theorem par_jump_ee973652d3aa : JumpDefect [(1, 1), (3, 3), (6, 6), (8, 8), (10, 10), (12, 12)]
    [(0, 1, 3), (1, 3, 6), (2, 6, 8), (3, 8, 10), (4, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/reforma-integral-manual-de-atinencias-y-especialidades-docen-2022-12-08#art:1:
--   number in the line (+ 1 more, also read wrongly)
theorem par_jump_667f6ff871ae : JumpDefect [(1, 1), (3, 4), (7, 9), (11, 11), (13, 14), (16, 16), (18, 18), (20, 21), (23, 23), (25, 26), (28, 28), (30, 30)]
    [(0, 1, 3), (2, 4, 7), (5, 9, 11), (6, 11, 13), (8, 14, 16), (9, 16, 18), (10, 18, 20), (12, 21, 23), (13, 23, 25), (15, 26, 28), (16, 28, 30)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/reforma-integral-manual-de-atinencias-y-especialidades-docen-2022-12-08#art:1:
--   number in the line (+ 1 more, also read wrongly)
theorem par_jump_b0154d9b14a1 : JumpDefect [(1, 1), (4, 7), (9, 9), (11, 11), (13, 13), (15, 16)]
    [(0, 1, 4), (4, 7, 9), (5, 9, 11), (6, 11, 13), (7, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/reforma-integral-manual-de-atinencias-y-especialidades-docen-2022-12-08#art:1:
--   number in the line (+ 11 more, also read wrongly)
theorem par_jump_6735e4be1c4d : JumpDefect [(1, 8), (75, 77)]
    [(7, 8, 75)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/reforma-integral-manual-de-atinencias-y-especialidades-docen-2022-12-08#art:1:
--   number in the line (+ 1 more, also read wrongly)
theorem par_jump_c95467498bf1 : JumpDefect [(1, 2), (4, 5), (7, 9), (11, 11), (14, 14), (16, 16), (19, 19), (21, 22), (24, 26), (28, 28), (30, 31), (33, 33), (36, 38), (40, 42), (44, 44), (46, 46), (48, 49), (52, 53), (55, 56), (58, 59)]
    [(1, 2, 4), (3, 5, 7), (6, 9, 11), (7, 11, 14), (8, 14, 16), (9, 16, 19), (10, 19, 21), (12, 22, 24), (15, 26, 28), (16, 28, 30), (18, 31, 33), (19, 33, 36), (22, 38, 40), (25, 42, 44), (26, 44, 46), (27, 46, 48), (29, 49, 52), (31, 53, 55), (33, 56, 58)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/reforma-integral-manual-de-atinencias-y-especialidades-docen-2022-12-08#art:1:
--   number in the line (+ 1 more, also read wrongly)
theorem par_jump_2608dc4e8cef : JumpDefect [(1, 2), (4, 4), (6, 8), (10, 10), (12, 13), (16, 17), (19, 20), (22, 23), (25, 25)]
    [(1, 2, 4), (2, 4, 6), (5, 8, 10), (6, 10, 12), (8, 13, 16), (10, 17, 19), (12, 20, 22), (14, 23, 25)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/reforma-integral-manual-de-atinencias-y-especialidades-docen-2022-12-08#art:1:
--   number in the line (+ 1 more, also read wrongly)
theorem par_jump_f0c3f812568b : JumpDefect [(1, 1), (3, 3), (5, 6), (8, 9), (12, 12), (14, 14), (16, 16), (18, 18), (21, 24), (27, 27), (29, 29), (31, 31), (33, 33), (35, 35), (37, 37), (39, 41), (43, 43), (45, 45), (47, 47), (49, 49), (51, 51), (53, 57), (61, 63), (65, 68), (70, 71)]
    [(0, 1, 3), (1, 3, 5), (3, 6, 8), (5, 9, 12), (6, 12, 14), (7, 14, 16), (8, 16, 18), (9, 18, 21), (13, 24, 27), (14, 27, 29), (15, 29, 31), (16, 31, 33), (17, 33, 35), (18, 35, 37), (19, 37, 39), (22, 41, 43), (23, 43, 45), (24, 45, 47), (25, 47, 49), (26, 49, 51), (27, 51, 53), (32, 57, 61), (35, 63, 65), (39, 68, 70)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/reforma-integral-manual-de-atinencias-y-especialidades-docen-2022-12-08#art:1:
--   number in the line (+ 1 more, also read wrongly)
theorem par_jump_5df8a68a161e : JumpDefect [(1, 1), (3, 3), (5, 5), (8, 9), (11, 11), (13, 14)]
    [(0, 1, 3), (1, 3, 5), (2, 5, 8), (4, 9, 11), (5, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/reforma-integral-manual-de-atinencias-y-especialidades-docen-2022-12-08#art:1:
--   number in the line (+ 1 more, also read wrongly)
theorem par_jump_87ad84d9754e : JumpDefect [(1, 1), (3, 3), (5, 5), (7, 8)]
    [(0, 1, 3), (1, 3, 5), (2, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/reforma-integral-manual-de-atinencias-y-especialidades-docen-2022-12-08#art:1:
--   number in the line (+ 1 more, also read wrongly)
theorem par_jump_90980df853aa : JumpDefect [(1, 2), (4, 5), (7, 7), (9, 9), (12, 12), (14, 14), (16, 17), (19, 19), (21, 22), (24, 25), (27, 27), (29, 31), (34, 38), (40, 40), (42, 43), (45, 45), (47, 49), (51, 52), (54, 55), (57, 58), (60, 60), (63, 64), (66, 69), (71, 71)]
    [(1, 2, 4), (3, 5, 7), (4, 7, 9), (5, 9, 12), (6, 12, 14), (7, 14, 16), (9, 17, 19), (10, 19, 21), (12, 22, 24), (14, 25, 27), (15, 27, 29), (18, 31, 34), (23, 38, 40), (24, 40, 42), (26, 43, 45), (27, 45, 47), (30, 49, 51), (32, 52, 54), (34, 55, 57), (36, 58, 60), (37, 60, 63), (39, 64, 66), (43, 69, 71)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/reforma-integral-manual-de-atinencias-y-especialidades-docen-2022-12-08#art:1:
--   number in the line (+ 1 more, also read wrongly)
theorem par_jump_776d1dd0976b : JumpDefect [(1, 6), (8, 8), (10, 10), (12, 12), (14, 15), (18, 18), (21, 21), (23, 24), (26, 26), (29, 31), (33, 33), (35, 36), (38, 38), (40, 40), (42, 43), (45, 47)]
    [(5, 6, 8), (6, 8, 10), (7, 10, 12), (8, 12, 14), (10, 15, 18), (11, 18, 21), (12, 21, 23), (14, 24, 26), (15, 26, 29), (18, 31, 33), (19, 33, 35), (21, 36, 38), (22, 38, 40), (23, 40, 42), (25, 43, 45)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/reforma-integral-manual-de-atinencias-y-especialidades-docen-2022-12-08#art:1:
--   number in the line (+ 1 more, also read wrongly)
theorem par_jump_f4a479087782 : JumpDefect [(1, 1), (3, 3), (5, 5), (7, 7), (9, 10), (12, 12), (14, 15), (17, 18), (20, 20), (23, 23), (25, 25), (28, 30), (32, 33), (36, 36), (38, 39), (42, 42)]
    [(0, 1, 3), (1, 3, 5), (2, 5, 7), (3, 7, 9), (5, 10, 12), (6, 12, 14), (8, 15, 17), (10, 18, 20), (11, 20, 23), (12, 23, 25), (13, 25, 28), (16, 30, 32), (18, 33, 36), (19, 36, 38), (21, 39, 42)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/reforma-integral-manual-de-atinencias-y-especialidades-docen-2022-12-08#art:1:
--   number in the line (+ 1 more, also read wrongly)
theorem par_jump_eb8b639e1bfb : JumpDefect [(1, 2), (4, 4), (6, 6), (8, 8), (12, 12), (14, 14), (16, 17), (19, 19)]
    [(1, 2, 4), (2, 4, 6), (3, 6, 8), (4, 8, 12), (5, 12, 14), (6, 14, 16), (8, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/reforma-integral-manual-de-atinencias-y-especialidades-docen-2022-12-08#art:1:
--   number in the line (+ 1 more, also read wrongly)
theorem par_jump_bd07cc4e9af5 : JumpDefect [(1, 2), (4, 4), (7, 8), (10, 10), (12, 13), (15, 16), (19, 19), (21, 21), (23, 23), (26, 27), (29, 29), (31, 31), (33, 34), (37, 38), (40, 40), (42, 42), (44, 44), (47, 47), (49, 49), (51, 52), (54, 54), (56, 57), (59, 60), (62, 63), (67, 69), (71, 71), (74, 78), (80, 81), (83, 83), (85, 85), (87, 87), (89, 89), (91, 91), (93, 96), (99, 100), (102, 104), (108, 108), (110, 111), (114, 114), (116, 118), (120, 120), (122, 122), (124, 124), (126, 126), (128, 129), (131, 132), (134, 134), (137, 137), (139, 141), (143, 144), (146, 149)]
    [(1, 2, 4), (2, 4, 7), (4, 8, 10), (5, 10, 12), (7, 13, 15), (9, 16, 19), (10, 19, 21), (11, 21, 23), (12, 23, 26), (14, 27, 29), (15, 29, 31), (16, 31, 33), (18, 34, 37), (20, 38, 40), (21, 40, 42), (22, 42, 44), (23, 44, 47), (24, 47, 49), (25, 49, 51), (27, 52, 54), (28, 54, 56), (30, 57, 59), (32, 60, 62), (34, 63, 67), (37, 69, 71), (38, 71, 74), (43, 78, 80), (45, 81, 83), (46, 83, 85), (47, 85, 87), (48, 87, 89), (49, 89, 91), (50, 91, 93), (54, 96, 99), (56, 100, 102), (59, 104, 108), (60, 108, 110), (62, 111, 114), (63, 114, 116), (66, 118, 120), (67, 120, 122), (68, 122, 124), (69, 124, 126), (70, 126, 128), (72, 129, 131), (74, 132, 134), (75, 134, 137), (76, 137, 139), (79, 141, 143), (81, 144, 146)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/reforma-integral-manual-de-atinencias-y-especialidades-docen-2022-12-08#art:1:
--   number in the line (+ 1 more, also read wrongly)
theorem par_jump_46299b78170d : JumpDefect [(1, 2), (10, 12)]
    [(1, 2, 10)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/reforma-integral-manual-de-atinencias-y-especialidades-docen-2022-12-08#art:1:
--   number in the line (+ 1 more, also read wrongly)
theorem par_jump_15eb386ee086 : JumpDefect [(1, 2), (6, 6), (10, 18)]
    [(1, 2, 6), (2, 6, 10)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/reforma-integral-manual-de-atinencias-y-especialidades-docen-2022-12-08#art:1:
--   number in the line (+ 1 more, also read wrongly)
theorem par_jump_3f2a8f0568bf : JumpDefect [(1, 1), (3, 3), (10, 17)]
    [(0, 1, 3), (1, 3, 10)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/reforma-integral-manual-de-atinencias-y-especialidades-docen-2022-12-08#art:1:
--   number in the line (+ 1 more, also read wrongly)
theorem par_jump_5b23ce134b24 : JumpDefect [(1, 1), (3, 3), (6, 7), (10, 14)]
    [(0, 1, 3), (1, 3, 6), (3, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2022/reforma-integral-manual-de-atinencias-y-especialidades-docen-2022-12-08#art:1:
--   number in the line (+ 1 more, also read wrongly)
theorem par_jump_b5f850581246 : JumpDefect [(1, 1), (7, 7), (10, 14)]
    [(0, 1, 7), (1, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2023/reforma-integral-manual-de-atinencias-y-especialidades-docen#art:1:
--   number in the line
theorem par_jump_18029d004198 : JumpDefect [(1, 2), (5, 5), (7, 8), (11, 11), (13, 14), (16, 16)]
    [(1, 2, 5), (2, 5, 7), (4, 8, 11), (5, 11, 13), (7, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2023/reforma-integral-manual-de-atinencias-y-especialidades-docen-2023-05-25#art:1:
--   number in the line (+ 8 more, also read wrongly)
theorem par_jump_4ebc97a1c94d : JumpDefect [(1, 18), (20, 25)]
    [(17, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2023/reforma-integral-manual-de-atinencias-y-especialidades-docen-2023-05-25#art:1:
--   number in the line (+ 8 more, also read wrongly)
theorem par_jump_30d357306428 : JumpDefect [(1, 33), (35, 53)]
    [(32, 33, 35)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2023/reforma-integral-manual-de-atinencias-y-especialidades-docen-2023-05-25#art:1:
--   number in the line (+ 8 more, also read wrongly)
theorem par_jump_d2c038643856 : JumpDefect [(1, 14), (16, 34)]
    [(13, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2023/reforma-integral-manual-de-atinencias-y-especialidades-docen-2023-05-25#art:1:
--   number in the line (+ 5 more, also read wrongly)
theorem par_jump_b5653af9d8b8 : JumpDefect [(1, 21), (23, 59)]
    [(20, 21, 23)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2023/reforma-integral-manual-de-atinencias-y-especialidades-docen-2023-05-25#art:1:
--   number in the line (+ 5 more, also read wrongly)
theorem par_jump_a7cf78872f65 : JumpDefect [(1, 45), (47, 58)]
    [(44, 45, 47)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2023/reforma-integral-manual-de-atinencias-y-especialidades-docen-2023-05-25#art:1:
--   number in the line (+ 3 more, also read wrongly)
theorem par_jump_065ec994529f : JumpDefect [(1, 10), (12, 26)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2023/reforma-integral-manual-de-atinencias-y-especialidades-docen-2023-05-25#art:1:
--   number in the line (+ 6 more, also read wrongly)
theorem par_jump_cfabda169782 : JumpDefect [(1, 34), (36, 51)]
    [(33, 34, 36)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2023/reforma-integral-manual-de-atinencias-y-especialidades-docen-2023-05-25#art:1:
--   number in the line (+ 4 more, also read wrongly)
theorem par_jump_2a9b6819332e : JumpDefect [(1, 66), (69, 121)]
    [(65, 66, 69)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2023/reforma-integral-manual-de-atinencias-y-especialidades-docen-2023-07-13#art:1:
--   number in the line (+ 1 more, also read wrongly)
theorem par_jump_76ffd61939c0 : JumpDefect [(1, 13), (15, 26)]
    [(12, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2023/reforma-integral-manual-de-atinencias-y-especialidades-docen-2023-07-13#art:1:
--   number in the line (+ 3 more, also read wrongly)
theorem par_jump_fa83cd897f6b : JumpDefect [(1, 22), (24, 56)]
    [(21, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2023/reforma-integral-manual-de-atinencias-y-especialidades-docen-2023-07-13#art:1:
--   number in the line (+ 2 more, also read wrongly)
theorem par_jump_24b271a1e472 : JumpDefect [(1, 41), (43, 45)]
    [(40, 41, 43)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2023/reforma-integral-manual-de-atinencias-y-especialidades-docen-2023-07-13#art:1:
--   number in the line (+ 2 more, also read wrongly)
theorem par_jump_9c380033b733 : JumpDefect [(1, 11), (13, 20)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2023/reforma-integral-manual-de-atinencias-y-especialidades-docen-2023-09-28#art:1:
--   number in the line (+ 1 more, also read wrongly)
theorem par_jump_9b6dba7ff5cb : JumpDefect [(1, 51), (53, 91), (93, 111)]
    [(50, 51, 53), (89, 91, 93)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2023/reforma-integral-manual-de-atinencias-y-especialidades-docen-2023-09-28#art:1:
--   number in the line (+ 1 more, also read wrongly)
theorem par_jump_096407fa037a : JumpDefect [(1, 11), (13, 25), (27, 27)]
    [(10, 11, 13), (23, 25, 27)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2023/reforma-integral-reglamento-organico-de-la-universidad-tecni-2023-11-23#art:1:
--   number in the line (+ 1 more, also read wrongly)
theorem par_jump_a6075cfe9cc8 : JumpDefect [(1, 20), (22, 22), (24, 27)]
    [(19, 20, 22), (20, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2023/reforma-integral-reglamento-organico-de-la-universidad-tecni-2023-11-23#art:1:
--   number in the line (+ 1 more, also read wrongly)
theorem par_jump_9a37881c4a67 : JumpDefect [(1, 11), (13, 19)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2023/reforma-integral-reglamento-organico-de-la-universidad-tecni-2023-11-23#art:1:
--   number in the line
theorem par_jump_e05ba71676d0 : JumpDefect [(1, 1), (3, 5), (7, 12)]
    [(0, 1, 3), (3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2024/reforma-integral-manual-de-atinencias-y-especialidades-docen-2024-01-25#art:1:
--   number in the line (+ 1 more, also read wrongly)
theorem par_jump_50675dd16f7f : JumpDefect [(1, 3), (6, 7), (10, 14)]
    [(2, 3, 6), (4, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2024/reforma-integral-manual-de-atinencias-y-especialidades-docen-2024-12-06#art:1:
--   number in the line
theorem par_jump_9603d20b7480 : JumpDefect [(1, 137), (139, 160)]
    [(136, 137, 139)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2024/reforma-integral-manual-de-atinencias-y-especialidades-docen-2024-12-06#art:1:
--   number in the line (+ 2 more, also read wrongly)
theorem par_jump_b74545f1137c : JumpDefect [(1, 9), (11, 31)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2024/reforma-integral-manual-de-atinencias-y-especialidades-docen-2024-12-06#art:1:
--   number in the line (+ 2 more, also read wrongly)
theorem par_jump_d9b786cc4630 : JumpDefect [(1, 21), (23, 68), (70, 78)]
    [(20, 21, 23), (66, 68, 70)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2024/reforma-integral-manual-de-atinencias-y-especialidades-docen-2024-12-06#art:1:
--   number in the line (+ 2 more, also read wrongly)
theorem par_jump_ea89d2c2f480 : JumpDefect [(1, 49), (51, 54)]
    [(48, 49, 51)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2024/reforma-integral-manual-de-atinencias-y-especialidades-docen-2024-12-06#art:1:
--   number in the line (+ 2 more, also read wrongly)
theorem par_jump_cf8104366c56 : JumpDefect [(1, 23), (25, 33)]
    [(22, 23, 25)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2024/reforma-integral-manual-de-atinencias-y-especialidades-docen-2024-12-06#art:1:
--   number in the line (+ 2 more, also read wrongly)
theorem par_jump_6ab78a6bb878 : JumpDefect [(1, 36), (38, 40)]
    [(35, 36, 38)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2024/reforma-integral-manual-de-atinencias-y-especialidades-docen-2024-12-06#art:1:
--   number in the line
theorem par_jump_cc2d0e85835c : JumpDefect [(1, 22), (24, 40), (42, 60)]
    [(21, 22, 24), (38, 40, 42)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2024/reforma-integral-manual-de-atinencias-y-especialidades-docen-2024-12-06#art:1:
--   number in the line
theorem par_jump_ff5278a1f121 : JumpDefect [(1, 15), (17, 46)]
    [(14, 15, 17)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2024/reforma-integral-reglamento-organico-de-la-universidad-tecni-2024-06-06#art:1:
--   number in the line
theorem par_jump_0a959a7bb678 : JumpDefect [(1, 22), (25, 27)]
    [(21, 22, 25)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2024/reforma-integral-reglamento-organico-de-la-universidad-tecni-2024-06-06#art:1:
--   number in the line
theorem par_jump_f4eb2fd515f7 : JumpDefect [(1, 7), (9, 10), (13, 19)]
    [(6, 7, 9), (8, 10, 13)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2024/reforma-integral-reglamento-organico-de-la-universidad-tecni-2024-06-06#art:1:
--   number in the line
theorem par_jump_d2fb53f7dd6b : JumpDefect [(1, 4), (7, 12)]
    [(3, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2024/reforma-integral-reglamento-organico-de-la-universidad-tecni-2024-06-06#art:1:
--   number in the line
theorem par_jump_800d0064e40f : JumpDefect [(1, 1), (4, 13)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2024/reforma-integral-reglamento-organico-de-la-universidad-tecni-2024-06-06#art:1:
--   items between
theorem par_jump_51b3896661ab : JumpDefect [(1, 5), (8, 13)]
    [(4, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- reglamentos/universidad-tecnica-nacional/2025/reforma-integral-reglamento-organico-de-la-universidad-tecni#art:1:
--   number in the line
theorem par_jump_afb749fd1c91 : JumpDefect [(1, 1), (3, 3), (5, 12)]
    [(0, 1, 3), (1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2000/192#art:1: number in the line
theorem par_jump_958ee59d81e9 : JumpDefect [(1, 20), (23, 32)]
    [(19, 20, 23)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2000/192#art:2: number in the line
theorem par_jump_4d614a4474d7 : JumpDefect [(1, 32), (34, 36)]
    [(31, 32, 34)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2003/3223#art:1: outer and inner list, number in the line
theorem par_jump_ab1b11782699 : JumpDefect [(1, 5), (19, 73), (75, 86)]
    [(4, 5, 19), (59, 73, 75)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2004/1284#art:1: outer and inner list
theorem par_jump_d5b41d9e7186 : JumpDefect [(2, 2), (10, 11)]
    [(0, 2, 10)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2005/203#art:1: another series
theorem par_jump_11f23e23a7cd : JumpDefect [(1, 1), (36, 36)]
    [(0, 1, 36)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2005/203#art:1: number in the line
theorem par_jump_4c0a2c550753 : JumpDefect [(1, 21), (23, 70)]
    [(20, 21, 23)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2005/203#art:1: number in the line
theorem par_jump_59a5572753f3 : JumpDefect [(1, 1), (3, 4), (6, 7), (9, 10), (12, 14), (19, 19), (21, 21), (23, 23), (25, 38)]
    [(0, 1, 3), (2, 4, 6), (4, 7, 9), (6, 10, 12), (9, 14, 19), (10, 19, 21), (11, 21, 23), (12, 23, 25)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2005/203#art:1: number in the line
theorem par_jump_8e62de1fd7f0 : JumpDefect [(1, 2), (4, 4), (6, 6), (8, 12)]
    [(1, 2, 4), (2, 4, 6), (3, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2005/203#art:1: number in the line
theorem par_jump_8f7e027c882e : JumpDefect [(1, 1), (5, 6), (8, 12)]
    [(0, 1, 5), (2, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2005/203#art:1: number in the line
theorem par_jump_c6cd803b40fd : JumpDefect [(1, 1), (3, 7), (9, 9)]
    [(0, 1, 3), (5, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2005/203#art:1: number in the line
theorem par_jump_3c95323c290b : JumpDefect [(1, 3), (6, 7), (9, 9), (11, 32)]
    [(2, 3, 6), (4, 7, 9), (5, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2005/203#art:1: number in the line
theorem par_jump_16d58b62b260 : JumpDefect [(1, 2), (5, 9), (11, 13)]
    [(1, 2, 5), (6, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2005/203#art:1: number in the line
theorem par_jump_efedbe75892a : JumpDefect [(1, 3), (5, 23), (25, 26)]
    [(2, 3, 5), (21, 23, 25)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2005/203#art:1: number in the line
theorem par_jump_7cb2e91c3a59 : JumpDefect [(1, 5), (7, 13), (16, 20), (22, 24), (26, 29)]
    [(4, 5, 7), (11, 13, 16), (16, 20, 22), (19, 24, 26)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2005/203#art:1: number in the line
theorem par_jump_214b3a969c95 : JumpDefect [(1, 6), (8, 15)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2005/3#art:1: number in the line
theorem par_jump_2254d05aecf3 : JumpDefect [(1, 22), (24, 31)]
    [(21, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2008/20-2008-11-06#art:19: number in the line
theorem par_jump_8be4a7f11187 : JumpDefect [(1, 24), (26, 30)]
    [(23, 24, 26)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2009/9-2009-07-23#art:1: number in the line
theorem par_jump_517c3137f7d5 : JumpDefect [(1, 1), (7, 137)]
    [(0, 1, 7)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2009/9-2009-07-23#art:1: another series
theorem par_jump_d2c3bd85d192 : JumpDefect [(1, 4), (64, 64)]
    [(3, 4, 64)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2009/9-2009-07-23#art:1: number in the line
theorem par_jump_6856d12adf56 : JumpDefect [(1, 29), (31, 42)]
    [(28, 29, 31)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2009/9-2009-07-23#art:1: number in the line
theorem par_jump_6a7d183ff59a : JumpDefect [(1, 9), (11, 45), (47, 58)]
    [(8, 9, 11), (43, 45, 47)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2009/9-2009-07-23#art:1: number in the line
theorem par_jump_0f51bdada56a : JumpDefect [(1, 51), (53, 87)]
    [(50, 51, 53)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2009/9-2009-07-23#art:1: number in the line
theorem par_jump_360ad3b39219 : JumpDefect [(1, 3), (5, 78)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2012/232#art:1: number in the line
theorem par_jump_88294c445692 : JumpDefect [(36, 36), (45, 45)]
    [(0, 36, 45)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2012/26#art:1: number in the line
theorem par_jump_23f3a77c96e1 : JumpDefect [(1, 37), (39, 46)]
    [(36, 37, 39)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2012/caso-artavia-murillo-y-otros-fecundacion-in-vitro#art:1: number in the line
theorem par_jump_70084923a12b : JumpDefect [(1, 74), (167, 170), (182, 185)]
    [(73, 74, 167), (77, 170, 182)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2014/64-2014-08-11#art:1~2: outer and inner list
theorem par_jump_fa5c9941c4a5 : JumpDefect [(1, 2), (103, 103)]
    [(1, 2, 103)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2014/64-2014-08-11#art:1~2: outer and inner list
theorem par_jump_eebe6186c585 : JumpDefect [(1, 2), (105, 105)]
    [(1, 2, 105)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2014/64-2014-08-11#art:1~2: outer and inner list
theorem par_jump_ecfe29a9d7b4 : JumpDefect [(1, 3), (107, 107)]
    [(2, 3, 107)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2014/64-2014-08-11#art:1~2: outer and inner list
theorem par_jump_c3813135ef8c : JumpDefect [(1, 1), (202, 202)]
    [(0, 1, 202)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2014/64-2014-08-11#art:1~2: outer and inner list
theorem par_jump_e69ac6b8ba5c : JumpDefect [(1, 1), (203, 203)]
    [(0, 1, 203)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2014/64-2014-08-11#art:1~2: outer and inner list
theorem par_jump_c737c1a6a953 : JumpDefect [(1, 8), (204, 204)]
    [(7, 8, 204)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2014/64-2014-08-11#art:1~2: outer and inner list
theorem par_jump_09b055052484 : JumpDefect [(1, 11), (206, 206)]
    [(10, 11, 206)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2014/64-2014-08-11#art:1~2: outer and inner list
theorem par_jump_156fe407a88b : JumpDefect [(1, 3), (207, 207)]
    [(2, 3, 207)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2014/64-2014-08-11#art:1~2: outer and inner list
theorem par_jump_7837ab10920f : JumpDefect [(1, 3), (208, 208)]
    [(2, 3, 208)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2014/64-2014-08-11#art:1~2: outer and inner list
theorem par_jump_f7d58b2de633 : JumpDefect [(1, 5), (209, 209)]
    [(4, 5, 209)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2014/64-2014-08-11#art:1~2: outer and inner list
theorem par_jump_961d8767406a : JumpDefect [(1, 1), (210, 210)]
    [(0, 1, 210)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2014/64-2014-08-11#art:1~2: outer and inner list
theorem par_jump_e01a81ccc201 : JumpDefect [(1, 4), (302, 302)]
    [(3, 4, 302)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2014/64-2014-08-11#art:1~2: outer and inner list
theorem par_jump_b000dbb4aaca : JumpDefect [(1, 1), (303, 303)]
    [(0, 1, 303)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2014/64-2014-08-11#art:1~2: outer and inner list
theorem par_jump_fdbb165a4c2f : JumpDefect [(1, 2), (304, 304)]
    [(1, 2, 304)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2014/64-2014-08-11#art:1~2: outer and inner list
theorem par_jump_3b01d2599a8c : JumpDefect [(1, 1), (306, 306)]
    [(0, 1, 306)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2014/64-2014-08-11#art:1~2: outer and inner list
theorem par_jump_1fa80d2dd28c : JumpDefect [(1, 1), (307, 307)]
    [(0, 1, 307)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2014/64-2014-08-11#art:1~2: outer and inner list
theorem par_jump_9ac09caa7071 : JumpDefect [(1, 1), (308, 308)]
    [(0, 1, 308)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2014/64-2014-08-11#art:1~2: outer and inner list
theorem par_jump_350df4761415 : JumpDefect [(1, 3), (403, 403)]
    [(2, 3, 403)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2014/64-2014-08-11#art:1~2: outer and inner list
theorem par_jump_bf83df075708 : JumpDefect [(1, 1), (405, 405)]
    [(0, 1, 405)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2014/64-2014-08-11#art:1~2: outer and inner list
theorem par_jump_f961dac91c54 : JumpDefect [(1, 4), (502, 502)]
    [(3, 4, 502)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2014/64-2014-08-11#art:1~2: outer and inner list
theorem par_jump_c9e323d1762f : JumpDefect [(1, 1), (503, 503)]
    [(0, 1, 503)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2014/64-2014-08-11#art:1~2: outer and inner list
theorem par_jump_6baab1357c6c : JumpDefect [(1, 1), (504, 504)]
    [(0, 1, 504)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2015/1#art:1: number in the line
theorem par_jump_30c75e6a7475 : JumpDefect [(135, 135), (137, 145)]
    [(0, 135, 137)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2015/39#art:1: number in the line
theorem par_jump_a3e539d96636 : JumpDefect [(1, 7), (9, 19)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2015/4530#art:1: number in the line
theorem par_jump_fbd646fd3325 : JumpDefect [(1, 7), (9, 13), (15, 50), (52, 54)]
    [(6, 7, 9), (11, 13, 15), (47, 50, 52)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2016/136#art:1: number in the line
theorem par_jump_65f211297fde : JumpDefect [(2, 2), (4, 4), (8, 8)]
    [(0, 2, 4), (1, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2016/73#art:1: number in the line
theorem par_jump_ac6508eb2ce0 : JumpDefect [(1, 4), (14, 34)]
    [(3, 4, 14)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2017/132#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_88403a2948e7 : JumpDefect [(2, 3), (5, 7)]
    [(1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2017/248#art:1: outer and inner list
theorem par_jump_1cbd4bf0c984 : JumpDefect [(1, 1), (20, 27)]
    [(0, 1, 20)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2017/248#art:1: outer and inner list
theorem par_jump_da3150d7fe8f : JumpDefect [(1, 4), (28, 30)]
    [(3, 4, 28)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2017/331#art:1: outer and inner list
theorem par_jump_f5550bd77467 : JumpDefect [(1, 2), (8, 9)]
    [(1, 2, 8)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2017/331#art:1: outer and inner list
theorem par_jump_abe2647de283 : JumpDefect [(1, 2), (14, 23)]
    [(1, 2, 14)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2017/331#art:1: outer and inner list
theorem par_jump_f47f0565a6f2 : JumpDefect [(1, 4), (24, 24)]
    [(3, 4, 24)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2018/61-2018-12-07#art:1: number in the line
theorem par_jump_4d42d025b2fc : JumpDefect [(1, 26), (28, 30)]
    [(25, 26, 28)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2018/83#art:1: number in the line
theorem par_jump_ad720b5884a2 : JumpDefect [(2, 2), (4, 7), (9, 10)]
    [(0, 2, 4), (4, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2021/15-2021-03-26#art:2: number in the line (+ 1 more, also read wrongly)
theorem par_jump_789887807885 : JumpDefect [(1, 2), (4, 16)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2021/345#art:1: number in the line
theorem par_jump_40a4144d4d9c : JumpDefect [(1, 3), (5, 20)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2022/caso-guevaras-diaz-vs-costa-rica-actos-de-discriminacion#art:1: number in the line
theorem par_jump_f240a4513b81 : JumpDefect [(1, 81), (83, 120)]
    [(80, 81, 83)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2022/reglamento-de-uso-publico-del-parque-nacional-chirripo#art:25: number in the line
theorem par_jump_e1dc009a8222 : JumpDefect [(1, 25), (27, 33)]
    [(24, 25, 27)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2023/1455#art:1: number in the line
theorem par_jump_b071fca4149a : JumpDefect [(1, 16), (18, 23)]
    [(15, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2023/175#art:1: outer and inner list
theorem par_jump_11ca18252f0f : JumpDefect [(1, 2), (11, 13)]
    [(1, 2, 11)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2023/77#art:1: number in the line
theorem par_jump_350be7aad5ec : JumpDefect [(1, 2), (4, 4), (6, 9)]
    [(1, 2, 4), (2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2024/101#art:1: items between
theorem par_jump_c6f168d381fa : JumpDefect [(1, 3), (5, 9), (19, 19)]
    [(2, 3, 5), (7, 9, 19)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2024/11#art:1: number in the line
theorem par_jump_7c25467cde97 : JumpDefect [(1, 13), (15, 16), (18, 19)]
    [(12, 13, 15), (14, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2024/11#art:1: number in the line
theorem par_jump_4e46e36e955f : JumpDefect [(1, 13), (15, 16), (18, 23)]
    [(12, 13, 15), (14, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2024/11#art:1: number in the line
theorem par_jump_500ed0efd828 : JumpDefect [(1, 13), (15, 16), (18, 26)]
    [(12, 13, 15), (14, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2024/11#art:1: number in the line
theorem par_jump_9d2e26728172 : JumpDefect [(1, 13), (15, 16), (18, 24)]
    [(12, 13, 15), (14, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2024/122#art:1: number in the line
theorem par_jump_804cd98b6c5c : JumpDefect [(1, 9), (11, 11), (15, 15)]
    [(8, 9, 11), (9, 11, 15)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2024/220#art:1: number in the line
theorem par_jump_fc37807ac036 : JumpDefect [(1, 6), (8, 14), (16, 18)]
    [(5, 6, 8), (12, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2024/28-2024-11-15#art:1: number in the line
theorem par_jump_f5b82ba727f6 : JumpDefect [(1, 9), (20, 20)]
    [(8, 9, 20)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2024/38-2024-05-28#art:1: outer and inner list, not an item number
theorem par_jump_2abd340cf079 : JumpDefect [(1, 2), (4, 4), (8, 13), (15, 15)]
    [(1, 2, 4), (2, 4, 8), (8, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2024/57#art:1: number in the line
theorem par_jump_c60d4fdfeb33 : JumpDefect [(1, 2), (4, 23)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2025/14#art:1: number in the line
theorem par_jump_12744334bf69 : JumpDefect [(1, 1), (3, 3), (5, 7)]
    [(0, 1, 3), (1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2025/14#art:1: number in the line
theorem par_jump_348422237d99 : JumpDefect [(1, 2), (4, 24)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- resoluciones/2026/38#art:1: outer and inner list
theorem par_jump_3e2089587cf7 : JumpDefect [(1, 3), (7, 10)]
    [(2, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- tratados/1959/convenio-internacional-del-azucar#art:2: outer and inner list
theorem par_jump_5ae138cea049 : JumpDefect [(1, 2), (13, 15)]
    [(1, 2, 13)] := jumpDefect _ _ (by decide +kernel)
-- tratados/1960/reglamento-de-ejecucion-del-acuerdo-relativo-a-encomiendas#art:8: number in the line
theorem par_jump_fe1124b5ee0f : JumpDefect [(2, 2), (4, 4), (6, 6)]
    [(0, 2, 4), (1, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- tratados/1960/reglamento-de-ejecucion-del-acuerdo-relativo-a-encomiendas#art:10: number in the line
theorem par_jump_3cf91b188460 : JumpDefect [(6, 8), (12, 12)]
    [(2, 8, 12)] := jumpDefect _ _ (by decide +kernel)
-- tratados/2016/aprobacion-de-la-enmienda-de-doha-al-protocolo-de-kyoto#art:1: number in the line
theorem par_jump_6cb51fda5cff : JumpDefect [(1, 1), (3, 16)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- tratados/2002/disposiciones-institucionales-y-procedimientos-para-la#art:18: number in the line
theorem par_jump_fc4f5958be1a : JumpDefect [(1, 4), (6, 7), (9, 9)]
    [(3, 4, 6), (5, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- tratados/2002/tratado-de-libre-comercio-entre-costa-rica-y-canada#art:5: outer and inner list
theorem par_jump_eac9612f2879 : JumpDefect [(1, 1), (4, 17)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
-- tratados/2005/tratado-de-libre-comercio-entre-costa-rica-y-la-comunidad#art:5: number in the line
theorem par_jump_f0af67fd1cfe : JumpDefect [(1, 12), (14, 19)]
    [(11, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- tratados/2006/convencion-de-las-naciones-unidas-contra-la-corrupcion#art:44: number in the line
theorem par_jump_19dd0742f2e1 : JumpDefect [(6, 6), (8, 8), (10, 18)]
    [(0, 6, 8), (1, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- tratados/2006/convencion-de-las-naciones-unidas-contra-la-corrupcion#art:46: number in the line
theorem par_jump_4913baec0d33 : JumpDefect [(1, 8), (10, 30)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- tratados/2008/anexo-al-convenio-internacional-para-la-seguridad-de-la#art:2: number in the line
theorem par_jump_2d6a5c5e359c : JumpDefect [(1, 1), (20, 20), (27, 27)]
    [(0, 1, 20), (1, 20, 27)] := jumpDefect _ _ (by decide +kernel)
-- tratados/2008/aprobacion-del-contrato-de-prestamo-n-7388-cr-y-sus-anexos#art:1: number in the line
theorem par_jump_dedeaf515340 : JumpDefect [(7, 14), (33, 36)]
    [(7, 14, 33)] := jumpDefect _ _ (by decide +kernel)
-- tratados/2008/aprobacion-del-tratado-de-libre-comercio-entre#art:6: number in the line
theorem par_jump_9e72bfe80e8a : JumpDefect [(1, 3), (5, 7), (9, 23)]
    [(2, 3, 5), (5, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- tratados/2008/tratado-de-budapest-sobre-el-reconocimiento-internacional#art:10: number in the line
theorem par_jump_722a9d8702a1 : JumpDefect [(3, 4), (8, 8)]
    [(1, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- tratados/2013/tratado-de-libre-comercio-con-la-republica-de-singapur#art:14: number in the line
theorem par_jump_11c9303d8415 : JumpDefect [(1, 2), (4, 4), (6, 7)]
    [(1, 2, 4), (2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- tratados/2013/tratado-de-libre-comercio-con-la-republica-del-peru#art:17: number in the line
theorem par_jump_c6d8456e840c : JumpDefect [(2, 3), (6, 6)]
    [(1, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- tratados/2014/tratado-de-libre-comercio-con-la-republica-de-colombia#art:10: number in the line
theorem par_jump_53603af46415 : JumpDefect [(1, 7), (9, 9), (11, 13)]
    [(6, 7, 9), (7, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- tratados/2014/tratado-de-libre-comercio-con-la-republica-de-colombia#art:10: number in the line
theorem par_jump_bb606c910b64 : JumpDefect [(1, 9), (11, 19), (21, 21), (23, 24)]
    [(8, 9, 11), (17, 19, 21), (18, 21, 23)] := jumpDefect _ _ (by decide +kernel)
-- tratados/2016/convenio-internacional-del-cacao-2010#art:2: number in the line
theorem par_jump_c21a8f06fec8 : JumpDefect [(1, 10), (12, 21)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- tratados/2016/protocolo-para-la-eliminacion-del-comercio-ilicito-de#art:8: number in the line
theorem par_jump_c0453efbd1cd : JumpDefect [(1, 3), (5, 14)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- tratados/2019/tratado-de-libre-comercio-entre-la-republica-de-corea-y-las#art:11: number in the line
theorem par_jump_203e911c4328 : JumpDefect [(1, 3), (5, 6), (8, 10)]
    [(2, 3, 5), (4, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- acuerdos/2004/99#art:1~2: not an item number (+ 170 more, also read wrongly)
theorem art_repeat_07b0062ab39d : RepeatDefect [(1, 1), (1, 1)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- acuerdos/2018/26#art:1~2: not an item number (+ 8 more, also read wrongly)
theorem art_repeat_8797a310c41a : RepeatDefect [(1, 1), (1, 4)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- acuerdos/2018/40#art:1~2: not an item number (+ 61 more, also read wrongly)
theorem art_repeat_335e448ba976 : RepeatDefect [(1, 1), (1, 2)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- circulares/2024/33#art:1~2: not an item number (+ 15 more, also read wrongly)
theorem art_repeat_0f331c0be674 : RepeatDefect [(1, 1), (1, 3)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/1993/22651#art:2~2: not an item number
theorem art_repeat_38ccc041a6ce : RepeatDefect [(1, 2), (2, 11), (15, 18), (20, 26), (28, 29), (31, 35)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/1996/25183#art:17~2: not an item number
theorem art_repeat_a24c95e7b78b : RepeatDefect [(1, 17), (17, 17)]
    [(16, 17)] := repeatDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/1998/26882#art:1~2: not an item number (+ 1 more, also read wrongly)
theorem art_repeat_f1ea56d53858 : RepeatDefect [(1, 1), (1, 7)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- decretos-ejecutivos/2013/37629#art:1~2: not an item number (+ 3 more, also read wrongly)
theorem art_repeat_074b75db8e11 : RepeatDefect [(1, 1), (1, 2), (2, 2)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- leyes/1914/10-1914-10-23#art:1~2: not an item number (+ 2 more, also read wrongly)
theorem art_repeat_f679aa3f6565 : RepeatDefect [(1, 1), (1, 6)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- leyes/1971/4925#art:1~2: not an item number
theorem art_repeat_454521adb999 : RepeatDefect [(1, 1), (1, 2), (2, 10)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- leyes/2003/8390#art:1~2: not an item number
theorem art_repeat_e38a46867675 : RepeatDefect [(1, 1), (1, 5)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- reglamentos/sin-ente-emisor/1992/colypro-reglamento-colegio-licenciados-y-profesores-en-filos#art:1~2: not an item
--   number
theorem art_repeat_b1cae0abfba1 : RepeatDefect [(1, 1), (1, 3), (25, 27), (34, 34), (72, 74)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- tratados/2025/anexo-vi-del-convenio-marpol-reglas-para-prevenir-la#art:1~2: not an item number
theorem art_repeat_873b5a2df1fc : RepeatDefect [(1, 1), (1, 11)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)

/-! ## Controls: the same checkers refuse a planted fault -/
example : chkRepeat [(1, 1), (1, 1)] [(1, 1)] = false := by decide +kernel
example : chkRepeat [(1, 1), (1, 1)] [] = false := by decide +kernel
example : chkJump [(1, 2), (4, 7)] [(1, 2, 5)] = false := by decide +kernel
example : chkDate 2017 11 30 30 = false := by decide  -- the last day of that month exists

end National.DefCR
