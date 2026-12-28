-- proof-id: pf-a8adc65b198a
import SeqFaults
import DateFaults
/-!
# France: numbered lists and dates that depart from the plain order

16 of the 320 theorems are the proof of a published error record. The other 304 were each compared with the held text
of the provision named above them. In 13 the numbers are printed as stated and the law itself explains the repeat or
the gap: a true statement about the printed numbering, not a fault. In 46 they are printed as stated and the held
text does not explain it: every one was read with its surrounding text, and none is claimed
here as an error. 245 are withdrawn: the list had been read wrongly from the text, so the statement
says nothing about the law. The withdrawn and the explained ones were first sorted by rule. Then each was read once,
in the provision named above it, from an extract of the held text at the places concerned, and the full text was
opened where the extract did not settle the matter: 102 of 9,081 over all ten countries changed class. Where a
comment only counts further provisions, those were sorted by rule. In 5 the list was corrected against the text; the
comment says how. Where one theorem stands for several provisions, the comment names one of the strongest class and
counts the others.

A list is written by its runs of consecutive numbers: `[(1, 3), (3, 7)]` is 1, 2, 3, 3, 4, 5, 6, 7. `RepeatDefect`
and `JumpDefect` (lib/SeqFaults.lean) give every place, counted from 0, where a number repeats or numbers are left
out; `NoSuchDate y m d n` (lib/DateFaults.lean) says that month `m` has `n` days. Encoded: the numbers as printed, in
document order; a list may start after its first number when that stands in the heading line. The line above each
names the provision (act#place), except where the text explains nothing. -/
namespace National.DefFR
open SeqFaults DateFaults

/-! ## Carried by a published error record (16)

Each is the proof behind the error record named above it (`errors/`): two items of one list of the law bear the same
number, or a printed date does not exist. -/
-- error record 3503c7892a6586d62471a56affce: textes/arrete/2015/arrete-2015-09-23-268139#art:4
-- The same date or numbering is also at textes/arrete/2004/arrete-2004-07-26-402982#art:3 and 9 more, which this record does not cover.
theorem par_repeat_229688a0c591 : RepeatDefect [(1, 3), (3, 3)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- error record 17c4ac04df4e25353d020148ee97: textes/arrete/1987/arrete-1987-11-23-086401#art:322-6-1 (and 1 more)
-- error record 17c4ac04df4e25353d020148ee97: textes/arrete/1987/arrete-1987-11-23-086401#art:322-6-1
theorem par_repeat_963399ad0559 : RepeatDefect [(1, 5), (5, 6)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- error record 27b06f5de7f95e9eea4e6a70614d: textes/arrete/2012/arrete-2012-12-14-828222#art:14
-- The same date or numbering is also at textes/arrete/2010/arrete-2010-10-20-986794#legiarti:24727794, which this record does not cover.
theorem par_repeat_a5c7634c3906 : RepeatDefect [(1, 13), (13, 13)]
    [(12, 13)] := repeatDefect _ _ (by decide +kernel)
-- error record 0910d1779f4bb1395521bd628cc4: textes/arrete/1998/arrete-1998-04-14-947670#ann-suite
theorem date_2004_9_31 : NoSuchDate 2004 9 31 30 := noSuchDate (by decide)
-- error record cbe098d77148d71dbab1e128d5f4: textes/arrete/2004/arrete-2004-12-30-009039#art:6
theorem date_1989_9_31 : NoSuchDate 1989 9 31 30 := noSuchDate (by decide)
-- error record 33e9ff4176587f8eea3bae3a4258: textes/arrete/2007/arrete-2007-06-27-056568#art:10
theorem date_1963_2_29 : NoSuchDate 1963 2 29 28 := noSuchDate (by decide)
-- error record 0c86e9e9459979d262a04b7daf7b: textes/arrete/2012/arrete-2012-09-01-288121#art:2
theorem date_2012_9_31 : NoSuchDate 2012 9 31 30 := noSuchDate (by decide)
-- error record a2aed1c6ecd4731c4546876dd65a: textes/arrete/2025/arrete-2025-09-08-215303#art:3
theorem date_2024_6_31 : NoSuchDate 2024 6 31 30 := noSuchDate (by decide)
-- error record 009802fea3c61e099e6025a67618: textes/decret/1985/decret-85-1018#art:5
theorem date_1959_6_31 : NoSuchDate 1959 6 31 30 := noSuchDate (by decide)
-- error record cc098ec9af6d44dbcd408930ec80: textes/decret/2015/decret-2015-1877#art:3
theorem date_2017_11_31 : NoSuchDate 2017 11 31 30 := noSuchDate (by decide)
-- error record 2bc4583075f97bb70307a3dd0752: textes/decret/2017/decret-2017-194#art:87
theorem date_2016_6_31 : NoSuchDate 2016 6 31 30 := noSuchDate (by decide)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:227-2-9 (and 5 more)
-- error record 55bc651c2064f8357765b5b4108c: textes/arrete/2026/arrete-2026-04-24-063509#legiarti:54063600
-- error record 8fd5bfd8c8b99ebe4ace89a39c68: textes/arrete/2020/arrete-2020-11-20-059162#legiarti:43059175
theorem par_repeat_d1d9856a2d34 : RepeatDefect [(1, 3), (3, 4)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/2026/arrete-2026-07-27-655865#legiarti:54655976
-- error record dde8d5d4664409e7bec71c3f2f48: textes/arrete/2026/arrete-2026-07-27-655865#legiarti:54655976
theorem par_repeat_049e7f26c710 : RepeatDefect [(9, 11), (11, 11), (13, 15)]
    [(2, 11)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/2026/arrete-2026-10-14-989186#art:1
-- error record 60dfd7595ae1455c323d5d0cc910: textes/arrete/2026/arrete-2026-10-14-989186#art:1
theorem par_repeat_4058f4d6a47f : RepeatDefect [(1, 5), (5, 9), (9, 14), (14, 18), (18, 29)]
    [(4, 5), (9, 9), (15, 14), (20, 18)] := repeatDefect _ _ (by decide +kernel)
-- textes/decret/1911/decret-1911-05-03-328769#art:32
-- error record c0fed4ecb19e7bd0a399681da631: textes/decret/1911/decret-1911-05-03-328769#art:32
theorem par_repeat_b26b3f671a4e : RepeatDefect [(1, 2), (2, 2), (4, 6)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- textes/decret/2009/decret-2009-507#art:6-2bis
-- error record 059a9bf26ab1da6939e778b4b7c1: textes/decret/2009/decret-2009-507#art:6-2bis
theorem par_repeat_14acda5a6b78 : RepeatDefect [(1, 4), (4, 6)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)

/-! ## Printed twice, and not explained by the text (9)

The number stands twice in one list or in two articles in a row, and nothing in the held text explains it. All were
read in place. No error is
claimed, and the provisions are not named. -/
theorem par_repeat_654c974c9054 : RepeatDefect [(1, 2), (2, 2)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_82bba82f809b : RepeatDefect [(10, 11), (11, 12)]
    [(1, 11)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_a1208f0bc529 : RepeatDefect [(1, 2), (2, 7)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_976277112a3d : RepeatDefect [(1, 4), (4, 7)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_e55a440b85b0 : RepeatDefect [(1, 2), (2, 5)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_117705a1f138 : RepeatDefect [(1, 5), (5, 7)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_f9b53b3cf778 : RepeatDefect [(1, 39), (39, 39)]
    [(38, 39)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_81650c30f8ec : RepeatDefect [(1, 5), (5, 17)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_681de86b9208 : RepeatDefect [(1, 7), (7, 8)]
    [(6, 7)] := repeatDefect _ _ (by decide +kernel)

/-! ## Numbers left out, and not explained by the text (37)

The numbers are printed as stated and the held text does not say why some are missing. All were read in place. Mostly
the held text is the law as in force, or a translation, where a repealed item can vanish without a mark; the held
copy may also have lost a line. No error is claimed,
and the provisions are not named. -/
theorem par_jump_c243b5f55421 : JumpDefect [(1, 2), (4, 9)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_11a5c5ecd37f : JumpDefect [(1, 2), (4, 5)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_594ce4a888d3 : JumpDefect [(1, 2), (4, 4)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_d40430729c70 : JumpDefect [(1, 1), (3, 3)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_fa87ec31fee9 : JumpDefect [(1, 4), (6, 6)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_34371ea6235c : JumpDefect [(1, 3), (5, 7)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_3f4eafdcc92c : JumpDefect [(1, 3), (5, 6)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_0eb45ed665af : JumpDefect [(2, 2), (5, 5)]
    [(0, 2, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_5133c0bc7fcd : JumpDefect [(1, 4), (6, 7)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_4fbb504dc79d : JumpDefect [(1, 1), (4, 4)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_6b9e74241aea : JumpDefect [(1, 4), (6, 7)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_dcaf830ef0b5 : JumpDefect [(1, 2), (4, 6)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_fa7d4348fcf9 : JumpDefect [(1, 3), (5, 5)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_7b294471e553 : JumpDefect [(1, 3), (5, 8)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_a30cf9613fa5 : JumpDefect [(1, 2), (4, 13)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_5cd6718361c8 : JumpDefect [(1, 7), (9, 9)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_032411250725 : JumpDefect [(1, 6), (11, 11)]
    [(5, 6, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_78d1a160a36e : JumpDefect [(1, 1), (3, 12)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_2a38d20e8c03 : JumpDefect [(3, 3), (6, 7), (12, 12)]
    [(0, 3, 6), (2, 7, 12)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_28f72ea92531 : JumpDefect [(1, 2), (6, 6)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_f16f0554083b : JumpDefect [(1, 10), (14, 18)]
    [(9, 10, 14)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_ecd687667697 : JumpDefect [(1, 9), (12, 13)]
    [(8, 9, 12)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_fb3affcbb879 : JumpDefect [(1, 2), (4, 6), (8, 8)]
    [(1, 2, 4), (4, 6, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_a9149c976eab : JumpDefect [(1, 20), (22, 28), (30, 33)]
    [(19, 20, 22), (26, 28, 30)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_9b4c1d41028b : JumpDefect [(1, 9), (11, 12)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_facfdeaec741 : JumpDefect [(1, 10), (12, 12)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_12744334bf69 : JumpDefect [(1, 1), (3, 3), (5, 7)]
    [(0, 1, 3), (1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_e111e03417b5 : JumpDefect [(1, 3), (6, 6)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_c22f4adf7c16 : JumpDefect [(2, 10), (12, 15)]
    [(8, 10, 12)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_178ae822a210 : JumpDefect [(1, 4), (7, 15)]
    [(3, 4, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_fe8d3b4ccb11 : JumpDefect [(1, 6), (14, 15)]
    [(5, 6, 14)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_1e9ce53119ee : JumpDefect [(1, 5), (7, 15)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_d42762dbcaa5 : JumpDefect [(1, 16), (18, 25)]
    [(15, 16, 18)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_e2826b8277b4 : JumpDefect [(1, 16), (18, 26)]
    [(15, 16, 18)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_e231e0bcf29f : JumpDefect [(1, 3), (5, 5)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_85edfe27704c : JumpDefect [(1, 1), (3, 5)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_002b8cb4749d : JumpDefect [(1, 2), (4, 8)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)

/-! ## Printed as stated, and explained by the law (13)

True statements about the printed numbering, not faults. Repealed or reserved item: the text says so in place of the
item. Amending text: only the changed items are printed, or the new text is quoted beside the old. Suffix or variant:
5bis, 5a or 5/1 follows 5, or two alternatives share a number. Annex and second text: each has its own numbering.
Versions: the wordings for two regions, dates or languages follow each other. Budget headings: only the headings that
receive money are listed. -/
-- codes/code-general-des-impots-cgi#art:220: repealed or reserved item (+ 1 read wrongly)
theorem par_repeat_b4dac0f0bc26 : RepeatDefect [(1, 4), (4, 5)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- textes/decret/2023/decret-2023-995#legiarti:48278434: amending text
theorem par_repeat_d939299fafc2 : RepeatDefect [(1, 5), (5, 8)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- codes/code-general-des-impots-annexe-ii-cgianii#art:267bis: repealed or reserved item
theorem par_jump_7bbdfd700286 : JumpDefect [(1, 1), (5, 8)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-impots-cgi#art:40: repealed or reserved item (+ 1 read wrongly)
theorem par_jump_4cc0632a44cb : JumpDefect [(2, 2), (4, 5)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-impots-cgi#art:145: repealed or reserved item
theorem par_jump_350be7aad5ec : JumpDefect [(1, 2), (4, 4), (6, 9)]
    [(1, 2, 4), (2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:223aii-1-2: suffix or variant
theorem par_jump_03dd054904c4 : JumpDefect [(2, 13), (15, 16)]
    [(11, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2021/arrete-2021-12-29-018123#art:1: suffix or variant
theorem par_jump_9a37881c4a67 : JumpDefect [(1, 11), (13, 19)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2021/arrete-2021-12-29-018123#art:2: suffix or variant
theorem par_jump_da79226e71c7 : JumpDefect [(1, 13), (15, 21)]
    [(12, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- textes/decret/2007/decret-2007-1735#art:11: amending text
theorem par_jump_ccae91c48279 : JumpDefect [(11, 11), (38, 38)]
    [(0, 11, 38)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2024/arrete-2024-07-01-873902#legiarti:49873912: repealed or reserved item (+ 5 read wrongly)
theorem par_jump_03f84991956e : JumpDefect [(1, 1), (6, 6)]
    [(0, 1, 6)] := jumpDefect _ _ (by decide +kernel)
-- textes/decret/2024/decret-2024-58#legiarti:49065109: repealed or reserved item (+ 2 read wrongly)
theorem par_jump_442a34734bc3 : JumpDefect [(1, 2), (5, 7)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- textes/decret/1989/decret-89-112#legiarti:21258043: repealed or reserved item; list corrected: numbers printed
--   inside a line put back
theorem par_jump_2a207358b5ad : JumpDefect [(1, 1), (5, 11)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
-- textes/decret/2024/decret-2024-58#legiarti:49065109: repealed or reserved item; list corrected: numbers printed
--   inside a line put back
theorem par_jump_7eaa9424c576 : JumpDefect [(1, 3), (6, 8), (11, 19), (22, 58)]
    [(2, 3, 6), (5, 8, 11), (14, 19, 22)] := jumpDefect _ _ (by decide +kernel)

/-! ## Withdrawn: the list was read wrongly (245)

The theorem is true of its own numbers, but the law does not print them as one list, so it says nothing about the
law. Two lists; outer and inner list: numbers of different lists were joined. New heading: another list begins there.
Two columns: a table or two languages side by side. Number in the line: the number said to be missing is printed
inside a line or in another form. Not an item number: part of a longer label, an amount, a reference. Items between:
items with those numbers stand between the two and were missed, or belong to another list. Another series; broken
line; printed range: the next number is not the next item. -/
-- textes/arrete/2009/arrete-2009-12-28-679158#legiarti:21679162: not an item number (+ 1 more, also read wrongly)
theorem par_jump_db4292daf68f : JumpDefect [(10, 14), (73, 75), (85, 85), (91, 91)]
    [(4, 14, 73), (7, 75, 85), (8, 85, 91)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2011/arrete-2011-12-29-097223#legiarti:25097227: not an item number
theorem par_jump_57e19adc4881 : JumpDefect [(10, 14), (73, 75), (85, 85)]
    [(4, 14, 73), (7, 75, 85)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1983/arrete-1983-12-28-071777#art:1: outer and inner list
theorem par_jump_f2304f9945ae : JumpDefect [(1, 2), (12, 15)]
    [(1, 2, 12)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:0: new heading
theorem par_repeat_c7c3a2b316c9 : RepeatDefect [(1, 2), (2, 2), (21, 22)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- codes/code-general-des-impots-annexe-iii-cgianiii#ai-bis:b46: two lists (+ 9 more, also read wrongly)
theorem par_repeat_262e8db2315c : RepeatDefect [(1, 2), (2, 3)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- codes/code-general-des-impots-annexe-iii-cgianiii#ai-septies:46: two lists (+ 12 more, also read wrongly)
theorem par_repeat_f0938464d9d0 : RepeatDefect [(2, 2), (2, 3)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- codes/code-general-des-impots-annexe-iii-cgianiii#art:348: two lists (+ 5 more, also read wrongly)
theorem par_repeat_a15cefa77369 : RepeatDefect [(2, 2), (2, 2), (2, 2)]
    [(0, 2), (1, 2)] := repeatDefect _ _ (by decide +kernel)
-- codes/code-general-des-impots-cgi#art:31: two lists
theorem par_repeat_406a5e5f88f4 : RepeatDefect [(1, 2), (2, 9)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- codes/code-general-des-impots-cgi#art:117quater: two lists (+ 3 more, also read wrongly)
theorem par_repeat_bd15908a86ae : RepeatDefect [(2, 2), (2, 5)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- codes/code-general-des-impots-cgi#art:1517: two lists (+ 14 more, also read wrongly)
theorem par_repeat_d3365dd661cf : RepeatDefect [(2, 2), (2, 2)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- codes/code-general-des-impots-cgi#art:235terc: two lists (+ 2 more, also read wrongly)
theorem par_repeat_b542a7d8d040 : RepeatDefect [(1, 2), (2, 2), (2, 2)]
    [(1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- codes/code-general-des-impots-cgi#art:1379-0bis: two lists
theorem par_repeat_4be675660581 : RepeatDefect [(2, 2), (2, 2), (2, 3)]
    [(0, 2), (1, 2)] := repeatDefect _ _ (by decide +kernel)
-- codes/code-general-des-impots-cgi#art:1754: two lists (+ 1 more, also read wrongly)
theorem par_repeat_62c1d3f92602 : RepeatDefect [(1, 2), (2, 8)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/1980/arrete-1980-06-02-070592#art:2: two lists
theorem par_repeat_2c837dcdbf5c : RepeatDefect [(1, 7), (7, 7)]
    [(6, 7)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:210-17: outer and inner list (+ 5 more, also read wrongly)
theorem par_repeat_04f7a13d95dd : RepeatDefect [(1, 2), (2, 4)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:221/xiv:1: outer and inner list (+ 2 more, also read wrongly)
theorem par_repeat_bd5cb1c41728 : RepeatDefect [(1, 2), (2, 6)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/2006/arrete-2006-03-08-053552#art:3: two lists (+ 3 more, also read wrongly)
theorem par_repeat_c55ed1907efc : RepeatDefect [(1, 4), (4, 4)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/2002/arrete-2002-05-03-877176#art:1: not an item number (+ 1 more, also read wrongly)
theorem par_repeat_d61a3c21d0c9 : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2)]
    [(0, 2), (1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/2004/arrete-2004-08-19-842844#art:3: two lists, not an item number
theorem par_repeat_0b5745e4c467 : RepeatDefect [(3, 3), (3, 3), (3, 3), (3, 3)]
    [(0, 3), (1, 3), (2, 3)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/2004/arrete-2004-11-18-894844#art:1: outer and inner list
theorem par_repeat_1a409a12ec9e : RepeatDefect [(1, 3), (3, 7)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/2012/arrete-2012-04-10-707289#legiarti:30313043: outer and inner list
theorem par_repeat_b9d0a5bdd890 : RepeatDefect [(1, 6), (6, 6)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/2006/arrete-2006-09-15-491551#art:15: not an item number
theorem par_repeat_de98d95d3413 : RepeatDefect [(1, 3), (3, 3), (3, 3), (3, 3), (3, 4), (4, 9)]
    [(2, 3), (3, 3), (4, 3), (5, 3), (7, 4)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/2007/arrete-2007-12-18-745380#art:3: two lists, not an item number
theorem par_repeat_b4e589e64273 : RepeatDefect [(1, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3)]
    [(2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (7, 3), (8, 3), (9, 3), (10, 3), (11, 3), (12, 3), (13, 3)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/2008/arrete-2008-12-22-032853#ii: two columns
theorem par_repeat_2a71a6e8046f : RepeatDefect [(5, 5), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (40, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 41), (60, 60), (60, 60), (60, 60), (60, 60), (60, 60), (60, 60), (60, 60), (60, 60), (60, 60), (60, 60), (60, 61), (61, 61), (61, 62), (62, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 64), (64, 64), (64, 64), (64, 64), (74, 74), (74, 74), (74, 74), (74, 74), (74, 74), (74, 74), (74, 74), (74, 75), (85, 85), (90, 90), (90, 90), (90, 90), (90, 90), (90, 90), (92, 92), (92, 92), (92, 92), (92, 92), (92, 92), (92, 92), (92, 92), (92, 92), (92, 92), (92, 92), (92, 92), (92, 92), (92, 92), (92, 92), (92, 92), (92, 92), (92, 92), (92, 92), (92, 92), (92, 92), (92, 92), (92, 92), (92, 92), (92, 93)]
    [(1, 22), (2, 22), (3, 22), (4, 22), (5, 22), (6, 22), (7, 22), (8, 22), (9, 22), (10, 22), (11, 22), (13, 40), (14, 40), (15, 40), (16, 40), (17, 40), (20, 60), (21, 60), (22, 60), (23, 60), (24, 60), (25, 60), (26, 60), (27, 60), (28, 60), (29, 60), (31, 61), (32, 61), (34, 62), (36, 63), (37, 63), (38, 63), (39, 63), (40, 63), (41, 63), (42, 63), (43, 63), (44, 63), (45, 63), (46, 63), (47, 63), (48, 63), (49, 63), (50, 63), (51, 63), (53, 64), (54, 64), (55, 64), (57, 74), (58, 74), (59, 74), (60, 74), (61, 74), (62, 74), (63, 74), (67, 90), (68, 90), (69, 90), (70, 90), (72, 92), (73, 92), (74, 92), (75, 92), (76, 92), (77, 92), (78, 92), (79, 92), (80, 92), (81, 92), (82, 92), (83, 92), (84, 92), (85, 92), (86, 92), (87, 92), (88, 92), (89, 92), (90, 92), (91, 92), (92, 92), (93, 92), (94, 92)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/2008/arrete-2008-12-22-032853#ii: two columns
theorem par_repeat_16e673203a75 : RepeatDefect [(1, 1), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (51, 51), (51, 51), (51, 51), (51, 51), (51, 51), (51, 51), (51, 51), (51, 51), (51, 51), (51, 51), (51, 51), (51, 51), (51, 51), (51, 51), (51, 51), (51, 52), (52, 52), (52, 52), (52, 52), (52, 52), (52, 52), (52, 52), (52, 52), (52, 52), (52, 52), (52, 52), (52, 52), (52, 52), (52, 52), (55, 55), (55, 55), (55, 55), (55, 55), (55, 55), (55, 55), (55, 55), (55, 55), (55, 55), (55, 55), (55, 55), (55, 55), (55, 55), (63, 63), (92, 92)]
    [(1, 15), (2, 15), (3, 15), (4, 15), (5, 15), (6, 15), (7, 15), (8, 15), (9, 15), (10, 15), (11, 15), (12, 15), (13, 15), (14, 15), (15, 15), (16, 15), (17, 15), (18, 15), (19, 15), (20, 15), (21, 15), (22, 15), (23, 15), (24, 15), (25, 15), (26, 15), (27, 15), (28, 15), (29, 15), (30, 15), (31, 15), (32, 15), (33, 15), (34, 15), (35, 15), (36, 15), (37, 15), (38, 15), (39, 15), (40, 15), (41, 15), (42, 15), (43, 15), (45, 51), (46, 51), (47, 51), (48, 51), (49, 51), (50, 51), (51, 51), (52, 51), (53, 51), (54, 51), (55, 51), (56, 51), (57, 51), (58, 51), (59, 51), (61, 52), (62, 52), (63, 52), (64, 52), (65, 52), (66, 52), (67, 52), (68, 52), (69, 52), (70, 52), (71, 52), (72, 52), (73, 52), (75, 55), (76, 55), (77, 55), (78, 55), (79, 55), (80, 55), (81, 55), (82, 55), (83, 55), (84, 55), (85, 55), (86, 55)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/2008/arrete-2008-12-22-084208#legiarti:20084216: two lists
theorem par_repeat_1539bd3244a7 : RepeatDefect [(1, 1), (3, 3), (3, 3)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/2009/arrete-2009-02-09-245458#art:4: not an item number
theorem par_repeat_9b98b6c6ba1f : RepeatDefect [(4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4)]
    [(0, 4), (1, 4), (2, 4), (3, 4), (4, 4), (5, 4)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/2009/arrete-2009-02-09-245458#art:12: two lists, not an item number
theorem par_repeat_3bf5402709d7 : RepeatDefect [(1, 6), (12, 12), (12, 12), (12, 12), (12, 12), (12, 12)]
    [(6, 12), (7, 12), (8, 12), (9, 12)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/2009/arrete-2009-02-09-245458#art:15: not an item number
theorem par_repeat_d4ee1287dab9 : RepeatDefect [(15, 15), (15, 15), (15, 15), (15, 15), (15, 15)]
    [(0, 15), (1, 15), (2, 15), (3, 15)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/2010/arrete-2010-03-15-978341#art:1: two columns
theorem par_repeat_3bead11bc373 : RepeatDefect [(1, 8), (8, 10), (10, 13), (13, 13)]
    [(7, 8), (10, 10), (14, 13)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/2010/arrete-2010-03-15-978894#art:2: two columns, not an item number
theorem par_repeat_ca7f7eeab0b0 : RepeatDefect [(1, 3), (3, 3), (3, 5), (5, 8)]
    [(2, 3), (3, 3), (6, 5)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/2010/arrete-2010-03-15-978894#art:4: not an item number
theorem par_repeat_611aa6c81c92 : RepeatDefect [(1, 3), (5, 5), (5, 9)]
    [(3, 5)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/2010/arrete-2010-03-15-978894#art:5: two columns, not an item number
theorem par_repeat_ba10ef255984 : RepeatDefect [(1, 3), (3, 3), (3, 4), (4, 5), (5, 6), (6, 7)]
    [(2, 3), (3, 3), (5, 4), (7, 5), (9, 6)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/2010/arrete-2010-03-15-978894#art:6: not an item number, two columns
theorem par_repeat_a70c972a2858 : RepeatDefect [(1, 3), (3, 4), (4, 5), (5, 6), (6, 6)]
    [(2, 3), (4, 4), (6, 5), (8, 6)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/2016/arrete-2016-07-15-916878#legiarti:32916893: two lists
theorem par_repeat_f9f63735c252 : RepeatDefect [(1, 5), (5, 5)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/2014/arrete-2014-09-30-536876#legiarti:43051315: outer and inner list
theorem par_repeat_f0832b815306 : RepeatDefect [(1, 3), (3, 10)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/2018/arrete-2018-02-15-672535#legiarti:38013499: two lists
theorem par_repeat_0786f9f85fde : RepeatDefect [(8, 8), (8, 8)]
    [(0, 8)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/2018/arrete-2018-08-03-296582#art:41-3: two columns, not an item number
theorem par_repeat_aa5f15a46f54 : RepeatDefect [(4, 4), (4, 4), (4, 4)]
    [(0, 4), (1, 4)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/2020/arrete-2020-02-13-638519#legiarti:41638532: outer and inner list (+ 1 more, also read wrongly)
theorem par_repeat_5e46f79ec133 : RepeatDefect [(1, 3), (3, 6)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/2020/arrete-2020-10-16-437314#legiarti:49328972: two lists, not an item number
theorem par_repeat_f3319d028c92 : RepeatDefect [(1, 2), (2, 2), (2, 2), (2, 3)]
    [(1, 2), (2, 2), (3, 2)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/2021/arrete-2021-03-31-355804#art:11: not an item number (+ 2 more, also read wrongly)
theorem par_repeat_2ac13cafcc4f : RepeatDefect [(1, 3), (3, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 9), (9, 18)]
    [(2, 3), (3, 3), (4, 3), (5, 3), (7, 4), (8, 4), (10, 5), (15, 9)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/2021/arrete-2021-03-31-355804#art:16: not an item number (+ 1 more, also read wrongly)
theorem par_repeat_45587e966a56 : RepeatDefect [(1, 3), (3, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 9), (9, 11), (13, 16)]
    [(2, 3), (3, 3), (4, 3), (5, 3), (7, 4), (8, 4), (10, 5), (15, 9)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/2021/arrete-2021-05-05-520785#legiarti:51916174: two lists
theorem par_repeat_7d9621b62338 : RepeatDefect [(1, 2), (2, 3), (6, 8)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/2022/arrete-2022-12-19-819156#legiarti:46819164: two lists
theorem par_repeat_0782e1d497b1 : RepeatDefect [(1, 2), (2, 2), (10, 13)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/2023/arrete-2023-12-27-720768#legiarti:48720778: two columns
theorem par_repeat_ca6f13bf5dc5 : RepeatDefect [(13, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14)]
    [(1, 14), (2, 14), (3, 14), (4, 14), (5, 14), (6, 14), (7, 14), (8, 14)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/2024/arrete-2024-12-20-833967#legiarti:50834035: two lists
theorem par_repeat_53bd7ece60ec : RepeatDefect [(1, 4), (7, 7), (7, 7)]
    [(4, 7)] := repeatDefect _ _ (by decide +kernel)
-- textes/decret/2008/decret-2008-808#legiarti:19764174: not an item number, two lists
theorem par_repeat_754769773c89 : RepeatDefect [(2, 2), (2, 3), (3, 5), (5, 6), (6, 12), (14, 17), (22, 25), (27, 29), (31, 31), (31, 31), (33, 37), (37, 40), (42, 42)]
    [(0, 2), (2, 3), (5, 5), (7, 6), (26, 31), (32, 37)] := repeatDefect _ _ (by decide +kernel)
-- textes/loi/2009/loi-2009-1673#art:78: two lists
theorem par_repeat_c7ef919ac9e5 : RepeatDefect [(1, 2), (2, 2), (2, 2), (2, 4)]
    [(1, 2), (2, 2), (3, 2)] := repeatDefect _ _ (by decide +kernel)
-- textes/loi/2016/loi-2016-1547#art:112: two lists
theorem par_repeat_f9e0aec95a35 : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2), (2, 3)]
    [(0, 2), (1, 2), (2, 2), (3, 2)] := repeatDefect _ _ (by decide +kernel)
-- textes/loi/2018/loi-2018-1317#art:201: two lists
theorem par_repeat_ead0aa0ca064 : RepeatDefect [(2, 2), (2, 6)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:213-4-8: number in the line (+ 2 more, also read wrongly)
theorem par_jump_e522cc358a10 : JumpDefect [(1, 1), (3, 8)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1983/arrete-1983-09-20-764817#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_bfe000c5cbbb : JumpDefect [(1, 5), (7, 7)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2024/arrete-2024-07-17-100407#legiarti:50100452: outer and inner list
theorem par_jump_ab0136b09fff : JumpDefect [(1, 3), (6, 8)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2017/arrete-2017-11-21-076517#legiarti:36076557: number in the line
theorem par_jump_923caac27476 : JumpDefect [(1, 1), (4, 6)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2014/arrete-2014-01-24-556864#legiarti:28556868: outer and inner list
theorem par_jump_1f8e41b351ee : JumpDefect [(1, 5), (8, 8)]
    [(4, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-de-la-construction-et-de-l-habitation#art:d331-72: number in the line
theorem par_jump_88b37d05b7bc : JumpDefect [(2, 7), (9, 9)]
    [(5, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- textes/decret/1946/decret-46-2511#art:9: number in the line
theorem par_jump_061aba38e597 : JumpDefect [(1, 2), (4, 11)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2025/arrete-2025-08-06-060992#legiarti:52060998: number in the line
theorem par_jump_5e84c13b0e85 : JumpDefect [(1, 7), (9, 14)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-de-la-mutualite#art:r211-2: not an item number
theorem par_jump_7b1b36b202a9 : JumpDefect [(1, 2), (15, 18), (20, 22), (24, 26)]
    [(1, 2, 15), (5, 18, 20), (8, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-de-la-securite-sociale#art:a931-11-10: number in the line, not an item number
theorem par_jump_d7903f51b1bb : JumpDefect [(1, 5), (7, 14), (19, 21), (31, 31), (39, 39)]
    [(4, 5, 7), (12, 14, 19), (15, 21, 31), (16, 31, 39)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-de-la-securite-sociale#art:r931-2-1: not an item number
theorem par_jump_56c492d96424 : JumpDefect [(1, 2), (16, 16), (20, 22), (24, 26)]
    [(1, 2, 16), (2, 16, 20), (5, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:213-6-18: number in the line (+ 5 more, also read wrongly)
theorem par_jump_8a8f3fd4d023 : JumpDefect [(1, 1), (3, 6)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:228-4-17: number in the line (+ 1 more, also read wrongly)
theorem par_jump_7c819b16b9e2 : JumpDefect [(1, 3), (5, 9)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-des-assurances#art:r321-1: not an item number
theorem par_jump_f5b101e256e2 : JumpDefect [(1, 18), (20, 26)]
    [(17, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:0: outer and inner list
theorem par_jump_83fbf542c3b8 : JumpDefect [(1, 2), (12, 12)]
    [(1, 2, 12)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:0: outer and inner list
theorem par_jump_c7ccd6a58c16 : JumpDefect [(1, 4), (28, 29)]
    [(3, 4, 28)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:0: outer and inner list
theorem par_jump_42de62974ae1 : JumpDefect [(1, 2), (32, 32)]
    [(1, 2, 32)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:0: outer and inner list, not an item number
theorem par_jump_4970d0734478 : JumpDefect [(1, 2), (4, 4), (41, 42)]
    [(1, 2, 4), (2, 4, 41)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:0: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_fff4aac3340d : JumpDefect [(1, 2), (5, 5)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:0: outer and inner list
theorem par_jump_85fa8e091b81 : JumpDefect [(1, 2), (6, 7)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:1: outer and inner list
theorem par_jump_a0cfa4ae874e : JumpDefect [(1, 2), (11, 11)]
    [(1, 2, 11)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:1: outer and inner list, not an item number
theorem par_jump_e16e1177c4b9 : JumpDefect [(1, 2), (12, 13), (131, 133)]
    [(1, 2, 12), (3, 13, 131)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:1: outer and inner list
theorem par_jump_c451fca6ced6 : JumpDefect [(1, 2), (152, 152)]
    [(1, 2, 152)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:1: outer and inner list, not an item number
theorem par_jump_8b4d695aa341 : JumpDefect [(1, 2), (16, 16), (161, 161)]
    [(1, 2, 16), (2, 16, 161)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:1: outer and inner list
theorem par_jump_f5230926261f : JumpDefect [(1, 2), (162, 162)]
    [(1, 2, 162)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:1: outer and inner list
theorem par_jump_e0fd5e3fbdbb : JumpDefect [(1, 3), (163, 163)]
    [(2, 3, 163)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:1: outer and inner list, not an item number
theorem par_jump_5d7fbede6282 : JumpDefect [(1, 2), (17, 17), (171, 171)]
    [(1, 2, 17), (2, 17, 171)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:1: outer and inner list
theorem par_jump_54681f807b4c : JumpDefect [(1, 2), (172, 174)]
    [(1, 2, 172)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:1: outer and inner list, not an item number
theorem par_jump_d6cd1ea697a6 : JumpDefect [(1, 2), (18, 18), (181, 181)]
    [(1, 2, 18), (2, 18, 181)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:1: outer and inner list
theorem par_jump_30ee4491d272 : JumpDefect [(1, 2), (182, 182)]
    [(1, 2, 182)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:2: outer and inner list
theorem par_jump_5cbfa522097e : JumpDefect [(1, 3), (211, 211)]
    [(2, 3, 211)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:2: outer and inner list
theorem par_jump_509b12f228cb : JumpDefect [(1, 3), (212, 213)]
    [(2, 3, 212)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:2: outer and inner list
theorem par_jump_c88ff9c67a34 : JumpDefect [(1, 3), (215, 215)]
    [(2, 3, 215)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:2: outer and inner list
theorem par_jump_5d6732739095 : JumpDefect [(1, 5), (217, 217)]
    [(4, 5, 217)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:2: outer and inner list
theorem par_jump_0a284449911b : JumpDefect [(1, 3), (221, 221)]
    [(2, 3, 221)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:2: outer and inner list
theorem par_jump_4e59da1f0af7 : JumpDefect [(1, 3), (224, 224)]
    [(2, 3, 224)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:2: outer and inner list
theorem par_jump_491fad8d68fc : JumpDefect [(1, 3), (225, 225)]
    [(2, 3, 225)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:2: outer and inner list
theorem par_jump_4211d1f6198f : JumpDefect [(1, 3), (231, 232)]
    [(2, 3, 231)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:3: outer and inner list
theorem par_jump_474d3bbc70a0 : JumpDefect [(1, 2), (313, 313)]
    [(1, 2, 313)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:3: outer and inner list
theorem par_jump_48d49b3fcc1b : JumpDefect [(1, 2), (314, 314)]
    [(1, 2, 314)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:3: outer and inner list
theorem par_jump_fe45372114e7 : JumpDefect [(1, 2), (322, 323)]
    [(1, 2, 322)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:3: outer and inner list
theorem par_jump_aac59ac8dabd : JumpDefect [(1, 2), (326, 326)]
    [(1, 2, 326)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:3: outer and inner list
theorem par_jump_9a088faa0546 : JumpDefect [(1, 2), (327, 328)]
    [(1, 2, 327)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:3: outer and inner list, not an item number
theorem par_jump_f0454326caa4 : JumpDefect [(1, 2), (33, 33), (331, 332)]
    [(1, 2, 33), (2, 33, 331)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:3: outer and inner list
theorem par_jump_341e7bb6d34f : JumpDefect [(1, 2), (333, 333)]
    [(1, 2, 333)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:4: outer and inner list, new heading
theorem par_jump_3c42ddecb8fe : JumpDefect [(1, 2), (41, 41), (411, 411)]
    [(1, 2, 41), (2, 41, 411)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:4: outer and inner list
theorem par_jump_9bd9e82dbcf7 : JumpDefect [(1, 3), (412, 412)]
    [(2, 3, 412)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:4: outer and inner list
theorem par_jump_d57b902d1a3b : JumpDefect [(1, 3), (413, 413)]
    [(2, 3, 413)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:4: outer and inner list
theorem par_jump_b350c49b6d64 : JumpDefect [(1, 3), (414, 414)]
    [(2, 3, 414)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:4: outer and inner list
theorem par_jump_7e85ec0a630c : JumpDefect [(1, 2), (415, 415)]
    [(1, 2, 415)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:4: outer and inner list
theorem par_jump_5d64bba69dbf : JumpDefect [(1, 2), (416, 416)]
    [(1, 2, 416)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:4: outer and inner list
theorem par_jump_581a677012a2 : JumpDefect [(1, 3), (417, 417)]
    [(2, 3, 417)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:4: outer and inner list
theorem par_jump_95282a4ac0de : JumpDefect [(1, 3), (418, 418)]
    [(2, 3, 418)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:4: outer and inner list
theorem par_jump_bfefaf98f06d : JumpDefect [(1, 2), (419, 419)]
    [(1, 2, 419)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:4: outer and inner list
theorem par_jump_ee8fe3c73751 : JumpDefect [(1, 2), (423, 423)]
    [(1, 2, 423)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:4: outer and inner list
theorem par_jump_b0e7c680f925 : JumpDefect [(1, 2), (424, 424)]
    [(1, 2, 424)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:4: outer and inner list
theorem par_jump_e42d759fe6d3 : JumpDefect [(1, 2), (425, 425)]
    [(1, 2, 425)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:5: outer and inner list
theorem par_jump_c1dd6685ed37 : JumpDefect [(1, 3), (512, 512)]
    [(2, 3, 512)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:5: outer and inner list
theorem par_jump_452a71f4623e : JumpDefect [(1, 7), (522, 522)]
    [(6, 7, 522)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:5: outer and inner list
theorem par_jump_6e0a31c48c17 : JumpDefect [(1, 3), (523, 523)]
    [(2, 3, 523)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:5: outer and inner list, not an item number
theorem par_jump_4295a39d60e9 : JumpDefect [(1, 2), (53, 53), (531, 531)]
    [(1, 2, 53), (2, 53, 531)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:5: outer and inner list, not an item number
theorem par_jump_3427f0743f77 : JumpDefect [(1, 2), (54, 54), (541, 541)]
    [(1, 2, 54), (2, 54, 541)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:5: outer and inner list
theorem par_jump_3acd069ed241 : JumpDefect [(1, 2), (552, 552)]
    [(1, 2, 552)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:5: outer and inner list
theorem par_jump_6307be5d76aa : JumpDefect [(1, 3), (553, 553)]
    [(2, 3, 553)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:5: outer and inner list, not an item number
theorem par_jump_e83fb6c9a61a : JumpDefect [(1, 2), (56, 56), (561, 561)]
    [(1, 2, 56), (2, 56, 561)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:5: outer and inner list
theorem par_jump_1d8f70f59ab8 : JumpDefect [(1, 3), (562, 562)]
    [(2, 3, 562)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:6: outer and inner list
theorem par_jump_5c9edebb1e89 : JumpDefect [(1, 2), (612, 612)]
    [(1, 2, 612)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:6: outer and inner list
theorem par_jump_aed1b27d6788 : JumpDefect [(1, 3), (622, 622)]
    [(2, 3, 622)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:6: outer and inner list
theorem par_jump_b6b928155038 : JumpDefect [(1, 3), (63, 63)]
    [(2, 3, 63)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:6: outer and inner list, not an item number
theorem par_jump_8e822e63c1c5 : JumpDefect [(1, 3), (64, 64), (641, 642)]
    [(2, 3, 64), (3, 64, 641)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:7: outer and inner list
theorem par_jump_56b10f4a88a1 : JumpDefect [(1, 2), (722, 722)]
    [(1, 2, 722)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:7: outer and inner list, not an item number
theorem par_jump_7859202425a0 : JumpDefect [(1, 2), (73, 73), (731, 731)]
    [(1, 2, 73), (2, 73, 731)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:7: outer and inner list
theorem par_jump_2509a9a8da1f : JumpDefect [(1, 2), (732, 732)]
    [(1, 2, 732)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:7: outer and inner list
theorem par_jump_b488e1437aa3 : JumpDefect [(1, 4), (74, 74)]
    [(3, 4, 74)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:7: outer and inner list
theorem par_jump_cd46dffb8ded : JumpDefect [(1, 2), (75, 75)]
    [(1, 2, 75)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:7: outer and inner list
theorem par_jump_d261ce3e7cb5 : JumpDefect [(1, 3), (76, 76)]
    [(2, 3, 76)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:7: outer and inner list, not an item number
theorem par_jump_9209e7a12b7b : JumpDefect [(1, 3), (77, 77), (771, 772)]
    [(2, 3, 77), (3, 77, 771)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:7: outer and inner list, not an item number
theorem par_jump_b749fd8bfc5c : JumpDefect [(1, 3), (78, 78), (781, 781)]
    [(2, 3, 78), (3, 78, 781)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-collectivites-territoriales#rubrique:7: outer and inner list
theorem par_jump_5c5044df2e4d : JumpDefect [(1, 3), (782, 782)]
    [(2, 3, 782)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-impots-cgi#art:38: number in the line
theorem par_jump_267e6957582c : JumpDefect [(1, 4), (7, 7), (10, 11)]
    [(3, 4, 7), (4, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-impots-cgi#duodecies:39: number in the line
theorem par_jump_3d9d2d7328ad : JumpDefect [(1, 6), (8, 12)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-impots-cgi#art:158: number in the line (+ 4 more, also read wrongly)
theorem par_jump_6bd0f9f35db4 : JumpDefect [(1, 2), (4, 7)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-monetaire-et-financier#art:d321-1: number in the line (+ 3 more, also read wrongly)
theorem par_jump_2db5b2422aed : JumpDefect [(1, 5), (7, 9)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- textes/accord-fonction-publique/2999/accord-fonction-publique-2999-01-01-180010#legiarti:50180028: number in the
--   line
theorem par_jump_60ce7d402e4e : JumpDefect [(1, 4), (7, 16)]
    [(3, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2002/arrete-2002-11-22-633809#appendice:c: number in the line (+ 1 more, also read wrongly)
theorem par_jump_354007da07b6 : JumpDefect [(1, 1), (3, 13)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1971/arrete-1971-06-30-758064#art:2: number in the line
theorem par_jump_fc32ae064f1e : JumpDefect [(1, 2), (5, 6)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1977/arrete-1977-06-23-731971#art:1: number in the line
theorem par_jump_45d7891cbf08 : JumpDefect [(2, 2), (4, 4)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1981/arrete-1981-07-31-378902#appendice:4: outer and inner list (+ 3 more, also read wrongly)
theorem par_jump_3e8454915ed0 : JumpDefect [(1, 1), (5, 5)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:221ii-1-13: number in the line (+ 5 more, also read wrongly)
theorem par_jump_9fbde5af7d1a : JumpDefect [(1, 1), (3, 4)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:213-1-1: number in the line
theorem par_jump_211202aff0e4 : JumpDefect [(1, 27), (29, 40)]
    [(26, 27, 29)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:213-1-10: number in the line (+ 1 more, also read wrongly)
theorem par_jump_b3efe10eca44 : JumpDefect [(1, 1), (3, 9)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:213-6-13: number in the line
theorem par_jump_9cd810fd060a : JumpDefect [(1, 4), (6, 6), (8, 9)]
    [(3, 4, 6), (4, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:214-1-2: outer and inner list
theorem par_jump_3250e8abec62 : JumpDefect [(1, 2), (11, 15)]
    [(1, 2, 11)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:221ii-1-2: number in the line
theorem par_jump_0635840045c5 : JumpDefect [(2, 2), (9, 9), (13, 13), (19, 19), (26, 27)]
    [(0, 2, 9), (1, 9, 13), (2, 13, 19), (3, 19, 26)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:221ii-1-7-2: number in the line
theorem par_jump_ef4fa7b9c972 : JumpDefect [(2, 3), (5, 5)]
    [(1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:221ii-2-3: number in the line
theorem par_jump_a9ddbda16322 : JumpDefect [(48, 48), (51, 52), (54, 58)]
    [(0, 48, 51), (2, 52, 54)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#suite:221ii-2-9: number in the line
theorem par_jump_cc1752014729 : JumpDefect [(3, 3), (7, 7)]
    [(0, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:221ii-2-19: number in the line
theorem par_jump_16461ce844fe : JumpDefect [(1, 17), (19, 21)]
    [(16, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:223aii-1-15: number in the line
theorem par_jump_2d873bb861cc : JumpDefect [(1, 1), (4, 4), (11, 11)]
    [(0, 1, 4), (1, 4, 11)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:223aii-1-45: number in the line
theorem par_jump_66f7f2ce250d : JumpDefect [(1, 4), (6, 6), (9, 9)]
    [(3, 4, 6), (4, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:223aii-2-2: number in the line
theorem par_jump_ef4b9a94c66a : JumpDefect [(1, 18), (20, 29)]
    [(17, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:223aii-2-12: number in the line
theorem par_jump_ab24325bb946 : JumpDefect [(1, 7), (9, 12)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:226-3-20: number in the line
theorem par_jump_9d055f62be2e : JumpDefect [(2, 2), (4, 11)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:226-5-4: number in the line
theorem par_jump_7b5a2d2ea38c : JumpDefect [(4, 4), (7, 8), (10, 11)]
    [(0, 4, 7), (2, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:228-1-2: number in the line
theorem par_jump_c7e250b483d9 : JumpDefect [(1, 5), (7, 22)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:228-4-3: number in the line
theorem par_jump_b90c275aab3a : JumpDefect [(1, 2), (4, 10), (12, 15)]
    [(1, 2, 4), (8, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:228-4-8: number in the line
theorem par_jump_8cc42621c6ee : JumpDefect [(1, 1), (3, 6), (8, 10)]
    [(0, 1, 3), (4, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:228-4-10: number in the line
theorem par_jump_9cdf2925dfb6 : JumpDefect [(2, 6), (8, 12)]
    [(4, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:228-4-11: number in the line
theorem par_jump_210e1239fb8c : JumpDefect [(1, 1), (3, 7)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:228-4-18: number in the line
theorem par_jump_d35a32046741 : JumpDefect [(2, 2), (7, 8), (10, 11)]
    [(0, 2, 7), (2, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:228-5-11: number in the line
theorem par_jump_7f808b8d247e : JumpDefect [(1, 4), (6, 11)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:228-5-14: number in the line
theorem par_jump_0e3f0685d959 : JumpDefect [(1, 1), (4, 4), (7, 7), (9, 9), (11, 11)]
    [(0, 1, 4), (1, 4, 7), (2, 7, 9), (3, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:228-5-15: number in the line
theorem par_jump_c6cd803b40fd : JumpDefect [(1, 1), (3, 7), (9, 9)]
    [(0, 1, 3), (5, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:228-5-19: number in the line
theorem par_jump_5b31d3b6bde4 : JumpDefect [(3, 4), (6, 6)]
    [(1, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:228-5-28: number in the line
theorem par_jump_b04bc1930649 : JumpDefect [(1, 1), (4, 6), (8, 13)]
    [(0, 1, 4), (3, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:228-5-31: number in the line (+ 1 more, also read wrongly)
theorem par_jump_fb952fcc7f95 : JumpDefect [(1, 4), (6, 9)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:228-5-35: number in the line
theorem par_jump_e90c561194de : JumpDefect [(1, 5), (9, 11)]
    [(4, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:230-3-22: number in the line
theorem par_jump_716b153f9116 : JumpDefect [(1, 5), (8, 9)]
    [(4, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:233-7-5: number in the line
theorem par_jump_232a3a352f25 : JumpDefect [(1, 5), (7, 13)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:241-1-4: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_0f2c9ab865fb : JumpDefect [(1, 2), (4, 10)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#art:241-1-4: outer and inner list
theorem par_jump_2f72eafbb616 : JumpDefect [(1, 6), (11, 12)]
    [(5, 6, 11)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#legiarti:47357026: number in the line
theorem par_jump_5245f529b9f9 : JumpDefect [(1, 78), (80, 85)]
    [(77, 78, 80)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#legiarti:47357030: number in the line
theorem par_jump_41d1246c9dbb : JumpDefect [(1, 13), (15, 18)]
    [(12, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1987/arrete-1987-11-23-086401#legiarti:47357184: number in the line
theorem par_jump_030c3092ef11 : JumpDefect [(8, 10), (14, 15), (17, 17), (19, 19), (22, 22), (24, 25), (28, 29), (34, 34), (36, 37), (40, 41), (43, 43), (45, 45), (48, 48), (51, 53), (56, 59)]
    [(2, 10, 14), (4, 15, 17), (5, 17, 19), (6, 19, 22), (7, 22, 24), (9, 25, 28), (11, 29, 34), (12, 34, 36), (14, 37, 40), (16, 41, 43), (17, 43, 45), (18, 45, 48), (19, 48, 51), (22, 53, 56)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/1990/arrete-1990-09-03-076933#art:6: outer and inner list
theorem par_jump_bcc37ed2dfd8 : JumpDefect [(1, 3), (6, 10)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- textes/decret/2010/decret-2010-1697#legiarti:41463933: outer and inner list
theorem par_jump_96ea0e1bdfcb : JumpDefect [(1, 4), (6, 10)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2026/arrete-2026-05-07-052138#legiarti:54052154: outer and inner list
theorem par_jump_61f49b86fd71 : JumpDefect [(1, 3), (7, 9)]
    [(2, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2002/arrete-2002-11-22-633809#appendice:c: number in the line
theorem par_jump_38fb3078e0d8 : JumpDefect [(2, 5), (12, 12)]
    [(3, 5, 12)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2005/arrete-2005-05-02-051723#art:12: number in the line
theorem par_jump_c7c6abb7e0ee : JumpDefect [(1, 2), (4, 5), (7, 10)]
    [(1, 2, 4), (3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2006/arrete-2006-05-22-053771#art:39: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_04de8bb3d50e : JumpDefect [(1, 2), (9, 13)]
    [(1, 2, 9)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2006/arrete-2006-07-18-054246#legiarti:24244840: number in the line
theorem par_jump_dda59170e1f9 : JumpDefect [(1, 3), (5, 6), (8, 8)]
    [(2, 3, 5), (4, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2006/arrete-2006-09-15-491551#art:18: number in the line (+ 1 more, also read wrongly)
theorem par_jump_04eefd836eaa : JumpDefect [(1, 2), (5, 9)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2018/arrete-2018-10-19-664916#legiarti:37664922: outer and inner list
theorem par_jump_ca3f13c4ccac : JumpDefect [(1, 6), (8, 8)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2018/arrete-2018-06-06-033795#legiarti:51788419: number in the line
theorem par_jump_4f31ad8161ae : JumpDefect [(1, 2), (5, 8)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2009/arrete-2009-05-29-797782#art:9: number in the line
theorem par_jump_c60a31f8fdee : JumpDefect [(1, 3), (5, 7), (9, 9)]
    [(2, 3, 5), (5, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2009/arrete-2009-09-16-047426#art:4: number in the line
theorem par_jump_9a77a0611396 : JumpDefect [(2, 4), (7, 8)]
    [(2, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2010/arrete-2010-02-16-852750#legiarti:21852753: number in the line
theorem par_jump_eda1f64990bd : JumpDefect [(2, 5), (7, 8)]
    [(3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2010/arrete-2010-03-15-978341#art:2: number in the line
theorem par_jump_ed22dbdfd76e : JumpDefect [(1, 4), (6, 16)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2010/arrete-2010-06-16-375231#art:4: number in the line
theorem par_jump_916e79305e58 : JumpDefect [(4, 4), (6, 7)]
    [(0, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2010/arrete-2010-08-31-785286#art:4: number in the line
theorem par_jump_a01f960124dd : JumpDefect [(3, 3), (6, 8)]
    [(0, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2010/arrete-2010-10-01-891482#art:4: number in the line
theorem par_jump_d2207b174b9b : JumpDefect [(2, 3), (6, 7)]
    [(1, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2023/arrete-2023-12-19-900521#legiarti:48900535: outer and inner list
theorem par_jump_de6c90ea2cfa : JumpDefect [(1, 7), (12, 20)]
    [(6, 7, 12)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2012/arrete-2012-02-23-440287#legiarti:25440309: outer and inner list
theorem par_jump_3deef848fd29 : JumpDefect [(1, 1), (51, 54)]
    [(0, 1, 51)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2012/arrete-2012-02-23-440287#legiarti:25440309: outer and inner list
theorem par_jump_d98eb6b4a756 : JumpDefect [(1, 1), (55, 58)]
    [(0, 1, 55)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2012/arrete-2012-03-14-541872#legiarti:25541880: not an item number
theorem par_jump_d427efcbee67 : JumpDefect [(64, 64), (69, 69)]
    [(0, 64, 69)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2012/arrete-2012-06-27-117809#legiarti:51668719: outer and inner list
theorem par_jump_8c5198aaee7a : JumpDefect [(1, 2), (6, 12)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2013/arrete-2013-05-27-515797#legiarti:46935294: number in the line
theorem par_jump_e2a3d44453d3 : JumpDefect [(1, 1), (5, 6), (8, 8), (12, 15), (18, 19), (22, 24)]
    [(0, 1, 5), (2, 6, 8), (3, 8, 12), (7, 15, 18), (9, 19, 22)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2024/arrete-2024-01-05-964107#legiarti:48964125: number in the line (+ 1 more, also read wrongly)
theorem par_jump_69d9dbfab61e : JumpDefect [(1, 1), (9, 9)]
    [(0, 1, 9)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2013/arrete-2013-11-28-309219#legiarti:28309235: number in the line, outer and inner list
theorem par_jump_c9ea9a1893a0 : JumpDefect [(1, 32), (34, 43), (46, 46)]
    [(31, 32, 34), (41, 43, 46)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2018/arrete-2018-10-19-664916#legiarti:37664922: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_cc7f4616b9eb : JumpDefect [(1, 3), (7, 7)]
    [(2, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2021/arrete-2021-06-24-740482#legiarti:43785566: outer and inner list
theorem par_jump_980d1c5d0829 : JumpDefect [(1, 2), (9, 9)]
    [(1, 2, 9)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2015/arrete-2015-04-21-516411#legiarti:30516415: not an item number
theorem par_jump_e18c14f05083 : JumpDefect [(48, 48), (84, 84)]
    [(0, 48, 84)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2020/arrete-2020-05-12-887134#legiarti:41887166: outer and inner list
theorem par_jump_09cc1eb2d494 : JumpDefect [(1, 3), (6, 7)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2016/arrete-2016-05-17-583222#legiarti:32583246: not an item number
theorem par_jump_aa1f36a52218 : JumpDefect [(1, 1), (971, 976), (987, 988)]
    [(0, 1, 971), (6, 976, 987)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2018/arrete-2018-01-25-560569#legiarti:36692082: number in the line
theorem par_jump_2533a4cee8bb : JumpDefect [(1, 18), (20, 31)]
    [(17, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2018/arrete-2018-06-06-033795#legiarti:51793859: number in the line (+ 1 more, also read wrongly)
theorem par_jump_a0987096e29d : JumpDefect [(1, 1), (6, 8)]
    [(0, 1, 6)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2018/arrete-2018-07-06-239875#legiarti:51600015: number in the line
theorem par_jump_b449d91843df : JumpDefect [(1, 5), (7, 11)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2018/arrete-2018-10-19-664916#legiarti:37664922: outer and inner list
theorem par_jump_12987e39f4c6 : JumpDefect [(1, 3), (9, 10)]
    [(2, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2019/arrete-2019-04-16-413429#legiarti:38413440: number in the line
theorem par_jump_fad30db158ab : JumpDefect [(8, 8), (19, 19)]
    [(0, 8, 19)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2021/arrete-2021-01-20-221688#legiarti:43221691: new heading
theorem par_jump_f89e5242355c : JumpDefect [(1, 14), (18, 39)]
    [(13, 14, 18)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2021/arrete-2021-03-29-337715#legiarti:48568965: number in the line
theorem par_jump_818531740b6a : JumpDefect [(1, 1), (7, 10)]
    [(0, 1, 7)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2021/arrete-2021-03-29-337715#legiarti:48568965: number in the line
theorem par_jump_11ca18252f0f : JumpDefect [(1, 2), (11, 13)]
    [(1, 2, 11)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2021/arrete-2021-03-29-337715#legiarti:48568968: outer and inner list
theorem par_jump_a63739b25f9a : JumpDefect [(1, 4), (17, 18)]
    [(3, 4, 17)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2021/arrete-2021-06-24-740482#legiarti:43785566: outer and inner list
theorem par_jump_dc5483d88f00 : JumpDefect [(1, 4), (8, 8)]
    [(3, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2021/arrete-2021-06-24-740482#legiarti:43785566: outer and inner list
theorem par_jump_1da29c67f0fe : JumpDefect [(1, 2), (10, 10)]
    [(1, 2, 10)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2021/arrete-2021-12-28-412462#legiarti:51418705: number in the line
theorem par_jump_e980f2daccb8 : JumpDefect [(1, 1), (3, 3), (5, 6)]
    [(0, 1, 3), (1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2022/arrete-2022-12-19-819156#legiarti:46819164: outer and inner list
theorem par_jump_346bdc447cfb : JumpDefect [(1, 3), (9, 9)]
    [(2, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2023/arrete-2023-10-19-394533#legiarti:48394553: number in the line
theorem par_jump_6c6e45e6b04e : JumpDefect [(1, 4), (14, 14)]
    [(3, 4, 14)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2023/arrete-2023-10-19-394812#legiarti:48394848: number in the line
theorem par_jump_7930d89bacf1 : JumpDefect [(1, 4), (21, 21)]
    [(3, 4, 21)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2024/arrete-2024-04-29-550997#legiarti:49551028: number in the line
theorem par_jump_5a9aa3b29472 : JumpDefect [(8, 8), (11, 11)]
    [(0, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2024/arrete-2024-11-19-653290#legiarti:50653312: number in the line
theorem par_jump_6a29d64825d2 : JumpDefect [(1, 5), (8, 33)]
    [(4, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2024/arrete-2024-12-19-799729#art:71: number in the line
theorem par_jump_e1c30679c5f1 : JumpDefect [(1, 5), (8, 10)]
    [(4, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2026/arrete-2026-03-09-803569#legiarti:53803617: number in the line
theorem par_jump_b06f56a2ca9f : JumpDefect [(1, 3), (5, 5), (7, 10), (12, 15)]
    [(2, 3, 5), (3, 5, 7), (7, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2026/arrete-2026-03-09-803569#legiarti:53803617: number in the line
theorem par_jump_7a5cf670d764 : JumpDefect [(1, 3), (5, 6), (8, 10), (12, 15)]
    [(2, 3, 5), (4, 6, 8), (7, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2026/arrete-2026-03-09-813271#legiarti:53813316: number in the line
theorem par_jump_1bfd2397e623 : JumpDefect [(1, 1), (3, 10), (12, 13)]
    [(0, 1, 3), (8, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- textes/arrete/2026/arrete-2026-05-07-052138#legiarti:54052161: number in the line
theorem par_jump_f7e0b8cd0dd5 : JumpDefect [(3, 12), (14, 16)]
    [(9, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- textes/decision/2024/decision-127#legiarti:50428259: number in the line
theorem par_jump_36d6dea11a06 : JumpDefect [(1, 33), (35, 50)]
    [(32, 33, 35)] := jumpDefect _ _ (by decide +kernel)
-- textes/decret/1948/decret-48-1108#art:2-20688412: not an item number
theorem par_jump_f0897feb9d85 : JumpDefect [(422, 422), (508, 508)]
    [(0, 422, 508)] := jumpDefect _ _ (by decide +kernel)
-- textes/decret/1958/decret-58-873#art:25: number in the line
theorem par_jump_a0cf3a8f9d6a : JumpDefect [(1, 3), (5, 11)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- textes/decret/1958/decret-58-873#art:32: number in the line
theorem par_jump_ad99c5c1ff9d : JumpDefect [(1, 6), (8, 9)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- textes/decret/1958/decret-58-873#art:79: number in the line
theorem par_jump_ca8f138b14a4 : JumpDefect [(1, 6), (8, 16)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- textes/decret/1958/decret-58-873#art:90: number in the line
theorem par_jump_40b07893eebc : JumpDefect [(1, 15), (17, 18)]
    [(14, 15, 17)] := jumpDefect _ _ (by decide +kernel)
-- textes/decret/1984/decret-84-810#art:1: number in the line
theorem par_jump_a74aa6441b01 : JumpDefect [(1, 6), (8, 52)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- textes/decret/1992/decret-92-894#art:9: outer and inner list
theorem par_jump_fd21c4b3b61c : JumpDefect [(1, 2), (14, 14)]
    [(1, 2, 14)] := jumpDefect _ _ (by decide +kernel)
-- textes/decret/2001/decret-2001-1188#art:6: number in the line
theorem par_jump_c6ab7db83b90 : JumpDefect [(2, 6), (10, 10)]
    [(4, 6, 10)] := jumpDefect _ _ (by decide +kernel)
-- textes/decret/2004/decret-2004-58#art:23: number in the line
theorem par_jump_fe1124b5ee0f : JumpDefect [(2, 2), (4, 4), (6, 6)]
    [(0, 2, 4), (1, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- textes/decret/2014/decret-2014-1717#legiarti:30045383: number in the line
theorem par_jump_4d4d7919871e : JumpDefect [(1, 16), (18, 36)]
    [(15, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- textes/decret/2021/decret-2021-1396#legiarti:46521821: number in the line
theorem par_jump_433205d6bcc8 : JumpDefect [(1, 10), (12, 17)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- textes/decret/2023/decret-2023-160#legiarti:47470123: outer and inner list
theorem par_jump_c1e6c77b9c1c : JumpDefect [(1, 2), (40, 49)]
    [(1, 2, 40)] := jumpDefect _ _ (by decide +kernel)
-- textes/decret/2023/decret-2023-160#legiarti:47470125: outer and inner list, number in the line
theorem par_jump_457db4b4e487 : JumpDefect [(1, 3), (124, 126), (128, 138)]
    [(2, 3, 124), (5, 126, 128)] := jumpDefect _ _ (by decide +kernel)
-- textes/decret/2024/decret-2024-58#legiarti:49065109: not an item number
theorem par_jump_d496d6cbb0be : JumpDefect [(1, 1), (4, 5), (9, 10)]
    [(0, 1, 4), (2, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- textes/loi/1998/loi-98-1266#art:39: number in the line
theorem par_jump_066842220acb : JumpDefect [(5, 6), (12, 13)]
    [(1, 6, 12)] := jumpDefect _ _ (by decide +kernel)
-- textes/loi/2009/loi-2009-1673#art:77: new heading
theorem par_jump_4d6b6ec896bb : JumpDefect [(1, 2), (5, 5), (8, 8)]
    [(1, 2, 5), (2, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- textes/loi/2022/loi-2022-1157#etat-a: not an item number
theorem par_jump_7051ab62df21 : JumpDefect [(24, 24), (31, 31)]
    [(0, 24, 31)] := jumpDefect _ _ (by decide +kernel)
-- codes/code-general-des-impots-annexe-iv-cgianiv#art:1~2: not an item number
theorem art_repeat_9f57db25fa20 : RepeatDefect [(1, 1), (1, 2), (6, 17), (30, 30), (32, 32), (35, 37), (39, 46), (49, 52), (60, 60), (71, 74), (124, 124), (126, 131), (137, 139), (145, 147), (149, 154), (165, 167), (169, 170), (190, 193), (199, 202), (204, 204), (212, 219)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)

/-! ## Controls: the same checkers refuse a planted fault -/
example : chkRepeat [(1, 1), (1, 2), (6, 17), (30, 30), (32, 32), (35, 37), (39, 46), (49, 52), (60, 60), (71, 74), (124, 124), (126, 131), (137, 139), (145, 147), (149, 154), (165, 167), (169, 170), (190, 193), (199, 202), (204, 204), (212, 219)] [(1, 1)] = false := by decide +kernel
example : chkRepeat [(1, 1), (1, 2), (6, 17), (30, 30), (32, 32), (35, 37), (39, 46), (49, 52), (60, 60), (71, 74), (124, 124), (126, 131), (137, 139), (145, 147), (149, 154), (165, 167), (169, 170), (190, 193), (199, 202), (204, 204), (212, 219)] [] = false := by decide +kernel
example : chkJump [(1, 2), (4, 9)] [(1, 2, 5)] = false := by decide +kernel
example : chkDate 2004 9 30 30 = false := by decide  -- the last day of that month exists

end National.DefFR
