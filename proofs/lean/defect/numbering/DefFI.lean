-- proof-id: pf-c8c3b6cae5a0
import SeqFaults
import DateFaults
/-!
# Finland: numbered lists and dates that depart from the plain order

11 of the 894 theorems are the proof of a published error record. The other 883 were each compared with the held text
of the provision named above them. In 726 the numbers are printed as stated and the law itself explains the repeat or
the gap: a true statement about the printed numbering, not a fault. In 59 they are printed as stated and the held
text does not explain it: every one was read with its surrounding text, and none is claimed
here as an error. 98 are withdrawn: the list had been read wrongly from the text, so the statement
says nothing about the law. The withdrawn and the explained ones were first sorted by rule. Then each was read once,
in the provision named above it, from an extract of the held text at the places concerned, and the full text was
opened where the extract did not settle the matter: 102 of 9,081 over all ten countries changed class. Where a
comment only counts further provisions, those were sorted by rule. In 18 the list was corrected against the text; the
comment says how. Where one theorem stands for several provisions, the comment names one of the strongest class and
counts the others.

A list is written by its runs of consecutive numbers: `[(1, 3), (3, 7)]` is 1, 2, 3, 3, 4, 5, 6, 7. `RepeatDefect`
and `JumpDefect` (lib/SeqFaults.lean) give every place, counted from 0, where a number repeats or numbers are left
out; `NoSuchDate y m d n` (lib/DateFaults.lean) says that month `m` has `n` days. Encoded: the numbers as printed, in
document order; a list may start after its first number when that stands in the heading line. The line above each
names the provision (act#place), except where the text explains nothing. -/
namespace National.DefFI
open SeqFaults DateFaults

/-! ## Carried by a published error record (11)

Each is the proof behind the error record named above it (`errors/`): two items of one list of the law bear the same
number, or a printed date does not exist. -/
-- error record b60c52f9f805ed8318ecca7c6a78: saadoskokoelma/1961/0xxx/502#par:25
theorem par_repeat_d4e2498e864e : RepeatDefect [(1, 3), (3, 3), (5, 10)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- error record 2c727401d7bb9bf29b768750d9f4: saadoskokoelma/2011/0xxx/986#par:3
theorem par_repeat_1a409a12ec9e : RepeatDefect [(1, 3), (3, 7)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- error record 78128489f37061eca873b70813bd: saadoskokoelma/2023/1xxx/1129#par:58
-- The same date or numbering is also at laki/2023/71#par:58 and 1 more, which this record does not cover.
-- error record c2281461f2a8be50afb4e56e2e55: saadoskokoelma/2023/0xxx/71#par:58
-- error record fc36162aab9dd3df57a8bd2de941: laki/2023/71#par:58
theorem date_2029_9_31 : NoSuchDate 2029 9 31 30 := noSuchDate (by decide)
-- error record acf1c4bd6ebfb6534e3f2b54beb1: saadoskokoelma/1994/0xxx/818#pre
theorem date_1993_2_29 : NoSuchDate 1993 2 29 28 := noSuchDate (by decide)
-- error record 7f413fcf598775147e010a7359cd: saadoskokoelma/2003/0xxx/116#par:1
theorem date_2002_2_29 : NoSuchDate 2002 2 29 28 := noSuchDate (by decide)
-- error record 4b80ef757723bd77dc09e8870c34: saadoskokoelma/2008/0xxx/110#par:2
theorem date_2008_4_31 : NoSuchDate 2008 4 31 30 := noSuchDate (by decide)
-- error record 8f14fe0322b302211cb7df0ade8b: saadoskokoelma/2017/0xxx/971#par:14
theorem date_2021_11_31 : NoSuchDate 2021 11 31 30 := noSuchDate (by decide)
-- saadoskokoelma/1971/0xxx/235#par:10 (and 11 more)
-- error record d877afd4de85a2c67ee79f16d561: saadoskokoelma/2012/0xxx/4#par:28
theorem par_repeat_654c974c9054 : RepeatDefect [(1, 2), (2, 2)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2006/1xxx/1290#par:90
-- error record c799005d3fe17c19e8b2b3f4382f: saadoskokoelma/2006/1xxx/1290#par:90
theorem par_repeat_b9ac7c01c56d : RepeatDefect [(1, 2), (2, 2), (4, 4)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2009/0xxx/452#par:11 (and 2 more)
-- error record 2339ab291ebfc439439778c05589: saadoskokoelma/2009/0xxx/452#par:11
theorem par_repeat_d1d9856a2d34 : RepeatDefect [(1, 3), (3, 4)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2013/0xxx/707#par:5
-- error record e2cde885454800444527f07ccda5: saadoskokoelma/2013/0xxx/707#par:5
theorem par_repeat_bf7610005503 : RepeatDefect [(1, 7), (7, 9)]
    [(6, 7)] := repeatDefect _ _ (by decide +kernel)

/-! ## Printed twice, and not explained by the text (8)

The number stands twice in one list or in two articles in a row, and nothing in the held text explains it. All were
read in place. No error is
claimed, and the provisions are not named. -/
theorem par_repeat_1bf8aaa5c459 : RepeatDefect [(1, 2), (4, 4), (4, 8)]
    [(2, 4)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_7fb63f0711bc : RepeatDefect [(1, 1), (5, 5), (5, 5), (7, 7), (13, 13)]
    [(1, 5)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_1539bd3244a7 : RepeatDefect [(1, 1), (3, 3), (3, 3)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_0ff866cdc999 : RepeatDefect [(1, 3), (3, 3), (5, 9)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_229688a0c591 : RepeatDefect [(1, 3), (3, 3)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_916f5c5dff25 : RepeatDefect [(1, 11), (11, 23)]
    [(10, 11)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_140d9083d2a7 : RepeatDefect [(1, 4), (4, 4), (6, 10)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_55c8e72a2130 : RepeatDefect [(1, 41), (41, 41)]
    [(40, 41)] := repeatDefect _ _ (by decide +kernel)

/-! ## Numbers left out, and not explained by the text (51)

The numbers are printed as stated and the held text does not say why some are missing. All were read in place. Mostly
the held text is the law as in force, or a translation, where a repealed item can vanish without a mark; the held
copy may also have lost a line. No error is claimed,
and the provisions are not named. -/
theorem par_jump_9ed2eff3d2d4 : JumpDefect [(1, 4), (6, 13)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_594ce4a888d3 : JumpDefect [(1, 2), (4, 4)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_db7b52315b88 : JumpDefect [(1, 7), (9, 13)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_3d7585eafc8f : JumpDefect [(1, 6), (8, 11)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_5133c0bc7fcd : JumpDefect [(1, 4), (6, 7)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_8f059d3e623d : JumpDefect [(1, 11), (13, 21)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_9a3361ce003a : JumpDefect [(1, 4), (6, 10), (12, 12)]
    [(3, 4, 6), (8, 10, 12)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_bfe000c5cbbb : JumpDefect [(1, 5), (7, 7)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_e231e0bcf29f : JumpDefect [(1, 3), (5, 5)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_34371ea6235c : JumpDefect [(1, 3), (5, 7)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_f067134895f3 : JumpDefect [(1, 14), (16, 36)]
    [(13, 14, 16)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_d40430729c70 : JumpDefect [(1, 1), (3, 3)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_6bd0f9f35db4 : JumpDefect [(1, 2), (4, 7)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_85edfe27704c : JumpDefect [(1, 1), (3, 5)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_87a0b3a97000 : JumpDefect [(1, 5), (7, 10)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_8a8f3fd4d023 : JumpDefect [(1, 1), (3, 6)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_4fbb504dc79d : JumpDefect [(1, 1), (4, 4)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_8032fcad2448 : JumpDefect [(1, 1), (5, 26)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_06479cd64d0b : JumpDefect [(1, 5), (7, 8)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_cf8696747f70 : JumpDefect [(1, 7), (9, 10)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_47440a12d79c : JumpDefect [(1, 3), (5, 5), (9, 14)]
    [(2, 3, 5), (3, 5, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_7c646d6fe289 : JumpDefect [(1, 6), (8, 26)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_b1a7858f3a0f : JumpDefect [(1, 3), (6, 8), (10, 12)]
    [(2, 3, 6), (5, 8, 10)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_11a5c5ecd37f : JumpDefect [(1, 2), (4, 5)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_20e3e5ace26e : JumpDefect [(1, 25), (27, 30)]
    [(24, 25, 27)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_facfdeaec741 : JumpDefect [(1, 10), (12, 12)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_2e1627937e8a : JumpDefect [(1, 1), (4, 16)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_45d7891cbf08 : JumpDefect [(2, 2), (4, 4)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_b22c05303a11 : JumpDefect [(6, 6), (10, 10)]
    [(0, 6, 10)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_ca3f13c4ccac : JumpDefect [(1, 6), (8, 8)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_3e8454915ed0 : JumpDefect [(1, 1), (5, 5)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_13206adde625 : JumpDefect [(10, 12), (15, 17), (20, 21), (23, 23), (27, 27), (71, 71)]
    [(2, 12, 15), (5, 17, 20), (7, 21, 23), (8, 23, 27), (9, 27, 71)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_28bffdf79fa1 : JumpDefect [(4, 5), (7, 10)]
    [(1, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_1802a1738232 : JumpDefect [(16, 17), (19, 19), (22, 22)]
    [(1, 17, 19), (2, 19, 22)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_2672dcafb023 : JumpDefect [(1, 1), (5, 6)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_4ac6ba1ed645 : JumpDefect [(10, 10), (12, 12)]
    [(0, 10, 12)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_dc27cdacfffd : JumpDefect [(11, 11), (14, 15)]
    [(0, 11, 14)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_9d024203aeb3 : JumpDefect [(6, 6), (8, 10)]
    [(0, 6, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_aae58dacbc0e : JumpDefect [(3, 3), (8, 8), (11, 11)]
    [(0, 3, 8), (1, 8, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_c9c12dd6ef44 : JumpDefect [(5, 5), (7, 8)]
    [(0, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_39a496c13214 : JumpDefect [(1, 2), (4, 13)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_e4a15a25f104 : JumpDefect [(11, 11), (13, 13)]
    [(0, 11, 13)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_1cd205594890 : JumpDefect [(8, 8), (12, 12)]
    [(0, 8, 12)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_d49dcfa90ae4 : JumpDefect [(1, 1), (9, 10), (13, 16)]
    [(0, 1, 9), (2, 10, 13)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_a18309623c3e : JumpDefect [(6, 8), (11, 11)]
    [(2, 8, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_d8908b39938b : JumpDefect [(1, 10), (12, 13)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_d4ac10d47fec : JumpDefect [(1, 4), (8, 13), (15, 15)]
    [(3, 4, 8), (9, 13, 15)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_7888d9e39577 : JumpDefect [(1, 11), (13, 24)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_95878575eb77 : JumpDefect [(6, 6), (12, 12), (14, 14), (19, 19)]
    [(0, 6, 12), (1, 12, 14), (2, 14, 19)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_e66488b8e607 : JumpDefect [(6, 7), (15, 15)]
    [(1, 7, 15)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_ddfc41dcefd0 : JumpDefect [(6, 6), (8, 10)]
    [(0, 6, 8)] := jumpDefect _ _ (by decide +kernel)

/-! ## Printed as stated, and explained by the law (726)

True statements about the printed numbering, not faults. Repealed or reserved item: the text says so in place of the
item. Amending text: only the changed items are printed, or the new text is quoted beside the old. Suffix or variant:
5bis, 5a or 5/1 follows 5, or two alternatives share a number. Annex and second text: each has its own numbering.
Versions: the wordings for two regions, dates or languages follow each other. Budget headings: only the headings that
receive money are listed. -/
-- laki/1889/39-001#chap:46/par:1: suffix or variant
theorem par_jump_9e45a5cbe6b8 : JumpDefect [(2, 8), (10, 10)]
    [(6, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- laki/1967/543#par:7: repealed or reserved item (+ 1 more)
theorem par_jump_6f4f615b8abe : JumpDefect [(1, 3), (5, 10)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- laki/1968/360#par:8: repealed or reserved item
theorem par_jump_5775568470c5 : JumpDefect [(1, 8), (10, 23)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- laki/1992/1535#par:92: repealed or reserved item
theorem par_jump_52530c60ddd4 : JumpDefect [(1, 12), (14, 17), (19, 19), (21, 27)]
    [(11, 12, 14), (15, 17, 19), (16, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- laki/1992/734#par:4: repealed or reserved item
theorem par_jump_400a741413c6 : JumpDefect [(1, 2), (4, 5), (7, 9)]
    [(1, 2, 4), (3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- laki/1993/1189#par:15: repealed or reserved item (+ 18 more, 6 read wrongly)
theorem par_jump_9fbde5af7d1a : JumpDefect [(1, 1), (3, 4)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- laki/1993/1501#par:59: repealed or reserved item (+ 4 more, 1 read wrongly)
theorem par_jump_fa87ec31fee9 : JumpDefect [(1, 4), (6, 6)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- laki/1993/1501#par:71: repealed or reserved item
theorem par_jump_37c9d9b83e7a : JumpDefect [(1, 5), (9, 12)]
    [(4, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- laki/1993/1501#par:94: repealed or reserved item
theorem par_jump_7cdee49bfd34 : JumpDefect [(1, 2), (5, 5), (7, 28)]
    [(1, 2, 5), (2, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- laki/1993/57#par:10: repealed or reserved item
theorem par_jump_9141cdbf4e5f : JumpDefect [(1, 8), (10, 11)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- laki/1995/1558#par:96: repealed or reserved item (+ 1 more, 1 read wrongly)
theorem par_jump_210e1239fb8c : JumpDefect [(1, 1), (3, 7)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- laki/1998/1#par:17: repealed or reserved item
theorem par_jump_534f8c3fc64e : JumpDefect [(1, 2), (4, 4), (7, 14)]
    [(1, 2, 4), (2, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- laki/1999/442#par:34: repealed or reserved item
theorem par_jump_b0eb3539fc30 : JumpDefect [(1, 7), (9, 11), (13, 13)]
    [(6, 7, 9), (9, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- laki/2001/1559#par:2: repealed or reserved item
theorem par_jump_074acd779338 : JumpDefect [(1, 3), (6, 11), (13, 14), (16, 17)]
    [(2, 3, 6), (8, 11, 13), (10, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- laki/2001/189#par:2: repealed or reserved item (+ 1 read wrongly)
theorem par_jump_4b5a0515c7af : JumpDefect [(1, 9), (11, 11)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- laki/2001/55#chap:13/par:7: suffix or variant
theorem par_jump_a3b73c812220 : JumpDefect [(1, 3), (5, 5), (7, 14)]
    [(2, 3, 5), (3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- laki/2002/1290#chap:1/par:5: repealed or reserved item
theorem par_jump_8c274d169b9a : JumpDefect [(3, 8), (10, 16)]
    [(5, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- laki/2002/1290#chap:2a/par:9: suffix or variant
theorem par_jump_78d1a160a36e : JumpDefect [(1, 1), (3, 12)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- laki/2003/1286#par:5: repealed or reserved item (+ 2 more, 3 read wrongly)
theorem par_jump_e111e03417b5 : JumpDefect [(1, 3), (6, 6)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- laki/2004/137#par:6: repealed or reserved item (+ 1 more)
theorem par_jump_0f2c9ab865fb : JumpDefect [(1, 2), (4, 10)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- laki/2004/301#par:3: repealed or reserved item
theorem par_jump_20137f30489c : JumpDefect [(1, 6), (8, 8), (10, 15), (17, 32)]
    [(5, 6, 8), (6, 8, 10), (12, 15, 17)] := jumpDefect _ _ (by decide +kernel)
-- laki/2004/759#par:17: repealed or reserved item (+ 1 more)
theorem par_jump_dcaf830ef0b5 : JumpDefect [(1, 2), (4, 6)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- laki/2006/1429#par:36: repealed or reserved item (+ 3 more)
theorem par_jump_7b294471e553 : JumpDefect [(1, 3), (5, 8)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- laki/2007/568#par:6: repealed or reserved item
theorem par_jump_2db5b2422aed : JumpDefect [(1, 5), (7, 9)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- laki/2007/568#par:34: repealed or reserved item (+ 1 more, 2 read wrongly)
theorem par_jump_5cd6718361c8 : JumpDefect [(1, 7), (9, 9)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- laki/2008/1005#par:37: repealed or reserved item
theorem par_jump_f9964721e493 : JumpDefect [(1, 2), (4, 17)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- laki/2009/1686#par:91: repealed or reserved item
theorem par_jump_32c22d768bbc : JumpDefect [(1, 16), (18, 30)]
    [(15, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- laki/2009/1687#par:39: repealed or reserved item
theorem par_jump_4a7d3f768382 : JumpDefect [(1, 3), (6, 6), (8, 11)]
    [(2, 3, 6), (3, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- laki/2010/1326#par:3: repealed or reserved item (+ 3 more, 2 read wrongly)
theorem par_jump_3f4eafdcc92c : JumpDefect [(1, 3), (5, 6)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- laki/2011/756#chap:13/par:9: suffix or variant
theorem par_jump_7d5b032f25ef : JumpDefect [(1, 3), (5, 5), (7, 13)]
    [(2, 3, 5), (3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- laki/2012/746#chap:1/par:5: repealed or reserved item
theorem par_jump_55731638c251 : JumpDefect [(1, 4), (8, 10)]
    [(3, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- laki/2013/590#par:6: suffix or variant
theorem par_jump_c6dec96d469d : JumpDefect [(1, 5), (7, 24)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- laki/2015/410#par:120: repealed or reserved item
theorem par_jump_e62a69307504 : JumpDefect [(1, 1), (3, 5), (7, 7)]
    [(0, 1, 3), (3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- laki/2016/549#par:2: suffix or variant
theorem par_jump_ee9996a61459 : JumpDefect [(1, 14), (16, 43)]
    [(13, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- laki/2017/1070#chap:1/par:2: repealed or reserved item
theorem par_jump_dfcc3ab492dc : JumpDefect [(1, 18), (20, 20), (25, 38)]
    [(17, 18, 20), (18, 20, 25)] := jumpDefect _ _ (by decide +kernel)
-- laki/2017/1070#chap:12/par:2: repealed or reserved item
theorem par_jump_a1c7a1b439de : JumpDefect [(1, 6), (9, 9)]
    [(5, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- laki/2018/1302#par:4: repealed or reserved item
theorem par_jump_8bd3d9894f93 : JumpDefect [(1, 35), (37, 54)]
    [(34, 35, 37)] := jumpDefect _ _ (by decide +kernel)
-- laki/2018/719#par:4: suffix or variant
theorem par_jump_477e2244d371 : JumpDefect [(1, 2), (4, 6), (8, 12)]
    [(1, 2, 4), (4, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- laki/2019/1277#par:6: repealed or reserved item
theorem par_jump_a77496c2249d : JumpDefect [(1, 4), (6, 8)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- laki/2019/552#par:6: repealed or reserved item
theorem par_jump_a0cf3a8f9d6a : JumpDefect [(1, 3), (5, 11)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1946/0xxx/1#par:12: amending text
theorem par_jump_7cd1c5c9e300 : JumpDefect [(3, 5), (8, 8), (22, 22)]
    [(2, 5, 8), (3, 8, 22)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1951/0xxx/264#text: amending text
theorem par_jump_59b38ca37360 : JumpDefect [(31, 31), (34, 34)]
    [(0, 31, 34)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1958/0xxx/245#par:10: amending text (+ 1 more)
theorem par_jump_d9077b53dea5 : JumpDefect [(9, 11), (13, 13)]
    [(2, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1958/0xxx/245#par:12: amending text
theorem par_jump_f90fdd3002aa : JumpDefect [(3, 3), (24, 24)]
    [(0, 3, 24)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1959/0xxx/271#par:12: amending text
theorem par_jump_80ee59ae636b : JumpDefect [(3, 3), (24, 24), (39, 40)]
    [(0, 3, 24), (1, 24, 39)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1962/0xxx/606#par:12: amending text
theorem par_jump_5ff580c6ebbd : JumpDefect [(12, 12), (22, 22)]
    [(0, 12, 22)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1963/0xxx/261#par:18: amending text (+ 20 more, 1 read wrongly)
theorem par_jump_f8130288942d : JumpDefect [(3, 3), (6, 6)]
    [(0, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1963/0xxx/261#par:21: amending text
theorem par_jump_a8dc54bae00a : JumpDefect [(2, 4), (8, 8)]
    [(2, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1965/0xxx/260#par:45: amending text (+ 5 more)
theorem par_jump_95194143becc : JumpDefect [(4, 4), (9, 9)]
    [(0, 4, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1965/0xxx/744#par:11: amending text (+ 29 more)
theorem par_jump_0eb45ed665af : JumpDefect [(2, 2), (5, 5)]
    [(0, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1966/0xxx/174#par:17: amending text (+ 1 more)
theorem par_jump_d9f1c0122c8f : JumpDefect [(17, 17), (21, 21)]
    [(0, 17, 21)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1966/0xxx/294#par:17: amending text (+ 1 more)
theorem par_jump_8320bd334d80 : JumpDefect [(20, 20), (22, 22)]
    [(0, 20, 22)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1967/0xxx/653#text: amending text (+ 1 more)
theorem par_jump_4812860c386b : JumpDefect [(5, 5), (7, 7), (10, 10)]
    [(0, 5, 7), (1, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1968/0xxx/268#par:73: amending text (+ 5 more, 3 read wrongly)
theorem par_jump_fff4aac3340d : JumpDefect [(1, 2), (5, 5)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1970/0xxx/847#par:5: amending text (+ 2 more)
theorem par_jump_65f211297fde : JumpDefect [(2, 2), (4, 4), (8, 8)]
    [(0, 2, 4), (1, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1970/0xxx/847#par:6: amending text (+ 12 more)
theorem par_jump_e14cb77d534a : JumpDefect [(4, 4), (7, 7)]
    [(0, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1971/0xxx/235#par:12: amending text
theorem par_jump_393c888d210c : JumpDefect [(5, 5), (29, 29), (43, 44)]
    [(0, 5, 29), (1, 29, 43)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1972/0xxx/734#par:12: amending text
theorem par_jump_9a1647708207 : JumpDefect [(9, 9), (25, 25)]
    [(0, 9, 25)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1973/0xxx/273#par:11: amending text (+ 27 more)
theorem par_jump_446f955e7f61 : JumpDefect [(4, 4), (6, 6)]
    [(0, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1973/0xxx/273#par:12: amending text
theorem par_jump_db6caac5dbd4 : JumpDefect [(25, 25), (31, 31), (47, 47)]
    [(0, 25, 31), (1, 31, 47)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1973/0xxx/34#text: amending text (+ 3 more)
theorem par_jump_4153105efb66 : JumpDefect [(1, 1), (4, 4), (8, 8)]
    [(0, 1, 4), (1, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1973/0xxx/808#text: amending text (+ 5 more)
theorem par_jump_916e79305e58 : JumpDefect [(4, 4), (6, 7)]
    [(0, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1976/0xxx/884#par:18: amending text (+ 14 more)
theorem par_jump_fd0fbf686c8f : JumpDefect [(6, 6), (8, 8)]
    [(0, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1997/0xxx/634#par:32: amending text (+ 9 more, 1 read wrongly)
theorem par_jump_652cb348dc37 : JumpDefect [(7, 7), (9, 9)]
    [(0, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1980/0xxx/345#par:3: amending text
theorem par_jump_d2207b174b9b : JumpDefect [(2, 3), (6, 7)]
    [(1, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1983/0xxx/1#par:3: amending text
theorem par_jump_72229f09c15c : JumpDefect [(4, 4), (8, 8), (12, 13)]
    [(0, 4, 8), (1, 8, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1983/1xxx/1106#par:2: amending text (+ 7 more)
theorem par_jump_135f947de022 : JumpDefect [(4, 4), (8, 8)]
    [(0, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1985/0xxx/3#par:8: amending text
theorem par_jump_9f06378ff7fd : JumpDefect [(4, 4), (8, 8), (10, 12)]
    [(0, 4, 8), (1, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1985/0xxx/54#text: amending text (+ 1 more)
theorem par_jump_356ec012d309 : JumpDefect [(3, 3), (8, 10)]
    [(0, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1986/0xxx/23#text: amending text (+ 2 more)
theorem par_jump_b8cf368da478 : JumpDefect [(8, 8), (13, 13)]
    [(0, 8, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1986/0xxx/687#par:7: amending text (+ 2 more)
theorem par_jump_e4338de29085 : JumpDefect [(7, 7), (14, 14)]
    [(0, 7, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1987/0xxx/106#par:13: amending text
theorem par_jump_bf30f1a4612d : JumpDefect [(3, 3), (5, 6), (10, 10)]
    [(0, 3, 5), (2, 6, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1987/0xxx/136#par:19: amending text
theorem par_jump_0b2cdc66f9f1 : JumpDefect [(11, 11), (14, 14)]
    [(0, 11, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1987/0xxx/178#par:28: amending text
theorem par_jump_1373d0cbff73 : JumpDefect [(3, 4), (9, 9)]
    [(1, 4, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1987/0xxx/188#par:24: amending text (+ 35 more, 1 read wrongly)
theorem par_jump_493ede03002c : JumpDefect [(3, 3), (5, 5)]
    [(0, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1987/0xxx/195#par:10: amending text
theorem par_jump_24115317bf8a : JumpDefect [(11, 11), (20, 20)]
    [(0, 11, 20)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1987/0xxx/207#par:32: amending text
theorem par_jump_377a55fd7e72 : JumpDefect [(2, 2), (6, 6), (9, 9), (14, 15), (17, 19)]
    [(0, 2, 6), (1, 6, 9), (2, 9, 14), (4, 15, 17)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1987/0xxx/226#par:5: amending text (+ 2 more)
theorem par_jump_60ee1a4ff069 : JumpDefect [(2, 2), (4, 4), (7, 7)]
    [(0, 2, 4), (1, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1987/0xxx/226#par:27: amending text
theorem par_jump_b1ada80a261f : JumpDefect [(4, 4), (13, 15)]
    [(0, 4, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1987/0xxx/78#par:51: amending text
theorem par_jump_9c7d5a480dae : JumpDefect [(3, 3), (7, 7), (14, 14), (16, 17), (23, 23)]
    [(0, 3, 7), (1, 7, 14), (2, 14, 16), (4, 17, 23)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1987/0xxx/875#par:10: amending text; list corrected: numbers printed inside a line put back
theorem par_jump_c03b4281c7ec : JumpDefect [(2, 4), (6, 6), (9, 11)]
    [(2, 4, 6), (3, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1987/0xxx/875#par:25: amending text
theorem par_jump_754ac4af5ebc : JumpDefect [(1, 1), (4, 5), (9, 9)]
    [(0, 1, 4), (2, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1987/0xxx/875#par:196: amending text (+ 12 more, 1 read wrongly)
theorem par_jump_03f84991956e : JumpDefect [(1, 1), (6, 6)]
    [(0, 1, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1987/0xxx/875#par:205: amending text (+ 13 more, 1 read wrongly)
theorem par_jump_707e36ba3c47 : JumpDefect [(1, 1), (4, 5)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1987/0xxx/875#par:119: amending text (+ 4 more)
theorem par_jump_20c6bc129b94 : JumpDefect [(1, 1), (3, 4), (6, 6)]
    [(0, 1, 3), (2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1988/0xxx/969#par:16: amending text (+ 4 more, 1 read wrongly)
theorem par_jump_0ffb20301766 : JumpDefect [(1, 1), (4, 4), (6, 6)]
    [(0, 1, 4), (1, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1987/0xxx/893#par:41: amending text (+ 2 more, 1 read wrongly)
theorem par_jump_cbd578eb87ee : JumpDefect [(2, 2), (8, 8)]
    [(0, 2, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1987/0xxx/929#par:12: amending text (+ 2 more)
theorem par_jump_cb1f51af5a5f : JumpDefect [(1, 1), (3, 3), (6, 6)]
    [(0, 1, 3), (1, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1987/0xxx/929#par:19: amending text
theorem par_jump_c0734d2f1a74 : JumpDefect [(15, 15), (21, 23)]
    [(0, 15, 21)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1987/1xxx/1033#par:29: amending text (+ 3 more)
theorem par_jump_9aab7f4c5ab3 : JumpDefect [(2, 2), (7, 8)]
    [(0, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1987/1xxx/1074#par:13: amending text
theorem par_jump_7047e49f1abe : JumpDefect [(4, 4), (11, 12), (14, 14)]
    [(0, 4, 11), (2, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1987/1xxx/1122#par:6: amending text (+ 7 more)
theorem par_jump_49857c26de8b : JumpDefect [(5, 5), (9, 9)]
    [(0, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1987/1xxx/1142#par:9: amending text (+ 2 more)
theorem par_jump_e01ec2ed38e0 : JumpDefect [(3, 3), (14, 14)]
    [(0, 3, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1987/1xxx/1142#par:32: amending text
theorem par_jump_0b4c9684529e : JumpDefect [(13, 13), (18, 18), (20, 20), (23, 24)]
    [(0, 13, 18), (1, 18, 20), (2, 20, 23)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1987/1xxx/1149#par:24: amending text (+ 4 more)
theorem par_jump_ef4fa7b9c972 : JumpDefect [(2, 3), (5, 5)]
    [(1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1987/1xxx/1162#par:12: amending text (+ 6 more, 1 read wrongly)
theorem par_jump_4cc0632a44cb : JumpDefect [(2, 2), (4, 5)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1987/1xxx/1176#par:22: amending text
theorem par_jump_9d332fb9a3ae : JumpDefect [(3, 3), (8, 11)]
    [(0, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1987/1xxx/1176#par:45: amending text
theorem par_jump_346bdc447cfb : JumpDefect [(1, 3), (9, 9)]
    [(2, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1987/1xxx/1185#par:3: amending text (+ 1 more)
theorem par_jump_cf3545ab5a67 : JumpDefect [(5, 6), (10, 10)]
    [(1, 6, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1987/1xxx/1196#par:30: amending text
theorem par_jump_0cc4e23f3bc7 : JumpDefect [(8, 8), (10, 19)]
    [(0, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1987/1xxx/1197#par:18: amending text
theorem par_jump_b3ac142b47d7 : JumpDefect [(5, 5), (13, 14), (22, 23)]
    [(0, 5, 13), (2, 14, 22)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1987/1xxx/1208#par:38: amending text
theorem par_jump_2ea52ed4d690 : JumpDefect [(10, 11), (14, 14), (18, 20)]
    [(1, 11, 14), (2, 14, 18)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1987/1xxx/1230#par:23: amending text (+ 14 more)
theorem par_jump_cc1752014729 : JumpDefect [(3, 3), (7, 7)]
    [(0, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1987/1xxx/1239#text: amending text (+ 18 more)
theorem par_jump_172caf5e3605 : JumpDefect [(2, 2), (6, 6)]
    [(0, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1988/0xxx/125#par:8: amending text
theorem par_jump_05483f7562a8 : JumpDefect [(1, 2), (12, 14)]
    [(1, 2, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1988/0xxx/127#text: amending text (+ 2 more)
theorem par_jump_fec62cff0ccc : JumpDefect [(2, 2), (9, 11)]
    [(0, 2, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1988/0xxx/129#par:24: amending text
theorem par_jump_2fc64ce8535b : JumpDefect [(3, 3), (8, 8), (18, 25)]
    [(0, 3, 8), (1, 8, 18)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1988/0xxx/129#par:33: amending text
theorem par_jump_e908c7e278fd : JumpDefect [(2, 5), (9, 12)]
    [(3, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1988/0xxx/187#par:30: amending text
theorem par_jump_0f49bcb42350 : JumpDefect [(7, 7), (14, 16), (19, 19)]
    [(0, 7, 14), (3, 16, 19)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1988/0xxx/188#par:13: amending text
theorem par_jump_4f34a66a8bce : JumpDefect [(2, 2), (7, 10)]
    [(0, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1988/0xxx/291#par:13: amending text (+ 2 more)
theorem par_jump_fea1721fa711 : JumpDefect [(2, 3), (8, 8)]
    [(1, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1988/0xxx/300#par:17: amending text
theorem par_jump_62f7966733a1 : JumpDefect [(4, 4), (10, 10), (12, 14)]
    [(0, 4, 10), (1, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1988/0xxx/31#par:19: amending text
theorem par_jump_ab013295f912 : JumpDefect [(3, 3), (7, 7), (10, 10)]
    [(0, 3, 7), (1, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1988/0xxx/331#par:59: amending text (+ 2 more)
theorem par_jump_5b5bd97f9feb : JumpDefect [(7, 7), (12, 12)]
    [(0, 7, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1988/0xxx/354#par:15: amending text (+ 4 more)
theorem par_jump_5b31d3b6bde4 : JumpDefect [(3, 4), (6, 6)]
    [(1, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1988/0xxx/381#par:1: amending text (+ 2 more)
theorem par_jump_17d90f81a3ca : JumpDefect [(3, 3), (5, 7)]
    [(0, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1988/0xxx/426#par:9: amending text (+ 3 more)
theorem par_jump_a0987096e29d : JumpDefect [(1, 1), (6, 8)]
    [(0, 1, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1988/0xxx/426#par:30: suffix or variant, amending text
theorem par_jump_82bc7b0ff8c8 : JumpDefect [(6, 6), (15, 15), (17, 17)]
    [(0, 6, 15), (1, 15, 17)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1988/0xxx/430#text: amending text
theorem par_jump_fb5a5425ed14 : JumpDefect [(20, 20), (24, 24), (32, 35), (38, 38), (40, 40), (71, 71), (73, 73), (85, 85)]
    [(0, 20, 24), (1, 24, 32), (5, 35, 38), (6, 38, 40), (7, 40, 71), (8, 71, 73), (9, 73, 85)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1988/0xxx/582#par:10: amending text (+ 6 more, 1 read wrongly)
theorem par_jump_511a61903f40 : JumpDefect [(5, 5), (7, 7)]
    [(0, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1988/0xxx/745#par:25: amending text
theorem par_jump_d6fd66904394 : JumpDefect [(3, 4), (7, 7)]
    [(1, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1988/0xxx/849#par:17: amending text
theorem par_jump_d7b1ddc9f962 : JumpDefect [(5, 5), (7, 7), (9, 9), (13, 13)]
    [(0, 5, 7), (1, 7, 9), (2, 9, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1988/1xxx/1053#par:18: amending text
theorem par_jump_518cd2917390 : JumpDefect [(6, 6), (8, 8), (12, 12)]
    [(0, 6, 8), (1, 8, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1988/1xxx/1175#par:30: amending text
theorem par_jump_a7d45c9c452c : JumpDefect [(14, 14), (16, 18)]
    [(0, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1988/1xxx/1191#text: amending text
theorem par_jump_541eb596563c : JumpDefect [(2, 2), (8, 8), (17, 17)]
    [(0, 2, 8), (1, 8, 17)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1988/1xxx/1203#par:32: amending text
theorem par_jump_1ac23e60b439 : JumpDefect [(8, 8), (17, 17), (20, 20)]
    [(0, 8, 17), (1, 17, 20)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1988/1xxx/1207#par:35: amending text
theorem par_jump_36a58d5d758c : JumpDefect [(2, 2), (4, 5), (12, 12)]
    [(0, 2, 4), (2, 5, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1988/1xxx/1250#par:5: amending text (+ 2 more)
theorem par_jump_8bf47595ddc0 : JumpDefect [(2, 2), (4, 4), (12, 12)]
    [(0, 2, 4), (1, 4, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1988/1xxx/1250#par:6: amending text (+ 2 more)
theorem par_jump_968bc65e6658 : JumpDefect [(1, 1), (9, 9), (11, 12)]
    [(0, 1, 9), (1, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1988/1xxx/1336#par:51: amending text
theorem par_jump_6325d3b9ce8c : JumpDefect [(3, 3), (7, 7), (14, 15), (18, 18)]
    [(0, 3, 7), (1, 7, 14), (3, 15, 18)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1988/1xxx/1351#par:1: amending text (+ 2 more)
theorem par_jump_220247e08647 : JumpDefect [(5, 5), (11, 11)]
    [(0, 5, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1988/1xxx/1351#par:6: amending text
theorem par_jump_ac3509629865 : JumpDefect [(5, 5), (7, 9)]
    [(0, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1989/0xxx/139#par:24: suffix or variant
theorem par_jump_c34e3192a84b : JumpDefect [(9, 9), (18, 18)]
    [(0, 9, 18)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1989/0xxx/176#par:10: amending text
theorem par_jump_e8ef4919b8f2 : JumpDefect [(7, 7), (18, 18), (24, 24)]
    [(0, 7, 18), (1, 18, 24)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1989/0xxx/176#par:12: amending text (+ 1 more)
theorem par_jump_85d851ea58bc : JumpDefect [(12, 12), (14, 14)]
    [(0, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1989/0xxx/194#par:15: amending text
theorem par_jump_89bd115c7eb8 : JumpDefect [(6, 6), (8, 18)]
    [(0, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1989/0xxx/22#par:52: amending text
theorem par_jump_3d0b44157b55 : JumpDefect [(4, 4), (9, 11)]
    [(0, 4, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1989/0xxx/417#par:10: amending text
theorem par_jump_42e433f3382e : JumpDefect [(7, 8), (20, 20)]
    [(1, 8, 20)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1989/0xxx/418#par:49: amending text, suffix or variant
theorem par_jump_35b81f1facfc : JumpDefect [(9, 9), (15, 15), (18, 18), (21, 21), (33, 33), (37, 37)]
    [(0, 9, 15), (1, 15, 18), (2, 18, 21), (3, 21, 33), (4, 33, 37)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1989/0xxx/536#par:15: amending text (+ 1 more)
theorem par_jump_d56beca4f15f : JumpDefect [(9, 9), (12, 12)]
    [(0, 9, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1989/0xxx/639#par:12: amending text (+ 1 more)
theorem par_jump_0d97711f9563 : JumpDefect [(4, 5), (7, 7)]
    [(1, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1989/0xxx/655#text: amending text; list corrected: cut where another list begins
theorem par_jump_1c3033f4c41f : JumpDefect [(84, 84), (94, 94)]
    [(0, 84, 94)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1989/0xxx/78#par:14: amending text
theorem par_jump_3d2c851cdf93 : JumpDefect [(24, 25), (27, 27)]
    [(1, 25, 27)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1989/0xxx/78#par:18: amending text, suffix or variant
theorem par_jump_1d8715fad251 : JumpDefect [(6, 6), (8, 8), (13, 13), (25, 25)]
    [(0, 6, 8), (1, 8, 13), (2, 13, 25)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1989/0xxx/816#par:3: amending text
theorem par_jump_f167f37760e3 : JumpDefect [(1, 1), (9, 9), (12, 12), (32, 32)]
    [(0, 1, 9), (1, 9, 12), (2, 12, 32)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1989/0xxx/897#par:15: amending text
theorem par_jump_f9bd2f331b86 : JumpDefect [(8, 8), (16, 16), (24, 25), (31, 32), (37, 37)]
    [(0, 8, 16), (1, 16, 24), (3, 25, 31), (5, 32, 37)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1989/0xxx/900#par:23: amending text (+ 2 more)
theorem par_jump_134d369dd3d0 : JumpDefect [(7, 7), (11, 11)]
    [(0, 7, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1989/0xxx/946#par:5: amending text
theorem par_jump_dfc51db7fe7b : JumpDefect [(1, 2), (6, 6), (10, 10)]
    [(1, 2, 6), (2, 6, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1989/1xxx/1023#par:10: amending text
theorem par_jump_006020300425 : JumpDefect [(11, 12), (15, 15), (17, 18), (24, 26)]
    [(1, 12, 15), (2, 15, 17), (4, 18, 24)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1989/1xxx/1023#par:12: amending text
theorem par_jump_f3652e57f802 : JumpDefect [(10, 12), (14, 14)]
    [(2, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1989/1xxx/1139#par:17: amending text
theorem par_jump_ed61c90edc92 : JumpDefect [(7, 8), (13, 13)]
    [(1, 8, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1990/0xxx/144#par:14: amending text
theorem par_jump_8a8de2e3885d : JumpDefect [(3, 3), (10, 10), (19, 19), (27, 28)]
    [(0, 3, 10), (1, 10, 19), (2, 19, 27)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1990/0xxx/144#par:18: amending text, suffix or variant
theorem par_jump_c93b9b5ce22a : JumpDefect [(3, 3), (6, 6), (18, 18), (24, 24)]
    [(0, 3, 6), (1, 6, 18), (2, 18, 24)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1990/0xxx/180#par:48: amending text
theorem par_jump_6bf95fb0189c : JumpDefect [(3, 3), (7, 7), (13, 14)]
    [(0, 3, 7), (1, 7, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1990/0xxx/198#par:1: amending text
theorem par_jump_a5bec0e73146 : JumpDefect [(2, 2), (4, 4), (8, 10)]
    [(0, 2, 4), (1, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1990/0xxx/198#par:2: amending text (+ 2 more)
theorem par_jump_8b0d4e281aad : JumpDefect [(2, 3), (7, 7)]
    [(1, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1990/0xxx/209#text: amending text; list corrected: cut where another list begins (+ 1 read wrongly)
theorem par_jump_43766e7a87eb : JumpDefect [(10, 10), (19, 19)]
    [(0, 10, 19)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1990/0xxx/441#text: amending text
theorem par_jump_02f57008377f : JumpDefect [(1, 1), (90, 90)]
    [(0, 1, 90)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1990/0xxx/466#par:15: amending text
theorem par_jump_7ed8ab96439e : JumpDefect [(8, 11), (18, 18)]
    [(3, 11, 18)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1990/0xxx/492#par:15: amending text
theorem par_jump_68e7e3844d90 : JumpDefect [(3, 3), (5, 5), (7, 7)]
    [(0, 3, 5), (1, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1990/0xxx/500#par:10: amending text (+ 2 more)
theorem par_jump_6a52e09d312d : JumpDefect [(2, 2), (5, 6)]
    [(0, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1990/0xxx/508#text: amending text (+ 1 more)
theorem par_jump_e5ffb1713a2e : JumpDefect [(1, 4), (6, 8), (10, 12), (15, 17), (19, 21), (23, 23), (27, 27)]
    [(3, 4, 6), (6, 8, 10), (9, 12, 15), (12, 17, 19), (15, 21, 23), (16, 23, 27)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1990/0xxx/558#text: amending text (+ 1 more)
theorem par_jump_3e33287b7017 : JumpDefect [(3, 4), (6, 7)]
    [(1, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1990/0xxx/852#par:18: amending text (+ 1 more)
theorem par_jump_79df5421e2b6 : JumpDefect [(2, 2), (7, 7), (10, 10)]
    [(0, 2, 7), (1, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1990/0xxx/98#par:5: amending text
theorem par_jump_e15c0d16da36 : JumpDefect [(7, 7), (9, 11)]
    [(0, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1990/0xxx/995#text: amending text (+ 3 more)
theorem par_jump_8e4e92838a82 : JumpDefect [(5, 5), (12, 12)]
    [(0, 5, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1990/1xxx/1008#par:35: amending text (+ 2 more, 1 read wrongly)
theorem par_jump_1cf7c47016a2 : JumpDefect [(4, 4), (11, 11)]
    [(0, 4, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1990/1xxx/1008#par:45: amending text
theorem par_jump_1f7a5fa2b8a7 : JumpDefect [(9, 9), (23, 23)]
    [(0, 9, 23)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1990/1xxx/1102#par:7: amending text
theorem par_jump_3d88b5ed6932 : JumpDefect [(2, 3), (10, 10), (14, 14)]
    [(1, 3, 10), (2, 10, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1990/1xxx/1343#par:57: amending text
theorem par_jump_e8ccccdfc948 : JumpDefect [(11, 11), (19, 20)]
    [(0, 11, 19)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1991/0xxx/259#par:14: amending text
theorem par_jump_3af9f8a35114 : JumpDefect [(4, 4), (7, 7), (10, 10)]
    [(0, 4, 7), (1, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1991/0xxx/367#par:29: amending text
theorem par_jump_3d0b5ccc01e5 : JumpDefect [(8, 8), (16, 16), (23, 23)]
    [(0, 8, 16), (1, 16, 23)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1991/0xxx/400#par:1: amending text (+ 3 more, 1 read wrongly)
theorem par_jump_cc7f4616b9eb : JumpDefect [(1, 3), (7, 7)]
    [(2, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1991/0xxx/423#par:45: amending text
theorem par_jump_f25334819f88 : JumpDefect [(10, 10), (35, 35)]
    [(0, 10, 35)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1991/0xxx/577#par:2: amending text (+ 3 more)
theorem par_jump_0a169ab7c630 : JumpDefect [(3, 3), (6, 7)]
    [(0, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1991/0xxx/635#par:10: amending text
theorem par_jump_43f775847220 : JumpDefect [(8, 8), (15, 15), (17, 17)]
    [(0, 8, 15), (1, 15, 17)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1991/0xxx/653#par:49: amending text, suffix or variant
theorem par_jump_8e34fe16dde6 : JumpDefect [(3, 3), (5, 5), (26, 26)]
    [(0, 3, 5), (1, 5, 26)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1991/0xxx/714#par:3: amending text
theorem par_jump_09a9e782b6b4 : JumpDefect [(2, 2), (11, 11)]
    [(0, 2, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1991/0xxx/754#par:71: amending text (+ 2 more)
theorem par_jump_8f9cd0839d10 : JumpDefect [(1, 1), (7, 8)]
    [(0, 1, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1991/0xxx/754#par:73: amending text (+ 4 more)
theorem par_jump_cf27fafacd68 : JumpDefect [(4, 5), (8, 8)]
    [(1, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1991/1xxx/1024#par:3: amending text
theorem par_jump_293303d62f02 : JumpDefect [(2, 2), (4, 6), (17, 17)]
    [(0, 2, 4), (3, 6, 17)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1991/1xxx/1375#text: amending text
theorem par_jump_e36e3b2b0a80 : JumpDefect [(7, 7), (9, 9), (11, 11)]
    [(0, 7, 9), (1, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1991/1xxx/1417#par:35: amending text
theorem par_jump_95dcd7289663 : JumpDefect [(3, 4), (12, 12)]
    [(1, 4, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1991/1xxx/1417#par:43: amending text (+ 4 more)
theorem par_jump_4271936a1c7d : JumpDefect [(6, 6), (8, 9)]
    [(0, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1991/1xxx/1441#par:2: amending text (+ 1 more)
theorem par_jump_21d533574801 : JumpDefect [(7, 7), (9, 10)]
    [(0, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1991/1xxx/1688#par:46: amending text
theorem par_jump_2bf255fa3f0f : JumpDefect [(3, 3), (5, 5), (10, 11)]
    [(0, 3, 5), (1, 5, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1991/1xxx/1742#par:34: amending text (+ 5 more)
theorem par_jump_5cce0db20734 : JumpDefect [(5, 5), (8, 8)]
    [(0, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1992/0xxx/29#text: amending text (+ 3 more)
theorem par_jump_a01f960124dd : JumpDefect [(3, 3), (6, 8)]
    [(0, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1992/0xxx/324#text: amending text (+ 1 more)
theorem par_jump_671d1913d836 : JumpDefect [(4, 4), (8, 10)]
    [(0, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1992/0xxx/479#par:17: suffix or variant, amending text (+ 1 more)
theorem par_jump_ba3608b3fadc : JumpDefect [(1, 1), (7, 7), (10, 10)]
    [(0, 1, 7), (1, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1992/0xxx/537#text: amending text (+ 3 more)
theorem par_jump_f1af194dc4d8 : JumpDefect [(1, 1), (8, 8)]
    [(0, 1, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1992/0xxx/589#par:13: suffix or variant (+ 5 more)
theorem par_jump_00ed4dcacea0 : JumpDefect [(1, 1), (6, 7)]
    [(0, 1, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1992/0xxx/746#par:14: amending text (+ 1 more)
theorem par_jump_5e95fa9e522f : JumpDefect [(4, 5), (7, 9)]
    [(1, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1992/0xxx/773#par:7: amending text
theorem par_jump_a923303ada0c : JumpDefect [(5, 5), (19, 22)]
    [(0, 5, 19)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1992/0xxx/786#par:26: amending text (+ 4 more)
theorem par_jump_37c54bbed48e : JumpDefect [(5, 5), (10, 10)]
    [(0, 5, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1992/0xxx/79#par:51: amending text (+ 1 read wrongly)
theorem par_jump_980d1c5d0829 : JumpDefect [(1, 2), (9, 9)]
    [(1, 2, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1992/1xxx/1539#par:5: amending text (+ 3 more)
theorem par_jump_c968b9ee9b3f : JumpDefect [(1, 1), (5, 7)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1992/1xxx/1539#par:8: amending text
theorem par_jump_0fb81ac28eca : JumpDefect [(2, 2), (4, 4), (8, 8), (13, 16)]
    [(0, 2, 4), (1, 4, 8), (2, 8, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1992/1xxx/1541#par:6: amending text (+ 1 more)
theorem par_jump_d1cc22f78266 : JumpDefect [(9, 9), (12, 13)]
    [(0, 9, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1992/1xxx/1630#par:12: amending text
theorem par_jump_2f7f8b6c9b8b : JumpDefect [(8, 8), (25, 25)]
    [(0, 8, 25)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1993/0xxx/163#par:25: amending text
theorem par_jump_ac412d2de819 : JumpDefect [(15, 15), (17, 17)]
    [(0, 15, 17)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1993/0xxx/180#text: amending text; list corrected: cut where another list begins
theorem par_jump_d8af2cb080ac : JumpDefect [(3, 4), (6, 8), (10, 12), (15, 16), (19, 21)]
    [(1, 4, 6), (4, 8, 10), (7, 12, 15), (9, 16, 19)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1993/0xxx/195#par:16: amending text
theorem par_jump_1688027daf97 : JumpDefect [(3, 3), (5, 5), (9, 10)]
    [(0, 3, 5), (1, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1993/0xxx/195#par:37: amending text
theorem par_jump_15b00ba0f150 : JumpDefect [(6, 6), (22, 24)]
    [(0, 6, 22)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1993/0xxx/223#par:60: amending text
theorem par_jump_b3f8cb849433 : JumpDefect [(1, 1), (7, 7), (9, 9)]
    [(0, 1, 7), (1, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1993/0xxx/504#par:17: amending text
theorem par_jump_24fc3151d44c : JumpDefect [(17, 17), (20, 21), (23, 23)]
    [(0, 17, 20), (2, 21, 23)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1993/0xxx/571#text: amending text (+ 1 more)
theorem par_jump_248789f4f39f : JumpDefect [(3, 3), (7, 7), (9, 9)]
    [(0, 3, 7), (1, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1993/0xxx/686#par:6: amending text
theorem par_jump_62663dab613b : JumpDefect [(4, 4), (7, 7), (12, 12)]
    [(0, 4, 7), (1, 7, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1993/0xxx/687#par:4: amending text
theorem par_jump_74a773611751 : JumpDefect [(5, 5), (8, 9)]
    [(0, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1993/0xxx/730#par:12: amending text
theorem par_jump_333862080c72 : JumpDefect [(1, 1), (3, 3), (20, 20), (31, 31), (49, 49)]
    [(0, 1, 3), (1, 3, 20), (2, 20, 31), (3, 31, 49)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1993/0xxx/748#par:17: amending text
theorem par_jump_9e5a376346bf : JumpDefect [(1, 2), (4, 5), (9, 9)]
    [(1, 2, 4), (3, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1993/1xxx/1122#par:5: amending text (+ 4 more)
theorem par_jump_6b54e2ad0c88 : JumpDefect [(3, 3), (8, 8)]
    [(0, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1993/1xxx/1122#par:6: amending text (+ 1 more)
theorem par_jump_948e5be99acc : JumpDefect [(3, 3), (9, 9)]
    [(0, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1993/1xxx/1391#par:1: amending text
theorem par_jump_77e371ece4df : JumpDefect [(12, 12), (15, 15), (25, 28)]
    [(0, 12, 15), (1, 15, 25)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1993/1xxx/1453#par:4: amending text (+ 1 more)
theorem par_jump_168fd319f674 : JumpDefect [(3, 3), (6, 10)]
    [(0, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1993/1xxx/1490#par:2: amending text (+ 1 more)
theorem par_jump_b4b8aa5f0268 : JumpDefect [(1, 1), (3, 3), (6, 8)]
    [(0, 1, 3), (1, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1995/0xxx/822#text: amending text (+ 13 more, 1 read wrongly)
theorem par_jump_1eab19c69b1d : JumpDefect [(1, 1), (7, 7)]
    [(0, 1, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1993/1xxx/1561#par:24: amending text (+ 1 more)
theorem par_jump_9207e433d3fd : JumpDefect [(1, 1), (3, 4), (7, 7)]
    [(0, 1, 3), (2, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1994/0xxx/917#text: amending text
theorem par_jump_b7060f0fc5ec : JumpDefect [(6, 7), (12, 12), (18, 28)]
    [(1, 7, 12), (2, 12, 18)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1994/1xxx/1286#par:4: amending text (+ 1 more)
theorem par_jump_4decf4b0ff49 : JumpDefect [(13, 13), (15, 15)]
    [(0, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1994/1xxx/1317#par:5: amending text (+ 1 more)
theorem par_jump_9877e6b09561 : JumpDefect [(9, 9), (14, 14)]
    [(0, 9, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1994/1xxx/1334#par:61: amending text (+ 1 more)
theorem par_jump_cbad1aee9167 : JumpDefect [(1, 1), (4, 4), (6, 8)]
    [(0, 1, 4), (1, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1994/1xxx/1375#par:32: amending text
theorem par_jump_5759278f1ee5 : JumpDefect [(3, 4), (6, 6), (8, 8)]
    [(1, 4, 6), (2, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1994/1xxx/1465#par:92: amending text
theorem par_jump_34d18203d28a : JumpDefect [(15, 15), (19, 19)]
    [(0, 15, 19)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1994/1xxx/1486#par:94: amending text
theorem par_jump_3bfa7e60fa0b : JumpDefect [(8, 9), (11, 22)]
    [(1, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1995/0xxx/217#par:64: amending text
theorem par_jump_85c9502c86e9 : JumpDefect [(3, 3), (9, 10)]
    [(0, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1995/0xxx/262#pre: amending text
theorem par_jump_c0df93688591 : JumpDefect [(2, 5), (7, 7)]
    [(3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1995/0xxx/337#text: amending text
theorem par_jump_e2a977e6b440 : JumpDefect [(24, 24), (29, 30)]
    [(0, 24, 29)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1995/0xxx/555#par:64: amending text (+ 2 more)
theorem par_jump_28f72ea92531 : JumpDefect [(1, 2), (6, 6)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1995/0xxx/748#par:2: amending text
theorem par_jump_fb8b8f167c12 : JumpDefect [(11, 11), (18, 18), (20, 20)]
    [(0, 11, 18), (1, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1995/0xxx/849#par:46: amending text (+ 2 more)
theorem par_jump_0aeff286f091 : JumpDefect [(6, 6), (9, 9)]
    [(0, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1995/0xxx/900#par:16: amending text
theorem par_jump_1601228d5829 : JumpDefect [(4, 4), (6, 6), (9, 11)]
    [(0, 4, 6), (1, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1995/1xxx/1151#par:39: amending text (+ 1 more)
theorem par_jump_923caac27476 : JumpDefect [(1, 1), (4, 6)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1995/1xxx/1151#par:40: amending text
theorem par_jump_2f1f2ee9cd48 : JumpDefect [(1, 1), (4, 7)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1995/1xxx/1162#par:3: amending text
theorem par_jump_4bab6dfe15de : JumpDefect [(8, 8), (13, 13), (15, 16)]
    [(0, 8, 13), (1, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1995/1xxx/1239#par:2: amending text (+ 1 more)
theorem par_jump_5483128b3747 : JumpDefect [(3, 3), (15, 15)]
    [(0, 3, 15)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1995/1xxx/1333#par:92: amending text (+ 1 more)
theorem par_jump_1aa54a7abd22 : JumpDefect [(8, 8), (14, 14)]
    [(0, 8, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1995/1xxx/1651#par:6: suffix or variant
theorem par_jump_ac6c3e152bf0 : JumpDefect [(6, 6), (19, 21)]
    [(0, 6, 19)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1995/1xxx/1701#par:7: amending text
theorem par_jump_1c34e7fe558c : JumpDefect [(2, 2), (9, 16)]
    [(0, 2, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1995/1xxx/1701#par:17: amending text
theorem par_jump_2b68d7d1b42d : JumpDefect [(1, 1), (5, 10)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1995/1xxx/1767#par:71: amending text
theorem par_jump_96ea0e1bdfcb : JumpDefect [(1, 4), (6, 10)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1995/1xxx/1767#par:94: amending text
theorem par_jump_5e0888f9a915 : JumpDefect [(2, 2), (9, 9), (21, 22)]
    [(0, 2, 9), (1, 9, 21)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1995/1xxx/1772#text: amending text; list corrected: numbers printed inside a line put back
theorem par_jump_f56926aca0ec : JumpDefect [(2, 5), (14, 14)]
    [(3, 5, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1996/0xxx/121#par:2: amending text
theorem par_jump_46f62471a1cc : JumpDefect [(17, 17), (23, 25)]
    [(0, 17, 23)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1996/0xxx/194#text: amending text
theorem par_jump_71459ff9cf2c : JumpDefect [(1, 1), (5, 5), (8, 8)]
    [(0, 1, 5), (1, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1996/0xxx/306#par:1: amending text
theorem par_jump_9fcc26e2114d : JumpDefect [(3, 3), (6, 6), (8, 9)]
    [(0, 3, 6), (1, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1996/0xxx/429#par:108: amending text
theorem par_jump_c3b5c1d71900 : JumpDefect [(2, 2), (11, 13)]
    [(0, 2, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1996/0xxx/755#par:2: amending text
theorem par_jump_2236375baf7a : JumpDefect [(1, 1), (6, 6), (8, 11)]
    [(0, 1, 6), (1, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1996/0xxx/922#par:2: amending text (+ 1 more)
theorem par_jump_ff4a78f8b1e6 : JumpDefect [(3, 3), (11, 13)]
    [(0, 3, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1996/0xxx/981#par:6: suffix or variant (+ 1 more, 1 read wrongly)
theorem par_jump_413c32837250 : JumpDefect [(2, 2), (12, 12)]
    [(0, 2, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1997/0xxx/147#par:9: amending text
theorem par_jump_8ed17b9bb867 : JumpDefect [(2, 2), (5, 5), (8, 8), (11, 14)]
    [(0, 2, 5), (1, 5, 8), (2, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1997/0xxx/221#par:19: amending text
theorem par_jump_da5c8b55c6b1 : JumpDefect [(10, 10), (13, 13), (27, 27)]
    [(0, 10, 13), (1, 13, 27)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1997/0xxx/248#par:14: amending text
theorem par_jump_752e5caeeee9 : JumpDefect [(2, 2), (8, 10)]
    [(0, 2, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1997/0xxx/311#par:10: amending text
theorem par_jump_896bf12a20d7 : JumpDefect [(5, 5), (9, 9), (15, 15), (68, 68), (75, 75)]
    [(0, 5, 9), (1, 9, 15), (2, 15, 68), (3, 68, 75)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1997/0xxx/321#par:8: amending text
theorem par_jump_86ab951be5ac : JumpDefect [(4, 4), (10, 10)]
    [(0, 4, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1997/0xxx/414#par:2: amending text
theorem par_jump_b8e9bf752fc5 : JumpDefect [(2, 2), (4, 5), (11, 14)]
    [(0, 2, 4), (2, 5, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1997/0xxx/611#par:4~14: amending text
theorem par_jump_9b9cf4fd8d16 : JumpDefect [(2, 3), (6, 10)]
    [(1, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1997/0xxx/611#par:5~12: amending text
theorem par_jump_b28bb819a083 : JumpDefect [(1, 1), (3, 4), (7, 7), (9, 12)]
    [(0, 1, 3), (2, 4, 7), (3, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1997/0xxx/706#text: amending text
theorem par_jump_e68203952bb7 : JumpDefect [(1, 1), (9, 11)]
    [(0, 1, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1997/0xxx/730#par:2: amending text
theorem par_jump_481e7b08a147 : JumpDefect [(10, 10), (12, 13), (15, 16)]
    [(0, 10, 12), (2, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1997/0xxx/96#par:3: amending text
theorem par_jump_e2159f1c38df : JumpDefect [(2, 2), (7, 7), (13, 13), (17, 18), (20, 21)]
    [(0, 2, 7), (1, 7, 13), (2, 13, 17), (4, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1997/0xxx/985#par:1: amending text
theorem par_jump_16c4b651d298 : JumpDefect [(3, 3), (5, 5), (8, 8), (10, 10), (12, 16)]
    [(0, 3, 5), (1, 5, 8), (2, 8, 10), (3, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1997/1xxx/1033#text: suffix or variant
theorem par_jump_76c2ce1906ee : JumpDefect [(6, 6), (26, 26)]
    [(0, 6, 26)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1997/1xxx/1310#par:8: amending text
theorem par_jump_6a1caa78f11f : JumpDefect [(7, 7), (23, 23)]
    [(0, 7, 23)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1997/1xxx/1340#par:76: amending text (+ 4 more)
theorem par_jump_01b5fe416f89 : JumpDefect [(3, 3), (7, 8)]
    [(0, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1998/0xxx/134#par:90: amending text, suffix or variant
theorem par_jump_e2f7a40d7cbf : JumpDefect [(3, 5), (9, 9), (16, 16)]
    [(2, 5, 9), (3, 9, 16)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1998/0xxx/346#par:1: amending text (+ 1 more)
theorem par_jump_f636c599a572 : JumpDefect [(2, 2), (4, 6)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1998/0xxx/362#par:7: amending text (+ 1 more, 1 read wrongly)
theorem par_jump_1b80917f5314 : JumpDefect [(1, 2), (7, 7)]
    [(1, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1998/0xxx/366#par:6: amending text
theorem par_jump_d20352bd2883 : JumpDefect [(3, 4), (8, 10)]
    [(1, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1998/0xxx/4#par:13: amending text
theorem par_jump_d3bc0d7a947e : JumpDefect [(2, 4), (6, 6)]
    [(2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1998/0xxx/683#par:6: amending text
theorem par_jump_02a0475ca057 : JumpDefect [(11, 11), (13, 13), (15, 18)]
    [(0, 11, 13), (1, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1998/0xxx/821#par:6: amending text (+ 1 more)
theorem par_jump_bf099d00caea : JumpDefect [(9, 9), (11, 11)]
    [(0, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1998/0xxx/825#text: amending text
theorem par_jump_e9a17c90d4c8 : JumpDefect [(3, 4), (27, 27), (30, 30)]
    [(1, 4, 27), (2, 27, 30)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1998/0xxx/847#par:2: amending text
theorem par_jump_4040cf602173 : JumpDefect [(13, 14), (22, 22)]
    [(1, 14, 22)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1998/0xxx/894#text: amending text (+ 4 more, 2 read wrongly)
theorem par_jump_fa7d4348fcf9 : JumpDefect [(1, 1), (3, 3), (5, 5)]
    [(0, 1, 3), (1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1998/0xxx/915#text: amending text
theorem par_jump_78d2c9b8fa69 : JumpDefect [(5, 5), (10, 10), (12, 12)]
    [(0, 5, 10), (1, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1998/0xxx/916#pre: amending text
theorem par_jump_4e213b07d2ea : JumpDefect [(9, 10), (12, 12)]
    [(1, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1998/1xxx/1016#par:7: amending text
theorem par_jump_653c1059dd8d : JumpDefect [(1, 2), (7, 8)]
    [(1, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1998/1xxx/1040#par:8: amending text (+ 1 more)
theorem par_jump_55d88bff08ae : JumpDefect [(3, 3), (13, 13)]
    [(0, 3, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1998/1xxx/1213#par:2: amending text
theorem par_jump_014f7824c69c : JumpDefect [(2, 3), (9, 10), (13, 13)]
    [(1, 3, 9), (3, 10, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1999/0xxx/137#par:2: amending text
theorem par_jump_fe1124b5ee0f : JumpDefect [(2, 2), (4, 4), (6, 6)]
    [(0, 2, 4), (1, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1999/0xxx/258#par:1: amending text
theorem par_jump_cb7ca4c14459 : JumpDefect [(4, 4), (7, 9)]
    [(0, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1999/0xxx/263#par:1: amending text
theorem par_jump_3d9dc6602506 : JumpDefect [(2, 2), (5, 5), (7, 8)]
    [(0, 2, 5), (1, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1999/0xxx/355#par:16: amending text
theorem par_jump_72dd11f09cdb : JumpDefect [(4, 4), (6, 7), (11, 11)]
    [(0, 4, 6), (2, 7, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1999/0xxx/559#par:12: amending text
theorem par_jump_1c82ea162c56 : JumpDefect [(2, 2), (5, 6), (8, 8)]
    [(0, 2, 5), (2, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1999/0xxx/763#par:94: amending text
theorem par_jump_ac940b53e409 : JumpDefect [(9, 9), (21, 21)]
    [(0, 9, 21)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1999/0xxx/906#text: amending text
theorem par_jump_d8c913332a6d : JumpDefect [(72, 72), (75, 91)]
    [(0, 72, 75)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1999/1xxx/1053#text: amending text
theorem par_jump_9020b15f1e81 : JumpDefect [(10, 10), (12, 13), (15, 15)]
    [(0, 10, 12), (2, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1999/1xxx/1064#par:4: amending text
theorem par_jump_0bad5c2b4bd2 : JumpDefect [(3, 3), (12, 12), (14, 14), (16, 16), (20, 22)]
    [(0, 3, 12), (1, 12, 14), (2, 14, 16), (3, 16, 20)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1999/1xxx/1099#par:2: amending text
theorem par_jump_c505d66ee828 : JumpDefect [(5, 5), (9, 10)]
    [(0, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2000/0xxx/255#par:5: suffix or variant, amending text; list corrected: numbers printed inside a
--   line put back
theorem par_jump_1d633b12467a : JumpDefect [(1, 1), (6, 7), (9, 11)]
    [(0, 1, 6), (2, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2000/0xxx/255#par:9: amending text (+ 4 more)
theorem par_jump_d57ca07f2a38 : JumpDefect [(8, 8), (10, 10)]
    [(0, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2000/0xxx/362#text: amending text
theorem par_jump_5c37e2d8cbde : JumpDefect [(6, 6), (8, 9), (16, 16), (22, 22)]
    [(0, 6, 8), (2, 9, 16), (3, 16, 22)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2000/0xxx/435#par:1: amending text
theorem par_jump_bcbfed252071 : JumpDefect [(8, 8), (15, 19)]
    [(0, 8, 15)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2000/0xxx/44#par:3: amending text
theorem par_jump_45b4e20027dd : JumpDefect [(1, 1), (3, 4), (9, 10)]
    [(0, 1, 3), (2, 4, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2000/0xxx/56#par:14: amending text
theorem par_jump_152d304cf32b : JumpDefect [(5, 5), (8, 11)]
    [(0, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2000/0xxx/612#par:2: amending text
theorem par_jump_c66417fc052f : JumpDefect [(1, 2), (6, 6), (12, 12)]
    [(1, 2, 6), (2, 6, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2000/0xxx/738#par:63: amending text (+ 1 more)
theorem par_jump_7bbdfd700286 : JumpDefect [(1, 1), (5, 8)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2000/0xxx/781#text: amending text (+ 3 more)
theorem par_jump_6fc0df3a81ef : JumpDefect [(5, 5), (7, 8)]
    [(0, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2000/1xxx/1170#text: amending text
theorem par_jump_a9895d635946 : JumpDefect [(4, 6), (12, 12)]
    [(2, 6, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2001/0xxx/331#par:17: amending text (+ 1 more)
theorem par_jump_9a7725d93528 : JumpDefect [(6, 6), (12, 12)]
    [(0, 6, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2001/0xxx/555#par:1: amending text
theorem par_jump_1ee6b2b34e26 : JumpDefect [(3, 5), (7, 7)]
    [(2, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2001/0xxx/555#par:16: amending text
theorem par_jump_caece2c99672 : JumpDefect [(2, 3), (9, 9)]
    [(1, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2001/0xxx/61#par:17: amending text
theorem par_jump_43e8d90c5ec8 : JumpDefect [(2, 2), (6, 8)]
    [(0, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2001/1xxx/1487#par:8: amending text (+ 2 more)
theorem par_jump_748904ad4c5c : JumpDefect [(7, 7), (10, 10)]
    [(0, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2002/0xxx/247#par:5: amending text
theorem par_jump_3442dffadbc0 : JumpDefect [(7, 7), (9, 10), (14, 14)]
    [(0, 7, 9), (2, 10, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2002/0xxx/349#text: amending text
theorem par_jump_01e72b093e13 : JumpDefect [(5, 5), (7, 8), (12, 12)]
    [(0, 5, 7), (2, 8, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2002/0xxx/489#par:3: amending text
theorem par_jump_de5b8864226b : JumpDefect [(2, 2), (5, 7)]
    [(0, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2002/0xxx/489#par:4: amending text (+ 1 more)
theorem par_jump_6ba602f5a7b5 : JumpDefect [(6, 6), (13, 13)]
    [(0, 6, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2002/0xxx/49#par:6~3: amending text
theorem par_jump_81248826ccc4 : JumpDefect [(3, 3), (5, 6), (8, 10)]
    [(0, 3, 5), (2, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2002/0xxx/498#par:2: amending text
theorem par_jump_b18bb5912717 : JumpDefect [(3, 3), (7, 9)]
    [(0, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2002/0xxx/50#text: amending text
theorem par_jump_04fcce1a5e02 : JumpDefect [(3, 3), (5, 6), (9, 10)]
    [(0, 3, 5), (2, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2002/0xxx/620#par:6: amending text
theorem par_jump_e317b0e96cb5 : JumpDefect [(1, 3), (8, 8), (11, 11)]
    [(2, 3, 8), (3, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2002/0xxx/620#par:15: amending text
theorem par_jump_b740b7e853ea : JumpDefect [(2, 2), (5, 5), (7, 7), (9, 9)]
    [(0, 2, 5), (1, 5, 7), (2, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2002/0xxx/91#par:9: amending text
theorem par_jump_e80c02fb6516 : JumpDefect [(8, 8), (11, 11), (13, 13)]
    [(0, 8, 11), (1, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2002/0xxx/910#par:23: amending text
theorem par_jump_20194855af84 : JumpDefect [(5, 6), (8, 8)]
    [(1, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2002/1xxx/1168#par:2: amending text
theorem par_jump_e2c9a60bc251 : JumpDefect [(6, 6), (8, 8), (11, 17)]
    [(0, 6, 8), (1, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2002/1xxx/1293#par:2: amending text
theorem par_jump_2d8a334e7da7 : JumpDefect [(4, 6), (10, 10)]
    [(2, 6, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2002/1xxx/1360#par:92: amending text
theorem par_jump_382093aedb5e : JumpDefect [(1, 2), (4, 4), (7, 7), (9, 9), (11, 11), (13, 14), (22, 22)]
    [(1, 2, 4), (2, 4, 7), (3, 7, 9), (4, 9, 11), (5, 11, 13), (7, 14, 22)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2003/0xxx/365#par:3: amending text
theorem par_jump_ff9379ac4fb4 : JumpDefect [(5, 5), (11, 18)]
    [(0, 5, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2003/0xxx/960#par:10: amending text, suffix or variant
theorem par_jump_c0b55ac099f3 : JumpDefect [(1, 2), (5, 5), (13, 14), (20, 20), (25, 25), (39, 39), (51, 51), (54, 55), (77, 77)]
    [(1, 2, 5), (2, 5, 13), (4, 14, 20), (5, 20, 25), (6, 25, 39), (7, 39, 51), (8, 51, 54), (10, 55, 77)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2003/0xxx/962#text: amending text
theorem par_jump_e23991fe8f5c : JumpDefect [(8, 8), (10, 10), (12, 13), (19, 19)]
    [(0, 8, 10), (1, 10, 12), (3, 13, 19)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2003/1xxx/1112#par:2: amending text (+ 1 more)
theorem par_jump_0dd43d1a42eb : JumpDefect [(9, 9), (13, 13)]
    [(0, 9, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2003/1xxx/1125#par:6: amending text
theorem par_jump_7309b8852d6c : JumpDefect [(5, 5), (8, 10)]
    [(0, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2003/1xxx/1200#par:32: amending text; list corrected: numbers printed inside a line put back
theorem par_jump_90313b87b3a0 : JumpDefect [(1, 1), (6, 12)]
    [(0, 1, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2004/0xxx/224#par:2: amending text
theorem par_jump_904bcb386097 : JumpDefect [(1, 1), (8, 15)]
    [(0, 1, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2004/0xxx/305#par:10: amending text (+ 2 more)
theorem par_jump_7ff4a12c40ba : JumpDefect [(1, 1), (9, 10)]
    [(0, 1, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2004/0xxx/527#text: amending text
theorem par_jump_ae419c452ac8 : JumpDefect [(1, 4), (17, 17), (19, 19)]
    [(3, 4, 17), (4, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2004/0xxx/529#text: amending text
theorem par_jump_8ce190740dba : JumpDefect [(2, 2), (11, 11), (13, 13)]
    [(0, 2, 11), (1, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2004/0xxx/543#par:2: amending text
theorem par_jump_4a84fb57cb77 : JumpDefect [(4, 6), (10, 10), (18, 18), (20, 24)]
    [(2, 6, 10), (3, 10, 18), (4, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2004/0xxx/68#par:27: amending text
theorem par_jump_82db94fadb68 : JumpDefect [(4, 4), (18, 18), (28, 28), (40, 40)]
    [(0, 4, 18), (1, 18, 28), (2, 28, 40)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2004/0xxx/68#par:30: amending text
theorem par_jump_5573ad9ce5fb : JumpDefect [(7, 8), (10, 10), (12, 22)]
    [(1, 8, 10), (2, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2004/0xxx/707#par:1: amending text
theorem par_jump_625575bf7dd9 : JumpDefect [(4, 5), (9, 9)]
    [(1, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2004/0xxx/709#par:1~2: amending text
theorem par_jump_09a48c8cc313 : JumpDefect [(4, 5), (10, 10)]
    [(1, 5, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2004/0xxx/713#par:4: amending text
theorem par_jump_3de4fe7b4514 : JumpDefect [(1, 2), (8, 8), (10, 10)]
    [(1, 2, 8), (2, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2004/0xxx/996#text: amending text
theorem par_jump_519c51798b35 : JumpDefect [(3, 4), (7, 8), (10, 12)]
    [(1, 4, 7), (3, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2004/1xxx/1172#par:3: amending text (+ 2 more)
theorem par_jump_f1562815b58d : JumpDefect [(3, 3), (12, 13)]
    [(0, 3, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2004/1xxx/1317#par:15: amending text
theorem par_jump_7f3bf83dfaf0 : JumpDefect [(2, 4), (9, 9)]
    [(2, 4, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2004/1xxx/1317#par:16: amending text
theorem par_jump_9e8011fe19cd : JumpDefect [(2, 3), (8, 8), (13, 14), (16, 16), (19, 19)]
    [(1, 3, 8), (2, 8, 13), (4, 14, 16), (5, 16, 19)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2004/1xxx/1317#par:17: amending text
theorem par_jump_b9935663f3c2 : JumpDefect [(1, 1), (3, 4), (7, 7), (12, 12)]
    [(0, 1, 3), (2, 4, 7), (3, 7, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2004/1xxx/1317#par:20: amending text
theorem par_jump_e522cc358a10 : JumpDefect [(1, 1), (3, 8)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2004/1xxx/1317#par:31: amending text (+ 2 more)
theorem par_jump_44d2f60b0108 : JumpDefect [(3, 3), (5, 6)]
    [(0, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2005/0xxx/142#par:39: amending text
theorem par_jump_d2e7108f92ef : JumpDefect [(12, 12), (14, 15)]
    [(0, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2005/0xxx/142#par:63: amending text
theorem par_jump_ec05954300d8 : JumpDefect [(1, 1), (4, 5), (8, 10)]
    [(0, 1, 4), (2, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2005/0xxx/285#text: amending text
theorem par_jump_9308d50a51bd : JumpDefect [(2, 3), (10, 10)]
    [(1, 3, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2005/0xxx/349#text: amending text
theorem par_jump_8c8825da2407 : JumpDefect [(1, 1), (27, 27), (30, 30), (34, 34), (37, 37), (44, 44), (82, 82)]
    [(0, 1, 27), (1, 27, 30), (2, 30, 34), (3, 34, 37), (4, 37, 44), (5, 44, 82)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2005/0xxx/398#par:2: amending text
theorem par_jump_0562fb1e3982 : JumpDefect [(1, 1), (24, 26)]
    [(0, 1, 24)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2005/1xxx/1263#par:8: amending text
theorem par_jump_b586c6035e6e : JumpDefect [(10, 11), (13, 13), (15, 15)]
    [(1, 11, 13), (2, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2005/1xxx/1281#text: amending text
theorem par_jump_b0af31092ed7 : JumpDefect [(4, 5), (7, 10), (12, 13), (17, 18)]
    [(1, 5, 7), (5, 10, 12), (7, 13, 17)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2006/0xxx/458#par:2: amending text (+ 2 more)
theorem par_jump_0cbdf309158d : JumpDefect [(2, 2), (6, 7)]
    [(0, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2006/0xxx/636#par:9: amending text
theorem par_jump_ef3d11ecd2ee : JumpDefect [(2, 2), (6, 7), (13, 13)]
    [(0, 2, 6), (2, 7, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2006/0xxx/68#par:3: amending text
theorem par_jump_4ffa150fca09 : JumpDefect [(2, 2), (7, 7), (9, 9)]
    [(0, 2, 7), (1, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2006/0xxx/935#text: amending text
theorem par_jump_7dc29fdc1fc5 : JumpDefect [(3, 4), (7, 7), (9, 9), (12, 14)]
    [(1, 4, 7), (2, 7, 9), (3, 9, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2006/1xxx/1059#par:2: amending text
theorem par_jump_6b4bc068a959 : JumpDefect [(3, 3), (13, 15)]
    [(0, 3, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2006/1xxx/1292#par:179: amending text (+ 3 more)
theorem par_jump_69d9dbfab61e : JumpDefect [(1, 1), (9, 9)]
    [(0, 1, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2006/1xxx/1293#par:4: amending text
theorem par_jump_cd75d8a1a240 : JumpDefect [(3, 5), (8, 8), (10, 10)]
    [(2, 5, 8), (3, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2006/1xxx/1293#par:68: amending text
theorem par_jump_a3347e14b5cc : JumpDefect [(1, 2), (9, 11)]
    [(1, 2, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2006/1xxx/1446#par:2: amending text
theorem par_jump_4ccda842fdc7 : JumpDefect [(5, 5), (9, 14)]
    [(0, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2007/0xxx/235#par:12: amending text
theorem par_jump_818531740b6a : JumpDefect [(1, 1), (7, 10)]
    [(0, 1, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2007/0xxx/350#par:15: amending text
theorem par_jump_9adeff9d8249 : JumpDefect [(1, 2), (4, 4), (8, 9)]
    [(1, 2, 4), (2, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2007/0xxx/505#par:10: amending text
theorem par_jump_077969d43217 : JumpDefect [(47, 47), (70, 71)]
    [(0, 47, 70)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2007/0xxx/618#par:8: amending text
theorem par_jump_8b35f02d6777 : JumpDefect [(1, 1), (5, 5), (8, 14)]
    [(0, 1, 5), (1, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2007/0xxx/618#par:10: amending text
theorem par_jump_c3ebb640c861 : JumpDefect [(6, 6), (8, 8), (10, 11)]
    [(0, 6, 8), (1, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2007/0xxx/626#par:14: amending text
theorem par_jump_47b838991e9a : JumpDefect [(5, 6), (9, 11)]
    [(1, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2007/0xxx/649#par:34: amending text
theorem par_jump_98fd373e0309 : JumpDefect [(10, 11), (13, 13)]
    [(1, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2007/0xxx/69#par:4: amending text
theorem par_jump_20ec8257aac5 : JumpDefect [(1, 1), (5, 9)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2007/0xxx/703#par:4: amending text
theorem par_jump_0915a7572342 : JumpDefect [(3, 4), (26, 29)]
    [(1, 4, 26)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2007/0xxx/862#text: amending text
theorem par_jump_76d4c0de0c53 : JumpDefect [(9, 9), (18, 19)]
    [(0, 9, 18)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2007/1xxx/1245#par:3: amending text
theorem par_jump_6e3f40860f1a : JumpDefect [(7, 7), (10, 10), (16, 17)]
    [(0, 7, 10), (1, 10, 16)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2007/1xxx/1465#par:4: amending text
theorem par_jump_7b54cc63bbe6 : JumpDefect [(3, 3), (7, 7), (13, 20)]
    [(0, 3, 7), (1, 7, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2007/1xxx/1497#par:8: amending text
theorem par_jump_ff704a209954 : JumpDefect [(7, 7), (15, 16)]
    [(0, 7, 15)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2008/0xxx/271#par:2: amending text
theorem par_jump_77b1ae810fbc : JumpDefect [(10, 12), (15, 15), (18, 19)]
    [(2, 12, 15), (3, 15, 18)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2008/0xxx/342#par:3: amending text, suffix or variant
theorem par_jump_c648377d8445 : JumpDefect [(1, 1), (4, 4), (7, 10)]
    [(0, 1, 4), (1, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2008/0xxx/342#par:63: amending text
theorem par_jump_2f82ef66380d : JumpDefect [(1, 2), (4, 5), (7, 8)]
    [(1, 2, 4), (3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2008/0xxx/490#par:2: amending text
theorem par_jump_8f2907738ca0 : JumpDefect [(10, 10), (18, 18)]
    [(0, 10, 18)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2008/0xxx/525#par:2: amending text
theorem par_jump_99bee09b5522 : JumpDefect [(1, 2), (5, 6), (8, 8), (14, 16)]
    [(1, 2, 5), (3, 6, 8), (4, 8, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2008/0xxx/617#par:36: amending text
theorem par_jump_fd1deded37bb : JumpDefect [(1, 1), (3, 3), (14, 16)]
    [(0, 1, 3), (1, 3, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2008/0xxx/732#par:1: amending text
theorem par_jump_896167cd08e6 : JumpDefect [(5, 5), (8, 8), (10, 11)]
    [(0, 5, 8), (1, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2008/0xxx/737#par:94: amending text
theorem par_jump_3a1cd1b59431 : JumpDefect [(12, 12), (14, 14), (22, 23)]
    [(0, 12, 14), (1, 14, 22)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2008/0xxx/74#par:16: amending text (+ 1 more)
theorem par_jump_a24bdd23b48f : JumpDefect [(21, 21), (23, 23)]
    [(0, 21, 23)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2008/0xxx/843#par:1: amending text
theorem par_jump_5fd1ba475a70 : JumpDefect [(13, 13), (18, 18), (20, 21)]
    [(0, 13, 18), (1, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2008/0xxx/848#text: amending text
theorem par_jump_04baff1f13b2 : JumpDefect [(3, 3), (7, 7), (12, 12), (18, 19)]
    [(0, 3, 7), (1, 7, 12), (2, 12, 18)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2008/0xxx/946#par:92: amending text
theorem par_jump_213e85e0668d : JumpDefect [(1, 1), (6, 6), (8, 8), (10, 10), (12, 13), (15, 15), (19, 19)]
    [(0, 1, 6), (1, 6, 8), (2, 8, 10), (3, 10, 12), (5, 13, 15), (6, 15, 19)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2008/1xxx/1077#par:16: amending text (+ 1 more)
theorem par_jump_6e4f79f49d14 : JumpDefect [(3, 3), (8, 9)]
    [(0, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2009/0xxx/250#par:5: amending text (+ 3 more)
theorem par_jump_ae09b5782222 : JumpDefect [(2, 2), (7, 7)]
    [(0, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2009/0xxx/265#par:2: amending text
theorem par_jump_c8193c5d74b2 : JumpDefect [(5, 6), (11, 11)]
    [(1, 6, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2009/0xxx/321#par:3: amending text
theorem par_jump_9d9b6daa119e : JumpDefect [(4, 5), (8, 8), (11, 11)]
    [(1, 5, 8), (2, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2009/0xxx/398#par:2: amending text
theorem par_jump_8d7e433b36cf : JumpDefect [(3, 4), (11, 11)]
    [(1, 4, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2009/0xxx/646#par:37: amending text
theorem par_jump_b8954eb56f9e : JumpDefect [(5, 5), (14, 14)]
    [(0, 5, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2009/0xxx/968#par:3: amending text
theorem par_jump_16dc4c6420e0 : JumpDefect [(2, 2), (5, 5), (9, 13)]
    [(0, 2, 5), (1, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2009/1xxx/1055#par:2: amending text
theorem par_jump_11de09b8495d : JumpDefect [(5, 5), (21, 21)]
    [(0, 5, 21)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2009/1xxx/1059#par:3: amending text
theorem par_jump_ffd498473d21 : JumpDefect [(7, 8), (13, 13), (16, 17)]
    [(1, 8, 13), (2, 13, 16)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2009/1xxx/1070#par:1: amending text
theorem par_jump_bf5e3dfa731a : JumpDefect [(30, 30), (32, 32), (37, 37)]
    [(0, 30, 32), (1, 32, 37)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2009/1xxx/1165#par:18: amending text
theorem par_jump_33a6bb98e7dc : JumpDefect [(4, 4), (13, 13), (17, 17)]
    [(0, 4, 13), (1, 13, 17)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2009/1xxx/1286#par:2: amending text
theorem par_jump_09f4f5375a32 : JumpDefect [(1, 1), (4, 4), (6, 6), (9, 9)]
    [(0, 1, 4), (1, 4, 6), (2, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2009/1xxx/1349#text: amending text
theorem par_jump_23eac13786f5 : JumpDefect [(2, 3), (5, 5), (7, 7), (9, 12), (14, 17), (19, 19), (22, 22)]
    [(1, 3, 5), (2, 5, 7), (3, 7, 9), (7, 12, 14), (11, 17, 19), (12, 19, 22)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2009/1xxx/1359#par:94: amending text
theorem par_jump_361c73874bae : JumpDefect [(12, 12), (14, 17)]
    [(0, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2009/1xxx/1660#par:14: amending text
theorem par_jump_1b6e115350e6 : JumpDefect [(1, 4), (7, 9)]
    [(3, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2009/1xxx/1735#par:6: amending text
theorem par_jump_3f813ba64645 : JumpDefect [(5, 5), (7, 7), (11, 11), (15, 15)]
    [(0, 5, 7), (1, 7, 11), (2, 11, 15)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2010/0xxx/301#par:6: amending text
theorem par_jump_a1e4509f266a : JumpDefect [(5, 5), (10, 10), (13, 13)]
    [(0, 5, 10), (1, 10, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2010/0xxx/303#par:2: amending text
theorem par_jump_b4266a45163e : JumpDefect [(12, 12), (20, 20)]
    [(0, 12, 20)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2010/0xxx/312#par:7: amending text
theorem par_jump_78258acedc2a : JumpDefect [(3, 3), (8, 8), (13, 16)]
    [(0, 3, 8), (1, 8, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2010/0xxx/326#par:6: amending text
theorem par_jump_61ae46542807 : JumpDefect [(3, 3), (7, 7), (12, 13)]
    [(0, 3, 7), (1, 7, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2010/0xxx/404#text: amending text (+ 1 more)
theorem par_jump_035ed042e50e : JumpDefect [(6, 6), (11, 11)]
    [(0, 6, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2010/0xxx/457#par:2: amending text
theorem par_jump_9f8346473b5e : JumpDefect [(6, 6), (8, 8), (14, 14)]
    [(0, 6, 8), (1, 8, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2010/0xxx/469#par:4: amending text
theorem par_jump_cf9ab64fcff5 : JumpDefect [(2, 2), (13, 15)]
    [(0, 2, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2010/0xxx/57#par:10: amending text
theorem par_jump_d64897893694 : JumpDefect [(4, 4), (8, 8), (12, 12), (15, 15)]
    [(0, 4, 8), (1, 8, 12), (2, 12, 15)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2010/0xxx/625#par:16: amending text
theorem par_jump_fb569f7813b5 : JumpDefect [(361, 361), (363, 363)]
    [(0, 361, 363)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2010/0xxx/814#par:2: amending text
theorem par_jump_1c60392f6a1a : JumpDefect [(10, 10), (15, 17), (20, 20)]
    [(0, 10, 15), (3, 17, 20)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2010/1xxx/1060#text: amending text
theorem par_jump_20c730410b16 : JumpDefect [(11, 11), (15, 15), (18, 18)]
    [(0, 11, 15), (1, 15, 18)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2010/1xxx/1138#par:2: amending text
theorem par_jump_73076e6a3292 : JumpDefect [(1, 3), (5, 7), (9, 10), (12, 14), (17, 17), (20, 35)]
    [(2, 3, 5), (5, 7, 9), (7, 10, 12), (10, 14, 17), (11, 17, 20)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2010/1xxx/1243#par:2: amending text
theorem par_jump_4fc6735ee011 : JumpDefect [(4, 4), (9, 9), (18, 19)]
    [(0, 4, 9), (1, 9, 18)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2010/1xxx/1357#par:45: amending text (+ 2 more)
theorem par_jump_a8a00fe4867f : JumpDefect [(4, 4), (8, 9)]
    [(0, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2010/1xxx/1400#par:2: amending text
theorem par_jump_8dd71990c8cf : JumpDefect [(2, 2), (5, 5), (15, 20)]
    [(0, 2, 5), (1, 5, 15)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2011/0xxx/165#par:22: amending text
theorem par_jump_7892c5897557 : JumpDefect [(2, 2), (12, 13)]
    [(0, 2, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2011/0xxx/165#par:23: amending text
theorem par_jump_cd5c52a402f1 : JumpDefect [(5, 5), (8, 8), (10, 10)]
    [(0, 5, 8), (1, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2011/0xxx/259#par:4: amending text (+ 1 more)
theorem par_jump_3caa1b80d964 : JumpDefect [(9, 10), (13, 13)]
    [(1, 10, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2011/0xxx/272#par:2: amending text
theorem par_jump_e96e38725078 : JumpDefect [(1, 1), (4, 4), (6, 11)]
    [(0, 1, 4), (1, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2011/0xxx/399#par:2: amending text (+ 1 more)
theorem par_jump_3ef459a64129 : JumpDefect [(6, 6), (10, 11)]
    [(0, 6, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2011/0xxx/400#par:2: amending text
theorem par_jump_0a136f4af3a1 : JumpDefect [(6, 6), (11, 12)]
    [(0, 6, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2011/0xxx/513#text: amending text
theorem par_jump_944e0fde8450 : JumpDefect [(9, 9), (19, 19)]
    [(0, 9, 19)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2011/0xxx/607#text: suffix or variant, amending text
theorem par_jump_26af6b82979a : JumpDefect [(8, 8), (17, 17), (25, 27)]
    [(0, 8, 17), (1, 17, 25)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2011/0xxx/874#par:19: amending text (+ 1 more)
theorem par_jump_a2154932b51d : JumpDefect [(3, 3), (10, 10)]
    [(0, 3, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2011/0xxx/910#par:2: amending text
theorem par_jump_49cb25dbadb5 : JumpDefect [(9, 9), (41, 43)]
    [(0, 9, 41)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2011/1xxx/1025#par:3: amending text
theorem par_jump_291c8dbdcfad : JumpDefect [(2, 2), (4, 5), (12, 13)]
    [(0, 2, 4), (2, 5, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2011/1xxx/1180#par:2: amending text (+ 1 more)
theorem par_jump_67562c6203f8 : JumpDefect [(4, 4), (12, 12)]
    [(0, 4, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2011/1xxx/1219#par:2: amending text
theorem par_jump_5b22b533587b : JumpDefect [(6, 6), (8, 8), (10, 10)]
    [(0, 6, 8), (1, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2011/1xxx/1283#par:2: amending text
theorem par_jump_007ff8a45abe : JumpDefect [(1, 1), (4, 4), (12, 16)]
    [(0, 1, 4), (1, 4, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2011/1xxx/1448#text: amending text
theorem par_jump_3e7c04963e64 : JumpDefect [(14, 14), (32, 32), (40, 40)]
    [(0, 14, 32), (1, 32, 40)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2011/1xxx/1490#par:2: amending text; list corrected: numbers printed inside a line put back
theorem par_jump_a01244a2c935 : JumpDefect [(1, 4), (6, 6), (9, 11), (14, 20)]
    [(3, 4, 6), (4, 6, 9), (7, 11, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2011/1xxx/1494#par:1: amending text
theorem par_jump_2eae4a297a4c : JumpDefect [(2, 2), (18, 18)]
    [(0, 2, 18)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2011/1xxx/1550#text: amending text
theorem par_jump_e85bac3d0851 : JumpDefect [(25, 25), (40, 41)]
    [(0, 25, 40)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2011/1xxx/1575#par:17: amending text
theorem par_jump_793d1ba74940 : JumpDefect [(7, 7), (13, 14)]
    [(0, 7, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2012/0xxx/294#text: amending text
theorem par_jump_931a46bce036 : JumpDefect [(7, 7), (9, 9), (12, 13)]
    [(0, 7, 9), (1, 9, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2012/0xxx/308#text: amending text
theorem par_jump_9eb906e7f200 : JumpDefect [(3, 3), (7, 8), (13, 13)]
    [(0, 3, 7), (2, 8, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2012/0xxx/42#par:12: amending text
theorem par_jump_f674fb5f3a6c : JumpDefect [(10, 10), (20, 21)]
    [(0, 10, 20)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2012/0xxx/653#par:1: amending text
theorem par_jump_a5c0d999eed1 : JumpDefect [(7, 8), (11, 11)]
    [(1, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2012/0xxx/765#par:2: amending text
theorem par_jump_daa5696a90cf : JumpDefect [(8, 8), (12, 12), (14, 14)]
    [(0, 8, 12), (1, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2012/0xxx/918#par:5: amending text
theorem par_jump_fc704e6ad1e1 : JumpDefect [(10, 11), (14, 15)]
    [(1, 11, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2012/0xxx/918#par:2~3: amending text
theorem par_jump_1434fef18c5d : JumpDefect [(11, 11), (18, 18)]
    [(0, 11, 18)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2012/0xxx/92#par:3: amending text
theorem par_jump_343467acb2f8 : JumpDefect [(1, 1), (5, 6), (8, 8), (10, 10)]
    [(0, 1, 5), (2, 6, 8), (3, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2012/1xxx/1008#par:14~2: amending text
theorem par_jump_851ae2c117cb : JumpDefect [(2, 2), (4, 8)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2012/1xxx/1081#par:3: amending text
theorem par_jump_2b337cc88b16 : JumpDefect [(2, 2), (12, 14)]
    [(0, 2, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2012/1xxx/1084#par:15: amending text
theorem par_jump_6907b57adea7 : JumpDefect [(8, 8), (10, 11)]
    [(0, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2012/1xxx/1087#text: amending text
theorem par_jump_8b0f2b7d9f1f : JumpDefect [(1, 1), (4, 4), (9, 9)]
    [(0, 1, 4), (1, 4, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2013/0xxx/249#text: amending text
theorem par_jump_4221cf36eff6 : JumpDefect [(2, 2), (9, 9)]
    [(0, 2, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2013/0xxx/262#par:2: amending text
theorem par_jump_be21fc807b1a : JumpDefect [(5, 5), (11, 11), (16, 17)]
    [(0, 5, 11), (1, 11, 16)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2013/0xxx/262#par:7: amending text
theorem par_jump_2f32a371857b : JumpDefect [(3, 7), (12, 14)]
    [(4, 7, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2013/0xxx/323#par:2: amending text
theorem par_jump_62c5f97c64bb : JumpDefect [(27, 27), (30, 32)]
    [(0, 27, 30)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2013/0xxx/361#par:18: amending text
theorem par_jump_1929a2efc009 : JumpDefect [(1, 1), (4, 4), (7, 7)]
    [(0, 1, 4), (1, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2013/0xxx/432#par:10: amending text
theorem par_jump_2028344790c5 : JumpDefect [(2, 2), (6, 6), (13, 16)]
    [(0, 2, 6), (1, 6, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2013/0xxx/638#par:18: amending text
theorem par_jump_f28d5bb4b5b7 : JumpDefect [(10, 10), (14, 15)]
    [(0, 10, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2013/0xxx/686#par:2: amending text
theorem par_jump_e3a5b6521a9e : JumpDefect [(11, 11), (17, 19)]
    [(0, 11, 17)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2013/0xxx/755#par:1: amending text (+ 1 more)
theorem par_jump_49f057cff89b : JumpDefect [(5, 5), (12, 13)]
    [(0, 5, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2013/0xxx/834#par:6: amending text
theorem par_jump_465b2a2a2a1d : JumpDefect [(1, 1), (5, 5), (8, 8), (11, 11)]
    [(0, 1, 5), (1, 5, 8), (2, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2013/0xxx/95#par:2: amending text
theorem par_jump_86b4373a423e : JumpDefect [(4, 5), (13, 13), (15, 15), (26, 29)]
    [(1, 5, 13), (2, 13, 15), (3, 15, 26)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2013/0xxx/95#par:39: amending text
theorem par_jump_7370ad879607 : JumpDefect [(2, 2), (5, 5), (9, 9)]
    [(0, 2, 5), (1, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2013/0xxx/956#par:3: amending text
theorem par_jump_9ace119697da : JumpDefect [(3, 3), (8, 8), (13, 14)]
    [(0, 3, 8), (1, 8, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2013/1xxx/1181#par:3: amending text (+ 1 more)
theorem par_jump_4f7fe796dfb6 : JumpDefect [(1, 1), (8, 9)]
    [(0, 1, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2013/1xxx/1182#par:22: amending text
theorem par_jump_f9e1f388f3ac : JumpDefect [(1, 2), (10, 10), (14, 14), (17, 18)]
    [(1, 2, 10), (2, 10, 14), (3, 14, 17)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2013/1xxx/1243#par:6: amending text
theorem par_jump_35f8c44185ee : JumpDefect [(7, 7), (13, 13)]
    [(0, 7, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2013/1xxx/1246#par:92: amending text
theorem par_jump_fce0cc9d07c3 : JumpDefect [(14, 14), (16, 16), (25, 26)]
    [(0, 14, 16), (1, 16, 25)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2013/1xxx/1270#text: amending text (+ 1 more)
theorem par_jump_4d608dab6a7f : JumpDefect [(5, 5), (19, 19)]
    [(0, 5, 19)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2013/1xxx/1277#par:5: amending text
theorem par_jump_c52c5178d023 : JumpDefect [(3, 3), (5, 5), (7, 7), (11, 11)]
    [(0, 3, 5), (1, 5, 7), (2, 7, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2013/1xxx/1282#par:2: amending text
theorem par_jump_58e7c5887213 : JumpDefect [(1, 1), (7, 7), (11, 11)]
    [(0, 1, 7), (1, 7, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2014/0xxx/163#par:2: suffix or variant
theorem par_jump_b1d108ebdda8 : JumpDefect [(1, 1), (4, 4), (19, 23)]
    [(0, 1, 4), (1, 4, 19)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2014/0xxx/170#par:4: amending text
theorem par_jump_03a295ba648d : JumpDefect [(4, 4), (11, 12)]
    [(0, 4, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2014/0xxx/170#par:5: amending text
theorem par_jump_33827fb3dca6 : JumpDefect [(10, 10), (23, 26)]
    [(0, 10, 23)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2014/0xxx/170#par:6: amending text
theorem par_jump_6a7ed02bbb2f : JumpDefect [(4, 4), (7, 7), (14, 14), (17, 17)]
    [(0, 4, 7), (1, 7, 14), (2, 14, 17)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2014/0xxx/171#par:1: amending text
theorem par_jump_dfcebca2545f : JumpDefect [(2, 2), (18, 19)]
    [(0, 2, 18)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2014/0xxx/251#par:3: amending text
theorem par_jump_b64605d93296 : JumpDefect [(1, 1), (4, 9)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2014/0xxx/347#par:18: amending text
theorem par_jump_fceb518214ba : JumpDefect [(8, 8), (10, 10), (14, 15)]
    [(0, 8, 10), (1, 10, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2014/0xxx/511#par:5: amending text
theorem par_jump_feffa87ea303 : JumpDefect [(5, 5), (7, 7), (13, 14)]
    [(0, 5, 7), (1, 7, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2014/0xxx/60#par:6: amending text
theorem par_jump_b8d7af1f69df : JumpDefect [(1, 3), (5, 5), (7, 7), (14, 18)]
    [(2, 3, 5), (3, 5, 7), (4, 7, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2014/0xxx/704#par:4: amending text
theorem par_jump_e193e74e1bad : JumpDefect [(2, 2), (5, 5), (9, 9), (11, 13), (17, 18)]
    [(0, 2, 5), (1, 5, 9), (2, 9, 11), (5, 13, 17)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2014/0xxx/711#par:2: amending text
theorem par_jump_bc24ba6ee66e : JumpDefect [(1, 2), (8, 8)]
    [(1, 2, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2014/0xxx/752#par:2: amending text
theorem par_jump_15f5c158d08d : JumpDefect [(13, 13), (17, 18)]
    [(0, 13, 17)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2014/0xxx/752#par:14: amending text
theorem par_jump_194b90eca66c : JumpDefect [(2, 3), (10, 12)]
    [(1, 3, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2014/0xxx/849#par:1: amending text
theorem par_jump_4f2661486b91 : JumpDefect [(3, 3), (12, 12), (36, 36)]
    [(0, 3, 12), (1, 12, 36)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2014/0xxx/878#par:2: amending text
theorem par_jump_711c7260de4a : JumpDefect [(6, 6), (16, 16), (21, 21), (30, 30)]
    [(0, 6, 16), (1, 16, 21), (2, 21, 30)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2014/0xxx/879#par:2: amending text
theorem par_jump_89cd9a703528 : JumpDefect [(13, 13), (15, 15), (23, 25), (42, 42)]
    [(0, 13, 15), (1, 15, 23), (4, 25, 42)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2014/0xxx/901#text: amending text
theorem par_jump_fc84144a25a4 : JumpDefect [(1, 2), (6, 6), (9, 10)]
    [(1, 2, 6), (2, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2014/0xxx/937#par:3: amending text
theorem par_jump_58e589030775 : JumpDefect [(6, 6), (20, 21), (23, 23)]
    [(0, 6, 20), (2, 21, 23)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2014/0xxx/998#par:2: amending text
theorem par_jump_bca0d80bd832 : JumpDefect [(41, 42), (45, 45)]
    [(1, 42, 45)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2014/1xxx/1042#par:96: amending text
theorem par_jump_00209569aef9 : JumpDefect [(5, 5), (23, 23)]
    [(0, 5, 23)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2014/1xxx/1123#par:10: amending text
theorem par_jump_d9bd3bf32cd5 : JumpDefect [(2, 3), (7, 11)]
    [(1, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2014/1xxx/1176#par:5: amending text
theorem par_jump_7a9e0a802205 : JumpDefect [(4, 4), (11, 11), (25, 25)]
    [(0, 4, 11), (1, 11, 25)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2014/1xxx/1361#par:8: amending text
theorem par_jump_34d3be550c72 : JumpDefect [(1, 1), (7, 9)]
    [(0, 1, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2015/0xxx/101#par:2: amending text
theorem par_jump_731a1996e57e : JumpDefect [(4, 5), (14, 14)]
    [(1, 5, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2015/0xxx/76#par:5: amending text
theorem par_jump_70dba3a160bd : JumpDefect [(2, 3), (13, 14)]
    [(1, 3, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2015/0xxx/876#par:114: amending text (+ 1 more)
theorem par_jump_800d00fda976 : JumpDefect [(2, 2), (10, 10)]
    [(0, 2, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2015/0xxx/883#par:7: amending text
theorem par_jump_438fc159ce25 : JumpDefect [(3, 3), (11, 11)]
    [(0, 3, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2015/1xxx/1265#par:2: amending text
theorem par_jump_0e8c447102a7 : JumpDefect [(2, 3), (19, 20)]
    [(1, 3, 19)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2015/1xxx/1394#par:2: amending text
theorem par_jump_efdb25fa5b7d : JumpDefect [(8, 9), (32, 43)]
    [(1, 9, 32)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2015/1xxx/1464#text: amending text (+ 1 more)
theorem par_jump_a4dd92ac3127 : JumpDefect [(4, 4), (22, 23)]
    [(0, 4, 22)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2015/1xxx/1479#text: amending text
theorem par_jump_d13b67582e02 : JumpDefect [(9, 10), (20, 23)]
    [(1, 10, 20)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2015/1xxx/1521#par:2: amending text
theorem par_jump_6cd0172ace65 : JumpDefect [(13, 13), (32, 32)]
    [(0, 13, 32)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2015/1xxx/1609#par:3: amending text
theorem par_jump_a2391c67fb4d : JumpDefect [(2, 2), (7, 7), (18, 18)]
    [(0, 2, 7), (1, 7, 18)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2015/1xxx/1752#par:3~2: amending text
theorem par_jump_2e8a9e1d59e4 : JumpDefect [(1, 4), (7, 7)]
    [(3, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2015/1xxx/1752#par:3~3: amending text
theorem par_jump_11c9303d8415 : JumpDefect [(1, 2), (4, 4), (6, 7)]
    [(1, 2, 4), (2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2016/0xxx/305#par:94: suffix or variant
theorem par_jump_cc79cd22cbe2 : JumpDefect [(12, 12), (18, 21)]
    [(0, 12, 18)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2016/0xxx/442#par:9: amending text
theorem par_jump_1aa419386a81 : JumpDefect [(1, 1), (6, 6), (9, 9)]
    [(0, 1, 6), (1, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2016/0xxx/456#par:3: amending text
theorem par_jump_e051d468520a : JumpDefect [(17, 17), (40, 40)]
    [(0, 17, 40)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2016/0xxx/501#par:3: amending text
theorem par_jump_e571f4f798c2 : JumpDefect [(6, 7), (16, 16)]
    [(1, 7, 16)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2016/0xxx/520#par:5: amending text
theorem par_jump_f15e47d0c59e : JumpDefect [(6, 6), (27, 28)]
    [(0, 6, 27)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2016/0xxx/61#par:178: amending text
theorem par_jump_6a1eda00f669 : JumpDefect [(1, 1), (20, 20)]
    [(0, 1, 20)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2016/0xxx/731#par:3: amending text
theorem par_jump_789a1692587e : JumpDefect [(12, 12), (14, 16)]
    [(0, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2016/0xxx/870#par:3: amending text
theorem par_jump_b6ad76471690 : JumpDefect [(1, 3), (5, 5), (8, 8), (10, 10)]
    [(2, 3, 5), (3, 5, 8), (4, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2016/0xxx/917#par:2: amending text
theorem par_jump_35b081dac9df : JumpDefect [(11, 11), (17, 17), (30, 30)]
    [(0, 11, 17), (1, 17, 30)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2016/0xxx/937#par:11: amending text
theorem par_jump_4e80f771314e : JumpDefect [(1, 1), (5, 5), (9, 10)]
    [(0, 1, 5), (1, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2016/0xxx/940#par:3: amending text
theorem par_jump_92919dab1c90 : JumpDefect [(4, 4), (9, 10)]
    [(0, 4, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2016/1xxx/1074#par:3: amending text
theorem par_jump_5517ff494480 : JumpDefect [(4, 4), (34, 34)]
    [(0, 4, 34)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2016/1xxx/1336#par:5: amending text
theorem par_jump_4c5756afb427 : JumpDefect [(24, 24), (30, 31)]
    [(0, 24, 30)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2016/1xxx/1442#par:10: amending text
theorem par_jump_f255df8a6892 : JumpDefect [(1, 1), (5, 5), (12, 13)]
    [(0, 1, 5), (1, 5, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2016/1xxx/1459#par:2: amending text
theorem par_jump_c317149884b0 : JumpDefect [(9, 10), (17, 17), (19, 19)]
    [(1, 10, 17), (2, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2016/1xxx/1486#par:2: amending text; list corrected: numbers printed inside a line put back
theorem par_jump_6c74b4fd4826 : JumpDefect [(2, 5), (7, 7), (10, 11)]
    [(3, 5, 7), (4, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2016/1xxx/1546#par:1: amending text
theorem par_jump_5a9aa3b29472 : JumpDefect [(8, 8), (11, 11)]
    [(0, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2017/0xxx/169#par:24: amending text
theorem par_jump_a96b840b0415 : JumpDefect [(6, 6), (9, 12)]
    [(0, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2017/0xxx/177#par:4: amending text
theorem par_jump_38e9888ceede : JumpDefect [(10, 10), (22, 22)]
    [(0, 10, 22)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2017/0xxx/275#par:2: amending text
theorem par_jump_8a76f4aba832 : JumpDefect [(25, 25), (36, 36)]
    [(0, 25, 36)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2017/0xxx/32#par:2: amending text
theorem par_jump_3ae2568c34a1 : JumpDefect [(8, 8), (13, 15)]
    [(0, 8, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2017/0xxx/454#text: amending text
theorem par_jump_d7d00737d37a : JumpDefect [(13, 13), (20, 21)]
    [(0, 13, 20)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2017/0xxx/492#par:2: amending text
theorem par_jump_19f78ceba9a7 : JumpDefect [(11, 11), (21, 22)]
    [(0, 11, 21)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2017/0xxx/507#par:3: amending text
theorem par_jump_1374f7b2f8fe : JumpDefect [(10, 10), (20, 20), (24, 24), (30, 31)]
    [(0, 10, 20), (1, 20, 24), (2, 24, 30)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2017/0xxx/704#par:2: amending text
theorem par_jump_742714eed67d : JumpDefect [(14, 14), (23, 23)]
    [(0, 14, 23)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2017/0xxx/763#par:2: amending text
theorem par_jump_cbfb20f37e69 : JumpDefect [(9, 10), (13, 13), (15, 17)]
    [(1, 10, 13), (2, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2017/0xxx/797#par:2: amending text
theorem par_jump_c0a2b8785fc6 : JumpDefect [(6, 6), (37, 38)]
    [(0, 6, 37)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2017/0xxx/821#par:3: amending text
theorem par_jump_04309fcad9d2 : JumpDefect [(17, 18), (25, 26)]
    [(1, 18, 25)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2017/0xxx/893#par:5: amending text
theorem par_jump_e71e80945cc6 : JumpDefect [(10, 10), (23, 23)]
    [(0, 10, 23)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2017/0xxx/905#par:3: amending text; list corrected: cut where another list begins
theorem par_jump_4ba066845f21 : JumpDefect [(5, 5), (13, 14)]
    [(0, 5, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2017/1xxx/1071#par:4: amending text
theorem par_jump_2f6ad421be94 : JumpDefect [(6, 6), (9, 10)]
    [(0, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2017/1xxx/1071#par:5: amending text
theorem par_jump_a8f1529eb6a9 : JumpDefect [(3, 3), (6, 6), (10, 10), (31, 33)]
    [(0, 3, 6), (1, 6, 10), (2, 10, 31)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2017/1xxx/1071#par:6: amending text
theorem par_jump_e55ce50cb119 : JumpDefect [(12, 12), (18, 19)]
    [(0, 12, 18)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2017/1xxx/1077#par:2: amending text
theorem par_jump_b2f0f3a67b74 : JumpDefect [(12, 12), (14, 14), (21, 22)]
    [(0, 12, 14), (1, 14, 21)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2018/0xxx/207#par:3: amending text
theorem par_jump_6865ab6a5b13 : JumpDefect [(12, 12), (19, 20), (22, 22)]
    [(0, 12, 19), (2, 20, 22)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2018/0xxx/318#par:13: amending text
theorem par_jump_21724700681a : JumpDefect [(3, 3), (15, 15), (17, 17)]
    [(0, 3, 15), (1, 15, 17)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2018/0xxx/319#par:19: amending text
theorem par_jump_716339baa84b : JumpDefect [(6, 6), (14, 14)]
    [(0, 6, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2018/0xxx/340#text: amending text
theorem par_jump_15eb44863d25 : JumpDefect [(1, 1), (3, 3), (6, 7)]
    [(0, 1, 3), (1, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2018/0xxx/404#par:6: amending text
theorem par_jump_8a2153b46dbd : JumpDefect [(21, 21), (23, 24)]
    [(0, 21, 23)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2018/0xxx/467#par:2: amending text
theorem par_jump_c9d29435e619 : JumpDefect [(5, 5), (16, 16), (28, 28), (30, 30)]
    [(0, 5, 16), (1, 16, 28), (2, 28, 30)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2018/0xxx/604#par:24: amending text (+ 1 more)
theorem par_jump_e35cc0859a69 : JumpDefect [(17, 17), (20, 20)]
    [(0, 17, 20)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2018/0xxx/787#par:2: amending text
theorem par_jump_2ce96244ac51 : JumpDefect [(10, 10), (22, 25)]
    [(0, 10, 22)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2018/0xxx/787#par:4: amending text
theorem par_jump_6b34a225f562 : JumpDefect [(1, 1), (6, 6), (12, 12), (15, 17)]
    [(0, 1, 6), (1, 6, 12), (2, 12, 15)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2018/0xxx/95#par:3: amending text (+ 1 more)
theorem par_jump_34ea334558ac : JumpDefect [(11, 11), (13, 14)]
    [(0, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2018/0xxx/984#par:2~7: amending text
theorem par_jump_3088bd4e98e9 : JumpDefect [(10, 10), (21, 21)]
    [(0, 10, 21)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2018/1xxx/1311#par:18: amending text
theorem par_jump_727c4c4d6747 : JumpDefect [(416, 417), (426, 426)]
    [(1, 417, 426)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2018/1xxx/1379#par:1: amending text (+ 1 more)
theorem par_jump_f231f9dd5950 : JumpDefect [(11, 11), (17, 17)]
    [(0, 11, 17)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2019/0xxx/169#par:2: amending text
theorem par_jump_ca05298f98f0 : JumpDefect [(38, 38), (43, 46)]
    [(0, 38, 43)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2019/0xxx/170#par:2: amending text
theorem par_jump_23445940dbe1 : JumpDefect [(4, 6), (10, 10), (35, 36)]
    [(2, 6, 10), (3, 10, 35)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2019/0xxx/171#par:3: amending text
theorem par_jump_054a60e31122 : JumpDefect [(1, 1), (9, 9), (11, 11), (13, 16)]
    [(0, 1, 9), (1, 9, 11), (2, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2019/0xxx/176#par:13: amending text
theorem par_jump_ddd57bd0ae77 : JumpDefect [(4, 4), (8, 8), (16, 16), (18, 19), (21, 25)]
    [(0, 4, 8), (1, 8, 16), (2, 16, 18), (4, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2019/0xxx/215#par:5: amending text
theorem par_jump_8a14093070f4 : JumpDefect [(6, 6), (10, 10), (34, 35)]
    [(0, 6, 10), (1, 10, 34)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2019/0xxx/320#text: amending text
theorem par_jump_e16ff899d64a : JumpDefect [(1, 2), (13, 14)]
    [(1, 2, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2019/0xxx/361#par:16: amending text
theorem par_jump_373d8ac36206 : JumpDefect [(9, 9), (17, 17)]
    [(0, 9, 17)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2019/0xxx/366#par:2: amending text
theorem par_jump_27b10e52528b : JumpDefect [(19, 19), (25, 27)]
    [(0, 19, 25)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2019/0xxx/371#par:151: amending text
theorem par_jump_9acc98393a9c : JumpDefect [(1, 1), (3, 3), (7, 7)]
    [(0, 1, 3), (1, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2019/0xxx/573#par:2: suffix or variant, amending text
theorem par_jump_e799d12deebf : JumpDefect [(1, 1), (22, 22), (24, 26)]
    [(0, 1, 22), (1, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2019/0xxx/584#par:13: amending text
theorem par_jump_f495d32e0a22 : JumpDefect [(2, 2), (4, 4), (6, 6), (15, 16)]
    [(0, 2, 4), (1, 4, 6), (2, 6, 15)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2019/0xxx/783#par:2: amending text
theorem par_jump_9cae719f1058 : JumpDefect [(17, 17), (24, 24)]
    [(0, 17, 24)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2019/0xxx/785#text: amending text
theorem par_jump_0ca9a24f7b2a : JumpDefect [(13, 14), (16, 16)]
    [(1, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2019/0xxx/786#par:97: amending text
theorem par_jump_1335454e0be1 : JumpDefect [(8, 9), (11, 11)]
    [(1, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2019/0xxx/795#par:5: amending text (+ 1 more)
theorem par_jump_96f94b67cbe7 : JumpDefect [(2, 3), (6, 8)]
    [(1, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2019/0xxx/803#par:19: amending text
theorem par_jump_36f4d6e606bf : JumpDefect [(2, 3), (7, 7), (10, 10)]
    [(1, 3, 7), (2, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2019/1xxx/1213#par:6: amending text
theorem par_jump_a8b94d28a4aa : JumpDefect [(2, 2), (9, 9), (12, 12)]
    [(0, 2, 9), (1, 9, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2019/1xxx/1332#text: amending text
theorem par_jump_0be7b1d1b9a8 : JumpDefect [(25, 25), (32, 32)]
    [(0, 25, 32)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2019/1xxx/1337#par:1: amending text
theorem par_jump_514181e55ad6 : JumpDefect [(32, 32), (38, 38)]
    [(0, 32, 38)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2019/1xxx/1337#par:2: amending text
theorem par_jump_5ec3ef115091 : JumpDefect [(9, 9), (24, 26)]
    [(0, 9, 24)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2019/1xxx/1381#par:10: amending text
theorem par_jump_4203858410bc : JumpDefect [(7, 8), (10, 10)]
    [(1, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2019/1xxx/1397#par:3: amending text
theorem par_jump_c62cd5c91f5c : JumpDefect [(2, 2), (8, 8), (22, 22)]
    [(0, 2, 8), (1, 8, 22)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2019/1xxx/1459#par:10: amending text
theorem par_jump_5411f8e17e1d : JumpDefect [(1, 2), (6, 10)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2019/1xxx/1467#par:17: amending text
theorem par_jump_b2a0f54620ef : JumpDefect [(11, 12), (14, 16)]
    [(1, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2019/1xxx/1471#par:78: amending text
theorem par_jump_7255b021edc5 : JumpDefect [(4, 5), (12, 12)]
    [(1, 5, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2019/1xxx/1475#text: amending text
theorem par_jump_5da03e22deb6 : JumpDefect [(4, 5), (11, 12)]
    [(1, 5, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2020/0xxx/528#text: amending text
theorem par_jump_6cfbdafda108 : JumpDefect [(7, 8), (10, 12), (14, 15), (17, 18), (20, 21)]
    [(1, 8, 10), (4, 12, 14), (6, 15, 17), (8, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2020/0xxx/568#par:2~2: amending text
theorem par_jump_32db41fb6d02 : JumpDefect [(1, 4), (9, 10)]
    [(3, 4, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2020/0xxx/622#text: amending text
theorem par_jump_e83e0e5f268a : JumpDefect [(5, 5), (24, 24)]
    [(0, 5, 24)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2020/0xxx/628#text: amending text (+ 1 more)
theorem par_jump_4a77c9f04006 : JumpDefect [(3, 3), (12, 12)]
    [(0, 3, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2020/0xxx/711#par:5: amending text (+ 1 more)
theorem par_jump_938397340d09 : JumpDefect [(9, 9), (14, 15)]
    [(0, 9, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2020/0xxx/730#par:2: amending text
theorem par_jump_ff6329516223 : JumpDefect [(1, 1), (8, 10)]
    [(0, 1, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2020/0xxx/741#text: amending text
theorem par_jump_dc8d226f27c6 : JumpDefect [(4, 4), (6, 9), (11, 11)]
    [(0, 4, 6), (4, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2020/0xxx/744#par:2: amending text
theorem par_jump_31487d01a64c : JumpDefect [(4, 4), (6, 8)]
    [(0, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2020/0xxx/912#par:5: amending text (+ 2 more)
theorem par_jump_05333cda2ce7 : JumpDefect [(2, 2), (7, 9)]
    [(0, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2020/0xxx/927#par:24: amending text
theorem par_jump_80779beea4fb : JumpDefect [(1, 1), (6, 6), (8, 8)]
    [(0, 1, 6), (1, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2020/0xxx/947#par:18: amending text
theorem par_jump_b7e445b88099 : JumpDefect [(2, 2), (4, 4), (10, 10)]
    [(0, 2, 4), (1, 4, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2020/1xxx/1008#par:2: amending text
theorem par_jump_85ceee87e280 : JumpDefect [(11, 11), (15, 16), (27, 28)]
    [(0, 11, 15), (2, 16, 27)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2020/1xxx/1207#par:3: suffix or variant
theorem par_jump_4c7ba2a22f0c : JumpDefect [(1, 2), (37, 37)]
    [(1, 2, 37)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2020/1xxx/1254#par:4: amending text
theorem par_jump_b93f1cb62765 : JumpDefect [(8, 8), (21, 22), (27, 27), (29, 30)]
    [(0, 8, 21), (2, 22, 27), (3, 27, 29)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2021/0xxx/233#par:10~2: amending text
theorem par_jump_60453748e803 : JumpDefect [(1, 2), (11, 14)]
    [(1, 2, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2021/0xxx/234#par:4: amending text
theorem par_jump_04de8bb3d50e : JumpDefect [(1, 2), (9, 13)]
    [(1, 2, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2021/0xxx/376#par:4: amending text
theorem par_jump_0757176ce0f5 : JumpDefect [(9, 9), (13, 13), (18, 19)]
    [(0, 9, 13), (1, 13, 18)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2021/0xxx/379#par:40: amending text (+ 1 more)
theorem par_jump_99c90f1109de : JumpDefect [(6, 6), (8, 11)]
    [(0, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2021/0xxx/523#par:11: amending text
theorem par_jump_22880d327de1 : JumpDefect [(5, 6), (11, 15)]
    [(1, 6, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2021/0xxx/524#par:6: amending text
theorem par_jump_827fceb6570e : JumpDefect [(11, 12), (19, 20)]
    [(1, 12, 19)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2021/0xxx/598#par:2: amending text
theorem par_jump_db9dbdc66aae : JumpDefect [(20, 20), (31, 31)]
    [(0, 20, 31)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2021/0xxx/599#par:5: amending text
theorem par_jump_46fcba8e29d8 : JumpDefect [(10, 10), (32, 33)]
    [(0, 10, 32)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2021/0xxx/670#par:2: amending text
theorem par_jump_2f9ec8c0ea57 : JumpDefect [(20, 20), (45, 45)]
    [(0, 20, 45)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2021/0xxx/881#par:9: amending text
theorem par_jump_472c5fcea196 : JumpDefect [(7, 7), (11, 11), (13, 13)]
    [(0, 7, 11), (1, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2021/0xxx/881#par:10: amending text
theorem par_jump_dc2b9f0d13ba : JumpDefect [(4, 4), (9, 11), (13, 13)]
    [(0, 4, 9), (3, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2021/0xxx/957#par:8: amending text
theorem par_jump_2a4d279473b8 : JumpDefect [(4, 4), (10, 10), (17, 17)]
    [(0, 4, 10), (1, 10, 17)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2021/1xxx/1213#par:6: amending text
theorem par_jump_050a9cd08866 : JumpDefect [(9, 9), (19, 24)]
    [(0, 9, 19)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2021/1xxx/1302#par:1~4: amending text
theorem par_jump_a4b88827149b : JumpDefect [(2, 2), (8, 8), (14, 14)]
    [(0, 2, 8), (1, 8, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2021/1xxx/1327#par:2: amending text
theorem par_jump_ee5bdc5b1c17 : JumpDefect [(9, 9), (16, 16), (25, 27)]
    [(0, 9, 16), (1, 16, 25)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2022/0xxx/129#par:1: suffix or variant
theorem par_jump_591da964d5c5 : JumpDefect [(29, 29), (41, 41)]
    [(0, 29, 41)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2022/0xxx/137#par:1: amending text
theorem par_jump_b867a7d2fb5a : JumpDefect [(5, 6), (13, 13)]
    [(1, 6, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2022/0xxx/18#par:5: amending text
theorem par_jump_4c9ee2daa2a5 : JumpDefect [(7, 7), (25, 29)]
    [(0, 7, 25)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2022/0xxx/256#par:37: amending text
theorem par_jump_13239c7ad27b : JumpDefect [(7, 7), (14, 17)]
    [(0, 7, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2022/0xxx/257#par:5: amending text
theorem par_jump_0a42806cc947 : JumpDefect [(15, 15), (29, 29), (32, 32), (35, 36)]
    [(0, 15, 29), (1, 29, 32), (2, 32, 35)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2022/0xxx/277#par:4: suffix or variant, amending text
theorem par_jump_c583e20fa481 : JumpDefect [(2, 2), (4, 6), (12, 12)]
    [(0, 2, 4), (3, 6, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2022/0xxx/318#par:7: amending text
theorem par_jump_7a88b80e7bc3 : JumpDefect [(14, 14), (20, 20)]
    [(0, 14, 20)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2022/0xxx/331#par:13: amending text
theorem par_jump_f15d91d0ba5b : JumpDefect [(1, 3), (6, 6), (8, 8)]
    [(2, 3, 6), (3, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2022/0xxx/331#par:24: amending text
theorem par_jump_9853ed0b8a4f : JumpDefect [(1, 2), (4, 4), (6, 6)]
    [(1, 2, 4), (2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2022/0xxx/416#par:6: amending text
theorem par_jump_550e77671b39 : JumpDefect [(7, 7), (9, 9), (12, 14), (16, 16), (19, 19), (21, 22)]
    [(0, 7, 9), (1, 9, 12), (4, 14, 16), (5, 16, 19), (6, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2022/0xxx/535#par:17: amending text
theorem par_jump_62b28614d349 : JumpDefect [(3, 4), (6, 6), (16, 16)]
    [(1, 4, 6), (2, 6, 16)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2022/0xxx/536#par:2: amending text
theorem par_jump_5689cbd9e119 : JumpDefect [(11, 11), (23, 24), (27, 27)]
    [(0, 11, 23), (2, 24, 27)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2022/0xxx/536#par:4: amending text
theorem par_jump_01aedb5030d0 : JumpDefect [(11, 11), (15, 17)]
    [(0, 11, 15)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2022/0xxx/572#par:123: amending text (+ 2 more)
theorem par_jump_e067666c8583 : JumpDefect [(8, 9), (15, 15)]
    [(1, 9, 15)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2022/0xxx/60#par:42: amending text (+ 1 more)
theorem par_jump_adfb8a960a1c : JumpDefect [(9, 9), (15, 16)]
    [(0, 9, 15)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2022/0xxx/693#par:9: amending text
theorem par_jump_9e56b907a3aa : JumpDefect [(4, 4), (6, 6), (14, 14), (20, 20)]
    [(0, 4, 6), (1, 6, 14), (2, 14, 20)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2022/0xxx/940#par:13: amending text
theorem par_jump_f54a7be092a2 : JumpDefect [(18, 19), (23, 33)]
    [(1, 19, 23)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2022/1xxx/1206#par:40: amending text
theorem par_jump_c6d8456e840c : JumpDefect [(2, 3), (6, 6)]
    [(1, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2022/1xxx/1218#par:2: amending text
theorem par_jump_555a595ee0ed : JumpDefect [(1, 1), (3, 3), (8, 8)]
    [(0, 1, 3), (1, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2022/1xxx/1335#par:2: amending text
theorem par_jump_cc81259c1f70 : JumpDefect [(3, 3), (13, 14)]
    [(0, 3, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2022/1xxx/1337#par:3~3: amending text, suffix or variant
theorem par_jump_64ad3408def0 : JumpDefect [(3, 4), (7, 7), (15, 15)]
    [(1, 4, 7), (2, 7, 15)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2022/1xxx/1337#par:3~4: amending text, suffix or variant
theorem par_jump_6e2a085beb31 : JumpDefect [(3, 4), (7, 7), (16, 16)]
    [(1, 4, 7), (2, 7, 16)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2022/1xxx/1358#par:25: amending text
theorem par_jump_41b903cc5ecf : JumpDefect [(3, 3), (6, 6), (8, 8)]
    [(0, 3, 6), (1, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2023/0xxx/385#par:5: amending text
theorem par_jump_8dbc2d831cda : JumpDefect [(10, 11), (15, 16)]
    [(1, 11, 15)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2023/0xxx/385#par:9: amending text
theorem par_jump_52f24671d205 : JumpDefect [(1, 1), (6, 7), (9, 9), (12, 12)]
    [(0, 1, 6), (2, 7, 9), (3, 9, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2023/0xxx/402#par:13: amending text
theorem par_jump_586511aec538 : JumpDefect [(16, 16), (23, 23), (25, 25), (33, 35)]
    [(0, 16, 23), (1, 23, 25), (2, 25, 33)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2023/0xxx/436#par:89: amending text (+ 1 more)
theorem par_jump_210bdd1ffffb : JumpDefect [(3, 3), (10, 11)]
    [(0, 3, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2023/0xxx/444#par:4: amending text
theorem par_jump_739497344a44 : JumpDefect [(10, 11), (19, 20)]
    [(1, 11, 19)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2023/0xxx/448#par:118: amending text
theorem par_jump_4dcd4b679b78 : JumpDefect [(10, 10), (13, 13), (15, 16)]
    [(0, 10, 13), (1, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2023/0xxx/493#par:2: amending text, suffix or variant
theorem par_jump_a0fce2bb53da : JumpDefect [(5, 5), (7, 7), (19, 19), (23, 23), (54, 54)]
    [(0, 5, 7), (1, 7, 19), (2, 19, 23), (3, 23, 54)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2023/0xxx/497#par:3: amending text, suffix or variant; list corrected: numbers printed inside a
--   line put back
theorem par_jump_3ae52cc082a2 : JumpDefect [(5, 5), (11, 11), (21, 21), (26, 26), (29, 33), (36, 39)]
    [(0, 5, 11), (1, 11, 21), (2, 21, 26), (3, 26, 29), (8, 33, 36)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2023/0xxx/499#par:6: suffix or variant
theorem par_jump_3ea1a0bd101e : JumpDefect [(3, 3), (21, 24)]
    [(0, 3, 21)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2023/0xxx/648#par:31: amending text
theorem par_jump_959c7d9d3b90 : JumpDefect [(6, 9), (12, 12)]
    [(3, 9, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2023/1xxx/1116#par:12: amending text
theorem par_jump_2d4f0f3c5c24 : JumpDefect [(6, 6), (12, 13)]
    [(0, 6, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2023/1xxx/1173#par:2: amending text, suffix or variant
theorem par_jump_dcc6af489aad : JumpDefect [(3, 4), (9, 9), (14, 14), (19, 20), (22, 23)]
    [(1, 4, 9), (2, 9, 14), (3, 14, 19), (5, 20, 22)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2024/0xxx/218#par:2: amending text
theorem par_jump_eae83634de73 : JumpDefect [(1, 1), (21, 22)]
    [(0, 1, 21)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2024/0xxx/273#par:5: amending text
theorem par_jump_92e34a461897 : JumpDefect [(4, 9), (17, 17)]
    [(5, 9, 17)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2024/0xxx/307#par:3: amending text
theorem par_jump_0343a70d1cf1 : JumpDefect [(9, 9), (11, 11), (20, 20)]
    [(0, 9, 11), (1, 11, 20)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2024/0xxx/403#par:5: amending text
theorem par_jump_1d420440779f : JumpDefect [(38, 38), (40, 41)]
    [(0, 38, 40)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2024/0xxx/403#par:71: amending text
theorem par_jump_4f06da78fdbf : JumpDefect [(14, 14), (18, 18)]
    [(0, 14, 18)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2024/0xxx/404#par:11: amending text
theorem par_jump_de289053ece5 : JumpDefect [(4, 4), (15, 18)]
    [(0, 4, 15)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2024/0xxx/405#par:6: suffix or variant, amending text
theorem par_jump_c7b53d6e2e96 : JumpDefect [(3, 3), (12, 12), (14, 14)]
    [(0, 3, 12), (1, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2024/0xxx/414#par:4: amending text
theorem par_jump_78e9b0cc4cd0 : JumpDefect [(4, 4), (11, 11), (20, 21)]
    [(0, 4, 11), (1, 11, 20)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2024/0xxx/442#text: amending text (+ 1 more)
theorem par_jump_bd532e8cd3e6 : JumpDefect [(23, 23), (34, 34)]
    [(0, 23, 34)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2024/0xxx/654#par:4: amending text
theorem par_jump_8574c692ec0e : JumpDefect [(1, 2), (13, 13)]
    [(1, 2, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2024/0xxx/781#text: amending text
theorem par_jump_0c350c70f63d : JumpDefect [(83, 83), (105, 105), (177, 183)]
    [(0, 83, 105), (1, 105, 177)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2024/0xxx/841#par:2: amending text
theorem par_jump_9881f83d6de9 : JumpDefect [(3, 4), (11, 11), (16, 18)]
    [(1, 4, 11), (2, 11, 16)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2025/0xxx/251#par:2: amending text
theorem par_jump_fc1ab4c9684b : JumpDefect [(25, 25), (33, 33)]
    [(0, 25, 33)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2025/0xxx/324#par:2: amending text
theorem par_jump_44c55fa08ebd : JumpDefect [(10, 10), (38, 41)]
    [(0, 10, 38)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2025/0xxx/381#text: amending text
theorem par_jump_ae214c995377 : JumpDefect [(10, 10), (15, 15), (17, 17)]
    [(0, 10, 15), (1, 15, 17)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2025/0xxx/525#par:2: amending text
theorem par_jump_6ccf6ee9fddb : JumpDefect [(4, 4), (16, 16)]
    [(0, 4, 16)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2025/0xxx/525#par:2~4: amending text (+ 1 more)
theorem par_jump_d5ab259cc489 : JumpDefect [(1, 4), (6, 6), (8, 8)]
    [(3, 4, 6), (4, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2025/0xxx/574#par:11: amending text
theorem par_jump_8ba7a5f0dc63 : JumpDefect [(1, 3), (7, 8)]
    [(2, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2025/0xxx/599#text: amending text
theorem par_jump_d129b1b82b6b : JumpDefect [(23, 23), (25, 25)]
    [(0, 23, 25)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2025/0xxx/821#par:4: amending text
theorem par_jump_17b19facbfe6 : JumpDefect [(4, 5), (8, 10)]
    [(1, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2025/0xxx/837#par:3: amending text
theorem par_jump_8528038a12b8 : JumpDefect [(4, 5), (9, 12)]
    [(1, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2025/0xxx/837#par:9: amending text
theorem par_jump_d0981aacdc66 : JumpDefect [(3, 3), (9, 12)]
    [(0, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2025/0xxx/863#par:2: amending text
theorem par_jump_9ea2f5fe2a74 : JumpDefect [(1, 3), (11, 16)]
    [(2, 3, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2025/0xxx/874#par:19: amending text
theorem par_jump_c0cd5ed71aef : JumpDefect [(7, 7), (9, 15)]
    [(0, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2025/0xxx/885#par:2: amending text
theorem par_jump_25c6b1a9532f : JumpDefect [(11, 11), (25, 25), (28, 28)]
    [(0, 11, 25), (1, 25, 28)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2025/0xxx/885#par:4: amending text
theorem par_jump_59456c4544f1 : JumpDefect [(10, 10), (14, 14), (16, 17)]
    [(0, 10, 14), (1, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2025/0xxx/922#par:31: amending text
theorem par_jump_4e1dcec02311 : JumpDefect [(7, 7), (10, 13)]
    [(0, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2025/0xxx/933#par:3: amending text; list corrected: numbers printed inside a line put back
theorem par_jump_75a9dceea9a5 : JumpDefect [(3, 5), (14, 14)]
    [(2, 5, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2025/1xxx/1087#par:3: amending text
theorem par_jump_519a696db97a : JumpDefect [(1, 1), (3, 4), (8, 11)]
    [(0, 1, 3), (2, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2025/1xxx/1149#text: amending text
theorem par_jump_e99b89be3db3 : JumpDefect [(37, 37), (61, 62)]
    [(0, 37, 61)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2025/1xxx/1159#par:3: amending text
theorem par_jump_ef290330daed : JumpDefect [(10, 10), (12, 13)]
    [(0, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2025/1xxx/1209#par:11: amending text
theorem par_jump_60c67c18530d : JumpDefect [(3, 3), (7, 7), (11, 11), (14, 14)]
    [(0, 3, 7), (1, 7, 11), (2, 11, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2025/1xxx/1269#par:12: amending text; list corrected: cut where another list begins
theorem par_jump_10e4626bf3c1 : JumpDefect [(5, 5), (13, 13)]
    [(0, 5, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2025/1xxx/1280#par:2: amending text
theorem par_jump_f2228d85383b : JumpDefect [(1, 1), (6, 7), (9, 9), (15, 15), (23, 24)]
    [(0, 1, 6), (2, 7, 9), (3, 9, 15), (4, 15, 23)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2025/1xxx/1328#par:19: amending text
theorem par_jump_68401f34c639 : JumpDefect [(15, 15), (21, 21)]
    [(0, 15, 21)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2026/0xxx/114#par:34: amending text
theorem par_jump_d0e18874e657 : JumpDefect [(3, 5), (10, 11), (13, 13)]
    [(2, 5, 10), (4, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2026/0xxx/178#text: amending text
theorem par_jump_25389c33a32f : JumpDefect [(7, 8), (10, 12)]
    [(1, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2026/0xxx/180#par:5: amending text
theorem par_jump_46697be2747e : JumpDefect [(21, 21), (33, 33), (35, 35)]
    [(0, 21, 33), (1, 33, 35)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2026/0xxx/188#par:147: amending text
theorem par_jump_c7a599771e62 : JumpDefect [(21, 22), (24, 26)]
    [(1, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2026/0xxx/303#par:2: amending text
theorem par_jump_85fa8e091b81 : JumpDefect [(1, 2), (6, 7)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2026/0xxx/481#par:3: amending text
theorem par_jump_f1a34fb51908 : JumpDefect [(1, 1), (3, 3), (9, 10)]
    [(0, 1, 3), (1, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2026/0xxx/509#par:2: amending text
theorem par_jump_f7fc04ec50e7 : JumpDefect [(2, 2), (8, 9)]
    [(0, 2, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2026/0xxx/535#par:5: amending text; list corrected: numbers printed inside a line put back
theorem par_jump_5dd221fa7370 : JumpDefect [(1, 1), (4, 7)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2026/0xxx/549#par:4: amending text
theorem par_jump_22e2558e56b9 : JumpDefect [(13, 14), (16, 19)]
    [(1, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2026/0xxx/589#par:3: amending text
theorem par_jump_9b59c78f8956 : JumpDefect [(11, 11), (16, 21)]
    [(0, 11, 16)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2026/0xxx/657#par:1: amending text
theorem par_jump_54be3209687e : JumpDefect [(2, 2), (5, 5), (7, 7), (11, 11)]
    [(0, 2, 5), (1, 5, 7), (2, 7, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2026/0xxx/713#par:8: amending text
theorem par_jump_d5495d29fd73 : JumpDefect [(3, 3), (9, 11)]
    [(0, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2026/0xxx/714#par:10~3: amending text
theorem par_jump_987c11eb76a4 : JumpDefect [(2, 2), (13, 18)]
    [(0, 2, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2026/0xxx/714#par:1~8: amending text
theorem par_jump_0b9432bde3cd : JumpDefect [(3, 3), (7, 10)]
    [(0, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2026/0xxx/714#par:1~8: amending text; list corrected: cut where another list begins
theorem par_jump_81946cc71901 : JumpDefect [(4, 5), (8, 15)]
    [(1, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2026/0xxx/728#par:22: amending text
theorem par_jump_09028ac92363 : JumpDefect [(7, 8), (17, 18)]
    [(1, 8, 17)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2026/0xxx/729#par:33: amending text
theorem par_jump_22cb9b4975a6 : JumpDefect [(10, 10), (13, 14)]
    [(0, 10, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1968/0xxx/184#par:1~2: second text (+ 10 more)
theorem art_repeat_07b0062ab39d : RepeatDefect [(1, 1), (1, 1)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/1990/0xxx/713#par:1~2: second text
theorem art_repeat_4e7d9e1c5771 : RepeatDefect [(1, 1), (1, 1), (1, 1)]
    [(0, 1), (1, 1)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/1990/0xxx/772#par:1~2: second text (+ 2 more)
theorem art_repeat_6612b71f69f4 : RepeatDefect [(1, 1), (1, 1), (10, 10)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/1991/1xxx/1288#par:8~2: annex
theorem art_repeat_ad4ac9ea97f6 : RepeatDefect [(1, 6), (8, 8), (8, 72)]
    [(6, 8)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/1991/1xxx/1423#par:1~2: second text
theorem art_repeat_e38a46867675 : RepeatDefect [(1, 1), (1, 5)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/1993/1xxx/1390#par:17~2: annex
theorem art_repeat_4f3370bce5f7 : RepeatDefect [(1, 15), (17, 17), (17, 26)]
    [(15, 17)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/1995/1xxx/1691#par:4~2: annex
theorem art_repeat_c099a6682431 : RepeatDefect [(1, 1), (3, 4), (4, 4), (7, 7), (9, 10)]
    [(2, 4)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/1996/1xxx/1022#par:6~2: annex
theorem art_repeat_ba9d0fe9eb39 : RepeatDefect [(5, 6), (6, 6)]
    [(1, 6)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/1999/0xxx/463#par:3~2: annex
theorem art_repeat_bffe8ab7ba58 : RepeatDefect [(3, 3), (3, 3), (7, 7)]
    [(0, 3)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/1999/0xxx/475#par:1~2: second text
theorem art_repeat_1f4368aebe9a : RepeatDefect [(1, 1), (1, 8)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/1999/0xxx/706#par:3~2: annex
theorem art_repeat_7d8924f4302c : RepeatDefect [(3, 3), (3, 3), (8, 8)]
    [(0, 3)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2001/0xxx/362#par:4~2: second text
theorem art_repeat_f5c6d30cff8b : RepeatDefect [(3, 4), (4, 4), (7, 13)]
    [(1, 4)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2004/0xxx/751#par:18~2: annex
theorem art_repeat_e03f18a5fd96 : RepeatDefect [(2, 2), (18, 18), (18, 18)]
    [(1, 18)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2006/0xxx/462#par:3~2: annex
theorem art_repeat_f8115f53c3c7 : RepeatDefect [(3, 3), (3, 4), (7, 7)]
    [(0, 3)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2006/0xxx/628#par:2~2: amending text
theorem art_repeat_d14ea6330304 : RepeatDefect [(2, 2), (2, 2)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2006/1xxx/1301#par:4~2: annex
theorem art_repeat_309230a11061 : RepeatDefect [(1, 2), (4, 4), (4, 4)]
    [(2, 4)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2008/0xxx/689#par:3~2: annex (+ 1 more)
theorem art_repeat_9a435933ce4b : RepeatDefect [(3, 3), (3, 3)]
    [(0, 3)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2011/0xxx/763#par:7~2: annex
theorem art_repeat_0c37fdd5919e : RepeatDefect [(7, 7), (7, 7)]
    [(0, 7)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2011/1xxx/1013#par:4~2: annex (+ 3 more)
theorem art_repeat_f0ef4aab8a8f : RepeatDefect [(4, 4), (4, 4)]
    [(0, 4)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2011/1xxx/1492#par:4~2: annex
theorem art_repeat_123e48dd86dc : RepeatDefect [(1, 1), (4, 4), (4, 4)]
    [(1, 4)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2014/0xxx/673#par:7~2: annex
theorem art_repeat_dcbbf9db8244 : RepeatDefect [(2, 2), (7, 7), (7, 7), (7, 7)]
    [(1, 7), (2, 7)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2016/0xxx/525#par:8~2: annex
theorem art_repeat_52c090e7189e : RepeatDefect [(5, 5), (8, 8), (8, 8), (11, 11), (17, 17), (21, 21)]
    [(1, 8)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2016/0xxx/735#par:5~2: annex
theorem art_repeat_e0329d186d8d : RepeatDefect [(2, 2), (5, 5), (5, 5)]
    [(1, 5)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2017/0xxx/751#par:5~2: annex
theorem art_repeat_2e6cfab73dbd : RepeatDefect [(5, 5), (5, 5)]
    [(0, 5)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2017/1xxx/1089#par:4~2: annex
theorem art_repeat_b991af3fcd0e : RepeatDefect [(2, 2), (4, 4), (4, 4)]
    [(1, 4)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2018/0xxx/217#par:1~2: second text
theorem art_repeat_2f4035857957 : RepeatDefect [(1, 1), (1, 1), (8, 8)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2018/1xxx/1134#par:3~2: annex
theorem art_repeat_ecf029447320 : RepeatDefect [(3, 3), (3, 3), (5, 6)]
    [(0, 3)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2019/0xxx/407#par:8~2: annex
theorem art_repeat_72cab3e20735 : RepeatDefect [(8, 8), (8, 10), (16, 16), (20, 20)]
    [(0, 8)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2020/0xxx/943#par:11~2: annex
theorem art_repeat_0af0c5371ca6 : RepeatDefect [(11, 11), (11, 11)]
    [(0, 11)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2021/0xxx/641#par:9~2: annex
theorem art_repeat_0e542247a68f : RepeatDefect [(7, 7), (9, 9), (9, 9), (11, 11)]
    [(1, 9)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2022/1xxx/1035#par:2~2: annex
theorem art_repeat_2a40b612d5ba : RepeatDefect [(2, 2), (2, 3), (5, 5)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2023/0xxx/191#par:1~2: second text
theorem art_repeat_4ee94c36426f : RepeatDefect [(1, 1), (1, 1), (6, 6)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2025/0xxx/203#par:1~2: second text
theorem art_repeat_40332cdfdb1d : RepeatDefect [(1, 1), (1, 1), (4, 5)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2026/0xxx/184#par:1~2: second text
theorem art_repeat_0de52cf90c60 : RepeatDefect [(1, 1), (1, 3), (10, 10)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- laki/1967/543#par:6: repealed or reserved item
theorem par_jump_2faed720f396 : JumpDefect [(1, 10), (12, 14)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- laki/2009/1705#par:2: suffix or variant
theorem par_jump_9d055f62be2e : JumpDefect [(2, 2), (4, 11)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1979/0xxx/980#par:45: amending text (+ 1 read wrongly)
theorem par_jump_b28a009e4fbe : JumpDefect [(2, 2), (4, 7)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)

/-! ## Withdrawn: the list was read wrongly (98)

The theorem is true of its own numbers, but the law does not print them as one list, so it says nothing about the
law. Two lists; outer and inner list: numbers of different lists were joined. New heading: another list begins there.
Two columns: a table or two languages side by side. Number in the line: the number said to be missing is printed
inside a line or in another form. Not an item number: part of a longer label, an amount, a reference. Items between:
items with those numbers stand between the two and were missed, or belong to another list. Another series; broken
line; printed range: the next number is not the next item. -/
-- saadoskokoelma/1994/1xxx/1519#text: two lists
theorem par_repeat_07fe63fc1b35 : RepeatDefect [(1, 2), (4, 4), (4, 4)]
    [(2, 4)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2008/0xxx/557#par:4: two lists
theorem par_repeat_85181dde969a : RepeatDefect [(78, 78), (78, 78), (95, 95)]
    [(0, 78)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/1989/1xxx/1301#par:19: not an item number
theorem par_jump_ed6c29902616 : JumpDefect [(1, 4), (6, 8), (10, 12), (15, 17), (19, 21), (23, 23), (27, 27), (97, 97)]
    [(3, 4, 6), (6, 8, 10), (9, 12, 15), (12, 17, 19), (15, 21, 23), (16, 23, 27), (17, 27, 97)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1993/1xxx/1697#par:6: two lists (+ 1 more, also read wrongly)
theorem par_jump_c7155816d938 : JumpDefect [(1, 3), (8, 8)]
    [(2, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1995/0xxx/572#par:22: number in the line (+ 1 more, also read wrongly)
theorem par_jump_354007da07b6 : JumpDefect [(1, 1), (3, 13)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2004/0xxx/200#text: number in the line
theorem par_jump_d189402fa732 : JumpDefect [(1, 26), (28, 28)]
    [(25, 26, 28)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2004/0xxx/53#par:6: not an item number
theorem par_jump_94abede73dff : JumpDefect [(1, 3), (5, 5), (10, 10), (15, 15), (20, 20), (25, 25), (30, 30), (35, 35), (40, 40), (42, 45), (50, 51), (70, 79)]
    [(2, 3, 5), (3, 5, 10), (4, 10, 15), (5, 15, 20), (6, 20, 25), (7, 25, 30), (8, 30, 35), (9, 35, 40), (10, 40, 42), (14, 45, 50), (16, 51, 70)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2008/0xxx/177#par:14: not an item number
theorem par_jump_f1030a00f91a : JumpDefect [(1, 4), (90, 90), (95, 95)]
    [(3, 4, 90), (4, 90, 95)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2013/0xxx/1#par:32: not an item number
theorem par_jump_ecba746ec531 : JumpDefect [(46, 46), (79, 81), (90, 90), (96, 97)]
    [(0, 46, 79), (3, 81, 90), (4, 90, 96)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2014/0xxx/13#par:27: number in the line
theorem par_jump_3a91a6677424 : JumpDefect [(4, 10), (12, 13)]
    [(6, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1944/0xxx/550#par:16: two lists (+ 9 more, also read wrongly)
theorem par_repeat_d3365dd661cf : RepeatDefect [(2, 2), (2, 2)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/1944/0xxx/550#par:17: two lists (+ 4 more, also read wrongly)
theorem par_repeat_3b23f278c704 : RepeatDefect [(3, 3), (3, 3)]
    [(0, 3)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/1944/0xxx/550#par:18: two lists (+ 6 more, also read wrongly)
theorem par_repeat_096dbc166121 : RepeatDefect [(4, 4), (4, 4)]
    [(0, 4)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/1992/0xxx/888#par:4: two lists (+ 1 more, also read wrongly)
theorem par_repeat_e55a440b85b0 : RepeatDefect [(1, 2), (2, 5)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/1994/0xxx/361#text: two lists
theorem par_repeat_3e477134691c : RepeatDefect [(1, 2), (9, 9), (9, 9)]
    [(2, 9)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/1994/0xxx/38#text: two columns, two lists
theorem par_repeat_aa4aabeb29fa : RepeatDefect [(1, 4), (4, 4), (4, 4)]
    [(3, 4), (4, 4)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/1994/0xxx/413#par:4: two columns
theorem par_repeat_d097284f1ebf : RepeatDefect [(1, 2), (2, 4), (4, 5), (5, 9)]
    [(1, 2), (4, 4), (6, 5)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/1994/0xxx/653#text: new heading
theorem par_repeat_bb41ce3702d1 : RepeatDefect [(13, 13), (13, 13)]
    [(0, 13)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/1994/0xxx/728#par:2: outer and inner list
theorem par_repeat_04f7a13d95dd : RepeatDefect [(1, 2), (2, 4)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/1994/1xxx/1091#text: two lists
theorem par_repeat_6f0b2109cd81 : RepeatDefect [(1, 2), (8, 8), (8, 8)]
    [(2, 8)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/1994/1xxx/1442#par:3: two lists
theorem par_repeat_6e4b450369f2 : RepeatDefect [(1, 4), (4, 4), (8, 10)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/1994/1xxx/1520#text: two lists
theorem par_repeat_c8cd4d726537 : RepeatDefect [(1, 2), (5, 5), (5, 5)]
    [(2, 5)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/1994/1xxx/1530#text: two lists
theorem par_repeat_bd5cb1c41728 : RepeatDefect [(1, 2), (2, 6)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/1995/0xxx/470#par:1: two lists, not an item number
theorem par_repeat_cf8e0b7db7c5 : RepeatDefect [(1, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4)]
    [(1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2), (8, 2), (9, 2), (10, 2), (11, 2), (12, 2), (13, 2), (14, 2), (15, 2), (16, 2), (17, 2), (18, 2), (20, 3), (21, 3), (22, 3), (23, 3), (24, 3), (25, 3), (26, 3), (27, 3), (28, 3), (29, 3), (30, 3), (31, 3), (32, 3), (34, 4), (35, 4), (36, 4), (37, 4), (38, 4), (39, 4), (40, 4), (41, 4), (42, 4), (43, 4), (44, 4), (45, 4), (46, 4), (47, 4), (48, 4), (49, 4), (50, 4), (51, 4), (52, 4), (53, 4), (54, 4), (55, 4), (56, 4), (57, 4), (58, 4), (59, 4), (60, 4), (61, 4), (62, 4), (63, 4), (64, 4), (65, 4), (66, 4), (67, 4)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/1995/1xxx/1000#par:22: two lists
theorem par_repeat_b542a7d8d040 : RepeatDefect [(1, 2), (2, 2), (2, 2)]
    [(1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/1995/1xxx/1767#par:71: two lists
theorem par_repeat_262e8db2315c : RepeatDefect [(1, 2), (2, 3)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/1995/1xxx/1772#text: new heading
theorem par_repeat_0786f9f85fde : RepeatDefect [(8, 8), (8, 8)]
    [(0, 8)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/1996/1xxx/1330#par:21: two lists
theorem par_repeat_c94c8449d7a9 : RepeatDefect [(2, 3), (3, 3), (5, 5)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/1998/0xxx/949#text: not an item number
theorem par_repeat_ebfbec04178c : RepeatDefect [(1, 1), (3, 4), (4, 4)]
    [(2, 4)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2000/0xxx/684#par:76: two lists
theorem par_repeat_e6d51b8a4ada : RepeatDefect [(3, 3), (3, 3), (7, 9)]
    [(0, 3)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2002/1xxx/1000#par:1: two lists, not an item number, two columns
theorem par_repeat_9b4b12bc5cfc : RepeatDefect [(1, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 6)]
    [(1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2), (8, 2), (10, 3), (11, 3), (12, 3), (13, 3), (14, 3), (15, 3), (16, 3), (17, 3)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2002/1xxx/1071#pre: two lists
theorem par_repeat_bd15908a86ae : RepeatDefect [(2, 2), (2, 5)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2010/0xxx/687#par:133: two lists
theorem par_repeat_af9a55d8b428 : RepeatDefect [(1, 4), (4, 4), (11, 11)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2014/0xxx/507#par:133: two lists
theorem par_repeat_4ada585a7a7b : RepeatDefect [(4, 4), (4, 4), (12, 12)]
    [(0, 4)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2015/1xxx/1752#par:4~2: two lists
theorem par_repeat_c9e2357b525f : RepeatDefect [(3, 5), (5, 7)]
    [(2, 5)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2019/1xxx/1419#text: two lists
theorem par_repeat_a15cefa77369 : RepeatDefect [(2, 2), (2, 2), (2, 2)]
    [(0, 2), (1, 2)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2019/1xxx/1468#par:70: two lists (+ 1 more, also read wrongly)
theorem par_repeat_c7faba47b885 : RepeatDefect [(1, 4), (4, 5), (12, 12)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2019/1xxx/1472#par:85: two lists
theorem par_repeat_e7d65af9cf79 : RepeatDefect [(1, 4), (4, 4), (12, 12)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2020/0xxx/914#par:19: two lists
theorem par_repeat_1a04b9621f72 : RepeatDefect [(2, 4), (4, 5), (12, 12)]
    [(2, 4)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2023/1xxx/1214#text: two lists
theorem par_repeat_fe76479c07a0 : RepeatDefect [(6, 6), (6, 6)]
    [(0, 6)] := repeatDefect _ _ (by decide +kernel)
-- saadoskokoelma/2026/0xxx/655#par:6: two lists
theorem par_repeat_e9f3bc262b40 : RepeatDefect [(4, 5), (5, 6)]
    [(1, 5)] := repeatDefect _ _ (by decide +kernel)
-- laki/1994/1415#par:8e: number in the line (+ 1 more, also read wrongly)
theorem par_jump_38287b7a934a : JumpDefect [(1, 9), (11, 14)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- laki/2011/986#par:6: number in the line (+ 1 more, also read wrongly)
theorem par_jump_be5a58ed13c9 : JumpDefect [(1, 11), (13, 18)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1953/0xxx/427#par:10: number in the line
theorem par_jump_147e29662a3b : JumpDefect [(1, 3), (5, 12)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1968/0xxx/797#par:2: number in the line (+ 2 more, also read wrongly)
theorem par_jump_f832d1e96b0a : JumpDefect [(1, 12), (14, 14)]
    [(11, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1976/0xxx/37#par:10: number in the line
theorem par_jump_a1f7be003afd : JumpDefect [(1, 9), (11, 13)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1976/1xxx/1028#par:10: number in the line
theorem par_jump_0ccc73719f4c : JumpDefect [(1, 7), (9, 11)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1987/1xxx/1291#par:35: number in the line
theorem par_jump_56ed84a1ba1f : JumpDefect [(1, 9), (11, 32)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1988/0xxx/894#text: new heading
theorem par_jump_d694498d3bb8 : JumpDefect [(61, 61), (84, 85)]
    [(0, 61, 84)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1988/1xxx/1092#par:2: number in the line
theorem par_jump_e8bb530573ac : JumpDefect [(1, 6), (9, 14)]
    [(5, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1988/1xxx/1347#par:3: number in the line
theorem par_jump_3a2e961685e8 : JumpDefect [(13, 13), (21, 22), (24, 24), (26, 26), (28, 28), (31, 31), (34, 34)]
    [(0, 13, 21), (2, 22, 24), (3, 24, 26), (4, 26, 28), (5, 28, 31), (6, 31, 34)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1989/0xxx/708#par:14: number in the line
theorem par_jump_bfcc55c47c78 : JumpDefect [(1, 6), (8, 18)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1989/0xxx/788#par:1: not an item number
theorem par_jump_6ee40a93246b : JumpDefect [(24, 24), (26, 26), (28, 28)]
    [(0, 24, 26), (1, 26, 28)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1990/0xxx/197#par:45: number in the line
theorem par_jump_9bef0f178c20 : JumpDefect [(1, 22), (24, 35)]
    [(21, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1993/0xxx/548#par:4: new heading
theorem par_jump_46299b78170d : JumpDefect [(1, 2), (10, 12)]
    [(1, 2, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1993/0xxx/769#par:1: number in the line
theorem par_jump_e0a0e6bb5060 : JumpDefect [(1, 12), (14, 21)]
    [(11, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1993/1xxx/1390#par:26: number in the line
theorem par_jump_dd21635a67fe : JumpDefect [(1, 37), (39, 40)]
    [(36, 37, 39)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1993/1xxx/1677#text: new heading (+ 1 more, also read wrongly)
theorem par_jump_b39bf0ebca2b : JumpDefect [(1, 1), (91, 91)]
    [(0, 1, 91)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1993/1xxx/1677#text: new heading (+ 1 more, also read wrongly)
theorem par_jump_a5134b66ab24 : JumpDefect [(1, 1), (71, 71)]
    [(0, 1, 71)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1994/0xxx/636#pre: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_fc32ae064f1e : JumpDefect [(1, 2), (5, 6)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1994/1xxx/1091#text: number in the line
theorem par_jump_628e3229709d : JumpDefect [(1, 2), (4, 6), (8, 10)]
    [(1, 2, 4), (4, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1995/0xxx/331#par:3: number in the line
theorem par_jump_a410d76c799c : JumpDefect [(1, 10), (12, 16)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1995/0xxx/781#par:3: number in the line
theorem par_jump_cbce159b0324 : JumpDefect [(1, 21), (23, 26), (28, 35)]
    [(20, 21, 23), (24, 26, 28)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1995/0xxx/781#par:3: number in the line
theorem par_jump_85519257338c : JumpDefect [(1, 17), (21, 27), (29, 33), (35, 36), (42, 45), (47, 53), (55, 57), (59, 63)]
    [(16, 17, 21), (23, 27, 29), (28, 33, 35), (30, 36, 42), (34, 45, 47), (41, 53, 55), (44, 57, 59)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1995/1xxx/1522#par:5: number in the line
theorem par_jump_8def79306e71 : JumpDefect [(1, 8), (10, 14)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1995/1xxx/1522#par:19: number in the line
theorem par_jump_8e2d3fabace1 : JumpDefect [(1, 11), (13, 29)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1995/1xxx/1522#par:22: number in the line
theorem par_jump_b99ac1ddfc60 : JumpDefect [(1, 10), (12, 15)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1995/1xxx/1760#par:5: number in the line
theorem par_jump_170b7dbb3b5b : JumpDefect [(2, 18), (20, 23)]
    [(16, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1995/1xxx/1804#par:7: number in the line
theorem par_jump_4bac3abb73de : JumpDefect [(1, 3), (5, 33)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1996/0xxx/918#par:3: number in the line
theorem par_jump_061aba38e597 : JumpDefect [(1, 2), (4, 11)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1996/0xxx/93#par:2: number in the line
theorem par_jump_fb952fcc7f95 : JumpDefect [(1, 4), (6, 9)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/1999/0xxx/887#par:6: number in the line
theorem par_jump_9925b50c2140 : JumpDefect [(1, 11), (13, 13)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2001/0xxx/621#par:4: number in the line
theorem par_jump_b37803e636f5 : JumpDefect [(1, 6), (8, 41)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2002/0xxx/799#par:24: number in the line
theorem par_jump_ead5122c09e6 : JumpDefect [(1, 5), (7, 12)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2004/1xxx/1335#par:1: number in the line
theorem par_jump_ad99c5c1ff9d : JumpDefect [(1, 6), (8, 9)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2005/0xxx/850#par:3: number in the line
theorem par_jump_a75f4b6efc9e : JumpDefect [(1, 4), (6, 21)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2007/0xxx/26#par:14: number in the line
theorem par_jump_002b8cb4749d : JumpDefect [(1, 2), (4, 8)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2007/1xxx/1470#par:1: number in the line
theorem par_jump_9203ce0ed478 : JumpDefect [(1, 10), (12, 24)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2008/0xxx/758#text: new heading
theorem par_jump_0f05f2bc3184 : JumpDefect [(1, 5), (10, 11)]
    [(4, 5, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2009/0xxx/516#par:16: number in the line
theorem par_jump_b182098b26ea : JumpDefect [(1, 11), (13, 23)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2009/1xxx/1697#par:1: number in the line
theorem par_jump_2c4120f57cd5 : JumpDefect [(1, 9), (11, 23)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2010/0xxx/584#par:38: number in the line
theorem par_jump_74aafc8768d5 : JumpDefect [(1, 10), (12, 12), (14, 14)]
    [(9, 10, 12), (10, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2010/1xxx/1306#par:17: number in the line
theorem par_jump_6ea7035c58a8 : JumpDefect [(1, 11), (13, 17)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2011/0xxx/266#par:17: number in the line
theorem par_jump_5437df01e92a : JumpDefect [(1, 3), (5, 15)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2011/0xxx/423#par:38: not an item number
theorem par_jump_653ad6e9654a : JumpDefect [(1, 3), (5, 5), (10, 10), (15, 15), (20, 20), (25, 25), (30, 30), (35, 35), (40, 40), (42, 45), (50, 51), (70, 79), (95, 96)]
    [(2, 3, 5), (3, 5, 10), (4, 10, 15), (5, 15, 20), (6, 20, 25), (7, 25, 30), (8, 30, 35), (9, 35, 40), (10, 40, 42), (14, 45, 50), (16, 51, 70), (26, 79, 95)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2013/1xxx/1238#text: new heading
theorem par_jump_ceec3f6deee1 : JumpDefect [(1, 2), (10, 11)]
    [(1, 2, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2014/0xxx/936#par:2: number in the line
theorem par_jump_90e23bda2170 : JumpDefect [(1, 8), (10, 18)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2015/1xxx/1308#par:10: number in the line
theorem par_jump_f5bc44fa6521 : JumpDefect [(1, 7), (9, 15)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2016/1xxx/1090#text: number in the line
theorem par_jump_885ce7a7c2c0 : JumpDefect [(1, 7), (9, 16)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2018/0xxx/402#text: new heading
theorem par_jump_cb5db89b2b35 : JumpDefect [(1, 7), (15, 17)]
    [(6, 7, 15)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2018/0xxx/862#text: new heading
theorem par_jump_5948107ad458 : JumpDefect [(1, 10), (27, 28)]
    [(9, 10, 27)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2020/0xxx/964#par:7: new heading
theorem par_jump_0c5e56d18fa4 : JumpDefect [(1, 3), (22, 22)]
    [(2, 3, 22)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2021/0xxx/524#par:54: new heading
theorem par_jump_123a2af80041 : JumpDefect [(5, 6), (8, 9)]
    [(1, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2022/0xxx/746#text: new heading
theorem par_jump_c55884d97f67 : JumpDefect [(1, 2), (17, 18)]
    [(1, 2, 17)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2022/0xxx/870#par:59: new heading
theorem par_jump_e79b00d7143a : JumpDefect [(5, 5), (11, 12)]
    [(0, 5, 11)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2022/1xxx/1272#pre: new heading
theorem par_jump_b8f42c59e6b2 : JumpDefect [(2, 2), (6, 6), (10, 10)]
    [(0, 2, 6), (1, 6, 10)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2025/1xxx/1064#par:2: number in the line
theorem par_jump_59399fe5729e : JumpDefect [(1, 3), (6, 6), (8, 10), (12, 14)]
    [(2, 3, 6), (3, 6, 8), (6, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- saadoskokoelma/2026/0xxx/704#par:5: new heading
theorem par_jump_8443a280cf87 : JumpDefect [(8, 8), (11, 13)]
    [(0, 8, 11)] := jumpDefect _ _ (by decide +kernel)

/-! ## Controls: the same checkers refuse a planted fault -/
example : chkRepeat [(1, 41), (41, 41)] [(41, 41)] = false := by decide +kernel
example : chkRepeat [(1, 41), (41, 41)] [] = false := by decide +kernel
example : chkJump [(1, 4), (6, 13)] [(3, 4, 7)] = false := by decide +kernel
example : chkDate 2029 9 30 30 = false := by decide  -- the last day of that month exists

end National.DefFI
