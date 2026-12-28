-- proof-id: pf-a05ca6f52d0b
import SeqFaults
import DateFaults
/-!
# Romania: numbered lists and dates that depart from the plain order

21 of the 2375 theorems are the proof of a published error record. The other 2354 were each compared with the held
text of the provision named above them. In 772 the numbers are printed as stated and the law itself explains the
repeat or the gap: a true statement about the printed numbering, not a fault. In 127 they are printed as stated and
the held text does not explain it: every one was read with its surrounding text, and none is claimed
here as an error. 1455 are withdrawn: the list had been read wrongly from the text, so the
statement says nothing about the law. The withdrawn and the explained ones were first sorted by rule. Then each was
read once, in the provision named above it, from an extract of the held text at the places concerned, and the full
text was opened where the extract did not settle the matter: 102 of 9,081 over all ten countries changed class. Where
a comment only counts further provisions, those were sorted by rule. In 85 the list was corrected against the text;
the comment says how. Where one theorem stands for several provisions, the comment names one of the strongest class
and counts the others.

A list is written by its runs of consecutive numbers: `[(1, 3), (3, 7)]` is 1, 2, 3, 3, 4, 5, 6, 7. `RepeatDefect`
and `JumpDefect` (lib/SeqFaults.lean) give every place, counted from 0, where a number repeats or numbers are left
out; `NoSuchDate y m d n` (lib/DateFaults.lean) says that month `m` has `n` days. Encoded: the numbers as printed, in
document order; a list may start after its first number when that stands in the heading line. The line above each
names the provision (act#place), except where the text explains nothing. -/
namespace National.DefRO
open SeqFaults DateFaults

/-! ## Carried by a published error record (21)

Each is the proof behind the error record named above it (`errors/`): two items of one list of the law bear the same
number, or a printed date does not exist. -/
-- error record 63c92ff97156bdf68faec6a6d4cb: ordin/mediu/2007/348#art:1
-- The same date or numbering is also at anexa/decizie-anrm-16-2017/anexa#art:8 and 457 more, which this record does not cover.
theorem par_repeat_654c974c9054 : RepeatDefect [(1, 2), (2, 2)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- error record 287414c1e269631dfda82993dfaf: anexa/ordin-educatie-5442-2003/anexa-1#art:17
-- The same date or numbering is also at anexa/hg-1294-2004/anexa#art:8 and 128 more, which this record does not cover.
theorem par_repeat_229688a0c591 : RepeatDefect [(1, 3), (3, 3)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- error record 1ea7632a4308bc426f2b6e5134db: norma/finante/1995/14681#art:6
-- The same date or numbering is also at anexa/ordin-ansvsa-358-2026/anexa-1#text and 29 more, which this record does not cover.
theorem par_repeat_c55ed1907efc : RepeatDefect [(1, 4), (4, 4)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- error record 56809497ca5c3e3e3f6d6410b9c9: norma/dezvoltare/2011/01-28#art:16
theorem par_repeat_b5f7e0646868 : RepeatDefect [(1, 5), (7, 9), (9, 12)]
    [(7, 9)] := repeatDefect _ _ (by decide +kernel)
-- error record 03fd5e6d2656b81a630e7feafbe7: regulament/justitie/2014/07-30#art:173
theorem par_repeat_b69af6fba0de : RepeatDefect [(1, 4), (4, 10)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- error record bc4bb7465901b1de1f9c76a6f596: anexa/ordin-finante-2103-2001/anexa-1#text
theorem date_2001_9_31 : NoSuchDate 2001 9 31 30 := noSuchDate (by decide)
-- error record 6bac78212eabfa2e5588bb5b4ec1: hg/1999/394#art:1
theorem date_1990_2_30 : NoSuchDate 1990 2 30 28 := noSuchDate (by decide)
-- error record 9d4df3b2364b366aa1fa885ff18f: ordin/mediu/2002/279#ann:1/text
-- The same date or numbering is also at hg/2000/173#art:13 and 1 more, which this record does not cover.
-- error record e4a9ed46acbac0ecd39461668dbe: hg/2000/173#art:13
-- error record eafd2cbaf02aa6678c5edeee11ac: hg/2009/559#art:1
theorem date_2002_9_31 : NoSuchDate 2002 9 31 30 := noSuchDate (by decide)
-- error record cfad4d0a3a3f33282e4f37cadfda: hg/2000/987#art:3
theorem date_2000_6_31 : NoSuchDate 2000 6 31 30 := noSuchDate (by decide)
-- error record 11295365b61ead98e6cba4f386e9: hg/2005/448#art:12
theorem date_2006_4_31 : NoSuchDate 2006 4 31 30 := noSuchDate (by decide)
-- error record 6822c6aca1ad31009f694e2c9282: hg/2023/87#art:1
theorem date_2020_6_31 : NoSuchDate 2020 6 31 30 := noSuchDate (by decide)
-- error record a665030dde1df80308c038c86b8c: lege/2014/7#art:2
theorem date_2014_6_31 : NoSuchDate 2014 6 31 30 := noSuchDate (by decide)
-- error record a940d039a24b1215612185b23469: norma/guvern/1995/749#art:11
theorem date_1996_4_31 : NoSuchDate 1996 4 31 30 := noSuchDate (by decide)
-- error record a9e4cf1d39c128c500e70a7a3fb4: ordin/agricultura/2009/230#art:1
theorem date_2009_9_31 : NoSuchDate 2009 9 31 30 := noSuchDate (by decide)
-- error record 6de4a4ce62a2fac576f1a9e2901a: ordin/cncan/2016/137#art:1
-- The same date or numbering is also at ordin/cncan/2015/1#art:1, which this record does not cover.
-- error record bad13ad5f04754f960df90f6e147: ordin/cncan/2015/1#art:1
theorem date_2017_11_31 : NoSuchDate 2017 11 31 30 := noSuchDate (by decide)
-- error record eb26e2508c888da5a52e1109aa19: ordin/transporturi/2012/1359#ann:4/text
-- The same date or numbering is also at ordin/economie/1999/6#art:3 and 1 more, which this record does not cover.
-- error record 975e6943dc8f64b43738962b749c: ordin/economie/1999/6#art:3
-- error record d85a82e015a427f1a3af92281199: ordin/transporturi/2011/315#ann:1/text
theorem date_1999_6_31 : NoSuchDate 1999 6 31 30 := noSuchDate (by decide)
-- error record b42e3e69da62e8de335681ac9ae9: ordin/educatie/2009/5886#ann:1/text
theorem date_2010_9_31 : NoSuchDate 2010 9 31 30 := noSuchDate (by decide)
-- error record f61607bb2f555783b714cdc80c8e: ordin/finante/2008/2969#ann:1/text
theorem date_2006_6_31 : NoSuchDate 2006 6 31 30 := noSuchDate (by decide)
-- error record f95dba1cd441bdb483b2b15bdc69: ordin/mediu/2016/389#art:2
theorem date_2016_6_31 : NoSuchDate 2016 6 31 30 := noSuchDate (by decide)
-- error record 51777e1c9aa6b0cda4fd8034e976: ordin/munca/2005/73#art:3
-- The same date or numbering is also at ordin/munca/2005/71#art:3, which this record does not cover.
-- error record d5f2bd2998285e4fce5d5561cabb: ordin/munca/2005/71#art:3
theorem date_2005_6_31 : NoSuchDate 2005 6 31 30 := noSuchDate (by decide)
-- error record r:a76f7e030897260ddac3427af28dc680: tratat/2008/10-30-contract#text
theorem date_2011_9_31 : NoSuchDate 2011 9 31 30 := noSuchDate (by decide)

/-! ## Printed twice, and not explained by the text (17)

The number stands twice in one list or in two articles in a row, and nothing in the held text explains it. All were
read in place. No error is
claimed, and the provisions are not named. -/
theorem par_repeat_d3365dd661cf : RepeatDefect [(2, 2), (2, 2)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_262e8db2315c : RepeatDefect [(1, 2), (2, 3)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_f9f63735c252 : RepeatDefect [(1, 5), (5, 5)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_7c3ee88c15c7 : RepeatDefect [(1, 3), (3, 5)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_89742667b47d : RepeatDefect [(1, 8), (8, 12)]
    [(7, 8)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_963399ad0559 : RepeatDefect [(1, 5), (5, 6)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_e6bc3e6128ea : RepeatDefect [(1, 4), (4, 9)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_117705a1f138 : RepeatDefect [(1, 5), (5, 7)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_b4dac0f0bc26 : RepeatDefect [(1, 4), (4, 5)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_ea35ae6968a1 : RepeatDefect [(1, 12), (12, 12)]
    [(11, 12)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_3706ef93a3bb : RepeatDefect [(1, 5), (5, 5), (7, 56)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_6ac474fa3ec9 : RepeatDefect [(1, 33), (33, 33), (35, 38)]
    [(32, 33)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_5b72716ca876 : RepeatDefect [(1, 13), (13, 13), (15, 15)]
    [(12, 13)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_734e46352402 : RepeatDefect [(1, 45), (45, 45), (47, 120)]
    [(44, 45)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_463b54bbbd9c : RepeatDefect [(1, 1), (3, 3), (6, 8), (10, 11), (11, 11)]
    [(6, 11)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_406a5e5f88f4 : RepeatDefect [(1, 2), (2, 9)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_34d20c68150d : RepeatDefect [(1, 12), (14, 16), (16, 16), (18, 18), (20, 29)]
    [(14, 16)] := repeatDefect _ _ (by decide +kernel)

/-! ## Numbers left out, and not explained by the text (104)

The numbers are printed as stated and the held text does not say why some are missing. All were read in place. Mostly
the held text is the law as in force, or a translation, where a repealed item can vanish without a mark; the held
copy may also have lost a line. No error is claimed,
and the provisions are not named. -/
theorem par_jump_1eab19c69b1d : JumpDefect [(1, 1), (7, 7)]
    [(0, 1, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_06479cd64d0b : JumpDefect [(1, 5), (7, 8)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_9fbde5af7d1a : JumpDefect [(1, 1), (3, 4)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_4fbb504dc79d : JumpDefect [(1, 1), (4, 4)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_594ce4a888d3 : JumpDefect [(1, 2), (4, 4)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_d40430729c70 : JumpDefect [(1, 1), (3, 3)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_11a5c5ecd37f : JumpDefect [(1, 2), (4, 5)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_dcaf830ef0b5 : JumpDefect [(1, 2), (4, 6)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_34371ea6235c : JumpDefect [(1, 3), (5, 7)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_2f1f2ee9cd48 : JumpDefect [(1, 1), (4, 7)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_28203730eb06 : JumpDefect [(1, 5), (7, 21)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_e231e0bcf29f : JumpDefect [(1, 3), (5, 5)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_85edfe27704c : JumpDefect [(1, 1), (3, 5)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_ae45b3568992 : JumpDefect [(1, 2), (4, 4), (7, 7)]
    [(1, 2, 4), (2, 4, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_6f4f615b8abe : JumpDefect [(1, 3), (5, 10)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_fff4aac3340d : JumpDefect [(1, 2), (5, 5)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_3f4eafdcc92c : JumpDefect [(1, 3), (5, 6)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_1b80917f5314 : JumpDefect [(1, 2), (7, 7)]
    [(1, 2, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_4b5a0515c7af : JumpDefect [(1, 9), (11, 11)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_11af9760f2f1 : JumpDefect [(1, 1), (3, 15)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_c968b9ee9b3f : JumpDefect [(1, 1), (5, 7)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_923caac27476 : JumpDefect [(1, 1), (4, 6)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_7d2adee61637 : JumpDefect [(1, 1), (3, 6), (8, 8)]
    [(0, 1, 3), (4, 6, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_707e36ba3c47 : JumpDefect [(1, 1), (4, 5)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_8a8f3fd4d023 : JumpDefect [(1, 1), (3, 6)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_716b153f9116 : JumpDefect [(1, 5), (8, 9)]
    [(4, 5, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_fa87ec31fee9 : JumpDefect [(1, 4), (6, 6)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_5133c0bc7fcd : JumpDefect [(1, 4), (6, 7)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_bfe000c5cbbb : JumpDefect [(1, 5), (7, 7)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_39a496c13214 : JumpDefect [(1, 2), (4, 13)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_7b294471e553 : JumpDefect [(1, 3), (5, 8)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_32db41fb6d02 : JumpDefect [(1, 4), (8, 10)]
    [(3, 4, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_87a0b3a97000 : JumpDefect [(1, 5), (7, 10)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_2be036b330a5 : JumpDefect [(1, 9), (11, 22)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_ad99c5c1ff9d : JumpDefect [(1, 6), (8, 9)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_0546f428cb3f : JumpDefect [(1, 1), (4, 12)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_a77496c2249d : JumpDefect [(1, 4), (6, 8)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_ef4fa7b9c972 : JumpDefect [(2, 3), (5, 5)]
    [(1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_cf8696747f70 : JumpDefect [(1, 7), (9, 10)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_822edcf644cc : JumpDefect [(1, 5), (10, 10)]
    [(4, 5, 10)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_7f808b8d247e : JumpDefect [(1, 4), (6, 11)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_2c09ef1edcf9 : JumpDefect [(1, 22), (24, 82)]
    [(21, 22, 24)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_38287b7a934a : JumpDefect [(1, 9), (11, 14)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_20c6bc129b94 : JumpDefect [(1, 1), (3, 4), (6, 6)]
    [(0, 1, 3), (2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_8d472ce95fc3 : JumpDefect [(1, 22), (24, 36), (38, 38), (40, 52)]
    [(21, 22, 24), (34, 36, 38), (35, 38, 40)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_ef4b9a94c66a : JumpDefect [(1, 18), (20, 29)]
    [(17, 18, 20)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_399db021c121 : JumpDefect [(1, 2), (4, 5), (9, 10)]
    [(1, 2, 4), (3, 5, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_a2fb15d012c6 : JumpDefect [(1, 12), (14, 26)]
    [(11, 12, 14)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_8cbc906d1f40 : JumpDefect [(1, 6), (8, 10)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_eb7d07a11475 : JumpDefect [(1, 100), (103, 108)]
    [(99, 100, 103)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_b7a579e19e59 : JumpDefect [(1, 2), (5, 5), (7, 7)]
    [(1, 2, 5), (2, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_3e965ef568e4 : JumpDefect [(1, 1), (3, 7), (9, 18)]
    [(0, 1, 3), (5, 7, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_68affccbb071 : JumpDefect [(1, 9), (13, 15)]
    [(8, 9, 13)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_fb952fcc7f95 : JumpDefect [(1, 4), (6, 9)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_442a34734bc3 : JumpDefect [(1, 2), (5, 7)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_46346abd1196 : JumpDefect [(1, 25), (28, 28)]
    [(24, 25, 28)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_d023b54bf628 : JumpDefect [(1, 12), (14, 50)]
    [(11, 12, 14)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_1cf7c47016a2 : JumpDefect [(4, 6), (8, 9), (11, 11)]
    [(2, 6, 8), (4, 9, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_9d896d70bb70 : JumpDefect [(1, 5), (7, 25)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_31b84eb95988 : JumpDefect [(1, 2), (4, 34)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_9925b50c2140 : JumpDefect [(1, 11), (13, 13)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_1da29c67f0fe : JumpDefect [(1, 2), (10, 10)]
    [(1, 2, 10)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_b2cf73d6f7de : JumpDefect [(1, 31), (34, 39)]
    [(30, 31, 34)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_9d763c95e3aa : JumpDefect [(8, 9), (11, 11)]
    [(1, 9, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_6111bb0bd0eb : JumpDefect [(1, 2), (4, 5)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_a1f7be003afd : JumpDefect [(1, 9), (11, 13)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_512e61ef926d : JumpDefect [(1, 9), (11, 59)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_c55833cee2e1 : JumpDefect [(1, 9), (11, 30)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_cd1e6d8f6d40 : JumpDefect [(1, 9), (11, 60)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_8122f963f5d5 : JumpDefect [(1, 1), (3, 38)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_49ffde4fef86 : JumpDefect [(1, 6), (9, 12)]
    [(5, 6, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_032411250725 : JumpDefect [(1, 6), (11, 11)]
    [(5, 6, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_25fe660f8517 : JumpDefect [(15, 15), (17, 18), (21, 22), (26, 26)]
    [(0, 15, 17), (2, 18, 21), (4, 22, 26)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_2c0a3b2975db : JumpDefect [(5, 9), (11, 11), (13, 26)]
    [(4, 9, 11), (5, 11, 13)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_4a23ef8444b3 : JumpDefect [(1, 4), (7, 18)]
    [(3, 4, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_6c39d2c28bc9 : JumpDefect [(1, 4), (13, 18)]
    [(3, 4, 13)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_63b2119712e9 : JumpDefect [(1, 5), (11, 11), (111, 111)]
    [(4, 5, 11), (5, 11, 111)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_25079defddad : JumpDefect [(1, 5), (111, 111)]
    [(4, 5, 111)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_92778840f621 : JumpDefect [(1, 6), (8, 17)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_4e17e0c44b1c : JumpDefect [(1, 9), (11, 19), (21, 29)]
    [(8, 9, 11), (17, 19, 21)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_5318724709c7 : JumpDefect [(3, 4), (6, 8), (10, 13), (17, 17), (23, 25)]
    [(1, 4, 6), (4, 8, 10), (8, 13, 17), (9, 17, 23)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_ccc7d6e66540 : JumpDefect [(1, 2), (14, 17)]
    [(1, 2, 14)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_a673313128ea : JumpDefect [(1, 14), (16, 31)]
    [(13, 14, 16)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_04c366ccc683 : JumpDefect [(1, 26), (28, 51)]
    [(25, 26, 28)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_1f7a77c7dcbc : JumpDefect [(1, 1), (3, 3), (7, 7), (9, 14)]
    [(0, 1, 3), (1, 3, 7), (2, 7, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_d2baed2752b4 : JumpDefect [(1, 7), (9, 9), (11, 12)]
    [(6, 7, 9), (7, 9, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_756e8f021d33 : JumpDefect [(1, 18), (20, 38)]
    [(17, 18, 20)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_c436cb39302d : JumpDefect [(13, 14), (16, 37), (39, 39)]
    [(1, 14, 16), (23, 37, 39)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_1d92e851ce0e : JumpDefect [(1, 9), (11, 43)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_46ed4cc09847 : JumpDefect [(2, 3), (20, 20), (22, 22)]
    [(1, 3, 20), (2, 20, 22)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_5c8ba8663dcc : JumpDefect [(1, 2), (4, 9)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_f9b33feed697 : JumpDefect [(113, 133), (135, 143)]
    [(20, 133, 135)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_6465d75f46f4 : JumpDefect [(254, 258), (260, 261)]
    [(4, 258, 260)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_351496a470c5 : JumpDefect [(1, 10), (12, 14), (16, 16)]
    [(9, 10, 12), (12, 14, 16)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_c7879e1ad30f : JumpDefect [(1, 13), (15, 18), (20, 20)]
    [(12, 13, 15), (16, 18, 20)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_f2aa1b8a51ab : JumpDefect [(1, 12), (14, 16), (18, 18)]
    [(11, 12, 14), (14, 16, 18)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_2ecc293d1491 : JumpDefect [(1, 4), (7, 21)]
    [(3, 4, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_2db5b2422aed : JumpDefect [(1, 5), (7, 9)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_2fee2c2b6135 : JumpDefect [(1, 21), (25, 25)]
    [(20, 21, 25)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_6a5662da0130 : JumpDefect [(1, 33), (49, 53)]
    [(32, 33, 49)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_52182c354485 : JumpDefect [(1, 1), (3, 3)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_bea861c26aae : JumpDefect [(6, 9), (11, 21)]
    [(3, 9, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_edd4dd161dc4 : JumpDefect [(1, 50), (52, 78)]
    [(49, 50, 52)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_39fd61befd49 : JumpDefect [(1, 19), (21, 21)]
    [(18, 19, 21)] := jumpDefect _ _ (by decide +kernel)

/-! ## Printed as stated, and explained by the law (772)

True statements about the printed numbering, not faults. Repealed or reserved item: the text says so in place of the
item. Amending text: only the changed items are printed, or the new text is quoted beside the old. Suffix or variant:
5bis, 5a or 5/1 follows 5, or two alternatives share a number. Annex and second text: each has its own numbering.
Versions: the wordings for two regions, dates or languages follow each other. Budget headings: only the headings that
receive money are listed. -/
-- procedura/agricultura/2013/05-16#art:3~2: second text
theorem art_repeat_42e44715d8bf : RepeatDefect [(1, 3), (3, 4), (6, 8), (10, 19), (22, 22), (24, 27), (29, 31), (34, 35)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- lege/2022/154#art:1: amending text (+ 2 more, 24 read wrongly)
theorem par_repeat_fd459325c4bc : RepeatDefect [(2, 2), (2, 4)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- hg/2015/741#art:1: amending text (+ 8 more, 34 read wrongly)
theorem par_repeat_3b23f278c704 : RepeatDefect [(3, 3), (3, 3)]
    [(0, 3)] := repeatDefect _ _ (by decide +kernel)
-- hg/2018/231#art:1: amending text (+ 1 more, 1 read wrongly)
theorem par_repeat_fe76479c07a0 : RepeatDefect [(6, 6), (6, 6)]
    [(0, 6)] := repeatDefect _ _ (by decide +kernel)
-- regulament/asf/2020/6#art:1: amending text
theorem par_repeat_c018e9c83787 : RepeatDefect [(1, 2), (2, 2), (6, 6)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- lege/2002/198#art:1: amending text (+ 6 more, 63 read wrongly)
theorem par_repeat_f0938464d9d0 : RepeatDefect [(2, 2), (2, 3)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- regulament/asf/2019/6#art:1: amending text (+ 5 read wrongly)
theorem par_repeat_3329ff0fe282 : RepeatDefect [(1, 2), (2, 3), (3, 3)]
    [(1, 2), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- lege/2021/212#art:1: amending text (+ 1 more, 6 read wrongly)
theorem par_repeat_d2cf5b9c6590 : RepeatDefect [(3, 3), (3, 4)]
    [(0, 3)] := repeatDefect _ _ (by decide +kernel)
-- lege/2007/259#art:1: amending text; list corrected: cut where another list begins (+ 69 read wrongly)
theorem par_repeat_b542a7d8d040 : RepeatDefect [(2, 2), (2, 2)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- hg/2019/559#art:2: amending text (+ 5 more, 3 read wrongly)
theorem par_repeat_499e81da9ee1 : RepeatDefect [(5, 5), (5, 5)]
    [(0, 5)] := repeatDefect _ _ (by decide +kernel)
-- hg/2023/542#art:1: amending text (+ 2 more, 2 read wrongly)
theorem par_repeat_67db6e89bf0c : RepeatDefect [(2, 2), (2, 2), (4, 4)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- regulament/bnr/2023/3#art:1: amending text (+ 4 read wrongly)
theorem par_repeat_854e64de4e03 : RepeatDefect [(1, 2), (2, 2), (2, 5)]
    [(1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- hg/2008/402#art:1: amending text (+ 9 more, 45 read wrongly)
theorem par_repeat_04f7a13d95dd : RepeatDefect [(1, 2), (2, 4)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- lege/2008/3#art:1: amending text (+ 5 more, 9 read wrongly)
theorem par_repeat_096dbc166121 : RepeatDefect [(4, 4), (4, 4)]
    [(0, 4)] := repeatDefect _ _ (by decide +kernel)
-- oug/2022/114#art:1: amending text (+ 3 read wrongly)
theorem par_repeat_b9d0a5bdd890 : RepeatDefect [(1, 6), (6, 6)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- lege/2022/45#art:1: amending text; list corrected: cut where another list begins (+ 1 read wrongly)
theorem par_repeat_aa5f15a46f54 : RepeatDefect [(4, 4), (4, 4)]
    [(0, 4)] := repeatDefect _ _ (by decide +kernel)
-- hg/2019/476#art:1: amending text (+ 17 more, 20 read wrongly)
theorem par_repeat_1539bd3244a7 : RepeatDefect [(1, 1), (3, 3), (3, 3)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
-- lege/2016/232#art:40: amending text (+ 2 read wrongly)
theorem par_repeat_10571043082d : RepeatDefect [(1, 1), (4, 5), (5, 6)]
    [(2, 5)] := repeatDefect _ _ (by decide +kernel)
-- lege/2000/129#art:1: amending text (+ 5 more, 42 read wrongly)
theorem par_repeat_e55a440b85b0 : RepeatDefect [(1, 2), (2, 5)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- instructiuni/interne/2015/10#art:1: amending text (+ 6 more, 2 read wrongly)
theorem par_repeat_d4d711eb40ea : RepeatDefect [(1, 1), (3, 3), (3, 4)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
-- ordin/economie/2021/544#art:1: amending text (+ 4 read wrongly)
theorem par_repeat_5e46f79ec133 : RepeatDefect [(1, 3), (3, 6)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- hg/2019/966#art:1: amending text (+ 2 more, 11 read wrongly)
theorem par_repeat_2a00b282c150 : RepeatDefect [(2, 3), (3, 3)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
-- hg/2021/1161#art:1: amending text (+ 2 read wrongly)
theorem par_repeat_1a409a12ec9e : RepeatDefect [(1, 3), (3, 7)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- hg/2020/896#art:1: amending text (+ 1 more, 4 read wrongly)
theorem par_repeat_206eac830fa6 : RepeatDefect [(2, 2), (2, 2), (5, 5)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- hg/2008/589#art:1: amending text; list corrected: cut where another list begins (+ 4 read wrongly)
theorem par_repeat_9fd23e06a0b5 : RepeatDefect [(3, 3), (3, 3)]
    [(0, 3)] := repeatDefect _ _ (by decide +kernel)
-- hg/2009/1406#art:1: amending text (+ 1 read wrongly)
theorem par_repeat_1a4ae2beb6bc : RepeatDefect [(3, 3), (3, 3), (6, 6)]
    [(0, 3)] := repeatDefect _ _ (by decide +kernel)
-- hg/2020/841#art:1: amending text (+ 9 more, 13 read wrongly)
theorem par_repeat_d1d9856a2d34 : RepeatDefect [(1, 3), (3, 4)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- lege/2015/194#art:1: amending text (+ 1 read wrongly)
theorem par_repeat_545445726d74 : RepeatDefect [(2, 5), (5, 6)]
    [(3, 5)] := repeatDefect _ _ (by decide +kernel)
-- lege/2010/202#art:1: amending text (+ 5 read wrongly)
theorem par_repeat_c0e6588a5714 : RepeatDefect [(1, 2), (2, 11)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- oug/2021/33#art:1: amending text (+ 1 read wrongly)
theorem par_repeat_dfadff0c192c : RepeatDefect [(1, 5), (5, 9)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- hg/2018/124#art:1: amending text (+ 2 more, 1 read wrongly)
theorem par_repeat_c2f92bb00b53 : RepeatDefect [(3, 4), (4, 4)]
    [(1, 4)] := repeatDefect _ _ (by decide +kernel)
-- hg/2016/771#art:1: amending text
theorem par_repeat_6b2e730ab326 : RepeatDefect [(3, 3), (5, 5), (5, 5)]
    [(1, 5)] := repeatDefect _ _ (by decide +kernel)
-- hg/2017/532#art:1: amending text
theorem par_repeat_d092af7b53ee : RepeatDefect [(2, 2), (4, 4), (4, 5)]
    [(1, 4)] := repeatDefect _ _ (by decide +kernel)
-- lege/2008/174#art:1: amending text (+ 1 more, 7 read wrongly)
theorem par_repeat_976277112a3d : RepeatDefect [(1, 4), (4, 7)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- hg/2018/136#art:1: amending text (+ 11 more, 7 read wrongly)
theorem par_repeat_b9ac7c01c56d : RepeatDefect [(1, 2), (2, 2), (4, 4)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- hg/2018/458#art:2: amending text
theorem par_repeat_c4fad9eec393 : RepeatDefect [(7, 7), (10, 10), (10, 10)]
    [(1, 10)] := repeatDefect _ _ (by decide +kernel)
-- hg/2018/80#art:2: amending text
theorem par_repeat_d70f79cd6a72 : RepeatDefect [(1, 1), (4, 4), (4, 4), (6, 6), (9, 9)]
    [(1, 4)] := repeatDefect _ _ (by decide +kernel)
-- hg/2018/800#art:1: amending text (+ 2 more, 5 read wrongly)
theorem par_repeat_c25f2f7e82ad : RepeatDefect [(1, 2), (2, 3), (5, 5)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- hg/2018/800#art:1: amending text (+ 8 more)
theorem par_repeat_1b5f23941930 : RepeatDefect [(1, 3), (3, 3), (5, 5)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- hg/2018/802#art:1: amending text (+ 1 read wrongly)
theorem par_repeat_7d93904bde79 : RepeatDefect [(1, 4), (4, 4), (6, 6)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- hg/2019/668#art:1: amending text (+ 4 more, 1 read wrongly)
theorem par_repeat_67fc320941b3 : RepeatDefect [(1, 1), (4, 4), (4, 4)]
    [(1, 4)] := repeatDefect _ _ (by decide +kernel)
-- hg/2020/864#art:1: amending text (+ 11 more, 7 read wrongly)
theorem par_repeat_438f159077a2 : RepeatDefect [(1, 2), (2, 2), (5, 5)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- hg/2020/157#art:3: amending text (+ 1 more, 6 read wrongly)
theorem par_repeat_6d9f51e820d7 : RepeatDefect [(1, 6), (6, 7)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- lege/2008/222#art:1: amending text; list corrected: cut where another list begins (+ 2 read wrongly)
theorem par_repeat_2d938464d007 : RepeatDefect [(3, 3), (3, 4)]
    [(0, 3)] := repeatDefect _ _ (by decide +kernel)
-- hg/2021/829#art:1: amending text
theorem par_repeat_7233cfebe9b8 : RepeatDefect [(1, 2), (2, 2), (4, 4), (6, 6), (10, 11)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- hg/2022/1214#art:1: amending text
theorem par_repeat_0e6b813244e9 : RepeatDefect [(1, 3), (3, 3), (12, 14)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- hg/2022/1334#art:1: amending text
theorem par_repeat_3a8e5b64eeb7 : RepeatDefect [(2, 2), (2, 2), (9, 9)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- og/2014/25#art:41: amending text (+ 2 read wrongly)
theorem par_repeat_82f6cce0871a : RepeatDefect [(1, 1), (3, 3), (5, 5), (5, 5)]
    [(2, 5)] := repeatDefect _ _ (by decide +kernel)
-- hg/2023/99#art:1: amending text
theorem par_repeat_40419b0387ea : RepeatDefect [(1, 1), (5, 5), (5, 5), (7, 7)]
    [(1, 5)] := repeatDefect _ _ (by decide +kernel)
-- hg/2024/1172#art:1: amending text
theorem par_repeat_b49df6fd50ad : RepeatDefect [(8, 8), (8, 8), (15, 22)]
    [(0, 8)] := repeatDefect _ _ (by decide +kernel)
-- lege/2021/315#art:1: amending text (+ 1 read wrongly)
theorem par_repeat_ce5d18613ff4 : RepeatDefect [(1, 2), (2, 16)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- hg/2025/400#art:1: amending text (+ 2 more, 5 read wrongly)
theorem par_repeat_61b64c424d87 : RepeatDefect [(2, 3), (3, 4)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
-- hotarare-parlament/parlament/2020/5#art:1: amending text (+ 1 more, 1 read wrongly)
theorem par_repeat_09ce61371ad5 : RepeatDefect [(1, 1), (3, 3), (3, 5)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
-- lege/2002/471#art:1: amending text
theorem par_repeat_ccf2a9470bf7 : RepeatDefect [(2, 6), (6, 6)]
    [(4, 6)] := repeatDefect _ _ (by decide +kernel)
-- ordin/anre/2018/20#art:1: amending text (+ 1 read wrongly)
theorem par_repeat_3872493863df : RepeatDefect [(1, 2), (2, 4), (7, 7)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- norma/asf/2025/22#art:1: amending text (+ 1 more, 1 read wrongly)
theorem par_repeat_e9f3bc262b40 : RepeatDefect [(4, 5), (5, 6)]
    [(1, 5)] := repeatDefect _ _ (by decide +kernel)
-- lege/2006/479#art:1: amending text (+ 2 read wrongly)
theorem par_repeat_a8702a1ec819 : RepeatDefect [(1, 2), (2, 4), (4, 4)]
    [(1, 2), (4, 4)] := repeatDefect _ _ (by decide +kernel)
-- lege/2008/35#art:26: repealed or reserved item (+ 1 read wrongly)
theorem par_repeat_1ef3bc568e0a : RepeatDefect [(1, 10), (10, 11)]
    [(9, 10)] := repeatDefect _ _ (by decide +kernel)
-- lege/2018/224#art:1: amending text (+ 3 more, 1 read wrongly)
theorem par_repeat_2d76c9f30891 : RepeatDefect [(1, 2), (2, 2), (4, 5)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- lege/2021/319#art:1: amending text (+ 3 more, 3 read wrongly)
theorem par_repeat_ebfbec04178c : RepeatDefect [(1, 1), (3, 4), (4, 4)]
    [(2, 4)] := repeatDefect _ _ (by decide +kernel)
-- lege/2013/255#art:102: amending text (+ 1 read wrongly)
theorem par_repeat_bf7610005503 : RepeatDefect [(1, 7), (7, 9)]
    [(6, 7)] := repeatDefect _ _ (by decide +kernel)
-- lege/2013/255#art:102: amending text (+ 1 read wrongly)
theorem par_repeat_681de86b9208 : RepeatDefect [(1, 7), (7, 8)]
    [(6, 7)] := repeatDefect _ _ (by decide +kernel)
-- ordin/economie/2026/459#art:1: amending text (+ 4 read wrongly)
theorem par_repeat_14f106aa6d3a : RepeatDefect [(1, 3), (3, 8)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- ordin/anre/2017/39#art:1: amending text (+ 1 read wrongly)
theorem par_repeat_fc01915a5ea5 : RepeatDefect [(3, 3), (3, 5)]
    [(0, 3)] := repeatDefect _ _ (by decide +kernel)
-- lege/2017/177#art:1: amending text (+ 1 more)
theorem par_repeat_091336f24187 : RepeatDefect [(1, 1), (8, 8), (8, 9), (12, 12)]
    [(1, 8)] := repeatDefect _ _ (by decide +kernel)
-- lege/2017/235#art:1: amending text
theorem par_repeat_d94fb263f2e1 : RepeatDefect [(1, 2), (2, 2), (4, 7)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- lege/2018/185#art:1: amending text; list corrected: cut where another list begins
theorem par_repeat_40d292e193ed : RepeatDefect [(1, 7), (7, 14)]
    [(6, 7)] := repeatDefect _ _ (by decide +kernel)
-- lege/2018/225#art:1: amending text
theorem par_repeat_13f9ddfa7e44 : RepeatDefect [(1, 6), (6, 7), (9, 9)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- lege/2018/231#art:1: amending text
theorem par_repeat_e302ca5ba4e2 : RepeatDefect [(2, 3), (6, 6), (6, 6)]
    [(2, 6)] := repeatDefect _ _ (by decide +kernel)
-- lege/2019/193#art:1: amending text (+ 2 read wrongly)
theorem par_repeat_f69cf9e9051a : RepeatDefect [(1, 2), (2, 2), (7, 7)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- lege/2018/242#art:1: amending text
theorem par_repeat_348005518c81 : RepeatDefect [(1, 2), (2, 2), (4, 8)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- lege/2018/74#art:1: amending text
theorem par_repeat_6e94ba063bd5 : RepeatDefect [(1, 2), (2, 2), (5, 5), (8, 8)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- lege/2018/88#art:1: amending text
theorem par_repeat_87160efa30a7 : RepeatDefect [(1, 9), (9, 9)]
    [(8, 9)] := repeatDefect _ _ (by decide +kernel)
-- ordin/finante/2018/1850#art:1: amending text (+ 1 more, 3 read wrongly)
theorem par_repeat_07fe63fc1b35 : RepeatDefect [(1, 2), (4, 4), (4, 4)]
    [(2, 4)] := repeatDefect _ _ (by decide +kernel)
-- lege/2019/241#art:1: amending text
theorem par_repeat_8b32fb6336ed : RepeatDefect [(1, 7), (7, 11)]
    [(6, 7)] := repeatDefect _ _ (by decide +kernel)
-- lege/2019/263#art:1: amending text (+ 1 more)
theorem par_repeat_0786f9f85fde : RepeatDefect [(8, 8), (8, 8)]
    [(0, 8)] := repeatDefect _ _ (by decide +kernel)
-- lege/2020/122#art:1: amending text
theorem par_repeat_18d74ac03f42 : RepeatDefect [(3, 4), (4, 7)]
    [(1, 4)] := repeatDefect _ _ (by decide +kernel)
-- lege/2022/190#art:1: amending text
theorem par_repeat_f446b5e37924 : RepeatDefect [(1, 2), (2, 2), (11, 11)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- lege/2022/249#art:1: amending text
theorem par_repeat_46926580c5f7 : RepeatDefect [(1, 3), (3, 3), (37, 37)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- lege/2024/306#art:1: amending text (+ 1 more, 1 read wrongly)
theorem par_repeat_2e057c323e70 : RepeatDefect [(1, 8), (8, 8)]
    [(7, 8)] := repeatDefect _ _ (by decide +kernel)
-- lege/2025/239#art:29: amending text
theorem par_repeat_ccdf4a9e413c : RepeatDefect [(3, 3), (5, 6), (6, 6), (8, 8)]
    [(2, 6)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2005/01-24#art:5: versions; list corrected: cut where another list begins (+ 4 read wrongly)
theorem par_repeat_d68f3841c4ac : RepeatDefect [(2, 2), (29, 33), (33, 33)]
    [(5, 33)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2005/01-24#art:8~2: versions (+ 4 read wrongly)
theorem par_repeat_9b7d9a32eec1 : RepeatDefect [(1, 5), (5, 10), (39, 41)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2005/05-26#art:15: versions
theorem par_repeat_1134ffa85a8b : RepeatDefect [(1, 6), (6, 8), (8, 10)]
    [(5, 6), (8, 8)] := repeatDefect _ _ (by decide +kernel)
-- norma/asf/2020/20#art:1: amending text
theorem par_repeat_ca5579853e09 : RepeatDefect [(2, 3), (3, 3), (7, 7)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
-- norma/asf/2023/42#art:1: amending text (+ 1 more)
theorem par_repeat_ba3b57c20c0b : RepeatDefect [(1, 3), (3, 3), (7, 7), (11, 11)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- oug/2017/79#art:1: amending text (+ 1 read wrongly)
theorem par_repeat_38072ed77343 : RepeatDefect [(1, 2), (2, 2), (9, 9)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- og/2023/16#art:1: amending text (+ 1 read wrongly)
theorem par_repeat_06eca77d527b : RepeatDefect [(1, 2), (4, 5), (5, 5)]
    [(3, 5)] := repeatDefect _ _ (by decide +kernel)
-- og/2008/6#art:1: amending text (+ 1 more)
theorem par_repeat_5b42957a8b87 : RepeatDefect [(2, 3), (3, 5)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
-- og/2011/1#art:1: amending text
theorem par_repeat_abbe914b683a : RepeatDefect [(6, 6), (6, 6), (13, 13)]
    [(0, 6)] := repeatDefect _ _ (by decide +kernel)
-- oug/2020/81#art:1: amending text (+ 2 read wrongly)
theorem par_repeat_23692902ad4f : RepeatDefect [(2, 2), (2, 2), (4, 5)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- og/2014/25#art:41: repealed or reserved item
theorem par_repeat_3f1ee3f0b648 : RepeatDefect [(1, 3), (3, 12)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- og/2017/11#art:1: amending text
theorem par_repeat_3359cc29af20 : RepeatDefect [(5, 5), (5, 5), (7, 8)]
    [(0, 5)] := repeatDefect _ _ (by decide +kernel)
-- og/2017/30#art:1: amending text
theorem par_repeat_2670673c9a32 : RepeatDefect [(1, 2), (2, 2), (8, 8)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- og/2019/9#art:1: amending text (+ 1 more)
theorem par_repeat_061956cfa353 : RepeatDefect [(1, 2), (2, 2), (5, 6)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- og/2021/3#art:4: amending text
theorem par_repeat_711b8f2dd15f : RepeatDefect [(1, 3), (6, 6), (6, 6)]
    [(3, 6)] := repeatDefect _ _ (by decide +kernel)
-- og/2022/11#art:1: amending text
theorem par_repeat_37d137171102 : RepeatDefect [(1, 1), (3, 3), (3, 3), (13, 15)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
-- og/2022/16#art:1: amending text
theorem par_repeat_8b45197e41b4 : RepeatDefect [(1, 2), (7, 7), (7, 7)]
    [(2, 7)] := repeatDefect _ _ (by decide +kernel)
-- og/2023/18#art:1: amending text
theorem par_repeat_4f661a9a17f5 : RepeatDefect [(5, 5), (7, 7), (7, 9)]
    [(1, 7)] := repeatDefect _ _ (by decide +kernel)
-- og/2024/22#art:1: amending text
theorem par_repeat_02964be85daa : RepeatDefect [(1, 2), (2, 2), (4, 5), (7, 7)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- ordin/finante/2010/143#art:1: amending text; list corrected: cut where another list begins (+ 2 read wrongly)
theorem par_repeat_b7cf35f9421e : RepeatDefect [(2, 3), (3, 3)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
-- oug/2014/2#art:1: amending text (+ 1 read wrongly)
theorem par_repeat_d945e7ecc784 : RepeatDefect [(1, 4), (4, 4), (8, 8)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- ordin/agricultura/2025/336#art:1: amending text
theorem par_repeat_c8cd4d726537 : RepeatDefect [(1, 2), (5, 5), (5, 5)]
    [(2, 5)] := repeatDefect _ _ (by decide +kernel)
-- ordin/anre/2019/205#art:1: amending text (+ 2 read wrongly)
theorem par_repeat_33185529673e : RepeatDefect [(2, 2), (4, 4), (4, 4)]
    [(1, 4)] := repeatDefect _ _ (by decide +kernel)
-- ordin/anaf/2017/2899#art:1: amending text; list corrected: cut where another list begins
theorem par_repeat_2528cb61d7a7 : RepeatDefect [(1, 1), (6, 6), (6, 7)]
    [(1, 6)] := repeatDefect _ _ (by decide +kernel)
-- ordin/anaf/2026/411#art:1: amending text (+ 1 read wrongly)
theorem par_repeat_bc934301425b : RepeatDefect [(1, 4), (4, 4), (6, 7)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- ordin/anre/2018/33#art:1: amending text
theorem par_repeat_fb9c8e848947 : RepeatDefect [(1, 4), (4, 5), (7, 7)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- ordin/anre/2019/221#art:1: amending text
theorem par_repeat_b26b3f671a4e : RepeatDefect [(1, 2), (2, 2), (4, 6)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- ordin/anre/2021/20#art:1: amending text
theorem par_repeat_39e9af8908f6 : RepeatDefect [(2, 3), (3, 3), (5, 7)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
-- ordin/anre/2023/96#art:1: amending text
theorem par_repeat_903ca5d88d11 : RepeatDefect [(1, 2), (2, 3), (5, 7), (12, 12)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- oug/2021/16#art:1: amending text
theorem par_repeat_a6a0433e5481 : RepeatDefect [(3, 3), (3, 3), (5, 5)]
    [(0, 3)] := repeatDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2018/96#art:1: amending text
theorem par_repeat_6cebcaace524 : RepeatDefect [(1, 4), (4, 15)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2025/2400#art:1: amending text
theorem par_repeat_dcf5809e5120 : RepeatDefect [(1, 3), (3, 4), (9, 9)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- ordin/aparare/2022/58#art:1: amending text
theorem par_repeat_39c95f7f4abc : RepeatDefect [(1, 6), (6, 7), (7, 9)]
    [(5, 6), (7, 7)] := repeatDefect _ _ (by decide +kernel)
-- ordin/aparare/2023/16#art:1: amending text
theorem par_repeat_05469c65d4a4 : RepeatDefect [(1, 2), (2, 6), (6, 7), (7, 15)]
    [(1, 2), (6, 6), (8, 7)] := repeatDefect _ _ (by decide +kernel)
-- ordin/aparare/2026/142#art:1: amending text (+ 1 more)
theorem par_repeat_4d4696ba9c17 : RepeatDefect [(1, 2), (2, 4), (8, 8)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- ordin/comunicatii/2019/455#art:1: amending text
theorem par_repeat_147d1d600669 : RepeatDefect [(1, 1), (3, 3), (8, 8), (8, 8)]
    [(2, 8)] := repeatDefect _ _ (by decide +kernel)
-- ordin/cultura/2021/3032#art:1: amending text
theorem par_repeat_366aa7afbaeb : RepeatDefect [(1, 6), (6, 12)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- ordin/dezvoltare/2022/2837#art:1: amending text
theorem par_repeat_e571576dfdab : RepeatDefect [(1, 3), (3, 41)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- ordin/dezvoltare/2023/2672#art:1: amending text
theorem par_repeat_5e8873d14f41 : RepeatDefect [(1, 3), (3, 4), (8, 8)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- ordin/economie/2009/1460#art:1: amending text
theorem par_repeat_9ec7c238b1fb : RepeatDefect [(1, 2), (2, 3), (7, 8)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- ordin/educatie/2023/3796#art:1: amending text
theorem par_repeat_c18e48d43cef : RepeatDefect [(1, 3), (3, 4), (7, 7)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- ordin/educatie/2025/5415#art:1: amending text
theorem par_repeat_0e258e0c1966 : RepeatDefect [(4, 4), (4, 4), (6, 7)]
    [(0, 4)] := repeatDefect _ _ (by decide +kernel)
-- oug/2017/99#art:1: amending text
theorem par_repeat_a298676e824e : RepeatDefect [(1, 3), (3, 4), (6, 6)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- ordin/finante/2021/710#art:1: amending text
theorem par_repeat_e06c07b0ab87 : RepeatDefect [(4, 4), (4, 5)]
    [(0, 4)] := repeatDefect _ _ (by decide +kernel)
-- ordin/finante/2023/1517#art:1: amending text; list corrected: cut where another list begins
theorem par_repeat_b90cf1115629 : RepeatDefect [(1, 6), (6, 7)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- ordin/finante/2023/2538#art:1: amending text; list corrected: cut where another list begins
theorem par_repeat_a01a39d4c621 : RepeatDefect [(1, 1), (3, 4), (4, 6)]
    [(2, 4)] := repeatDefect _ _ (by decide +kernel)
-- ordin/finante/2024/724#art:1: amending text
theorem par_repeat_0d6f5fa06b26 : RepeatDefect [(1, 3), (3, 3), (7, 7)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- ordin/imm/2005/143#art:1: amending text
theorem par_repeat_af7538bb60bc : RepeatDefect [(1, 2), (2, 3), (3, 12)]
    [(1, 2), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- ordin/interne/2024/185#art:1: amending text
theorem par_repeat_f017b6556ddb : RepeatDefect [(2, 2), (2, 2), (4, 5), (8, 9)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- ordin/mediu/2018/278#art:1: amending text
theorem par_repeat_76307c5f5f75 : RepeatDefect [(1, 1), (4, 4), (4, 4), (11, 11)]
    [(1, 4)] := repeatDefect _ _ (by decide +kernel)
-- ordin/mediu/2023/328#art:1: amending text
theorem par_repeat_678a3e858f38 : RepeatDefect [(1, 2), (2, 2), (5, 5), (8, 9)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- ordin/mediu/2024/597#art:1: amending text
theorem par_repeat_f6e3160dd4c8 : RepeatDefect [(1, 2), (2, 24)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- ordin/mediu/2026/163#art:1: amending text
theorem par_repeat_cf7859924f22 : RepeatDefect [(1, 2), (4, 7), (7, 9)]
    [(5, 7)] := repeatDefect _ _ (by decide +kernel)
-- ordin/sanatate/2012/680#art:1: amending text
theorem par_repeat_760aee6fc257 : RepeatDefect [(1, 8), (8, 10)]
    [(7, 8)] := repeatDefect _ _ (by decide +kernel)
-- ordin/sanatate/2015/1211#art:1: amending text (+ 1 more, 1 read wrongly)
theorem par_repeat_0c3a2d7ffc16 : RepeatDefect [(4, 5), (5, 5)]
    [(1, 5)] := repeatDefect _ _ (by decide +kernel)
-- ordin/sanatate/2019/1223#art:1: amending text
theorem par_repeat_44dfcd6166bc : RepeatDefect [(1, 1), (4, 4), (4, 6), (6, 6), (11, 11)]
    [(1, 4), (4, 6)] := repeatDefect _ _ (by decide +kernel)
-- ordin/sanatate/2022/3295#art:1: amending text
theorem par_repeat_12584777fad0 : RepeatDefect [(6, 7), (7, 7)]
    [(1, 7)] := repeatDefect _ _ (by decide +kernel)
-- ordin/transporturi/2005/2231#art:1: amending text
theorem par_repeat_0b8de293b012 : RepeatDefect [(1, 2), (2, 31)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- ordin/transporturi/2021/1421#art:1: amending text
theorem par_repeat_863523ac26a1 : RepeatDefect [(1, 2), (6, 7), (12, 12), (12, 12)]
    [(4, 12)] := repeatDefect _ _ (by decide +kernel)
-- ordin/transporturi/2023/1014#art:1: amending text (+ 1 more)
theorem par_repeat_93af57cad3b4 : RepeatDefect [(1, 2), (2, 10)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- oug/2005/196#art:13: versions
theorem par_repeat_5a6e24b377fc : RepeatDefect [(1, 4), (4, 19)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- oug/2007/100#art:2: amending text; list corrected: cut where another list begins
theorem par_repeat_0e8e4cda76b4 : RepeatDefect [(2, 2), (4, 4), (4, 4), (6, 6)]
    [(1, 4)] := repeatDefect _ _ (by decide +kernel)
-- oug/2008/181#art:1: amending text
theorem par_repeat_e5d26c596260 : RepeatDefect [(1, 2), (2, 5), (10, 10)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- oug/2017/107#art:1: amending text; list corrected: cut where another list begins
theorem par_repeat_57142552998e : RepeatDefect [(2, 3), (3, 6)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
-- oug/2018/48#art:2: amending text
theorem par_repeat_5a743342b892 : RepeatDefect [(2, 3), (3, 7)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
-- oug/2018/74#art:1: amending text (+ 1 more)
theorem par_repeat_6f161c4fca1a : RepeatDefect [(1, 1), (3, 3), (3, 6)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
-- oug/2019/40#art:1: amending text
theorem par_repeat_f29c9b44e050 : RepeatDefect [(1, 2), (2, 2), (5, 5), (8, 10)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- oug/2023/9#art:1: amending text (+ 1 read wrongly)
theorem par_repeat_f368726e9022 : RepeatDefect [(1, 3), (3, 3), (5, 7)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- oug/2021/13#art:1: amending text
theorem par_repeat_1c05dc5b9c0f : RepeatDefect [(1, 1), (5, 5), (5, 5), (12, 12), (14, 14), (16, 16)]
    [(1, 5)] := repeatDefect _ _ (by decide +kernel)
-- oug/2023/76#art:1: amending text
theorem par_repeat_3ae5b66e92fb : RepeatDefect [(1, 2), (2, 3), (8, 9)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- oug/2024/16#art:1: amending text
theorem par_repeat_96b8d2001ee6 : RepeatDefect [(1, 2), (5, 9), (9, 9)]
    [(6, 9)] := repeatDefect _ _ (by decide +kernel)
-- oug/2026/37#art:1: amending text
theorem par_repeat_8e0dce775108 : RepeatDefect [(1, 2), (4, 4), (4, 5)]
    [(2, 4)] := repeatDefect _ _ (by decide +kernel)
-- oug/2026/7#art:1: amending text
theorem par_repeat_6ae5ea64b0e8 : RepeatDefect [(1, 6), (6, 8)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- regulament/asf/2018/2#art:1: amending text
theorem par_repeat_c98a4c1fb6f4 : RepeatDefect [(1, 2), (2, 2), (4, 4), (11, 12)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- hg/2020/598#art:1: amending text, repealed or reserved item (+ 3 more, 10 read wrongly)
theorem par_jump_e980f2daccb8 : JumpDefect [(1, 1), (3, 3), (5, 6)]
    [(0, 1, 3), (1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- hg/2020/314#art:2: amending text (+ 5 more, 12 read wrongly)
theorem par_jump_c7155816d938 : JumpDefect [(1, 3), (8, 8)]
    [(2, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- hg/1999/55#art:10: amending text (+ 22 more, 25 read wrongly)
theorem par_jump_28f72ea92531 : JumpDefect [(1, 2), (6, 6)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- hg/2019/454#art:1: amending text (+ 6 more, 4 read wrongly)
theorem par_jump_653c1059dd8d : JumpDefect [(1, 2), (7, 8)]
    [(1, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- hg/2007/388#art:1: amending text (+ 4 more, 3 read wrongly)
theorem par_jump_ae09b5782222 : JumpDefect [(2, 2), (7, 7)]
    [(0, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- lege/2023/36#art:2: amending text (+ 1 read wrongly)
theorem par_jump_a8a00fe4867f : JumpDefect [(4, 4), (8, 9)]
    [(0, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- og/2018/10#art:1: repealed or reserved item, amending text (+ 1 read wrongly)
theorem par_jump_3af9f8a35114 : JumpDefect [(4, 4), (7, 7), (10, 10)]
    [(0, 4, 7), (1, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- hg/2014/1027#art:1: amending text (+ 53 more, 37 read wrongly)
theorem par_jump_03f84991956e : JumpDefect [(1, 1), (6, 6)]
    [(0, 1, 6)] := jumpDefect _ _ (by decide +kernel)
-- hg/2017/357#art:1: amending text (+ 4 more, 1 read wrongly)
theorem par_jump_db4a1b879937 : JumpDefect [(1, 4), (9, 9)]
    [(3, 4, 9)] := jumpDefect _ _ (by decide +kernel)
-- oug/2023/72#art:4: amending text
theorem par_jump_0bb4bc2df453 : JumpDefect [(1, 1), (24, 24)]
    [(0, 1, 24)] := jumpDefect _ _ (by decide +kernel)
-- lege/2018/328#art:1: repealed or reserved item (+ 6 read wrongly)
theorem par_jump_5eac3a5be78c : JumpDefect [(1, 5), (9, 9)]
    [(4, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- hg/1999/833#art:1: repealed or reserved item (+ 16 more, 4 read wrongly)
theorem par_jump_f8130288942d : JumpDefect [(3, 3), (6, 6)]
    [(0, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- hg/2017/284#art:1: amending text (+ 90 more, 71 read wrongly)
theorem par_jump_3e8454915ed0 : JumpDefect [(1, 1), (5, 5)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
-- hg/2018/356#art:1: amending text (+ 12 more, 18 read wrongly)
theorem par_jump_69d9dbfab61e : JumpDefect [(1, 1), (9, 9)]
    [(0, 1, 9)] := jumpDefect _ _ (by decide +kernel)
-- hg/2018/533#art:2: amending text (+ 16 more, 6 read wrongly)
theorem par_jump_172caf5e3605 : JumpDefect [(2, 2), (6, 6)]
    [(0, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- hg/2024/538#art:1: repealed or reserved item (+ 1 more, 3 read wrongly)
theorem par_jump_ab0136b09fff : JumpDefect [(1, 3), (6, 8)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- lege/2005/194#art:1: amending text (+ 4 more, 15 read wrongly)
theorem par_jump_bc24ba6ee66e : JumpDefect [(1, 2), (8, 8)]
    [(1, 2, 8)] := jumpDefect _ _ (by decide +kernel)
-- hg/2022/482#art:1: repealed or reserved item (+ 6 more, 11 read wrongly)
theorem par_jump_00ed4dcacea0 : JumpDefect [(1, 1), (6, 7)]
    [(0, 1, 6)] := jumpDefect _ _ (by decide +kernel)
-- hg/2004/992#art:1: repealed or reserved item (+ 4 more, 3 read wrongly)
theorem par_jump_8f9cd0839d10 : JumpDefect [(1, 1), (7, 8)]
    [(0, 1, 7)] := jumpDefect _ _ (by decide +kernel)
-- hg/2016/877#art:1: repealed or reserved item (+ 11 more, 39 read wrongly)
theorem par_jump_fa7d4348fcf9 : JumpDefect [(1, 1), (3, 3), (5, 5)]
    [(0, 1, 3), (1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- hg/2020/1035#art:1: amending text (+ 3 more, 6 read wrongly)
theorem par_jump_346bdc447cfb : JumpDefect [(1, 3), (9, 9)]
    [(2, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- lege/2014/86#art:1: amending text (+ 6 more, 6 read wrongly)
theorem par_jump_980d1c5d0829 : JumpDefect [(1, 2), (9, 9)]
    [(1, 2, 9)] := jumpDefect _ _ (by decide +kernel)
-- hg/2010/1300#art:1: repealed or reserved item (+ 37 more, 39 read wrongly)
theorem par_jump_45d7891cbf08 : JumpDefect [(2, 2), (4, 4)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2022/336#art:1: amending text (+ 2 read wrongly)
theorem par_jump_5a9aa3b29472 : JumpDefect [(8, 8), (11, 11)]
    [(0, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- hg/2022/678#art:1: repealed or reserved item (+ 6 more, 14 read wrongly)
theorem par_jump_4cc0632a44cb : JumpDefect [(2, 2), (4, 5)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- hg/2002/66#art:1: amending text (+ 14 more, 6 read wrongly)
theorem par_jump_446f955e7f61 : JumpDefect [(4, 4), (6, 6)]
    [(0, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- ordin/finante/2003/1418#art:1: amending text (+ 1 read wrongly)
theorem par_jump_9877e6b09561 : JumpDefect [(9, 9), (14, 14)]
    [(0, 9, 14)] := jumpDefect _ _ (by decide +kernel)
-- lege/2012/136#art:1: amending text, repealed or reserved item (+ 3 read wrongly)
theorem par_jump_4ffa150fca09 : JumpDefect [(2, 2), (7, 7), (9, 9)]
    [(0, 2, 7), (1, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- lege/2022/190#art:1: amending text (+ 1 read wrongly)
theorem par_jump_cbad1aee9167 : JumpDefect [(1, 1), (4, 4), (6, 8)]
    [(0, 1, 4), (1, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- lege/2022/265#art:130: amending text (+ 3 more, 3 read wrongly)
theorem par_jump_135f947de022 : JumpDefect [(4, 4), (8, 8)]
    [(0, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- hg/2024/594#art:1: repealed or reserved item (+ 4 more, 10 read wrongly)
theorem par_jump_9acc98393a9c : JumpDefect [(1, 1), (3, 3), (7, 7)]
    [(0, 1, 3), (1, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- og/2024/44#art:6: repealed or reserved item (+ 2 more, 3 read wrongly)
theorem par_jump_4153105efb66 : JumpDefect [(1, 1), (4, 4), (8, 8)]
    [(0, 1, 4), (1, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- lege/2001/767#art:1: amending text (+ 12 more, 14 read wrongly)
theorem par_jump_fc32ae064f1e : JumpDefect [(1, 2), (5, 6)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- oug/2018/114#art:61: amending text (+ 4 read wrongly)
theorem par_jump_39b82a9482c6 : JumpDefect [(1, 1), (4, 5), (7, 7)]
    [(0, 1, 4), (2, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- lege/2022/22#art:1: amending text (+ 1 read wrongly)
theorem par_jump_8b0d4e281aad : JumpDefect [(2, 3), (7, 7)]
    [(1, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- og/2025/16#art:12: amending text (+ 1 more, 8 read wrongly)
theorem par_jump_b3efe10eca44 : JumpDefect [(1, 1), (3, 9)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- lege/2015/71#art:1: amending text
theorem par_jump_134d369dd3d0 : JumpDefect [(7, 7), (11, 11)]
    [(0, 7, 11)] := jumpDefect _ _ (by decide +kernel)
-- lege/2013/255#art:88: repealed or reserved item (+ 2 more, 3 read wrongly)
theorem par_jump_948e5be99acc : JumpDefect [(3, 3), (9, 9)]
    [(0, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- hg/2018/419#art:4: repealed or reserved item (+ 31 more, 16 read wrongly)
theorem par_jump_e111e03417b5 : JumpDefect [(1, 3), (6, 6)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- og/2007/47#art:1: amending text (+ 2 read wrongly)
theorem par_jump_0f05f2bc3184 : JumpDefect [(1, 5), (10, 11)]
    [(4, 5, 10)] := jumpDefect _ _ (by decide +kernel)
-- decizie/ancom/2013/513#art:1: repealed or reserved item (+ 32 more, 13 read wrongly)
theorem par_jump_493ede03002c : JumpDefect [(3, 3), (5, 5)]
    [(0, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- regulament/asf/2020/29#art:1: repealed or reserved item (+ 1 read wrongly)
theorem par_jump_530237f5c564 : JumpDefect [(1, 4), (8, 9)]
    [(3, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- lege/2017/240#art:1: amending text (+ 1 more, 5 read wrongly)
theorem par_jump_8ba7a5f0dc63 : JumpDefect [(1, 3), (7, 8)]
    [(2, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-concurenta-228-2015/anexa#text: amending text (+ 3 more)
theorem par_jump_49857c26de8b : JumpDefect [(5, 5), (9, 9)]
    [(0, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- hg/2022/165#art:1: repealed or reserved item (+ 1 more, 1 read wrongly)
theorem par_jump_4aac140eb472 : JumpDefect [(1, 2), (4, 5), (7, 7)]
    [(1, 2, 4), (3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- lege/2009/277#art:1: amending text (+ 1 more, 1 read wrongly)
theorem par_jump_21d533574801 : JumpDefect [(7, 7), (9, 10)]
    [(0, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- ordin/agricultura/2016/796#art:1: repealed or reserved item (+ 1 read wrongly)
theorem par_jump_395c9d61b6e2 : JumpDefect [(2, 4), (6, 7)]
    [(2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-dezvoltare-282-2001/anexa#text: amending text (+ 3 more)
theorem par_jump_60ae9225fade : JumpDefect [(1, 1), (21, 21), (41, 41), (501, 501)]
    [(0, 1, 21), (1, 21, 41), (2, 41, 501)] := jumpDefect _ _ (by decide +kernel)
-- lege/2022/357#art:1: amending text (+ 3 more, 17 read wrongly)
theorem par_jump_6bd0f9f35db4 : JumpDefect [(1, 2), (4, 7)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- hg/2023/372#art:1: repealed or reserved item
theorem par_jump_2649d268aa2d : JumpDefect [(2, 3), (9, 10)]
    [(1, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- lege/2024/100#art:3: repealed or reserved item; list corrected: cut where another list begins (+ 1 read wrongly)
theorem par_jump_b4b8aa5f0268 : JumpDefect [(1, 1), (3, 3)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- hg/2013/877#art:1: amending text (+ 6 more, 4 read wrongly)
theorem par_jump_c6d8456e840c : JumpDefect [(2, 3), (6, 6)]
    [(1, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- hg/2017/817#art:7: amending text (+ 3 more, 2 read wrongly)
theorem par_jump_6b54e2ad0c88 : JumpDefect [(3, 3), (8, 8)]
    [(0, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2025/1139#art:1: amending text (+ 1 read wrongly)
theorem par_jump_a8fbe3474f4d : JumpDefect [(2, 2), (19, 19)]
    [(0, 2, 19)] := jumpDefect _ _ (by decide +kernel)
-- hg/2018/569#art:1: amending text (+ 15 more, 19 read wrongly)
theorem par_jump_f1af194dc4d8 : JumpDefect [(1, 1), (8, 8)]
    [(0, 1, 8)] := jumpDefect _ _ (by decide +kernel)
-- lege/2018/70#art:1: repealed or reserved item (+ 3 read wrongly)
theorem par_jump_15eb44863d25 : JumpDefect [(1, 1), (3, 3), (6, 7)]
    [(0, 1, 3), (1, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- lege/2022/198#art:2: repealed or reserved item; list corrected: cut where another list begins (+ 4 read wrongly)
theorem par_jump_69a4a5b26e23 : JumpDefect [(1, 3), (5, 5)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2023/165#art:1: repealed or reserved item (+ 4 more, 3 read wrongly)
theorem par_jump_2e8a9e1d59e4 : JumpDefect [(1, 4), (7, 7)]
    [(3, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- lege/2011/117#art:1: repealed or reserved item (+ 9 more, 10 read wrongly)
theorem par_jump_cb1f51af5a5f : JumpDefect [(1, 1), (3, 3), (6, 6)]
    [(0, 1, 3), (1, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- lege/2023/40#art:1: repealed or reserved item (+ 3 more, 4 read wrongly)
theorem par_jump_09cc1eb2d494 : JumpDefect [(1, 3), (6, 7)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- og/2006/30#art:1: repealed or reserved item, amending text (+ 1 more, 4 read wrongly)
theorem par_jump_1929a2efc009 : JumpDefect [(1, 1), (4, 4), (7, 7)]
    [(0, 1, 4), (1, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- hg/2021/884#art:4: repealed or reserved item (+ 1 read wrongly)
theorem par_jump_c8d0ee6b358b : JumpDefect [(1, 1), (5, 6), (8, 8)]
    [(0, 1, 5), (2, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- lege/2018/242#art:1: amending text
theorem par_jump_7bbdfd700286 : JumpDefect [(1, 1), (5, 8)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
-- lege/2018/234#art:1: amending text (+ 4 more, 4 read wrongly)
theorem par_jump_2c5bc48f7cb6 : JumpDefect [(1, 1), (4, 8)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
-- lege/2023/119#art:1: amending text
theorem par_jump_6ba602f5a7b5 : JumpDefect [(6, 6), (13, 13)]
    [(0, 6, 13)] := jumpDefect _ _ (by decide +kernel)
-- oug/2020/114#art:4: amending text, repealed or reserved item (+ 1 read wrongly)
theorem par_jump_038382bd594b : JumpDefect [(1, 1), (9, 9), (11, 11)]
    [(0, 1, 9), (1, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- hg/2004/280#art:1: amending text (+ 34 more, 16 read wrongly)
theorem par_jump_0eb45ed665af : JumpDefect [(2, 2), (5, 5)]
    [(0, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-sanatate-1857-2023/anexa#sec:2: suffix or variant (+ 7 read wrongly)
theorem par_jump_96ea0e1bdfcb : JumpDefect [(1, 4), (6, 10)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- lege/2020/91#art:2: repealed or reserved item (+ 5 more, 4 read wrongly)
theorem par_jump_9cdd47bccdca : JumpDefect [(1, 1), (5, 5), (7, 7)]
    [(0, 1, 5), (1, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2026/966#art:1: amending text (+ 1 read wrongly)
theorem par_jump_59a601b879bd : JumpDefect [(1, 1), (5, 5), (13, 13)]
    [(0, 1, 5), (1, 5, 13)] := jumpDefect _ _ (by decide +kernel)
-- lege/2009/264#art:1: amending text (+ 1 more, 3 read wrongly)
theorem par_jump_4221cf36eff6 : JumpDefect [(2, 2), (9, 9)]
    [(0, 2, 9)] := jumpDefect _ _ (by decide +kernel)
-- lege/2021/212#art:1: amending text; list corrected: cut where another list begins (+ 1 read wrongly)
theorem par_jump_afef5c1951cc : JumpDefect [(3, 6), (9, 9)]
    [(3, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- hg/2020/247#art:1: amending text (+ 23 more, 15 read wrongly)
theorem par_jump_2672dcafb023 : JumpDefect [(1, 1), (5, 6)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anre/2020/87#art:1: amending text; list corrected: cut where another list begins (+ 2 read wrongly)
theorem par_jump_f31fa60b34a6 : JumpDefect [(1, 2), (4, 4)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- lege/2013/2#art:7: amending text (+ 4 more, 1 read wrongly)
theorem par_jump_916e79305e58 : JumpDefect [(4, 4), (6, 7)]
    [(0, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- hg/2015/212#art:5: amending text (+ 4 more, 2 read wrongly)
theorem par_jump_44d2f60b0108 : JumpDefect [(3, 3), (5, 6)]
    [(0, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- lege/2017/273#art:1: repealed or reserved item (+ 3 more, 3 read wrongly)
theorem par_jump_5cce0db20734 : JumpDefect [(5, 5), (8, 8)]
    [(0, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- lege/2018/328#art:1: amending text (+ 1 more, 9 read wrongly)
theorem par_jump_210e1239fb8c : JumpDefect [(1, 1), (3, 7)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anre/2019/2#art:1: repealed or reserved item, amending text (+ 2 more, 1 read wrongly)
theorem par_jump_71459ff9cf2c : JumpDefect [(1, 1), (5, 5), (8, 8)]
    [(0, 1, 5), (1, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- lege/2020/295#art:1: amending text (+ 1 more, 6 read wrongly)
theorem par_jump_8574c692ec0e : JumpDefect [(1, 2), (13, 13)]
    [(1, 2, 13)] := jumpDefect _ _ (by decide +kernel)
-- hg/2020/1118#art:1: amending text (+ 6 read wrongly)
theorem par_jump_ca3f13c4ccac : JumpDefect [(1, 6), (8, 8)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- regulament/asf/2023/2#art:1: amending text (+ 7 read wrongly)
theorem par_jump_a1c7a1b439de : JumpDefect [(1, 6), (9, 9)]
    [(5, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- lege/2015/198#art:1: amending text, repealed or reserved item (+ 3 more, 7 read wrongly)
theorem par_jump_9853ed0b8a4f : JumpDefect [(1, 2), (4, 4), (6, 6)]
    [(1, 2, 4), (2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- hg/1996/174#art:1: amending text
theorem par_jump_2f293d3d4774 : JumpDefect [(1, 2), (14, 14), (127, 128)]
    [(1, 2, 14), (2, 14, 127)] := jumpDefect _ _ (by decide +kernel)
-- ordin/educatie/2022/6404#art:1: amending text (+ 2 more, 1 read wrongly)
theorem par_jump_5dd221fa7370 : JumpDefect [(1, 1), (4, 4), (6, 7)]
    [(0, 1, 4), (1, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- regulament/asf/2021/5#art:1: amending text, repealed or reserved item (+ 1 read wrongly)
theorem par_jump_420a2fb0cbbb : JumpDefect [(1, 3), (6, 7), (9, 9)]
    [(2, 3, 6), (4, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- hg/2001/1196#art:1: repealed or reserved item
theorem par_jump_cd1941d4a9e5 : JumpDefect [(19, 19), (34, 35), (75, 75), (82, 82)]
    [(0, 19, 34), (2, 35, 75), (3, 75, 82)] := jumpDefect _ _ (by decide +kernel)
-- hg/2002/1481#art:1: amending text
theorem par_jump_8384277a0b64 : JumpDefect [(21, 21), (41, 41)]
    [(0, 21, 41)] := jumpDefect _ _ (by decide +kernel)
-- hg/2002/434#art:1: repealed or reserved item
theorem par_jump_b4266a45163e : JumpDefect [(12, 12), (20, 20)]
    [(0, 12, 20)] := jumpDefect _ _ (by decide +kernel)
-- hg/2003/882#art:1: repealed or reserved item; list corrected: numbers printed inside a line put back (+ 1 read
--   wrongly)
theorem par_jump_45eaa2b6714d : JumpDefect [(1, 5), (7, 7), (9, 9)]
    [(4, 5, 7), (5, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- hg/2004/1939#art:3: repealed or reserved item
theorem par_jump_aae58dacbc0e : JumpDefect [(3, 3), (8, 8), (11, 11)]
    [(0, 3, 8), (1, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- hg/2004/1976#art:1: amending text
theorem par_jump_e9b58e4476a4 : JumpDefect [(10, 10), (63, 63), (73, 73)]
    [(0, 10, 63), (1, 63, 73)] := jumpDefect _ _ (by decide +kernel)
-- hg/2004/2280#art:1: amending text (+ 1 more, 1 read wrongly)
theorem par_jump_ab8dd6dd91e9 : JumpDefect [(1, 2), (51, 51)]
    [(1, 2, 51)] := jumpDefect _ _ (by decide +kernel)
-- hg/2024/1338#art:2: amending text (+ 2 more, 3 read wrongly)
theorem par_jump_15ae2a157b2d : JumpDefect [(1, 2), (6, 8)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- ordin/agricultura/2018/1416#art:1: amending text (+ 1 more, 1 read wrongly)
theorem par_jump_b28a009e4fbe : JumpDefect [(2, 2), (4, 7)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- hg/2004/739#art:1: amending text
theorem par_jump_dceb2ab61509 : JumpDefect [(26, 26), (31, 31), (40, 40), (74, 74), (96, 96), (103, 104), (110, 110), (118, 118)]
    [(0, 26, 31), (1, 31, 40), (2, 40, 74), (3, 74, 96), (4, 96, 103), (6, 104, 110), (7, 110, 118)] := jumpDefect _ _ (by decide +kernel)
-- hg/2004/741#art:1: amending text
theorem par_jump_193cd9f13cb9 : JumpDefect [(32, 32), (37, 37), (46, 46), (53, 53), (91, 91), (95, 95), (101, 101), (124, 124), (135, 136), (142, 142), (154, 154)]
    [(0, 32, 37), (1, 37, 46), (2, 46, 53), (3, 53, 91), (4, 91, 95), (5, 95, 101), (6, 101, 124), (7, 124, 135), (9, 136, 142), (10, 142, 154)] := jumpDefect _ _ (by decide +kernel)
-- lege/2018/185#art:1: amending text (+ 2 more, 4 read wrongly)
theorem par_jump_4f7fe796dfb6 : JumpDefect [(1, 1), (8, 9)]
    [(0, 1, 8)] := jumpDefect _ _ (by decide +kernel)
-- ordin/finante/1994/235#art:1: amending text (+ 2 read wrongly)
theorem par_jump_b432b654abc0 : JumpDefect [(1, 2), (10, 13)]
    [(1, 2, 10)] := jumpDefect _ _ (by decide +kernel)
-- oug/2021/70#art:1: amending text (+ 3 read wrongly)
theorem par_jump_f636c599a572 : JumpDefect [(2, 2), (4, 6)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- hg/2006/258#art:2: repealed or reserved item, amending text (+ 3 read wrongly)
theorem par_jump_4323b96a8241 : JumpDefect [(1, 1), (3, 4), (8, 8)]
    [(0, 1, 3), (2, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- lege/2018/241#art:1: repealed or reserved item (+ 3 more, 2 read wrongly)
theorem par_jump_8c2a8a6aea15 : JumpDefect [(1, 4), (7, 8)]
    [(3, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- hg/2006/573#art:1: amending text; list corrected: cut where another list begins
theorem par_jump_99b36655d2a0 : JumpDefect [(1, 1), (8, 8)]
    [(0, 1, 8)] := jumpDefect _ _ (by decide +kernel)
-- lege/2022/237#art:3: repealed or reserved item (+ 2 more, 1 read wrongly)
theorem par_jump_652cb348dc37 : JumpDefect [(7, 7), (9, 9)]
    [(0, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- hg/2007/1142#art:1: amending text
theorem par_jump_39565ea295f4 : JumpDefect [(358, 358), (764, 764), (779, 780)]
    [(0, 358, 764), (1, 764, 779)] := jumpDefect _ _ (by decide +kernel)
-- lege/2018/63#art:1: repealed or reserved item, amending text (+ 2 read wrongly)
theorem par_jump_199a28528a78 : JumpDefect [(1, 5), (7, 7), (9, 9)]
    [(4, 5, 7), (5, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- hg/2007/40#art:2: amending text
theorem par_jump_baf0ec202b1f : JumpDefect [(14, 14), (17, 17)]
    [(0, 14, 17)] := jumpDefect _ _ (by decide +kernel)
-- hg/2022/512#art:1: repealed or reserved item (+ 1 read wrongly)
theorem par_jump_981ada954c23 : JumpDefect [(1, 1), (3, 5), (7, 7), (9, 9)]
    [(0, 1, 3), (3, 5, 7), (4, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- lege/2013/300#art:1: repealed or reserved item (+ 5 read wrongly)
theorem par_jump_a0cfa4ae874e : JumpDefect [(1, 2), (11, 11)]
    [(1, 2, 11)] := jumpDefect _ _ (by decide +kernel)
-- lege/2021/51#art:1: amending text (+ 1 more, 2 read wrongly)
theorem par_jump_18855eb39c2d : JumpDefect [(1, 2), (7, 9)]
    [(1, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- hg/2011/1056#art:1: amending text
theorem par_jump_7c61d533a939 : JumpDefect [(1, 2), (173, 173)]
    [(1, 2, 173)] := jumpDefect _ _ (by decide +kernel)
-- hg/2011/1057#art:1: repealed or reserved item
theorem par_jump_5d40699163f5 : JumpDefect [(67, 67), (172, 172)]
    [(0, 67, 172)] := jumpDefect _ _ (by decide +kernel)
-- hg/2011/1193#art:3: amending text
theorem par_jump_1de6db88370a : JumpDefect [(1, 1), (58, 59)]
    [(0, 1, 58)] := jumpDefect _ _ (by decide +kernel)
-- lege/2020/101#art:1: repealed or reserved item (+ 3 more, 10 read wrongly)
theorem par_jump_e522cc358a10 : JumpDefect [(1, 1), (3, 8)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- hg/2011/45#art:1: repealed or reserved item
theorem par_jump_4421ac42192b : JumpDefect [(9, 9), (12, 14), (17, 17)]
    [(0, 9, 12), (3, 14, 17)] := jumpDefect _ _ (by decide +kernel)
-- hg/2011/742#art:1: amending text
theorem par_jump_1ec7402b5684 : JumpDefect [(1, 3), (65, 65)]
    [(2, 3, 65)] := jumpDefect _ _ (by decide +kernel)
-- lege/2015/71#art:1: amending text (+ 1 more, 1 read wrongly)
theorem par_jump_7b1804bb8004 : JumpDefect [(1, 3), (7, 11)]
    [(2, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- hg/2012/580#art:1: repealed or reserved item (+ 2 more, 5 read wrongly)
theorem par_jump_0cbdf309158d : JumpDefect [(2, 2), (6, 7)]
    [(0, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- hg/2013/204#art:1: repealed or reserved item
theorem par_jump_354460509960 : JumpDefect [(1, 5), (9, 9), (12, 12), (14, 14)]
    [(4, 5, 9), (5, 9, 12), (6, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- hg/2013/204#art:1: repealed or reserved item
theorem par_jump_2f82ef66380d : JumpDefect [(1, 2), (4, 5), (7, 8)]
    [(1, 2, 4), (3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- hg/2014/915#art:1: repealed or reserved item
theorem par_jump_5ba150c51cbb : JumpDefect [(12, 12), (14, 14), (16, 16), (18, 19), (21, 25), (28, 30)]
    [(0, 12, 14), (1, 14, 16), (2, 16, 18), (4, 19, 21), (9, 25, 28)] := jumpDefect _ _ (by decide +kernel)
-- hg/2015/367#art:1: amending text (+ 1 read wrongly)
theorem par_jump_24cacf513bdd : JumpDefect [(1, 2), (36, 36)]
    [(1, 2, 36)] := jumpDefect _ _ (by decide +kernel)
-- hg/2015/519#art:1: repealed or reserved item
theorem par_jump_41b903cc5ecf : JumpDefect [(3, 3), (6, 6), (8, 8)]
    [(0, 3, 6), (1, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- hg/2015/748#art:1: repealed or reserved item (+ 8 more, 1 read wrongly)
theorem par_jump_e14cb77d534a : JumpDefect [(4, 4), (7, 7)]
    [(0, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- norma/asf/2023/34#art:1: amending text; list corrected: cut where another list begins (+ 1 read wrongly)
theorem par_jump_25601aebbc08 : JumpDefect [(4, 4), (7, 9)]
    [(0, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- hg/2016/720#art:1: repealed or reserved item (+ 1 more)
theorem par_jump_f15d91d0ba5b : JumpDefect [(1, 3), (6, 6), (8, 8)]
    [(2, 3, 6), (3, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- hg/2017/214#art:4: repealed or reserved item (+ 1 more)
theorem par_jump_85c9502c86e9 : JumpDefect [(3, 3), (9, 10)]
    [(0, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- ordin/aparare/2021/229#art:1: amending text (+ 2 read wrongly)
theorem par_jump_3e2089587cf7 : JumpDefect [(1, 3), (7, 10)]
    [(2, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- oug/2025/68#art:1: repealed or reserved item (+ 1 read wrongly)
theorem par_jump_ecd9ad1d5997 : JumpDefect [(1, 4), (11, 11)]
    [(3, 4, 11)] := jumpDefect _ _ (by decide +kernel)
-- hg/2017/329#art:1: repealed or reserved item (+ 1 more, 2 read wrongly)
theorem par_jump_e0c9acad7a1b : JumpDefect [(2, 3), (5, 6)]
    [(1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- hg/2017/353#art:1: amending text (+ 1 more)
theorem par_jump_a2154932b51d : JumpDefect [(3, 3), (10, 10)]
    [(0, 3, 10)] := jumpDefect _ _ (by decide +kernel)
-- hg/2017/517#art:1: repealed or reserved item (+ 8 more, 5 read wrongly)
theorem par_jump_cc7f4616b9eb : JumpDefect [(1, 3), (7, 7)]
    [(2, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- hg/2017/559#art:1: amending text; list corrected: cut where another list begins (+ 1 read wrongly)
theorem par_jump_8b0f2b7d9f1f : JumpDefect [(4, 4), (9, 9)]
    [(0, 4, 9)] := jumpDefect _ _ (by decide +kernel)
-- hg/2017/804#art:1: amending text (+ 1 more, 3 read wrongly)
theorem par_jump_fc5dad7b173a : JumpDefect [(1, 2), (6, 9)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- hg/2018/150#art:1: amending text
theorem par_jump_b63530727367 : JumpDefect [(1, 3), (20, 20)]
    [(2, 3, 20)] := jumpDefect _ _ (by decide +kernel)
-- hg/2018/2#art:1: amending text
theorem par_jump_e28b2c305ba6 : JumpDefect [(27, 27), (44, 45)]
    [(0, 27, 44)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anre/2020/92#art:1: amending text (+ 1 more, 2 read wrongly)
theorem par_jump_1aa419386a81 : JumpDefect [(1, 1), (6, 6), (9, 9)]
    [(0, 1, 6), (1, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- hg/2018/740#art:1: amending text
theorem par_jump_4e56bfbee2fa : JumpDefect [(3, 4), (10, 10)]
    [(1, 4, 10)] := jumpDefect _ _ (by decide +kernel)
-- hg/2018/80#art:3: amending text (+ 1 more, 2 read wrongly)
theorem par_jump_61f49b86fd71 : JumpDefect [(1, 3), (7, 9)]
    [(2, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- hg/2018/876#art:1: amending text
theorem par_jump_faf6fd9a0dde : JumpDefect [(1, 3), (43, 43)]
    [(2, 3, 43)] := jumpDefect _ _ (by decide +kernel)
-- hg/2018/876#art:2: amending text
theorem par_jump_c80c1e0a5181 : JumpDefect [(1, 2), (43, 43)]
    [(1, 2, 43)] := jumpDefect _ _ (by decide +kernel)
-- hg/2023/849#art:1: repealed or reserved item (+ 8 more, 10 read wrongly)
theorem par_jump_0ffb20301766 : JumpDefect [(1, 1), (4, 4), (6, 6)]
    [(0, 1, 4), (1, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- hg/2019/774#art:1: repealed or reserved item
theorem par_jump_9e2214d040ae : JumpDefect [(36, 36), (43, 43), (83, 83), (90, 90), (94, 94), (99, 99)]
    [(0, 36, 43), (1, 43, 83), (2, 83, 90), (3, 90, 94), (4, 94, 99)] := jumpDefect _ _ (by decide +kernel)
-- hg/2020/1027#art:1: repealed or reserved item
theorem par_jump_258125ceccc1 : JumpDefect [(39, 39), (42, 42)]
    [(0, 39, 42)] := jumpDefect _ _ (by decide +kernel)
-- hg/2020/393#art:1: repealed or reserved item, amending text (+ 1 more, 4 read wrongly)
theorem par_jump_42e28b5f1060 : JumpDefect [(1, 1), (3, 3), (9, 9)]
    [(0, 1, 3), (1, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- hg/2020/434#art:1: repealed or reserved item
theorem par_jump_9ef43a186b94 : JumpDefect [(2, 2), (11, 11), (17, 17)]
    [(0, 2, 11), (1, 11, 17)] := jumpDefect _ _ (by decide +kernel)
-- hg/2020/435#art:20: repealed or reserved item (+ 5 more, 6 read wrongly)
theorem par_jump_85fa8e091b81 : JumpDefect [(1, 2), (6, 7)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- oug/2016/18#art:2: amending text (+ 4 read wrongly)
theorem par_jump_ff6329516223 : JumpDefect [(1, 1), (8, 10)]
    [(0, 1, 8)] := jumpDefect _ _ (by decide +kernel)
-- hg/2020/478#art:1: amending text (+ 2 more)
theorem par_jump_20194855af84 : JumpDefect [(5, 6), (8, 8)]
    [(1, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- hg/2020/729#art:1: repealed or reserved item (+ 2 more)
theorem par_jump_438fc159ce25 : JumpDefect [(3, 3), (11, 11)]
    [(0, 3, 11)] := jumpDefect _ _ (by decide +kernel)
-- hg/2020/863#art:1: amending text
theorem par_jump_f02a65bc7903 : JumpDefect [(1, 1), (3, 3), (6, 6), (8, 9), (11, 11)]
    [(0, 1, 3), (1, 3, 6), (2, 6, 8), (4, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- hg/2021/1161#art:1: amending text; list corrected: numbers printed inside a line put back
theorem par_jump_9725db668f1e : JumpDefect [(1, 4), (22, 22)]
    [(3, 4, 22)] := jumpDefect _ _ (by decide +kernel)
-- hg/2021/1313#art:2: repealed or reserved item; list corrected: cut where another list begins
theorem par_jump_cb609341ec64 : JumpDefect [(1, 1), (8, 8)]
    [(0, 1, 8)] := jumpDefect _ _ (by decide +kernel)
-- hg/2021/342#art:1: amending text
theorem par_jump_354670399929 : JumpDefect [(27, 27), (49, 49)]
    [(0, 27, 49)] := jumpDefect _ _ (by decide +kernel)
-- hg/2021/348#art:1: amending text (+ 1 more)
theorem par_jump_ec17768ae3f9 : JumpDefect [(1, 4), (16, 16)]
    [(3, 4, 16)] := jumpDefect _ _ (by decide +kernel)
-- hg/2021/535#art:2: amending text
theorem par_jump_cf63e84a7ac4 : JumpDefect [(1, 1), (50, 50)]
    [(0, 1, 50)] := jumpDefect _ _ (by decide +kernel)
-- lege/2018/167#art:1: amending text (+ 4 read wrongly)
theorem par_jump_555a595ee0ed : JumpDefect [(1, 1), (3, 3), (8, 8)]
    [(0, 1, 3), (1, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- hg/2022/1544#art:1: repealed or reserved item
theorem par_jump_7c587ac967e1 : JumpDefect [(3, 3), (5, 5), (9, 9)]
    [(0, 3, 5), (1, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- hg/2023/454#art:1: amending text (+ 1 more, 7 read wrongly)
theorem par_jump_1f8e41b351ee : JumpDefect [(1, 5), (8, 8)]
    [(4, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- lege/2016/57#art:6: amending text (+ 3 more, 7 read wrongly)
theorem par_jump_3a54476868b1 : JumpDefect [(1, 3), (10, 10)]
    [(2, 3, 10)] := jumpDefect _ _ (by decide +kernel)
-- hg/2022/206#art:1: repealed or reserved item; list corrected: cut where another list begins
theorem par_jump_ac546b876dd3 : JumpDefect [(8, 9), (11, 12)]
    [(1, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- hg/2022/206#art:1: repealed or reserved item
theorem par_jump_7cfcc9ea12e1 : JumpDefect [(1, 3), (8, 9), (11, 13), (16, 25)]
    [(2, 3, 8), (4, 9, 11), (7, 13, 16)] := jumpDefect _ _ (by decide +kernel)
-- hg/2022/221#art:1: repealed or reserved item (+ 4 more)
theorem par_jump_fd0fbf686c8f : JumpDefect [(6, 6), (8, 8)]
    [(0, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- hg/2022/238#art:1: amending text
theorem par_jump_5d3ddd45d424 : JumpDefect [(3, 3), (6, 6), (12, 12)]
    [(0, 3, 6), (1, 6, 12)] := jumpDefect _ _ (by decide +kernel)
-- hg/2022/422#art:1: amending text, repealed or reserved item (+ 1 more)
theorem par_jump_d83686236d16 : JumpDefect [(1, 1), (8, 8), (10, 10)]
    [(0, 1, 8), (1, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- hg/2022/512#art:1: repealed or reserved item
theorem par_jump_ab42486bab02 : JumpDefect [(1, 3), (6, 10), (12, 12)]
    [(2, 3, 6), (7, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- hg/2023/1312#art:1: repealed or reserved item
theorem par_jump_538b8ed31165 : JumpDefect [(1, 5), (8, 9), (11, 13)]
    [(4, 5, 8), (6, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- hg/2023/1337#art:1: repealed or reserved item, amending text (+ 2 read wrongly)
theorem par_jump_814ba9546f75 : JumpDefect [(1, 1), (3, 3), (11, 11)]
    [(0, 1, 3), (1, 3, 11)] := jumpDefect _ _ (by decide +kernel)
-- hg/2023/181#art:1: repealed or reserved item
theorem par_jump_e68203952bb7 : JumpDefect [(1, 1), (9, 11)]
    [(0, 1, 9)] := jumpDefect _ _ (by decide +kernel)
-- hg/2023/333#art:1: amending text (+ 1 read wrongly)
theorem par_jump_850611600e26 : JumpDefect [(1, 4), (15, 16)]
    [(3, 4, 15)] := jumpDefect _ _ (by decide +kernel)
-- hg/2023/489#art:1: amending text (+ 1 more)
theorem par_jump_a50f845ff5a1 : JumpDefect [(2, 2), (6, 11)]
    [(0, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- hg/2023/604#art:1: amending text (+ 1 more, 2 read wrongly)
theorem par_jump_7ff4a12c40ba : JumpDefect [(1, 1), (9, 10)]
    [(0, 1, 9)] := jumpDefect _ _ (by decide +kernel)
-- regulament/asf/2018/2#art:1: amending text, repealed or reserved item (+ 1 read wrongly)
theorem par_jump_910aef332cf2 : JumpDefect [(1, 2), (6, 6), (8, 8)]
    [(1, 2, 6), (2, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- hg/2023/866#art:1: repealed or reserved item
theorem par_jump_ee18e28e5cb2 : JumpDefect [(1, 1), (4, 4), (6, 7), (9, 9)]
    [(0, 1, 4), (1, 4, 6), (3, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- hg/2023/96#art:1: repealed or reserved item
theorem par_jump_f7026313eb7e : JumpDefect [(26, 27), (40, 40), (69, 69), (71, 74), (79, 79), (84, 84), (86, 86), (102, 105), (107, 108)]
    [(1, 27, 40), (2, 40, 69), (3, 69, 71), (7, 74, 79), (8, 79, 84), (9, 84, 86), (10, 86, 102), (14, 105, 107)] := jumpDefect _ _ (by decide +kernel)
-- hg/2024/1548#art:1: amending text
theorem par_jump_9eb7df9e2232 : JumpDefect [(1, 7), (22, 22)]
    [(6, 7, 22)] := jumpDefect _ _ (by decide +kernel)
-- hg/2024/196#art:1: repealed or reserved item, amending text (+ 1 more)
theorem par_jump_f1a34fb51908 : JumpDefect [(1, 1), (3, 3), (9, 10)]
    [(0, 1, 3), (1, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- hg/2024/247#art:1: repealed or reserved item
theorem par_jump_3a3fbaa9fcaf : JumpDefect [(1, 3), (6, 7), (18, 18)]
    [(2, 3, 6), (4, 7, 18)] := jumpDefect _ _ (by decide +kernel)
-- hg/2024/416#art:4: amending text
theorem par_jump_4a58b4190bd3 : JumpDefect [(1, 2), (698, 698)]
    [(1, 2, 698)] := jumpDefect _ _ (by decide +kernel)
-- hg/2024/44#art:1: repealed or reserved item
theorem par_jump_bef7434f8a35 : JumpDefect [(1, 1), (3, 3), (5, 8), (10, 11)]
    [(0, 1, 3), (1, 3, 5), (5, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- oug/2018/25#art:12: repealed or reserved item (+ 1 read wrongly)
theorem par_jump_70d67e5237db : JumpDefect [(5, 5), (7, 10)]
    [(0, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- hg/2024/723#art:1: repealed or reserved item (+ 3 more, 4 read wrongly)
theorem par_jump_dc5483d88f00 : JumpDefect [(1, 4), (8, 8)]
    [(3, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- hg/2024/732#art:1: amending text, repealed or reserved item (+ 3 read wrongly)
theorem par_jump_2e7c44a11c55 : JumpDefect [(1, 1), (3, 3), (10, 10)]
    [(0, 1, 3), (1, 3, 10)] := jumpDefect _ _ (by decide +kernel)
-- hg/2025/1050#art:1: repealed or reserved item
theorem par_jump_318a695c2295 : JumpDefect [(11, 11), (16, 16)]
    [(0, 11, 16)] := jumpDefect _ _ (by decide +kernel)
-- hg/2025/1053#art:2: repealed or reserved item (+ 1 more, 1 read wrongly)
theorem par_jump_9207e433d3fd : JumpDefect [(1, 1), (3, 4), (7, 7)]
    [(0, 1, 3), (2, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- hg/2025/1106#art:1: amending text
theorem par_jump_95dcd7289663 : JumpDefect [(3, 4), (12, 12)]
    [(1, 4, 12)] := jumpDefect _ _ (by decide +kernel)
-- hg/2025/312#art:1: repealed or reserved item, amending text
theorem par_jump_6f0b7d4adf55 : JumpDefect [(2, 2), (5, 9), (16, 17)]
    [(0, 2, 5), (5, 9, 16)] := jumpDefect _ _ (by decide +kernel)
-- hg/2025/323#art:1: amending text
theorem par_jump_c99984fe7c38 : JumpDefect [(6, 6), (16, 16)]
    [(0, 6, 16)] := jumpDefect _ _ (by decide +kernel)
-- hg/2025/602#art:1: amending text, repealed or reserved item
theorem par_jump_2aa07ed631f0 : JumpDefect [(4, 5), (8, 9), (13, 16), (19, 20)]
    [(1, 5, 8), (3, 9, 13), (7, 16, 19)] := jumpDefect _ _ (by decide +kernel)
-- hg/2025/775#art:2: repealed or reserved item; list corrected: cut where another list begins
theorem par_jump_945bccb33bf2 : JumpDefect [(1, 1), (4, 4)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
-- hg/2026/5#art:1: amending text, repealed or reserved item
theorem par_jump_bc12a2e8fa2c : JumpDefect [(1, 3), (8, 9), (11, 14)]
    [(2, 3, 8), (4, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- hg/2026/511#art:1: amending text, repealed or reserved item
theorem par_jump_aa69738adf69 : JumpDefect [(1, 2), (7, 7), (9, 9), (15, 15)]
    [(1, 2, 7), (2, 7, 9), (3, 9, 15)] := jumpDefect _ _ (by decide +kernel)
-- hotarare-parlament/camera/2021/80#art:1: amending text
theorem par_jump_777f4e5b664e : JumpDefect [(1, 1), (25, 25)]
    [(0, 1, 25)] := jumpDefect _ _ (by decide +kernel)
-- hotarare-parlament/parlament/2013/30#art:1: repealed or reserved item
theorem par_jump_d1026bbb8b23 : JumpDefect [(11, 11), (21, 21), (23, 23)]
    [(0, 11, 21), (1, 21, 23)] := jumpDefect _ _ (by decide +kernel)
-- hotarare-parlament/parlament/2017/84#art:1: amending text (+ 1 read wrongly)
theorem par_jump_bd75dbeca52a : JumpDefect [(1, 3), (16, 17)]
    [(2, 3, 16)] := jumpDefect _ _ (by decide +kernel)
-- hotarare-parlament/parlament/2023/32#art:1: amending text (+ 1 more, 4 read wrongly)
theorem par_jump_111522b6a76e : JumpDefect [(1, 2), (16, 16)]
    [(1, 2, 16)] := jumpDefect _ _ (by decide +kernel)
-- lege/2022/144#art:1: amending text (+ 2 more, 3 read wrongly)
theorem par_jump_cc1752014729 : JumpDefect [(3, 3), (7, 7)]
    [(0, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- oug/2014/92#art:1: repealed or reserved item (+ 3 read wrongly)
theorem par_jump_9c9073854f2c : JumpDefect [(1, 1), (4, 6), (8, 8)]
    [(0, 1, 4), (3, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- og/2006/57#art:1: amending text (+ 2 more, 5 read wrongly)
theorem par_jump_782a0ebfba28 : JumpDefect [(1, 8), (10, 10)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- lege/1998/124#art:1: amending text
theorem par_jump_17ee14c2f430 : JumpDefect [(1, 1), (5, 6), (8, 8), (10, 10), (12, 13)]
    [(0, 1, 5), (2, 6, 8), (3, 8, 10), (4, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- lege/1998/218#art:1: amending text (+ 1 more)
theorem par_jump_2ae922deec3f : JumpDefect [(3, 3), (8, 8), (10, 10)]
    [(0, 3, 8), (1, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- lege/2023/282#art:14: repealed or reserved item (+ 2 read wrongly)
theorem par_jump_350be7aad5ec : JumpDefect [(1, 2), (4, 4), (6, 9)]
    [(1, 2, 4), (2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/549#art:1: amending text (+ 1 more)
theorem par_jump_01b5fe416f89 : JumpDefect [(3, 3), (7, 8)]
    [(0, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- lege/2004/297#art:289: amending text (+ 1 more)
theorem par_jump_932236ca1f9c : JumpDefect [(1, 4), (15, 15)]
    [(3, 4, 15)] := jumpDefect _ _ (by decide +kernel)
-- ordin/agricultura/2026/185#art:1: amending text (+ 4 read wrongly)
theorem par_jump_a0cf3a8f9d6a : JumpDefect [(1, 3), (5, 11)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- lege/2005/221#art:1: repealed or reserved item (+ 1 read wrongly)
theorem par_jump_07e7018868d0 : JumpDefect [(2, 3), (5, 5), (7, 7)]
    [(1, 3, 5), (2, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- lege/2005/302#art:1: amending text (+ 3 read wrongly)
theorem par_jump_5b6da9d3b80c : JumpDefect [(1, 1), (6, 10)]
    [(0, 1, 6)] := jumpDefect _ _ (by decide +kernel)
-- lege/2005/374#art:1: repealed or reserved item
theorem par_jump_c9c12dd6ef44 : JumpDefect [(1, 3), (5, 5), (7, 8)]
    [(2, 3, 5), (3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/112#art:1: repealed or reserved item
theorem par_jump_a7d5c98cdc84 : JumpDefect [(29, 29), (51, 51)]
    [(0, 29, 51)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/113#art:1: repealed or reserved item
theorem par_jump_55326cf2035f : JumpDefect [(3, 3), (6, 6), (9, 9), (11, 14)]
    [(0, 3, 6), (1, 6, 9), (2, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/343#art:1: repealed or reserved item; list corrected: numbers printed inside a line put back (+ 1 read
--   wrongly)
theorem par_jump_e7b5b7c77bfb : JumpDefect [(1, 1), (4, 8)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/360#art:1: repealed or reserved item (+ 1 more, 2 read wrongly)
theorem par_jump_511a61903f40 : JumpDefect [(5, 5), (7, 7)]
    [(0, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/507#art:1: amending text (+ 1 more, 1 read wrongly)
theorem par_jump_a3347e14b5cc : JumpDefect [(1, 2), (9, 11)]
    [(1, 2, 9)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/514#art:1: amending text (+ 1 read wrongly)
theorem par_jump_0aeff286f091 : JumpDefect [(6, 6), (9, 9)]
    [(0, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- lege/2007/164#art:1: repealed or reserved item (+ 1 more)
theorem par_jump_95194143becc : JumpDefect [(4, 4), (9, 9)]
    [(0, 4, 9)] := jumpDefect _ _ (by decide +kernel)
-- ordin/mediu/2023/2650#art:1: amending text (+ 2 read wrongly)
theorem par_jump_c412cb3b7fd2 : JumpDefect [(1, 2), (49, 49)]
    [(1, 2, 49)] := jumpDefect _ _ (by decide +kernel)
-- lege/2017/231#art:1: repealed or reserved item (+ 1 more, 1 read wrongly)
theorem par_jump_87e28159c895 : JumpDefect [(1, 1), (3, 3), (8, 9)]
    [(0, 1, 3), (1, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- lege/2008/174#art:1: amending text (+ 1 more, 2 read wrongly)
theorem par_jump_4de6072cd072 : JumpDefect [(1, 1), (4, 10)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
-- lege/2009/210#art:1: repealed or reserved item
theorem par_jump_50f794b2c5f4 : JumpDefect [(11, 11), (13, 13), (32, 33)]
    [(0, 11, 13), (1, 13, 32)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2021/1754#art:1: amending text (+ 1 more, 6 read wrongly)
theorem par_jump_83fbf542c3b8 : JumpDefect [(1, 2), (12, 12)]
    [(1, 2, 12)] := jumpDefect _ _ (by decide +kernel)
-- lege/2011/157#art:1: amending text, repealed or reserved item
theorem par_jump_66987a5c1117 : JumpDefect [(1, 3), (5, 5), (8, 9), (11, 12)]
    [(2, 3, 5), (3, 5, 8), (5, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- lege/2011/191#art:1: amending text; list corrected: cut where another list begins
theorem par_jump_1b4c9adbfe7c : JumpDefect [(5, 5), (7, 9)]
    [(0, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- lege/2011/71#art:190: repealed or reserved item; list corrected: cut where another list begins
theorem par_jump_4f6a8b7210bb : JumpDefect [(1, 1), (4, 4)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
-- lege/2020/202#art:1: repealed or reserved item (+ 1 read wrongly)
theorem par_jump_e36578ecc227 : JumpDefect [(1, 1), (5, 5), (7, 7), (9, 9)]
    [(0, 1, 5), (1, 5, 7), (2, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- lege/2012/204#art:1: repealed or reserved item, amending text
theorem par_jump_0f03866e042b : JumpDefect [(1, 1), (3, 3), (6, 7), (9, 12), (15, 15)]
    [(0, 1, 3), (1, 3, 6), (3, 7, 9), (7, 12, 15)] := jumpDefect _ _ (by decide +kernel)
-- lege/2012/76#art:57: repealed or reserved item (+ 1 more)
theorem par_jump_4decf4b0ff49 : JumpDefect [(13, 13), (15, 15)]
    [(0, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- oug/2025/19#art:1: amending text (+ 1 read wrongly)
theorem par_jump_55d88bff08ae : JumpDefect [(3, 3), (13, 13)]
    [(0, 3, 13)] := jumpDefect _ _ (by decide +kernel)
-- lege/2013/193#art:1: amending text
theorem par_jump_eb1f2a09c992 : JumpDefect [(2, 3), (8, 10)]
    [(1, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- lege/2025/239#art:29: repealed or reserved item (+ 2 read wrongly)
theorem par_jump_135213f57da0 : JumpDefect [(1, 2), (7, 7), (10, 10)]
    [(1, 2, 7), (2, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- lege/2013/255#art:102: repealed or reserved item; list corrected: cut where another list begins
theorem par_jump_bb4c28555376 : JumpDefect [(8, 8), (10, 12)]
    [(0, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- lege/2013/300#art:2: repealed or reserved item; list corrected: cut where another list begins
theorem par_jump_dc12f675a942 : JumpDefect [(9, 9), (11, 11)]
    [(0, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- lege/2020/179#art:1: amending text (+ 1 read wrongly)
theorem par_jump_2d873bb861cc : JumpDefect [(1, 1), (4, 4), (11, 11)]
    [(0, 1, 4), (1, 4, 11)] := jumpDefect _ _ (by decide +kernel)
-- lege/2015/133#art:1: repealed or reserved item, amending text
theorem par_jump_68bbae68ca2f : JumpDefect [(1, 1), (4, 5), (8, 11)]
    [(0, 1, 4), (2, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- lege/2015/237#art:180: repealed or reserved item
theorem par_jump_e29a9a54d30b : JumpDefect [(1, 4), (10, 11)]
    [(3, 4, 10)] := jumpDefect _ _ (by decide +kernel)
-- lege/2015/331#art:1: repealed or reserved item; list corrected: numbers printed inside a line put back
theorem par_jump_8ac6fcff69ed : JumpDefect [(1, 4), (7, 11)]
    [(3, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- lege/2016/159#art:50: repealed or reserved item (+ 1 more, 1 read wrongly)
theorem par_jump_fe1124b5ee0f : JumpDefect [(2, 2), (4, 4), (6, 6)]
    [(0, 2, 4), (1, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- lege/2016/159#art:50: amending text (+ 2 more, 1 read wrongly)
theorem par_jump_12987e39f4c6 : JumpDefect [(1, 3), (9, 10)]
    [(2, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- lege/2017/167#art:1: repealed or reserved item (+ 1 more, 2 read wrongly)
theorem par_jump_4c0b1a2c3109 : JumpDefect [(1, 1), (3, 10)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- lege/2017/206#art:1: repealed or reserved item
theorem par_jump_c8193c5d74b2 : JumpDefect [(5, 6), (11, 11)]
    [(1, 6, 11)] := jumpDefect _ _ (by decide +kernel)
-- lege/2017/275#art:1: repealed or reserved item; list corrected: cut where another list begins
theorem par_jump_cee987378e5b : JumpDefect [(1, 2), (5, 5)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- lege/2018/146#art:1: amending text (+ 1 read wrongly)
theorem par_jump_ed93efcb8f5a : JumpDefect [(1, 4), (19, 19)]
    [(3, 4, 19)] := jumpDefect _ _ (by decide +kernel)
-- lege/2018/146#art:1: amending text (+ 6 more, 2 read wrongly)
theorem par_jump_5b31d3b6bde4 : JumpDefect [(3, 4), (6, 6)]
    [(1, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- lege/2018/155#art:1: repealed or reserved item, amending text
theorem par_jump_dcb569db9fe8 : JumpDefect [(1, 1), (3, 3), (5, 7), (9, 9), (11, 12)]
    [(0, 1, 3), (1, 3, 5), (4, 7, 9), (5, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- lege/2018/174#art:1: repealed or reserved item (+ 1 more, 2 read wrongly)
theorem par_jump_b64605d93296 : JumpDefect [(1, 1), (4, 9)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
-- ordin/munca/2022/1954#art:1: repealed or reserved item (+ 1 more, 3 read wrongly)
theorem par_jump_f5550bd77467 : JumpDefect [(1, 2), (8, 9)]
    [(1, 2, 8)] := jumpDefect _ _ (by decide +kernel)
-- lege/2018/207#art:1: repealed or reserved item
theorem par_jump_5a6feef91dc3 : JumpDefect [(1, 3), (6, 6), (8, 9)]
    [(2, 3, 6), (3, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- lege/2018/209#art:1: amending text (+ 1 more)
theorem par_jump_2eae4a297a4c : JumpDefect [(2, 2), (18, 18)]
    [(0, 2, 18)] := jumpDefect _ _ (by decide +kernel)
-- lege/2018/226#art:1: repealed or reserved item
theorem par_jump_efa364b37bd3 : JumpDefect [(4, 5), (7, 8)]
    [(1, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- lege/2018/230#art:1: repealed or reserved item, amending text
theorem par_jump_dd04303db3b3 : JumpDefect [(4, 4), (10, 10), (16, 16)]
    [(0, 4, 10), (1, 10, 16)] := jumpDefect _ _ (by decide +kernel)
-- lege/2018/234#art:1: amending text, repealed or reserved item
theorem par_jump_9268eb1007fd : JumpDefect [(1, 2), (6, 6), (8, 8), (10, 11)]
    [(1, 2, 6), (2, 6, 8), (3, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- lege/2018/234#art:1: amending text
theorem par_jump_e90c561194de : JumpDefect [(1, 5), (9, 11)]
    [(4, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- lege/2018/236#art:37: amending text (+ 1 more)
theorem par_jump_37a4dcf1b2b7 : JumpDefect [(1, 3), (16, 16)]
    [(2, 3, 16)] := jumpDefect _ _ (by decide +kernel)
-- lege/2018/242#art:1: repealed or reserved item
theorem par_jump_642d254896c6 : JumpDefect [(1, 1), (4, 7), (9, 10)]
    [(0, 1, 4), (4, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- lege/2018/242#art:1: repealed or reserved item
theorem par_jump_d72190da698b : JumpDefect [(1, 1), (5, 7), (9, 9)]
    [(0, 1, 5), (3, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- lege/2018/242#art:1: repealed or reserved item
theorem par_jump_a3eedc7c4e7d : JumpDefect [(1, 2), (7, 10)]
    [(1, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- lege/2018/40#art:1: amending text (+ 1 read wrongly)
theorem par_jump_d9b1738b3e08 : JumpDefect [(1, 3), (12, 13)]
    [(2, 3, 12)] := jumpDefect _ _ (by decide +kernel)
-- lege/2018/44#art:1: repealed or reserved item; list corrected: cut where another list begins
theorem par_jump_f2aa68ba6b4f : JumpDefect [(4, 5), (7, 7)]
    [(1, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- lege/2018/60#art:1: amending text
theorem par_jump_05bb208f121c : JumpDefect [(4, 4), (8, 8), (10, 11)]
    [(0, 4, 8), (1, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- lege/2019/104#art:1: amending text
theorem par_jump_e0a42a39e666 : JumpDefect [(2, 2), (14, 16)]
    [(0, 2, 14)] := jumpDefect _ _ (by decide +kernel)
-- lege/2019/105#art:1: amending text, repealed or reserved item; list corrected: cut where another list begins
theorem par_jump_8027ded90ebb : JumpDefect [(6, 7), (10, 10), (29, 30), (32, 32), (34, 34)]
    [(1, 7, 10), (2, 10, 29), (4, 30, 32), (5, 32, 34)] := jumpDefect _ _ (by decide +kernel)
-- lege/2019/148#art:2: amending text, repealed or reserved item (+ 1 read wrongly)
theorem par_jump_ed9117689f06 : JumpDefect [(1, 2), (6, 6), (8, 9)]
    [(1, 2, 6), (2, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- lege/2019/148#art:4: repealed or reserved item
theorem par_jump_be2136416b22 : JumpDefect [(1, 6), (12, 13)]
    [(5, 6, 12)] := jumpDefect _ _ (by decide +kernel)
-- lege/2019/189#art:1: amending text
theorem par_jump_1b815d664fba : JumpDefect [(9, 10), (17, 17)]
    [(1, 10, 17)] := jumpDefect _ _ (by decide +kernel)
-- lege/2019/190#art:1: amending text
theorem par_jump_74a344f431f7 : JumpDefect [(1, 3), (11, 12)]
    [(2, 3, 11)] := jumpDefect _ _ (by decide +kernel)
-- lege/2019/229#art:1: amending text (+ 1 more)
theorem par_jump_8d31eb205371 : JumpDefect [(1, 5), (18, 18)]
    [(4, 5, 18)] := jumpDefect _ _ (by decide +kernel)
-- lege/2019/260#art:1: repealed or reserved item (+ 1 more)
theorem par_jump_714a9e56bc8a : JumpDefect [(1, 1), (3, 5), (7, 8)]
    [(0, 1, 3), (3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- lege/2020/107#art:15: amending text, repealed or reserved item
theorem par_jump_c3ee96cb9312 : JumpDefect [(1, 3), (6, 6), (8, 8), (11, 11), (14, 14)]
    [(2, 3, 6), (3, 6, 8), (4, 8, 11), (5, 11, 14)] := jumpDefect _ _ (by decide +kernel)
-- lege/2020/155#art:1: amending text; list corrected: cut where another list begins
theorem par_jump_e7ad1ca2a324 : JumpDefect [(1, 2), (4, 7), (12, 12)]
    [(1, 2, 4), (5, 7, 12)] := jumpDefect _ _ (by decide +kernel)
-- lege/2020/192#art:1: amending text
theorem par_jump_bf53a95331a3 : JumpDefect [(29, 30), (32, 32)]
    [(1, 30, 32)] := jumpDefect _ _ (by decide +kernel)
-- lege/2020/232#art:1: amending text (+ 2 more, 2 read wrongly)
theorem par_jump_20ec8257aac5 : JumpDefect [(1, 1), (5, 9)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
-- lege/2020/260#art:1: amending text (+ 1 more, 2 read wrongly)
theorem par_jump_fd21c4b3b61c : JumpDefect [(1, 2), (14, 14)]
    [(1, 2, 14)] := jumpDefect _ _ (by decide +kernel)
-- lege/2020/269#art:1: repealed or reserved item
theorem par_jump_c0c3843f212e : JumpDefect [(1, 1), (3, 3), (5, 9), (13, 13)]
    [(0, 1, 3), (1, 3, 5), (6, 9, 13)] := jumpDefect _ _ (by decide +kernel)
-- lege/2020/271#art:1: amending text
theorem par_jump_99cff745bb48 : JumpDefect [(2, 2), (4, 4), (9, 9)]
    [(0, 2, 4), (1, 4, 9)] := jumpDefect _ _ (by decide +kernel)
-- lege/2020/272#art:1: amending text
theorem par_jump_17d90f81a3ca : JumpDefect [(3, 3), (5, 7)]
    [(0, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- lege/2020/282#art:1: repealed or reserved item
theorem par_jump_589f15821274 : JumpDefect [(1, 5), (9, 9), (11, 11), (14, 14)]
    [(4, 5, 9), (5, 9, 11), (6, 11, 14)] := jumpDefect _ _ (by decide +kernel)
-- lege/2020/291#art:1: repealed or reserved item, amending text
theorem par_jump_498805c893ab : JumpDefect [(2, 2), (6, 9), (12, 17)]
    [(0, 2, 6), (4, 9, 12)] := jumpDefect _ _ (by decide +kernel)
-- lege/2020/59#art:1: amending text
theorem par_jump_f7fc04ec50e7 : JumpDefect [(2, 2), (8, 9)]
    [(0, 2, 8)] := jumpDefect _ _ (by decide +kernel)
-- lege/2020/82#art:1: amending text
theorem par_jump_13f54f3bb9f4 : JumpDefect [(3, 3), (5, 8)]
    [(0, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- lege/2021/264#art:1: repealed or reserved item, amending text
theorem par_jump_b9a511ab843e : JumpDefect [(1, 1), (6, 6), (9, 9), (29, 30), (34, 34)]
    [(0, 1, 6), (1, 6, 9), (2, 9, 29), (4, 30, 34)] := jumpDefect _ _ (by decide +kernel)
-- lege/2021/296#art:1: amending text
theorem par_jump_416403f20210 : JumpDefect [(1, 10), (17, 18)]
    [(9, 10, 17)] := jumpDefect _ _ (by decide +kernel)
-- lege/2021/296#art:1: amending text
theorem par_jump_089ea99a62ab : JumpDefect [(2, 3), (7, 7), (9, 9)]
    [(1, 3, 7), (2, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- lege/2022/156#art:1: amending text
theorem par_jump_f3a578996f20 : JumpDefect [(1, 3), (24, 24)]
    [(2, 3, 24)] := jumpDefect _ _ (by decide +kernel)
-- lege/2022/156#art:2: repealed or reserved item (+ 2 more, 1 read wrongly)
theorem par_jump_d57ca07f2a38 : JumpDefect [(8, 8), (10, 10)]
    [(0, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- lege/2022/182#art:1: repealed or reserved item; list corrected: cut where another list begins
theorem par_jump_9c443f0be725 : JumpDefect [(1, 1), (3, 3)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- ordin/educatie/2021/3755#art:1: amending text (+ 2 more, 4 read wrongly)
theorem par_jump_a0987096e29d : JumpDefect [(1, 1), (6, 8)]
    [(0, 1, 6)] := jumpDefect _ _ (by decide +kernel)
-- lege/2022/198#art:2: repealed or reserved item, amending text
theorem par_jump_ab0c601f5519 : JumpDefect [(1, 3), (7, 7), (13, 14)]
    [(2, 3, 7), (3, 7, 13)] := jumpDefect _ _ (by decide +kernel)
-- lege/2022/208#art:3: amending text (+ 1 more)
theorem par_jump_de5b8864226b : JumpDefect [(2, 2), (5, 7)]
    [(0, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- lege/2022/237#art:1: repealed or reserved item
theorem par_jump_c6303d68ec69 : JumpDefect [(1, 5), (11, 13)]
    [(4, 5, 11)] := jumpDefect _ _ (by decide +kernel)
-- lege/2022/243#art:1: repealed or reserved item
theorem par_jump_b0c30ab786f9 : JumpDefect [(4, 4), (14, 14)]
    [(0, 4, 14)] := jumpDefect _ _ (by decide +kernel)
-- lege/2022/265#art:129: repealed or reserved item, amending text
theorem par_jump_8889573a0f37 : JumpDefect [(1, 3), (5, 7), (9, 10), (12, 12)]
    [(2, 3, 5), (5, 7, 9), (7, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- lege/2022/286#art:1: amending text, repealed or reserved item
theorem par_jump_f77acadca70b : JumpDefect [(1, 3), (5, 5), (9, 9), (12, 12)]
    [(2, 3, 5), (3, 5, 9), (4, 9, 12)] := jumpDefect _ _ (by decide +kernel)
-- lege/2022/328#art:1: amending text (+ 4 more)
theorem par_jump_800d00fda976 : JumpDefect [(2, 2), (10, 10)]
    [(0, 2, 10)] := jumpDefect _ _ (by decide +kernel)
-- lege/2022/331#art:1: amending text, repealed or reserved item
theorem par_jump_d77854d50c34 : JumpDefect [(5, 5), (7, 7), (9, 9), (11, 11)]
    [(0, 5, 7), (1, 7, 9), (2, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- oug/2019/23#art:1: amending text (+ 2 read wrongly)
theorem par_jump_e4796608684b : JumpDefect [(1, 2), (9, 10)]
    [(1, 2, 9)] := jumpDefect _ _ (by decide +kernel)
-- lege/2022/69#art:1: amending text; list corrected: cut where another list begins
theorem par_jump_cfdf4fb68cae : JumpDefect [(1, 1), (5, 6)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
-- lege/2023/115#art:1: repealed or reserved item
theorem par_jump_9719be2293fc : JumpDefect [(1, 1), (5, 6), (8, 10)]
    [(0, 1, 5), (2, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- lege/2023/115#art:1: repealed or reserved item
theorem par_jump_c14afb0beb7c : JumpDefect [(1, 3), (5, 5), (7, 7), (9, 10)]
    [(2, 3, 5), (3, 5, 7), (4, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- lege/2023/17#art:1: repealed or reserved item; list corrected: cut where another list begins
theorem par_jump_cc28e9d34be3 : JumpDefect [(6, 6), (11, 12)]
    [(0, 6, 11)] := jumpDefect _ _ (by decide +kernel)
-- lege/2023/174#art:1: repealed or reserved item (+ 2 more)
theorem par_jump_d6fd66904394 : JumpDefect [(3, 4), (7, 7)]
    [(1, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- lege/2023/181#art:15: amending text
theorem par_jump_9ec7d6b73fef : JumpDefect [(4, 4), (24, 24)]
    [(0, 4, 24)] := jumpDefect _ _ (by decide +kernel)
-- lege/2023/217#art:2: amending text (+ 1 read wrongly)
theorem par_jump_31487d01a64c : JumpDefect [(4, 4), (6, 8)]
    [(0, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- lege/2023/231#art:1: amending text, repealed or reserved item
theorem par_jump_caa5b4dc591f : JumpDefect [(1, 1), (8, 8), (11, 13)]
    [(0, 1, 8), (1, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- lege/2023/272#art:1: amending text (+ 1 more)
theorem par_jump_6a52e09d312d : JumpDefect [(2, 2), (5, 6)]
    [(0, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- lege/2023/282#art:8: amending text
theorem par_jump_d502347b2bd0 : JumpDefect [(2, 2), (8, 8), (11, 11)]
    [(0, 2, 8), (1, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anre/2022/110#art:1: amending text; list corrected: cut where another list begins (+ 1 read wrongly)
theorem par_jump_ded32c35eaba : JumpDefect [(5, 6), (8, 8)]
    [(1, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- lege/2023/304#art:3: amending text
theorem par_jump_8eb29cfe188f : JumpDefect [(4, 4), (7, 10), (12, 12)]
    [(0, 4, 7), (4, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- lege/2023/409#art:1: amending text
theorem par_jump_0ac09950c5f0 : JumpDefect [(1, 2), (14, 15)]
    [(1, 2, 14)] := jumpDefect _ _ (by decide +kernel)
-- lege/2023/428#art:2: repealed or reserved item, amending text (+ 1 more)
theorem par_jump_70c319c3de9e : JumpDefect [(1, 1), (4, 8), (10, 10), (12, 12), (16, 16)]
    [(0, 1, 4), (5, 8, 10), (6, 10, 12), (7, 12, 16)] := jumpDefect _ _ (by decide +kernel)
-- lege/2023/428#art:2: repealed or reserved item (+ 1 more, 1 read wrongly)
theorem par_jump_47ead46e4a46 : JumpDefect [(1, 3), (9, 14)]
    [(2, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- lege/2024/100#art:1: amending text
theorem par_jump_6ddee7881788 : JumpDefect [(1, 4), (6, 6), (11, 11)]
    [(3, 4, 6), (4, 6, 11)] := jumpDefect _ _ (by decide +kernel)
-- lege/2024/164#art:1: amending text, repealed or reserved item
theorem par_jump_8a477fa2f3f5 : JumpDefect [(2, 3), (5, 5), (7, 7), (11, 12)]
    [(1, 3, 5), (2, 5, 7), (3, 7, 11)] := jumpDefect _ _ (by decide +kernel)
-- lege/2024/165#art:1: amending text
theorem par_jump_6db440515af2 : JumpDefect [(4, 4), (8, 12)]
    [(0, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- lege/2024/313#art:1: amending text
theorem par_jump_0dc9b88ac7c0 : JumpDefect [(4, 4), (6, 10)]
    [(0, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- lege/2024/42#art:1: amending text, repealed or reserved item (+ 1 more, 1 read wrongly)
theorem par_jump_60ee1a4ff069 : JumpDefect [(2, 2), (4, 4), (7, 7)]
    [(0, 2, 4), (1, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- lege/2024/50#art:52: repealed or reserved item
theorem par_jump_0e1fac361931 : JumpDefect [(1, 2), (5, 5), (7, 8)]
    [(1, 2, 5), (2, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- lege/2024/71#art:1: amending text (+ 1 read wrongly)
theorem par_jump_0b3bd465e7ac : JumpDefect [(1, 4), (9, 12)]
    [(3, 4, 9)] := jumpDefect _ _ (by decide +kernel)
-- lege/2024/85#art:1: amending text
theorem par_jump_ba5445bb2fd8 : JumpDefect [(1, 9), (39, 39)]
    [(8, 9, 39)] := jumpDefect _ _ (by decide +kernel)
-- lege/2024/93#art:1: repealed or reserved item (+ 1 read wrongly)
theorem par_jump_0287ad06ccb0 : JumpDefect [(1, 3), (5, 5), (10, 10)]
    [(2, 3, 5), (3, 5, 10)] := jumpDefect _ _ (by decide +kernel)
-- lege/2025/14#art:7: amending text (+ 3 more)
theorem par_jump_86ab951be5ac : JumpDefect [(4, 4), (10, 10)]
    [(0, 4, 10)] := jumpDefect _ _ (by decide +kernel)
-- lege/2025/141#art:53: repealed or reserved item (+ 1 read wrongly)
theorem par_jump_2112978cb686 : JumpDefect [(1, 1), (6, 6), (11, 11)]
    [(0, 1, 6), (1, 6, 11)] := jumpDefect _ _ (by decide +kernel)
-- lege/2025/227#art:1: amending text (+ 1 more, 3 read wrongly)
theorem par_jump_2a731c7a3e8d : JumpDefect [(1, 4), (10, 10)]
    [(3, 4, 10)] := jumpDefect _ _ (by decide +kernel)
-- oug/2024/91#art:1: amending text, repealed or reserved item (+ 1 read wrongly)
theorem par_jump_4e80f771314e : JumpDefect [(1, 1), (5, 5), (9, 10)]
    [(0, 1, 5), (1, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- lege/2025/78#art:1: amending text
theorem par_jump_dde1f40a05ba : JumpDefect [(11, 11), (16, 17)]
    [(0, 11, 16)] := jumpDefect _ _ (by decide +kernel)
-- lege/2026/12#art:1: amending text, repealed or reserved item
theorem par_jump_fc75e7d13124 : JumpDefect [(1, 1), (5, 5), (8, 10), (13, 13), (15, 15)]
    [(0, 1, 5), (1, 5, 8), (4, 10, 13), (5, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- lege/2026/121#art:1: amending text
theorem par_jump_88403a2948e7 : JumpDefect [(2, 3), (5, 7)]
    [(1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- lege/2026/168#art:8: amending text
theorem par_jump_8962415081c1 : JumpDefect [(1, 1), (3, 4), (11, 11)]
    [(0, 1, 3), (2, 4, 11)] := jumpDefect _ _ (by decide +kernel)
-- lege/2026/75#art:1: amending text (+ 5 more, 2 read wrongly)
theorem par_jump_cbd578eb87ee : JumpDefect [(2, 2), (8, 8)]
    [(0, 2, 8)] := jumpDefect _ _ (by decide +kernel)
-- og/2022/29#art:1: amending text (+ 2 read wrongly)
theorem par_jump_b3f8cb849433 : JumpDefect [(1, 1), (7, 7), (9, 9)]
    [(0, 1, 7), (1, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2022/2261#art:1: amending text (+ 4 read wrongly)
theorem par_jump_e62a69307504 : JumpDefect [(1, 1), (3, 5), (7, 7)]
    [(0, 1, 3), (3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- ordin/educatie/2020/4302#art:1: amending text, repealed or reserved item
theorem par_jump_631ef1386c38 : JumpDefect [(1, 3), (5, 5), (8, 8)]
    [(2, 3, 5), (3, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- oug/2014/8#art:3: amending text (+ 1 read wrongly)
theorem par_jump_81be44b225e3 : JumpDefect [(1, 7), (11, 11)]
    [(6, 7, 11)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2025/839#art:1: amending text (+ 2 read wrongly)
theorem par_jump_8f912745fb09 : JumpDefect [(1, 5), (14, 14)]
    [(4, 5, 14)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anre/2022/100#art:1: amending text (+ 1 read wrongly)
theorem par_jump_d26f282e45d5 : JumpDefect [(1, 3), (6, 12)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2013/1133#art:1: amending text (+ 1 read wrongly)
theorem par_jump_c13812b69377 : JumpDefect [(1, 3), (77, 77)]
    [(2, 3, 77)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2024/2723#art:1: amending text (+ 1 read wrongly)
theorem par_jump_66260cbfb4fd : JumpDefect [(1, 2), (93, 93)]
    [(1, 2, 93)] := jumpDefect _ _ (by decide +kernel)
-- oug/2011/102#art:1: amending text (+ 1 read wrongly)
theorem par_jump_d3bc0d7a947e : JumpDefect [(2, 4), (6, 6)]
    [(2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- norma/asf/2017/16#art:1: amending text
theorem par_jump_09a9e782b6b4 : JumpDefect [(2, 2), (11, 11)]
    [(0, 2, 11)] := jumpDefect _ _ (by decide +kernel)
-- norma/asf/2022/6#art:1: repealed or reserved item (+ 1 read wrongly)
theorem par_jump_44b3d63f20aa : JumpDefect [(1, 1), (3, 3), (7, 8)]
    [(0, 1, 3), (1, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anre/2018/204#art:1: repealed or reserved item, amending text (+ 1 read wrongly)
theorem par_jump_87ad84d9754e : JumpDefect [(1, 1), (3, 3), (5, 5), (7, 8)]
    [(0, 1, 3), (1, 3, 5), (2, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- ordin/cnas/2018/1328#art:1: repealed or reserved item (+ 1 read wrongly)
theorem par_jump_72cedab76c80 : JumpDefect [(13, 13), (16, 16)]
    [(0, 13, 16)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2022/3838#art:1: amending text (+ 1 read wrongly)
theorem par_jump_ceec3f6deee1 : JumpDefect [(1, 2), (10, 11)]
    [(1, 2, 10)] := jumpDefect _ _ (by decide +kernel)
-- ordin/mediu/2020/2339#art:1: repealed or reserved item (+ 2 read wrongly)
theorem par_jump_35d5eb6ee4c4 : JumpDefect [(1, 1), (3, 4), (10, 10)]
    [(0, 1, 3), (2, 4, 10)] := jumpDefect _ _ (by decide +kernel)
-- oug/2022/46#art:18: amending text (+ 1 read wrongly)
theorem par_jump_7b63c73b5789 : JumpDefect [(1, 4), (9, 13)]
    [(3, 4, 9)] := jumpDefect _ _ (by decide +kernel)
-- og/2010/13#art:2: repealed or reserved item, amending text
theorem par_jump_b2ae226ebd8f : JumpDefect [(2, 4), (7, 7), (10, 10)]
    [(2, 4, 7), (3, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- og/2010/13#art:4: amending text
theorem par_jump_9d332fb9a3ae : JumpDefect [(3, 3), (8, 11)]
    [(0, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- oug/2022/119#art:1: amending text (+ 4 read wrongly)
theorem par_jump_ccdd778ecce4 : JumpDefect [(1, 1), (5, 5), (10, 10)]
    [(0, 1, 5), (1, 5, 10)] := jumpDefect _ _ (by decide +kernel)
-- og/2011/30#art:1: amending text
theorem par_jump_0dd9990d9909 : JumpDefect [(1, 1), (3, 3), (6, 6), (13, 13)]
    [(0, 1, 3), (1, 3, 6), (2, 6, 13)] := jumpDefect _ _ (by decide +kernel)
-- og/2015/17#art:1: amending text (+ 1 more)
theorem par_jump_dc181d74d9cb : JumpDefect [(1, 5), (12, 12)]
    [(4, 5, 12)] := jumpDefect _ _ (by decide +kernel)
-- og/2015/17#art:2: amending text (+ 1 more)
theorem par_jump_b8954eb56f9e : JumpDefect [(5, 5), (14, 14)]
    [(0, 5, 14)] := jumpDefect _ _ (by decide +kernel)
-- oug/2022/58#art:1: amending text (+ 3 read wrongly)
theorem par_jump_04eefd836eaa : JumpDefect [(1, 2), (5, 9)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- og/2024/44#art:1: amending text (+ 4 read wrongly)
theorem par_jump_e16ff899d64a : JumpDefect [(1, 2), (13, 14)]
    [(1, 2, 13)] := jumpDefect _ _ (by decide +kernel)
-- og/2017/22#art:1: repealed or reserved item
theorem par_jump_7370ad879607 : JumpDefect [(2, 2), (5, 5), (9, 9)]
    [(0, 2, 5), (1, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- og/2018/9#art:2: amending text
theorem par_jump_b14a0f7d3db2 : JumpDefect [(9, 9), (11, 12)]
    [(0, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- og/2019/8#art:1: amending text
theorem par_jump_978e211f08fe : JumpDefect [(1, 3), (74, 75)]
    [(2, 3, 74)] := jumpDefect _ _ (by decide +kernel)
-- og/2022/25#art:1: amending text (+ 1 read wrongly)
theorem par_jump_0d2d42067d1f : JumpDefect [(2, 5), (7, 9)]
    [(3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- og/2022/26#art:1: repealed or reserved item
theorem par_jump_4267f0e0a1c7 : JumpDefect [(1, 1), (6, 6), (14, 15)]
    [(0, 1, 6), (1, 6, 14)] := jumpDefect _ _ (by decide +kernel)
-- og/2022/30#art:1: repealed or reserved item
theorem par_jump_f5c107d50f57 : JumpDefect [(1, 3), (5, 5), (9, 9)]
    [(2, 3, 5), (3, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- og/2023/16#art:1: repealed or reserved item
theorem par_jump_3123a6b31c84 : JumpDefect [(1, 1), (3, 32)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- og/2023/16#art:1: repealed or reserved item
theorem par_jump_8e4e92838a82 : JumpDefect [(5, 5), (12, 12)]
    [(0, 5, 12)] := jumpDefect _ _ (by decide +kernel)
-- og/2023/29#art:1: repealed or reserved item
theorem par_jump_97cf6c4b56ba : JumpDefect [(2, 2), (9, 10)]
    [(0, 2, 9)] := jumpDefect _ _ (by decide +kernel)
-- og/2024/24#art:1: amending text
theorem par_jump_d4cac30042a6 : JumpDefect [(4, 4), (9, 10), (14, 14)]
    [(0, 4, 9), (2, 10, 14)] := jumpDefect _ _ (by decide +kernel)
-- og/2025/22#art:1: repealed or reserved item, amending text
theorem par_jump_34dc7b242704 : JumpDefect [(1, 2), (6, 6), (8, 8), (11, 11)]
    [(1, 2, 6), (2, 6, 8), (3, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- og/2026/7#art:1: amending text
theorem par_jump_7a88b80e7bc3 : JumpDefect [(14, 14), (20, 20)]
    [(0, 14, 20)] := jumpDefect _ _ (by decide +kernel)
-- ordin/agricultura/2002/495#art:1: amending text (+ 1 more, 1 read wrongly)
theorem par_jump_bf288c839b50 : JumpDefect [(1, 6), (21, 21)]
    [(5, 6, 21)] := jumpDefect _ _ (by decide +kernel)
-- oug/2019/64#art:2: repealed or reserved item, amending text
theorem par_jump_b37b5e929c50 : JumpDefect [(5, 5), (7, 7), (9, 9)]
    [(0, 5, 7), (1, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- ordin/cncan/2025/231#art:1: amending text (+ 4 read wrongly)
theorem par_jump_773dcb4f4b2c : JumpDefect [(1, 3), (11, 11)]
    [(2, 3, 11)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2024/3687#art:1: repealed or reserved item
theorem par_jump_d74ec2ddff26 : JumpDefect [(1, 5), (13, 13)]
    [(4, 5, 13)] := jumpDefect _ _ (by decide +kernel)
-- ordin/cnas/2023/1157#art:1: amending text
theorem par_jump_1e9155e14bb0 : JumpDefect [(1, 4), (30, 30)]
    [(3, 4, 30)] := jumpDefect _ _ (by decide +kernel)
-- ordin/agricultura/2006/155#art:1: amending text
theorem par_jump_7e8f6b5a3094 : JumpDefect [(1, 2), (87, 112)]
    [(1, 2, 87)] := jumpDefect _ _ (by decide +kernel)
-- ordin/agricultura/2006/635#art:1: amending text; list corrected: numbers printed inside a line put back
theorem par_jump_d6ffa415636f : JumpDefect [(1, 4), (206, 218)]
    [(3, 4, 206)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2026/1829#art:1: repealed or reserved item (+ 2 more, 1 read wrongly)
theorem par_jump_34d3be550c72 : JumpDefect [(1, 1), (7, 9)]
    [(0, 1, 7)] := jumpDefect _ _ (by decide +kernel)
-- ordin/agricultura/2017/263#art:1: amending text (+ 1 more)
theorem par_jump_65906234626d : JumpDefect [(1, 1), (5, 5), (9, 9)]
    [(0, 1, 5), (1, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- ordin/agricultura/2017/341#art:1: amending text (+ 1 more)
theorem par_jump_220247e08647 : JumpDefect [(5, 5), (11, 11)]
    [(0, 5, 11)] := jumpDefect _ _ (by decide +kernel)
-- ordin/agricultura/2017/61#art:1: repealed or reserved item
theorem par_jump_1bb90278ac51 : JumpDefect [(9, 12), (15, 15)]
    [(3, 12, 15)] := jumpDefect _ _ (by decide +kernel)
-- ordin/agricultura/2018/1524#art:1: repealed or reserved item, amending text
theorem par_jump_c6bc69eabc92 : JumpDefect [(1, 4), (6, 6), (12, 12)]
    [(3, 4, 6), (4, 6, 12)] := jumpDefect _ _ (by decide +kernel)
-- ordin/agricultura/2020/36#art:1: amending text
theorem par_jump_5b5bd97f9feb : JumpDefect [(7, 7), (12, 12)]
    [(0, 7, 12)] := jumpDefect _ _ (by decide +kernel)
-- ordin/aparare/2026/132#art:1: repealed or reserved item (+ 2 more, 2 read wrongly)
theorem par_jump_80779beea4fb : JumpDefect [(1, 1), (6, 6), (8, 8)]
    [(0, 1, 6), (1, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- ordin/agricultura/2025/92#art:1: amending text, repealed or reserved item
theorem par_jump_d2b5970f2f8e : JumpDefect [(1, 3), (8, 8), (11, 11), (14, 15)]
    [(2, 3, 8), (3, 8, 11), (4, 11, 14)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anaf/2013/3136#art:1: amending text
theorem par_jump_0875e7e6528f : JumpDefect [(1, 2), (65, 73)]
    [(1, 2, 65)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anaf/2019/167#art:1: amending text (+ 1 read wrongly)
theorem par_jump_c0453efbd1cd : JumpDefect [(1, 3), (5, 14)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anaf/2022/2579#art:1: repealed or reserved item; list corrected: cut where another list begins
theorem par_jump_dfa4af22cb4a : JumpDefect [(4, 6), (8, 9)]
    [(2, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- ordin/ancpi/2024/422#art:1: amending text
theorem par_jump_6907b57adea7 : JumpDefect [(8, 8), (10, 11)]
    [(0, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anmcs/2023/310#art:1: amending text
theorem par_jump_4e269be2331c : JumpDefect [(2, 2), (5, 10)]
    [(0, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anre/2018/22#art:1: repealed or reserved item; list corrected: cut where another list begins
theorem par_jump_3cfb5da037b7 : JumpDefect [(1, 2), (5, 5)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anre/2022/80#art:2: repealed or reserved item (+ 3 more)
theorem par_jump_3e33287b7017 : JumpDefect [(3, 4), (6, 7)]
    [(1, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anre/2024/78#art:1: amending text, repealed or reserved item
theorem par_jump_8802a9bcb8f1 : JumpDefect [(1, 1), (3, 7), (9, 12)]
    [(0, 1, 3), (5, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anre/2026/13#art:1: repealed or reserved item (+ 2 more)
theorem par_jump_6d8b37dfe9cd : JumpDefect [(1, 2), (4, 4), (8, 8)]
    [(1, 2, 4), (2, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- oug/2022/171#art:6: repealed or reserved item (+ 3 read wrongly)
theorem par_jump_81cdc7eaec93 : JumpDefect [(1, 5), (11, 11)]
    [(4, 5, 11)] := jumpDefect _ _ (by decide +kernel)
-- ordin/finante/2020/1819#art:2: amending text (+ 1 more)
theorem par_jump_ffc0d506eff3 : JumpDefect [(1, 2), (17, 17)]
    [(1, 2, 17)] := jumpDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2015/142#art:1: repealed or reserved item
theorem par_jump_4203858410bc : JumpDefect [(7, 8), (10, 10)]
    [(1, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2017/112#art:1: amending text
theorem par_jump_4d23a615a1df : JumpDefect [(1, 5), (8, 9), (37, 37)]
    [(4, 5, 8), (6, 9, 37)] := jumpDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2018/124#art:1: repealed or reserved item; list corrected: cut where another list begins
theorem par_jump_1463e4d2915e : JumpDefect [(1, 5), (14, 14)]
    [(4, 5, 14)] := jumpDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2018/124#art:1: repealed or reserved item; list corrected: cut where another list begins
theorem par_jump_d61a25e74d74 : JumpDefect [(1, 5), (14, 14)]
    [(4, 5, 14)] := jumpDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2018/165#art:1: amending text; list corrected: cut where another list begins
theorem par_jump_fd7d0f0e2864 : JumpDefect [(12, 12), (19, 19)]
    [(0, 12, 19)] := jumpDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2018/165#art:1: amending text; list corrected: cut where another list begins
theorem par_jump_7b3fbeb561e2 : JumpDefect [(13, 13), (39, 39)]
    [(0, 13, 39)] := jumpDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2021/112#art:1: amending text
theorem par_jump_a63739b25f9a : JumpDefect [(1, 4), (17, 18)]
    [(3, 4, 17)] := jumpDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2022/42#art:1: amending text
theorem par_jump_4f7d9d345417 : JumpDefect [(3, 4), (9, 10)]
    [(1, 4, 9)] := jumpDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2023/17#art:1: repealed or reserved item
theorem par_jump_d8a98f623755 : JumpDefect [(2, 2), (8, 8), (12, 13)]
    [(0, 2, 8), (1, 8, 12)] := jumpDefect _ _ (by decide +kernel)
-- ordin/aparare/2015/1#art:1: repealed or reserved item, amending text
theorem par_jump_8ab1e8f531ed : JumpDefect [(1, 1), (4, 4), (14, 15)]
    [(0, 1, 4), (1, 4, 14)] := jumpDefect _ _ (by decide +kernel)
-- ordin/aparare/2015/81#art:1: amending text
theorem par_jump_ef573e94db79 : JumpDefect [(1, 7), (31, 31)]
    [(6, 7, 31)] := jumpDefect _ _ (by decide +kernel)
-- ordin/aparare/2018/126#art:1: repealed or reserved item; list corrected: cut where another list begins
theorem par_jump_ae3f23b730a7 : JumpDefect [(6, 6), (8, 9)]
    [(0, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- ordin/aparare/2021/207#art:1: amending text
theorem par_jump_7e50a2b73796 : JumpDefect [(3, 3), (5, 5), (8, 8)]
    [(0, 3, 5), (1, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- ordin/aparare/2024/154#art:1: amending text; list corrected: cut where another list begins
theorem par_jump_2ae72f7cd560 : JumpDefect [(5, 5), (8, 9)]
    [(0, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- ordin/aparare/2024/157#art:1: repealed or reserved item
theorem par_jump_21ac9fc0f875 : JumpDefect [(3, 3), (5, 5), (7, 9)]
    [(0, 3, 5), (1, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- ordin/aparare/2026/190#art:1: repealed or reserved item; list corrected: cut where another list begins
theorem par_jump_05230a653f8d : JumpDefect [(1, 1), (4, 4), (7, 7), (10, 11), (16, 16)]
    [(0, 1, 4), (1, 4, 7), (2, 7, 10), (4, 11, 16)] := jumpDefect _ _ (by decide +kernel)
-- ordin/aspaas/2019/406#art:1: amending text
theorem par_jump_c88a26fe7453 : JumpDefect [(1, 4), (34, 40)]
    [(3, 4, 34)] := jumpDefect _ _ (by decide +kernel)
-- ordin/aspaas/2021/650#art:1: amending text
theorem par_jump_fb608e1f5c90 : JumpDefect [(3, 3), (6, 6), (8, 8), (10, 10)]
    [(0, 3, 6), (1, 6, 8), (2, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- ordin/finante/2022/1487#art:1: repealed or reserved item
theorem par_jump_0d97711f9563 : JumpDefect [(4, 5), (7, 7)]
    [(1, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- ordin/bnr/2017/11#art:1: amending text
theorem par_jump_930b4b89bbb4 : JumpDefect [(1, 9), (14, 14)]
    [(8, 9, 14)] := jumpDefect _ _ (by decide +kernel)
-- ordin/bnr/2018/7#art:4: amending text
theorem par_jump_3ef459a64129 : JumpDefect [(6, 6), (10, 11)]
    [(0, 6, 10)] := jumpDefect _ _ (by decide +kernel)
-- ordin/bnr/2019/9#art:5: amending text (+ 1 more)
theorem par_jump_5dab667f5d9e : JumpDefect [(7, 7), (15, 15)]
    [(0, 7, 15)] := jumpDefect _ _ (by decide +kernel)
-- ordin/bnr/2025/6#art:2: amending text
theorem par_jump_fbb987923884 : JumpDefect [(11, 11), (16, 16), (34, 34), (42, 42), (48, 48)]
    [(0, 11, 16), (1, 16, 34), (2, 34, 42), (3, 42, 48)] := jumpDefect _ _ (by decide +kernel)
-- ordin/cnas/2015/829#art:1: repealed or reserved item
theorem par_jump_c4a04aa63400 : JumpDefect [(2, 2), (6, 8), (15, 15)]
    [(0, 2, 6), (3, 8, 15)] := jumpDefect _ _ (by decide +kernel)
-- ordin/cnas/2019/774#art:1: repealed or reserved item
theorem par_jump_4ea00495a5ba : JumpDefect [(1, 5), (7, 7), (11, 15)]
    [(4, 5, 7), (5, 7, 11)] := jumpDefect _ _ (by decide +kernel)
-- ordin/cnas/2022/330#art:1: amending text
theorem par_jump_abdec3427d88 : JumpDefect [(11, 12), (18, 18)]
    [(1, 12, 18)] := jumpDefect _ _ (by decide +kernel)
-- ordin/cnas/2025/763#art:1: amending text (+ 1 more)
theorem par_jump_0a169ab7c630 : JumpDefect [(3, 3), (6, 7)]
    [(0, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- ordin/comunicatii/2023/20372#art:1: amending text, repealed or reserved item
theorem par_jump_78c86a16ba87 : JumpDefect [(1, 1), (6, 7), (11, 11)]
    [(0, 1, 6), (2, 7, 11)] := jumpDefect _ _ (by decide +kernel)
-- ordin/dezvoltare/2007/690#art:1: amending text
theorem par_jump_186356d2555a : JumpDefect [(15, 15), (17, 17), (20, 20)]
    [(0, 15, 17), (1, 17, 20)] := jumpDefect _ _ (by decide +kernel)
-- ordin/dezvoltare/2010/1140#art:1: repealed or reserved item
theorem par_jump_4c1085270f42 : JumpDefect [(4, 4), (6, 6), (8, 8)]
    [(0, 4, 6), (1, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- ordin/dezvoltare/2019/2956#art:1: amending text
theorem par_jump_035ed042e50e : JumpDefect [(6, 6), (11, 11)]
    [(0, 6, 11)] := jumpDefect _ _ (by decide +kernel)
-- ordin/dezvoltare/2020/4214#art:1: repealed or reserved item, amending text
theorem par_jump_4e4803a24d38 : JumpDefect [(1, 1), (5, 5), (8, 8), (16, 16)]
    [(0, 1, 5), (1, 5, 8), (2, 8, 16)] := jumpDefect _ _ (by decide +kernel)
-- oug/2016/18#art:2: amending text
theorem par_jump_df41c06b55e1 : JumpDefect [(1, 1), (3, 3), (5, 10)]
    [(0, 1, 3), (1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- ordin/dezvoltare/2023/879#art:1: repealed or reserved item
theorem par_jump_98fd373e0309 : JumpDefect [(10, 11), (13, 13)]
    [(1, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- ordin/economie/2023/1505#art:1: amending text
theorem par_jump_800089c22b66 : JumpDefect [(10, 10), (19, 19)]
    [(0, 10, 19)] := jumpDefect _ _ (by decide +kernel)
-- ordin/economie/2026/35#art:1: amending text; list corrected: cut where another list begins
theorem par_jump_f0b6da5f3fcf : JumpDefect [(1, 3), (10, 10)]
    [(2, 3, 10)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2025/1677#art:1: repealed or reserved item; list corrected: cut where another list begins (+ 1 read
--   wrongly)
theorem par_jump_aac8cef3ceac : JumpDefect [(1, 1), (3, 3)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- ordin/educatie/2020/4302#art:1: amending text, repealed or reserved item
theorem par_jump_497905d85a48 : JumpDefect [(1, 1), (3, 3), (7, 9), (13, 13)]
    [(0, 1, 3), (1, 3, 7), (4, 9, 13)] := jumpDefect _ _ (by decide +kernel)
-- ordin/educatie/2020/4302#art:1: repealed or reserved item
theorem par_jump_8f967cf74162 : JumpDefect [(1, 2), (9, 9), (11, 11)]
    [(1, 2, 9), (2, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- ordin/educatie/2025/6055#art:1: amending text
theorem par_jump_0438a88e0222 : JumpDefect [(4, 4), (13, 13)]
    [(0, 4, 13)] := jumpDefect _ _ (by decide +kernel)
-- ordin/educatie/2025/6815#art:1: repealed or reserved item
theorem par_jump_06930a269117 : JumpDefect [(40, 43), (49, 49), (58, 58)]
    [(3, 43, 49), (4, 49, 58)] := jumpDefect _ _ (by decide +kernel)
-- ordin/educatie/2026/3218#art:1: amending text
theorem par_jump_2faeac643168 : JumpDefect [(10, 10), (13, 13)]
    [(0, 10, 13)] := jumpDefect _ _ (by decide +kernel)
-- ordin/educatie/2026/5641#art:1: amending text
theorem par_jump_2aa7675c8dd0 : JumpDefect [(5, 5), (10, 11)]
    [(0, 5, 10)] := jumpDefect _ _ (by decide +kernel)
-- ordin/europene/2004/149#art:1: amending text
theorem par_jump_51ad124b5aad : JumpDefect [(3, 3), (10, 12)]
    [(0, 3, 10)] := jumpDefect _ _ (by decide +kernel)
-- ordin/finante/2006/950#art:1: amending text
theorem par_jump_cc840afc5dee : JumpDefect [(1, 2), (66, 73)]
    [(1, 2, 66)] := jumpDefect _ _ (by decide +kernel)
-- ordin/finante/2007/1122#art:1: amending text; list corrected: numbers printed inside a line put back
theorem par_jump_e8499fed2dc4 : JumpDefect [(1, 3), (80, 81)]
    [(2, 3, 80)] := jumpDefect _ _ (by decide +kernel)
-- ordin/finante/2007/2374#art:3: repealed or reserved item
theorem par_jump_12f6ffbb78f0 : JumpDefect [(26, 28), (32, 32)]
    [(2, 28, 32)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2021/1421#art:1: amending text; list corrected: cut where another list begins
theorem par_jump_ad2c430f6074 : JumpDefect [(1, 1), (9, 9)]
    [(0, 1, 9)] := jumpDefect _ _ (by decide +kernel)
-- oug/2024/32#art:1: amending text
theorem par_jump_0b2cdc66f9f1 : JumpDefect [(11, 11), (14, 14)]
    [(0, 11, 14)] := jumpDefect _ _ (by decide +kernel)
-- ordin/finante/2017/2644#art:1: amending text
theorem par_jump_7a5d3ac067b6 : JumpDefect [(1, 1), (4, 4), (15, 16)]
    [(0, 1, 4), (1, 4, 15)] := jumpDefect _ _ (by decide +kernel)
-- ordin/finante/2017/670#art:1: amending text
theorem par_jump_9fcc26e2114d : JumpDefect [(3, 3), (6, 6), (8, 9)]
    [(0, 3, 6), (1, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- ordin/finante/2018/3067#art:1: amending text
theorem par_jump_42f42b946291 : JumpDefect [(1, 4), (602, 602)]
    [(3, 4, 602)] := jumpDefect _ _ (by decide +kernel)
-- ordin/finante/2018/470#art:13: amending text
theorem par_jump_ba140a90d51e : JumpDefect [(1, 2), (355, 355)]
    [(1, 2, 355)] := jumpDefect _ _ (by decide +kernel)
-- ordin/finante/2021/1459#art:1: amending text, repealed or reserved item
theorem par_jump_814fcc388a80 : JumpDefect [(3, 4), (12, 12), (14, 18)]
    [(1, 4, 12), (2, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- ordin/finante/2022/1146#art:1: repealed or reserved item
theorem par_jump_3d47e7fe4c2d : JumpDefect [(1, 9), (12, 15)]
    [(8, 9, 12)] := jumpDefect _ _ (by decide +kernel)
-- ordin/finante/2022/1788#art:1: repealed or reserved item
theorem par_jump_4cf4a0981970 : JumpDefect [(2, 5), (7, 7), (9, 9)]
    [(3, 5, 7), (4, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- ordin/finante/2024/52#art:1: amending text; list corrected: cut where another list begins
theorem par_jump_5c5f91a4d163 : JumpDefect [(4, 4), (351, 351)]
    [(0, 4, 351)] := jumpDefect _ _ (by decide +kernel)
-- ordin/finante/2024/77#art:3: amending text
theorem par_jump_ee0c12cff22e : JumpDefect [(3, 3), (22, 23)]
    [(0, 3, 22)] := jumpDefect _ _ (by decide +kernel)
-- ordin/finante/2025/474#art:1: repealed or reserved item, amending text
theorem par_jump_8642dc36e527 : JumpDefect [(1, 1), (4, 4), (13, 13), (15, 15)]
    [(0, 1, 4), (1, 4, 13), (2, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- ordin/finante/2026/408#art:1: amending text; list corrected: cut where another list begins
theorem par_jump_bcf36f2203d2 : JumpDefect [(4, 5), (24, 24)]
    [(1, 5, 24)] := jumpDefect _ _ (by decide +kernel)
-- oug/2018/64#art:1: repealed or reserved item (+ 2 read wrongly)
theorem par_jump_68e7e3844d90 : JumpDefect [(3, 3), (5, 5), (7, 7)]
    [(0, 3, 5), (1, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- ordin/interne/2011/280#art:1: repealed or reserved item
theorem par_jump_2951add7000b : JumpDefect [(1, 3), (14, 14), (21, 21)]
    [(2, 3, 14), (3, 14, 21)] := jumpDefect _ _ (by decide +kernel)
-- ordin/interne/2018/2#art:1: repealed or reserved item
theorem par_jump_efbc224c5cf3 : JumpDefect [(8, 8), (25, 25), (31, 31)]
    [(0, 8, 25), (1, 25, 31)] := jumpDefect _ _ (by decide +kernel)
-- ordin/mediu/2018/241#art:1: repealed or reserved item, amending text
theorem par_jump_877142c1101d : JumpDefect [(1, 1), (5, 8), (10, 13), (20, 20)]
    [(0, 1, 5), (4, 8, 10), (8, 13, 20)] := jumpDefect _ _ (by decide +kernel)
-- ordin/mediu/2018/278#art:1: repealed or reserved item, amending text
theorem par_jump_2953168bc08c : JumpDefect [(1, 1), (5, 8), (10, 11), (13, 13), (20, 20)]
    [(0, 1, 5), (4, 8, 10), (6, 11, 13), (7, 13, 20)] := jumpDefect _ _ (by decide +kernel)
-- ordin/mediu/2018/474#art:1: repealed or reserved item
theorem par_jump_1da9a6faa4f9 : JumpDefect [(1, 1), (4, 4), (7, 8)]
    [(0, 1, 4), (1, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- ordin/mediu/2020/1393#art:1: amending text, repealed or reserved item
theorem par_jump_2217fec65fee : JumpDefect [(1, 4), (8, 8), (10, 10)]
    [(3, 4, 8), (4, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- ordin/mediu/2020/2339#art:1: amending text; list corrected: cut where another list begins
theorem par_jump_882abc6bcb21 : JumpDefect [(5, 6), (8, 9), (11, 13), (16, 16)]
    [(1, 6, 8), (3, 9, 11), (6, 13, 16)] := jumpDefect _ _ (by decide +kernel)
-- ordin/mediu/2021/110#art:1: repealed or reserved item
theorem par_jump_12ad0b44a54f : JumpDefect [(4, 7), (14, 14)]
    [(3, 7, 14)] := jumpDefect _ _ (by decide +kernel)
-- ordin/mediu/2021/121#art:1: amending text
theorem par_jump_82b5dc25f31b : JumpDefect [(1, 3), (13, 13)]
    [(2, 3, 13)] := jumpDefect _ _ (by decide +kernel)
-- ordin/mediu/2021/1746#art:1: amending text
theorem par_jump_9aab7f4c5ab3 : JumpDefect [(2, 2), (7, 8)]
    [(0, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- ordin/mediu/2021/2346#art:1: amending text
theorem par_jump_f53d2ee024bd : JumpDefect [(1, 8), (20, 20)]
    [(7, 8, 20)] := jumpDefect _ _ (by decide +kernel)
-- ordin/mediu/2021/676#art:1: repealed or reserved item
theorem par_jump_299fda14e303 : JumpDefect [(1, 1), (3, 3), (6, 6), (10, 10)]
    [(0, 1, 3), (1, 3, 6), (2, 6, 10)] := jumpDefect _ _ (by decide +kernel)
-- ordin/mediu/2022/3310#art:1: amending text
theorem par_jump_5e39262da237 : JumpDefect [(1, 2), (48, 48)]
    [(1, 2, 48)] := jumpDefect _ _ (by decide +kernel)
-- ordin/mediu/2022/439#art:1: repealed or reserved item, amending text
theorem par_jump_c0b915aed1e5 : JumpDefect [(1, 1), (3, 7), (11, 12)]
    [(0, 1, 3), (5, 7, 11)] := jumpDefect _ _ (by decide +kernel)
-- ordin/mediu/2026/163#art:1: repealed or reserved item
theorem par_jump_9ed65232eff3 : JumpDefect [(1, 1), (8, 10), (12, 12), (19, 19), (21, 23)]
    [(0, 1, 8), (3, 10, 12), (4, 12, 19), (5, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- ordin/munca/2025/2143#art:1: repealed or reserved item
theorem par_jump_102367fa4535 : JumpDefect [(21, 22), (24, 24)]
    [(1, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- oug/2007/102#art:1: amending text
theorem par_jump_5b06096a4c5b : JumpDefect [(3, 4), (7, 8)]
    [(1, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2012/868#art:1: amending text
theorem par_jump_28708451ff0c : JumpDefect [(1, 4), (35, 48)]
    [(3, 4, 35)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2013/564#art:1: repealed or reserved item
theorem par_jump_f4d47245d48f : JumpDefect [(4, 5), (10, 10), (18, 18), (20, 20), (22, 22), (31, 33), (38, 38), (41, 41)]
    [(1, 5, 10), (2, 10, 18), (3, 18, 20), (4, 20, 22), (5, 22, 31), (8, 33, 38), (9, 38, 41)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2015/580#art:1: repealed or reserved item
theorem par_jump_17fc15f2e619 : JumpDefect [(5, 5), (9, 9), (14, 14), (17, 17), (20, 20), (22, 22), (25, 25), (33, 33), (37, 37), (43, 43), (45, 45), (51, 51)]
    [(0, 5, 9), (1, 9, 14), (2, 14, 17), (3, 17, 20), (4, 20, 22), (5, 22, 25), (6, 25, 33), (7, 33, 37), (8, 37, 43), (9, 43, 45), (10, 45, 51)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2015/870#art:1: repealed or reserved item
theorem par_jump_99e7aed4dda5 : JumpDefect [(1, 2), (7, 7), (12, 12), (19, 19), (22, 22), (27, 27), (34, 34), (42, 42), (52, 52)]
    [(1, 2, 7), (2, 7, 12), (3, 12, 19), (4, 19, 22), (5, 22, 27), (6, 27, 34), (7, 34, 42), (8, 42, 52)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2018/810#art:1: amending text
theorem par_jump_d57f96c7a1ef : JumpDefect [(1, 8), (106, 107)]
    [(7, 8, 106)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2019/803#art:1: repealed or reserved item
theorem par_jump_2e69887c3694 : JumpDefect [(20, 20), (45, 45), (52, 52)]
    [(0, 20, 45), (1, 45, 52)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2020/1258#art:1: repealed or reserved item
theorem par_jump_21b1eb6dcdb9 : JumpDefect [(1, 1), (3, 3), (15, 15)]
    [(0, 1, 3), (1, 3, 15)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2020/1353#art:1: repealed or reserved item
theorem par_jump_6d86347e338c : JumpDefect [(1, 5), (22, 23)]
    [(4, 5, 22)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2020/2089#art:1: repealed or reserved item, amending text (+ 1 read wrongly)
theorem par_jump_052b831c6a5d : JumpDefect [(1, 1), (3, 4), (6, 6), (8, 8)]
    [(0, 1, 3), (2, 4, 6), (3, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2020/2168#art:1: repealed or reserved item
theorem par_jump_49f057cff89b : JumpDefect [(5, 5), (12, 13)]
    [(0, 5, 12)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2020/633#art:1: repealed or reserved item, amending text
theorem par_jump_a404673190f6 : JumpDefect [(1, 1), (7, 8), (11, 11), (16, 19)]
    [(0, 1, 7), (2, 8, 11), (3, 11, 16)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2021/2053#art:1: repealed or reserved item
theorem par_jump_36ef7f74ca97 : JumpDefect [(6, 6), (32, 32)]
    [(0, 6, 32)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2021/2140#art:1: repealed or reserved item
theorem par_jump_34729a026ef3 : JumpDefect [(18, 18), (32, 32), (36, 36), (39, 39)]
    [(0, 18, 32), (1, 32, 36), (2, 36, 39)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2021/2183#art:1: repealed or reserved item
theorem par_jump_bd895212a005 : JumpDefect [(7, 7), (25, 25)]
    [(0, 7, 25)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2021/2214#art:1: repealed or reserved item
theorem par_jump_73b4c0c60fe0 : JumpDefect [(1, 1), (3, 3), (12, 12), (38, 38)]
    [(0, 1, 3), (1, 3, 12), (2, 12, 38)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2021/2600#art:1: repealed or reserved item
theorem par_jump_1cfa35ef7af5 : JumpDefect [(4, 4), (15, 15), (19, 19)]
    [(0, 4, 15), (1, 15, 19)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2022/189#art:1: amending text, repealed or reserved item
theorem par_jump_10e4626bf3c1 : JumpDefect [(1, 3), (5, 5), (13, 13)]
    [(2, 3, 5), (3, 5, 13)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2022/266#art:1: repealed or reserved item
theorem par_jump_a12a09f4e0b4 : JumpDefect [(11, 11), (13, 13), (23, 23), (32, 32)]
    [(0, 11, 13), (1, 13, 23), (2, 23, 32)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2022/3388#art:1: amending text
theorem par_jump_510bcc9b24a7 : JumpDefect [(4, 4), (27, 27), (32, 32)]
    [(0, 4, 27), (1, 27, 32)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2024/3967#art:1: amending text
theorem par_jump_625575bf7dd9 : JumpDefect [(4, 5), (9, 9)]
    [(1, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2024/5725#art:1: repealed or reserved item
theorem par_jump_ea8ce70a606b : JumpDefect [(3, 3), (5, 6), (9, 9)]
    [(0, 3, 5), (2, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2025/2283#art:1: amending text
theorem par_jump_9087c5f60afc : JumpDefect [(1, 5), (15, 16)]
    [(4, 5, 15)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2025/2339#art:1: amending text, repealed or reserved item
theorem par_jump_5aec91e93375 : JumpDefect [(1, 1), (8, 9), (11, 14)]
    [(0, 1, 8), (2, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2026/394#art:1: repealed or reserved item
theorem par_jump_d7800242982b : JumpDefect [(77, 77), (98, 98)]
    [(0, 77, 98)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sport/2024/124#art:1: amending text
theorem par_jump_e8e51e89906b : JumpDefect [(1, 6), (32, 32)]
    [(5, 6, 32)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2010/385#art:1: amending text; list corrected: cut where another list begins
theorem par_jump_65f211297fde : JumpDefect [(4, 4), (8, 8)]
    [(0, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2010/386#art:1: amending text
theorem par_jump_1434fef18c5d : JumpDefect [(11, 11), (18, 18)]
    [(0, 11, 18)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2018/1453#art:1: amending text
theorem par_jump_24cb065575bb : JumpDefect [(30, 30), (37, 37)]
    [(0, 30, 37)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2018/270#art:1: amending text
theorem par_jump_3e043c757e6f : JumpDefect [(6, 7), (18, 18)]
    [(1, 7, 18)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2021/1280#art:1: repealed or reserved item
theorem par_jump_2a92258fdb6f : JumpDefect [(1, 5), (7, 9), (11, 11)]
    [(4, 5, 7), (7, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2022/1207#art:1: repealed or reserved item; list corrected: cut where another list begins
theorem par_jump_9d3a2f573541 : JumpDefect [(1, 2), (4, 4), (9, 9)]
    [(1, 2, 4), (2, 4, 9)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2022/554#art:1: amending text
theorem par_jump_2162557eb950 : JumpDefect [(1, 6), (17, 18)]
    [(5, 6, 17)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2023/1636#art:1: repealed or reserved item
theorem par_jump_ba3608b3fadc : JumpDefect [(1, 1), (7, 7), (10, 10)]
    [(0, 1, 7), (1, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2024/874#art:1: amending text (+ 1 read wrongly)
theorem par_jump_a3458933d7a1 : JumpDefect [(2, 2), (17, 17)]
    [(0, 2, 17)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2024/959#art:1: repealed or reserved item; list corrected: numbers printed inside a line put
--   back
theorem par_jump_0ce8c64c4efe : JumpDefect [(4, 7), (10, 10), (12, 12)]
    [(3, 7, 10), (4, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2025/457#art:4: amending text
theorem par_jump_ed86e612f1d2 : JumpDefect [(2, 2), (8, 9), (14, 14)]
    [(0, 2, 8), (2, 9, 14)] := jumpDefect _ _ (by decide +kernel)
-- oug/2007/157#art:1: repealed or reserved item, amending text
theorem par_jump_2155db0db4bf : JumpDefect [(3, 3), (5, 5), (7, 7), (9, 9), (11, 11)]
    [(0, 3, 5), (1, 5, 7), (2, 7, 9), (3, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- oug/2007/49#art:1: repealed or reserved item
theorem par_jump_3de4fe7b4514 : JumpDefect [(1, 2), (8, 8), (10, 10)]
    [(1, 2, 8), (2, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- oug/2008/173#art:1: repealed or reserved item
theorem par_jump_fd49741b5679 : JumpDefect [(1, 1), (5, 5), (8, 8), (12, 12), (26, 27), (29, 30)]
    [(0, 1, 5), (1, 5, 8), (2, 8, 12), (3, 12, 26), (5, 27, 29)] := jumpDefect _ _ (by decide +kernel)
-- oug/2008/97#art:1: amending text; list corrected: cut where another list begins
theorem par_jump_2ca5279a314f : JumpDefect [(1, 3), (5, 10)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- oug/2010/117#art:2: repealed or reserved item
theorem par_jump_987f055d25fb : JumpDefect [(13, 13), (27, 27)]
    [(0, 13, 27)] := jumpDefect _ _ (by decide +kernel)
-- oug/2010/23#art:19: amending text
theorem par_jump_38bff8297f79 : JumpDefect [(4, 4), (6, 14)]
    [(0, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- oug/2010/3#art:1: repealed or reserved item, amending text
theorem par_jump_3e9fa3ede6d7 : JumpDefect [(1, 1), (5, 6), (31, 31), (62, 64)]
    [(0, 1, 5), (2, 6, 31), (3, 31, 62)] := jumpDefect _ _ (by decide +kernel)
-- oug/2012/35#art:1: repealed or reserved item; list corrected: cut where another list begins
theorem par_jump_416195823ab6 : JumpDefect [(1, 1), (3, 3), (7, 7)]
    [(0, 1, 3), (1, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- oug/2013/12#art:1: amending text, repealed or reserved item
theorem par_jump_ba3161ca4c85 : JumpDefect [(1, 2), (11, 11), (14, 14)]
    [(1, 2, 11), (2, 11, 14)] := jumpDefect _ _ (by decide +kernel)
-- oug/2013/14#art:1: amending text
theorem par_jump_678fde474f2e : JumpDefect [(1, 3), (59, 59)]
    [(2, 3, 59)] := jumpDefect _ _ (by decide +kernel)
-- oug/2014/59#art:51: repealed or reserved item
theorem par_jump_f44fe6277de1 : JumpDefect [(3, 4), (11, 11), (18, 18)]
    [(1, 4, 11), (2, 11, 18)] := jumpDefect _ _ (by decide +kernel)
-- oug/2014/8#art:13: amending text
theorem par_jump_137cb0b17255 : JumpDefect [(3, 3), (16, 17)]
    [(0, 3, 16)] := jumpDefect _ _ (by decide +kernel)
-- oug/2014/8#art:18: repealed or reserved item
theorem par_jump_4ba0eaa03298 : JumpDefect [(1, 3), (6, 6), (12, 12)]
    [(2, 3, 6), (3, 6, 12)] := jumpDefect _ _ (by decide +kernel)
-- oug/2014/92#art:1: repealed or reserved item
theorem par_jump_648dfe5b7fd7 : JumpDefect [(1, 2), (5, 5), (7, 10)]
    [(1, 2, 5), (2, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- oug/2014/92#art:1: repealed or reserved item; list corrected: cut where another list begins
theorem par_jump_6c2ffbdfee47 : JumpDefect [(1, 2), (4, 4)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- oug/2015/31#art:1: amending text; list corrected: cut where another list begins
theorem par_jump_e742343b6d7d : JumpDefect [(8, 8), (10, 12)]
    [(0, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- oug/2015/51#art:8: amending text
theorem par_jump_7f835af414e9 : JumpDefect [(1, 6), (22, 23)]
    [(5, 6, 22)] := jumpDefect _ _ (by decide +kernel)
-- oug/2017/103#art:1: repealed or reserved item
theorem par_jump_57c2f42c767e : JumpDefect [(1, 3), (6, 6), (9, 9)]
    [(2, 3, 6), (3, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- oug/2017/103#art:2: amending text
theorem par_jump_aa5a84daee13 : JumpDefect [(1, 3), (11, 11), (16, 20)]
    [(2, 3, 11), (3, 11, 16)] := jumpDefect _ _ (by decide +kernel)
-- oug/2017/49#art:1: repealed or reserved item, amending text (+ 1 more)
theorem par_jump_802f230bba6c : JumpDefect [(1, 1), (3, 5), (8, 8)]
    [(0, 1, 3), (3, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- oug/2017/50#art:1: amending text
theorem par_jump_09b4338adeb9 : JumpDefect [(7, 8), (11, 12)]
    [(1, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- oug/2017/51#art:3: amending text
theorem par_jump_d5b41d9e7186 : JumpDefect [(2, 2), (10, 11)]
    [(0, 2, 10)] := jumpDefect _ _ (by decide +kernel)
-- oug/2017/60#art:2: repealed or reserved item (+ 1 more)
theorem par_jump_0473faff4c7a : JumpDefect [(4, 5), (13, 13)]
    [(1, 5, 13)] := jumpDefect _ _ (by decide +kernel)
-- oug/2017/78#art:1: repealed or reserved item
theorem par_jump_e40bfb760e7e : JumpDefect [(39, 40), (55, 55)]
    [(1, 40, 55)] := jumpDefect _ _ (by decide +kernel)
-- oug/2017/79#art:1: repealed or reserved item, amending text
theorem par_jump_e44dd0c1d05b : JumpDefect [(1, 1), (3, 8), (10, 10), (12, 12), (15, 15), (18, 18)]
    [(0, 1, 3), (6, 8, 10), (7, 10, 12), (8, 12, 15), (9, 15, 18)] := jumpDefect _ _ (by decide +kernel)
-- oug/2018/18#art:1: repealed or reserved item
theorem par_jump_551285bf63cf : JumpDefect [(1, 2), (5, 6), (9, 11)]
    [(1, 2, 5), (3, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- oug/2018/31#art:1: amending text; list corrected: cut where another list begins
theorem par_jump_fd3a8be7a891 : JumpDefect [(1, 2), (7, 7)]
    [(1, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- oug/2018/31#art:1: repealed or reserved item, amending text
theorem par_jump_cbf6c071f1f3 : JumpDefect [(1, 1), (5, 5), (8, 9)]
    [(0, 1, 5), (1, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- oug/2019/21#art:1: repealed or reserved item
theorem par_jump_ca54ca6b8265 : JumpDefect [(1, 5), (9, 9), (11, 11)]
    [(4, 5, 9), (5, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- oug/2019/37#art:1: repealed or reserved item
theorem par_jump_3a934727541e : JumpDefect [(1, 3), (6, 8), (11, 12)]
    [(2, 3, 6), (5, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- oug/2020/117#art:1: repealed or reserved item, amending text
theorem par_jump_0e1b0d780c10 : JumpDefect [(2, 2), (6, 9), (12, 16)]
    [(0, 2, 6), (4, 9, 12)] := jumpDefect _ _ (by decide +kernel)
-- oug/2020/138#art:1: repealed or reserved item; list corrected: cut where another list begins
theorem par_jump_4165b1436aa6 : JumpDefect [(3, 5), (10, 10), (13, 13)]
    [(2, 5, 10), (3, 10, 13)] := jumpDefect _ _ (by decide +kernel)
-- oug/2020/145#art:1: repealed or reserved item, amending text
theorem par_jump_3b75061649db : JumpDefect [(1, 1), (3, 3), (6, 9)]
    [(0, 1, 3), (1, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- oug/2020/170#art:21: amending text
theorem par_jump_1d103f6068a2 : JumpDefect [(2, 2), (6, 6), (14, 14)]
    [(0, 2, 6), (1, 6, 14)] := jumpDefect _ _ (by decide +kernel)
-- oug/2020/210#art:1: amending text, repealed or reserved item
theorem par_jump_72da76486cbc : JumpDefect [(1, 5), (7, 7), (9, 9), (11, 11)]
    [(4, 5, 7), (5, 7, 9), (6, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- oug/2020/32#art:1: amending text
theorem par_jump_1ac7c1bafb84 : JumpDefect [(2, 2), (9, 13)]
    [(0, 2, 9)] := jumpDefect _ _ (by decide +kernel)
-- oug/2021/101#art:2: amending text; list corrected: cut where another list begins
theorem par_jump_1688027daf97 : JumpDefect [(5, 5), (9, 10)]
    [(0, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- oug/2021/143#art:1: amending text
theorem par_jump_4b3dd4583412 : JumpDefect [(1, 2), (5, 16)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- oug/2021/39#art:1: repealed or reserved item
theorem par_jump_c89aa90416b4 : JumpDefect [(1, 2), (4, 4), (6, 6), (8, 10)]
    [(1, 2, 4), (2, 4, 6), (3, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- oug/2021/72#art:1: repealed or reserved item
theorem par_jump_8b6acd30f91d : JumpDefect [(3, 4), (6, 10)]
    [(1, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- oug/2022/107#art:1: amending text
theorem par_jump_041ae81d818f : JumpDefect [(3, 5), (9, 9)]
    [(2, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- oug/2022/171#art:4: amending text
theorem par_jump_4ebc3064063c : JumpDefect [(8, 10), (12, 12)]
    [(2, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- oug/2022/58#art:2: amending text
theorem par_jump_d15f4b527742 : JumpDefect [(1, 17), (24, 27)]
    [(16, 17, 24)] := jumpDefect _ _ (by decide +kernel)
-- oug/2022/69#art:1: amending text
theorem par_jump_2fbb8b95d927 : JumpDefect [(1, 10), (61, 61)]
    [(9, 10, 61)] := jumpDefect _ _ (by decide +kernel)
-- oug/2022/94#art:1: amending text
theorem par_jump_4ac6ba1ed645 : JumpDefect [(10, 10), (12, 12)]
    [(0, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- oug/2023/108#art:1: amending text (+ 1 read wrongly)
theorem par_jump_c72618e84aa8 : JumpDefect [(1, 1), (7, 7), (9, 11)]
    [(0, 1, 7), (1, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- oug/2023/108#art:7: repealed or reserved item
theorem par_jump_9dd97b52cc9e : JumpDefect [(1, 3), (5, 8), (14, 15)]
    [(2, 3, 5), (6, 8, 14)] := jumpDefect _ _ (by decide +kernel)
-- oug/2023/119#art:5: amending text
theorem par_jump_9a6194278de5 : JumpDefect [(3, 3), (12, 12), (15, 17)]
    [(0, 3, 12), (1, 12, 15)] := jumpDefect _ _ (by decide +kernel)
-- oug/2023/130#art:1: repealed or reserved item; list corrected: cut where another list begins
theorem par_jump_c422d3ebf006 : JumpDefect [(1, 1), (3, 3)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- oug/2023/131#art:1: repealed or reserved item
theorem par_jump_a930b75d702b : JumpDefect [(1, 6), (10, 11)]
    [(5, 6, 10)] := jumpDefect _ _ (by decide +kernel)
-- oug/2023/32#art:1: amending text
theorem par_jump_a33de88f5993 : JumpDefect [(1, 3), (5, 5), (22, 22)]
    [(2, 3, 5), (3, 5, 22)] := jumpDefect _ _ (by decide +kernel)
-- oug/2023/72#art:1: amending text, repealed or reserved item
theorem par_jump_26b4ad04071c : JumpDefect [(2, 2), (4, 4), (12, 13), (16, 16), (26, 26)]
    [(0, 2, 4), (1, 4, 12), (3, 13, 16), (4, 16, 26)] := jumpDefect _ _ (by decide +kernel)
-- oug/2023/72#art:4: amending text
theorem par_jump_12bf7c9d8919 : JumpDefect [(7, 8), (15, 15)]
    [(1, 8, 15)] := jumpDefect _ _ (by decide +kernel)
-- oug/2023/9#art:1: amending text, repealed or reserved item
theorem par_jump_9568a5c11128 : JumpDefect [(1, 1), (4, 5), (8, 9)]
    [(0, 1, 4), (2, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- oug/2023/96#art:6: repealed or reserved item
theorem par_jump_1aa54a7abd22 : JumpDefect [(8, 8), (14, 14)]
    [(0, 8, 14)] := jumpDefect _ _ (by decide +kernel)
-- oug/2024/104#art:1: amending text, repealed or reserved item
theorem par_jump_77b1cd3ae498 : JumpDefect [(1, 3), (7, 7), (11, 19)]
    [(2, 3, 7), (3, 7, 11)] := jumpDefect _ _ (by decide +kernel)
-- oug/2024/117#art:1: repealed or reserved item
theorem par_jump_3c7a0fcdbac0 : JumpDefect [(3, 3), (5, 5), (8, 9)]
    [(0, 3, 5), (1, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- oug/2024/95#art:1: repealed or reserved item
theorem par_jump_976e3079c112 : JumpDefect [(1, 1), (4, 5), (8, 8), (12, 12), (16, 16), (18, 18)]
    [(0, 1, 4), (2, 5, 8), (3, 8, 12), (4, 12, 16), (5, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- oug/2024/95#art:4: amending text (+ 1 read wrongly)
theorem par_jump_ab6bfeac1f78 : JumpDefect [(1, 12), (51, 51)]
    [(11, 12, 51)] := jumpDefect _ _ (by decide +kernel)
-- oug/2025/59#art:1: repealed or reserved item, amending text
theorem par_jump_8a8c42dc997a : JumpDefect [(1, 1), (5, 6), (14, 18)]
    [(0, 1, 5), (2, 6, 14)] := jumpDefect _ _ (by decide +kernel)
-- oug/2025/59#art:1: repealed or reserved item, amending text
theorem par_jump_bd687a1bd69b : JumpDefect [(1, 1), (4, 8), (10, 10), (12, 12)]
    [(0, 1, 4), (5, 8, 10), (6, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- oug/2025/59#art:1: repealed or reserved item, amending text
theorem par_jump_3942d460682d : JumpDefect [(1, 1), (3, 5), (7, 7), (10, 11)]
    [(0, 1, 3), (3, 5, 7), (4, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- oug/2025/59#art:3: amending text; list corrected: cut where another list begins
theorem par_jump_692abf48ad5e : JumpDefect [(2, 2), (7, 7)]
    [(0, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- oug/2025/59#art:4: repealed or reserved item
theorem par_jump_c071ac78f99d : JumpDefect [(24, 24), (43, 43)]
    [(0, 24, 43)] := jumpDefect _ _ (by decide +kernel)
-- oug/2025/8#art:2: repealed or reserved item
theorem par_jump_21724700681a : JumpDefect [(3, 3), (15, 15), (17, 17)]
    [(0, 3, 15), (1, 15, 17)] := jumpDefect _ _ (by decide +kernel)
-- oug/2025/86#art:1: amending text
theorem par_jump_60c9ec45946e : JumpDefect [(4, 4), (21, 21)]
    [(0, 4, 21)] := jumpDefect _ _ (by decide +kernel)
-- oug/2026/17#art:3: amending text, repealed or reserved item
theorem par_jump_0e331820f547 : JumpDefect [(1, 1), (5, 5), (11, 11), (13, 13)]
    [(0, 1, 5), (1, 5, 11), (2, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- oug/2026/18#art:1: amending text
theorem par_jump_50192349716a : JumpDefect [(1, 6), (28, 39)]
    [(5, 6, 28)] := jumpDefect _ _ (by decide +kernel)
-- oug/2026/38#art:1: amending text; list corrected: cut where another list begins
theorem par_jump_d47b544c588f : JumpDefect [(5, 5), (12, 12)]
    [(0, 5, 12)] := jumpDefect _ _ (by decide +kernel)
-- regulament/cnvm/2012/9#art:unic: repealed or reserved item
theorem par_jump_6fcd706c8aeb : JumpDefect [(4, 4), (6, 6), (12, 12)]
    [(0, 4, 6), (1, 6, 12)] := jumpDefect _ _ (by decide +kernel)
-- tratat/1993/09-14-amendament#text: amending text (+ 1 read wrongly)
theorem par_jump_ecf888999366 : JumpDefect [(1, 2), (7, 7), (70, 70)]
    [(1, 2, 7), (2, 7, 70)] := jumpDefect _ _ (by decide +kernel)
-- anexa/hg-250-2007/anexa#art:38~2: suffix or variant
theorem art_repeat_12bbf1642edd : RepeatDefect [(1, 38), (38, 52)]
    [(37, 38)] := repeatDefect _ _ (by decide +kernel)
-- anexa/ordin-ansvsa-79-2019/anexa#art:1~2: second text
theorem art_repeat_dc122a6ed768 : RepeatDefect [(1, 1), (1, 4), (6, 9), (11, 13), (15, 19), (21, 21), (23, 24), (26, 26), (29, 29), (34, 34), (36, 40), (42, 43), (45, 46), (48, 48), (50, 55), (57, 59)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- anexa/ordin-educatie-3482-2016/anexa#par:3~2: second text
theorem art_repeat_23be5aca025b : RepeatDefect [(1, 3), (3, 3)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- anexa/ordin-justitie-1322-c-2017/anexa#art:1~2: second text
theorem art_repeat_b40fe76a7b6c : RepeatDefect [(1, 1), (1, 5), (7, 18), (20, 21), (24, 25), (27, 29), (31, 32), (34, 35), (37, 41), (43, 44), (46, 46), (51, 61), (64, 65), (67, 75), (77, 97), (99, 101), (103, 109), (111, 115), (117, 119), (121, 121), (123, 124), (126, 147), (149, 151), (153, 154), (156, 160), (163, 168), (170, 171), (175, 177), (179, 183), (185, 188), (191, 193), (195, 200), (202, 203), (205, 215), (218, 227), (232, 238), (240, 249), (251, 255), (257, 258), (260, 263), (265, 269)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- decizie/ancom/2006/563#art:2~2: annex
theorem art_repeat_d31d153c6479 : RepeatDefect [(1, 2), (2, 9)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- hotarare/csspp/2008/28#art:9~2: suffix or variant
theorem art_repeat_e60dc3eaf12e : RepeatDefect [(9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9)]
    [(0, 9), (1, 9), (2, 9), (3, 9), (4, 9), (5, 9), (6, 9), (7, 9), (8, 9)] := repeatDefect _ _ (by decide +kernel)
-- hotarare/csspp/2009/27#art:19~2: suffix or variant
theorem art_repeat_136ca5bbd459 : RepeatDefect [(19, 19), (19, 19), (19, 19), (19, 19)]
    [(0, 19), (1, 19), (2, 19)] := repeatDefect _ _ (by decide +kernel)
-- metodologie/guvern/2026/08-31-2#art:19~2: suffix or variant
theorem art_repeat_1c5da91315de : RepeatDefect [(1, 19), (19, 40)]
    [(18, 19)] := repeatDefect _ _ (by decide +kernel)
-- og/2011/30#art:1: amending text (+ 2 read wrongly)
theorem par_repeat_a1208f0bc529 : RepeatDefect [(1, 2), (2, 7)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- oug/2022/133#art:2: repealed or reserved item (+ 1 read wrongly)
theorem par_jump_1b6e115350e6 : JumpDefect [(1, 4), (7, 9)]
    [(3, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- hg/2008/1454#art:1: amending text, repealed or reserved item
theorem par_jump_5989b9607809 : JumpDefect [(2, 2), (5, 6), (8, 9)]
    [(0, 2, 5), (2, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- hg/2019/116#art:1: amending text
theorem par_jump_c4813ebb777d : JumpDefect [(3, 4), (9, 11)]
    [(1, 4, 9)] := jumpDefect _ _ (by decide +kernel)
-- hg/2020/465#art:1: amending text, repealed or reserved item
theorem par_jump_8a333c615f07 : JumpDefect [(1, 2), (6, 6), (15, 15), (17, 17)]
    [(1, 2, 6), (2, 6, 15), (3, 15, 17)] := jumpDefect _ _ (by decide +kernel)
-- lege/2010/214#art:1: amending text
theorem par_jump_b8fd92b4d6d1 : JumpDefect [(13, 13), (36, 36), (43, 43)]
    [(0, 13, 36), (1, 36, 43)] := jumpDefect _ _ (by decide +kernel)
-- lege/2016/248#art:1: amending text; list corrected: numbers printed inside a line put back
theorem par_jump_5d984667218b : JumpDefect [(1, 7), (10, 10)]
    [(6, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- ordin/mediu/2018/964#art:1: amending text (+ 1 read wrongly)
theorem par_jump_3e2b9fbf282f : JumpDefect [(1, 1), (6, 6), (10, 10)]
    [(0, 1, 6), (1, 6, 10)] := jumpDefect _ _ (by decide +kernel)
-- lege/2023/424#art:1: repealed or reserved item, amending text
theorem par_jump_6cfd0b5af828 : JumpDefect [(2, 2), (4, 5), (7, 8)]
    [(0, 2, 4), (2, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- ordin/aparare/2026/194#art:1: amending text
theorem par_jump_9b9cf4fd8d16 : JumpDefect [(2, 3), (6, 10)]
    [(1, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2004/296#art:2: amending text
theorem par_jump_9a77a0611396 : JumpDefect [(2, 4), (7, 8)]
    [(2, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- oug/2016/55#art:2: amending text
theorem par_jump_7802c493bc62 : JumpDefect [(1, 1), (7, 13)]
    [(0, 1, 7)] := jumpDefect _ _ (by decide +kernel)
-- regulament/asf/2023/5#art:1: amending text
theorem par_jump_d5ab259cc489 : JumpDefect [(1, 4), (6, 6), (8, 8)]
    [(3, 4, 6), (4, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- hg/2010/228#art:1: amending text
theorem par_jump_8c2b1a4d210d : JumpDefect [(2, 4), (7, 9)]
    [(2, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- hg/2016/159#art:1: amending text, repealed or reserved item
theorem par_jump_53de1635ba1c : JumpDefect [(1, 1), (4, 5), (8, 9), (13, 13)]
    [(0, 1, 4), (2, 5, 8), (4, 9, 13)] := jumpDefect _ _ (by decide +kernel)
-- hg/2016/284#art:1: amending text
theorem par_jump_ec9177b49984 : JumpDefect [(3, 4), (10, 11)]
    [(1, 4, 10)] := jumpDefect _ _ (by decide +kernel)
-- hg/2017/284#art:1: amending text, repealed or reserved item
theorem par_jump_aad9183a439e : JumpDefect [(1, 1), (4, 4), (8, 8), (14, 16), (18, 20)]
    [(0, 1, 4), (1, 4, 8), (2, 8, 14), (5, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- hg/2018/422#art:1: amending text, repealed or reserved item
theorem par_jump_cc0af402a532 : JumpDefect [(1, 2), (10, 10), (12, 12), (14, 14), (16, 16), (19, 19)]
    [(1, 2, 10), (2, 10, 12), (3, 12, 14), (4, 14, 16), (5, 16, 19)] := jumpDefect _ _ (by decide +kernel)
-- hg/2019/52#art:1: amending text, repealed or reserved item
theorem par_jump_506d4d0a28ed : JumpDefect [(1, 2), (7, 7), (9, 9)]
    [(1, 2, 7), (2, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- hg/2019/55#art:1: amending text
theorem par_jump_ba43bd0a0725 : JumpDefect [(1, 4), (8, 8), (12, 12)]
    [(3, 4, 8), (4, 8, 12)] := jumpDefect _ _ (by decide +kernel)
-- hg/2023/181#art:1: amending text, repealed or reserved item
theorem par_jump_bf9a3f78fd8d : JumpDefect [(1, 1), (3, 3), (5, 6), (8, 8)]
    [(0, 1, 3), (1, 3, 5), (3, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- lege/2003/475#art:1: repealed or reserved item, amending text
theorem par_jump_fa0c26cf097b : JumpDefect [(2, 2), (5, 5), (8, 9)]
    [(0, 2, 5), (1, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- lege/2005/120#art:1: amending text
theorem par_jump_d4c02cd5e703 : JumpDefect [(18, 18), (21, 21)]
    [(0, 18, 21)] := jumpDefect _ _ (by decide +kernel)
-- lege/2022/198#art:2: amending text, repealed or reserved item
theorem par_jump_88250325d07a : JumpDefect [(1, 1), (4, 4), (7, 7), (11, 12)]
    [(0, 1, 4), (1, 4, 7), (2, 7, 11)] := jumpDefect _ _ (by decide +kernel)
-- lege/2023/75#art:1: amending text (+ 1 read wrongly)
theorem par_jump_eac9612f2879 : JumpDefect [(1, 1), (4, 17)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
-- lege/2025/111#art:1: amending text
theorem par_jump_bf099d00caea : JumpDefect [(9, 9), (11, 11)]
    [(0, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- og/2022/1#art:1: amending text
theorem par_jump_6808971a9e15 : JumpDefect [(1, 2), (4, 4), (9, 9)]
    [(1, 2, 4), (2, 4, 9)] := jumpDefect _ _ (by decide +kernel)
-- og/2023/15#art:1: amending text
theorem par_jump_dae5861bc6b5 : JumpDefect [(2, 2), (14, 14)]
    [(0, 2, 14)] := jumpDefect _ _ (by decide +kernel)
-- ordin/educatie/2019/5532#art:1: amending text
theorem par_jump_420b2d6d9578 : JumpDefect [(10, 11), (14, 14)]
    [(1, 11, 14)] := jumpDefect _ _ (by decide +kernel)
-- ordin/finante/2020/1819#art:1: amending text
theorem par_jump_f507c71a8cdc : JumpDefect [(3, 4), (6, 15)]
    [(1, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- ordin/metrologie/2013/463#art:1: amending text
theorem par_jump_c6e6cca6a0e2 : JumpDefect [(13, 13), (18, 18)]
    [(0, 13, 18)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2019/1223#art:1: amending text, repealed or reserved item
theorem par_jump_6ce7ed027596 : JumpDefect [(2, 3), (9, 9), (11, 11)]
    [(1, 3, 9), (2, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- oug/2023/22#art:1: amending text
theorem par_jump_fb3ab42f0719 : JumpDefect [(1, 1), (3, 3), (10, 18)]
    [(0, 1, 3), (1, 3, 10)] := jumpDefect _ _ (by decide +kernel)
-- oug/2024/84#art:1: amending text
theorem par_jump_584acf43c8f5 : JumpDefect [(1, 2), (4, 4), (10, 11)]
    [(1, 2, 4), (2, 4, 10)] := jumpDefect _ _ (by decide +kernel)
-- oug/2026/17#art:19: amending text, repealed or reserved item
theorem par_jump_ea3cd29455e5 : JumpDefect [(1, 1), (4, 4), (19, 19)]
    [(0, 1, 4), (1, 4, 19)] := jumpDefect _ _ (by decide +kernel)

/-! ## Dates that do not exist, without a linked error record (6)

The date is printed as stated and is not in the calendar. No error is claimed here: the slip may be in the held copy,
or the text quotes the date to correct it. The provisions are not named. -/
theorem date_2015_4_31 : NoSuchDate 2015 4 31 30 := noSuchDate (by decide)
theorem date_1997_6_31 : NoSuchDate 1997 6 31 30 := noSuchDate (by decide)
theorem date_2006_9_31 : NoSuchDate 2006 9 31 30 := noSuchDate (by decide)
theorem date_2010_11_31 : NoSuchDate 2010 11 31 30 := noSuchDate (by decide)
theorem date_2014_9_31 : NoSuchDate 2014 9 31 30 := noSuchDate (by decide)
theorem date_2018_11_31 : NoSuchDate 2018 11 31 30 := noSuchDate (by decide)

/-! ## Withdrawn: the list was read wrongly (1455)

The theorem is true of its own numbers, but the law does not print them as one list, so it says nothing about the
law. Two lists; outer and inner list: numbers of different lists were joined. New heading: another list begins there.
Two columns: a table or two languages side by side. Number in the line: the number said to be missing is printed
inside a line or in another form. Not an item number: part of a longer label, an amount, a reference. Items between:
items with those numbers stand between the two and were missed, or belong to another list. Another series; broken
line; printed range: the next number is not the next item. -/
-- ordin/cnas/2013/1020#art:1: not an item number
theorem par_jump_fb47e35e09bc : JumpDefect [(1, 4), (566, 566)]
    [(3, 4, 566)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-agricultura-367-2002/anexa#text: two columns, outer and inner list (+ 12 more, also read wrongly)
theorem par_repeat_e254d4da822b : RepeatDefect [(1, 2), (2, 2), (2, 3)]
    [(1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- anexa/ordin-educatie-5259-2019/anexa#art:71: two lists (+ 16 more, also read wrongly)
theorem par_repeat_bd5cb1c41728 : RepeatDefect [(1, 2), (2, 6)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- hg/2004/1652#art:2: outer and inner list
theorem par_repeat_6850ad5118dc : RepeatDefect [(1, 2), (4, 7), (7, 10)]
    [(5, 7)] := repeatDefect _ _ (by decide +kernel)
-- hg/2008/786#art:1: outer and inner list
theorem par_repeat_b64051f7229d : RepeatDefect [(1, 1), (3, 4), (4, 5)]
    [(2, 4)] := repeatDefect _ _ (by decide +kernel)
-- hg/2011/532#art:1: two lists (+ 2 more, also read wrongly)
theorem par_repeat_6f6432cac810 : RepeatDefect [(1, 2), (2, 15)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- hg/2012/646#art:1: outer and inner list
theorem par_repeat_d77e22418294 : RepeatDefect [(1, 4), (4, 4), (12, 13)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- hg/2018/1036#art:18: outer and inner list
theorem par_repeat_1c8f82d3d0de : RepeatDefect [(1, 2), (2, 2), (13, 13)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- hg/2018/982#art:1: outer and inner list
theorem par_repeat_3dd18f98535e : RepeatDefect [(1, 4), (4, 4), (9, 9)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- hg/2023/95#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_repeat_12534d05a61d : RepeatDefect [(1, 6), (6, 9)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- hotarare-parlament/camera/2021/79#art:1: outer and inner list
theorem par_repeat_f7010fe8dd89 : RepeatDefect [(1, 3), (3, 3), (25, 25)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- instructiuni/cnpp/2009/04-01#art:62: two lists (+ 2 more, also read wrongly)
theorem par_repeat_f63fa11274f0 : RepeatDefect [(1, 5), (5, 11)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- lege/2002/352#art:1: outer and inner list
theorem par_repeat_8168b8029c9f : RepeatDefect [(1, 3), (3, 3), (17, 17)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- lege/2006/119#art:1: outer and inner list
theorem par_repeat_1a596626411d : RepeatDefect [(1, 3), (3, 53)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- lege/2006/34#art:1: outer and inner list (+ 6 more, also read wrongly)
theorem par_repeat_62c1d3f92602 : RepeatDefect [(1, 2), (2, 8)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- lege/2013/277#art:1: outer and inner list
theorem par_repeat_bbf64f4a63d3 : RepeatDefect [(1, 11), (11, 11)]
    [(10, 11)] := repeatDefect _ _ (by decide +kernel)
-- lege/2015/198#art:1: outer and inner list
theorem par_repeat_d65895d1694a : RepeatDefect [(1, 26), (26, 41)]
    [(25, 26)] := repeatDefect _ _ (by decide +kernel)
-- lege/2020/295#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_repeat_12bde8579363 : RepeatDefect [(1, 3), (3, 3), (6, 6)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2006/02-21#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_repeat_2c837dcdbf5c : RepeatDefect [(1, 7), (7, 7)]
    [(6, 7)] := repeatDefect _ _ (by decide +kernel)
-- og/1999/110#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_repeat_3e9de03b35e5 : RepeatDefect [(1, 3), (3, 11)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- ordin/anre/2008/114#art:1: outer and inner list
theorem par_repeat_006bb25335c2 : RepeatDefect [(1, 2), (2, 19)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- ordin/anre/2023/11#art:1: outer and inner list
theorem par_repeat_87c703afcbb7 : RepeatDefect [(1, 5), (5, 35)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- ordin/cnas/2019/619#art:1: outer and inner list
theorem par_repeat_fc26d13be4b1 : RepeatDefect [(1, 3), (3, 19)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- ordin/comunicatii/2009/134#art:1: outer and inner list
theorem par_repeat_9937ecbdd489 : RepeatDefect [(1, 4), (4, 25)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- ordin/sanatate/2013/715#art:1: outer and inner list
theorem par_repeat_e7b8e42258c9 : RepeatDefect [(1, 4), (4, 4), (23, 23)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- ordin/sanatate/2021/537#art:1: outer and inner list
theorem par_repeat_f28146ebb2b2 : RepeatDefect [(1, 2), (2, 2), (5, 5), (10, 10), (12, 12), (16, 16), (23, 23), (38, 38), (40, 40)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- ordin/sanatate/2024/5930#art:1: outer and inner list
theorem par_repeat_176837b42fd8 : RepeatDefect [(1, 4), (4, 16)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- oug/2022/114#art:1: outer and inner list
theorem par_repeat_8d42a7589fda : RepeatDefect [(1, 4), (4, 59)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- oug/2025/71#art:1: outer and inner list
theorem par_repeat_eee2a5af1fc1 : RepeatDefect [(1, 1), (3, 3), (3, 4), (4, 14)]
    [(1, 3), (3, 4)] := repeatDefect _ _ (by decide +kernel)
-- anexa/decizie-anre-11-1999/anexa#text: outer and inner list, number in the line
theorem par_jump_ade449f01283 : JumpDefect [(1, 4), (9, 9), (11, 11)]
    [(3, 4, 9), (4, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-finante-1702-2005/anexa#text: outer and inner list (+ 2 more, also read wrongly)
theorem par_jump_bcdba1a14b78 : JumpDefect [(1, 6), (12, 12)]
    [(5, 6, 12)] := jumpDefect _ _ (by decide +kernel)
-- ordin/mediu/2020/1347#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_b3e94c2f40e9 : JumpDefect [(1, 1), (30, 30)]
    [(0, 1, 30)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-educatie-3035-2012/anexa-2#art:17: number in the line (+ 8 more, also read wrongly)
theorem par_jump_061aba38e597 : JumpDefect [(1, 2), (4, 11)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- criterii/guvern/2012/01-25#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_4f31ad8161ae : JumpDefect [(1, 2), (5, 8)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- hg/2005/352#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_250946bf5e4c : JumpDefect [(1, 3), (9, 11)]
    [(2, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- hg/2007/1579#art:1: outer and inner list
theorem par_jump_a60ac9b39cc5 : JumpDefect [(1, 3), (8, 23)]
    [(2, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- hg/2007/1579#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_11f23e23a7cd : JumpDefect [(1, 1), (36, 36)]
    [(0, 1, 36)] := jumpDefect _ _ (by decide +kernel)
-- hg/2013/342#art:1: outer and inner list
theorem par_jump_9477bee81a9a : JumpDefect [(1, 8), (45, 45)]
    [(7, 8, 45)] := jumpDefect _ _ (by decide +kernel)
-- hg/2013/342#art:1: outer and inner list
theorem par_jump_d41c0e2eab8f : JumpDefect [(1, 4), (52, 52)]
    [(3, 4, 52)] := jumpDefect _ _ (by decide +kernel)
-- hg/2015/41#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_44e5793c4732 : JumpDefect [(1, 2), (9, 17)]
    [(1, 2, 9)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/343#art:1: outer and inner list
theorem par_jump_88f4c3b1e780 : JumpDefect [(1, 2), (13, 21)]
    [(1, 2, 13)] := jumpDefect _ _ (by decide +kernel)
-- lege/2011/71#art:83: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_2daea785691c : JumpDefect [(1, 1), (33, 33)]
    [(0, 1, 33)] := jumpDefect _ _ (by decide +kernel)
-- lege/2013/258#art:1: outer and inner list
theorem par_jump_e63b0b2071a0 : JumpDefect [(1, 6), (22, 22)]
    [(5, 6, 22)] := jumpDefect _ _ (by decide +kernel)
-- lege/2017/25#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_6989fbff40b9 : JumpDefect [(1, 3), (20, 44)]
    [(2, 3, 20)] := jumpDefect _ _ (by decide +kernel)
-- lege/2020/197#art:1: outer and inner list
theorem par_jump_0c3b5643af5f : JumpDefect [(1, 1), (45, 45)]
    [(0, 1, 45)] := jumpDefect _ _ (by decide +kernel)
-- lege/2020/197#art:1: outer and inner list
theorem par_jump_c4ed0daf3469 : JumpDefect [(1, 3), (46, 46)]
    [(2, 3, 46)] := jumpDefect _ _ (by decide +kernel)
-- lege/2022/385#art:1: outer and inner list (+ 2 more, also read wrongly)
theorem par_jump_6c6e45e6b04e : JumpDefect [(1, 4), (14, 14)]
    [(3, 4, 14)] := jumpDefect _ _ (by decide +kernel)
-- lege/2023/296#art:3: outer and inner list
theorem par_jump_9107c21b02ff : JumpDefect [(1, 3), (40, 40)]
    [(2, 3, 40)] := jumpDefect _ _ (by decide +kernel)
-- norma/asf/2025/9#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_5e41f59bc5d8 : JumpDefect [(1, 3), (19, 19)]
    [(2, 3, 19)] := jumpDefect _ _ (by decide +kernel)
-- norma/cnas/2004/10-06#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_b9db70d1e338 : JumpDefect [(1, 5), (23, 23)]
    [(4, 5, 23)] := jumpDefect _ _ (by decide +kernel)
-- norma/cnas/2005/02-03-2#art:6: number in the line
theorem par_jump_430a4352cfe9 : JumpDefect [(1, 9), (11, 13), (15, 53)]
    [(8, 9, 11), (11, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- norma/sanatate/2003/09-09#sec:i~2: number in the line, outer and inner list
theorem par_jump_586be85390dd : JumpDefect [(1, 3), (5, 5), (11, 11)]
    [(2, 3, 5), (3, 5, 11)] := jumpDefect _ _ (by decide +kernel)
-- norma/sanatate/2006/07-20#text: not an item number
theorem par_jump_c4e410564ff2 : JumpDefect [(1, 1), (70, 71)]
    [(0, 1, 70)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anaf/2010/2238#art:1: items between (+ 1 more, also read wrongly)
theorem par_jump_379505ee93c5 : JumpDefect [(1, 3), (54, 54)]
    [(2, 3, 54)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anre/2009/68#art:1: outer and inner list
theorem par_jump_cdf1bd1c2095 : JumpDefect [(1, 1), (57, 58)]
    [(0, 1, 57)] := jumpDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2007/43#art:2: outer and inner list
theorem par_jump_88c37156eab8 : JumpDefect [(1, 6), (22, 25)]
    [(5, 6, 22)] := jumpDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2010/23#art:1: outer and inner list, number in the line
theorem par_jump_778ee15ee026 : JumpDefect [(1, 14), (29, 30), (32, 34)]
    [(13, 14, 29), (15, 30, 32)] := jumpDefect _ _ (by decide +kernel)
-- ordin/cnas/2023/774#art:1: outer and inner list
theorem par_jump_b7d7e66f58c6 : JumpDefect [(1, 5), (28, 28)]
    [(4, 5, 28)] := jumpDefect _ _ (by decide +kernel)
-- ordin/cnas/2023/774#art:1: outer and inner list
theorem par_jump_0eb9e2877bbe : JumpDefect [(1, 1), (46, 69)]
    [(0, 1, 46)] := jumpDefect _ _ (by decide +kernel)
-- ordin/economie/2026/948#art:1: outer and inner list
theorem par_jump_3f6385058bf3 : JumpDefect [(1, 4), (24, 38)]
    [(3, 4, 24)] := jumpDefect _ _ (by decide +kernel)
-- ordin/mediu/2021/676#art:1: outer and inner list
theorem par_jump_9d32918b0d0f : JumpDefect [(1, 4), (16, 22)]
    [(3, 4, 16)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2011/357#art:1: outer and inner list
theorem par_jump_8e2d3fabace1 : JumpDefect [(1, 11), (13, 29)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sport/2025/853#art:1: outer and inner list
theorem par_jump_1e73574aef66 : JumpDefect [(1, 4), (11, 12)]
    [(3, 4, 11)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2023/1114#art:1: number in the line
theorem par_jump_1b44c8274f1b : JumpDefect [(1, 1), (4, 7), (10, 10)]
    [(0, 1, 4), (4, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- oug/2007/106#art:1: outer and inner list
theorem par_jump_b2d92f3eabb7 : JumpDefect [(1, 4), (65, 97)]
    [(3, 4, 65)] := jumpDefect _ _ (by decide +kernel)
-- oug/2009/109#art:1: outer and inner list
theorem par_jump_16d787628e0a : JumpDefect [(1, 2), (62, 82)]
    [(1, 2, 62)] := jumpDefect _ _ (by decide +kernel)
-- oug/2010/3#art:1: outer and inner list
theorem par_jump_eebe6186c585 : JumpDefect [(1, 2), (105, 105)]
    [(1, 2, 105)] := jumpDefect _ _ (by decide +kernel)
-- oug/2013/102#art:1: outer and inner list
theorem par_jump_c1e6c77b9c1c : JumpDefect [(1, 2), (40, 49)]
    [(1, 2, 40)] := jumpDefect _ _ (by decide +kernel)
-- oug/2014/2#art:1: outer and inner list
theorem par_jump_bdabc5e289b1 : JumpDefect [(1, 2), (137, 137)]
    [(1, 2, 137)] := jumpDefect _ _ (by decide +kernel)
-- oug/2023/121#art:1: outer and inner list
theorem par_jump_89c15aa5f6a3 : JumpDefect [(1, 5), (75, 75)]
    [(4, 5, 75)] := jumpDefect _ _ (by decide +kernel)
-- oug/2024/84#art:1: outer and inner list
theorem par_jump_8c30673ac9c7 : JumpDefect [(1, 4), (29, 41)]
    [(3, 4, 29)] := jumpDefect _ _ (by decide +kernel)
-- regulament/asf/2014/5#art:1: outer and inner list
theorem par_jump_cf6151e42bce : JumpDefect [(1, 2), (12, 17)]
    [(1, 2, 12)] := jumpDefect _ _ (by decide +kernel)
-- regulament/asf/2017/11#art:1: outer and inner list
theorem par_jump_da3150d7fe8f : JumpDefect [(1, 4), (28, 30)]
    [(3, 4, 28)] := jumpDefect _ _ (by decide +kernel)
-- regulament/asf/2018/2#art:1: outer and inner list
theorem par_jump_209734149157 : JumpDefect [(1, 2), (67, 72)]
    [(1, 2, 67)] := jumpDefect _ _ (by decide +kernel)
-- regulament/asf/2026/2#art:1: outer and inner list
theorem par_jump_5c540ab53446 : JumpDefect [(1, 1), (21, 113)]
    [(0, 1, 21)] := jumpDefect _ _ (by decide +kernel)
-- regulament/cnvm/2012/10#art:1: outer and inner list
theorem par_jump_6a83ea3d0e9d : JumpDefect [(1, 7), (36, 48)]
    [(6, 7, 36)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-sanatate-765-2011/anexa#art:1~2: not an item number (+ 1 more, also read wrongly)
theorem art_repeat_07b0062ab39d : RepeatDefect [(1, 1), (1, 1)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- hg/2009/449#art:5: two lists (+ 1 more, also read wrongly)
theorem par_repeat_434b8a1486e6 : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2), (2, 2)]
    [(0, 2), (1, 2), (2, 2), (3, 2)] := repeatDefect _ _ (by decide +kernel)
-- lege/2010/249#art:1: two lists (+ 1 more, also read wrongly)
theorem par_repeat_e16b2dc0a3dd : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 3)]
    [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2)] := repeatDefect _ _ (by decide +kernel)
-- anexa/hg-1772-2004/anexa#art:3: two lists
theorem par_repeat_0764b43c3602 : RepeatDefect [(2, 2), (2, 3), (5, 6)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- lege/2022/370#art:1: two columns, two lists
theorem par_repeat_6d9d5ab61952 : RepeatDefect [(1, 2), (2, 2), (2, 3), (3, 3)]
    [(1, 2), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2006/04-20#text: two columns (+ 1 more, also read wrongly)
theorem par_repeat_436ab247157a : RepeatDefect [(1, 2), (2, 3), (3, 4), (4, 4)]
    [(1, 2), (3, 3), (5, 4)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2006/04-20#text: two columns
theorem par_repeat_2b995934a06d : RepeatDefect [(1, 2), (2, 3), (3, 4), (4, 5)]
    [(1, 2), (3, 3), (5, 4)] := repeatDefect _ _ (by decide +kernel)
-- anexa/hg-524-2000/anexa#text: two lists (+ 35 more, also read wrongly)
theorem par_repeat_a15cefa77369 : RepeatDefect [(2, 2), (2, 2), (2, 2)]
    [(0, 2), (1, 2)] := repeatDefect _ _ (by decide +kernel)
-- anexa/hotarare-camera-1-1996/anexa#text: two lists (+ 9 more, also read wrongly)
theorem par_repeat_4be675660581 : RepeatDefect [(2, 2), (2, 2), (2, 3)]
    [(0, 2), (1, 2)] := repeatDefect _ _ (by decide +kernel)
-- anexa/ordin-agricultura-188-2017/anexa-2#art:16: two lists
theorem par_repeat_197ae07b0f0d : RepeatDefect [(1, 9), (9, 12)]
    [(8, 9)] := repeatDefect _ _ (by decide +kernel)
-- anexa/ordin-agricultura-244-2002/anexa#text: two lists
theorem par_repeat_bf0b200386dc : RepeatDefect [(1, 3), (3, 3), (8, 8)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- hg/2018/419#art:5: new heading
theorem par_repeat_aab131960f98 : RepeatDefect [(2, 2), (2, 2), (6, 6)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- anexa/ordin-agricultura-470-2003/anexa#text: two lists
theorem par_repeat_ec9a3ace1a6d : RepeatDefect [(25, 25), (25, 25)]
    [(0, 25)] := repeatDefect _ _ (by decide +kernel)
-- lege/2022/140#art:8: two columns (+ 1 more, also read wrongly)
theorem par_repeat_db8ae7335100 : RepeatDefect [(1, 2), (2, 2), (2, 2), (2, 2), (2, 2)]
    [(1, 2), (2, 2), (3, 2), (4, 2)] := repeatDefect _ _ (by decide +kernel)
-- lege/2011/71#art:210: two columns (+ 3 more, also read wrongly)
theorem par_repeat_1574792dbee3 : RepeatDefect [(1, 2), (2, 2), (2, 2), (2, 2)]
    [(1, 2), (2, 2), (3, 2)] := repeatDefect _ _ (by decide +kernel)
-- anexa/ordin-anre-117-2008/anexa-2#text: two lists (+ 9 more, also read wrongly)
theorem par_repeat_d61a3c21d0c9 : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2)]
    [(0, 2), (1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2006/04-20#text: two columns
theorem par_repeat_109d79d57e47 : RepeatDefect [(1, 2), (2, 3), (3, 4), (4, 5), (5, 5)]
    [(1, 2), (3, 3), (5, 4), (7, 5)] := repeatDefect _ _ (by decide +kernel)
-- anexa/ordin-ansvsa-35-2016/anexa-1#text: two columns
theorem par_repeat_be380ee846e2 : RepeatDefect [(1, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2)]
    [(1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2), (8, 2)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2006/04-20#text: two columns
theorem par_repeat_1b1e2d589682 : RepeatDefect [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 6)]
    [(1, 2), (3, 3), (5, 4), (7, 5), (9, 6)] := repeatDefect _ _ (by decide +kernel)
-- hg/2017/138#art:1: new heading
theorem par_repeat_10dd700a0e4a : RepeatDefect [(7, 7), (7, 7)]
    [(0, 7)] := repeatDefect _ _ (by decide +kernel)
-- lege/2015/154#art:1: two lists
theorem par_repeat_f89a202969a4 : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2), (4, 4)]
    [(0, 2), (1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- hg/2009/353#art:1: two lists (+ 1 more, also read wrongly)
theorem par_repeat_82d69a5f6f2f : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 3)]
    [(0, 2), (1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- regulament/asf/2022/17#art:1: outer and inner list
theorem par_repeat_4dfd8779655a : RepeatDefect [(1, 14), (14, 14)]
    [(13, 14)] := repeatDefect _ _ (by decide +kernel)
-- anexa/ordin-justitie-94-c-2009/anexa#text: two lists (+ 1 more, also read wrongly)
theorem par_repeat_993dfff1d5fe : RepeatDefect [(2, 2), (2, 2), (2, 2), (5, 5)]
    [(0, 2), (1, 2)] := repeatDefect _ _ (by decide +kernel)
-- oug/2016/46#art:1: two columns
theorem par_repeat_bbf55a92c4bf : RepeatDefect [(5, 5), (5, 5), (5, 5)]
    [(0, 5), (1, 5)] := repeatDefect _ _ (by decide +kernel)
-- norma/bnr/1997/2#text: two columns, two lists
theorem par_repeat_f708440d0cd1 : RepeatDefect [(3, 3), (3, 3), (3, 3)]
    [(0, 3), (1, 3)] := repeatDefect _ _ (by decide +kernel)
-- lege/2014/117#art:1: two lists (+ 9 more, also read wrongly)
theorem par_repeat_ead0aa0ca064 : RepeatDefect [(2, 2), (2, 6)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- decizie/ancom/2023/73#art:3: two lists (+ 3 more, also read wrongly)
theorem par_repeat_59f0acc6f9ed : RepeatDefect [(1, 2), (2, 2), (2, 6)]
    [(1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- decizie/anrgn/2006/848#art:1: two lists
theorem par_repeat_228473e9d801 : RepeatDefect [(1, 2), (2, 12)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- decizie/cna/2015/405#art:1: two lists
theorem par_repeat_d854aefeac3c : RepeatDefect [(2, 2), (2, 2), (4, 4), (6, 6), (6, 6)]
    [(0, 2), (3, 6)] := repeatDefect _ _ (by decide +kernel)
-- hg/1991/758#art:2: two columns, outer and inner list
theorem par_repeat_4390f1273273 : RepeatDefect [(1, 4), (4, 5), (5, 6)]
    [(3, 4), (5, 5)] := repeatDefect _ _ (by decide +kernel)
-- hg/1996/394#art:1: two lists
theorem par_repeat_48c0d50fe910 : RepeatDefect [(2, 4), (4, 10)]
    [(2, 4)] := repeatDefect _ _ (by decide +kernel)
-- hg/2003/448#art:1: two lists
theorem par_repeat_0d4f5e65faf9 : RepeatDefect [(3, 5), (5, 5)]
    [(2, 5)] := repeatDefect _ _ (by decide +kernel)
-- hg/2004/1829#art:1: two lists (+ 1 more, also read wrongly)
theorem par_repeat_20f038c97d55 : RepeatDefect [(2, 2), (2, 2), (4, 6)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- hg/2006/1511#art:1: two lists
theorem par_repeat_d2e73124708c : RepeatDefect [(1, 2), (2, 6), (8, 8)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- hg/2006/172#art:1: two lists (+ 1 more, also read wrongly)
theorem par_repeat_fef615667bf0 : RepeatDefect [(2, 2), (2, 2), (2, 4)]
    [(0, 2), (1, 2)] := repeatDefect _ _ (by decide +kernel)
-- hg/2007/1579#art:1: new heading
theorem par_repeat_75db39f9996b : RepeatDefect [(1, 1), (4, 4), (4, 33)]
    [(1, 4)] := repeatDefect _ _ (by decide +kernel)
-- hg/2007/252#art:1: two lists
theorem par_repeat_a7c67eb4f1b6 : RepeatDefect [(2, 2), (2, 3), (6, 6)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- hg/2007/836#art:1: two lists
theorem par_repeat_71784dacb0f6 : RepeatDefect [(1, 2), (2, 2), (4, 5), (7, 8), (10, 10), (13, 13), (15, 16), (18, 19), (21, 22)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- hg/2008/1566#art:1: two lists (+ 10 more, also read wrongly)
theorem par_repeat_bd15908a86ae : RepeatDefect [(2, 2), (2, 5)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- hg/2009/227#art:1: two lists
theorem par_repeat_355112a570c2 : RepeatDefect [(2, 2), (2, 13)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- hg/2009/840#art:1: outer and inner list
theorem par_repeat_53e1ead03003 : RepeatDefect [(1, 2), (2, 4), (6, 7)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- hg/2010/968#art:1: two lists
theorem par_repeat_0b70ac647243 : RepeatDefect [(2, 2), (2, 2), (5, 8)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- hg/2012/339#art:1: two lists (+ 1 more, also read wrongly)
theorem par_repeat_0e450b47ae98 : RepeatDefect [(1, 4), (4, 14)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- hg/2013/896#art:1: two lists
theorem par_repeat_79510ddd7eb6 : RepeatDefect [(2, 2), (2, 14)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- hg/2016/765#art:1: two lists
theorem par_repeat_5deb65d103a0 : RepeatDefect [(2, 5), (5, 7)]
    [(3, 5)] := repeatDefect _ _ (by decide +kernel)
-- hg/2017/18#art:2: two columns (+ 2 more, also read wrongly)
theorem par_repeat_cf28acef20f1 : RepeatDefect [(2, 2), (2, 2), (2, 2), (4, 4)]
    [(0, 2), (1, 2)] := repeatDefect _ _ (by decide +kernel)
-- hg/2017/804#art:1: outer and inner list
theorem par_repeat_2631a35d2fb2 : RepeatDefect [(1, 3), (3, 4), (7, 7), (9, 9)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- hg/2018/419#art:4: two columns
theorem par_repeat_f2792a0fb682 : RepeatDefect [(1, 1), (3, 3), (3, 3), (3, 3)]
    [(1, 3), (2, 3)] := repeatDefect _ _ (by decide +kernel)
-- hg/2020/458#art:1: two columns (+ 2 more, also read wrongly)
theorem par_repeat_3bfccfdfbb49 : RepeatDefect [(1, 2), (2, 2), (2, 2), (4, 4)]
    [(1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- hg/2020/465#art:1: two columns
theorem par_repeat_e86ad2940036 : RepeatDefect [(1, 2), (2, 5), (5, 6), (6, 7), (7, 7)]
    [(1, 2), (5, 5), (7, 6), (9, 7)] := repeatDefect _ _ (by decide +kernel)
-- hg/2021/535#art:2: outer and inner list
theorem par_repeat_3f0ecd3bce0a : RepeatDefect [(1, 2), (2, 2), (12, 12)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- hg/2021/795#art:1: two lists
theorem par_repeat_2ba735b243cb : RepeatDefect [(1, 3), (3, 8), (16, 16)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- hg/2023/850#art:1: two columns
theorem par_repeat_a9892206e523 : RepeatDefect [(1, 1), (3, 3), (3, 3), (6, 6), (6, 7)]
    [(1, 3), (3, 6)] := repeatDefect _ _ (by decide +kernel)
-- hotarare-parlament/camera/1998/30#art:1: two lists
theorem par_repeat_14556609112f : RepeatDefect [(2, 2), (2, 10)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- instructiuni/mediu/2004/11-22#pre: two lists
theorem par_repeat_58be7cbbd52a : RepeatDefect [(1, 2), (2, 3), (5, 9)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- instructiuni/transporturi/2006/357#art:127: two columns, two lists, not an item number
theorem par_repeat_93371f26ccfd : RepeatDefect [(3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3)]
    [(0, 3), (1, 3), (2, 3), (3, 3), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- instructiuni/transporturi/2006/357#art:127: two lists
theorem par_repeat_1b8cbb316130 : RepeatDefect [(1, 2), (2, 5), (7, 7), (9, 9)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- lege/2004/128#art:1: two lists, new heading
theorem par_repeat_ab90ee81892e : RepeatDefect [(1, 8), (8, 9), (9, 9)]
    [(7, 8), (9, 9)] := repeatDefect _ _ (by decide +kernel)
-- lege/2004/467#art:1: two lists (+ 1 more, also read wrongly)
theorem par_repeat_4dda6dbf8b4e : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 9)]
    [(0, 2), (1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- lege/2004/505#art:1: broken line
theorem par_repeat_221431c70af2 : RepeatDefect [(1, 8), (8, 28)]
    [(7, 8)] := repeatDefect _ _ (by decide +kernel)
-- lege/2005/113#art:1: two lists
theorem par_repeat_d7262f90db49 : RepeatDefect [(2, 2), (2, 4), (8, 8)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- lege/2005/335#art:1: outer and inner list
theorem par_repeat_ed70bd417bb5 : RepeatDefect [(1, 4), (4, 4), (6, 7), (9, 11)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- lege/2006/105#art:1: two lists
theorem par_repeat_8174c5b86bd6 : RepeatDefect [(1, 2), (4, 5), (5, 6)]
    [(3, 5)] := repeatDefect _ _ (by decide +kernel)
-- lege/2007/56#art:1: two lists
theorem par_repeat_6423497bb4d9 : RepeatDefect [(1, 2), (2, 14)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- lege/2011/71#art:99: outer and inner list (+ 1 more, also read wrongly)
theorem par_repeat_8c0496867b35 : RepeatDefect [(1, 1), (5, 5), (5, 5)]
    [(1, 5)] := repeatDefect _ _ (by decide +kernel)
-- lege/2011/71#art:190: two columns, new heading (+ 1 more, also read wrongly)
theorem par_repeat_ffc3d5381713 : RepeatDefect [(1, 3), (3, 3), (3, 3)]
    [(2, 3), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- lege/2011/72#art:1: two columns
theorem par_repeat_fc0efa5d3ac9 : RepeatDefect [(1, 1), (3, 3), (3, 3), (3, 3), (5, 5), (7, 7)]
    [(1, 3), (2, 3)] := repeatDefect _ _ (by decide +kernel)
-- lege/2012/146#art:1: two lists (+ 3 more, also read wrongly)
theorem par_repeat_55fb2874f1a2 : RepeatDefect [(2, 2), (2, 7)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- lege/2012/47#art:1: two lists (+ 4 more, also read wrongly)
theorem par_repeat_7af0140cc7d9 : RepeatDefect [(2, 2), (2, 8)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- lege/2012/76#art:45: two lists
theorem par_repeat_803c04318f59 : RepeatDefect [(3, 4), (4, 5)]
    [(1, 4)] := repeatDefect _ _ (by decide +kernel)
-- lege/2014/23#art:1: two lists
theorem par_repeat_0e1691b9da3f : RepeatDefect [(1, 15), (15, 17)]
    [(14, 15)] := repeatDefect _ _ (by decide +kernel)
-- lege/2016/57#art:1: outer and inner list
theorem par_repeat_23fb1c180327 : RepeatDefect [(1, 3), (3, 4), (6, 7)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- lege/2018/111#art:1: two columns, two lists
theorem par_repeat_252c4db26b0e : RepeatDefect [(6, 6), (6, 6), (6, 6)]
    [(0, 6), (1, 6)] := repeatDefect _ _ (by decide +kernel)
-- lege/2018/199#art:1: two columns
theorem par_repeat_b0f777b7a8a1 : RepeatDefect [(1, 4), (6, 7), (9, 9), (11, 11), (13, 13), (13, 13), (13, 13), (13, 16)]
    [(8, 13), (9, 13), (10, 13)] := repeatDefect _ _ (by decide +kernel)
-- lege/2022/140#art:8: two columns, two lists
theorem par_repeat_db4fc399754d : RepeatDefect [(1, 3), (3, 3), (3, 3), (8, 8)]
    [(2, 3), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- lege/2022/237#art:3: two columns (+ 1 more, also read wrongly)
theorem par_repeat_592856e2ea6f : RepeatDefect [(1, 3), (3, 4), (4, 4)]
    [(2, 3), (4, 4)] := repeatDefect _ _ (by decide +kernel)
-- lege/2024/123#art:1: outer and inner list
theorem par_repeat_0328174adc85 : RepeatDefect [(1, 1), (3, 4), (4, 7)]
    [(2, 4)] := repeatDefect _ _ (by decide +kernel)
-- lege/2024/4#art:1: two columns
theorem par_repeat_6329c9db5af7 : RepeatDefect [(1, 2), (2, 2), (4, 5), (5, 5)]
    [(1, 2), (4, 5)] := repeatDefect _ _ (by decide +kernel)
-- metodologie/educatie/2003/11-21#text: not an item number, two columns
theorem par_repeat_265353deba8c : RepeatDefect [(1, 1), (10, 10), (10, 10), (10, 10), (10, 10), (10, 10), (10, 10)]
    [(1, 10), (2, 10), (3, 10), (4, 10), (5, 10)] := repeatDefect _ _ (by decide +kernel)
-- metodologie/educatie/2006/08-31-1#art:45: two lists (+ 1 more, also read wrongly)
theorem par_repeat_845293fd5162 : RepeatDefect [(1, 2), (2, 3), (5, 8)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- metodologie/educatie/2007/06-20-2#art:3: outer and inner list, two lists (+ 2 more, also read wrongly)
theorem par_repeat_b030cddfa64b : RepeatDefect [(2, 2), (2, 2), (2, 6)]
    [(0, 2), (1, 2)] := repeatDefect _ _ (by decide +kernel)
-- metodologie/educatie/2012/11-13#art:47: new heading, broken line (+ 2 more, also read wrongly)
theorem par_repeat_e1a2fdff2187 : RepeatDefect [(1, 2), (2, 3), (3, 4)]
    [(1, 2), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- og/2015/32#art:1: two lists
theorem par_repeat_b9b2f38673f6 : RepeatDefect [(1, 6), (6, 13)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- ordin/cnas/2021/484#art:1: outer and inner list
theorem par_repeat_0f0bd7e5261a : RepeatDefect [(1, 6), (6, 14)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2004/11-17-1#art:4~4: two columns (+ 2 more, also read wrongly)
theorem par_repeat_b70e4112d064 : RepeatDefect [(1, 2), (2, 3), (3, 5), (5, 5)]
    [(1, 2), (3, 3), (6, 5)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2004/12-29#sec:i~24: not an item number (+ 3 more, also read wrongly)
theorem par_repeat_0c49224c038c : RepeatDefect [(0, 0), (0, 0)]
    [(0, 0)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2004/12-29#sec:i~25: not an item number
theorem par_repeat_f60c42e726e3 : RepeatDefect [(0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0)]
    [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0), (7, 0), (8, 0)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2004/12-29#sec:i~36: not an item number
theorem par_repeat_b817153dca75 : RepeatDefect [(0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0)]
    [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2004/12-29#sec:i~42: not an item number
theorem par_repeat_df489da03eda : RepeatDefect [(0, 0), (0, 0), (0, 0), (0, 0)]
    [(0, 0), (1, 0), (2, 0)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2004/12-29#sec:i~44: not an item number
theorem par_repeat_8909df1d4216 : RepeatDefect [(0, 0), (0, 0), (3, 7)]
    [(0, 0)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2004/12-29#sec:i~77: not an item number
theorem par_repeat_fbe378bae719 : RepeatDefect [(0, 0), (0, 0), (0, 0)]
    [(0, 0), (1, 0)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2005/01-24#art:5: two columns, two lists (+ 4 more, also read wrongly)
theorem par_repeat_acdc5363321b : RepeatDefect [(19, 22), (24, 25), (25, 26), (26, 27), (27, 28), (28, 29)]
    [(5, 25), (7, 26), (9, 27), (11, 28)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2005/01-24#art:8~2: two columns (+ 4 more, also read wrongly)
theorem par_repeat_c2abb2cfc033 : RepeatDefect [(34, 34), (34, 35), (35, 35)]
    [(0, 34), (2, 35)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2005/01-24#art:8~2: two columns (+ 4 more, also read wrongly)
theorem par_repeat_da9d6df21ca1 : RepeatDefect [(1, 2), (2, 2), (38, 38), (38, 38)]
    [(1, 2), (3, 38)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2005/05-26#art:15: two columns, two lists
theorem par_repeat_f08667838ccf : RepeatDefect [(1, 2), (2, 3), (3, 3), (12, 12), (12, 14)]
    [(1, 2), (3, 3), (5, 12)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2006/04-20#text: two columns
theorem par_repeat_f796fcde9285 : RepeatDefect [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6)]
    [(1, 2), (3, 3), (5, 4), (7, 5)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2006/04-20#text: two columns
theorem par_repeat_4c66216ce870 : RepeatDefect [(1, 3), (3, 4), (4, 6), (6, 6)]
    [(2, 3), (4, 4), (7, 6)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2006/04-20#text: two columns
theorem par_repeat_460bfc043d60 : RepeatDefect [(1, 2), (2, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 9), (11, 11), (11, 12), (12, 12)]
    [(1, 2), (5, 5), (7, 6), (9, 7), (11, 8), (13, 9), (15, 11), (17, 12)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2006/04-20#text: two columns, two lists
theorem par_repeat_e2c6dceb4077 : RepeatDefect [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 9), (11, 12)]
    [(1, 2), (3, 3), (5, 4), (7, 5), (9, 6), (11, 7), (13, 8), (15, 9)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2006/04-20#text: two lists, two columns
theorem par_repeat_3677c0021635 : RepeatDefect [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (12, 12), (12, 12)]
    [(1, 2), (3, 3), (5, 4), (7, 5), (9, 6), (11, 7), (13, 8), (15, 9), (18, 12)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2006/04-20#text: two lists, two columns
theorem par_repeat_cc00f22a19b2 : RepeatDefect [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (9, 9)]
    [(1, 2), (3, 3), (5, 4), (7, 5), (9, 6)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2006/04-20#text: two columns, two lists
theorem par_repeat_5d03bf14dc1a : RepeatDefect [(1, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 9)]
    [(3, 4), (5, 5), (7, 6), (9, 7), (11, 8), (13, 9)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2006/04-20#text: two columns
theorem par_repeat_cdb4437fd3e5 : RepeatDefect [(2, 2), (2, 3), (3, 4), (4, 6)]
    [(0, 2), (2, 3), (4, 4)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2006/04-20#text: two columns
theorem par_repeat_cefd33a7a3f6 : RepeatDefect [(1, 2), (2, 3), (3, 4), (4, 5), (5, 7)]
    [(1, 2), (3, 3), (5, 4), (7, 5)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2006/04-20#text: two columns
theorem par_repeat_57c099a6bfa5 : RepeatDefect [(1, 2), (2, 4), (4, 5), (5, 6), (6, 8)]
    [(1, 2), (4, 4), (6, 5), (8, 6)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2006/04-20#text: two columns (+ 1 more, also read wrongly)
theorem par_repeat_683356ab07ee : RepeatDefect [(1, 2), (2, 3), (3, 5), (5, 6)]
    [(1, 2), (3, 3), (6, 5)] := repeatDefect _ _ (by decide +kernel)
-- ordin/sanatate/2019/980#art:2: two lists
theorem par_repeat_381bde5a6aee : RepeatDefect [(9, 9), (9, 9)]
    [(0, 9)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: two columns
theorem par_repeat_1f51f0c95119 : RepeatDefect [(1, 2), (2, 2), (2, 3), (3, 3), (3, 3)]
    [(1, 2), (2, 2), (4, 3), (5, 3)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_repeat_b19bd7e351be : RepeatDefect [(1, 2), (2, 5), (23, 23)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: two lists, outer and inner list
theorem par_repeat_cc39189567c3 : RepeatDefect [(1, 4), (4, 5), (5, 5), (24, 24)]
    [(3, 4), (5, 5)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: two columns, outer and inner list
theorem par_repeat_636867ba0067 : RepeatDefect [(1, 2), (2, 2), (2, 3), (25, 25)]
    [(1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: two columns, outer and inner list
theorem par_repeat_bb0efce81e29 : RepeatDefect [(1, 2), (2, 2), (2, 2), (28, 28)]
    [(1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: two lists, outer and inner list
theorem par_repeat_26c7090b60fe : RepeatDefect [(1, 2), (2, 2), (2, 2), (7, 8)]
    [(1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_repeat_d7b6ccf51f06 : RepeatDefect [(1, 2), (2, 2), (68, 68)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_repeat_1d3451113226 : RepeatDefect [(1, 2), (2, 3), (75, 75)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_repeat_b000ff781c47 : RepeatDefect [(1, 2), (2, 3), (80, 80)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- norma/asf/2022/8#art:1: two columns
theorem par_repeat_1ebc1887b0a0 : RepeatDefect [(1, 2), (2, 3), (3, 3), (5, 5)]
    [(1, 2), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- norma/bnr/2017/1#text: two lists
theorem par_repeat_351ee163e835 : RepeatDefect [(1, 3), (5, 5), (5, 5)]
    [(3, 5)] := repeatDefect _ _ (by decide +kernel)
-- ordin/sanatate/2015/1170#art:1: two lists
theorem par_repeat_de0ece936306 : RepeatDefect [(1, 10), (10, 10)]
    [(9, 10)] := repeatDefect _ _ (by decide +kernel)
-- norma/cnas/2018/03-27#art:17: two lists (+ 1 more, also read wrongly)
theorem par_repeat_40d804480930 : RepeatDefect [(2, 2), (2, 9)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- norma/cncan/2003/05-30-1#art:151: two lists (+ 9 more, also read wrongly)
theorem par_repeat_2c244f5475bb : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2), (2, 4)]
    [(0, 2), (1, 2), (2, 2), (3, 2)] := repeatDefect _ _ (by decide +kernel)
-- oug/2024/71#art:6: two lists
theorem par_repeat_420008145d9f : RepeatDefect [(1, 4), (4, 11)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- norma/guvern/1994/08-05#text: two lists
theorem par_repeat_1b251ba0bff9 : RepeatDefect [(2, 2), (2, 2), (14, 14), (17, 17), (26, 26)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- norma/sanatate/2014/05-30#art:15: two lists
theorem par_repeat_a663150978a8 : RepeatDefect [(2, 2), (2, 11)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- norma/transporturi/2005/11-18#art:2: new heading, two lists
theorem par_repeat_4165cdd5f4d1 : RepeatDefect [(1, 2), (2, 2), (2, 8)]
    [(1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- og/2005/55#art:1: outer and inner list
theorem par_repeat_889542b61164 : RepeatDefect [(1, 4), (4, 20)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- og/2008/20#art:1: two lists
theorem par_repeat_d26bba169dab : RepeatDefect [(2, 2), (2, 2), (4, 4), (6, 7)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- og/2011/13#art:13: outer and inner list (+ 1 more, also read wrongly)
theorem par_repeat_9e9015c4b855 : RepeatDefect [(1, 6), (6, 15)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- og/2017/30#art:1: two lists
theorem par_repeat_0277a1faab68 : RepeatDefect [(1, 1), (4, 4), (4, 4), (12, 12)]
    [(1, 4)] := repeatDefect _ _ (by decide +kernel)
-- og/2018/9#art:1: outer and inner list
theorem par_repeat_1014439892e2 : RepeatDefect [(2, 2), (2, 2), (10, 10)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- og/2022/11#art:2: outer and inner list
theorem par_repeat_2cb6260fec15 : RepeatDefect [(1, 2), (2, 27)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- ordin/agricultura/2006/461#art:1: outer and inner list
theorem par_repeat_5697fd2bf07d : RepeatDefect [(1, 9), (9, 20)]
    [(8, 9)] := repeatDefect _ _ (by decide +kernel)
-- ordin/agricultura/2017/151#art:1: two columns
theorem par_repeat_21d5c6d548a4 : RepeatDefect [(1, 7), (7, 8), (8, 9), (9, 9)]
    [(6, 7), (8, 8), (10, 9)] := repeatDefect _ _ (by decide +kernel)
-- ordin/agricultura/2018/637#art:1: outer and inner list
theorem par_repeat_e854a9c96bfd : RepeatDefect [(1, 1), (5, 5), (5, 20)]
    [(1, 5)] := repeatDefect _ _ (by decide +kernel)
-- ordin/anaf/2010/2606#art:1: new heading
theorem par_repeat_7eaf95388011 : RepeatDefect [(1, 2), (2, 3), (28, 28)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- ordin/anaf/2017/867#art:1: two lists
theorem par_repeat_dcc85baa71e7 : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2)]
    [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2)] := repeatDefect _ _ (by decide +kernel)
-- ordin/anaf/2026/992#art:1: outer and inner list
theorem par_repeat_d121b552dc3e : RepeatDefect [(2, 2), (2, 3), (11, 11)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- ordin/anre/2015/158#art:1: two lists
theorem par_repeat_d719165fc508 : RepeatDefect [(4, 4), (4, 7)]
    [(0, 4)] := repeatDefect _ _ (by decide +kernel)
-- ordin/anre/2018/204#art:1: outer and inner list
theorem par_repeat_84a2af3a4f02 : RepeatDefect [(1, 2), (4, 5), (8, 8), (8, 8)]
    [(4, 8)] := repeatDefect _ _ (by decide +kernel)
-- ordin/anre/2022/110#art:1: broken line
theorem par_repeat_64f71bd76ea3 : RepeatDefect [(1, 31), (31, 66)]
    [(30, 31)] := repeatDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2026/430#art:1: two columns, outer and inner list
theorem par_repeat_aa4aabeb29fa : RepeatDefect [(1, 4), (4, 4), (4, 4)]
    [(3, 4), (4, 4)] := repeatDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2006/156#art:2: two columns
theorem par_repeat_407e5ecef1ff : RepeatDefect [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 11)]
    [(1, 2), (3, 3), (5, 4), (7, 5), (9, 6), (11, 7), (13, 8), (15, 9), (17, 10), (19, 11)] := repeatDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2007/43#art:2: broken line
theorem par_repeat_9bc3611aeb6c : RepeatDefect [(1, 5), (5, 21)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2012/46#art:1: two lists (+ 1 more, also read wrongly)
theorem par_repeat_8ec450faafcb : RepeatDefect [(5, 5), (5, 6)]
    [(0, 5)] := repeatDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2017/112#art:1: new heading
theorem par_repeat_830648ba3663 : RepeatDefect [(1, 10), (10, 13)]
    [(9, 10)] := repeatDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2018/79#art:1: outer and inner list
theorem par_repeat_02ab73e3219d : RepeatDefect [(1, 3), (3, 4), (10, 10)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2023/101#art:1: two lists
theorem par_repeat_248072f284f0 : RepeatDefect [(3, 3), (5, 5), (5, 5), (10, 10), (14, 14)]
    [(1, 5)] := repeatDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2026/430#art:1: outer and inner list, new heading
theorem par_repeat_2b744fcb9159 : RepeatDefect [(1, 2), (2, 3), (3, 8)]
    [(1, 2), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2026/430#art:1: outer and inner list, two lists
theorem par_repeat_dde5ec95cdaf : RepeatDefect [(1, 2), (2, 3), (3, 10)]
    [(1, 2), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2026/968#art:1: two lists
theorem par_repeat_12a9ab04a715 : RepeatDefect [(3, 3), (3, 6)]
    [(0, 3)] := repeatDefect _ _ (by decide +kernel)
-- ordin/aparare/2019/189#art:1: outer and inner list
theorem par_repeat_7cee463bdb5e : RepeatDefect [(1, 2), (2, 2), (7, 7), (9, 9)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- ordin/cnas/2015/163#art:1: two lists
theorem par_repeat_32705f3c4a36 : RepeatDefect [(2, 2), (2, 16)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- ordin/cnas/2023/257#art:1: two lists
theorem par_repeat_918230735f14 : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2)]
    [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2), (8, 2), (9, 2), (10, 2), (11, 2), (12, 2), (13, 2), (14, 2)] := repeatDefect _ _ (by decide +kernel)
-- ordin/dezvoltare/2002/238#art:1: two lists
theorem par_repeat_b83d74b61065 : RepeatDefect [(2, 4), (4, 4), (9, 11)]
    [(2, 4)] := repeatDefect _ _ (by decide +kernel)
-- ordin/economie/2025/1186#art:1: two columns
theorem par_repeat_80b80b3ccda0 : RepeatDefect [(1, 2), (2, 3), (3, 5), (5, 6), (6, 24)]
    [(1, 2), (3, 3), (6, 5), (8, 6)] := repeatDefect _ _ (by decide +kernel)
-- ordin/interne/2012/37#art:1: outer and inner list
theorem par_repeat_389406fc79f8 : RepeatDefect [(1, 3), (3, 9)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- ordin/educatie/2012/4478#art:1: two lists (+ 1 more, also read wrongly)
theorem par_repeat_d6dc9b2d283d : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 4)]
    [(0, 2), (1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- ordin/educatie/2020/4302#art:1: outer and inner list
theorem par_repeat_add49b6b249d : RepeatDefect [(1, 3), (3, 3), (5, 5), (11, 11)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- ordin/finante/2022/4291#art:1: two lists
theorem par_repeat_da545abbc679 : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 3)]
    [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2)] := repeatDefect _ _ (by decide +kernel)
-- ordin/finante/2026/418#art:1: two columns
theorem par_repeat_30c6770968d3 : RepeatDefect [(1, 2), (2, 4), (4, 5), (5, 7)]
    [(1, 2), (4, 4), (6, 5)] := repeatDefect _ _ (by decide +kernel)
-- ordin/transporturi/2024/1129#art:1: two columns
theorem par_repeat_f9e0aec95a35 : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2), (2, 3)]
    [(0, 2), (1, 2), (2, 2), (3, 2)] := repeatDefect _ _ (by decide +kernel)
-- ordin/mediu/2006/1365#art:1: two columns, outer and inner list
theorem par_repeat_f1a34343512e : RepeatDefect [(1, 6), (6, 6), (6, 6)]
    [(5, 6), (6, 6)] := repeatDefect _ _ (by decide +kernel)
-- ordin/mediu/2009/1487#art:1: two lists
theorem par_repeat_249927cc89d6 : RepeatDefect [(2, 2), (2, 2), (2, 3), (3, 4)]
    [(0, 2), (1, 2), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- ordin/mediu/2021/908#art:1: broken line
theorem par_repeat_d41448152766 : RepeatDefect [(1, 7), (7, 17)]
    [(6, 7)] := repeatDefect _ _ (by decide +kernel)
-- ordin/mediu/2026/2078#art:1: two columns
theorem par_repeat_c7ef919ac9e5 : RepeatDefect [(1, 2), (2, 2), (2, 2), (2, 4)]
    [(1, 2), (2, 2), (3, 2)] := repeatDefect _ _ (by decide +kernel)
-- ordin/munca/2007/680#art:1: broken line
theorem par_repeat_fdcfebdfa1d1 : RepeatDefect [(1, 5), (5, 6), (6, 13)]
    [(4, 5), (6, 6)] := repeatDefect _ _ (by decide +kernel)
-- ordin/sanatate/2007/1764#art:1: broken line
theorem par_repeat_6665cb22b070 : RepeatDefect [(1, 5), (5, 19)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- ordin/sanatate/2019/1403#art:1: two columns
theorem par_repeat_ffa715f15f45 : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2), (5, 5)]
    [(0, 2), (1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- ordin/sanatate/2019/1536#art:1: outer and inner list
theorem par_repeat_be4945be9d74 : RepeatDefect [(1, 2), (2, 7), (20, 20)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- ordin/sanatate/2019/980#art:2: two columns
theorem par_repeat_0264064ddebd : RepeatDefect [(1, 2), (2, 2), (5, 5), (5, 5), (5, 5), (8, 8)]
    [(1, 2), (3, 5), (4, 5)] := repeatDefect _ _ (by decide +kernel)
-- ordin/sanatate/2023/2217#art:1: outer and inner list
theorem par_repeat_7f62f4c827f6 : RepeatDefect [(1, 2), (2, 3), (6, 6)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- ordin/sanatate/2024/739#art:1: outer and inner list
theorem par_repeat_1adc3a7f8d84 : RepeatDefect [(1, 5), (5, 25)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- ordin/transporturi/2008/1566#art:1: two columns, two lists
theorem par_repeat_54ef7839fddb : RepeatDefect [(9, 9), (9, 9), (9, 9), (9, 10), (10, 10), (10, 10), (10, 10), (10, 10), (10, 10), (10, 10)]
    [(0, 9), (1, 9), (2, 9), (4, 10), (5, 10), (6, 10), (7, 10), (8, 10), (9, 10)] := repeatDefect _ _ (by decide +kernel)
-- ordin/transporturi/2014/1650#art:1: two lists
theorem par_repeat_6b7fc23b2c19 : RepeatDefect [(3, 5), (5, 5), (8, 8), (15, 18)]
    [(2, 5)] := repeatDefect _ _ (by decide +kernel)
-- ordin/transporturi/2018/76#art:1: two columns
theorem par_repeat_f3dc1d6e5caf : RepeatDefect [(6, 6), (6, 6), (6, 6), (6, 6), (6, 6), (6, 6), (6, 6), (6, 6)]
    [(0, 6), (1, 6), (2, 6), (3, 6), (4, 6), (5, 6), (6, 6)] := repeatDefect _ _ (by decide +kernel)
-- oug/2002/103#art:1: two lists
theorem par_repeat_2080045cd5f6 : RepeatDefect [(4, 4), (4, 6)]
    [(0, 4)] := repeatDefect _ _ (by decide +kernel)
-- oug/2003/121#art:1: two lists
theorem par_repeat_ec8853ce62d8 : RepeatDefect [(1, 4), (4, 69)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- oug/2007/82#art:1: outer and inner list
theorem par_repeat_ec6d4b31127c : RepeatDefect [(1, 1), (3, 3), (3, 3), (8, 8)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
-- oug/2008/4#art:1: two columns
theorem par_repeat_1afde87a8cfc : RepeatDefect [(1, 2), (2, 2), (2, 4)]
    [(1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- oug/2009/11#art:1: outer and inner list
theorem par_repeat_0cef29dddb2c : RepeatDefect [(2, 2), (2, 2), (4, 4), (8, 8)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- oug/2009/69#art:1: two lists
theorem par_repeat_4468a709f9d2 : RepeatDefect [(2, 2), (5, 5), (5, 6)]
    [(1, 5)] := repeatDefect _ _ (by decide +kernel)
-- oug/2013/82#art:1: two lists
theorem par_repeat_6bcb0b3877cc : RepeatDefect [(6, 6), (6, 6), (6, 8)]
    [(0, 6), (1, 6)] := repeatDefect _ _ (by decide +kernel)
-- oug/2015/2#art:10: two lists
theorem par_repeat_4defc46b9aab : RepeatDefect [(1, 1), (3, 5), (5, 6)]
    [(3, 5)] := repeatDefect _ _ (by decide +kernel)
-- oug/2016/18#art:2: two columns
theorem par_repeat_7dd0c7930fd5 : RepeatDefect [(1, 9), (9, 9), (9, 9)]
    [(8, 9), (9, 9)] := repeatDefect _ _ (by decide +kernel)
-- oug/2017/103#art:1: new heading
theorem par_repeat_d08ae0cdcca5 : RepeatDefect [(1, 1), (3, 3), (3, 3), (5, 6)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
-- oug/2018/92#art:3: two lists
theorem par_repeat_12a0cb8fc422 : RepeatDefect [(3, 3), (3, 3), (9, 9)]
    [(0, 3)] := repeatDefect _ _ (by decide +kernel)
-- oug/2019/44#art:1: outer and inner list
theorem par_repeat_5d2c912c664c : RepeatDefect [(1, 1), (3, 3), (3, 3), (9, 9)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
-- oug/2023/108#art:7: outer and inner list (+ 1 more, also read wrongly)
theorem par_repeat_27f0d7db0da6 : RepeatDefect [(1, 3), (3, 14)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- oug/2023/121#art:1: outer and inner list
theorem par_repeat_0f9c5f618521 : RepeatDefect [(1, 3), (3, 3), (5, 5), (7, 7), (9, 11)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- oug/2024/25#art:3: outer and inner list
theorem par_repeat_2e32e27db349 : RepeatDefect [(4, 4), (4, 4), (6, 6)]
    [(0, 4)] := repeatDefect _ _ (by decide +kernel)
-- oug/2024/52#art:2: two lists
theorem par_repeat_dfefaf38a359 : RepeatDefect [(4, 4), (6, 8), (8, 8)]
    [(3, 8)] := repeatDefect _ _ (by decide +kernel)
-- oug/2025/52#art:5: two columns, outer and inner list
theorem par_repeat_3861b029e8fc : RepeatDefect [(3, 4), (4, 4), (4, 5)]
    [(1, 4), (2, 4)] := repeatDefect _ _ (by decide +kernel)
-- regulament/ancpi/2014/07-09#art:210: two lists
theorem par_repeat_33a7fbea6798 : RepeatDefect [(2, 2), (2, 2), (2, 10)]
    [(0, 2), (1, 2)] := repeatDefect _ _ (by decide +kernel)
-- regulament/asf/2013/1#art:1: two lists
theorem par_repeat_e6beb564c64a : RepeatDefect [(2, 4), (4, 4)]
    [(2, 4)] := repeatDefect _ _ (by decide +kernel)
-- regulament/asf/2017/1#art:1: two columns
theorem par_repeat_573938cac953 : RepeatDefect [(1, 2), (2, 2), (2, 2), (4, 5)]
    [(1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- regulament/asf/2019/4#art:1: outer and inner list
theorem par_repeat_2150fda0fb78 : RepeatDefect [(1, 1), (3, 3), (3, 3), (10, 10)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
-- tratat/2005/05-04-protocol#text: two columns, not an item number
theorem par_repeat_436511fbd4ff : RepeatDefect [(5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5)]
    [(0, 5), (1, 5), (2, 5), (3, 5), (4, 5), (5, 5)] := repeatDefect _ _ (by decide +kernel)
-- tratat/2005/08-02-addendum#text: two lists
theorem par_repeat_462c028e6d4e : RepeatDefect [(2, 5), (5, 5)]
    [(3, 5)] := repeatDefect _ _ (by decide +kernel)
-- tratat/2007/12-13-protocol-8#text: broken line
theorem par_repeat_6064628adf7f : RepeatDefect [(1, 2), (2, 2), (2, 3), (5, 5)]
    [(1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- anexa/decizie-imm-125-2010/anexa#text: number in the line (+ 1 more, also read wrongly)
theorem par_jump_58e7c5887213 : JumpDefect [(1, 1), (7, 7), (11, 11)]
    [(0, 1, 7), (1, 7, 11)] := jumpDefect _ _ (by decide +kernel)
-- anexa/decizie-imm-61-2011/anexa#text: number in the line
theorem par_jump_38a6c60d9eec : JumpDefect [(4, 4), (15, 15)]
    [(0, 4, 15)] := jumpDefect _ _ (by decide +kernel)
-- anexa/decizie-vama-259-2002/anexa#text: number in the line
theorem par_jump_d2268c8f599b : JumpDefect [(1, 1), (3, 3), (5, 5), (8, 12)]
    [(0, 1, 3), (1, 3, 5), (2, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- anexa/hg-1-2016/anexa#pre: not an item number, number in the line
theorem par_jump_4e63cc3acb07 : JumpDefect [(1, 1), (3, 3), (6, 6), (9, 10), (12, 12), (18, 18), (25, 25), (27, 27), (29, 29), (47, 47), (53, 53)]
    [(0, 1, 3), (1, 3, 6), (2, 6, 9), (4, 10, 12), (5, 12, 18), (6, 18, 25), (7, 25, 27), (8, 27, 29), (9, 29, 47), (10, 47, 53)] := jumpDefect _ _ (by decide +kernel)
-- hg/2013/84#art:1: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_002b8cb4749d : JumpDefect [(1, 2), (4, 8)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- anexa/hg-1134-2002/anexa#art:50: number in the line
theorem par_jump_08515c66b8de : JumpDefect [(5, 5), (17, 17), (19, 20)]
    [(0, 5, 17), (1, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- anexa/hg-1203-2002/anexa#art:5: number in the line (+ 2 more, also read wrongly)
theorem par_jump_12744334bf69 : JumpDefect [(1, 1), (3, 3), (5, 7)]
    [(0, 1, 3), (1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- hotarare/csspp/2009/29#text: outer and inner list
theorem par_jump_4a760abc271f : JumpDefect [(1, 1), (25, 26)]
    [(0, 1, 25)] := jumpDefect _ _ (by decide +kernel)
-- anexa/hg-1426-2004/anexa#text: number in the line
theorem par_jump_02b917cdf180 : JumpDefect [(1, 2), (5, 8), (11, 11)]
    [(1, 2, 5), (5, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- lege/2003/60#art:1: number in the line (+ 2 more, also read wrongly)
theorem par_jump_c2d5cd8bb5fe : JumpDefect [(1, 8), (10, 12)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- anexa/hg-203-2003/anexa-2#art:4: number in the line
theorem par_jump_1df5bbdd70b3 : JumpDefect [(2, 3), (5, 5), (8, 8)]
    [(1, 3, 5), (2, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- anexa/hg-244-2001/anexa#text: number in the line
theorem par_jump_cb8ab4275546 : JumpDefect [(1, 1), (3, 4), (7, 7), (13, 14), (22, 22), (31, 31), (35, 35), (38, 38)]
    [(0, 1, 3), (2, 4, 7), (3, 7, 13), (5, 14, 22), (6, 22, 31), (7, 31, 35), (8, 35, 38)] := jumpDefect _ _ (by decide +kernel)
-- ordin/aparare/2010/52#art:1: items between
theorem par_jump_89069cfe9f7d : JumpDefect [(1, 5), (22, 22)]
    [(4, 5, 22)] := jumpDefect _ _ (by decide +kernel)
-- anexa/hg-353-2002/anexa#text: number in the line
theorem par_jump_4fb85a0959fb : JumpDefect [(37, 41), (78, 78)]
    [(4, 41, 78)] := jumpDefect _ _ (by decide +kernel)
-- anexa/hg-353-2002/anexa#text: outer and inner list, number in the line
theorem par_jump_272f8ce4b9c9 : JumpDefect [(1, 1), (80, 80), (95, 95), (99, 99), (107, 108), (112, 113), (115, 115), (118, 118), (130, 131), (133, 133), (151, 151), (177, 177), (188, 188), (198, 198), (203, 203), (219, 219), (234, 235), (284, 284), (288, 288)]
    [(0, 1, 80), (1, 80, 95), (2, 95, 99), (3, 99, 107), (5, 108, 112), (7, 113, 115), (8, 115, 118), (9, 118, 130), (11, 131, 133), (12, 133, 151), (13, 151, 177), (14, 177, 188), (15, 188, 198), (16, 198, 203), (17, 203, 219), (18, 219, 234), (20, 235, 284), (21, 284, 288)] := jumpDefect _ _ (by decide +kernel)
-- norma/agricultura/2006/12-28-1#art:13: two lists (+ 1 more, also read wrongly)
theorem par_jump_e7bdf3ac7619 : JumpDefect [(2, 4), (6, 8)]
    [(2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- anexa/hg-498-2003/anexa#text: number in the line
theorem par_jump_1437b6c9f399 : JumpDefect [(43, 43), (45, 45)]
    [(0, 43, 45)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_27ac26051b5f : JumpDefect [(1, 2), (42, 42)]
    [(1, 2, 42)] := jumpDefect _ _ (by decide +kernel)
-- anexa/hg-54-2003/anexa#art:61: number in the line
theorem par_jump_b84e1cc2fa46 : JumpDefect [(1, 1), (4, 4), (8, 9)]
    [(0, 1, 4), (1, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- anexa/hg-599-2000/anexa#text: number in the line
theorem par_jump_ed61c90edc92 : JumpDefect [(7, 8), (13, 13)]
    [(1, 8, 13)] := jumpDefect _ _ (by decide +kernel)
-- regulament/asf/2018/16#art:1: outer and inner list
theorem par_jump_b303d02a888f : JumpDefect [(1, 2), (18, 18)]
    [(1, 2, 18)] := jumpDefect _ _ (by decide +kernel)
-- anexa/hg-730-1997/anexa#text: number in the line
theorem par_jump_3217346ad874 : JumpDefect [(2, 14), (16, 18), (20, 21), (26, 26), (31, 45)]
    [(12, 14, 16), (15, 18, 20), (17, 21, 26), (18, 26, 31)] := jumpDefect _ _ (by decide +kernel)
-- decizie/ancom/2013/333#art:8: number in the line
theorem par_jump_37c54bbed48e : JumpDefect [(5, 5), (10, 10)]
    [(0, 5, 10)] := jumpDefect _ _ (by decide +kernel)
-- anexa/hg-909-1997/anexa#text: number in the line
theorem par_jump_1e976d1a31e0 : JumpDefect [(6, 6), (15, 15), (18, 18)]
    [(0, 6, 15), (1, 15, 18)] := jumpDefect _ _ (by decide +kernel)
-- anexa/hg-921-2011/anexa#text: number in the line
theorem par_jump_3bded4f9d7cd : JumpDefect [(3, 3), (5, 7), (10, 10), (24, 24), (49, 49), (53, 53)]
    [(0, 3, 5), (3, 7, 10), (4, 10, 24), (5, 24, 49), (6, 49, 53)] := jumpDefect _ _ (by decide +kernel)
-- anexa/hotarare-cifga-166-2012/anexa#art:4: number in the line (+ 1 more, also read wrongly)
theorem par_jump_ce27c0ebd45a : JumpDefect [(4, 4), (16, 17)]
    [(0, 4, 16)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-agricultura-124-2001/anexa#art:3: number in the line (+ 1 more, also read wrongly)
theorem par_jump_ccffe7c1c875 : JumpDefect [(2, 6), (8, 10)]
    [(4, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-agricultura-181-2017/anexa#text: number in the line (+ 4 more, also read wrongly)
theorem par_jump_232a3a352f25 : JumpDefect [(1, 5), (7, 13)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- norma/csa/2001/12-28#sec:i: number in the line (+ 3 more, also read wrongly)
theorem par_jump_4595a1bbab04 : JumpDefect [(1, 9), (11, 18)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-anaf-1129-2009/anexa#text: number in the line
theorem par_jump_5772041f599b : JumpDefect [(2, 2), (7, 7), (10, 10), (12, 12), (18, 18)]
    [(0, 2, 7), (1, 7, 10), (2, 10, 12), (3, 12, 18)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-anaf-1849-2016/anexa-1#text: number in the line
theorem par_jump_6f4de2e5f7d5 : JumpDefect [(1, 2), (7, 7), (11, 11), (16, 16), (22, 23)]
    [(1, 2, 7), (2, 7, 11), (3, 11, 16), (4, 16, 22)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-anaf-1863-2016/anexa-1#text: number in the line
theorem par_jump_0fdddff6dbc4 : JumpDefect [(1, 2), (4, 5), (7, 11), (14, 14)]
    [(1, 2, 4), (3, 5, 7), (8, 11, 14)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-anaf-1892-2016/anexa-1#text: number in the line
theorem par_jump_11f9f8114f9b : JumpDefect [(1, 1), (5, 5), (8, 8), (12, 13)]
    [(0, 1, 5), (1, 5, 8), (2, 8, 12)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-anaf-3454-2016/anexa-1#text: number in the line
theorem par_jump_4f8da28baed3 : JumpDefect [(1, 1), (6, 6), (8, 8), (11, 11), (16, 16)]
    [(0, 1, 6), (1, 6, 8), (2, 8, 11), (3, 11, 16)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-anaf-3736-2015/anexa-1#text: number in the line
theorem par_jump_0a773c1e6828 : JumpDefect [(1, 1), (8, 8), (10, 10), (12, 12)]
    [(0, 1, 8), (1, 8, 10), (2, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-anaf-3845-2015/anexa-2#text: number in the line
theorem par_jump_fbd324e05383 : JumpDefect [(1, 1), (3, 4), (21, 21)]
    [(0, 1, 3), (2, 4, 21)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-anaf-9327-2006/anexa#text: number in the line
theorem par_jump_42e7bf1ed337 : JumpDefect [(1, 6), (17, 18), (22, 22), (28, 30), (32, 33), (35, 38), (40, 42), (44, 46), (48, 52), (54, 59), (62, 62), (64, 64), (66, 70), (72, 75), (78, 78), (80, 81), (83, 83), (85, 98), (100, 106), (109, 109), (111, 113), (117, 118)]
    [(5, 6, 17), (7, 18, 22), (8, 22, 28), (11, 30, 32), (13, 33, 35), (17, 38, 40), (20, 42, 44), (23, 46, 48), (28, 52, 54), (34, 59, 62), (35, 62, 64), (36, 64, 66), (41, 70, 72), (45, 75, 78), (46, 78, 80), (48, 81, 83), (49, 83, 85), (63, 98, 100), (70, 106, 109), (71, 109, 111), (74, 113, 117)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-ancpi-819-2016/anexa#text: number in the line
theorem par_jump_356c69d3f059 : JumpDefect [(7, 12), (16, 17)]
    [(5, 12, 16)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-anpc-117-2003/anexa#art:5: number in the line (+ 1 more, also read wrongly)
theorem par_jump_5ee6f22191e6 : JumpDefect [(2, 4), (6, 18), (20, 23)]
    [(2, 4, 6), (15, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-anre-103-2015/anexa#text: number in the line
theorem par_jump_1dfceea4d7c7 : JumpDefect [(1, 1), (9, 9), (15, 15)]
    [(0, 1, 9), (1, 9, 15)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-anre-133-2008/anexa#text: number in the line (+ 2 more, also read wrongly)
theorem par_jump_181d4bf62b62 : JumpDefect [(1, 1), (8, 8), (11, 11)]
    [(0, 1, 8), (1, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-anre-17-2001/anexa#text: number in the line
theorem par_jump_e58b1d1dd941 : JumpDefect [(1, 1), (3, 4), (7, 8)]
    [(0, 1, 3), (2, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-anre-17-2001/anexa#text: two lists, number in the line
theorem par_jump_858e86385a1c : JumpDefect [(3, 7), (10, 10), (13, 13), (15, 15), (17, 17), (19, 19)]
    [(4, 7, 10), (5, 10, 13), (6, 13, 15), (7, 15, 17), (8, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-anre-208-2018/anexa#art:4~2: number in the line
theorem par_jump_0e1efb55f3b2 : JumpDefect [(1, 3), (5, 49)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- lege/1981/1#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_354007da07b6 : JumpDefect [(1, 1), (3, 13)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-anre-24-2006/anexa#text: another series
theorem par_jump_0d0da58f7831 : JumpDefect [(1, 3), (14, 15)]
    [(2, 3, 14)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-anrm-6-1999/anexa#text: number in the line (+ 6 more, also read wrongly)
theorem par_jump_319cc431a558 : JumpDefect [(6, 6), (18, 18)]
    [(0, 6, 18)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-anrsc-343-2010/anexa#art:3: number in the line
theorem par_jump_55c41a2b8267 : JumpDefect [(14, 14), (16, 16), (25, 25)]
    [(0, 14, 16), (1, 16, 25)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-ansvsa-358-2026/anexa-1#text: outer and inner list (+ 2 more, also read wrongly)
theorem par_jump_6b05d7bdc168 : JumpDefect [(1, 5), (7, 14)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-ansvsa-358-2026/anexa-1#text: not an item number
theorem par_jump_e1c30679c5f1 : JumpDefect [(1, 5), (8, 10)]
    [(4, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-aparare-120-2014/anexa#text: number in the line
theorem par_jump_eff048c8dbeb : JumpDefect [(1, 11), (40, 40), (102, 102), (112, 115), (117, 120), (123, 123), (126, 126), (129, 129)]
    [(10, 11, 40), (11, 40, 102), (12, 102, 112), (16, 115, 117), (20, 120, 123), (21, 123, 126), (22, 126, 129)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-cncan-192-2002/anexa#reg:i: broken line
theorem par_jump_83d019433233 : JumpDefect [(1, 1), (21, 21), (67, 67)]
    [(0, 1, 21), (1, 21, 67)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-concurenta-512-2015/anexa#art:unic: number in the line
theorem par_jump_03e4dec8b985 : JumpDefect [(7, 7), (15, 15), (17, 18), (20, 20), (33, 33), (39, 39), (41, 42), (52, 52), (54, 54), (59, 59), (65, 65), (68, 68), (70, 70), (72, 73)]
    [(0, 7, 15), (1, 15, 17), (3, 18, 20), (4, 20, 33), (5, 33, 39), (6, 39, 41), (8, 42, 52), (9, 52, 54), (10, 54, 59), (11, 59, 65), (12, 65, 68), (13, 68, 70), (14, 70, 72)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-cultura-2231-2011/anexa#text: number in the line
theorem par_jump_7baef4b199d8 : JumpDefect [(1, 1), (6, 7), (10, 12)]
    [(0, 1, 6), (2, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- norma/sanatate/2010/04-01-2#art:35: number in the line (+ 1 more, also read wrongly)
theorem par_jump_3a88d48ec7e5 : JumpDefect [(1, 4), (7, 10)]
    [(3, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-dezvoltare-310-2022/anexa-1#art:42: number in the line (+ 5 more, also read wrongly)
theorem par_jump_3fc68423af40 : JumpDefect [(1, 2), (4, 12)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-dezvoltare-65-2014/anexa-1#text: number in the line
theorem par_jump_131bcef655bf : JumpDefect [(1, 1), (9, 9), (12, 12), (14, 14), (16, 16), (33, 33)]
    [(0, 1, 9), (1, 9, 12), (2, 12, 14), (3, 14, 16), (4, 16, 33)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-economie-114-2002/anexa#text: number in the line
theorem par_jump_b08b98630584 : JumpDefect [(5, 5), (9, 9), (11, 11)]
    [(0, 5, 9), (1, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-economie-123-2003/anexa-1#text: number in the line (+ 3 more, also read wrongly)
theorem par_jump_66adca489d6c : JumpDefect [(6, 6), (17, 17)]
    [(0, 6, 17)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-economie-137-2014/anexa#art:42: number in the line
theorem par_jump_2c173df9fcd3 : JumpDefect [(6, 8), (10, 10)]
    [(2, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-economie-147-2002/anexa#text: number in the line (+ 1 more, also read wrongly)
theorem par_jump_55365d3cea1d : JumpDefect [(5, 5), (9, 9), (11, 13), (15, 18), (21, 21)]
    [(0, 5, 9), (1, 9, 11), (4, 13, 15), (8, 18, 21)] := jumpDefect _ _ (by decide +kernel)
-- oug/2004/134#art:1: number in the line (+ 2 more, also read wrongly)
theorem par_jump_9141cdbf4e5f : JumpDefect [(1, 8), (10, 11)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-economie-182-2002/anexa#text: number in the line (+ 1 more, also read wrongly)
theorem par_jump_86c731655986 : JumpDefect [(1, 1), (6, 6), (17, 17)]
    [(0, 1, 6), (1, 6, 17)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-economie-378-2003/anexa-1#text: number in the line
theorem par_jump_ff2b17a15222 : JumpDefect [(4, 4), (6, 6), (18, 18)]
    [(0, 4, 6), (1, 6, 18)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-economie-51-2002/anexa#text: number in the line
theorem par_jump_b6e1880fd801 : JumpDefect [(9, 16), (18, 18)]
    [(7, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-economie-731-2005/anexa#text: number in the line
theorem par_jump_a64c850ae341 : JumpDefect [(1, 1), (3, 3), (7, 11), (18, 18), (25, 25)]
    [(0, 1, 3), (1, 3, 7), (6, 11, 18), (7, 18, 25)] := jumpDefect _ _ (by decide +kernel)
-- metodologie/educatie/2003/11-21#text: number in the line (+ 2 more, also read wrongly)
theorem par_jump_6669d7a08767 : JumpDefect [(1, 1), (3, 11)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- lege/2010/134#art:520: number in the line
theorem par_jump_ead5122c09e6 : JumpDefect [(1, 5), (7, 12)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-educatie-4785-2003/anexa-2#text: number in the line
theorem par_jump_d00291c5fe59 : JumpDefect [(1, 16), (18, 29)]
    [(15, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- og/2000/85#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_8eee8661b847 : JumpDefect [(1, 13), (15, 15)]
    [(12, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-exporturi-338-2000/anexa#text: number in the line
theorem par_jump_960b3f7a04c1 : JumpDefect [(1, 1), (3, 3), (5, 5), (8, 10), (12, 12), (15, 18), (21, 21), (23, 23)]
    [(0, 1, 3), (1, 3, 5), (2, 5, 8), (5, 10, 12), (6, 12, 15), (10, 18, 21), (11, 21, 23)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-externe-3455-2004/anexa#text: number in the line (+ 1 more, also read wrongly)
theorem par_jump_f64687959fc2 : JumpDefect [(4, 5), (10, 10), (14, 14), (18, 18), (39, 40)]
    [(1, 5, 10), (2, 10, 14), (3, 14, 18), (4, 18, 39)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-finante-1059-2008/anexa#text: number in the line (+ 2 more, also read wrongly)
theorem par_jump_ab8c889485a3 : JumpDefect [(1, 2), (16, 19)]
    [(1, 2, 16)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-finante-126-1998/anexa#art:2: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_66c1921a7e3b : JumpDefect [(1, 2), (7, 15)]
    [(1, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-finante-1397-2002/anexa#text: number in the line (+ 1 more, also read wrongly)
theorem par_jump_65a37d6face5 : JumpDefect [(1, 2), (44, 44)]
    [(1, 2, 44)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-finante-1702-2005/anexa#text: outer and inner list (+ 2 more, also read wrongly)
theorem par_jump_b9c058057bbf : JumpDefect [(1, 6), (13, 13)]
    [(5, 6, 13)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-finante-1939-2006/anexa-1#text: number in the line
theorem par_jump_0dcce510555b : JumpDefect [(1, 1), (5, 10), (12, 13)]
    [(0, 1, 5), (6, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-finante-2509-1998/anexa#text: number in the line
theorem par_jump_e505942c8397 : JumpDefect [(1, 1), (4, 4), (10, 10)]
    [(0, 1, 4), (1, 4, 10)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-finante-332-2000/anexa#text: number in the line
theorem par_jump_6abfe7156342 : JumpDefect [(1, 1), (5, 5), (7, 7), (13, 15), (17, 17)]
    [(0, 1, 5), (1, 5, 7), (2, 7, 13), (5, 15, 17)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-finante-332-2000/anexa#text: another series, number in the line
theorem par_jump_66378f302386 : JumpDefect [(1, 1), (23, 26), (32, 33), (37, 40)]
    [(0, 1, 23), (4, 26, 32), (6, 33, 37)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-finante-40-1997/anexa#text: number in the line
theorem par_jump_8162b515573b : JumpDefect [(21, 21), (25, 26)]
    [(0, 21, 25)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-finante-619-2005/anexa#text: number in the line
theorem par_jump_39d8f5d78237 : JumpDefect [(1, 1), (9, 9), (16, 17)]
    [(0, 1, 9), (1, 9, 16)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-finante-668-2014/anexa#text: number in the line
theorem par_jump_c530f36ba402 : JumpDefect [(1, 1), (3, 3), (5, 8), (10, 12)]
    [(0, 1, 3), (1, 3, 5), (5, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-imm-47-2005/anexa#text: number in the line (+ 2 more, also read wrongly)
theorem par_jump_2f78e82d0e2c : JumpDefect [(1, 3), (6, 9)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- hg/2006/1392#art:1: number in the line (+ 7 more, also read wrongly)
theorem par_jump_c243b5f55421 : JumpDefect [(1, 2), (4, 9)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-interne-182-2004/anexa#art:17: number in the line
theorem par_jump_d1c6f9f82929 : JumpDefect [(6, 8), (13, 13)]
    [(2, 8, 13)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-interne-49-2015/anexa#art:7: number in the line
theorem par_jump_d458228f785f : JumpDefect [(4, 4), (8, 8), (12, 12)]
    [(0, 4, 8), (1, 8, 12)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-interne-777-2004/anexa#text: number in the line
theorem par_jump_b88f7ed59e9f : JumpDefect [(17, 18), (22, 22), (24, 25), (44, 47), (58, 60)]
    [(1, 18, 22), (2, 22, 24), (4, 25, 44), (8, 47, 58)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-mediu-396-1997/anexa#text: broken line (+ 1 more, also read wrongly)
theorem par_jump_2315392baca5 : JumpDefect [(1, 2), (318, 318)]
    [(1, 2, 318)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-mediu-412-2006/anexa#text: number in the line (+ 1 more, also read wrongly)
theorem par_jump_1fd5df3223e6 : JumpDefect [(1, 1), (3, 3), (6, 6), (8, 9)]
    [(0, 1, 3), (1, 3, 6), (2, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-munca-198-2001/anexa#text: number in the line
theorem par_jump_c4a88de2c1cd : JumpDefect [(1, 2), (4, 4), (7, 8), (12, 13), (15, 16), (19, 19), (23, 24), (27, 27)]
    [(1, 2, 4), (2, 4, 7), (4, 8, 12), (6, 13, 15), (8, 16, 19), (9, 19, 23), (11, 24, 27)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-munca-709-2007/anexa-1#art:12: number in the line
theorem par_jump_0cddd48f2958 : JumpDefect [(5, 7), (10, 11), (13, 14)]
    [(2, 7, 10), (4, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-munca-709-2007/anexa-2#text: number in the line
theorem par_jump_0bca164780b3 : JumpDefect [(1, 2), (5, 5), (8, 11)]
    [(1, 2, 5), (2, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-sanatate-194-2015/anexa#art:4: number in the line
theorem par_jump_cd0a66abe039 : JumpDefect [(10, 11), (23, 23), (34, 34)]
    [(1, 11, 23), (2, 23, 34)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-sanatate-385-2006/anexa#text: number in the line
theorem par_jump_f92512471bb3 : JumpDefect [(3, 5), (8, 8), (10, 10), (12, 12)]
    [(2, 5, 8), (3, 8, 10), (4, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-sanatate-65-2002/anexa#text: number in the line
theorem par_jump_97f8ec80497f : JumpDefect [(7, 7), (11, 11), (13, 13), (19, 19), (22, 23)]
    [(0, 7, 11), (1, 11, 13), (2, 13, 19), (3, 19, 22)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-transporturi-332-2009/anexa#text: number in the line
theorem par_jump_6fc0df3a81ef : JumpDefect [(5, 5), (7, 8)]
    [(0, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-transporturi-46-1998/anexa#sec:40: broken line
theorem par_jump_f274d2769e30 : JumpDefect [(1, 1), (47, 47)]
    [(0, 1, 47)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-transporturi-46-1998/anexa#sec:40: broken line
theorem par_jump_5692225a8e04 : JumpDefect [(1, 1), (49, 49)]
    [(0, 1, 49)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-transporturi-577-2006/anexa#art:68: two lists
theorem par_jump_0b3965458d6a : JumpDefect [(1, 4), (6, 15)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- hg/2011/115#art:6: number in the line (+ 3 more, also read wrongly)
theorem par_jump_3d7585eafc8f : JumpDefect [(1, 6), (8, 11)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- anexa/ordin-vama-6357-2006/anexa#pre: number in the line
theorem par_jump_2f6bbaa1b0b2 : JumpDefect [(1, 1), (3, 5), (7, 11), (14, 16), (20, 20), (26, 27), (38, 38), (40, 41), (44, 46), (48, 48), (50, 50), (52, 56), (58, 65), (67, 67), (69, 75), (77, 80), (82, 83), (85, 92), (94, 96), (98, 101), (103, 104), (106, 106), (108, 110), (113, 114), (116, 116), (118, 120), (123, 123), (125, 126), (128, 132), (134, 134)]
    [(0, 1, 3), (3, 5, 7), (8, 11, 14), (11, 16, 20), (12, 20, 26), (14, 27, 38), (15, 38, 40), (17, 41, 44), (20, 46, 48), (21, 48, 50), (22, 50, 52), (27, 56, 58), (35, 65, 67), (36, 67, 69), (43, 75, 77), (47, 80, 82), (49, 83, 85), (57, 92, 94), (60, 96, 98), (64, 101, 103), (66, 104, 106), (67, 106, 108), (70, 110, 113), (72, 114, 116), (73, 116, 118), (76, 120, 123), (77, 123, 125), (79, 126, 128), (84, 132, 134)] := jumpDefect _ _ (by decide +kernel)
-- circulara/bnr/2001/26#text: number in the line
theorem par_jump_7a98e4adf29c : JumpDefect [(5, 5), (7, 7), (10, 10), (12, 12), (14, 14), (16, 18), (20, 23), (25, 25)]
    [(0, 5, 7), (1, 7, 10), (2, 10, 12), (3, 12, 14), (4, 14, 16), (7, 18, 20), (11, 23, 25)] := jumpDefect _ _ (by decide +kernel)
-- circulara/bnr/2003/22#art:1: number in the line (+ 2 more, also read wrongly)
theorem par_jump_b920a923ffd8 : JumpDefect [(2, 3), (7, 8)]
    [(1, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- criterii/guvern/2012/01-25#text: outer and inner list
theorem par_jump_66663af2c23e : JumpDefect [(1, 3), (11, 15)]
    [(2, 3, 11)] := jumpDefect _ _ (by decide +kernel)
-- criterii/guvern/2012/01-25#text: outer and inner list
theorem par_jump_f22be28718dc : JumpDefect [(1, 4), (16, 17)]
    [(3, 4, 16)] := jumpDefect _ _ (by decide +kernel)
-- criterii/munca/2016/09-14#text: number in the line, outer and inner list (+ 2 more, also read wrongly)
theorem par_jump_5880be2f7bc1 : JumpDefect [(1, 1), (3, 5), (7, 9)]
    [(0, 1, 3), (3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- decizie/ancom/2009/891#art:1: number in the line
theorem par_jump_7551d20d0b17 : JumpDefect [(2, 13), (15, 15)]
    [(11, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- decizie/ancom/2009/955#art:1: number in the line
theorem par_jump_0cfa028f24e7 : JumpDefect [(2, 7), (14, 15)]
    [(5, 7, 14)] := jumpDefect _ _ (by decide +kernel)
-- decizie/ancom/2011/1813#art:1: number in the line
theorem par_jump_54c6178566d8 : JumpDefect [(1, 3), (5, 12), (14, 20)]
    [(2, 3, 5), (10, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- decizie/ancom/2013/639#art:1: number in the line
theorem par_jump_885ce7a7c2c0 : JumpDefect [(1, 7), (9, 16)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- decizie/ancom/2015/344#text: number in the line
theorem par_jump_dd113577faa5 : JumpDefect [(2, 2), (8, 8), (21, 21), (28, 28)]
    [(0, 2, 8), (1, 8, 21), (2, 21, 28)] := jumpDefect _ _ (by decide +kernel)
-- decizie/ancom/2024/147#art:4: number in the line
theorem par_jump_8be4a7f11187 : JumpDefect [(1, 24), (26, 30)]
    [(23, 24, 26)] := jumpDefect _ _ (by decide +kernel)
-- decizie/anrgn/2002/249#art:1: number in the line
theorem par_jump_dc8d226f27c6 : JumpDefect [(4, 4), (6, 9), (11, 11)]
    [(0, 4, 6), (4, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- decizie/cna/2000/283#art:2: number in the line
theorem par_jump_e2e2ebfba2d4 : JumpDefect [(1, 2), (6, 6), (8, 8), (10, 11), (14, 15)]
    [(1, 2, 6), (2, 6, 8), (3, 8, 10), (5, 11, 14)] := jumpDefect _ _ (by decide +kernel)
-- decizie/cna/2002/19#art:unic: number in the line
theorem par_jump_413c32837250 : JumpDefect [(2, 2), (12, 12)]
    [(0, 2, 12)] := jumpDefect _ _ (by decide +kernel)
-- decizie/cna/2002/56#art:unic: number in the line
theorem par_jump_568121739398 : JumpDefect [(1, 3), (6, 6), (10, 10), (12, 16)]
    [(2, 3, 6), (3, 6, 10), (4, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- decret/1949/429#art:5: number in the line (+ 6 more, also read wrongly)
theorem par_jump_5cd6718361c8 : JumpDefect [(1, 7), (9, 9)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- decret/1960/378#art:1: number in the line
theorem par_jump_b449d91843df : JumpDefect [(1, 5), (7, 11)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- decret/1960/378#art:3: number in the line
theorem par_jump_05c52797effc : JumpDefect [(1, 1), (6, 9), (11, 15), (18, 18), (21, 21), (23, 23)]
    [(0, 1, 6), (4, 9, 11), (9, 15, 18), (10, 18, 21), (11, 21, 23)] := jumpDefect _ _ (by decide +kernel)
-- decret/1972/386#art:1: number in the line
theorem par_jump_1ecfea05ad65 : JumpDefect [(1, 8), (10, 21)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- decret/1973/590#art:1: number in the line
theorem par_jump_4238a5c37fb4 : JumpDefect [(1, 19), (21, 27)]
    [(18, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- decret/1988/35#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_083ce1614497 : JumpDefect [(1, 3), (6, 7), (9, 11)]
    [(2, 3, 6), (4, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- hg/1991/448#art:14: number in the line
theorem par_jump_065ec994529f : JumpDefect [(1, 10), (12, 26)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- hg/1991/789#art:1: number in the line (+ 2 more, also read wrongly)
theorem par_jump_a8c1d439546c : JumpDefect [(1, 9), (11, 24)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- hg/1992/528#art:1: number in the line
theorem par_jump_ccca7921f5b9 : JumpDefect [(1, 3), (5, 8), (10, 12), (14, 15), (17, 17)]
    [(2, 3, 5), (6, 8, 10), (9, 12, 14), (11, 15, 17)] := jumpDefect _ _ (by decide +kernel)
-- hg/1993/335#art:1: number in the line
theorem par_jump_4b1fb0968db4 : JumpDefect [(1, 2), (4, 9), (11, 11)]
    [(1, 2, 4), (7, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- hg/1993/336#art:1: number in the line
theorem par_jump_8287d0589ae3 : JumpDefect [(1, 1), (3, 24)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- hg/1993/491#art:1: number in the line
theorem par_jump_2c727c62d20e : JumpDefect [(1, 6), (8, 13), (15, 20)]
    [(5, 6, 8), (11, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- hg/1995/296#art:1: number in the line
theorem par_jump_f49ce16570ad : JumpDefect [(1, 8), (10, 14), (16, 20)]
    [(7, 8, 10), (12, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- hg/1995/761#art:2: number in the line
theorem par_jump_10485bb409e1 : JumpDefect [(1, 1), (3, 10), (12, 14)]
    [(0, 1, 3), (8, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- hg/1997/417#art:2: number in the line
theorem par_jump_01895947e94c : JumpDefect [(1, 4), (6, 7), (9, 13)]
    [(3, 4, 6), (5, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- hg/1998/361#art:1: number in the line
theorem par_jump_431c465441d9 : JumpDefect [(1, 19), (21, 35)]
    [(18, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- hg/1998/487#art:1: number in the line
theorem par_jump_79c3d6f5d798 : JumpDefect [(1, 11), (13, 15), (17, 17), (19, 19)]
    [(10, 11, 13), (13, 15, 17), (14, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- hg/1999/160#art:1: number in the line
theorem par_jump_ec15ae392fd7 : JumpDefect [(1, 5), (7, 9), (11, 22), (24, 52)]
    [(4, 5, 7), (7, 9, 11), (19, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- hg/1999/6#art:2: number in the line
theorem par_jump_f587c9e96878 : JumpDefect [(1, 22), (24, 43)]
    [(21, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- hg/1999/905#art:1: not an item number
theorem par_jump_87fc87f85b68 : JumpDefect [(1, 1), (500, 500)]
    [(0, 1, 500)] := jumpDefect _ _ (by decide +kernel)
-- hg/2000/1091#art:1: number in the line
theorem par_jump_c3556ba44747 : JumpDefect [(1, 5), (7, 11), (13, 16)]
    [(4, 5, 7), (9, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- hg/2000/1332#art:2: number in the line
theorem par_jump_0f6888043868 : JumpDefect [(1, 17), (19, 40)]
    [(16, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- hg/2000/1352#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_6b9e74241aea : JumpDefect [(1, 1), (3, 4), (6, 7)]
    [(0, 1, 3), (2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- hg/2000/568#art:1: number in the line
theorem par_jump_d84934819345 : JumpDefect [(1, 16), (18, 27)]
    [(15, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- hg/2001/260#art:3: number in the line
theorem par_jump_8db4701463b8 : JumpDefect [(1, 1), (3, 6), (8, 11), (13, 16)]
    [(0, 1, 3), (4, 6, 8), (8, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- hg/2001/287#art:1: number in the line (+ 2 more, also read wrongly)
theorem par_jump_50cab737c44b : JumpDefect [(1, 3), (5, 13)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- hg/2001/307#art:1: items between
theorem par_jump_351aef33d7c6 : JumpDefect [(1, 2), (15, 15), (17, 17), (19, 19), (26, 26), (28, 28), (30, 32)]
    [(1, 2, 15), (2, 15, 17), (3, 17, 19), (4, 19, 26), (5, 26, 28), (6, 28, 30)] := jumpDefect _ _ (by decide +kernel)
-- hg/2001/443#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_bfcc55c47c78 : JumpDefect [(1, 6), (8, 18)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- hg/2002/1248#art:1: number in the line
theorem par_jump_5c3e0331d133 : JumpDefect [(1, 17), (19, 25), (27, 36)]
    [(16, 17, 19), (23, 25, 27)] := jumpDefect _ _ (by decide +kernel)
-- hg/2002/1396#art:1: number in the line
theorem par_jump_b798ce7c60a7 : JumpDefect [(1, 1), (3, 3), (5, 8)]
    [(0, 1, 3), (1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- hg/2002/808#art:1: number in the line
theorem par_jump_eb1e73593860 : JumpDefect [(1, 4), (6, 20), (22, 22), (24, 36), (38, 40)]
    [(3, 4, 6), (18, 20, 22), (19, 22, 24), (32, 36, 38)] := jumpDefect _ _ (by decide +kernel)
-- hg/2003/1386#art:1: number in the line
theorem par_jump_3a605f860578 : JumpDefect [(1, 24), (26, 30), (32, 36)]
    [(23, 24, 26), (28, 30, 32)] := jumpDefect _ _ (by decide +kernel)
-- hg/2003/1480#art:1: outer and inner list
theorem par_jump_6a39abe5cdcd : JumpDefect [(1, 2), (8, 24)]
    [(1, 2, 8)] := jumpDefect _ _ (by decide +kernel)
-- hg/2003/149#art:1: number in the line (+ 2 more, also read wrongly)
theorem par_jump_0f2c9ab865fb : JumpDefect [(1, 2), (4, 10)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- hg/2003/1536#art:1: outer and inner list
theorem par_jump_99b7bc16014d : JumpDefect [(1, 3), (18, 30)]
    [(2, 3, 18)] := jumpDefect _ _ (by decide +kernel)
-- hg/2003/1600#art:1: outer and inner list, number in the line
theorem par_jump_d2f5b64d83ae : JumpDefect [(1, 3), (5, 5), (7, 15), (17, 36)]
    [(2, 3, 5), (3, 5, 7), (12, 15, 17)] := jumpDefect _ _ (by decide +kernel)
-- hg/2003/348#art:2: items between
theorem par_jump_f899c0b26047 : JumpDefect [(1, 1), (4, 19)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
-- hg/2003/464#art:1: number in the line
theorem par_jump_28e5aac9b4bc : JumpDefect [(1, 6), (8, 8), (10, 11), (13, 13)]
    [(5, 6, 8), (6, 8, 10), (8, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- hg/2003/561#art:1: number in the line
theorem par_jump_bb1224980f96 : JumpDefect [(1, 13), (15, 35)]
    [(12, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- hg/2003/684#art:1: number in the line
theorem par_jump_a5402e1f3885 : JumpDefect [(1, 2), (4, 12), (14, 14), (16, 19)]
    [(1, 2, 4), (10, 12, 14), (11, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- hg/2003/738#art:4: number in the line
theorem par_jump_8fbaccd7e94a : JumpDefect [(1, 45), (47, 55)]
    [(44, 45, 47)] := jumpDefect _ _ (by decide +kernel)
-- hg/2004/1405#art:26: number in the line
theorem par_jump_fac8fc4725d1 : JumpDefect [(1, 5), (7, 26)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- hg/2004/1829#art:1: number in the line
theorem par_jump_b9bce12b6596 : JumpDefect [(1, 2), (4, 4), (6, 7), (9, 11), (13, 16)]
    [(1, 2, 4), (2, 4, 6), (4, 7, 9), (7, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- hg/2004/1975#art:1: number in the line
theorem par_jump_f3f06a374eb8 : JumpDefect [(1, 37), (39, 79)]
    [(36, 37, 39)] := jumpDefect _ _ (by decide +kernel)
-- hg/2004/2175#art:1: outer and inner list
theorem par_jump_ceb1d6c3e5b0 : JumpDefect [(1, 6), (9, 15)]
    [(5, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- hg/2004/60#art:1: items between
theorem par_jump_6e437732d58c : JumpDefect [(1, 3), (25, 25)]
    [(2, 3, 25)] := jumpDefect _ _ (by decide +kernel)
-- hg/2004/932#art:1: number in the line
theorem par_jump_c4619e537496 : JumpDefect [(1, 12), (14, 17)]
    [(11, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- hg/2004/934#art:1: number in the line
theorem par_jump_1cb30675b50a : JumpDefect [(1, 6), (8, 8), (10, 22), (24, 28), (30, 31), (33, 39), (41, 51)]
    [(5, 6, 8), (6, 8, 10), (19, 22, 24), (24, 28, 30), (26, 31, 33), (33, 39, 41)] := jumpDefect _ _ (by decide +kernel)
-- hg/2004/937#art:1: number in the line
theorem par_jump_4f33222273ac : JumpDefect [(1, 16), (18, 22), (24, 24), (26, 26), (28, 29), (31, 41), (43, 53), (56, 73)]
    [(15, 16, 18), (20, 22, 24), (21, 24, 26), (22, 26, 28), (24, 29, 31), (35, 41, 43), (46, 53, 56)] := jumpDefect _ _ (by decide +kernel)
-- hg/2004/972#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_5a00af5257a4 : JumpDefect [(1, 6), (13, 14)]
    [(5, 6, 13)] := jumpDefect _ _ (by decide +kernel)
-- hg/2005/1323#art:1: number in the line
theorem par_jump_b61368d9988f : JumpDefect [(1, 1), (3, 25)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- hg/2005/1323#art:1: outer and inner list
theorem par_jump_526b67ecf1c2 : JumpDefect [(1, 1), (26, 35)]
    [(0, 1, 26)] := jumpDefect _ _ (by decide +kernel)
-- hg/2005/173#art:1: items between (+ 1 more, also read wrongly)
theorem par_jump_0b9432bde3cd : JumpDefect [(3, 3), (7, 10)]
    [(0, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- hg/2005/182#art:8: number in the line
theorem par_jump_7516907d0a70 : JumpDefect [(1, 4), (7, 13)]
    [(3, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- hg/2005/1860#art:1: number in the line
theorem par_jump_acfb1df1d114 : JumpDefect [(1, 4), (6, 7), (9, 25), (27, 30), (32, 32)]
    [(3, 4, 6), (5, 7, 9), (22, 25, 27), (26, 30, 32)] := jumpDefect _ _ (by decide +kernel)
-- hg/2005/352#art:1: outer and inner list
theorem par_jump_87797a425bf7 : JumpDefect [(1, 23), (33, 35)]
    [(22, 23, 33)] := jumpDefect _ _ (by decide +kernel)
-- hg/2005/461#art:1: number in the line
theorem par_jump_d742da8141ff : JumpDefect [(1, 3), (5, 7), (9, 10), (12, 13)]
    [(2, 3, 5), (5, 7, 9), (7, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- hg/2005/796#art:1: outer and inner list
theorem par_jump_cd97378278a7 : JumpDefect [(1, 6), (9, 36)]
    [(5, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- hg/2005/84#art:1: number in the line
theorem par_jump_abba0d432db8 : JumpDefect [(1, 1), (3, 5), (7, 9), (11, 11), (13, 18), (27, 28)]
    [(0, 1, 3), (3, 5, 7), (6, 9, 11), (7, 11, 13), (13, 18, 27)] := jumpDefect _ _ (by decide +kernel)
-- hg/2005/84#art:1: outer and inner list
theorem par_jump_9e785cd7bee4 : JumpDefect [(1, 4), (29, 29)]
    [(3, 4, 29)] := jumpDefect _ _ (by decide +kernel)
-- hg/2005/84#art:1: outer and inner list, number in the line
theorem par_jump_667821303542 : JumpDefect [(1, 1), (31, 31), (33, 33)]
    [(0, 1, 31), (1, 31, 33)] := jumpDefect _ _ (by decide +kernel)
-- hg/2006/1139#art:1: outer and inner list
theorem par_jump_49f2d00c3d18 : JumpDefect [(1, 4), (38, 38)]
    [(3, 4, 38)] := jumpDefect _ _ (by decide +kernel)
-- hg/2006/136#art:1: broken line
theorem par_jump_34f5ef493d6e : JumpDefect [(1, 1), (22, 23)]
    [(0, 1, 22)] := jumpDefect _ _ (by decide +kernel)
-- hg/2006/1872#art:1: number in the line (+ 3 more, also read wrongly)
theorem par_jump_0ccc73719f4c : JumpDefect [(1, 7), (9, 11)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- hg/2006/262#art:1: number in the line
theorem par_jump_713766512690 : JumpDefect [(1, 3), (5, 5), (12, 12)]
    [(2, 3, 5), (3, 5, 12)] := jumpDefect _ _ (by decide +kernel)
-- hg/2006/53#art:1: number in the line
theorem par_jump_a1b5fc60dd98 : JumpDefect [(1, 1), (5, 6), (8, 9)]
    [(0, 1, 5), (2, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- hg/2006/896#art:1: number in the line
theorem par_jump_6e1fe95d793e : JumpDefect [(1, 3), (5, 20), (22, 39), (41, 42)]
    [(2, 3, 5), (18, 20, 22), (36, 39, 41)] := jumpDefect _ _ (by decide +kernel)
-- hg/2007/1206#art:1: items between
theorem par_jump_26b14d13d2d6 : JumpDefect [(1, 4), (31, 35), (39, 39)]
    [(3, 4, 31), (8, 35, 39)] := jumpDefect _ _ (by decide +kernel)
-- hg/2007/1579#art:1: outer and inner list
theorem par_jump_2e85aeb3db7e : JumpDefect [(1, 6), (24, 25)]
    [(5, 6, 24)] := jumpDefect _ _ (by decide +kernel)
-- hg/2007/1579#art:1: outer and inner list
theorem par_jump_4cd66fda0939 : JumpDefect [(1, 4), (26, 29)]
    [(3, 4, 26)] := jumpDefect _ _ (by decide +kernel)
-- hg/2007/1579#art:1: outer and inner list
theorem par_jump_b7a9e4875a55 : JumpDefect [(1, 8), (30, 35)]
    [(7, 8, 30)] := jumpDefect _ _ (by decide +kernel)
-- hg/2007/1579#art:1: outer and inner list
theorem par_jump_4858bfed26fc : JumpDefect [(1, 2), (37, 43)]
    [(1, 2, 37)] := jumpDefect _ _ (by decide +kernel)
-- hg/2007/1579#art:1: outer and inner list
theorem par_jump_1d714608c9e6 : JumpDefect [(1, 2), (44, 45)]
    [(1, 2, 44)] := jumpDefect _ _ (by decide +kernel)
-- hg/2007/1579#art:1: outer and inner list
theorem par_jump_d70734141822 : JumpDefect [(1, 3), (46, 47)]
    [(2, 3, 46)] := jumpDefect _ _ (by decide +kernel)
-- hg/2007/1579#art:1: outer and inner list, number in the line
theorem par_jump_f70a0a82a9d7 : JumpDefect [(1, 2), (8, 8), (10, 15)]
    [(1, 2, 8), (2, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- hg/2007/252#art:1: number in the line
theorem par_jump_b6a096415b39 : JumpDefect [(1, 7), (10, 11)]
    [(6, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- hg/2007/332#art:2: outer and inner list
theorem par_jump_08c2e4fd8e6f : JumpDefect [(1, 7), (24, 25)]
    [(6, 7, 24)] := jumpDefect _ _ (by decide +kernel)
-- hg/2007/597#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_e889cfdea25b : JumpDefect [(1, 3), (6, 13)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- hg/2007/760#art:1: number in the line
theorem par_jump_2ae2ee497438 : JumpDefect [(1, 5), (7, 8), (10, 19), (21, 22)]
    [(4, 5, 7), (6, 8, 10), (16, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- hg/2007/980#art:1: number in the line
theorem par_jump_d608c5e9378d : JumpDefect [(1, 1), (9, 9), (35, 37), (46, 46)]
    [(0, 1, 9), (1, 9, 35), (4, 37, 46)] := jumpDefect _ _ (by decide +kernel)
-- hg/2008/141#art:1: outer and inner list
theorem par_jump_09f835d939b9 : JumpDefect [(1, 11), (88, 97)]
    [(10, 11, 88)] := jumpDefect _ _ (by decide +kernel)
-- hg/2008/1443#art:1: outer and inner list
theorem par_jump_4a854a1c7229 : JumpDefect [(1, 2), (5, 44)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- hg/2008/1551#art:1: number in the line
theorem par_jump_fc3d73b26d0e : JumpDefect [(1, 2), (4, 4), (6, 6), (9, 11)]
    [(1, 2, 4), (2, 4, 6), (3, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- hg/2008/1618#art:1: outer and inner list, number in the line
theorem par_jump_2ac05aa55db4 : JumpDefect [(1, 2), (14, 38), (40, 45)]
    [(1, 2, 14), (26, 38, 40)] := jumpDefect _ _ (by decide +kernel)
-- hg/2008/347#art:1: number in the line
theorem par_jump_bd8d1f296206 : JumpDefect [(1, 2), (5, 10), (12, 13)]
    [(1, 2, 5), (7, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- hg/2008/491#art:1: number in the line
theorem par_jump_73c844139413 : JumpDefect [(1, 1), (3, 4), (7, 10)]
    [(0, 1, 3), (2, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- hg/2008/79#art:1: number in the line
theorem par_jump_9482a09b2ec0 : JumpDefect [(1, 3), (5, 9), (11, 11), (13, 20), (22, 22)]
    [(2, 3, 5), (7, 9, 11), (8, 11, 13), (16, 20, 22)] := jumpDefect _ _ (by decide +kernel)
-- hg/2008/805#art:1: number in the line
theorem par_jump_64702f074757 : JumpDefect [(1, 3), (5, 7), (9, 12)]
    [(2, 3, 5), (5, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- hg/2008/806#art:1: outer and inner list
theorem par_jump_599455dc4607 : JumpDefect [(1, 2), (5, 15)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- hg/2008/893#art:1: number in the line (+ 4 more, also read wrongly)
theorem par_jump_78d1a160a36e : JumpDefect [(1, 1), (3, 12)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- hg/2008/896#art:1: number in the line
theorem par_jump_68576e83a8c5 : JumpDefect [(1, 15), (17, 17)]
    [(14, 15, 17)] := jumpDefect _ _ (by decide +kernel)
-- hg/2008/898#art:107: number in the line
theorem par_jump_d51c3cbe9134 : JumpDefect [(1, 10), (12, 28)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- hg/2009/1554#art:1: outer and inner list
theorem par_jump_49171666aa7e : JumpDefect [(1, 1), (25, 40)]
    [(0, 1, 25)] := jumpDefect _ _ (by decide +kernel)
-- hg/2009/353#art:1: number in the line
theorem par_jump_fc6475c3e770 : JumpDefect [(1, 1), (3, 8), (10, 12)]
    [(0, 1, 3), (6, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- hg/2009/366#art:1: outer and inner list
theorem par_jump_cbdfc7ae87f9 : JumpDefect [(1, 2), (50, 69)]
    [(1, 2, 50)] := jumpDefect _ _ (by decide +kernel)
-- hg/2009/370#art:1: number in the line
theorem par_jump_390caf859047 : JumpDefect [(1, 6), (8, 8), (10, 10), (12, 13)]
    [(5, 6, 8), (6, 8, 10), (7, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- hg/2009/5#art:1: number in the line
theorem par_jump_9572043911cb : JumpDefect [(1, 1), (6, 8), (10, 10)]
    [(0, 1, 6), (3, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- hg/2009/534#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_295bd42d0d6b : JumpDefect [(1, 1), (29, 29)]
    [(0, 1, 29)] := jumpDefect _ _ (by decide +kernel)
-- hg/2009/552#art:1: number in the line
theorem par_jump_5f3dfdb43942 : JumpDefect [(13, 13), (15, 16)]
    [(0, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- hg/2009/834#art:1: number in the line
theorem par_jump_5558b5117f81 : JumpDefect [(1, 16), (19, 19), (24, 28), (30, 30), (32, 37), (39, 39), (41, 46), (48, 63), (66, 67)]
    [(15, 16, 19), (16, 19, 24), (21, 28, 30), (22, 30, 32), (28, 37, 39), (29, 39, 41), (35, 46, 48), (51, 63, 66)] := jumpDefect _ _ (by decide +kernel)
-- hg/2009/922#art:1: number in the line, outer and inner list
theorem par_jump_c71c62f02882 : JumpDefect [(1, 1), (3, 5), (10, 14)]
    [(0, 1, 3), (3, 5, 10)] := jumpDefect _ _ (by decide +kernel)
-- hg/2010/1052#art:1: outer and inner list
theorem par_jump_2951f5a62db7 : JumpDefect [(1, 1), (26, 28)]
    [(0, 1, 26)] := jumpDefect _ _ (by decide +kernel)
-- hg/2010/1052#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_25744fd97979 : JumpDefect [(1, 1), (29, 30)]
    [(0, 1, 29)] := jumpDefect _ _ (by decide +kernel)
-- hg/2010/1054#art:1: outer and inner list, number in the line
theorem par_jump_7b661d0ae2e9 : JumpDefect [(1, 2), (8, 9), (11, 11)]
    [(1, 2, 8), (3, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- hg/2010/1113#art:1: number in the line
theorem par_jump_90032f4f0134 : JumpDefect [(1, 3), (5, 30), (32, 35), (37, 57), (59, 61), (63, 115)]
    [(2, 3, 5), (28, 30, 32), (32, 35, 37), (53, 57, 59), (56, 61, 63)] := jumpDefect _ _ (by decide +kernel)
-- hg/2010/1139#art:6: number in the line
theorem par_jump_9bf56c53e3e8 : JumpDefect [(1, 2), (7, 10), (12, 12)]
    [(1, 2, 7), (5, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- hg/2010/324#art:1: number in the line
theorem par_jump_714aa840c311 : JumpDefect [(1, 2), (4, 6), (8, 9), (12, 12)]
    [(1, 2, 4), (4, 6, 8), (6, 9, 12)] := jumpDefect _ _ (by decide +kernel)
-- hg/2010/427#art:1: number in the line (+ 2 more, also read wrongly)
theorem par_jump_361dfeb035da : JumpDefect [(1, 1), (3, 14)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- hg/2010/631#art:1: number in the line
theorem par_jump_d1b210e8df96 : JumpDefect [(1, 9), (11, 69)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- hg/2010/768#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_994434f9d3ba : JumpDefect [(1, 2), (6, 11)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- hg/2010/775#art:1: number in the line (+ 4 more, also read wrongly)
theorem par_jump_f832d1e96b0a : JumpDefect [(1, 12), (14, 14)]
    [(11, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- hg/2010/791#art:1: outer and inner list
theorem par_jump_15e001d26df4 : JumpDefect [(1, 4), (19, 21)]
    [(3, 4, 19)] := jumpDefect _ _ (by decide +kernel)
-- hg/2011/1032#art:1: number in the line
theorem par_jump_0df74c82e6fb : JumpDefect [(1, 32), (34, 63)]
    [(31, 32, 34)] := jumpDefect _ _ (by decide +kernel)
-- hg/2011/150#art:1: number in the line
theorem par_jump_1e118a7f40eb : JumpDefect [(1, 1), (3, 3), (5, 5), (7, 11), (14, 14), (16, 16)]
    [(0, 1, 3), (1, 3, 5), (2, 5, 7), (7, 11, 14), (8, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- hg/2011/150#art:1: number in the line
theorem par_jump_76c3bf6108ba : JumpDefect [(1, 12), (14, 15)]
    [(11, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- hg/2011/150#art:1: number in the line
theorem par_jump_025e9afaa262 : JumpDefect [(1, 4), (6, 9), (11, 23), (25, 27), (29, 30)]
    [(3, 4, 6), (7, 9, 11), (20, 23, 25), (23, 27, 29)] := jumpDefect _ _ (by decide +kernel)
-- hg/2011/219#art:1: number in the line
theorem par_jump_de1141a1873b : JumpDefect [(1, 3), (5, 9), (11, 11), (13, 13)]
    [(2, 3, 5), (7, 9, 11), (8, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- hg/2011/295#art:1: number in the line
theorem par_jump_36b177676caf : JumpDefect [(1, 1), (7, 7), (9, 9), (24, 25), (29, 29), (33, 33), (37, 37)]
    [(0, 1, 7), (1, 7, 9), (2, 9, 24), (4, 25, 29), (5, 29, 33), (6, 33, 37)] := jumpDefect _ _ (by decide +kernel)
-- hg/2011/362#art:1: number in the line
theorem par_jump_54168b922a41 : JumpDefect [(1, 2), (5, 46)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- hg/2011/432#art:1: number in the line
theorem par_jump_978b7b671663 : JumpDefect [(1, 3), (5, 8), (10, 10)]
    [(2, 3, 5), (6, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- hg/2011/543#art:1: outer and inner list
theorem par_jump_a0d5aa53fbc0 : JumpDefect [(1, 1), (6, 76)]
    [(0, 1, 6)] := jumpDefect _ _ (by decide +kernel)
-- hg/2011/590#art:1: number in the line
theorem par_jump_52c663a2be8c : JumpDefect [(1, 2), (5, 12)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- hg/2011/596#art:1: outer and inner list
theorem par_jump_92c9827fe0fc : JumpDefect [(1, 13), (45, 50)]
    [(12, 13, 45)] := jumpDefect _ _ (by decide +kernel)
-- hg/2011/69#art:1: outer and inner list
theorem par_jump_bb4dc2c07d62 : JumpDefect [(1, 2), (10, 22)]
    [(1, 2, 10)] := jumpDefect _ _ (by decide +kernel)
-- hg/2011/79#art:1: number in the line
theorem par_jump_fe687fe12457 : JumpDefect [(1, 4), (7, 7), (9, 12), (14, 14)]
    [(3, 4, 7), (4, 7, 9), (8, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- hg/2011/823#art:1: outer and inner list
theorem par_jump_de4274bd80ca : JumpDefect [(1, 14), (36, 38)]
    [(13, 14, 36)] := jumpDefect _ _ (by decide +kernel)
-- hg/2011/864#art:1: number in the line
theorem par_jump_625ef638f0d9 : JumpDefect [(1, 1), (3, 4), (6, 8)]
    [(0, 1, 3), (2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- hg/2011/87#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_67f5e7fa0add : JumpDefect [(1, 8), (10, 36)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- hg/2012/1106#art:1: number in the line
theorem par_jump_011bc554549c : JumpDefect [(1, 6), (10, 17), (19, 28), (31, 32), (34, 35), (37, 39), (41, 47)]
    [(5, 6, 10), (13, 17, 19), (23, 28, 31), (25, 32, 34), (27, 35, 37), (30, 39, 41)] := jumpDefect _ _ (by decide +kernel)
-- hg/2012/251#art:2: items between
theorem par_jump_164719695caf : JumpDefect [(1, 4), (26, 26)]
    [(3, 4, 26)] := jumpDefect _ _ (by decide +kernel)
-- hg/2012/302#art:1: number in the line
theorem par_jump_ec05954300d8 : JumpDefect [(1, 1), (4, 5), (8, 10)]
    [(0, 1, 4), (2, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- hg/2012/50#art:1: outer and inner list
theorem par_jump_9781102a2d8a : JumpDefect [(1, 1), (6, 11)]
    [(0, 1, 6)] := jumpDefect _ _ (by decide +kernel)
-- hg/2012/50#art:1: not an item number (+ 2 more, also read wrongly)
theorem par_jump_bb3a5435c909 : JumpDefect [(1, 2), (66, 66)]
    [(1, 2, 66)] := jumpDefect _ _ (by decide +kernel)
-- hg/2012/670#art:1: outer and inner list
theorem par_jump_1f6c118f921b : JumpDefect [(1, 8), (14, 19)]
    [(7, 8, 14)] := jumpDefect _ _ (by decide +kernel)
-- hg/2012/679#art:1: outer and inner list
theorem par_jump_c57ce581a900 : JumpDefect [(1, 3), (15, 16)]
    [(2, 3, 15)] := jumpDefect _ _ (by decide +kernel)
-- hg/2012/69#art:4: number in the line
theorem par_jump_75c388f7ea49 : JumpDefect [(1, 29), (31, 67)]
    [(28, 29, 31)] := jumpDefect _ _ (by decide +kernel)
-- hg/2012/69#art:5: number in the line (+ 1 more, also read wrongly)
theorem par_jump_cbbb50dbe455 : JumpDefect [(1, 9), (11, 28)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- hg/2012/726#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_d8908b39938b : JumpDefect [(1, 10), (12, 13)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- hg/2012/753#art:1: number in the line
theorem par_jump_f84add9574d6 : JumpDefect [(1, 2), (4, 15)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- hg/2013/1087#art:1: outer and inner list
theorem par_jump_6e31958b3eb5 : JumpDefect [(1, 5), (9, 26)]
    [(4, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- hg/2013/1087#art:1: outer and inner list
theorem par_jump_116ab892fb7a : JumpDefect [(1, 6), (27, 27)]
    [(5, 6, 27)] := jumpDefect _ _ (by decide +kernel)
-- hg/2013/1087#art:1: outer and inner list
theorem par_jump_ba67b76404a3 : JumpDefect [(1, 5), (28, 30)]
    [(4, 5, 28)] := jumpDefect _ _ (by decide +kernel)
-- hg/2013/84#art:1: outer and inner list
theorem par_jump_5f7afa95d596 : JumpDefect [(1, 2), (13, 32)]
    [(1, 2, 13)] := jumpDefect _ _ (by decide +kernel)
-- hg/2013/848#art:1: number in the line
theorem par_jump_319743d498eb : JumpDefect [(1, 3), (5, 9), (11, 12), (14, 14), (16, 16), (18, 20), (22, 25)]
    [(2, 3, 5), (7, 9, 11), (9, 12, 14), (10, 14, 16), (11, 16, 18), (14, 20, 22)] := jumpDefect _ _ (by decide +kernel)
-- hg/2013/877#art:1: number in the line
theorem par_jump_8facec27006b : JumpDefect [(1, 5), (7, 8), (11, 17)]
    [(4, 5, 7), (6, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- hg/2014/1073#art:1: number in the line
theorem par_jump_c9cdb874469f : JumpDefect [(1, 16), (18, 22)]
    [(15, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- hg/2014/784#art:1: number in the line
theorem par_jump_8121b59e80ed : JumpDefect [(1, 5), (7, 10), (12, 16), (18, 18)]
    [(4, 5, 7), (8, 10, 12), (13, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- hg/2014/906#art:1: outer and inner list
theorem par_jump_a6f260a1b04a : JumpDefect [(1, 1), (5, 18)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
-- hg/2014/951#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_42d33b89864e : JumpDefect [(1, 6), (8, 13)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- hg/2015/275#art:1: number in the line, outer and inner list
theorem par_jump_38bbb294acd0 : JumpDefect [(1, 1), (3, 3), (5, 5), (11, 14)]
    [(0, 1, 3), (1, 3, 5), (2, 5, 11)] := jumpDefect _ _ (by decide +kernel)
-- hg/2015/367#art:1: outer and inner list
theorem par_jump_9d5eeb58c414 : JumpDefect [(1, 8), (27, 37)]
    [(7, 8, 27)] := jumpDefect _ _ (by decide +kernel)
-- hg/2015/398#art:6: number in the line
theorem par_jump_4534dece0c67 : JumpDefect [(1, 7), (9, 45)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- hg/2015/627#art:1: outer and inner list, number in the line
theorem par_jump_6d23e624aa82 : JumpDefect [(1, 2), (6, 7), (9, 9), (11, 12)]
    [(1, 2, 6), (3, 7, 9), (4, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- hg/2015/630#art:1: number in the line
theorem par_jump_8b6a7df9d96f : JumpDefect [(1, 29), (31, 48)]
    [(28, 29, 31)] := jumpDefect _ _ (by decide +kernel)
-- hg/2015/99#art:1: number in the line
theorem par_jump_ec449233463f : JumpDefect [(1, 10), (12, 21), (23, 42)]
    [(9, 10, 12), (19, 21, 23)] := jumpDefect _ _ (by decide +kernel)
-- hg/2016/112#art:1: number in the line
theorem par_jump_089d0f778241 : JumpDefect [(1, 6), (8, 10), (12, 18), (20, 20), (22, 26)]
    [(5, 6, 8), (8, 10, 12), (15, 18, 20), (16, 20, 22)] := jumpDefect _ _ (by decide +kernel)
-- hg/2016/503#art:1: outer and inner list
theorem par_jump_2169ca5588b9 : JumpDefect [(1, 9), (37, 39)]
    [(8, 9, 37)] := jumpDefect _ _ (by decide +kernel)
-- hg/2016/562#art:1: number in the line
theorem par_jump_0f1f973e46ef : JumpDefect [(1, 1), (3, 3), (6, 10)]
    [(0, 1, 3), (1, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- hg/2016/642#art:1: outer and inner list
theorem par_jump_42d35e66de1a : JumpDefect [(1, 6), (36, 36)]
    [(5, 6, 36)] := jumpDefect _ _ (by decide +kernel)
-- hg/2016/703#art:1: number in the line
theorem par_jump_147e29662a3b : JumpDefect [(1, 3), (5, 12)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- hg/2016/961#art:1: number in the line
theorem par_jump_ffc786ab4614 : JumpDefect [(1, 2), (4, 18)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- hg/2017/23#art:3: number in the line
theorem par_jump_fee4b0503ac7 : JumpDefect [(1, 40), (42, 66)]
    [(39, 40, 42)] := jumpDefect _ _ (by decide +kernel)
-- hg/2017/570#art:1: outer and inner list (+ 3 more, also read wrongly)
theorem par_jump_209a99e32240 : JumpDefect [(1, 2), (11, 12)]
    [(1, 2, 11)] := jumpDefect _ _ (by decide +kernel)
-- hg/2017/80#art:1: new heading
theorem par_jump_1cd5fa25cd29 : JumpDefect [(2, 3), (43, 43)]
    [(1, 3, 43)] := jumpDefect _ _ (by decide +kernel)
-- hg/2018/569#art:1: outer and inner list
theorem par_jump_941df31ddad0 : JumpDefect [(1, 5), (14, 18)]
    [(4, 5, 14)] := jumpDefect _ _ (by decide +kernel)
-- hg/2018/802#art:1: outer and inner list
theorem par_jump_3e5b82354847 : JumpDefect [(1, 6), (24, 24)]
    [(5, 6, 24)] := jumpDefect _ _ (by decide +kernel)
-- hg/2018/802#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_2c18938eba96 : JumpDefect [(1, 5), (25, 29)]
    [(4, 5, 25)] := jumpDefect _ _ (by decide +kernel)
-- hg/2019/52#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_ab45c070558a : JumpDefect [(1, 4), (17, 17)]
    [(3, 4, 17)] := jumpDefect _ _ (by decide +kernel)
-- hg/2021/1075#art:1: outer and inner list
theorem par_jump_bee393ca6d25 : JumpDefect [(1, 6), (16, 16)]
    [(5, 6, 16)] := jumpDefect _ _ (by decide +kernel)
-- hg/2021/514#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_58ea6958aa5b : JumpDefect [(1, 5), (10, 12)]
    [(4, 5, 10)] := jumpDefect _ _ (by decide +kernel)
-- hg/2021/678#art:1: two lists (+ 2 more, also read wrongly)
theorem par_jump_70ab9fd30802 : JumpDefect [(1, 3), (15, 15)]
    [(2, 3, 15)] := jumpDefect _ _ (by decide +kernel)
-- hg/2021/990#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_c337c49cef90 : JumpDefect [(1, 10), (15, 15)]
    [(9, 10, 15)] := jumpDefect _ _ (by decide +kernel)
-- hg/2022/1366#art:1: outer and inner list
theorem par_jump_553724da89ea : JumpDefect [(1, 2), (18, 26)]
    [(1, 2, 18)] := jumpDefect _ _ (by decide +kernel)
-- hg/2022/422#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_3250e8abec62 : JumpDefect [(1, 2), (11, 15)]
    [(1, 2, 11)] := jumpDefect _ _ (by decide +kernel)
-- hg/2022/422#art:1: outer and inner list
theorem par_jump_d8e8f2da84ec : JumpDefect [(1, 2), (36, 67)]
    [(1, 2, 36)] := jumpDefect _ _ (by decide +kernel)
-- hg/2023/1250#art:3: outer and inner list
theorem par_jump_4ea1f5cb25b6 : JumpDefect [(1, 2), (4, 21)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- hg/2023/1312#art:1: outer and inner list
theorem par_jump_b0cd57425060 : JumpDefect [(1, 2), (14, 27)]
    [(1, 2, 14)] := jumpDefect _ _ (by decide +kernel)
-- hg/2024/1259#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_ce1ff896e5d2 : JumpDefect [(1, 4), (12, 12)]
    [(3, 4, 12)] := jumpDefect _ _ (by decide +kernel)
-- hg/2024/1417#art:1: outer and inner list
theorem par_jump_7930d89bacf1 : JumpDefect [(1, 4), (21, 21)]
    [(3, 4, 21)] := jumpDefect _ _ (by decide +kernel)
-- hg/2024/1417#art:1: outer and inner list (+ 2 more, also read wrongly)
theorem par_jump_09504fab9aeb : JumpDefect [(1, 1), (22, 22)]
    [(0, 1, 22)] := jumpDefect _ _ (by decide +kernel)
-- hg/2024/1417#art:1: outer and inner list
theorem par_jump_57ed775ae208 : JumpDefect [(1, 2), (30, 30)]
    [(1, 2, 30)] := jumpDefect _ _ (by decide +kernel)
-- hg/2024/1417#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_ff756c45798b : JumpDefect [(1, 2), (31, 38)]
    [(1, 2, 31)] := jumpDefect _ _ (by decide +kernel)
-- hg/2024/687#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_04de8bb3d50e : JumpDefect [(1, 2), (9, 13)]
    [(1, 2, 9)] := jumpDefect _ _ (by decide +kernel)
-- hg/2024/732#art:1: broken line (+ 1 more, also read wrongly)
theorem par_jump_7e18a49967fd : JumpDefect [(1, 1), (5, 11)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
-- hotarare-parlament/camera/1990/4#text: number in the line
theorem par_jump_313ed20e99cb : JumpDefect [(1, 11), (13, 14)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- hotarare-parlament/camera/1992/59#text: not an item number, number in the line
theorem par_jump_e6930fd117b0 : JumpDefect [(1, 4), (6, 20), (22, 23), (25, 29)]
    [(3, 4, 6), (18, 20, 22), (20, 23, 25)] := jumpDefect _ _ (by decide +kernel)
-- hotarare-parlament/camera/1998/17#text: number in the line
theorem par_jump_3da94d17c802 : JumpDefect [(1, 1), (6, 7), (12, 12)]
    [(0, 1, 6), (2, 7, 12)] := jumpDefect _ _ (by decide +kernel)
-- hotarare-parlament/camera/2015/98#art:1: number in the line
theorem par_jump_c82e8d365c29 : JumpDefect [(3, 3), (6, 9)]
    [(0, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- hotarare-parlament/camera/2016/59#art:1: number in the line
theorem par_jump_c4d00adecb03 : JumpDefect [(2, 10), (12, 18)]
    [(8, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- hotarare-parlament/camera/birou/2005/1#art:1: outer and inner list
theorem par_jump_55046ffbf521 : JumpDefect [(1, 4), (13, 52)]
    [(3, 4, 13)] := jumpDefect _ _ (by decide +kernel)
-- hotarare-parlament/parlament/1991/11#art:1: number in the line
theorem par_jump_e9aa11ca4384 : JumpDefect [(1, 1), (9, 9), (23, 23), (28, 28), (32, 32), (43, 43), (45, 46), (49, 49), (57, 57)]
    [(0, 1, 9), (1, 9, 23), (2, 23, 28), (3, 28, 32), (4, 32, 43), (5, 43, 45), (7, 46, 49), (8, 49, 57)] := jumpDefect _ _ (by decide +kernel)
-- hotarare-parlament/parlament/1991/13#art:1: number in the line
theorem par_jump_034b3b6c128f : JumpDefect [(1, 1), (3, 82)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- hotarare-parlament/senat/2011/31#art:1: number in the line
theorem par_jump_3e45f51a3c55 : JumpDefect [(1, 5), (8, 9), (13, 18), (21, 27)]
    [(4, 5, 8), (6, 9, 13), (12, 18, 21)] := jumpDefect _ _ (by decide +kernel)
-- hotarare-parlament/senat/2013/21#art:1: number in the line, items between
theorem par_jump_5b76dd706b93 : JumpDefect [(1, 2), (4, 4), (11, 11)]
    [(1, 2, 4), (2, 4, 11)] := jumpDefect _ _ (by decide +kernel)
-- hotarare-parlament/senat/2014/38#art:1: number in the line
theorem par_jump_a408690d3dd3 : JumpDefect [(1, 1), (3, 4), (6, 8), (12, 12), (14, 17), (19, 19)]
    [(0, 1, 3), (2, 4, 6), (5, 8, 12), (6, 12, 14), (10, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- hotarare/csspp/2007/53#text: number in the line
theorem par_jump_214fbd8b0226 : JumpDefect [(2, 7), (10, 11)]
    [(5, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- hotarare/csspp/2009/29#text: number in the line
theorem par_jump_520aa5fba593 : JumpDefect [(2, 2), (7, 7), (9, 10)]
    [(0, 2, 7), (1, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- hotarare/csspp/2012/38#text: number in the line
theorem par_jump_6ca9b4e14270 : JumpDefect [(4, 5), (8, 13), (15, 17), (19, 21), (23, 24), (29, 29)]
    [(1, 5, 8), (7, 13, 15), (10, 17, 19), (13, 21, 23), (15, 24, 29)] := jumpDefect _ _ (by decide +kernel)
-- hotarare/csspp/2012/38#text: outer and inner list, number in the line
theorem par_jump_49c096107f04 : JumpDefect [(1, 1), (30, 30), (32, 33), (36, 36)]
    [(0, 1, 30), (1, 30, 32), (3, 33, 36)] := jumpDefect _ _ (by decide +kernel)
-- norma/csspp/2012/5#art:unic: number in the line
theorem par_jump_8a2283791c10 : JumpDefect [(3, 3), (5, 7), (9, 10), (12, 12), (14, 14), (17, 17), (19, 22), (24, 24)]
    [(0, 3, 5), (3, 7, 9), (5, 10, 12), (6, 12, 14), (7, 14, 17), (8, 17, 19), (12, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- ordin/agricultura/2021/81#art:1: outer and inner list
theorem par_jump_0a936ea20e17 : JumpDefect [(1, 2), (12, 13)]
    [(1, 2, 12)] := jumpDefect _ _ (by decide +kernel)
-- instructiuni/concurenta/2004/03-26-2#text: number in the line
theorem par_jump_7170084c58f4 : JumpDefect [(9, 9), (19, 19), (23, 23), (25, 25), (29, 29), (40, 40), (42, 42), (64, 64), (125, 125), (127, 127)]
    [(0, 9, 19), (1, 19, 23), (2, 23, 25), (3, 25, 29), (4, 29, 40), (5, 40, 42), (6, 42, 64), (7, 64, 125), (8, 125, 127)] := jumpDefect _ _ (by decide +kernel)
-- instructiuni/concurenta/2004/04-14-2#text: number in the line
theorem par_jump_ad8be137ba5a : JumpDefect [(1, 100), (153, 153), (161, 161)]
    [(99, 100, 153), (100, 153, 161)] := jumpDefect _ _ (by decide +kernel)
-- instructiuni/concurenta/2004/04-22#text: number in the line
theorem par_jump_6e345857ca78 : JumpDefect [(1, 1), (3, 3), (5, 5), (7, 7), (9, 9), (15, 16), (20, 20), (24, 24)]
    [(0, 1, 3), (1, 3, 5), (2, 5, 7), (3, 7, 9), (4, 9, 15), (6, 16, 20), (7, 20, 24)] := jumpDefect _ _ (by decide +kernel)
-- instructiuni/concurenta/2005/04-15#text: number in the line
theorem par_jump_7e4ef7dc4d35 : JumpDefect [(7, 7), (17, 17)]
    [(0, 7, 17)] := jumpDefect _ _ (by decide +kernel)
-- instructiuni/concurenta/2005/05-04#text: number in the line
theorem par_jump_525a69d146c8 : JumpDefect [(18, 18), (49, 49), (113, 113)]
    [(0, 18, 49), (1, 49, 113)] := jumpDefect _ _ (by decide +kernel)
-- instructiuni/concurenta/2005/05-24#text: number in the line
theorem par_jump_e35bdd2a2264 : JumpDefect [(11, 11), (14, 14), (29, 29), (35, 35), (38, 38), (48, 48), (52, 52)]
    [(0, 11, 14), (1, 14, 29), (2, 29, 35), (3, 35, 38), (4, 38, 48), (5, 48, 52)] := jumpDefect _ _ (by decide +kernel)
-- instructiuni/concurenta/2005/06-23#text: number in the line
theorem par_jump_0369e0a2085c : JumpDefect [(12, 12), (77, 77), (96, 96), (155, 155), (215, 215), (222, 222)]
    [(0, 12, 77), (1, 77, 96), (2, 96, 155), (3, 155, 215), (4, 215, 222)] := jumpDefect _ _ (by decide +kernel)
-- instructiuni/concurenta/2009/08-21#text: number in the line
theorem par_jump_2e6cc91e78b2 : JumpDefect [(1, 1), (3, 3), (8, 14), (19, 19), (21, 21), (26, 26), (33, 33), (35, 35), (37, 37), (40, 40), (44, 44)]
    [(0, 1, 3), (1, 3, 8), (8, 14, 19), (9, 19, 21), (10, 21, 26), (11, 26, 33), (12, 33, 35), (13, 35, 37), (14, 37, 40), (15, 40, 44)] := jumpDefect _ _ (by decide +kernel)
-- instructiuni/concurenta/2011/03-02#text: number in the line
theorem par_jump_ec937fb214b6 : JumpDefect [(15, 15), (23, 23), (45, 45)]
    [(0, 15, 23), (1, 23, 45)] := jumpDefect _ _ (by decide +kernel)
-- instructiuni/concurenta/2011/03-04#text: number in the line
theorem par_jump_556546065f34 : JumpDefect [(1, 1), (9, 9), (16, 17), (20, 22), (36, 36), (38, 38), (41, 41), (50, 50), (57, 57), (61, 62), (72, 72), (76, 76), (109, 109), (113, 113)]
    [(0, 1, 9), (1, 9, 16), (3, 17, 20), (6, 22, 36), (7, 36, 38), (8, 38, 41), (9, 41, 50), (10, 50, 57), (11, 57, 61), (13, 62, 72), (14, 72, 76), (15, 76, 109), (16, 109, 113)] := jumpDefect _ _ (by decide +kernel)
-- instructiuni/finante/1954/290#art:16: number in the line
theorem par_jump_b3298b05722d : JumpDefect [(54, 54), (59, 59)]
    [(0, 54, 59)] := jumpDefect _ _ (by decide +kernel)
-- instructiuni/finante/1994/1719#text: number in the line (+ 1 more, also read wrongly)
theorem par_jump_5c4dd2cfd190 : JumpDefect [(1, 2), (5, 5), (8, 8), (15, 15), (20, 20)]
    [(1, 2, 5), (2, 5, 8), (3, 8, 15), (4, 15, 20)] := jumpDefect _ _ (by decide +kernel)
-- instructiuni/guvern/1995/10-17-1#text: number in the line
theorem par_jump_ec079c14d8e4 : JumpDefect [(1, 1), (6, 6), (11, 11), (18, 18), (22, 22), (25, 26)]
    [(0, 1, 6), (1, 6, 11), (2, 11, 18), (3, 18, 22), (4, 22, 25)] := jumpDefect _ _ (by decide +kernel)
-- instructiuni/guvern/1995/10-17-2#text: number in the line
theorem par_jump_82976d0ac487 : JumpDefect [(1, 1), (5, 7), (10, 11), (13, 13), (15, 16), (19, 19), (21, 21), (26, 26), (34, 37)]
    [(0, 1, 5), (3, 7, 10), (5, 11, 13), (6, 13, 15), (8, 16, 19), (9, 19, 21), (10, 21, 26), (11, 26, 34)] := jumpDefect _ _ (by decide +kernel)
-- instructiuni/mediu/2004/11-22#pre: number in the line (+ 3 more, also read wrongly)
theorem par_jump_4a0e300b5695 : JumpDefect [(1, 9), (11, 16)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- instructiuni/transporturi/2006/201#art:27: number in the line (+ 2 more, also read wrongly)
theorem par_jump_851ae2c117cb : JumpDefect [(2, 2), (4, 8)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- lege/1947/285#art:1: broken line (+ 1 more, also read wrongly)
theorem par_jump_9ce080f4e137 : JumpDefect [(2, 2), (15, 15)]
    [(0, 2, 15)] := jumpDefect _ _ (by decide +kernel)
-- lege/1980/5#art:1: number in the line
theorem par_jump_5c11617e9dd1 : JumpDefect [(1, 2), (6, 8), (13, 13), (19, 19)]
    [(1, 2, 6), (4, 8, 13), (5, 13, 19)] := jumpDefect _ _ (by decide +kernel)
-- lege/1980/6#art:1: number in the line
theorem par_jump_5c40227019e0 : JumpDefect [(1, 4), (6, 7), (10, 10)]
    [(3, 4, 6), (5, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- lege/1993/45#art:1: outer and inner list
theorem par_jump_be1056eca6db : JumpDefect [(1, 2), (62, 70)]
    [(1, 2, 62)] := jumpDefect _ _ (by decide +kernel)
-- lege/1993/45#art:1: outer and inner list
theorem par_jump_cdeb52afabc4 : JumpDefect [(1, 9), (71, 71)]
    [(8, 9, 71)] := jumpDefect _ _ (by decide +kernel)
-- lege/1993/45#art:1: outer and inner list
theorem par_jump_bfbc9ec21235 : JumpDefect [(1, 6), (72, 72)]
    [(5, 6, 72)] := jumpDefect _ _ (by decide +kernel)
-- lege/1993/45#art:1: outer and inner list, new heading
theorem par_jump_476b8e6916ed : JumpDefect [(1, 3), (73, 93), (95, 97)]
    [(2, 3, 73), (23, 93, 95)] := jumpDefect _ _ (by decide +kernel)
-- lege/1993/59#art:1: outer and inner list
theorem par_jump_e049c7716394 : JumpDefect [(1, 11), (17, 18)]
    [(10, 11, 17)] := jumpDefect _ _ (by decide +kernel)
-- lege/1993/59#art:1: outer and inner list, number in the line
theorem par_jump_20cec8812ffc : JumpDefect [(1, 5), (25, 33), (35, 43)]
    [(4, 5, 25), (13, 33, 35)] := jumpDefect _ _ (by decide +kernel)
-- lege/1995/66#art:1: number in the line
theorem par_jump_096c31e5f549 : JumpDefect [(1, 1), (5, 9), (11, 11), (13, 13)]
    [(0, 1, 5), (5, 9, 11), (6, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- lege/1996/24#art:1: number in the line
theorem par_jump_4fbe8c57dc32 : JumpDefect [(1, 4), (6, 18), (20, 20), (22, 43), (45, 45), (47, 50), (52, 68), (70, 83), (85, 88), (90, 95), (97, 104), (106, 114), (116, 119), (121, 123), (125, 125), (127, 128), (130, 130)]
    [(3, 4, 6), (16, 18, 20), (17, 20, 22), (39, 43, 45), (40, 45, 47), (44, 50, 52), (61, 68, 70), (75, 83, 85), (79, 88, 90), (85, 95, 97), (93, 104, 106), (102, 114, 116), (106, 119, 121), (109, 123, 125), (110, 125, 127), (112, 128, 130)] := jumpDefect _ _ (by decide +kernel)
-- lege/1996/25#art:1: number in the line
theorem par_jump_666b3a823ce8 : JumpDefect [(1, 17), (19, 20), (23, 43), (45, 49), (51, 53), (55, 56), (58, 59), (61, 73), (75, 84), (86, 90)]
    [(16, 17, 19), (18, 20, 23), (39, 43, 45), (44, 49, 51), (47, 53, 55), (49, 56, 58), (51, 59, 61), (64, 73, 75), (74, 84, 86)] := jumpDefect _ _ (by decide +kernel)
-- lege/1996/51#art:1: number in the line
theorem par_jump_8d949973ab25 : JumpDefect [(1, 7), (9, 24)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- lege/1996/73#art:1: number in the line
theorem par_jump_07b6669dec2c : JumpDefect [(1, 5), (8, 8), (10, 13), (16, 16), (28, 28), (41, 41), (45, 46), (48, 48), (51, 51), (53, 53)]
    [(4, 5, 8), (5, 8, 10), (9, 13, 16), (10, 16, 28), (11, 28, 41), (12, 41, 45), (14, 46, 48), (15, 48, 51), (16, 51, 53)] := jumpDefect _ _ (by decide +kernel)
-- lege/1997/138#art:1: number in the line (+ 5 more, also read wrongly)
theorem par_jump_396bdb757994 : JumpDefect [(1, 9), (11, 15)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- lege/1998/108#art:1: number in the line
theorem par_jump_a83dcaa278cc : JumpDefect [(1, 8), (10, 10), (12, 13), (15, 20), (22, 23), (25, 29)]
    [(7, 8, 10), (8, 10, 12), (10, 13, 15), (16, 20, 22), (18, 23, 25)] := jumpDefect _ _ (by decide +kernel)
-- lege/1998/12#art:1: number in the line
theorem par_jump_4652b4ff0613 : JumpDefect [(1, 9), (11, 34)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- lege/1998/136#art:1: number in the line
theorem par_jump_160c635ccc3d : JumpDefect [(1, 9), (11, 17), (19, 19)]
    [(8, 9, 11), (15, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- lege/1998/153#art:1: number in the line
theorem par_jump_e8e6f009dcf1 : JumpDefect [(1, 2), (4, 8), (10, 15)]
    [(1, 2, 4), (6, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- lege/1998/197#art:1: number in the line
theorem par_jump_b7009d977296 : JumpDefect [(1, 22), (24, 25)]
    [(21, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- lege/1998/216#art:1: number in the line
theorem par_jump_9f6ba67c284b : JumpDefect [(1, 5), (7, 19)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- lege/1998/241#art:1: number in the line
theorem par_jump_24ad5a5d2afb : JumpDefect [(1, 14), (16, 20)]
    [(13, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- lege/1998/246#art:1: number in the line
theorem par_jump_2e33a80bdcc9 : JumpDefect [(1, 2), (4, 16), (19, 23), (25, 26), (28, 30)]
    [(1, 2, 4), (14, 16, 19), (19, 23, 25), (21, 26, 28)] := jumpDefect _ _ (by decide +kernel)
-- lege/1998/259#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_695c95d162ba : JumpDefect [(1, 3), (5, 5), (7, 10)]
    [(2, 3, 5), (3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- lege/1998/29#art:1: outer and inner list
theorem par_jump_74ab6a896aff : JumpDefect [(1, 4), (9, 19)]
    [(3, 4, 9)] := jumpDefect _ _ (by decide +kernel)
-- lege/1998/65#art:1: number in the line
theorem par_jump_73a1ba387945 : JumpDefect [(1, 7), (9, 14), (16, 16)]
    [(6, 7, 9), (12, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- lege/1998/82#art:1: number in the line
theorem par_jump_61d04d79c509 : JumpDefect [(1, 12), (14, 16), (18, 19), (21, 21), (25, 25), (27, 27), (29, 29), (31, 32), (34, 34), (36, 36), (40, 41), (43, 43), (45, 45), (47, 47), (49, 49), (51, 52), (57, 57), (59, 60), (62, 62), (64, 64), (66, 67), (69, 71)]
    [(11, 12, 14), (14, 16, 18), (16, 19, 21), (17, 21, 25), (18, 25, 27), (19, 27, 29), (20, 29, 31), (22, 32, 34), (23, 34, 36), (24, 36, 40), (26, 41, 43), (27, 43, 45), (28, 45, 47), (29, 47, 49), (30, 49, 51), (32, 52, 57), (33, 57, 59), (35, 60, 62), (36, 62, 64), (37, 64, 66), (39, 67, 69)] := jumpDefect _ _ (by decide +kernel)
-- lege/1998/90#art:1: number in the line
theorem par_jump_8b5d296af910 : JumpDefect [(1, 17), (19, 19), (23, 23)]
    [(16, 17, 19), (17, 19, 23)] := jumpDefect _ _ (by decide +kernel)
-- lege/1999/104#art:1: number in the line
theorem par_jump_6c659197b350 : JumpDefect [(1, 4), (6, 8), (10, 15), (17, 19), (21, 24)]
    [(3, 4, 6), (6, 8, 10), (12, 15, 17), (15, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- lege/1999/107#art:1: number in the line
theorem par_jump_b071fca4149a : JumpDefect [(1, 16), (18, 23)]
    [(15, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- lege/1999/141#art:1: number in the line
theorem par_jump_20241618b345 : JumpDefect [(1, 15), (17, 17), (19, 23), (25, 30)]
    [(14, 15, 17), (15, 17, 19), (20, 23, 25)] := jumpDefect _ _ (by decide +kernel)
-- lege/1999/145#art:1: number in the line
theorem par_jump_ce9efe3ba3e9 : JumpDefect [(1, 3), (5, 18), (20, 21), (23, 34)]
    [(2, 3, 5), (16, 18, 20), (18, 21, 23)] := jumpDefect _ _ (by decide +kernel)
-- lege/1999/148#art:1: number in the line
theorem par_jump_35c3183e5783 : JumpDefect [(1, 5), (7, 8), (10, 15), (17, 22)]
    [(4, 5, 7), (6, 8, 10), (12, 15, 17)] := jumpDefect _ _ (by decide +kernel)
-- lege/1999/151#art:1: outer and inner list, number in the line
theorem par_jump_e9e133e24253 : JumpDefect [(1, 3), (14, 14), (16, 25), (27, 37), (39, 42), (44, 49), (51, 53), (55, 55), (57, 60), (62, 65), (67, 77), (79, 79)]
    [(2, 3, 14), (3, 14, 16), (13, 25, 27), (24, 37, 39), (28, 42, 44), (34, 49, 51), (37, 53, 55), (38, 55, 57), (42, 60, 62), (46, 65, 67), (57, 77, 79)] := jumpDefect _ _ (by decide +kernel)
-- lege/1999/186#art:1: number in the line
theorem par_jump_9108dd47fdad : JumpDefect [(1, 3), (5, 6), (8, 9), (11, 12), (14, 16)]
    [(2, 3, 5), (4, 6, 8), (6, 9, 11), (8, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- lege/1999/192#art:1: number in the line
theorem par_jump_57105911c3bd : JumpDefect [(2, 3), (5, 19)]
    [(1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- lege/1999/20#art:1: number in the line
theorem par_jump_8def79306e71 : JumpDefect [(1, 8), (10, 14)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- lege/1999/43#art:1: number in the line
theorem par_jump_d4615dcd4215 : JumpDefect [(1, 1), (3, 18)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- lege/1999/64#art:1: number in the line
theorem par_jump_7ddf89e9fdf1 : JumpDefect [(1, 7), (9, 25)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- lege/1999/64#art:1: outer and inner list
theorem par_jump_c2469e70a03a : JumpDefect [(1, 3), (26, 26)]
    [(2, 3, 26)] := jumpDefect _ _ (by decide +kernel)
-- lege/2000/105#art:1: number in the line
theorem par_jump_a6c1feddfd77 : JumpDefect [(1, 9), (11, 11), (13, 40), (42, 43)]
    [(8, 9, 11), (9, 11, 13), (37, 40, 42)] := jumpDefect _ _ (by decide +kernel)
-- lege/2000/197#art:1: number in the line
theorem par_jump_bbfbc787d23e : JumpDefect [(1, 12), (14, 15), (17, 19)]
    [(11, 12, 14), (13, 15, 17)] := jumpDefect _ _ (by decide +kernel)
-- lege/2000/63#art:1: number in the line
theorem par_jump_6cb51fda5cff : JumpDefect [(1, 1), (3, 16)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- lege/2001/189#art:1: number in the line
theorem par_jump_a5cb5f1560e7 : JumpDefect [(1, 6), (8, 8), (10, 14)]
    [(5, 6, 8), (6, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- lege/2001/312#art:1: number in the line
theorem par_jump_4c430be479b4 : JumpDefect [(1, 29), (31, 31), (33, 36), (38, 40), (42, 42)]
    [(28, 29, 31), (29, 31, 33), (33, 36, 38), (36, 40, 42)] := jumpDefect _ _ (by decide +kernel)
-- lege/2001/426#art:1: outer and inner list
theorem par_jump_03ac292706ed : JumpDefect [(1, 40), (63, 63)]
    [(39, 40, 63)] := jumpDefect _ _ (by decide +kernel)
-- lege/2001/426#art:1: outer and inner list
theorem par_jump_ab9d7f7fe5af : JumpDefect [(1, 51), (64, 65)]
    [(50, 51, 64)] := jumpDefect _ _ (by decide +kernel)
-- lege/2001/453#art:1: outer and inner list, number in the line
theorem par_jump_5ba0c83904d9 : JumpDefect [(1, 3), (7, 13), (15, 29), (31, 39)]
    [(2, 3, 7), (9, 13, 15), (24, 29, 31)] := jumpDefect _ _ (by decide +kernel)
-- lege/2001/462#art:1: number in the line
theorem par_jump_25150daef3fb : JumpDefect [(1, 4), (6, 12), (14, 24), (26, 26), (28, 29), (31, 35), (37, 37)]
    [(3, 4, 6), (10, 12, 14), (21, 24, 26), (22, 26, 28), (24, 29, 31), (29, 35, 37)] := jumpDefect _ _ (by decide +kernel)
-- lege/2001/463#art:1: number in the line
theorem par_jump_dd31f146a64d : JumpDefect [(1, 3), (5, 57)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- lege/2001/465#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_9df53212b257 : JumpDefect [(1, 16), (18, 18)]
    [(15, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- lege/2001/505#art:1: number in the line
theorem par_jump_ca89ad24e6b0 : JumpDefect [(1, 3), (5, 6), (9, 12)]
    [(2, 3, 5), (4, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- lege/2001/573#art:1: number in the line
theorem par_jump_1fff08ab7044 : JumpDefect [(1, 6), (8, 11), (15, 29)]
    [(5, 6, 8), (9, 11, 15)] := jumpDefect _ _ (by decide +kernel)
-- lege/2001/631#art:1: number in the line
theorem par_jump_4248dc03b040 : JumpDefect [(1, 2), (4, 29)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- lege/2001/655#art:1: number in the line
theorem par_jump_d3c6d4578f31 : JumpDefect [(1, 29), (31, 37), (39, 42)]
    [(28, 29, 31), (35, 37, 39)] := jumpDefect _ _ (by decide +kernel)
-- lege/2001/657#art:1: number in the line
theorem par_jump_5ef9e1dab4c6 : JumpDefect [(1, 3), (5, 8), (10, 11), (13, 13)]
    [(2, 3, 5), (6, 8, 10), (8, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- lege/2001/773#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_8bdd304919b0 : JumpDefect [(1, 14), (16, 16)]
    [(13, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- lege/2001/791#art:1: number in the line
theorem par_jump_7d5b032f25ef : JumpDefect [(1, 3), (5, 5), (7, 13)]
    [(2, 3, 5), (3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- lege/2001/795#art:1: number in the line
theorem par_jump_cfa22e25d92b : JumpDefect [(1, 8), (10, 12), (14, 14), (16, 17)]
    [(7, 8, 10), (10, 12, 14), (11, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/133#art:1: number in the line
theorem par_jump_0b4d427d7f49 : JumpDefect [(1, 3), (5, 6), (8, 11), (13, 15), (17, 19), (21, 21), (23, 24), (26, 26), (28, 31), (33, 33), (35, 37), (39, 39), (41, 41), (43, 43), (45, 48), (50, 50), (52, 52), (54, 55)]
    [(2, 3, 5), (4, 6, 8), (8, 11, 13), (11, 15, 17), (14, 19, 21), (15, 21, 23), (17, 24, 26), (18, 26, 28), (22, 31, 33), (23, 33, 35), (26, 37, 39), (27, 39, 41), (28, 41, 43), (29, 43, 45), (33, 48, 50), (34, 50, 52), (35, 52, 54)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/19#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_3d9d2d7328ad : JumpDefect [(1, 6), (8, 12)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/200#art:1: number in the line
theorem par_jump_65970cc17304 : JumpDefect [(1, 10), (12, 32), (34, 39), (41, 59), (61, 76), (78, 98)]
    [(9, 10, 12), (30, 32, 34), (36, 39, 41), (55, 59, 61), (71, 76, 78)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/203#art:1: number in the line
theorem par_jump_4d433064e16d : JumpDefect [(1, 2), (4, 13), (15, 27), (29, 39), (41, 55), (57, 75)]
    [(1, 2, 4), (11, 13, 15), (24, 27, 29), (35, 39, 41), (50, 55, 57)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/212#art:1: number in the line
theorem par_jump_ea719d63e005 : JumpDefect [(1, 19), (21, 44), (46, 47), (49, 51)]
    [(18, 19, 21), (42, 44, 46), (44, 47, 49)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/214#art:1: outer and inner list
theorem par_jump_1241f11505d3 : JumpDefect [(1, 5), (60, 63)]
    [(4, 5, 60)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/301#art:1: number in the line
theorem par_jump_f5b101e256e2 : JumpDefect [(1, 18), (20, 26)]
    [(17, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/37#art:1: outer and inner list
theorem par_jump_ae6327b57cbc : JumpDefect [(1, 4), (24, 26)]
    [(3, 4, 24)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/375#art:1: number in the line
theorem par_jump_eb07f584c210 : JumpDefect [(1, 20), (22, 28), (30, 43), (45, 47)]
    [(19, 20, 22), (26, 28, 30), (40, 43, 45)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/398#art:1: number in the line (+ 2 more, also read wrongly)
theorem par_jump_830799ae4c3f : JumpDefect [(1, 3), (5, 18)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/400#art:1: number in the line
theorem par_jump_09793644ae17 : JumpDefect [(1, 10), (12, 19), (21, 23)]
    [(9, 10, 12), (17, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/412#art:1: number in the line
theorem par_jump_9efb0ca51286 : JumpDefect [(1, 22), (24, 24), (26, 27), (29, 33), (35, 36), (39, 45), (47, 47), (50, 64), (66, 68), (70, 79), (81, 85), (87, 89), (91, 100), (103, 113), (115, 115), (117, 122), (124, 126), (128, 130), (132, 132), (134, 144), (146, 147), (149, 149), (151, 152)]
    [(21, 22, 24), (22, 24, 26), (24, 27, 29), (29, 33, 35), (31, 36, 39), (38, 45, 47), (39, 47, 50), (54, 64, 66), (57, 68, 70), (67, 79, 81), (72, 85, 87), (75, 89, 91), (85, 100, 103), (96, 113, 115), (97, 115, 117), (103, 122, 124), (106, 126, 128), (109, 130, 132), (110, 132, 134), (121, 144, 146), (123, 147, 149), (124, 149, 151)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/437#art:1: number in the line
theorem par_jump_e51c4794a251 : JumpDefect [(1, 4), (6, 8), (10, 28), (30, 35)]
    [(3, 4, 6), (6, 8, 10), (25, 28, 30)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/471#art:1: number in the line
theorem par_jump_f5bc44fa6521 : JumpDefect [(1, 7), (9, 15)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/48#art:1: number in the line
theorem par_jump_f5a4d106ff9c : JumpDefect [(1, 2), (4, 12), (14, 18)]
    [(1, 2, 4), (10, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/506#art:1: number in the line
theorem par_jump_0c8729699ee8 : JumpDefect [(1, 47), (49, 53)]
    [(46, 47, 49)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/508#art:1: number in the line (+ 3 more, also read wrongly)
theorem par_jump_facfdeaec741 : JumpDefect [(1, 10), (12, 12)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/512#art:1: items between, number in the line
theorem par_jump_7e9f595bc550 : JumpDefect [(1, 1), (7, 31), (34, 34)]
    [(0, 1, 7), (25, 31, 34)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/513#art:1: number in the line
theorem par_jump_cecfc04b3084 : JumpDefect [(1, 16), (18, 21), (23, 29), (32, 33)]
    [(15, 16, 18), (19, 21, 23), (26, 29, 32)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/522#art:1: number in the line
theorem par_jump_9915b120a804 : JumpDefect [(1, 10), (12, 21), (23, 29), (31, 39)]
    [(9, 10, 12), (19, 21, 23), (26, 29, 31)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/522#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_ae8e636cee3c : JumpDefect [(1, 2), (40, 40)]
    [(1, 2, 40)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/522#art:1: outer and inner list
theorem par_jump_79c9a1f357e6 : JumpDefect [(1, 1), (41, 49)]
    [(0, 1, 41)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/525#art:1: number in the line
theorem par_jump_c7e250b483d9 : JumpDefect [(1, 5), (7, 22)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/525#art:1: outer and inner list, number in the line
theorem par_jump_423de9b6081b : JumpDefect [(1, 4), (23, 37), (39, 43), (45, 45), (47, 58)]
    [(3, 4, 23), (18, 37, 39), (23, 43, 45), (24, 45, 47)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/527#art:1: number in the line
theorem par_jump_2254d05aecf3 : JumpDefect [(1, 22), (24, 31)]
    [(21, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/528#art:1: outer and inner list
theorem par_jump_4f357b38b02f : JumpDefect [(1, 2), (14, 48)]
    [(1, 2, 14)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/585#art:1: number in the line
theorem par_jump_a7b821a75802 : JumpDefect [(1, 3), (5, 7), (9, 13), (15, 17), (19, 47)]
    [(2, 3, 5), (5, 7, 9), (10, 13, 15), (13, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/594#art:1: number in the line
theorem par_jump_4ffb61f0faa6 : JumpDefect [(1, 3), (5, 25)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/634#art:1: number in the line
theorem par_jump_09222b1661dd : JumpDefect [(1, 14), (17, 17)]
    [(13, 14, 17)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/64#art:1: number in the line
theorem par_jump_dd1fbaf44ded : JumpDefect [(1, 2), (4, 12), (14, 19)]
    [(1, 2, 4), (10, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/642#art:1: number in the line
theorem par_jump_6a7521606a17 : JumpDefect [(1, 21), (23, 23), (25, 33), (35, 35), (37, 42)]
    [(20, 21, 23), (21, 23, 25), (30, 33, 35), (31, 35, 37)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/650#art:1: outer and inner list
theorem par_jump_71cf952a824a : JumpDefect [(1, 23), (59, 74)]
    [(22, 23, 59)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/66#art:1: number in the line
theorem par_jump_80831153211a : JumpDefect [(1, 5), (7, 7), (9, 12)]
    [(4, 5, 7), (5, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/673#art:1: number in the line
theorem par_jump_a942e6ab96fd : JumpDefect [(1, 11), (13, 15), (17, 25), (28, 28)]
    [(10, 11, 13), (13, 15, 17), (22, 25, 28)] := jumpDefect _ _ (by decide +kernel)
-- lege/2002/77#art:1: number in the line
theorem par_jump_6cd1fad74bd7 : JumpDefect [(1, 15), (17, 17), (19, 47)]
    [(14, 15, 17), (15, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- lege/2003/149#art:1: number in the line (+ 2 more, also read wrongly)
theorem par_jump_b4c5086d5f4e : JumpDefect [(1, 3), (5, 16)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- lege/2003/178#art:1: number in the line
theorem par_jump_44f9656c6c92 : JumpDefect [(1, 26), (28, 32)]
    [(25, 26, 28)] := jumpDefect _ _ (by decide +kernel)
-- lege/2003/230#art:1: number in the line
theorem par_jump_56f4e7ce19c0 : JumpDefect [(1, 9), (11, 15), (17, 19)]
    [(8, 9, 11), (13, 15, 17)] := jumpDefect _ _ (by decide +kernel)
-- lege/2003/232#art:1: outer and inner list
theorem par_jump_1ef23eeea4ca : JumpDefect [(1, 5), (19, 19)]
    [(4, 5, 19)] := jumpDefect _ _ (by decide +kernel)
-- lege/2003/232#art:1: outer and inner list
theorem par_jump_77980a44fa60 : JumpDefect [(1, 3), (20, 21)]
    [(2, 3, 20)] := jumpDefect _ _ (by decide +kernel)
-- lege/2003/268#art:1: new heading
theorem par_jump_f9964721e493 : JumpDefect [(1, 2), (4, 17)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- lege/2003/268#art:1: outer and inner list
theorem par_jump_f472efd019a6 : JumpDefect [(1, 3), (18, 45)]
    [(2, 3, 18)] := jumpDefect _ _ (by decide +kernel)
-- lege/2003/294#art:1: number in the line
theorem par_jump_b60d3f2266b2 : JumpDefect [(1, 12), (14, 26), (28, 37), (39, 40)]
    [(11, 12, 14), (24, 26, 28), (34, 37, 39)] := jumpDefect _ _ (by decide +kernel)
-- lege/2003/318#art:3: number in the line
theorem par_jump_fa279244ab08 : JumpDefect [(1, 44), (46, 49)]
    [(43, 44, 46)] := jumpDefect _ _ (by decide +kernel)
-- lege/2003/354#art:1: number in the line
theorem par_jump_3c7205341c3e : JumpDefect [(1, 8), (10, 52), (54, 58)]
    [(7, 8, 10), (50, 52, 54)] := jumpDefect _ _ (by decide +kernel)
-- lege/2003/357#art:1: outer and inner list
theorem par_jump_f9888ae540da : JumpDefect [(1, 14), (51, 53)]
    [(13, 14, 51)] := jumpDefect _ _ (by decide +kernel)
-- lege/2003/401#art:1: outer and inner list
theorem par_jump_b20e14ea6398 : JumpDefect [(1, 4), (17, 43)]
    [(3, 4, 17)] := jumpDefect _ _ (by decide +kernel)
-- lege/2003/475#art:1: number in the line
theorem par_jump_f000ea3b5075 : JumpDefect [(1, 3), (5, 12), (14, 15)]
    [(2, 3, 5), (10, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- lege/2003/503#art:1: number in the line
theorem par_jump_ed22dbdfd76e : JumpDefect [(1, 4), (6, 16)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- lege/2003/505#art:1: number in the line
theorem par_jump_d123ea44ad58 : JumpDefect [(1, 2), (4, 8), (10, 17)]
    [(1, 2, 4), (6, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- lege/2003/79#art:1: number in the line
theorem par_jump_dd280310527f : JumpDefect [(1, 1), (3, 13), (15, 45)]
    [(0, 1, 3), (11, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- lege/2003/84#art:1: number in the line
theorem par_jump_7387e3e871f4 : JumpDefect [(1, 10), (12, 25)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- lege/2004/161#art:1: number in the line
theorem par_jump_c68967065514 : JumpDefect [(1, 4), (6, 7), (9, 10)]
    [(3, 4, 6), (5, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- lege/2004/178#art:1: outer and inner list
theorem par_jump_6ef8047c4ffa : JumpDefect [(1, 2), (9, 28)]
    [(1, 2, 9)] := jumpDefect _ _ (by decide +kernel)
-- lege/2004/178#art:1: outer and inner list
theorem par_jump_a3a34198610a : JumpDefect [(1, 11), (29, 48)]
    [(10, 11, 29)] := jumpDefect _ _ (by decide +kernel)
-- lege/2004/215#art:1: outer and inner list
theorem par_jump_2ce3ee8b3b8f : JumpDefect [(1, 10), (71, 75)]
    [(9, 10, 71)] := jumpDefect _ _ (by decide +kernel)
-- lege/2004/215#art:1: outer and inner list
theorem par_jump_42cb10d256cd : JumpDefect [(1, 2), (76, 77)]
    [(1, 2, 76)] := jumpDefect _ _ (by decide +kernel)
-- lege/2004/285#art:1: new heading
theorem par_jump_9fa0fec0ce0c : JumpDefect [(1, 61), (63, 128)]
    [(60, 61, 63)] := jumpDefect _ _ (by decide +kernel)
-- lege/2004/298#art:1: outer and inner list
theorem par_jump_b3dd6f92cb0a : JumpDefect [(1, 2), (4, 52)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- lege/2004/403#art:1: outer and inner list
theorem par_jump_c592dd4d39ce : JumpDefect [(1, 3), (13, 18)]
    [(2, 3, 13)] := jumpDefect _ _ (by decide +kernel)
-- lege/2004/403#art:1: outer and inner list
theorem par_jump_ec6de35cc3fe : JumpDefect [(1, 3), (19, 23)]
    [(2, 3, 19)] := jumpDefect _ _ (by decide +kernel)
-- lege/2004/403#art:1: outer and inner list
theorem par_jump_72b7900c0275 : JumpDefect [(1, 5), (24, 63)]
    [(4, 5, 24)] := jumpDefect _ _ (by decide +kernel)
-- lege/2004/442#art:1: number in the line
theorem par_jump_db7963f321a6 : JumpDefect [(1, 2), (5, 5), (7, 10), (12, 19)]
    [(1, 2, 5), (2, 5, 7), (6, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- lege/2004/47#art:1: outer and inner list
theorem par_jump_5264a225cd91 : JumpDefect [(1, 6), (17, 20)]
    [(5, 6, 17)] := jumpDefect _ _ (by decide +kernel)
-- lege/2004/494#art:1: number in the line
theorem par_jump_7928d8d0ab1d : JumpDefect [(1, 14), (16, 32), (34, 39)]
    [(13, 14, 16), (30, 32, 34)] := jumpDefect _ _ (by decide +kernel)
-- lege/2004/507#art:1: outer and inner list
theorem par_jump_17debecffd32 : JumpDefect [(1, 6), (16, 24)]
    [(5, 6, 16)] := jumpDefect _ _ (by decide +kernel)
-- lege/2004/507#art:1: outer and inner list
theorem par_jump_df91ed8a0d5a : JumpDefect [(1, 4), (25, 26)]
    [(3, 4, 25)] := jumpDefect _ _ (by decide +kernel)
-- lege/2004/507#art:1: outer and inner list
theorem par_jump_96b0adfafb01 : JumpDefect [(1, 2), (34, 35)]
    [(1, 2, 34)] := jumpDefect _ _ (by decide +kernel)
-- lege/2004/583#art:1: number in the line
theorem par_jump_d39718bd5c81 : JumpDefect [(1, 3), (5, 9), (11, 14)]
    [(2, 3, 5), (7, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- lege/2004/588#art:1: number in the line
theorem par_jump_0e15dbd9fdac : JumpDefect [(1, 3), (5, 9), (11, 12), (14, 14)]
    [(2, 3, 5), (7, 9, 11), (9, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- lege/2004/595#art:1: number in the line
theorem par_jump_e47cccfe7a78 : JumpDefect [(1, 3), (5, 24), (26, 37)]
    [(2, 3, 5), (22, 24, 26)] := jumpDefect _ _ (by decide +kernel)
-- lege/2004/90#art:1: number in the line
theorem par_jump_c0df93688591 : JumpDefect [(2, 5), (7, 7)]
    [(3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- lege/2005/249#art:1: number in the line
theorem par_jump_17ee327c36e2 : JumpDefect [(1, 8), (12, 13), (15, 15), (17, 18)]
    [(7, 8, 12), (9, 13, 15), (10, 15, 17)] := jumpDefect _ _ (by decide +kernel)
-- lege/2005/307#art:1: number in the line
theorem par_jump_14008342da70 : JumpDefect [(1, 1), (4, 4), (6, 9)]
    [(0, 1, 4), (1, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- lege/2005/313#art:1: number in the line
theorem par_jump_e2a9b787a27e : JumpDefect [(1, 4), (7, 7), (10, 17)]
    [(3, 4, 7), (4, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- lege/2005/327#art:1: number in the line
theorem par_jump_19f9caaab053 : JumpDefect [(1, 1), (3, 4), (6, 10)]
    [(0, 1, 3), (2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- lege/2005/338#art:1: outer and inner list
theorem par_jump_f5b2943df494 : JumpDefect [(1, 6), (11, 23)]
    [(5, 6, 11)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/102#art:1: outer and inner list
theorem par_jump_e828c1df4710 : JumpDefect [(1, 2), (6, 58)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/102#art:1: outer and inner list
theorem par_jump_0d0fffb4048f : JumpDefect [(1, 3), (59, 78)]
    [(2, 3, 59)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/110#art:1: outer and inner list
theorem par_jump_7e62ff5b441f : JumpDefect [(1, 2), (70, 80)]
    [(1, 2, 70)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/175#art:1: number in the line
theorem par_jump_7af56ab3af20 : JumpDefect [(1, 2), (8, 8), (10, 10), (13, 13), (15, 15), (18, 18), (20, 20)]
    [(1, 2, 8), (2, 8, 10), (3, 10, 13), (4, 13, 15), (5, 15, 18), (6, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/286#art:1: outer and inner list
theorem par_jump_ebd17b8287f4 : JumpDefect [(1, 19), (33, 82)]
    [(18, 19, 33)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/286#art:1: outer and inner list
theorem par_jump_e91e82b9b2ef : JumpDefect [(1, 14), (83, 111)]
    [(13, 14, 83)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/289#art:1: outer and inner list
theorem par_jump_7e62f69023e9 : JumpDefect [(1, 15), (21, 21)]
    [(14, 15, 21)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/299#art:1: number in the line (+ 2 more, also read wrongly)
theorem par_jump_11c9303d8415 : JumpDefect [(1, 2), (4, 4), (6, 7)]
    [(1, 2, 4), (2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/329#art:1: number in the line
theorem par_jump_57b2197cdcc1 : JumpDefect [(1, 8), (10, 21), (24, 25), (27, 30), (32, 35), (39, 64)]
    [(7, 8, 10), (19, 21, 24), (21, 25, 27), (25, 30, 32), (29, 35, 39)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/343#art:1: outer and inner list
theorem par_jump_a342449c2103 : JumpDefect [(1, 12), (22, 46)]
    [(11, 12, 22)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/343#art:1: outer and inner list
theorem par_jump_7397c821e6d4 : JumpDefect [(1, 2), (47, 79)]
    [(1, 2, 47)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/343#art:1: outer and inner list
theorem par_jump_00d5e5447a3a : JumpDefect [(1, 3), (80, 84)]
    [(2, 3, 80)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/343#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_07dc29e03126 : JumpDefect [(1, 3), (85, 85)]
    [(2, 3, 85)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/343#art:1: outer and inner list
theorem par_jump_229414ad5689 : JumpDefect [(1, 4), (86, 94)]
    [(3, 4, 86)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/343#art:1: outer and inner list
theorem par_jump_beee9a644424 : JumpDefect [(1, 3), (95, 96)]
    [(2, 3, 95)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/343#art:1: outer and inner list
theorem par_jump_63b149024303 : JumpDefect [(1, 2), (97, 109)]
    [(1, 2, 97)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/343#art:1: outer and inner list
theorem par_jump_6317e256ddaf : JumpDefect [(1, 4), (110, 111)]
    [(3, 4, 110)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/343#art:1: outer and inner list
theorem par_jump_a22c3692c342 : JumpDefect [(1, 2), (112, 112)]
    [(1, 2, 112)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/343#art:1: outer and inner list
theorem par_jump_deada9cd3fff : JumpDefect [(1, 8), (113, 115)]
    [(7, 8, 113)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/343#art:1: outer and inner list
theorem par_jump_b043e5f5558e : JumpDefect [(1, 2), (116, 116)]
    [(1, 2, 116)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/343#art:1: outer and inner list
theorem par_jump_1d8ff4fb4ef4 : JumpDefect [(1, 4), (117, 119)]
    [(3, 4, 117)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/343#art:1: outer and inner list
theorem par_jump_849914c3e22f : JumpDefect [(1, 2), (120, 121)]
    [(1, 2, 120)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/343#art:1: outer and inner list
theorem par_jump_68da83581866 : JumpDefect [(1, 3), (122, 126)]
    [(2, 3, 122)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/343#art:1: outer and inner list
theorem par_jump_f8ef3fa140b5 : JumpDefect [(1, 4), (127, 128)]
    [(3, 4, 127)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/343#art:1: outer and inner list
theorem par_jump_ff750ac2eeea : JumpDefect [(1, 2), (129, 131)]
    [(1, 2, 129)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/343#art:1: outer and inner list
theorem par_jump_d72ec4a8029c : JumpDefect [(1, 2), (132, 141)]
    [(1, 2, 132)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/343#art:1: outer and inner list
theorem par_jump_eeca960b6578 : JumpDefect [(1, 2), (142, 152)]
    [(1, 2, 142)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/343#art:1: outer and inner list
theorem par_jump_ed9e3723f7d9 : JumpDefect [(1, 2), (153, 154)]
    [(1, 2, 153)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/343#art:1: outer and inner list
theorem par_jump_7b132c55ea06 : JumpDefect [(1, 2), (155, 163)]
    [(1, 2, 155)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/343#art:1: outer and inner list
theorem par_jump_0109b042e62a : JumpDefect [(1, 2), (164, 165)]
    [(1, 2, 164)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/343#art:1: outer and inner list
theorem par_jump_15d55d80b144 : JumpDefect [(1, 3), (166, 214)]
    [(2, 3, 166)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/343#art:1: outer and inner list
theorem par_jump_a90c04b6cf89 : JumpDefect [(1, 5), (215, 219)]
    [(4, 5, 215)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/343#art:1: outer and inner list
theorem par_jump_8b81fa4286bf : JumpDefect [(1, 19), (220, 240)]
    [(18, 19, 220)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/343#art:1: outer and inner list
theorem par_jump_406c687ac069 : JumpDefect [(1, 8), (241, 263)]
    [(7, 8, 241)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/364#art:1: number in the line
theorem par_jump_6236f1890108 : JumpDefect [(1, 4), (6, 7), (9, 12), (14, 14), (16, 16), (18, 18), (20, 25)]
    [(3, 4, 6), (5, 7, 9), (9, 12, 14), (10, 14, 16), (11, 16, 18), (12, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/417#art:1: number in the line
theorem par_jump_e71cb74365a8 : JumpDefect [(1, 4), (7, 7), (9, 10), (12, 17)]
    [(3, 4, 7), (4, 7, 9), (6, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/441#art:1: outer and inner list
theorem par_jump_2c23a9aff905 : JumpDefect [(1, 4), (187, 187)]
    [(3, 4, 187)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/441#art:1: outer and inner list
theorem par_jump_c5431deacf10 : JumpDefect [(1, 2), (188, 189)]
    [(1, 2, 188)] := jumpDefect _ _ (by decide +kernel)
-- lege/2006/95#art:699: number in the line
theorem par_jump_879d66f0c794 : JumpDefect [(1, 13), (15, 19), (21, 49)]
    [(12, 13, 15), (17, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- lege/2007/136#art:1: number in the line
theorem par_jump_1f9c9d471579 : JumpDefect [(1, 3), (5, 10), (12, 13)]
    [(2, 3, 5), (8, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- lege/2007/143#art:1: number in the line
theorem par_jump_81a8164e319f : JumpDefect [(1, 3), (6, 18)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- lege/2007/152#art:1: number in the line
theorem par_jump_eaffe5521914 : JumpDefect [(1, 1), (4, 4), (6, 6), (8, 11)]
    [(0, 1, 4), (1, 4, 6), (2, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- lege/2007/195#art:1: number in the line
theorem par_jump_74ff42ad1f15 : JumpDefect [(1, 7), (9, 17)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- lege/2007/197#art:1: number in the line
theorem par_jump_4f99e1e83196 : JumpDefect [(1, 8), (11, 13), (15, 16)]
    [(7, 8, 11), (10, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- lege/2007/211#art:1: number in the line
theorem par_jump_f62ae774ccc2 : JumpDefect [(1, 5), (7, 8), (11, 11), (13, 23)]
    [(4, 5, 7), (6, 8, 11), (7, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- lege/2007/229#art:1: number in the line
theorem par_jump_9f951202f2b6 : JumpDefect [(1, 2), (4, 5), (7, 13)]
    [(1, 2, 4), (3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- lege/2007/265#art:1: outer and inner list
theorem par_jump_219959c21ce2 : JumpDefect [(1, 2), (13, 41)]
    [(1, 2, 13)] := jumpDefect _ _ (by decide +kernel)
-- lege/2007/265#art:1: outer and inner list
theorem par_jump_2d524e4bd669 : JumpDefect [(1, 8), (42, 48)]
    [(7, 8, 42)] := jumpDefect _ _ (by decide +kernel)
-- lege/2007/265#art:1: outer and inner list
theorem par_jump_fff95f092795 : JumpDefect [(1, 2), (50, 56)]
    [(1, 2, 50)] := jumpDefect _ _ (by decide +kernel)
-- lege/2007/296#art:1: number in the line
theorem par_jump_ab24325bb946 : JumpDefect [(1, 7), (9, 12)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- lege/2007/60#art:1: outer and inner list
theorem par_jump_164763549558 : JumpDefect [(1, 3), (25, 41)]
    [(2, 3, 25)] := jumpDefect _ _ (by decide +kernel)
-- lege/2008/125#art:1: number in the line
theorem par_jump_df5f9a56edab : JumpDefect [(1, 4), (6, 7), (9, 9), (11, 13)]
    [(3, 4, 6), (5, 7, 9), (6, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- lege/2008/201#art:1: number in the line
theorem par_jump_c3c1e11f5de0 : JumpDefect [(1, 1), (5, 5), (11, 11)]
    [(0, 1, 5), (1, 5, 11)] := jumpDefect _ _ (by decide +kernel)
-- lege/2008/201#art:1: outer and inner list, number in the line
theorem par_jump_fceb560033e9 : JumpDefect [(1, 1), (3, 3), (5, 5), (11, 11)]
    [(0, 1, 3), (1, 3, 5), (2, 5, 11)] := jumpDefect _ _ (by decide +kernel)
-- lege/2008/222#art:1: outer and inner list
theorem par_jump_5b0dcdfdd31d : JumpDefect [(1, 32), (37, 65)]
    [(31, 32, 37)] := jumpDefect _ _ (by decide +kernel)
-- lege/2008/222#art:1: number in the line
theorem par_jump_d45530270d8e : JumpDefect [(1, 27), (29, 32)]
    [(26, 27, 29)] := jumpDefect _ _ (by decide +kernel)
-- lege/2008/222#art:1: number in the line, outer and inner list
theorem par_jump_b3773d40f1a9 : JumpDefect [(1, 17), (19, 32), (66, 66)]
    [(16, 17, 19), (30, 32, 66)] := jumpDefect _ _ (by decide +kernel)
-- lege/2008/293#art:1: number in the line
theorem par_jump_5b9ff56bb0f7 : JumpDefect [(1, 4), (6, 6), (8, 10), (12, 13), (15, 15), (17, 18), (20, 30)]
    [(3, 4, 6), (4, 6, 8), (7, 10, 12), (9, 13, 15), (10, 15, 17), (12, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- lege/2008/90#art:1: number in the line
theorem par_jump_36b0e8cdbded : JumpDefect [(1, 4), (7, 11)]
    [(3, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- lege/2009/135#art:1: number in the line
theorem par_jump_8cc42621c6ee : JumpDefect [(1, 1), (3, 6), (8, 10)]
    [(0, 1, 3), (4, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- lege/2009/178#art:1: number in the line
theorem par_jump_cfc826429756 : JumpDefect [(1, 2), (4, 8), (10, 10)]
    [(1, 2, 4), (6, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- lege/2009/261#art:1: outer and inner list
theorem par_jump_317a64f2a1f8 : JumpDefect [(1, 3), (25, 39)]
    [(2, 3, 25)] := jumpDefect _ _ (by decide +kernel)
-- lege/2010/108#art:1: outer and inner list
theorem par_jump_e60278c7a7cd : JumpDefect [(1, 2), (14, 58)]
    [(1, 2, 14)] := jumpDefect _ _ (by decide +kernel)
-- lege/2010/142#art:1: number in the line
theorem par_jump_d0630f599b16 : JumpDefect [(1, 3), (5, 11), (13, 14)]
    [(2, 3, 5), (9, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- lege/2010/172#art:1: number in the line
theorem par_jump_433205d6bcc8 : JumpDefect [(1, 10), (12, 17)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- lege/2010/197#art:1: number in the line
theorem par_jump_ee7a101ae66f : JumpDefect [(1, 1), (3, 4), (6, 6), (8, 12)]
    [(0, 1, 3), (2, 4, 6), (3, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- lege/2010/202#art:1: outer and inner list
theorem par_jump_10a20e13d58e : JumpDefect [(1, 5), (13, 22)]
    [(4, 5, 13)] := jumpDefect _ _ (by decide +kernel)
-- lege/2010/202#art:1: outer and inner list
theorem par_jump_58fad77f8ecd : JumpDefect [(1, 5), (37, 47)]
    [(4, 5, 37)] := jumpDefect _ _ (by decide +kernel)
-- lege/2010/248#art:1: outer and inner list
theorem par_jump_151ffefd80de : JumpDefect [(1, 2), (11, 22)]
    [(1, 2, 11)] := jumpDefect _ _ (by decide +kernel)
-- lege/2011/117#art:1: outer and inner list
theorem par_jump_7a4e43d779a1 : JumpDefect [(1, 53), (124, 129)]
    [(52, 53, 124)] := jumpDefect _ _ (by decide +kernel)
-- lege/2011/139#art:1: number in the line
theorem par_jump_2c732ab49072 : JumpDefect [(1, 13), (15, 20), (22, 26)]
    [(12, 13, 15), (18, 20, 22)] := jumpDefect _ _ (by decide +kernel)
-- lege/2011/279#art:1: number in the line
theorem par_jump_3b230b5b5331 : JumpDefect [(1, 1), (4, 4), (6, 7), (9, 10), (12, 15), (18, 26), (28, 34), (36, 36), (38, 38), (40, 43), (45, 45)]
    [(0, 1, 4), (1, 4, 6), (3, 7, 9), (5, 10, 12), (9, 15, 18), (18, 26, 28), (25, 34, 36), (26, 36, 38), (27, 38, 40), (31, 43, 45)] := jumpDefect _ _ (by decide +kernel)
-- lege/2011/9#art:1: number in the line (+ 5 more, also read wrongly)
theorem par_jump_7c819b16b9e2 : JumpDefect [(1, 3), (5, 9)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- lege/2012/122#art:1: outer and inner list
theorem par_jump_bf4eafed07cf : JumpDefect [(1, 18), (57, 58)]
    [(17, 18, 57)] := jumpDefect _ _ (by decide +kernel)
-- lege/2012/122#art:1: outer and inner list
theorem par_jump_ba56937d0b0d : JumpDefect [(1, 35), (59, 77)]
    [(34, 35, 59)] := jumpDefect _ _ (by decide +kernel)
-- lege/2012/128#art:1: number in the line
theorem par_jump_82cdd667bfa3 : JumpDefect [(1, 2), (4, 18), (20, 44)]
    [(1, 2, 4), (16, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- lege/2012/142#art:1: number in the line
theorem par_jump_efdd1f6a7576 : JumpDefect [(1, 1), (3, 9), (11, 11)]
    [(0, 1, 3), (7, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- lege/2012/142#art:1: outer and inner list, number in the line
theorem par_jump_6f8f99810121 : JumpDefect [(1, 2), (12, 12), (14, 22)]
    [(1, 2, 12), (2, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- lege/2012/191#art:1: number in the line
theorem par_jump_a67cec00b624 : JumpDefect [(1, 6), (8, 34)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- lege/2012/195#art:1: number in the line
theorem par_jump_8fcab528948f : JumpDefect [(1, 10), (12, 27)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- lege/2012/204#art:1: items between
theorem par_jump_713e0f7909e9 : JumpDefect [(1, 1), (73, 76)]
    [(0, 1, 73)] := jumpDefect _ _ (by decide +kernel)
-- lege/2012/204#art:1: outer and inner list, items between
theorem par_jump_60e18c810d1c : JumpDefect [(1, 1), (3, 4), (8, 9)]
    [(0, 1, 3), (2, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- lege/2012/60#art:5: number in the line
theorem par_jump_cb1a1ad2778f : JumpDefect [(6, 8), (10, 11)]
    [(2, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- lege/2012/76#art:13: outer and inner list
theorem par_jump_cfec6000fdad : JumpDefect [(1, 2), (167, 170)]
    [(1, 2, 167)] := jumpDefect _ _ (by decide +kernel)
-- lege/2012/76#art:13: outer and inner list
theorem par_jump_b90da2093784 : JumpDefect [(1, 3), (171, 189)]
    [(2, 3, 171)] := jumpDefect _ _ (by decide +kernel)
-- lege/2012/76#art:13: outer and inner list
theorem par_jump_1ce5f740f324 : JumpDefect [(1, 5), (203, 331)]
    [(4, 5, 203)] := jumpDefect _ _ (by decide +kernel)
-- lege/2012/77#art:1: outer and inner list
theorem par_jump_fd7ef731dae6 : JumpDefect [(1, 7), (38, 43)]
    [(6, 7, 38)] := jumpDefect _ _ (by decide +kernel)
-- lege/2012/77#art:1: outer and inner list
theorem par_jump_93e4c9755dc9 : JumpDefect [(1, 13), (44, 47)]
    [(12, 13, 44)] := jumpDefect _ _ (by decide +kernel)
-- lege/2012/77#art:1: outer and inner list
theorem par_jump_27a42da797d9 : JumpDefect [(1, 7), (48, 115)]
    [(6, 7, 48)] := jumpDefect _ _ (by decide +kernel)
-- lege/2013/113#art:1: outer and inner list
theorem par_jump_ab9087c583f1 : JumpDefect [(1, 5), (10, 21)]
    [(4, 5, 10)] := jumpDefect _ _ (by decide +kernel)
-- lege/2013/114#art:1: number in the line
theorem par_jump_2c699abd2127 : JumpDefect [(1, 10), (12, 22), (24, 24)]
    [(9, 10, 12), (20, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- lege/2013/139#art:1: outer and inner list
theorem par_jump_4bac3abb73de : JumpDefect [(1, 3), (5, 33)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- lege/2013/300#art:1: outer and inner list
theorem par_jump_8bdda31fc920 : JumpDefect [(1, 9), (68, 68)]
    [(8, 9, 68)] := jumpDefect _ _ (by decide +kernel)
-- lege/2013/300#art:1: outer and inner list
theorem par_jump_918ca0f31143 : JumpDefect [(1, 4), (69, 69)]
    [(3, 4, 69)] := jumpDefect _ _ (by decide +kernel)
-- lege/2013/300#art:1: outer and inner list
theorem par_jump_601e8345ef78 : JumpDefect [(1, 4), (70, 70)]
    [(3, 4, 70)] := jumpDefect _ _ (by decide +kernel)
-- lege/2013/300#art:1: outer and inner list
theorem par_jump_d280e78d4014 : JumpDefect [(1, 4), (71, 71)]
    [(3, 4, 71)] := jumpDefect _ _ (by decide +kernel)
-- lege/2013/300#art:2: outer and inner list
theorem par_jump_3577bcd34a15 : JumpDefect [(1, 32), (48, 49)]
    [(31, 32, 48)] := jumpDefect _ _ (by decide +kernel)
-- lege/2014/127#art:1: outer and inner list
theorem par_jump_e22001f1011f : JumpDefect [(1, 6), (14, 14)]
    [(5, 6, 14)] := jumpDefect _ _ (by decide +kernel)
-- lege/2014/138#art:1: outer and inner list
theorem par_jump_2fa14a4b726c : JumpDefect [(1, 7), (30, 69)]
    [(6, 7, 30)] := jumpDefect _ _ (by decide +kernel)
-- lege/2014/185#art:1: number in the line
theorem par_jump_24930cb9eca7 : JumpDefect [(1, 2), (4, 13), (16, 16), (18, 19), (22, 26), (28, 28)]
    [(1, 2, 4), (11, 13, 16), (12, 16, 18), (14, 19, 22), (19, 26, 28)] := jumpDefect _ _ (by decide +kernel)
-- lege/2014/63#art:1: outer and inner list
theorem par_jump_901408bad398 : JumpDefect [(1, 1), (22, 28)]
    [(0, 1, 22)] := jumpDefect _ _ (by decide +kernel)
-- lege/2015/123#art:1: number in the line
theorem par_jump_b7e73d7544a3 : JumpDefect [(1, 6), (8, 10), (13, 16), (18, 19), (21, 22), (25, 25)]
    [(5, 6, 8), (8, 10, 13), (12, 16, 18), (14, 19, 21), (16, 22, 25)] := jumpDefect _ _ (by decide +kernel)
-- lege/2015/170#art:1: number in the line
theorem par_jump_800d0064e40f : JumpDefect [(1, 1), (4, 13)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
-- lege/2015/186#art:1: number in the line
theorem par_jump_0fe05addec59 : JumpDefect [(1, 1), (3, 4), (7, 11)]
    [(0, 1, 3), (2, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- lege/2015/312#art:630: outer and inner list
theorem par_jump_ec3ec06443c5 : JumpDefect [(1, 9), (24, 24)]
    [(8, 9, 24)] := jumpDefect _ _ (by decide +kernel)
-- lege/2015/312#art:630: outer and inner list
theorem par_jump_a2b7f22cf607 : JumpDefect [(1, 5), (25, 30)]
    [(4, 5, 25)] := jumpDefect _ _ (by decide +kernel)
-- lege/2015/74#art:3: outer and inner list
theorem par_jump_c8c6d967edea : JumpDefect [(1, 2), (36, 46)]
    [(1, 2, 36)] := jumpDefect _ _ (by decide +kernel)
-- lege/2016/158#art:1: number in the line
theorem par_jump_72f8bc928ef3 : JumpDefect [(1, 3), (11, 12), (15, 18)]
    [(2, 3, 11), (4, 12, 15)] := jumpDefect _ _ (by decide +kernel)
-- lege/2017/17#art:1: outer and inner list
theorem par_jump_ba60656c8fbe : JumpDefect [(1, 3), (13, 14)]
    [(2, 3, 13)] := jumpDefect _ _ (by decide +kernel)
-- lege/2017/175#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_af86ac923cc5 : JumpDefect [(1, 2), (38, 38)]
    [(1, 2, 38)] := jumpDefect _ _ (by decide +kernel)
-- lege/2017/235#art:1: outer and inner list
theorem par_jump_25b39690a44e : JumpDefect [(1, 3), (9, 20)]
    [(2, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- lege/2017/29#art:1: outer and inner list
theorem par_jump_e0911fa8af25 : JumpDefect [(1, 2), (8, 31)]
    [(1, 2, 8)] := jumpDefect _ _ (by decide +kernel)
-- lege/2018/215#art:1: new heading
theorem par_jump_598ec2507155 : JumpDefect [(1, 7), (23, 24)]
    [(6, 7, 23)] := jumpDefect _ _ (by decide +kernel)
-- lege/2019/31#art:1: outer and inner list (+ 2 more, also read wrongly)
theorem par_jump_98ec36117297 : JumpDefect [(1, 2), (19, 19)]
    [(1, 2, 19)] := jumpDefect _ _ (by decide +kernel)
-- lege/2020/290#art:1: outer and inner list
theorem par_jump_0ede2b8f16ef : JumpDefect [(1, 8), (12, 16)]
    [(7, 8, 12)] := jumpDefect _ _ (by decide +kernel)
-- lege/2021/159#art:1: outer and inner list
theorem par_jump_7d834871f838 : JumpDefect [(1, 1), (5, 12)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
-- lege/2022/140#art:7: outer and inner list
theorem par_jump_feccbae64c46 : JumpDefect [(1, 1), (61, 77)]
    [(0, 1, 61)] := jumpDefect _ _ (by decide +kernel)
-- lege/2022/180#art:1: outer and inner list
theorem par_jump_5fd383fa714d : JumpDefect [(1, 3), (52, 56)]
    [(2, 3, 52)] := jumpDefect _ _ (by decide +kernel)
-- lege/2022/180#art:1: outer and inner list
theorem par_jump_d6613b420043 : JumpDefect [(1, 6), (71, 78)]
    [(5, 6, 71)] := jumpDefect _ _ (by decide +kernel)
-- lege/2022/216#art:1: outer and inner list
theorem par_jump_c04c4a739b7f : JumpDefect [(1, 3), (29, 57)]
    [(2, 3, 29)] := jumpDefect _ _ (by decide +kernel)
-- lege/2022/230#art:1: outer and inner list
theorem par_jump_eaaf62378880 : JumpDefect [(1, 10), (22, 24)]
    [(9, 10, 22)] := jumpDefect _ _ (by decide +kernel)
-- lege/2023/68#art:1: outer and inner list
theorem par_jump_b784b7b1f535 : JumpDefect [(1, 3), (17, 20)]
    [(2, 3, 17)] := jumpDefect _ _ (by decide +kernel)
-- lege/2024/272#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_a2882803d014 : JumpDefect [(1, 4), (15, 20)]
    [(3, 4, 15)] := jumpDefect _ _ (by decide +kernel)
-- lege/2025/141#art:2: outer and inner list
theorem par_jump_8c0fa42bd981 : JumpDefect [(1, 2), (43, 50)]
    [(1, 2, 43)] := jumpDefect _ _ (by decide +kernel)
-- lege/2025/202#art:1: outer and inner list
theorem par_jump_717e34a85ce9 : JumpDefect [(1, 1), (5, 15)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
-- lege/2025/239#art:12: outer and inner list
theorem par_jump_fc3d45c035c1 : JumpDefect [(1, 11), (40, 52)]
    [(10, 11, 40)] := jumpDefect _ _ (by decide +kernel)
-- lege/2026/165#art:1: outer and inner list
theorem par_jump_503c64553186 : JumpDefect [(1, 1), (31, 38)]
    [(0, 1, 31)] := jumpDefect _ _ (by decide +kernel)
-- metodologie/educatie/2001/08-29#text: number in the line
theorem par_jump_92c5f19d67ca : JumpDefect [(15, 15), (31, 31)]
    [(0, 15, 31)] := jumpDefect _ _ (by decide +kernel)
-- metodologie/educatie/2004/10-12#art:35: new heading
theorem par_jump_7b52ca85033f : JumpDefect [(1, 2), (34, 34)]
    [(1, 2, 34)] := jumpDefect _ _ (by decide +kernel)
-- metodologie/educatie/2006/08-31-1#art:14: number in the line (+ 2 more, also read wrongly)
theorem par_jump_f4facb8b04be : JumpDefect [(1, 9), (11, 20)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- metodologie/transporturi/2004/11-09#art:6: number in the line (+ 5 more, also read wrongly)
theorem par_jump_9b4c1d41028b : JumpDefect [(1, 9), (11, 12)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- norma/bnr/2007/14#art:1: number in the line
theorem par_jump_9f44e2fbf914 : JumpDefect [(1, 1), (4, 5), (7, 8)]
    [(0, 1, 4), (2, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- metodologie/educatie/2010/08-31-2#art:35: number in the line (+ 1 more, also read wrongly)
theorem par_jump_09de3157917a : JumpDefect [(1, 8), (10, 15)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- metodologie/familie/2023/08-03-1#pre: number in the line
theorem par_jump_52fde69c05e9 : JumpDefect [(1, 1), (4, 6), (9, 13)]
    [(0, 1, 4), (3, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- metodologie/orda/2005/12-07#text: number in the line
theorem par_jump_abd8a1a98f76 : JumpDefect [(1, 1), (3, 4), (12, 12)]
    [(0, 1, 3), (2, 4, 12)] := jumpDefect _ _ (by decide +kernel)
-- metodologie/orda/2007/01-19#text: number in the line (+ 1 more, also read wrongly)
theorem par_jump_5f6845e0f89f : JumpDefect [(2, 2), (6, 6), (10, 10), (12, 12)]
    [(0, 2, 6), (1, 6, 10), (2, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- norma/agricultura/2003/03-03-1#text: number in the line (+ 5 more, also read wrongly)
theorem par_jump_d9afc033b54d : JumpDefect [(1, 7), (9, 9), (11, 11)]
    [(6, 7, 9), (7, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- norma/anaf/2005/04-12#sec:m: number in the line
theorem par_jump_baf9c9968776 : JumpDefect [(1, 1), (44, 44)]
    [(0, 1, 44)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2004/11-17-1#art:4~3: number in the line, items between (+ 2 more, also read wrongly)
theorem par_jump_1c047202e08d : JumpDefect [(1, 2), (5, 5), (111, 111)]
    [(1, 2, 5), (2, 5, 111)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2004/12-29#pre: number in the line
theorem par_jump_74a14cc4f864 : JumpDefect [(16, 16), (18, 18), (20, 21), (26, 27), (36, 36), (39, 39)]
    [(0, 16, 18), (1, 18, 20), (3, 21, 26), (5, 27, 36), (6, 36, 39)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2004/12-29#sec:i~11: not an item number
theorem par_jump_13fc8ffd5395 : JumpDefect [(0, 0), (3, 7)]
    [(0, 0, 3)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2004/12-29#sec:i~29: not an item number
theorem par_jump_8d60222530f9 : JumpDefect [(0, 0), (3, 3)]
    [(0, 0, 3)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2005/01-24#art:3: number in the line (+ 4 more, also read wrongly)
theorem par_jump_b5487eb5b7a7 : JumpDefect [(1, 9), (11, 16), (19, 19)]
    [(8, 9, 11), (14, 16, 19)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2005/01-24#art:1o: number in the line (+ 4 more, also read wrongly)
theorem par_jump_dd3450c7b4f8 : JumpDefect [(28, 28), (30, 32), (41, 41), (44, 46)]
    [(0, 28, 30), (3, 32, 41), (4, 41, 44)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2006/02-21#text: outer and inner list (+ 2 more, also read wrongly)
theorem par_jump_14afb9eab138 : JumpDefect [(1, 7), (10, 10)]
    [(6, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2006/02-21#text: outer and inner list
theorem par_jump_68756630a3a8 : JumpDefect [(1, 7), (13, 13)]
    [(6, 7, 13)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_2f2b24ad9dbc : JumpDefect [(1, 1), (5, 6), (12, 12)]
    [(0, 1, 5), (2, 6, 12)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_710e1c77342a : JumpDefect [(1, 3), (17, 17)]
    [(2, 3, 17)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_67480bd9fb4d : JumpDefect [(1, 3), (21, 21)]
    [(2, 3, 21)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_2b68d7d1b42d : JumpDefect [(1, 1), (5, 10)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_80f6453fb182 : JumpDefect [(1, 2), (31, 31)]
    [(1, 2, 31)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_cb8daf295b66 : JumpDefect [(1, 4), (37, 37)]
    [(3, 4, 37)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_2082b125494f : JumpDefect [(1, 2), (39, 39)]
    [(1, 2, 39)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_dbdb96f57a03 : JumpDefect [(1, 2), (41, 41)]
    [(1, 2, 41)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_cb8ce99ea1bb : JumpDefect [(1, 2), (45, 45)]
    [(1, 2, 45)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_3d43b947f77f : JumpDefect [(1, 2), (47, 47)]
    [(1, 2, 47)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_ac8be25ca060 : JumpDefect [(1, 2), (50, 50)]
    [(1, 2, 50)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_97e17ad739f0 : JumpDefect [(1, 2), (52, 52)]
    [(1, 2, 52)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_ad6be1bec969 : JumpDefect [(1, 2), (53, 53)]
    [(1, 2, 53)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_c61625e5496a : JumpDefect [(1, 2), (54, 54)]
    [(1, 2, 54)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_c8f3de92f2ef : JumpDefect [(1, 2), (55, 55)]
    [(1, 2, 55)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_bd9c9e2b39f2 : JumpDefect [(1, 2), (56, 56)]
    [(1, 2, 56)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_a09fdf441448 : JumpDefect [(1, 2), (57, 57)]
    [(1, 2, 57)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_82eb1a790455 : JumpDefect [(1, 2), (61, 61)]
    [(1, 2, 61)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_45147cc4690b : JumpDefect [(1, 3), (62, 62)]
    [(2, 3, 62)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_364c970b1469 : JumpDefect [(1, 2), (63, 63)]
    [(1, 2, 63)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_ca9d9a08bd51 : JumpDefect [(1, 3), (64, 64)]
    [(2, 3, 64)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_3711e0eb6ba2 : JumpDefect [(1, 2), (67, 67)]
    [(1, 2, 67)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_483fc86383da : JumpDefect [(1, 2), (69, 69)]
    [(1, 2, 69)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_6c8a042e5794 : JumpDefect [(1, 2), (71, 71)]
    [(1, 2, 71)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_17a3501fd6da : JumpDefect [(1, 2), (72, 72)]
    [(1, 2, 72)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_b4dbe2296ed3 : JumpDefect [(1, 2), (74, 74)]
    [(1, 2, 74)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_d261ce3e7cb5 : JumpDefect [(1, 3), (76, 76)]
    [(2, 3, 76)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_681b61b7d5f0 : JumpDefect [(1, 2), (79, 79)]
    [(1, 2, 79)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_182178d42eab : JumpDefect [(1, 3), (81, 81)]
    [(2, 3, 81)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_2586029defdf : JumpDefect [(1, 3), (82, 82)]
    [(2, 3, 82)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_12d645ddf945 : JumpDefect [(1, 3), (83, 83)]
    [(2, 3, 83)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_4ad73f9cba40 : JumpDefect [(1, 3), (84, 84)]
    [(2, 3, 84)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_de81f62ccd5a : JumpDefect [(1, 3), (86, 86)]
    [(2, 3, 86)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_3cda734d911c : JumpDefect [(1, 2), (87, 87)]
    [(1, 2, 87)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_a64568f19afd : JumpDefect [(1, 2), (88, 88)]
    [(1, 2, 88)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_f9bc8c8d4515 : JumpDefect [(1, 3), (89, 89)]
    [(2, 3, 89)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_7dd65d325af0 : JumpDefect [(1, 2), (90, 90)]
    [(1, 2, 90)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_4fdab929c1dc : JumpDefect [(1, 2), (91, 91)]
    [(1, 2, 91)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_40f08a120366 : JumpDefect [(1, 2), (92, 92)]
    [(1, 2, 92)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_5f70b177c43b : JumpDefect [(1, 2), (94, 94)]
    [(1, 2, 94)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_ee815da0dd0e : JumpDefect [(1, 2), (95, 95)]
    [(1, 2, 95)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_64e4cfb602c4 : JumpDefect [(1, 2), (96, 96)]
    [(1, 2, 96)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_f5d095d325d7 : JumpDefect [(1, 1), (97, 97)]
    [(0, 1, 97)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_05e5d46affc7 : JumpDefect [(1, 2), (98, 98)]
    [(1, 2, 98)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2008/06-13#text: outer and inner list
theorem par_jump_cc0e26b7fea1 : JumpDefect [(1, 2), (99, 99)]
    [(1, 2, 99)] := jumpDefect _ _ (by decide +kernel)
-- norma/ansvsa/2011/03-30#art:4~2: number in the line
theorem par_jump_d1eae0bdbc02 : JumpDefect [(1, 12), (14, 15), (18, 20), (23, 24)]
    [(11, 12, 14), (13, 15, 18), (16, 20, 23)] := jumpDefect _ _ (by decide +kernel)
-- norma/asf/2015/14#art:379: number in the line (+ 1 more, also read wrongly)
theorem par_jump_c9f728227c28 : JumpDefect [(2, 2), (5, 8)]
    [(0, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- norma/asf/2024/17#art:1: outer and inner list
theorem par_jump_f8b9bf75f331 : JumpDefect [(1, 4), (11, 13)]
    [(3, 4, 11)] := jumpDefect _ _ (by decide +kernel)
-- norma/asf/2025/14#art:1: outer and inner list
theorem par_jump_11ca18252f0f : JumpDefect [(1, 2), (11, 13)]
    [(1, 2, 11)] := jumpDefect _ _ (by decide +kernel)
-- norma/bnr/1991/371#text: number in the line
theorem par_jump_e56f8ba5874f : JumpDefect [(1, 1), (6, 8), (11, 12), (17, 17)]
    [(0, 1, 6), (3, 8, 11), (5, 12, 17)] := jumpDefect _ _ (by decide +kernel)
-- norma/bnr/1992/10#text: number in the line
theorem par_jump_002717240d1e : JumpDefect [(1, 1), (3, 3), (5, 5), (10, 10)]
    [(0, 1, 3), (1, 3, 5), (2, 5, 10)] := jumpDefect _ _ (by decide +kernel)
-- norma/bnr/1992/2#text: number in the line
theorem par_jump_c55f16009edb : JumpDefect [(1, 2), (4, 4), (7, 7), (9, 10), (13, 13)]
    [(1, 2, 4), (2, 4, 7), (3, 7, 9), (5, 10, 13)] := jumpDefect _ _ (by decide +kernel)
-- norma/bnr/1994/10813#text: number in the line
theorem par_jump_e0e0d150af0f : JumpDefect [(1, 1), (3, 3), (6, 6), (12, 13), (17, 17), (20, 20), (27, 27), (29, 29), (31, 31)]
    [(0, 1, 3), (1, 3, 6), (2, 6, 12), (4, 13, 17), (5, 17, 20), (6, 20, 27), (7, 27, 29), (8, 29, 31)] := jumpDefect _ _ (by decide +kernel)
-- norma/bnr/1995/17#text: number in the line
theorem par_jump_ccd9934f0c9b : JumpDefect [(1, 1), (3, 3), (7, 7), (11, 11)]
    [(0, 1, 3), (1, 3, 7), (2, 7, 11)] := jumpDefect _ _ (by decide +kernel)
-- norma/bnr/2002/1#art:1: number in the line
theorem par_jump_688b01142783 : JumpDefect [(1, 8), (10, 10), (12, 12)]
    [(7, 8, 10), (8, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- norma/bnr/2002/2#art:1: number in the line
theorem par_jump_9ed2eff3d2d4 : JumpDefect [(1, 4), (6, 13)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- norma/bnr/2002/4#art:1: number in the line
theorem par_jump_fbd28649c892 : JumpDefect [(1, 5), (7, 16), (18, 18), (21, 21)]
    [(4, 5, 7), (14, 16, 18), (15, 18, 21)] := jumpDefect _ _ (by decide +kernel)
-- norma/bnr/2002/5#art:1: number in the line
theorem par_jump_bb8a3671ed49 : JumpDefect [(1, 11), (13, 19), (21, 21), (23, 23)]
    [(10, 11, 13), (17, 19, 21), (18, 21, 23)] := jumpDefect _ _ (by decide +kernel)
-- norma/bnr/2004/5#art:2: number in the line
theorem par_jump_9203ce0ed478 : JumpDefect [(1, 10), (12, 24)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- norma/bnr/2006/27#art:1: number in the line
theorem par_jump_db4bf628d8db : JumpDefect [(1, 10), (12, 22)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- norma/bnr/2007/5#art:1: number in the line
theorem par_jump_1b5b4d0f986c : JumpDefect [(1, 4), (6, 26)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- ordin/cnas/2015/547#art:1: number in the line
theorem par_jump_5dd5ceafc7fb : JumpDefect [(1, 1), (3, 44)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- norma/cnas/2000/07-19#art:95: number in the line
theorem par_jump_cde15c1bc13e : JumpDefect [(1, 4), (7, 7), (9, 9), (13, 48)]
    [(3, 4, 7), (4, 7, 9), (5, 9, 13)] := jumpDefect _ _ (by decide +kernel)
-- norma/cnas/2003/01-16#art:24: number in the line
theorem par_jump_63f3fa5bd874 : JumpDefect [(1, 9), (11, 52)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- norma/cnas/2003/01-16#art:24: number in the line
theorem par_jump_e3e6a2e5af77 : JumpDefect [(1, 22), (24, 52)]
    [(21, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- norma/cnas/2004/10-06#text: number in the line
theorem par_jump_30a1260dc3a9 : JumpDefect [(1, 6), (8, 19), (21, 29)]
    [(5, 6, 8), (17, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- norma/cnas/2005/02-03-1#text: number in the line
theorem par_jump_6892e99431b7 : JumpDefect [(5, 5), (7, 7), (10, 10), (15, 15)]
    [(0, 5, 7), (1, 7, 10), (2, 10, 15)] := jumpDefect _ _ (by decide +kernel)
-- norma/cnas/2005/02-03-2#art:3~2: number in the line (+ 1 more, also read wrongly)
theorem par_jump_20848b160b37 : JumpDefect [(1, 9), (12, 12)]
    [(8, 9, 12)] := jumpDefect _ _ (by decide +kernel)
-- norma/cnas/2006/02-01#text: number in the line
theorem par_jump_25501c574451 : JumpDefect [(1, 1), (3, 6), (8, 14), (17, 21), (23, 28)]
    [(0, 1, 3), (4, 6, 8), (11, 14, 17), (16, 21, 23)] := jumpDefect _ _ (by decide +kernel)
-- norma/cnas/2008/03-27#art:15: number in the line (+ 1 more, also read wrongly)
theorem par_jump_305378c22fad : JumpDefect [(1, 25), (27, 28)]
    [(24, 25, 27)] := jumpDefect _ _ (by decide +kernel)
-- norma/cnas/2011/05-31#text: number in the line (+ 2 more, also read wrongly)
theorem par_jump_12f6a8af3dc1 : JumpDefect [(1, 8), (10, 32)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- norma/cnas/2011/05-31#text: number in the line (+ 2 more, also read wrongly)
theorem par_jump_15af07b0e37a : JumpDefect [(1, 8), (10, 37)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- norma/csspp/2006/18#art:1: number in the line
theorem par_jump_460cd41d0c6a : JumpDefect [(1, 2), (4, 4), (6, 6), (8, 11), (13, 14)]
    [(1, 2, 4), (2, 4, 6), (3, 6, 8), (7, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- norma/csspp/2007/14#pre: not an item number
theorem par_jump_99b530b21df7 : JumpDefect [(1, 5), (24, 38)]
    [(4, 5, 24)] := jumpDefect _ _ (by decide +kernel)
-- norma/csspp/2007/14#pre: outer and inner list
theorem par_jump_5fd12345d642 : JumpDefect [(1, 7), (9, 20)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- norma/csspp/2007/31#art:1: number in the line
theorem par_jump_691ad3520b87 : JumpDefect [(1, 1), (4, 8), (11, 11), (13, 18), (20, 23)]
    [(0, 1, 4), (5, 8, 11), (6, 11, 13), (12, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- norma/csspp/2009/21#art:1: outer and inner list
theorem par_jump_4d0bc0e275ae : JumpDefect [(1, 5), (12, 24)]
    [(4, 5, 12)] := jumpDefect _ _ (by decide +kernel)
-- norma/csspp/2009/21#art:1: outer and inner list
theorem par_jump_2b466726ec14 : JumpDefect [(1, 6), (25, 26)]
    [(5, 6, 25)] := jumpDefect _ _ (by decide +kernel)
-- norma/csspp/2012/1#art:unic: number in the line
theorem par_jump_dcedd8d773c5 : JumpDefect [(6, 6), (13, 13), (18, 20), (22, 23), (25, 25), (27, 27), (29, 33)]
    [(0, 6, 13), (1, 13, 18), (4, 20, 22), (6, 23, 25), (7, 25, 27), (8, 27, 29)] := jumpDefect _ _ (by decide +kernel)
-- norma/csspp/2012/19#art:1: outer and inner list
theorem par_jump_59a22c60b1fa : JumpDefect [(1, 2), (33, 36)]
    [(1, 2, 33)] := jumpDefect _ _ (by decide +kernel)
-- norma/csspp/2012/2#art:unic: number in the line
theorem par_jump_e090f07fb49b : JumpDefect [(6, 6), (13, 13), (18, 20), (23, 24), (26, 26), (28, 28), (30, 34)]
    [(0, 6, 13), (1, 13, 18), (4, 20, 23), (6, 24, 26), (7, 26, 28), (8, 28, 30)] := jumpDefect _ _ (by decide +kernel)
-- norma/dezvoltare/2010/04-15#text: number in the line
theorem par_jump_1fbbf6856ab8 : JumpDefect [(1, 12), (14, 21), (23, 23), (25, 26)]
    [(11, 12, 14), (19, 21, 23), (20, 23, 25)] := jumpDefect _ _ (by decide +kernel)
-- norma/economie/2003/02-26#text: number in the line
theorem par_jump_526cda8a5ded : JumpDefect [(7, 7), (18, 18)]
    [(0, 7, 18)] := jumpDefect _ _ (by decide +kernel)
-- norma/finante/1991/63943#text: number in the line
theorem par_jump_5f419f7ccdb2 : JumpDefect [(2, 2), (4, 8), (10, 18), (20, 23)]
    [(0, 2, 4), (5, 8, 10), (14, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- norma/finante/1993/4500#text: number in the line
theorem par_jump_74e6cf71cfe7 : JumpDefect [(1, 1), (3, 5), (8, 9)]
    [(0, 1, 3), (3, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- norma/finante/1994/500#text: number in the line
theorem par_jump_fcf06f256338 : JumpDefect [(2, 3), (14, 14), (17, 17), (26, 26)]
    [(1, 3, 14), (2, 14, 17), (3, 17, 26)] := jumpDefect _ _ (by decide +kernel)
-- norma/finante/1994/8904#text: number in the line
theorem par_jump_3553170d5f31 : JumpDefect [(1, 1), (3, 3), (10, 10), (15, 15), (21, 21), (26, 27)]
    [(0, 1, 3), (1, 3, 10), (2, 10, 15), (3, 15, 21), (4, 21, 26)] := jumpDefect _ _ (by decide +kernel)
-- norma/finante/1997/147-tb#text: number in the line (+ 1 more, also read wrongly)
theorem par_jump_7a6f3ce1ddc7 : JumpDefect [(1, 1), (3, 3), (5, 5), (9, 10), (14, 14), (18, 18)]
    [(0, 1, 3), (1, 3, 5), (2, 5, 9), (4, 10, 14), (5, 14, 18)] := jumpDefect _ _ (by decide +kernel)
-- norma/finante/2005/06-24#text: number in the line
theorem par_jump_ff450136eb36 : JumpDefect [(6, 6), (12, 13), (15, 15), (46, 46)]
    [(0, 6, 12), (2, 13, 15), (3, 15, 46)] := jumpDefect _ _ (by decide +kernel)
-- norma/finante/2008/11-27-2#text: outer and inner list
theorem par_jump_faed21eeb3db : JumpDefect [(1, 6), (28, 44)]
    [(5, 6, 28)] := jumpDefect _ _ (by decide +kernel)
-- norma/finante/2015/08-03#text: outer and inner list
theorem par_jump_f4e2306dafea : JumpDefect [(1, 6), (16, 22)]
    [(5, 6, 16)] := jumpDefect _ _ (by decide +kernel)
-- norma/guvern/1992/03-27#text: number in the line (+ 2 more, also read wrongly)
theorem par_jump_4a6cc3925002 : JumpDefect [(1, 2), (15, 15)]
    [(1, 2, 15)] := jumpDefect _ _ (by decide +kernel)
-- ordin/agricultura/2005/1294#art:1: number in the line
theorem par_jump_ea29666fddf5 : JumpDefect [(1, 1), (21, 21)]
    [(0, 1, 21)] := jumpDefect _ _ (by decide +kernel)
-- norma/guvern/1997/08-21#text: number in the line
theorem par_jump_1b81b4216363 : JumpDefect [(12, 12), (19, 19)]
    [(0, 12, 19)] := jumpDefect _ _ (by decide +kernel)
-- norma/guvern/1999/10-14#sec:c: broken line
theorem par_jump_f47f0565a6f2 : JumpDefect [(1, 4), (24, 24)]
    [(3, 4, 24)] := jumpDefect _ _ (by decide +kernel)
-- norma/guvern/2003/12-18-2#text: number in the line
theorem par_jump_a0df7260cdd4 : JumpDefect [(1, 2), (5, 6), (8, 10), (12, 12)]
    [(1, 2, 5), (3, 6, 8), (6, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- norma/munca/1980/44852#text: number in the line
theorem par_jump_187a62c0f126 : JumpDefect [(23, 23), (29, 31), (33, 33)]
    [(0, 23, 29), (3, 31, 33)] := jumpDefect _ _ (by decide +kernel)
-- norma/sanatate/1993/1002#text: number in the line
theorem par_jump_820d8abcd881 : JumpDefect [(7, 7), (24, 24)]
    [(0, 7, 24)] := jumpDefect _ _ (by decide +kernel)
-- norma/sanatate/1994/250#text: number in the line
theorem par_jump_8ddc51644575 : JumpDefect [(6, 6), (8, 9), (21, 21), (24, 24)]
    [(0, 6, 8), (2, 9, 21), (3, 21, 24)] := jumpDefect _ _ (by decide +kernel)
-- norma/sanatate/2003/09-09#sec:1: number in the line
theorem par_jump_96f94b67cbe7 : JumpDefect [(2, 3), (6, 8)]
    [(1, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- norma/sanatate/2003/09-09#sec:1: number in the line
theorem par_jump_90aad58adc45 : JumpDefect [(1, 1), (3, 6), (8, 21)]
    [(0, 1, 3), (4, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- norma/sanatate/2004/12-23#art:46: number in the line (+ 1 more, also read wrongly)
theorem par_jump_a63b62b4aafc : JumpDefect [(1, 1), (3, 3), (5, 7), (10, 10)]
    [(0, 1, 3), (1, 3, 5), (4, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- og/2022/12#art:4: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_87253043c4fe : JumpDefect [(1, 2), (5, 10)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- norma/sanatate/2006/02-06#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_4c86b6ed9ae4 : JumpDefect [(1, 8), (10, 17)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- norma/sanatate/2006/02-06#text: number in the line
theorem par_jump_57c356dc2ca1 : JumpDefect [(1, 2), (4, 6), (8, 9), (11, 11)]
    [(1, 2, 4), (4, 6, 8), (6, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- norma/sanatate/2009/03-31-1#art:1: number in the line
theorem par_jump_053ead2fb9f1 : JumpDefect [(1, 9), (11, 15), (17, 18)]
    [(8, 9, 11), (13, 15, 17)] := jumpDefect _ _ (by decide +kernel)
-- norma/transporturi/2009/04-03#art:18: number in the line
theorem par_jump_3416cf6bb801 : JumpDefect [(1, 1), (3, 3), (5, 18)]
    [(0, 1, 3), (1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- norma/vama/2002/05-13#text: number in the line
theorem par_jump_a37711e4b652 : JumpDefect [(1, 1), (3, 3), (5, 5), (14, 14), (21, 21), (23, 23), (25, 25), (27, 27), (34, 34), (37, 37), (39, 40), (45, 45), (51, 51), (57, 57), (59, 59), (62, 62), (66, 66), (74, 75), (92, 92), (101, 103), (108, 109), (111, 111), (113, 113), (117, 118), (122, 122), (124, 124), (131, 131), (138, 138)]
    [(0, 1, 3), (1, 3, 5), (2, 5, 14), (3, 14, 21), (4, 21, 23), (5, 23, 25), (6, 25, 27), (7, 27, 34), (8, 34, 37), (9, 37, 39), (11, 40, 45), (12, 45, 51), (13, 51, 57), (14, 57, 59), (15, 59, 62), (16, 62, 66), (17, 66, 74), (19, 75, 92), (20, 92, 101), (23, 103, 108), (25, 109, 111), (26, 111, 113), (27, 113, 117), (29, 118, 122), (30, 122, 124), (31, 124, 131), (32, 131, 138)] := jumpDefect _ _ (by decide +kernel)
-- normativ-tehnic/ne035-06#norma: number in the line (+ 1 more, also read wrongly)
theorem par_jump_6a1eda00f669 : JumpDefect [(1, 1), (20, 20)]
    [(0, 1, 20)] := jumpDefect _ _ (by decide +kernel)
-- og/1993/11#art:3: outer and inner list
theorem par_jump_f72584b7aad7 : JumpDefect [(1, 3), (8, 21)]
    [(2, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- og/1997/53#art:1: number in the line
theorem par_jump_0d7ec299f6ee : JumpDefect [(1, 29), (31, 50), (52, 53), (55, 56)]
    [(28, 29, 31), (48, 50, 52), (50, 53, 55)] := jumpDefect _ _ (by decide +kernel)
-- og/1997/61#art:1: number in the line
theorem par_jump_c7cc6bc91e8f : JumpDefect [(1, 3), (5, 6), (8, 15), (18, 20), (22, 23), (25, 28)]
    [(2, 3, 5), (4, 6, 8), (12, 15, 18), (15, 20, 22), (17, 23, 25)] := jumpDefect _ _ (by decide +kernel)
-- og/1998/40#art:1: number in the line
theorem par_jump_80149bf9c550 : JumpDefect [(1, 8), (10, 10), (12, 12), (17, 17), (19, 19)]
    [(7, 8, 10), (8, 10, 12), (9, 12, 17), (10, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- og/1998/73#art:1: number in the line
theorem par_jump_4602a7128ce2 : JumpDefect [(1, 8), (10, 10), (12, 23)]
    [(7, 8, 10), (8, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- og/1998/89#art:1: number in the line
theorem par_jump_a50cf3bfb736 : JumpDefect [(1, 19), (21, 24), (26, 29)]
    [(18, 19, 21), (22, 24, 26)] := jumpDefect _ _ (by decide +kernel)
-- og/1999/108#art:1: number in the line
theorem par_jump_6b39b961c656 : JumpDefect [(1, 5), (7, 42), (44, 48), (50, 51)]
    [(4, 5, 7), (40, 42, 44), (45, 48, 50)] := jumpDefect _ _ (by decide +kernel)
-- og/2000/111#art:1: number in the line
theorem par_jump_48b755a9049f : JumpDefect [(1, 17), (19, 23)]
    [(16, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- og/2000/58#art:1: outer and inner list
theorem par_jump_89d5426176aa : JumpDefect [(1, 4), (21, 25)]
    [(3, 4, 21)] := jumpDefect _ _ (by decide +kernel)
-- og/2000/98#art:1: number in the line
theorem par_jump_629941592328 : JumpDefect [(1, 6), (9, 9), (11, 11), (17, 17)]
    [(5, 6, 9), (6, 9, 11), (7, 11, 17)] := jumpDefect _ _ (by decide +kernel)
-- og/2001/61#art:1: number in the line
theorem par_jump_83bbb42242ca : JumpDefect [(1, 16), (18, 28), (30, 32), (34, 39)]
    [(15, 16, 18), (26, 28, 30), (29, 32, 34)] := jumpDefect _ _ (by decide +kernel)
-- og/2001/61#art:1: outer and inner list, number in the line
theorem par_jump_f16a6ec5f2e2 : JumpDefect [(1, 3), (40, 42), (44, 44), (46, 46)]
    [(2, 3, 40), (5, 42, 44), (6, 44, 46)] := jumpDefect _ _ (by decide +kernel)
-- og/2001/72#art:1: number in the line
theorem par_jump_ddd50788393f : JumpDefect [(1, 2), (4, 10), (12, 13), (15, 16)]
    [(1, 2, 4), (8, 10, 12), (10, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- og/2002/38#art:1: outer and inner list
theorem par_jump_9d10c0807a9e : JumpDefect [(1, 1), (94, 111)]
    [(0, 1, 94)] := jumpDefect _ _ (by decide +kernel)
-- og/2002/62#art:1: outer and inner list, number in the line
theorem par_jump_8d160507bf16 : JumpDefect [(1, 3), (10, 11), (13, 16)]
    [(2, 3, 10), (4, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- og/2003/32#art:1: number in the line
theorem par_jump_3b4fb4781914 : JumpDefect [(1, 6), (8, 10), (13, 15)]
    [(5, 6, 8), (8, 10, 13)] := jumpDefect _ _ (by decide +kernel)
-- og/2003/40#art:1: number in the line
theorem par_jump_aa32516321db : JumpDefect [(1, 2), (5, 12), (14, 15), (17, 20), (22, 22), (24, 26), (29, 37), (40, 43), (45, 46), (48, 49)]
    [(1, 2, 5), (9, 12, 14), (11, 15, 17), (15, 20, 22), (16, 22, 24), (19, 26, 29), (28, 37, 40), (32, 43, 45), (34, 46, 48)] := jumpDefect _ _ (by decide +kernel)
-- og/2004/43#art:1: number in the line
theorem par_jump_db0479366244 : JumpDefect [(1, 1), (3, 28)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- og/2004/62#art:1: items between
theorem par_jump_fea1721fa711 : JumpDefect [(2, 3), (8, 8)]
    [(1, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- og/2004/8#art:1: outer and inner list
theorem par_jump_b80751cf8c16 : JumpDefect [(1, 2), (10, 14)]
    [(1, 2, 10)] := jumpDefect _ _ (by decide +kernel)
-- og/2006/31#art:1: outer and inner list
theorem par_jump_1b837ba25a50 : JumpDefect [(1, 3), (8, 41)]
    [(2, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- og/2008/27#art:1: outer and inner list
theorem par_jump_4419ec65f30e : JumpDefect [(1, 3), (10, 31)]
    [(2, 3, 10)] := jumpDefect _ _ (by decide +kernel)
-- og/2011/28#art:1: number in the line
theorem par_jump_55bb19dc2235 : JumpDefect [(1, 8), (11, 12), (14, 16), (18, 18)]
    [(7, 8, 11), (9, 12, 14), (12, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- og/2012/15#art:1: outer and inner list
theorem par_jump_aecaf53861d0 : JumpDefect [(1, 2), (15, 24)]
    [(1, 2, 15)] := jumpDefect _ _ (by decide +kernel)
-- og/2012/15#art:1: outer and inner list
theorem par_jump_69995b7ca22d : JumpDefect [(1, 4), (25, 29)]
    [(3, 4, 25)] := jumpDefect _ _ (by decide +kernel)
-- og/2012/15#art:1: items between
theorem par_jump_9a7725d93528 : JumpDefect [(6, 6), (12, 12)]
    [(0, 6, 12)] := jumpDefect _ _ (by decide +kernel)
-- og/2013/8#art:1: outer and inner list
theorem par_jump_ab5e56a46d1b : JumpDefect [(1, 4), (20, 47)]
    [(3, 4, 20)] := jumpDefect _ _ (by decide +kernel)
-- og/2013/8#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_71d8caee173d : JumpDefect [(1, 3), (48, 48)]
    [(2, 3, 48)] := jumpDefect _ _ (by decide +kernel)
-- og/2013/8#art:1: outer and inner list
theorem par_jump_fb5f1ac78f9e : JumpDefect [(1, 2), (49, 94)]
    [(1, 2, 49)] := jumpDefect _ _ (by decide +kernel)
-- og/2015/43#art:1: outer and inner list
theorem par_jump_46fcbf8aaad8 : JumpDefect [(1, 2), (15, 37)]
    [(1, 2, 15)] := jumpDefect _ _ (by decide +kernel)
-- og/2020/5#art:1: outer and inner list
theorem par_jump_243633cb3631 : JumpDefect [(1, 4), (12, 18)]
    [(3, 4, 12)] := jumpDefect _ _ (by decide +kernel)
-- og/2020/6#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_187ddee309b1 : JumpDefect [(1, 2), (8, 10)]
    [(1, 2, 8)] := jumpDefect _ _ (by decide +kernel)
-- og/2020/6#art:1: outer and inner list
theorem par_jump_46845eb97940 : JumpDefect [(1, 2), (11, 16)]
    [(1, 2, 11)] := jumpDefect _ _ (by decide +kernel)
-- og/2022/12#art:4: outer and inner list
theorem par_jump_234c5b2566d7 : JumpDefect [(1, 5), (9, 13)]
    [(4, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- og/2022/16#art:1: number in the line
theorem par_jump_0f837e5d606e : JumpDefect [(1, 2), (8, 8), (17, 17)]
    [(1, 2, 8), (2, 8, 17)] := jumpDefect _ _ (by decide +kernel)
-- og/2023/26#art:2: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_05483f7562a8 : JumpDefect [(1, 2), (12, 14)]
    [(1, 2, 12)] := jumpDefect _ _ (by decide +kernel)
-- og/2023/26#art:2: outer and inner list
theorem par_jump_0de63a663351 : JumpDefect [(1, 3), (25, 30)]
    [(2, 3, 25)] := jumpDefect _ _ (by decide +kernel)
-- og/2025/22#art:1: outer and inner list
theorem par_jump_278da58c81d1 : JumpDefect [(1, 2), (19, 27)]
    [(1, 2, 19)] := jumpDefect _ _ (by decide +kernel)
-- regulament/anre/2013/04-17#art:9: number in the line
theorem par_jump_253e0315e26f : JumpDefect [(1, 10), (12, 18)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- ordin/agricultura/2001/86#art:1: number in the line
theorem par_jump_677372f94dc1 : JumpDefect [(1, 1), (3, 6), (9, 13)]
    [(0, 1, 3), (4, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- ordin/agricultura/2002/50#art:1: number in the line
theorem par_jump_fb58927af6d6 : JumpDefect [(1, 4), (6, 9), (12, 12)]
    [(3, 4, 6), (7, 9, 12)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2020/2089#art:1: outer and inner list
theorem par_jump_3ce24aa939e6 : JumpDefect [(1, 3), (18, 18)]
    [(2, 3, 18)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2021/1421#art:1: outer and inner list
theorem par_jump_c45e18757327 : JumpDefect [(1, 5), (34, 34)]
    [(4, 5, 34)] := jumpDefect _ _ (by decide +kernel)
-- ordin/agricultura/2003/741#art:1: items between, number in the line
theorem par_jump_beb62a312771 : JumpDefect [(1, 4), (13, 13), (15, 15)]
    [(3, 4, 13), (4, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- ordin/agricultura/2004/615#art:6: not an item number
theorem par_jump_d9d5e349ccb6 : JumpDefect [(43, 43), (46, 47)]
    [(0, 43, 46)] := jumpDefect _ _ (by decide +kernel)
-- ordin/agricultura/2005/1151#art:1: items between
theorem par_jump_1be4d8c09cbb : JumpDefect [(1, 2), (57, 59)]
    [(1, 2, 57)] := jumpDefect _ _ (by decide +kernel)
-- ordin/agricultura/2007/441#art:1: outer and inner list
theorem par_jump_d9e6952bf96c : JumpDefect [(1, 6), (8, 45)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- ordin/agricultura/2010/150#art:2: number in the line
theorem par_jump_c24a41a606ab : JumpDefect [(1, 1), (3, 4), (6, 11)]
    [(0, 1, 3), (2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- ordin/agricultura/2015/737#art:1: broken line
theorem par_jump_78a4bd2455c1 : JumpDefect [(1, 1), (5, 14)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
-- ordin/agricultura/2021/81#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_edcb8fd795d6 : JumpDefect [(1, 3), (8, 11)]
    [(2, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- ordin/agricultura/2022/326#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_1c560a60b7f5 : JumpDefect [(1, 3), (7, 12)]
    [(2, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- ordin/agricultura/2023/196#art:1: outer and inner list
theorem par_jump_c1b7ca81aa62 : JumpDefect [(1, 2), (19, 21)]
    [(1, 2, 19)] := jumpDefect _ _ (by decide +kernel)
-- ordin/agricultura/2025/42#art:1: outer and inner list
theorem par_jump_5b85df64dced : JumpDefect [(1, 2), (46, 46)]
    [(1, 2, 46)] := jumpDefect _ _ (by decide +kernel)
-- ordin/agricultura/2025/42#art:1: outer and inner list
theorem par_jump_d62663b08614 : JumpDefect [(1, 2), (47, 52)]
    [(1, 2, 47)] := jumpDefect _ _ (by decide +kernel)
-- ordin/agricultura/2025/42#art:1: outer and inner list
theorem par_jump_62a5fba150ed : JumpDefect [(1, 2), (64, 89)]
    [(1, 2, 64)] := jumpDefect _ _ (by decide +kernel)
-- ordin/agricultura/2026/44#art:1: outer and inner list
theorem par_jump_5bd06c8f672b : JumpDefect [(1, 2), (46, 83)]
    [(1, 2, 46)] := jumpDefect _ _ (by decide +kernel)
-- procedura/anaf/2006/07-21#text: number in the line
theorem par_jump_7437bdc02a98 : JumpDefect [(1, 4), (6, 6), (8, 8), (10, 11), (15, 15), (19, 21)]
    [(3, 4, 6), (4, 6, 8), (5, 8, 10), (7, 11, 15), (8, 15, 19)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anaf/2007/7616#art:1: number in the line
theorem par_jump_9a62bf81879d : JumpDefect [(1, 18), (20, 34)]
    [(17, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anaf/2010/1931#art:1: outer and inner list
theorem par_jump_ceb65db70e2e : JumpDefect [(1, 11), (15, 19)]
    [(10, 11, 15)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anaf/2010/2559#art:1: items between (+ 1 more, also read wrongly)
theorem par_jump_fe412cc37387 : JumpDefect [(1, 3), (28, 28)]
    [(2, 3, 28)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anaf/2011/2351#art:1: items between
theorem par_jump_d184a33a3e76 : JumpDefect [(1, 7), (35, 35)]
    [(6, 7, 35)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anaf/2013/195#art:1: items between
theorem par_jump_61de50ea3a77 : JumpDefect [(1, 2), (63, 64)]
    [(1, 2, 63)] := jumpDefect _ _ (by decide +kernel)
-- procedura/anaf/2012/09-28#text: number in the line
theorem par_jump_8c10b7606da4 : JumpDefect [(1, 2), (10, 10), (12, 13)]
    [(1, 2, 10), (2, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anaf/2016/2329#art:2: number in the line
theorem par_jump_9e576896175d : JumpDefect [(4, 6), (8, 9), (11, 11), (16, 17), (21, 23)]
    [(2, 6, 8), (4, 9, 11), (5, 11, 16), (7, 17, 21)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anaf/2017/1232#art:1: not an item number, number in the line, items between
theorem par_jump_21bbc4d1d804 : JumpDefect [(1, 2), (17, 18), (21, 21), (25, 30), (32, 32), (48, 48), (54, 54), (117, 117), (119, 119)]
    [(1, 2, 17), (3, 18, 21), (4, 21, 25), (10, 30, 32), (11, 32, 48), (12, 48, 54), (13, 54, 117), (14, 117, 119)] := jumpDefect _ _ (by decide +kernel)
-- ordin/ancpi/2023/1255#art:1: outer and inner list
theorem par_jump_1b12980d0851 : JumpDefect [(1, 3), (27, 42)]
    [(2, 3, 27)] := jumpDefect _ _ (by decide +kernel)
-- ordin/ancpi/2024/741#art:1: outer and inner list
theorem par_jump_d63fb6e72988 : JumpDefect [(1, 2), (43, 44)]
    [(1, 2, 43)] := jumpDefect _ _ (by decide +kernel)
-- ordin/ancpi/2024/741#art:1: outer and inner list
theorem par_jump_50922bcd50d9 : JumpDefect [(1, 3), (45, 45)]
    [(2, 3, 45)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anre/2009/68#art:1: outer and inner list
theorem par_jump_bfb1bff4335d : JumpDefect [(1, 1), (52, 53)]
    [(0, 1, 52)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anre/2009/68#art:1: outer and inner list
theorem par_jump_cdf1373c67fa : JumpDefect [(1, 1), (54, 54)]
    [(0, 1, 54)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anre/2009/68#art:1: outer and inner list
theorem par_jump_3b8c2238b38f : JumpDefect [(1, 1), (55, 55)]
    [(0, 1, 55)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anre/2009/68#art:1: outer and inner list
theorem par_jump_9eecd6dcd2b3 : JumpDefect [(1, 1), (56, 56)]
    [(0, 1, 56)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anre/2012/11#art:1: number in the line
theorem par_jump_216f6873b2f8 : JumpDefect [(1, 23), (25, 68)]
    [(22, 23, 25)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anre/2014/68#art:1: number in the line
theorem par_jump_78456742a3cb : JumpDefect [(1, 2), (4, 4), (8, 10)]
    [(1, 2, 4), (2, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2020/2089#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_c8e14ddea573 : JumpDefect [(1, 3), (12, 12)]
    [(2, 3, 12)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anre/2017/3#art:1: items between (+ 1 more, also read wrongly)
theorem par_jump_d238e17c04d7 : JumpDefect [(1, 4), (25, 25)]
    [(3, 4, 25)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anre/2019/17#art:1: outer and inner list
theorem par_jump_84c224c9dbf0 : JumpDefect [(1, 1), (9, 13)]
    [(0, 1, 9)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anre/2023/85#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_7c186e42afa0 : JumpDefect [(1, 3), (7, 13)]
    [(2, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anrm/2001/150#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_d939b2c53b20 : JumpDefect [(1, 5), (15, 19)]
    [(4, 5, 15)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anrm/2001/150#art:1: outer and inner list
theorem par_jump_c31a303aec93 : JumpDefect [(1, 4), (20, 20)]
    [(3, 4, 20)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anrm/2009/221#art:1: number in the line
theorem par_jump_ab8bf6344b60 : JumpDefect [(1, 6), (8, 11), (13, 13)]
    [(5, 6, 8), (9, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- ordin/anrm/2010/15#art:1: number in the line
theorem par_jump_294ff2ac8a65 : JumpDefect [(1, 21), (23, 23)]
    [(20, 21, 23)] := jumpDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2006/174#text: number in the line
theorem par_jump_18a89205ab1f : JumpDefect [(3, 3), (9, 11), (14, 14), (17, 20)]
    [(0, 3, 9), (3, 11, 14), (4, 14, 17)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2023/1114#art:1: outer and inner list
theorem par_jump_6a75985b1afb : JumpDefect [(1, 5), (24, 24)]
    [(4, 5, 24)] := jumpDefect _ _ (by decide +kernel)
-- ordin/mediu/2020/1347#art:1: outer and inner list
theorem par_jump_0fa236e199f7 : JumpDefect [(1, 1), (35, 35)]
    [(0, 1, 35)] := jumpDefect _ _ (by decide +kernel)
-- oug/2001/93#art:1: number in the line
theorem par_jump_ca8f138b14a4 : JumpDefect [(1, 6), (8, 16)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2010/23#art:1: outer and inner list
theorem par_jump_2c443d665388 : JumpDefect [(1, 3), (27, 27)]
    [(2, 3, 27)] := jumpDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2014/166#art:1: outer and inner list
theorem par_jump_bd861e8e3829 : JumpDefect [(1, 2), (7, 16)]
    [(1, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2015/142#art:1: outer and inner list
theorem par_jump_c2f12b998b5b : JumpDefect [(1, 2), (12, 32)]
    [(1, 2, 12)] := jumpDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2017/112#art:1: outer and inner list
theorem par_jump_f7b5639b19c1 : JumpDefect [(1, 5), (23, 24)]
    [(4, 5, 23)] := jumpDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2018/124#art:1: outer and inner list
theorem par_jump_c30c9e0258a0 : JumpDefect [(1, 8), (16, 16)]
    [(7, 8, 16)] := jumpDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2019/106#art:1: outer and inner list
theorem par_jump_99e31637f254 : JumpDefect [(1, 12), (16, 16)]
    [(11, 12, 16)] := jumpDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2019/106#art:1: outer and inner list
theorem par_jump_f4f38929b543 : JumpDefect [(1, 5), (17, 22)]
    [(4, 5, 17)] := jumpDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2019/106#art:1: outer and inner list
theorem par_jump_7cce945ede88 : JumpDefect [(1, 3), (23, 27)]
    [(2, 3, 23)] := jumpDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2019/106#art:1: outer and inner list
theorem par_jump_76ef902370e3 : JumpDefect [(1, 4), (28, 28)]
    [(3, 4, 28)] := jumpDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2019/107#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_69488fd4bffd : JumpDefect [(1, 1), (28, 28)]
    [(0, 1, 28)] := jumpDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2019/107#art:1: outer and inner list
theorem par_jump_a02b28c405c9 : JumpDefect [(1, 2), (34, 36)]
    [(1, 2, 34)] := jumpDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2019/107#art:1: outer and inner list
theorem par_jump_7f49c82cc43d : JumpDefect [(1, 6), (37, 37)]
    [(5, 6, 37)] := jumpDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2020/111#art:1: outer and inner list
theorem par_jump_839f26eb1228 : JumpDefect [(1, 8), (11, 12)]
    [(7, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2022/42#art:1: outer and inner list
theorem par_jump_bab51dfd6018 : JumpDefect [(1, 2), (34, 54)]
    [(1, 2, 34)] := jumpDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2022/66#art:1: outer and inner list
theorem par_jump_b22337fdd8c9 : JumpDefect [(1, 3), (9, 17)]
    [(2, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- ordin/ansvsa/2023/174#art:1: outer and inner list
theorem par_jump_e2940f6a44d3 : JumpDefect [(1, 4), (16, 21)]
    [(3, 4, 16)] := jumpDefect _ _ (by decide +kernel)
-- ordin/aspaas/2025/392#art:1: items between
theorem par_jump_4d95c7d3a7b7 : JumpDefect [(1, 2), (7, 7), (14, 14)]
    [(1, 2, 7), (2, 7, 14)] := jumpDefect _ _ (by decide +kernel)
-- ordin/bnr/2004/5#art:2: number in the line
theorem par_jump_2faed720f396 : JumpDefect [(1, 10), (12, 14)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- regulament/bnr/2010/13#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_30b91627a56c : JumpDefect [(1, 19), (21, 29)]
    [(18, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- ordin/bnr/2020/7#art:1: number in the line
theorem par_jump_db2c2416cd09 : JumpDefect [(1, 1), (3, 3), (5, 5), (7, 7), (9, 9), (11, 11), (13, 13), (15, 15), (17, 17), (19, 19), (21, 21)]
    [(0, 1, 3), (1, 3, 5), (2, 5, 7), (3, 7, 9), (4, 9, 11), (5, 11, 13), (6, 13, 15), (7, 15, 17), (8, 17, 19), (9, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- ordin/bnr/2021/5#art:2: outer and inner list
theorem par_jump_f52587a418f0 : JumpDefect [(1, 4), (10, 12)]
    [(3, 4, 10)] := jumpDefect _ _ (by decide +kernel)
-- ordin/cnas/2008/162#art:1: outer and inner list
theorem par_jump_9e4bc145cf5e : JumpDefect [(1, 2), (9, 14)]
    [(1, 2, 9)] := jumpDefect _ _ (by decide +kernel)
-- ordin/cnas/2008/438#art:2: number in the line
theorem par_jump_2611918969a5 : JumpDefect [(1, 11), (14, 15)]
    [(10, 11, 14)] := jumpDefect _ _ (by decide +kernel)
-- ordin/cnas/2016/736#art:1: number in the line
theorem par_jump_f95b31cb772d : JumpDefect [(1, 10), (20, 20)]
    [(9, 10, 20)] := jumpDefect _ _ (by decide +kernel)
-- ordin/cnas/2016/736#art:1: outer and inner list
theorem par_jump_e01cc4a56f0e : JumpDefect [(1, 1), (33, 73)]
    [(0, 1, 33)] := jumpDefect _ _ (by decide +kernel)
-- ordin/cnas/2023/774#art:1: outer and inner list
theorem par_jump_e30bb5e06fab : JumpDefect [(1, 6), (25, 25)]
    [(5, 6, 25)] := jumpDefect _ _ (by decide +kernel)
-- ordin/cnas/2023/774#art:1: outer and inner list
theorem par_jump_2123c4a090aa : JumpDefect [(1, 5), (26, 26)]
    [(4, 5, 26)] := jumpDefect _ _ (by decide +kernel)
-- ordin/cnas/2023/774#art:1: outer and inner list
theorem par_jump_7c4c4326c8eb : JumpDefect [(1, 30), (39, 45)]
    [(29, 30, 39)] := jumpDefect _ _ (by decide +kernel)
-- ordin/cnas/2025/1272#art:1: outer and inner list
theorem par_jump_f373562c43e5 : JumpDefect [(1, 2), (16, 22)]
    [(1, 2, 16)] := jumpDefect _ _ (by decide +kernel)
-- ordin/cnas/2026/981#art:1: outer and inner list
theorem par_jump_b7c84fda82ec : JumpDefect [(1, 1), (45, 53)]
    [(0, 1, 45)] := jumpDefect _ _ (by decide +kernel)
-- ordin/cncan/2004/294#art:1: outer and inner list
theorem par_jump_421919a2a617 : JumpDefect [(1, 3), (12, 14)]
    [(2, 3, 12)] := jumpDefect _ _ (by decide +kernel)
-- regulament/cnvm/2006/31#art:5: number in the line
theorem par_jump_9e748751c937 : JumpDefect [(1, 11), (13, 27)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- regulament/cnvm/2009/4#art:5: number in the line
theorem par_jump_2cb979da5eee : JumpDefect [(1, 3), (5, 13), (15, 20), (22, 22)]
    [(2, 3, 5), (11, 13, 15), (17, 20, 22)] := jumpDefect _ _ (by decide +kernel)
-- ordin/cnvm/2010/75#text: number in the line
theorem par_jump_77ed00774e0d : JumpDefect [(2, 2), (9, 9), (14, 14)]
    [(0, 2, 9), (1, 9, 14)] := jumpDefect _ _ (by decide +kernel)
-- ordin/comunicatii/1998/17#art:15: number in the line
theorem par_jump_f1a8cb8b4046 : JumpDefect [(1, 3), (5, 5), (8, 10)]
    [(2, 3, 5), (3, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- ordin/concurenta/2002/103#art:5~2: number in the line
theorem par_jump_f6bd413f1f31 : JumpDefect [(13, 19), (21, 26), (28, 30)]
    [(6, 19, 21), (12, 26, 28)] := jumpDefect _ _ (by decide +kernel)
-- ordin/csa/2011/10#art:1: number in the line
theorem par_jump_21b6aae86a1c : JumpDefect [(1, 2), (5, 8), (10, 11), (13, 13), (15, 15)]
    [(1, 2, 5), (5, 8, 10), (7, 11, 13), (8, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- ordin/cultura/2020/3461#art:1: outer and inner list
theorem par_jump_59f6ba44c05b : JumpDefect [(1, 4), (8, 12)]
    [(3, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- ordin/cultura/2022/3227#art:1: outer and inner list
theorem par_jump_c3105c1806a5 : JumpDefect [(1, 8), (20, 22)]
    [(7, 8, 20)] := jumpDefect _ _ (by decide +kernel)
-- ordin/dezvoltare/2002/238#art:1: number in the line
theorem par_jump_96b2790c4c13 : JumpDefect [(1, 11), (15, 18)]
    [(10, 11, 15)] := jumpDefect _ _ (by decide +kernel)
-- ordin/dezvoltare/2009/119#art:1: outer and inner list
theorem par_jump_e36e575dc6b9 : JumpDefect [(1, 3), (13, 56)]
    [(2, 3, 13)] := jumpDefect _ _ (by decide +kernel)
-- ordin/dezvoltare/2009/440#art:1: outer and inner list
theorem par_jump_7106def0e151 : JumpDefect [(1, 2), (10, 16)]
    [(1, 2, 10)] := jumpDefect _ _ (by decide +kernel)
-- ordin/economie/1997/1623#art:16: number in the line
theorem par_jump_5e3e8edc14ed : JumpDefect [(2, 6), (19, 27), (31, 31)]
    [(4, 6, 19), (13, 27, 31)] := jumpDefect _ _ (by decide +kernel)
-- ordin/economie/2003/210#art:1: number in the line
theorem par_jump_71c2e845876d : JumpDefect [(1, 5), (8, 11)]
    [(4, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- ordin/economie/2004/470#art:1: number in the line
theorem par_jump_5e58c30ba11f : JumpDefect [(1, 22), (24, 32)]
    [(21, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- ordin/educatie/1998/5134#text: number in the line
theorem par_jump_c09fb32f558f : JumpDefect [(2, 3), (19, 19)]
    [(1, 3, 19)] := jumpDefect _ _ (by decide +kernel)
-- ordin/educatie/1999/5124#text: number in the line
theorem par_jump_2f1618bc75cf : JumpDefect [(3, 3), (7, 7), (25, 25)]
    [(0, 3, 7), (1, 7, 25)] := jumpDefect _ _ (by decide +kernel)
-- ordin/educatie/2005/3632#art:1: number in the line
theorem par_jump_a42c5778130b : JumpDefect [(20, 20), (22, 22), (232, 232), (234, 234)]
    [(0, 20, 22), (1, 22, 232), (2, 232, 234)] := jumpDefect _ _ (by decide +kernel)
-- oug/2005/29#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_20775886daf9 : JumpDefect [(1, 3), (14, 14)]
    [(2, 3, 14)] := jumpDefect _ _ (by decide +kernel)
-- ordin/educatie/2008/4381#art:1: number in the line
theorem par_jump_756eaa4b2b51 : JumpDefect [(1, 1), (3, 3), (5, 19), (21, 21), (23, 24), (26, 26), (28, 28), (30, 31), (33, 35), (37, 38)]
    [(0, 1, 3), (1, 3, 5), (16, 19, 21), (17, 21, 23), (19, 24, 26), (20, 26, 28), (21, 28, 30), (23, 31, 33), (26, 35, 37)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2008/264#art:1: outer and inner list
theorem par_jump_73cc7197a19a : JumpDefect [(1, 4), (13, 13)]
    [(3, 4, 13)] := jumpDefect _ _ (by decide +kernel)
-- ordin/interne/2017/58#art:2: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_0860bddb723c : JumpDefect [(1, 2), (14, 16)]
    [(1, 2, 14)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2020/1353#art:1: outer and inner list
theorem par_jump_b1e5dc9d5aaa : JumpDefect [(1, 5), (15, 15)]
    [(4, 5, 15)] := jumpDefect _ _ (by decide +kernel)
-- ordin/interne/2018/83#art:1: outer and inner list
theorem par_jump_b07142c1a244 : JumpDefect [(1, 8), (38, 38)]
    [(7, 8, 38)] := jumpDefect _ _ (by decide +kernel)
-- regulament/asf/2021/3#art:1: outer and inner list
theorem par_jump_ae190abe0217 : JumpDefect [(1, 3), (50, 50)]
    [(2, 3, 50)] := jumpDefect _ _ (by decide +kernel)
-- ordin/educatie/2010/5239#art:1: outer and inner list
theorem par_jump_82057abf280b : JumpDefect [(1, 1), (53, 53)]
    [(0, 1, 53)] := jumpDefect _ _ (by decide +kernel)
-- ordin/educatie/2013/5397#art:1: outer and inner list
theorem par_jump_8cc812857223 : JumpDefect [(1, 2), (8, 18)]
    [(1, 2, 8)] := jumpDefect _ _ (by decide +kernel)
-- ordin/educatie/2013/5397#art:1: outer and inner list
theorem par_jump_bb03a1e0a815 : JumpDefect [(1, 4), (19, 30)]
    [(3, 4, 19)] := jumpDefect _ _ (by decide +kernel)
-- ordin/educatie/2014/3240#art:1: items between
theorem par_jump_a59d4ffea709 : JumpDefect [(3, 3), (8, 8), (14, 14)]
    [(0, 3, 8), (1, 8, 14)] := jumpDefect _ _ (by decide +kernel)
-- ordin/educatie/2016/5386#art:1: outer and inner list
theorem par_jump_81961feb7495 : JumpDefect [(1, 4), (22, 30)]
    [(3, 4, 22)] := jumpDefect _ _ (by decide +kernel)
-- ordin/educatie/2017/3367#art:1: items between
theorem par_jump_54935049f0cf : JumpDefect [(7, 7), (10, 10), (12, 12)]
    [(0, 7, 10), (1, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- ordin/educatie/2020/4302#art:1: items between
theorem par_jump_6c3065747173 : JumpDefect [(1, 1), (3, 3), (5, 5), (8, 8)]
    [(0, 1, 3), (1, 3, 5), (2, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- ordin/finante/1994/746#text: outer and inner list
theorem par_jump_1b7295e2db59 : JumpDefect [(1, 18), (25, 47)]
    [(17, 18, 25)] := jumpDefect _ _ (by decide +kernel)
-- ordin/finante/2000/672#art:1: number in the line
theorem par_jump_a2007040d43e : JumpDefect [(1, 6), (8, 19), (21, 28)]
    [(5, 6, 8), (17, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- ordin/finante/2004/1863#art:1: number in the line
theorem par_jump_0e16bcb080d2 : JumpDefect [(1, 1), (6, 7), (10, 10), (14, 14)]
    [(0, 1, 6), (2, 7, 10), (3, 10, 14)] := jumpDefect _ _ (by decide +kernel)
-- ordin/finante/2005/762#art:1: number in the line
theorem par_jump_dda59170e1f9 : JumpDefect [(1, 3), (5, 6), (8, 8)]
    [(2, 3, 5), (4, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- ordin/finante/2007/1946#art:1: number in the line
theorem par_jump_95d8a6ba4e6e : JumpDefect [(1, 4), (6, 6), (10, 10), (12, 19), (21, 30)]
    [(3, 4, 6), (4, 6, 10), (5, 10, 12), (13, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- ordin/finante/2009/3418#art:1: outer and inner list, number in the line
theorem par_jump_3d0b1f19ac09 : JumpDefect [(1, 1), (29, 29), (32, 33), (35, 37)]
    [(0, 1, 29), (1, 29, 32), (3, 33, 35)] := jumpDefect _ _ (by decide +kernel)
-- ordin/finante/2009/3418#art:1: items between, number in the line
theorem par_jump_17906efa156f : JumpDefect [(1, 2), (57, 57), (61, 61)]
    [(1, 2, 57), (2, 57, 61)] := jumpDefect _ _ (by decide +kernel)
-- ordin/finante/2011/2230#art:1: outer and inner list
theorem par_jump_3b26b32f448b : JumpDefect [(1, 1), (6, 9)]
    [(0, 1, 6)] := jumpDefect _ _ (by decide +kernel)
-- ordin/finante/2013/1349#art:1: number in the line
theorem par_jump_32827c3e0779 : JumpDefect [(1, 5), (7, 31)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- ordin/finante/2015/178#art:1: outer and inner list
theorem par_jump_9ab41166afd3 : JumpDefect [(1, 6), (9, 17)]
    [(5, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- ordin/finante/2015/4160#art:1: outer and inner list
theorem par_jump_807c04619824 : JumpDefect [(1, 3), (599, 599)]
    [(2, 3, 599)] := jumpDefect _ _ (by decide +kernel)
-- ordin/finante/2015/4160#art:1: outer and inner list
theorem par_jump_8972807b2628 : JumpDefect [(1, 5), (600, 600)]
    [(4, 5, 600)] := jumpDefect _ _ (by decide +kernel)
-- ordin/finante/2015/4160#art:1: outer and inner list
theorem par_jump_1827c0b4c8b1 : JumpDefect [(1, 21), (601, 601)]
    [(20, 21, 601)] := jumpDefect _ _ (by decide +kernel)
-- ordin/finante/2019/2677#art:1: outer and inner list
theorem par_jump_818531740b6a : JumpDefect [(1, 1), (7, 10)]
    [(0, 1, 7)] := jumpDefect _ _ (by decide +kernel)
-- ordin/finante/2023/2043#art:1: number in the line
theorem par_jump_ad594a28cac4 : JumpDefect [(1, 1), (4, 5), (8, 8)]
    [(0, 1, 4), (2, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- ordin/fonduri/2020/1182#art:1: outer and inner list
theorem par_jump_9358f4b7f729 : JumpDefect [(1, 5), (9, 15)]
    [(4, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- ordin/fonduri/2020/577#art:1: outer and inner list
theorem par_jump_5c1760a8cd87 : JumpDefect [(1, 2), (10, 21)]
    [(1, 2, 10)] := jumpDefect _ _ (by decide +kernel)
-- ordin/interne/2007/195#art:1: outer and inner list
theorem par_jump_b0a560f441cd : JumpDefect [(1, 3), (8, 13)]
    [(2, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- ordin/interne/2007/195#art:1: outer and inner list
theorem par_jump_5ae62cbbc219 : JumpDefect [(1, 5), (14, 16)]
    [(4, 5, 14)] := jumpDefect _ _ (by decide +kernel)
-- ordin/interne/2008/490#art:1: number in the line
theorem par_jump_9d261511402a : JumpDefect [(1, 1), (22, 22), (24, 25), (28, 28)]
    [(0, 1, 22), (1, 22, 24), (3, 25, 28)] := jumpDefect _ _ (by decide +kernel)
-- ordin/interne/2010/4#art:1: outer and inner list
theorem par_jump_9ea2f5fe2a74 : JumpDefect [(1, 3), (11, 16)]
    [(2, 3, 11)] := jumpDefect _ _ (by decide +kernel)
-- ordin/interne/2010/4#art:1: outer and inner list
theorem par_jump_9bd132af09d8 : JumpDefect [(1, 5), (17, 17)]
    [(4, 5, 17)] := jumpDefect _ _ (by decide +kernel)
-- ordin/interne/2010/4#art:1: outer and inner list
theorem par_jump_e11e51b6472b : JumpDefect [(1, 9), (18, 26)]
    [(8, 9, 18)] := jumpDefect _ _ (by decide +kernel)
-- ordin/interne/2013/82#art:1: outer and inner list
theorem par_jump_05c483dd18d2 : JumpDefect [(1, 12), (19, 24)]
    [(11, 12, 19)] := jumpDefect _ _ (by decide +kernel)
-- ordin/interne/2018/83#art:1: outer and inner list
theorem par_jump_442a4d7449cb : JumpDefect [(1, 2), (39, 46)]
    [(1, 2, 39)] := jumpDefect _ _ (by decide +kernel)
-- ordin/interne/2020/175#art:1: outer and inner list
theorem par_jump_d537195cad4f : JumpDefect [(1, 7), (35, 53)]
    [(6, 7, 35)] := jumpDefect _ _ (by decide +kernel)
-- ordin/justitie/2006/2570-c#art:1: outer and inner list
theorem par_jump_bd6d68a79962 : JumpDefect [(1, 4), (33, 52)]
    [(3, 4, 33)] := jumpDefect _ _ (by decide +kernel)
-- ordin/justitie/2008/1213-c#art:1: items between
theorem par_jump_767914175a71 : JumpDefect [(1, 3), (9, 9), (30, 30)]
    [(2, 3, 9), (3, 9, 30)] := jumpDefect _ _ (by decide +kernel)
-- ordin/justitie/2014/2325-c#art:1: number in the line
theorem par_jump_fc37807ac036 : JumpDefect [(1, 6), (8, 14), (16, 18)]
    [(5, 6, 8), (12, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- ordin/justitie/2018/3032-c#art:1: outer and inner list
theorem par_jump_b651a0536ed0 : JumpDefect [(1, 4), (19, 28)]
    [(3, 4, 19)] := jumpDefect _ _ (by decide +kernel)
-- ordin/justitie/2018/3926-c#art:1: outer and inner list
theorem par_jump_da5a364540b2 : JumpDefect [(1, 5), (9, 20)]
    [(4, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- ordin/justitie/2020/6974-c#art:1: outer and inner list
theorem par_jump_b7bb3cd15a86 : JumpDefect [(1, 5), (19, 182)]
    [(4, 5, 19)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2006/845#art:1: outer and inner list
theorem par_jump_ea57a149ee88 : JumpDefect [(1, 4), (6, 18)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- ordin/medici/2000/2465#art:1: outer and inner list, number in the line
theorem par_jump_0e9280ea1d3f : JumpDefect [(1, 2), (18, 33), (36, 36), (38, 44), (47, 48), (52, 56)]
    [(1, 2, 18), (17, 33, 36), (18, 36, 38), (25, 44, 47), (27, 48, 52)] := jumpDefect _ _ (by decide +kernel)
-- ordin/mediu/2000/1656#art:1: number in the line
theorem par_jump_c7186a92b118 : JumpDefect [(1, 1), (3, 17)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- ordin/mediu/2005/1027#art:1: number in the line
theorem par_jump_df9c0c569632 : JumpDefect [(1, 1), (5, 19)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
-- procedura/mediu/2005/11-29#text: number in the line
theorem par_jump_3f664640672a : JumpDefect [(1, 1), (3, 4), (7, 11), (18, 18), (20, 20), (23, 23), (25, 25)]
    [(0, 1, 3), (2, 4, 7), (7, 11, 18), (8, 18, 20), (9, 20, 23), (10, 23, 25)] := jumpDefect _ _ (by decide +kernel)
-- procedura/mediu/2014/03-19#text: number in the line
theorem par_jump_811efec7989c : JumpDefect [(3, 3), (7, 8), (16, 16), (20, 20)]
    [(0, 3, 7), (2, 8, 16), (3, 16, 20)] := jumpDefect _ _ (by decide +kernel)
-- ordin/mediu/2019/149#art:1: items between
theorem par_jump_157bd5fe476c : JumpDefect [(1, 3), (8, 10)]
    [(2, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- ordin/mediu/2019/856#art:1: outer and inner list
theorem par_jump_d8a308943593 : JumpDefect [(1, 4), (33, 33)]
    [(3, 4, 33)] := jumpDefect _ _ (by decide +kernel)
-- ordin/mediu/2020/1347#art:1: outer and inner list
theorem par_jump_d7dce44ef765 : JumpDefect [(1, 2), (8, 25)]
    [(1, 2, 8)] := jumpDefect _ _ (by decide +kernel)
-- ordin/mediu/2020/1347#art:1: outer and inner list
theorem par_jump_5a369f757112 : JumpDefect [(1, 1), (31, 31)]
    [(0, 1, 31)] := jumpDefect _ _ (by decide +kernel)
-- ordin/mediu/2020/1347#art:1: outer and inner list
theorem par_jump_7a24d3fe9924 : JumpDefect [(1, 1), (32, 32)]
    [(0, 1, 32)] := jumpDefect _ _ (by decide +kernel)
-- ordin/mediu/2020/1347#art:1: outer and inner list
theorem par_jump_141e9b2ad650 : JumpDefect [(1, 1), (34, 34)]
    [(0, 1, 34)] := jumpDefect _ _ (by decide +kernel)
-- ordin/mediu/2020/1347#art:2: outer and inner list
theorem par_jump_56fdbb820233 : JumpDefect [(1, 2), (9, 26)]
    [(1, 2, 9)] := jumpDefect _ _ (by decide +kernel)
-- ordin/mediu/2020/2048#art:1: number in the line
theorem par_jump_f806766818ef : JumpDefect [(1, 3), (5, 5), (11, 11), (21, 22)]
    [(2, 3, 5), (3, 5, 11), (4, 11, 21)] := jumpDefect _ _ (by decide +kernel)
-- ordin/mediu/2021/121#art:1: outer and inner list
theorem par_jump_b5d1f1a1c2cc : JumpDefect [(1, 5), (9, 23)]
    [(4, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- ordin/mediu/2022/1948#art:1: number in the line
theorem par_jump_e9d58244bae2 : JumpDefect [(1, 7), (9, 34)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- ordin/mediu/2023/1982#art:1: number in the line
theorem par_jump_88cc0328fd57 : JumpDefect [(1, 4), (6, 30)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- ordin/munca/2001/518#art:1: number in the line
theorem par_jump_d5b3bde298df : JumpDefect [(1, 2), (4, 6), (8, 17), (19, 23), (25, 26), (28, 28)]
    [(1, 2, 4), (4, 6, 8), (14, 17, 19), (19, 23, 25), (21, 26, 28)] := jumpDefect _ _ (by decide +kernel)
-- ordin/munca/2009/1389#art:1: number in the line
theorem par_jump_edc851ed0c73 : JumpDefect [(79, 81), (83, 84)]
    [(2, 81, 83)] := jumpDefect _ _ (by decide +kernel)
-- ordin/munca/2015/2271#art:1: items between, number in the line
theorem par_jump_3a594e94e483 : JumpDefect [(2, 2), (6, 6), (8, 8), (10, 10)]
    [(0, 2, 6), (1, 6, 8), (2, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2006/408#art:1: outer and inner list, number in the line
theorem par_jump_7da61fd7ee19 : JumpDefect [(1, 5), (10, 19), (21, 24)]
    [(4, 5, 10), (14, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2006/408#art:1: outer and inner list
theorem par_jump_3afdbbc0d2c4 : JumpDefect [(1, 1), (25, 31)]
    [(0, 1, 25)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2006/845#art:1: outer and inner list
theorem par_jump_0a1f6953182b : JumpDefect [(1, 3), (19, 44)]
    [(2, 3, 19)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2007/1746#art:1: outer and inner list
theorem par_jump_674a7b60c98d : JumpDefect [(1, 2), (17, 25)]
    [(1, 2, 17)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2007/1746#art:1: outer and inner list
theorem par_jump_9462a2ab40d0 : JumpDefect [(1, 5), (26, 27)]
    [(4, 5, 26)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2007/1746#art:1: outer and inner list, number in the line
theorem par_jump_c454abb58175 : JumpDefect [(1, 1), (28, 32), (34, 36)]
    [(0, 1, 28), (5, 32, 34)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2007/1746#art:1: outer and inner list
theorem par_jump_9044ecd754de : JumpDefect [(1, 1), (37, 43)]
    [(0, 1, 37)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2007/1746#art:1: outer and inner list
theorem par_jump_37d0e17aecff : JumpDefect [(1, 12), (44, 45)]
    [(11, 12, 44)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2007/327#art:2: number in the line
theorem par_jump_006015dbbebd : JumpDefect [(1, 1), (6, 7), (21, 21)]
    [(0, 1, 6), (2, 7, 21)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2008/1587#art:1: outer and inner list
theorem par_jump_273fee897b76 : JumpDefect [(1, 2), (9, 37)]
    [(1, 2, 9)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2009/1192#art:1: outer and inner list
theorem par_jump_2295e2cfb786 : JumpDefect [(1, 2), (34, 52)]
    [(1, 2, 34)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2009/1645#art:1: not an item number
theorem par_jump_d1ee702e4ddd : JumpDefect [(1, 1), (8, 8), (13, 13)]
    [(0, 1, 8), (1, 8, 13)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2009/381#art:3: number in the line
theorem par_jump_91b9b6c7dec3 : JumpDefect [(1, 3), (5, 5), (7, 7), (40, 40)]
    [(2, 3, 5), (3, 5, 7), (4, 7, 40)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2009/574#art:1: outer and inner list
theorem par_jump_b3ae7edb37a9 : JumpDefect [(1, 2), (161, 172)]
    [(1, 2, 161)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2009/846#art:1: outer and inner list
theorem par_jump_0681482507f8 : JumpDefect [(1, 6), (10, 14)]
    [(5, 6, 10)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2010/1173#art:5: number in the line
theorem par_jump_3c95eb6b30c3 : JumpDefect [(1, 3), (11, 11), (32, 32)]
    [(2, 3, 11), (3, 11, 32)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2010/1445#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_da2af93361c5 : JumpDefect [(1, 3), (28, 32)]
    [(2, 3, 28)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2010/1445#art:1: outer and inner list
theorem par_jump_fc0d06781857 : JumpDefect [(1, 11), (38, 41)]
    [(10, 11, 38)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2011/1042#art:1: number in the line
theorem par_jump_d7cca99cf3c8 : JumpDefect [(1, 5), (8, 10), (13, 18)]
    [(4, 5, 8), (7, 10, 13)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2011/276#art:1: outer and inner list
theorem par_jump_1d8c905ae9e3 : JumpDefect [(1, 4), (19, 24)]
    [(3, 4, 19)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2012/538#art:1: outer and inner list
theorem par_jump_38dbbaa6fe60 : JumpDefect [(1, 2), (19, 33)]
    [(1, 2, 19)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2012/538#art:1: outer and inner list
theorem par_jump_53a632bdeba1 : JumpDefect [(1, 2), (34, 40)]
    [(1, 2, 34)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2012/538#art:1: outer and inner list
theorem par_jump_c017fa7dae9b : JumpDefect [(1, 2), (65, 65)]
    [(1, 2, 65)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2012/538#art:1: outer and inner list
theorem par_jump_b0a3bd617088 : JumpDefect [(1, 2), (66, 75)]
    [(1, 2, 66)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2012/538#art:1: outer and inner list
theorem par_jump_1e3162416381 : JumpDefect [(1, 12), (76, 78)]
    [(11, 12, 76)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2012/622#art:1: outer and inner list, number in the line
theorem par_jump_e14cf5913604 : JumpDefect [(1, 4), (37, 37), (39, 40)]
    [(3, 4, 37), (4, 37, 39)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2012/622#art:1: items between
theorem par_jump_2dcb0f356ab5 : JumpDefect [(1, 1), (76, 99)]
    [(0, 1, 76)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2012/767#art:1: two lists
theorem par_jump_3ac50732dcc1 : JumpDefect [(4, 4), (7, 8)]
    [(0, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2013/816#art:1: outer and inner list
theorem par_jump_464aa7b848e5 : JumpDefect [(1, 2), (8, 28)]
    [(1, 2, 8)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2013/961#art:1: number in the line
theorem par_jump_92edfe7ecacd : JumpDefect [(1, 1), (3, 47)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2014/746#art:1: outer and inner list
theorem par_jump_e4fed98a02a9 : JumpDefect [(1, 1), (41, 73)]
    [(0, 1, 41)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2015/1287#art:1: outer and inner list
theorem par_jump_cfa351225f1b : JumpDefect [(1, 10), (22, 27)]
    [(9, 10, 22)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2015/447#art:24: number in the line
theorem par_jump_24afbcde66fe : JumpDefect [(1, 7), (9, 22)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2015/701#art:1: outer and inner list
theorem par_jump_3a73213fd435 : JumpDefect [(1, 11), (17, 30)]
    [(10, 11, 17)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2016/1365#art:1: items between
theorem par_jump_3d67cf9e74bc : JumpDefect [(1, 2), (7, 34)]
    [(1, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2016/219#art:1: outer and inner list
theorem par_jump_b32e6506ed0d : JumpDefect [(1, 2), (49, 86)]
    [(1, 2, 49)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2016/931#art:1: outer and inner list
theorem par_jump_709d769bfa75 : JumpDefect [(1, 2), (16, 23)]
    [(1, 2, 16)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2017/1020#art:1: outer and inner list
theorem par_jump_82c955488ded : JumpDefect [(1, 1), (9, 20)]
    [(0, 1, 9)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2017/657#art:1: outer and inner list
theorem par_jump_13b33c0ddc51 : JumpDefect [(1, 2), (8, 17)]
    [(1, 2, 8)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2018/994#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_a614e768608d : JumpDefect [(1, 5), (9, 10)]
    [(4, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2020/2089#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_27149dbb0f33 : JumpDefect [(1, 6), (13, 17)]
    [(5, 6, 13)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2020/2089#art:1: outer and inner list
theorem par_jump_f5184a5e95a7 : JumpDefect [(1, 6), (19, 40)]
    [(5, 6, 19)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2021/1155#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_34564e4ee754 : JumpDefect [(1, 2), (8, 13)]
    [(1, 2, 8)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2021/1397#art:1: items between
theorem par_jump_e2626fe7ed1d : JumpDefect [(2, 2), (5, 5), (7, 7), (15, 15), (20, 20)]
    [(0, 2, 5), (1, 5, 7), (2, 7, 15), (3, 15, 20)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2022/1327#art:1: outer and inner list
theorem par_jump_a670cc83e864 : JumpDefect [(1, 1), (23, 24)]
    [(0, 1, 23)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2023/4353#art:1: outer and inner list
theorem par_jump_37798eb7ed8d : JumpDefect [(1, 14), (17, 20)]
    [(13, 14, 17)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2024/3688#art:1: outer and inner list
theorem par_jump_07e44286b1b8 : JumpDefect [(1, 1), (21, 24)]
    [(0, 1, 21)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2024/739#art:1: outer and inner list
theorem par_jump_3651137b569d : JumpDefect [(1, 1), (26, 34)]
    [(0, 1, 26)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2025/2339#art:1: outer and inner list
theorem par_jump_5ae138cea049 : JumpDefect [(1, 2), (13, 15)]
    [(1, 2, 13)] := jumpDefect _ _ (by decide +kernel)
-- ordin/sanatate/2025/2339#art:1: outer and inner list
theorem par_jump_ad8e076465ec : JumpDefect [(1, 2), (16, 33)]
    [(1, 2, 16)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2008/25#art:1: outer and inner list
theorem par_jump_e6266e123028 : JumpDefect [(1, 1), (8, 16)]
    [(0, 1, 8)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2009/1275#art:1: items between
theorem par_jump_864ce2221670 : JumpDefect [(1, 1), (45, 58)]
    [(0, 1, 45)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2010/1007#art:1: outer and inner list
theorem par_jump_7d263aadd7ab : JumpDefect [(1, 6), (39, 56)]
    [(5, 6, 39)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2013/1049#art:1: outer and inner list
theorem par_jump_6541b27b22e6 : JumpDefect [(1, 6), (31, 59)]
    [(5, 6, 31)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2014/1032#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_09a48c8cc313 : JumpDefect [(4, 5), (10, 10)]
    [(1, 5, 10)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2014/1562#art:1: outer and inner list
theorem par_jump_0f2a2db81fc6 : JumpDefect [(1, 1), (8, 17)]
    [(0, 1, 8)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2014/1562#art:1: outer and inner list
theorem par_jump_c90993032a64 : JumpDefect [(1, 1), (34, 40)]
    [(0, 1, 34)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2015/920#art:1: outer and inner list
theorem par_jump_5e6ff919b8dd : JumpDefect [(1, 3), (12, 18)]
    [(2, 3, 12)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2018/270#art:1: outer and inner list
theorem par_jump_f78c6dc6f1b8 : JumpDefect [(1, 8), (12, 12)]
    [(7, 8, 12)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2020/2222#art:1: outer and inner list
theorem par_jump_13cf0fc3b6e3 : JumpDefect [(1, 1), (42, 44)]
    [(0, 1, 42)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2020/642#art:1: outer and inner list
theorem par_jump_60453748e803 : JumpDefect [(1, 2), (11, 14)]
    [(1, 2, 11)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2021/1421#art:1: outer and inner list
theorem par_jump_5e28a076d480 : JumpDefect [(1, 2), (30, 33)]
    [(1, 2, 30)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2022/2403#art:1: outer and inner list
theorem par_jump_96c11f677563 : JumpDefect [(1, 8), (27, 27)]
    [(7, 8, 27)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2022/2403#art:1: outer and inner list
theorem par_jump_be92b913046d : JumpDefect [(1, 13), (36, 37)]
    [(12, 13, 36)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2022/554#art:1: outer and inner list
theorem par_jump_df1737c444ef : JumpDefect [(1, 4), (11, 17)]
    [(3, 4, 11)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2022/554#art:1: outer and inner list
theorem par_jump_df4091d6e84c : JumpDefect [(1, 4), (18, 18)]
    [(3, 4, 18)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2022/554#art:1: outer and inner list
theorem par_jump_52813f2af408 : JumpDefect [(1, 5), (19, 20)]
    [(4, 5, 19)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2022/554#art:1: outer and inner list
theorem par_jump_59289d039711 : JumpDefect [(1, 3), (21, 22)]
    [(2, 3, 21)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2023/1114#art:1: outer and inner list
theorem par_jump_9dbae959dea6 : JumpDefect [(1, 2), (15, 16)]
    [(1, 2, 15)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2023/1114#art:1: outer and inner list
theorem par_jump_c0c703a7634f : JumpDefect [(1, 5), (17, 18)]
    [(4, 5, 17)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2023/1114#art:1: number in the line, outer and inner list
theorem par_jump_1de755282a42 : JumpDefect [(1, 3), (5, 5), (20, 23)]
    [(2, 3, 5), (3, 5, 20)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2023/1114#art:1: outer and inner list
theorem par_jump_7d80d064c6cf : JumpDefect [(1, 9), (25, 31)]
    [(8, 9, 25)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2023/2303#art:1: outer and inner list
theorem par_jump_5ebd2136cbe5 : JumpDefect [(1, 2), (8, 14)]
    [(1, 2, 8)] := jumpDefect _ _ (by decide +kernel)
-- ordin/transporturi/2026/418#art:1: outer and inner list
theorem par_jump_518f632080be : JumpDefect [(1, 1), (41, 41)]
    [(0, 1, 41)] := jumpDefect _ _ (by decide +kernel)
-- ordin/vama/2024/679#art:1: not an item number
theorem par_jump_469696298e32 : JumpDefect [(1, 2), (63, 63), (75, 76), (79, 81)]
    [(1, 2, 63), (2, 63, 75), (4, 76, 79)] := jumpDefect _ _ (by decide +kernel)
-- oug/1997/36#art:1: number in the line
theorem par_jump_3d5915a2479b : JumpDefect [(1, 20), (22, 22), (24, 41), (43, 60)]
    [(19, 20, 22), (20, 22, 24), (38, 41, 43)] := jumpDefect _ _ (by decide +kernel)
-- oug/1998/52#art:1: outer and inner list, number in the line
theorem par_jump_f96d4ec3eac2 : JumpDefect [(1, 3), (5, 6), (12, 15), (17, 17)]
    [(2, 3, 5), (4, 6, 12), (8, 15, 17)] := jumpDefect _ _ (by decide +kernel)
-- oug/1999/217#art:1: number in the line
theorem par_jump_699876d2d6f9 : JumpDefect [(1, 3), (5, 11), (14, 14)]
    [(2, 3, 5), (9, 11, 14)] := jumpDefect _ _ (by decide +kernel)
-- oug/1999/64#art:1: number in the line
theorem par_jump_1c117c5e6534 : JumpDefect [(1, 8), (10, 13), (15, 16), (18, 18), (22, 22)]
    [(7, 8, 10), (11, 13, 15), (13, 16, 18), (14, 18, 22)] := jumpDefect _ _ (by decide +kernel)
-- oug/2000/109#art:1: number in the line
theorem par_jump_7fc07c44262e : JumpDefect [(1, 15), (17, 17), (19, 19)]
    [(14, 15, 17), (15, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- oug/2000/117#art:1: number in the line
theorem par_jump_a93fa131f8f2 : JumpDefect [(1, 13), (15, 20)]
    [(12, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- oug/2000/138#art:1: outer and inner list, number in the line
theorem par_jump_bf30d2587509 : JumpDefect [(1, 4), (52, 66), (68, 73)]
    [(3, 4, 52), (18, 66, 68)] := jumpDefect _ _ (by decide +kernel)
-- oug/2000/138#art:1: outer and inner list
theorem par_jump_a7bbd6b10924 : JumpDefect [(1, 4), (74, 131)]
    [(3, 4, 74)] := jumpDefect _ _ (by decide +kernel)
-- oug/2000/138#art:1: outer and inner list
theorem par_jump_1a80fa5a1f2a : JumpDefect [(1, 4), (132, 143)]
    [(3, 4, 132)] := jumpDefect _ _ (by decide +kernel)
-- oug/2000/138#art:1: outer and inner list
theorem par_jump_0019fb0346b0 : JumpDefect [(1, 4), (144, 150)]
    [(3, 4, 144)] := jumpDefect _ _ (by decide +kernel)
-- oug/2000/138#art:1: outer and inner list
theorem par_jump_dc71b60a168f : JumpDefect [(1, 6), (151, 151)]
    [(5, 6, 151)] := jumpDefect _ _ (by decide +kernel)
-- oug/2000/138#art:1: outer and inner list
theorem par_jump_39a11e77da2a : JumpDefect [(1, 10), (209, 218)]
    [(9, 10, 209)] := jumpDefect _ _ (by decide +kernel)
-- oug/2000/138#art:1: outer and inner list
theorem par_jump_e8737ac14ebc : JumpDefect [(1, 3), (219, 227)]
    [(2, 3, 219)] := jumpDefect _ _ (by decide +kernel)
-- oug/2000/152#art:1: number in the line
theorem par_jump_3f42ce85b3cf : JumpDefect [(1, 35), (37, 40)]
    [(34, 35, 37)] := jumpDefect _ _ (by decide +kernel)
-- oug/2000/207#art:2: number in the line
theorem par_jump_e6ee18346ab4 : JumpDefect [(1, 4), (6, 7), (9, 9), (11, 11)]
    [(3, 4, 6), (5, 7, 9), (6, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- oug/2000/231#art:1: number in the line
theorem par_jump_a040bceb9693 : JumpDefect [(1, 13), (15, 27), (30, 36)]
    [(12, 13, 15), (25, 27, 30)] := jumpDefect _ _ (by decide +kernel)
-- oug/2000/272#art:1: number in the line
theorem par_jump_74a3543e3192 : JumpDefect [(1, 17), (19, 22), (24, 29), (31, 37), (39, 51)]
    [(16, 17, 19), (20, 22, 24), (26, 29, 31), (33, 37, 39)] := jumpDefect _ _ (by decide +kernel)
-- oug/2000/44#art:1: number in the line
theorem par_jump_9710fdf36ad9 : JumpDefect [(1, 5), (8, 11), (13, 14), (17, 17), (19, 22), (24, 24), (26, 32)]
    [(4, 5, 8), (8, 11, 13), (10, 14, 17), (11, 17, 19), (15, 22, 24), (16, 24, 26)] := jumpDefect _ _ (by decide +kernel)
-- oug/2000/63#art:1: number in the line
theorem par_jump_19e8886823dc : JumpDefect [(1, 3), (5, 38)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- oug/2000/63#art:4: number in the line
theorem par_jump_32ea55eb041c : JumpDefect [(1, 15), (17, 20)]
    [(14, 15, 17)] := jumpDefect _ _ (by decide +kernel)
-- oug/2000/77#art:1: number in the line
theorem par_jump_98522bb83fbd : JumpDefect [(1, 2), (4, 4), (6, 8), (10, 10)]
    [(1, 2, 4), (2, 4, 6), (5, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- oug/2001/102#art:1: number in the line
theorem par_jump_e40194e9f975 : JumpDefect [(1, 8), (10, 11), (13, 14), (16, 16), (18, 19), (21, 21), (25, 26), (28, 37), (39, 40), (42, 45), (47, 48)]
    [(7, 8, 10), (9, 11, 13), (11, 14, 16), (12, 16, 18), (14, 19, 21), (15, 21, 25), (17, 26, 28), (27, 37, 39), (29, 40, 42), (33, 45, 47)] := jumpDefect _ _ (by decide +kernel)
-- oug/2001/137#art:1: number in the line
theorem par_jump_ba20ae1ddc1c : JumpDefect [(1, 2), (4, 4), (6, 20)]
    [(1, 2, 4), (2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- oug/2001/138#art:1: outer and inner list, number in the line
theorem par_jump_c52755024de5 : JumpDefect [(1, 3), (9, 9), (11, 17)]
    [(2, 3, 9), (3, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- oug/2001/138#art:1: outer and inner list
theorem par_jump_bee190065472 : JumpDefect [(1, 9), (18, 21)]
    [(8, 9, 18)] := jumpDefect _ _ (by decide +kernel)
-- oug/2001/194#art:1: number in the line
theorem par_jump_e90d8fd4fb90 : JumpDefect [(1, 10), (12, 12), (14, 17)]
    [(9, 10, 12), (10, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- oug/2001/59#art:1: number in the line
theorem par_jump_11bada0e1cfb : JumpDefect [(1, 13), (15, 39)]
    [(12, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- oug/2002/166#art:1: number in the line
theorem par_jump_d81acb0e2680 : JumpDefect [(1, 3), (5, 5), (7, 8), (10, 20), (22, 23), (25, 27)]
    [(2, 3, 5), (3, 5, 7), (5, 8, 10), (16, 20, 22), (18, 23, 25)] := jumpDefect _ _ (by decide +kernel)
-- oug/2002/91#art:1: number in the line
theorem par_jump_281bb0cab177 : JumpDefect [(1, 13), (15, 43), (45, 59), (61, 67)]
    [(12, 13, 15), (41, 43, 45), (56, 59, 61)] := jumpDefect _ _ (by decide +kernel)
-- oug/2002/91#art:1: outer and inner list, number in the line
theorem par_jump_843753cb5119 : JumpDefect [(1, 2), (68, 73), (75, 86)]
    [(1, 2, 68), (7, 73, 75)] := jumpDefect _ _ (by decide +kernel)
-- oug/2005/107#art:1: number in the line
theorem par_jump_7357c993024b : JumpDefect [(1, 2), (4, 5), (7, 27)]
    [(1, 2, 4), (3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- oug/2006/74#art:1: outer and inner list
theorem par_jump_39008681937e : JumpDefect [(1, 2), (47, 104)]
    [(1, 2, 47)] := jumpDefect _ _ (by decide +kernel)
-- oug/2007/106#art:1: outer and inner list
theorem par_jump_3f9e66027a09 : JumpDefect [(1, 6), (51, 53)]
    [(5, 6, 51)] := jumpDefect _ _ (by decide +kernel)
-- oug/2007/106#art:1: outer and inner list
theorem par_jump_1cb47598529b : JumpDefect [(1, 8), (55, 58)]
    [(7, 8, 55)] := jumpDefect _ _ (by decide +kernel)
-- oug/2007/106#art:1: outer and inner list
theorem par_jump_8eaf862b5f84 : JumpDefect [(1, 1), (59, 64)]
    [(0, 1, 59)] := jumpDefect _ _ (by decide +kernel)
-- oug/2007/53#art:1: outer and inner list
theorem par_jump_2f090c653b2c : JumpDefect [(1, 2), (17, 23)]
    [(1, 2, 17)] := jumpDefect _ _ (by decide +kernel)
-- oug/2007/82#art:1: new heading
theorem par_jump_98c7037ca51a : JumpDefect [(1, 44), (46, 67)]
    [(43, 44, 46)] := jumpDefect _ _ (by decide +kernel)
-- oug/2007/86#art:1: outer and inner list
theorem par_jump_befe1b7990e4 : JumpDefect [(1, 2), (9, 20)]
    [(1, 2, 9)] := jumpDefect _ _ (by decide +kernel)
-- oug/2008/174#art:2: outer and inner list
theorem par_jump_16c3cb59ef5c : JumpDefect [(1, 2), (10, 31)]
    [(1, 2, 10)] := jumpDefect _ _ (by decide +kernel)
-- oug/2008/214#art:1: outer and inner list
theorem par_jump_d87183fc0ffc : JumpDefect [(1, 3), (23, 41)]
    [(2, 3, 23)] := jumpDefect _ _ (by decide +kernel)
-- oug/2008/214#art:1: outer and inner list
theorem par_jump_4476946b214d : JumpDefect [(1, 2), (42, 47)]
    [(1, 2, 42)] := jumpDefect _ _ (by decide +kernel)
-- oug/2008/74#art:1: outer and inner list
theorem par_jump_dc8790dd6ccd : JumpDefect [(1, 2), (9, 48)]
    [(1, 2, 9)] := jumpDefect _ _ (by decide +kernel)
-- oug/2009/109#art:1: outer and inner list
theorem par_jump_e9e074c1b5f3 : JumpDefect [(1, 2), (18, 61)]
    [(1, 2, 18)] := jumpDefect _ _ (by decide +kernel)
-- oug/2009/109#art:1: outer and inner list
theorem par_jump_4aa67c1a0167 : JumpDefect [(1, 3), (97, 97)]
    [(2, 3, 97)] := jumpDefect _ _ (by decide +kernel)
-- oug/2009/109#art:1: outer and inner list
theorem par_jump_54bc48e22800 : JumpDefect [(1, 5), (98, 106)]
    [(4, 5, 98)] := jumpDefect _ _ (by decide +kernel)
-- oug/2009/109#art:1: outer and inner list
theorem par_jump_9d769492705e : JumpDefect [(1, 12), (107, 110)]
    [(11, 12, 107)] := jumpDefect _ _ (by decide +kernel)
-- oug/2009/109#art:1: outer and inner list
theorem par_jump_91e3acc30a47 : JumpDefect [(1, 2), (111, 125)]
    [(1, 2, 111)] := jumpDefect _ _ (by decide +kernel)
-- oug/2009/109#art:1: outer and inner list
theorem par_jump_a0bf2983f342 : JumpDefect [(1, 3), (126, 133)]
    [(2, 3, 126)] := jumpDefect _ _ (by decide +kernel)
-- oug/2009/109#art:1: outer and inner list
theorem par_jump_5d169fac0168 : JumpDefect [(1, 4), (134, 135)]
    [(3, 4, 134)] := jumpDefect _ _ (by decide +kernel)
-- oug/2009/109#art:1: outer and inner list
theorem par_jump_8825f6604524 : JumpDefect [(1, 2), (136, 148)]
    [(1, 2, 136)] := jumpDefect _ _ (by decide +kernel)
-- oug/2009/109#art:1: outer and inner list
theorem par_jump_235dabe4fecd : JumpDefect [(1, 3), (149, 153)]
    [(2, 3, 149)] := jumpDefect _ _ (by decide +kernel)
-- oug/2009/34#art:32: outer and inner list
theorem par_jump_1a74f76ddd8e : JumpDefect [(1, 5), (8, 12)]
    [(4, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- oug/2009/80#art:1: outer and inner list
theorem par_jump_47c1a99f24d3 : JumpDefect [(1, 14), (35, 35)]
    [(13, 14, 35)] := jumpDefect _ _ (by decide +kernel)
-- oug/2010/117#art:1: outer and inner list
theorem par_jump_f32f6765765b : JumpDefect [(1, 3), (95, 99)]
    [(2, 3, 95)] := jumpDefect _ _ (by decide +kernel)
-- oug/2010/131#art:1: number in the line
theorem par_jump_b48a5dbb417b : JumpDefect [(1, 5), (8, 8), (11, 12)]
    [(4, 5, 8), (5, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- oug/2010/3#art:1: outer and inner list
theorem par_jump_103991ff17e5 : JumpDefect [(1, 4), (106, 106)]
    [(3, 4, 106)] := jumpDefect _ _ (by decide +kernel)
-- oug/2010/75#art:1: outer and inner list
theorem par_jump_c5c1709e2399 : JumpDefect [(1, 5), (7, 59)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- oug/2011/125#art:1: outer and inner list
theorem par_jump_818661414b45 : JumpDefect [(1, 3), (14, 23)]
    [(2, 3, 14)] := jumpDefect _ _ (by decide +kernel)
-- oug/2011/125#art:1: outer and inner list, number in the line
theorem par_jump_28413abeb1d3 : JumpDefect [(1, 3), (24, 38), (40, 66)]
    [(2, 3, 24), (17, 38, 40)] := jumpDefect _ _ (by decide +kernel)
-- oug/2011/125#art:1: outer and inner list
theorem par_jump_f816df7eac25 : JumpDefect [(1, 2), (67, 73)]
    [(1, 2, 67)] := jumpDefect _ _ (by decide +kernel)
-- oug/2011/125#art:1: outer and inner list
theorem par_jump_578fe905c0ba : JumpDefect [(1, 5), (99, 109)]
    [(4, 5, 99)] := jumpDefect _ _ (by decide +kernel)
-- oug/2011/37#art:1: broken line
theorem par_jump_b1a59df857f1 : JumpDefect [(1, 1), (3, 33)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- oug/2011/37#art:1: outer and inner list
theorem par_jump_14d1b3360cea : JumpDefect [(1, 9), (34, 35)]
    [(8, 9, 34)] := jumpDefect _ _ (by decide +kernel)
-- oug/2011/7#art:1: outer and inner list
theorem par_jump_3be2d8697018 : JumpDefect [(1, 3), (10, 44)]
    [(2, 3, 10)] := jumpDefect _ _ (by decide +kernel)
-- oug/2012/13#art:1: number in the line
theorem par_jump_788c33006f58 : JumpDefect [(1, 3), (5, 12), (16, 17)]
    [(2, 3, 5), (10, 12, 16)] := jumpDefect _ _ (by decide +kernel)
-- oug/2012/2#art:1: number in the line
theorem par_jump_ed7346c9b59a : JumpDefect [(1, 18), (20, 21)]
    [(17, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- oug/2012/24#art:1: outer and inner list
theorem par_jump_67d812b3b96d : JumpDefect [(1, 5), (9, 25)]
    [(4, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- oug/2012/32#art:203: outer and inner list
theorem par_jump_b81c0152863a : JumpDefect [(1, 2), (38, 60)]
    [(1, 2, 38)] := jumpDefect _ _ (by decide +kernel)
-- oug/2012/32#art:203: outer and inner list
theorem par_jump_b81776ee6d32 : JumpDefect [(1, 3), (61, 69)]
    [(2, 3, 61)] := jumpDefect _ _ (by decide +kernel)
-- oug/2012/35#art:1: outer and inner list
theorem par_jump_b54610eeb73a : JumpDefect [(1, 12), (36, 83)]
    [(11, 12, 36)] := jumpDefect _ _ (by decide +kernel)
-- oug/2012/47#art:4-2: number in the line
theorem par_jump_4459aca41859 : JumpDefect [(2, 10), (12, 12)]
    [(8, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- oug/2013/102#art:1: outer and inner list
theorem par_jump_2a2a32bcefa6 : JumpDefect [(1, 2), (9, 39)]
    [(1, 2, 9)] := jumpDefect _ _ (by decide +kernel)
-- oug/2013/111#art:1: items between
theorem par_jump_83aa9cb7ba81 : JumpDefect [(4, 6), (12, 13)]
    [(2, 6, 12)] := jumpDefect _ _ (by decide +kernel)
-- oug/2013/113#art:8: outer and inner list
theorem par_jump_cc026cf4d1ae : JumpDefect [(1, 4), (184, 196)]
    [(3, 4, 184)] := jumpDefect _ _ (by decide +kernel)
-- oug/2013/6#art:1: number in the line
theorem par_jump_e8f7b796288c : JumpDefect [(2, 2), (4, 10)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- oug/2013/91#art:5: outer and inner list
theorem par_jump_c44c3882bb76 : JumpDefect [(1, 2), (13, 71)]
    [(1, 2, 13)] := jumpDefect _ _ (by decide +kernel)
-- oug/2014/29#art:1: number in the line
theorem par_jump_ed85c0fc3549 : JumpDefect [(4, 4), (15, 16), (18, 18)]
    [(0, 4, 15), (2, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- oug/2015/57#art:40: number in the line
theorem par_jump_e9cb08dc8950 : JumpDefect [(1, 11), (13, 25)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- oug/2016/1#art:1: outer and inner list
theorem par_jump_a3e539d96636 : JumpDefect [(1, 7), (9, 19)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- oug/2016/100#art:1: outer and inner list
theorem par_jump_9642c7d73356 : JumpDefect [(1, 4), (7, 30)]
    [(3, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- oug/2016/100#art:7: outer and inner list
theorem par_jump_2940031eaafc : JumpDefect [(1, 7), (28, 38)]
    [(6, 7, 28)] := jumpDefect _ _ (by decide +kernel)
-- oug/2016/18#art:2: outer and inner list
theorem par_jump_a0f7cb7f55c8 : JumpDefect [(1, 2), (6, 7), (11, 11)]
    [(1, 2, 6), (3, 7, 11)] := jumpDefect _ _ (by decide +kernel)
-- oug/2016/45#art:1: outer and inner list
theorem par_jump_bf0e99dfe862 : JumpDefect [(1, 2), (33, 69)]
    [(1, 2, 33)] := jumpDefect _ _ (by decide +kernel)
-- oug/2018/88#art:1: outer and inner list
theorem par_jump_cbc48825d722 : JumpDefect [(1, 12), (15, 16)]
    [(11, 12, 15)] := jumpDefect _ _ (by decide +kernel)
-- oug/2018/88#art:1: outer and inner list
theorem par_jump_6a764923f801 : JumpDefect [(1, 10), (17, 26)]
    [(9, 10, 17)] := jumpDefect _ _ (by decide +kernel)
-- oug/2019/52#art:1: outer and inner list
theorem par_jump_01f4240d8dcd : JumpDefect [(1, 17), (54, 54)]
    [(16, 17, 54)] := jumpDefect _ _ (by decide +kernel)
-- oug/2020/5#art:1: outer and inner list
theorem par_jump_d71dcc60f560 : JumpDefect [(1, 6), (35, 36)]
    [(5, 6, 35)] := jumpDefect _ _ (by decide +kernel)
-- oug/2020/5#art:1: outer and inner list
theorem par_jump_bafca0914b1e : JumpDefect [(1, 7), (37, 39)]
    [(6, 7, 37)] := jumpDefect _ _ (by decide +kernel)
-- oug/2020/85#art:1: outer and inner list
theorem par_jump_5211fe45f49f : JumpDefect [(1, 1), (5, 16)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
-- oug/2022/109#art:9: outer and inner list
theorem par_jump_86a4c1ec2a57 : JumpDefect [(1, 4), (9, 14)]
    [(3, 4, 9)] := jumpDefect _ _ (by decide +kernel)
-- oug/2022/130#art:1: outer and inner list
theorem par_jump_e29183db1d07 : JumpDefect [(1, 5), (30, 31)]
    [(4, 5, 30)] := jumpDefect _ _ (by decide +kernel)
-- oug/2022/174#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_77b49bd4ff7c : JumpDefect [(1, 3), (61, 63)]
    [(2, 3, 61)] := jumpDefect _ _ (by decide +kernel)
-- oug/2022/174#art:2: outer and inner list
theorem par_jump_34c6ae2919c0 : JumpDefect [(1, 2), (13, 49)]
    [(1, 2, 13)] := jumpDefect _ _ (by decide +kernel)
-- oug/2022/174#art:2: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_6c11f1086e6c : JumpDefect [(1, 2), (50, 60)]
    [(1, 2, 50)] := jumpDefect _ _ (by decide +kernel)
-- oug/2022/58#art:3: outer and inner list
theorem par_jump_12babd82c77d : JumpDefect [(1, 6), (33, 33)]
    [(5, 6, 33)] := jumpDefect _ _ (by decide +kernel)
-- oug/2023/121#art:1: outer and inner list
theorem par_jump_875f2f48bc79 : JumpDefect [(1, 3), (71, 74)]
    [(2, 3, 71)] := jumpDefect _ _ (by decide +kernel)
-- oug/2023/121#art:1: outer and inner list
theorem par_jump_4750a6a6e536 : JumpDefect [(1, 5), (76, 103)]
    [(4, 5, 76)] := jumpDefect _ _ (by decide +kernel)
-- oug/2023/121#art:1: outer and inner list
theorem par_jump_26a939ec0c53 : JumpDefect [(1, 11), (104, 104)]
    [(10, 11, 104)] := jumpDefect _ _ (by decide +kernel)
-- oug/2023/47#art:1: outer and inner list
theorem par_jump_dea2c2434e59 : JumpDefect [(1, 3), (9, 15)]
    [(2, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- oug/2023/68#art:3: outer and inner list
theorem par_jump_fbb6ed30c1a9 : JumpDefect [(1, 2), (19, 24)]
    [(1, 2, 19)] := jumpDefect _ _ (by decide +kernel)
-- oug/2023/8#art:2: not an item number
theorem par_jump_d5dfaab6dc9c : JumpDefect [(21, 21), (26, 26)]
    [(0, 21, 26)] := jumpDefect _ _ (by decide +kernel)
-- oug/2024/135#art:1: outer and inner list
theorem par_jump_8d67210d45cc : JumpDefect [(1, 11), (50, 50)]
    [(10, 11, 50)] := jumpDefect _ _ (by decide +kernel)
-- oug/2025/68#art:1: outer and inner list
theorem par_jump_ff80ea63c999 : JumpDefect [(1, 4), (8, 20)]
    [(3, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- oug/2025/71#art:1: outer and inner list
theorem par_jump_e12ce47d865d : JumpDefect [(1, 12), (15, 33)]
    [(11, 12, 15)] := jumpDefect _ _ (by decide +kernel)
-- precizari/finante/1992/180196#text: number in the line (+ 1 more, also read wrongly)
theorem par_jump_76b4577d3f64 : JumpDefect [(1, 1), (4, 5), (8, 8), (10, 10), (15, 15), (17, 17)]
    [(0, 1, 4), (2, 5, 8), (3, 8, 10), (4, 10, 15), (5, 15, 17)] := jumpDefect _ _ (by decide +kernel)
-- precizari/finante/1995/10474#art:1: outer and inner list, number in the line
theorem par_jump_ef4edc6bfe52 : JumpDefect [(1, 2), (10, 11), (13, 15)]
    [(1, 2, 10), (3, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- precizari/guvern/1995/01-06#text: number in the line
theorem par_jump_3caa1b80d964 : JumpDefect [(9, 10), (13, 13)]
    [(1, 10, 13)] := jumpDefect _ _ (by decide +kernel)
-- procedura/anaf/2010/01-04-1#text: number in the line (+ 1 more, also read wrongly)
theorem par_jump_3995ee1b6bd8 : JumpDefect [(1, 1), (3, 3), (18, 19), (21, 21)]
    [(0, 1, 3), (1, 3, 18), (3, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- procedura/anaf/2014/08-01#text: number in the line
theorem par_jump_840c57a40435 : JumpDefect [(2, 2), (6, 6), (9, 9), (13, 13)]
    [(0, 2, 6), (1, 6, 9), (2, 9, 13)] := jumpDefect _ _ (by decide +kernel)
-- procedura/anaf/2016/07-05#text: number in the line
theorem par_jump_955e60650270 : JumpDefect [(7, 7), (10, 10), (12, 13)]
    [(0, 7, 10), (1, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- regulament/agricultura/2008/12-04#art:34: number in the line
theorem par_jump_39d458262704 : JumpDefect [(27, 27), (31, 31)]
    [(0, 27, 31)] := jumpDefect _ _ (by decide +kernel)
-- regulament/anre/2013/04-17#art:9: number in the line
theorem par_jump_6152f34652cc : JumpDefect [(1, 1), (3, 30)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- regulament/asf/2014/3#text: number in the line
theorem par_jump_aa677dba0e2b : JumpDefect [(13, 13), (36, 36)]
    [(0, 13, 36)] := jumpDefect _ _ (by decide +kernel)
-- regulament/asf/2015/3#art:2: outer and inner list
theorem par_jump_1e94bdcd704f : JumpDefect [(1, 4), (12, 19)]
    [(3, 4, 12)] := jumpDefect _ _ (by decide +kernel)
-- regulament/asf/2015/4#art:1: outer and inner list
theorem par_jump_b9f2597ed907 : JumpDefect [(1, 3), (10, 15)]
    [(2, 3, 10)] := jumpDefect _ _ (by decide +kernel)
-- regulament/asf/2015/8#art:36: number in the line
theorem par_jump_cbdb53dac3ba : JumpDefect [(1, 1), (3, 4), (6, 16), (18, 18)]
    [(0, 1, 3), (2, 4, 6), (13, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- regulament/asf/2016/6#art:1: outer and inner list
theorem par_jump_152458b305b6 : JumpDefect [(1, 5), (13, 14)]
    [(4, 5, 13)] := jumpDefect _ _ (by decide +kernel)
-- regulament/asf/2016/7#art:1: outer and inner list
theorem par_jump_5be1a134a180 : JumpDefect [(1, 2), (31, 45)]
    [(1, 2, 31)] := jumpDefect _ _ (by decide +kernel)
-- regulament/asf/2017/1#art:1: outer and inner list
theorem par_jump_aa7bab1e5c9c : JumpDefect [(1, 3), (41, 68)]
    [(2, 3, 41)] := jumpDefect _ _ (by decide +kernel)
-- regulament/asf/2018/2#art:1: outer and inner list
theorem par_jump_b87cd02889a8 : JumpDefect [(1, 2), (63, 66)]
    [(1, 2, 63)] := jumpDefect _ _ (by decide +kernel)
-- regulament/asf/2020/29#art:1: outer and inner list
theorem par_jump_d0b872e0a84d : JumpDefect [(1, 2), (51, 54)]
    [(1, 2, 51)] := jumpDefect _ _ (by decide +kernel)
-- regulament/asf/2021/3#art:1: outer and inner list
theorem par_jump_a37a536aba88 : JumpDefect [(1, 3), (42, 45)]
    [(2, 3, 42)] := jumpDefect _ _ (by decide +kernel)
-- regulament/asf/2021/3#art:1: outer and inner list
theorem par_jump_72f4d354703b : JumpDefect [(1, 2), (46, 47)]
    [(1, 2, 46)] := jumpDefect _ _ (by decide +kernel)
-- regulament/asf/2021/3#art:1: outer and inner list
theorem par_jump_a0fe07c9f5ee : JumpDefect [(1, 11), (49, 49)]
    [(10, 11, 49)] := jumpDefect _ _ (by decide +kernel)
-- regulament/asf/2021/3#art:1: outer and inner list
theorem par_jump_21922ba44a6b : JumpDefect [(1, 2), (60, 62)]
    [(1, 2, 60)] := jumpDefect _ _ (by decide +kernel)
-- regulament/asf/2021/3#art:1: outer and inner list
theorem par_jump_558e5b45cb10 : JumpDefect [(1, 12), (63, 63)]
    [(11, 12, 63)] := jumpDefect _ _ (by decide +kernel)
-- regulament/asf/2021/3#art:1: outer and inner list
theorem par_jump_56fae1000510 : JumpDefect [(1, 2), (77, 78)]
    [(1, 2, 77)] := jumpDefect _ _ (by decide +kernel)
-- regulament/asf/2021/3#art:1: outer and inner list
theorem par_jump_ec9b553fd1cf : JumpDefect [(1, 4), (79, 79)]
    [(3, 4, 79)] := jumpDefect _ _ (by decide +kernel)
-- regulament/asf/2021/3#art:1: outer and inner list
theorem par_jump_b47e281b86f5 : JumpDefect [(1, 3), (80, 80)]
    [(2, 3, 80)] := jumpDefect _ _ (by decide +kernel)
-- regulament/asf/2021/3#art:1: outer and inner list
theorem par_jump_2c1d1f36ed2c : JumpDefect [(1, 5), (81, 81)]
    [(4, 5, 81)] := jumpDefect _ _ (by decide +kernel)
-- regulament/asf/2021/5#art:1: outer and inner list
theorem par_jump_85f885371588 : JumpDefect [(1, 3), (12, 19)]
    [(2, 3, 12)] := jumpDefect _ _ (by decide +kernel)
-- regulament/asf/2024/6#art:1: outer and inner list
theorem par_jump_cec50e03c41a : JumpDefect [(1, 4), (33, 58)]
    [(3, 4, 33)] := jumpDefect _ _ (by decide +kernel)
-- regulament/asf/2026/2#art:1: outer and inner list
theorem par_jump_c14fdfe9aba7 : JumpDefect [(1, 4), (18, 20)]
    [(3, 4, 18)] := jumpDefect _ _ (by decide +kernel)
-- regulament/asf/2026/2#art:1: items between
theorem par_jump_269775363174 : JumpDefect [(1, 1), (7, 7), (15, 15), (18, 18), (23, 23)]
    [(0, 1, 7), (1, 7, 15), (2, 15, 18), (3, 18, 23)] := jumpDefect _ _ (by decide +kernel)
-- regulament/bnr/1992/3616#text: number in the line
theorem par_jump_3191bd6895e9 : JumpDefect [(1, 1), (4, 6), (9, 11), (18, 20), (23, 23)]
    [(0, 1, 4), (3, 6, 9), (6, 11, 18), (9, 20, 23)] := jumpDefect _ _ (by decide +kernel)
-- regulament/bnr/1995/6#art:2: number in the line
theorem par_jump_a1badbeca9be : JumpDefect [(1, 1), (7, 9), (14, 14), (17, 17), (26, 27)]
    [(0, 1, 7), (3, 9, 14), (4, 14, 17), (5, 17, 26)] := jumpDefect _ _ (by decide +kernel)
-- regulament/bnr/2002/4#art:2: number in the line
theorem par_jump_3b3299b19500 : JumpDefect [(1, 1), (4, 4), (28, 29)]
    [(0, 1, 4), (1, 4, 28)] := jumpDefect _ _ (by decide +kernel)
-- regulament/bnr/2002/7#art:2: number in the line
theorem par_jump_dfb3b814a56f : JumpDefect [(1, 2), (4, 7), (10, 12)]
    [(1, 2, 4), (5, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- regulament/bnr/2002/7#art:2: outer and inner list
theorem par_jump_8a4e5725ddf0 : JumpDefect [(1, 2), (13, 16)]
    [(1, 2, 13)] := jumpDefect _ _ (by decide +kernel)
-- regulament/bnr/2005/9#art:1: number in the line, outer and inner list
theorem par_jump_d085f25a6987 : JumpDefect [(1, 1), (3, 6), (10, 11)]
    [(0, 1, 3), (4, 6, 10)] := jumpDefect _ _ (by decide +kernel)
-- regulament/bnr/2005/9#art:1: outer and inner list
theorem par_jump_6ccc0b8da9bd : JumpDefect [(1, 4), (13, 17)]
    [(3, 4, 13)] := jumpDefect _ _ (by decide +kernel)
-- regulament/bnr/2011/3#art:1: number in the line
theorem par_jump_91a733ee2be3 : JumpDefect [(1, 2), (5, 6), (8, 9)]
    [(1, 2, 5), (3, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- regulament/bnr/2011/4#art:52-2: number in the line
theorem par_jump_413256ed027d : JumpDefect [(6, 10), (12, 12)]
    [(4, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- regulament/bnr/2013/3#art:1: outer and inner list
theorem par_jump_603bfacf7557 : JumpDefect [(1, 4), (12, 16)]
    [(3, 4, 12)] := jumpDefect _ _ (by decide +kernel)
-- regulament/bnr/2020/11#art:1: outer and inner list
theorem par_jump_c45e896ac3b6 : JumpDefect [(1, 5), (104, 193)]
    [(4, 5, 104)] := jumpDefect _ _ (by decide +kernel)
-- regulament/bnr/2024/8#art:1: outer and inner list
theorem par_jump_2f8e02f9c9ed : JumpDefect [(1, 3), (13, 15)]
    [(2, 3, 13)] := jumpDefect _ _ (by decide +kernel)
-- regulament/cnvm/2002/15#art:14: number in the line (+ 1 more, also read wrongly)
theorem par_jump_acc79dba213c : JumpDefect [(3, 3), (9, 9), (19, 19)]
    [(0, 3, 9), (1, 9, 19)] := jumpDefect _ _ (by decide +kernel)
-- regulament/cnvm/2002/15#art:16: number in the line (+ 1 more, also read wrongly)
theorem par_jump_91debe5cde04 : JumpDefect [(8, 8), (11, 12)]
    [(0, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- regulament/cnvm/2005/13#pre: another series
theorem par_jump_66dea89cedad : JumpDefect [(1, 3), (16, 36)]
    [(2, 3, 16)] := jumpDefect _ _ (by decide +kernel)
-- regulament/cnvm/2006/2#pre: another series, number in the line
theorem par_jump_0472e401bf95 : JumpDefect [(1, 1), (30, 31), (34, 34)]
    [(0, 1, 30), (2, 31, 34)] := jumpDefect _ _ (by decide +kernel)
-- regulament/cnvm/2006/32#art:241: outer and inner list
theorem par_jump_6c5dd4593d55 : JumpDefect [(1, 9), (11, 21)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- regulament/cnvm/2012/2#art:unic: number in the line
theorem par_jump_f917a0edaacd : JumpDefect [(4, 11), (14, 14)]
    [(7, 11, 14)] := jumpDefect _ _ (by decide +kernel)
-- regulament/concurenta/1997/04-14#text: number in the line, new heading
theorem par_jump_4f8e1814040e : JumpDefect [(14, 19), (21, 29), (31, 37), (39, 39), (41, 42), (45, 46), (48, 48), (51, 54), (58, 59), (61, 69), (71, 79), (81, 86)]
    [(5, 19, 21), (14, 29, 31), (21, 37, 39), (22, 39, 41), (24, 42, 45), (26, 46, 48), (27, 48, 51), (31, 54, 58), (33, 59, 61), (42, 69, 71), (51, 79, 81)] := jumpDefect _ _ (by decide +kernel)
-- regulament/concurenta/1997/04-14#text: broken line, number in the line
theorem par_jump_8d4e104d95e4 : JumpDefect [(1, 1), (88, 89), (91, 99)]
    [(0, 1, 88), (2, 89, 91)] := jumpDefect _ _ (by decide +kernel)
-- regulament/concurenta/2026/09-17#text: new heading
theorem par_jump_fc2e82788eb6 : JumpDefect [(1, 10), (13, 13)]
    [(9, 10, 13)] := jumpDefect _ _ (by decide +kernel)
-- regulament/sanatate/2006/10-04#art:11: number in the line
theorem par_jump_67af9c82f3f4 : JumpDefect [(1, 6), (8, 9), (11, 19)]
    [(5, 6, 8), (7, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- regulament/sanatate/2006/10-04#art:11: number in the line
theorem par_jump_1a7e09f55ddd : JumpDefect [(1, 2), (4, 7), (9, 9), (11, 11)]
    [(1, 2, 4), (5, 7, 9), (6, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- regulament/transporturi/2004/06-22#art:7: number in the line
theorem par_jump_400a741413c6 : JumpDefect [(1, 2), (4, 5), (7, 9)]
    [(1, 2, 4), (3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- regulament/transporturi/2004/06-22#art:9: number in the line
theorem par_jump_83cdcdd5c39a : JumpDefect [(1, 9), (11, 19)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- regulament/transporturi/2004/06-22#art:13: number in the line
theorem par_jump_f02fa1d877d9 : JumpDefect [(2, 3), (5, 6), (8, 12)]
    [(1, 3, 5), (3, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- tratat/2003/10-16-acord-2#text: number in the line
theorem par_jump_b7ee6c7500cb : JumpDefect [(10, 21), (47, 50), (52, 61)]
    [(11, 21, 47), (15, 50, 52)] := jumpDefect _ _ (by decide +kernel)
-- tratat/2004/02-25-regulament#sec:c~17: outer and inner list, number in the line
theorem par_jump_408e147d4e0a : JumpDefect [(1, 1), (22, 22), (59, 59), (97, 97), (134, 134), (169, 169), (202, 202), (238, 238), (274, 274), (310, 310), (347, 347), (384, 384), (421, 421)]
    [(0, 1, 22), (1, 22, 59), (2, 59, 97), (3, 97, 134), (4, 134, 169), (5, 169, 202), (6, 202, 238), (7, 238, 274), (8, 274, 310), (9, 310, 347), (10, 347, 384), (11, 384, 421)] := jumpDefect _ _ (by decide +kernel)
-- tratat/2004/02-25-regulament#sec:2t: another series, not an item number
theorem par_jump_8763d022e1aa : JumpDefect [(60, 61), (84, 84), (94, 94), (102, 102), (114, 114), (183, 183)]
    [(1, 61, 84), (2, 84, 94), (3, 94, 102), (4, 102, 114), (5, 114, 183)] := jumpDefect _ _ (by decide +kernel)
-- tratat/2004/02-25-regulament#sec:2t: not an item number
theorem par_jump_628e6b3f82f1 : JumpDefect [(63, 63), (69, 69), (73, 73), (90, 90)]
    [(0, 63, 69), (1, 69, 73), (2, 73, 90)] := jumpDefect _ _ (by decide +kernel)
-- tratat/2004/02-25-regulament#sec:2t: not an item number
theorem par_jump_a561823db360 : JumpDefect [(74, 74), (80, 80)]
    [(0, 74, 80)] := jumpDefect _ _ (by decide +kernel)
-- tratat/2004/02-25-regulament#sec:2t: not an item number
theorem par_jump_02ed86805783 : JumpDefect [(76, 76), (107, 107)]
    [(0, 76, 107)] := jumpDefect _ _ (by decide +kernel)
-- tratat/2012/11-28-acord-2#text: number in the line, not an item number
theorem par_jump_e9a6b6986a99 : JumpDefect [(1, 1), (5, 5), (9, 9), (13, 14), (22, 22), (24, 24), (27, 27), (31, 31)]
    [(0, 1, 5), (1, 5, 9), (2, 9, 13), (4, 14, 22), (5, 22, 24), (6, 24, 27), (7, 27, 31)] := jumpDefect _ _ (by decide +kernel)
-- tratat/2013/06-20-amendament-2#text: number in the line
theorem par_jump_296b3a169075 : JumpDefect [(6, 6), (10, 19)]
    [(0, 6, 10)] := jumpDefect _ _ (by decide +kernel)
-- anexa/decizie-penitenciare-443-2016/anexa#art:98~2: not an item number
theorem art_repeat_8569a6e55439 : RepeatDefect [(98, 98), (98, 98), (98, 98), (98, 98), (98, 98), (98, 98), (98, 98), (98, 99), (101, 101), (101, 101), (101, 101), (101, 101), (101, 101), (101, 101), (170, 170), (170, 170), (170, 170), (170, 170), (170, 170), (170, 170), (170, 170), (170, 170), (170, 170), (174, 174), (174, 174), (174, 174), (174, 174), (174, 174), (174, 174), (174, 174)]
    [(0, 98), (1, 98), (2, 98), (3, 98), (4, 98), (5, 98), (6, 98), (9, 101), (10, 101), (11, 101), (12, 101), (13, 101), (15, 170), (16, 170), (17, 170), (18, 170), (19, 170), (20, 170), (21, 170), (22, 170), (24, 174), (25, 174), (26, 174), (27, 174), (28, 174), (29, 174)] := repeatDefect _ _ (by decide +kernel)
-- anexa/hg-54-2003/anexa#art:5~2: not an item number
theorem art_repeat_ec8f7899d95e : RepeatDefect [(5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 6), (8, 8), (10, 14), (17, 18), (20, 21), (26, 26), (30, 30), (32, 34), (39, 39), (41, 41), (43, 43), (50, 51), (55, 56), (58, 58), (60, 61), (67, 67), (75, 76), (78, 78)]
    [(0, 5), (1, 5), (2, 5), (3, 5), (4, 5), (5, 5), (6, 5), (7, 5)] := repeatDefect _ _ (by decide +kernel)
-- anexa/ordin-agricultura-188-2017/anexa-2#art:8~2: not an item number
theorem art_repeat_c9ab8bee32cd : RepeatDefect [(8, 8), (8, 8), (16, 16)]
    [(0, 8)] := repeatDefect _ _ (by decide +kernel)
-- anexa/ordin-anre-18-2019/anexa#art:326~2: not an item number (+ 1 more, also read wrongly)
theorem art_repeat_d8cda6938bd9 : RepeatDefect [(326, 326), (326, 326), (326, 326), (326, 326), (326, 326), (326, 326)]
    [(0, 326), (1, 326), (2, 326), (3, 326), (4, 326)] := repeatDefect _ _ (by decide +kernel)
-- anexa/ordin-mediu-3200-2022/anexa#art:2~2: not an item number
theorem art_repeat_5069618ee4de : RepeatDefect [(1, 2), (2, 9), (11, 27), (29, 29)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- anexa/ordin-transporturi-255-2026/anexa#art:25~2: not an item number
theorem art_repeat_7126553ecd93 : RepeatDefect [(25, 25), (25, 25)]
    [(0, 25)] := repeatDefect _ _ (by decide +kernel)
-- norma/ansvsa/2011/03-30#art:4~2: not an item number
theorem art_repeat_f0ef4aab8a8f : RepeatDefect [(4, 4), (4, 4)]
    [(0, 4)] := repeatDefect _ _ (by decide +kernel)
-- ordin/agricultura/1997/96#sec:13~2: not an item number
theorem art_repeat_ac84401bada7 : RepeatDefect [(13, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 13), (37, 37)]
    [(0, 13), (1, 13), (2, 13), (3, 13), (4, 13), (5, 13)] := repeatDefect _ _ (by decide +kernel)
-- ordin/agricultura/1999/11#sec:13~2: not an item number
theorem art_repeat_02dd8fc0ecd6 : RepeatDefect [(13, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 13), (37, 37)]
    [(0, 13), (1, 13), (2, 13), (3, 13), (4, 13), (5, 13), (6, 13)] := repeatDefect _ _ (by decide +kernel)
-- ordin/concurenta/2002/103#art:5~2: not an item number
theorem art_repeat_131fef6b2737 : RepeatDefect [(5, 5), (5, 5), (5, 5), (5, 5), (5, 5)]
    [(0, 5), (1, 5), (2, 5), (3, 5)] := repeatDefect _ _ (by decide +kernel)
-- tratat/2006/04-20-protocol#art:5~2: not an item number
theorem art_repeat_328bdf9a5efe : RepeatDefect [(5, 5), (5, 5), (5, 5), (5, 5), (9, 9), (9, 9)]
    [(0, 5), (1, 5), (2, 5), (4, 9)] := repeatDefect _ _ (by decide +kernel)

/-! ## Controls: the same checkers refuse a planted fault -/
example : chkRepeat [(98, 98), (98, 98), (98, 98), (98, 98), (98, 98), (98, 98), (98, 98), (98, 99), (101, 101), (101, 101), (101, 101), (101, 101), (101, 101), (101, 101), (170, 170), (170, 170), (170, 170), (170, 170), (170, 170), (170, 170), (170, 170), (170, 170), (170, 170), (174, 174), (174, 174), (174, 174), (174, 174), (174, 174), (174, 174), (174, 174)] [(1, 98)] = false := by decide +kernel
example : chkRepeat [(98, 98), (98, 98), (98, 98), (98, 98), (98, 98), (98, 98), (98, 98), (98, 99), (101, 101), (101, 101), (101, 101), (101, 101), (101, 101), (101, 101), (170, 170), (170, 170), (170, 170), (170, 170), (170, 170), (170, 170), (170, 170), (170, 170), (170, 170), (174, 174), (174, 174), (174, 174), (174, 174), (174, 174), (174, 174), (174, 174)] [] = false := by decide +kernel
example : chkJump [(1, 1), (7, 7)] [(0, 1, 8)] = false := by decide +kernel
example : chkDate 2001 9 30 30 = false := by decide  -- the last day of that month exists

end National.DefRO
