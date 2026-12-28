-- proof-id: pf-930d342b7ba2
import SeqFaults
import DateFaults
/-!
# Czechia: numbered lists and dates that depart from the plain order

14 of the 947 theorems are the proof of a published error record. The other 933 were each compared with the held text
of the provision named above them. In 84 the numbers are printed as stated and the law itself explains the repeat or
the gap: a true statement about the printed numbering, not a fault. In 274 they are printed as stated and the held
text does not explain it: every one was read with its surrounding text, and none is claimed
here as an error. 575 are withdrawn: the list had been read wrongly from the text, so the statement
says nothing about the law. The withdrawn and the explained ones were first sorted by rule. Then each was read once,
in the provision named above it, from an extract of the held text at the places concerned, and the full text was
opened where the extract did not settle the matter: 102 of 9,081 over all ten countries changed class. Where a
comment only counts further provisions, those were sorted by rule. In 46 the list was corrected against the text; the
comment says how. Where one theorem stands for several provisions, the comment names one of the strongest class and
counts the others.

A list is written by its runs of consecutive numbers: `[(1, 3), (3, 7)]` is 1, 2, 3, 3, 4, 5, 6, 7. `RepeatDefect`
and `JumpDefect` (lib/SeqFaults.lean) give every place, counted from 0, where a number repeats or numbers are left
out; `NoSuchDate y m d n` (lib/DateFaults.lean) says that month `m` has `n` days. Encoded: the numbers as printed, in
document order; a list may start after its first number when that stands in the heading line. The line above each
names the provision (act#place), except where the text explains nothing. -/
namespace National.DefCZ
open SeqFaults DateFaults

/-! ## Carried by a published error record (14)

Each is the proof behind the error record named above it (`errors/`): two items of one list of the law bear the same
number, or a printed date does not exist. -/
-- error record a28fb903daca367d0056af1f5a7e: ul/1950/305#par:2
-- The same date or numbering is also at regulator/cnb/vestnik/2004/6#text and 25 more, which this record does not cover.
theorem par_repeat_654c974c9054 : RepeatDefect [(1, 2), (2, 2)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- error record 91fb1ec88fc58f4b1e346aab0e54: sb/2009/416#par:2n
-- The same date or numbering is also at sb/1969/2#par:4 and 7 more, which this record does not cover.
-- error record 0158becd31e303f884560c027308: sb/1969/2#par:4
theorem par_repeat_c55ed1907efc : RepeatDefect [(1, 4), (4, 4)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- error record 1f2e557ede7a3251b4961ad8fd45: ul/1947/186#par:5
-- The same date or numbering is also at sb/1992/13#par:5 and 11 more, which this record does not cover.
-- error record 0d8068a75c4c8e6c763376e2656b: sb/1992/13#par:5
-- error record 402c6b24f97f0bc14842f4acd9df: sb/1995/289#par:14
-- error record c30a09c9828ab50daa77953443c9: sb/2015/224#par:53
theorem par_repeat_229688a0c591 : RepeatDefect [(1, 3), (3, 3)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- error record 42ba3181ce4db4d153cb1fa23aa3: sb/2005/127#par:129
-- The same date or numbering is also at sb/1992/606#par:16, which this record does not cover.
theorem par_repeat_6f08b532e17f : RepeatDefect [(1, 5), (5, 5), (7, 8)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- error record 0a14a02c924e52580361a1732d03: sb/2006/340#par:10g
theorem par_repeat_b26b3f671a4e : RepeatDefect [(1, 2), (2, 2), (4, 6)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- error record a64331bcff42ab773012b32f2e75: sb/2011/427#par:23
theorem par_repeat_12534d05a61d : RepeatDefect [(1, 6), (6, 9)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- error record r:5d4f2424ba1813a2aa4b1e096d48010e: sb/1990/395#art:10~2
theorem date_1990_6_31 : NoSuchDate 1990 6 31 30 := noSuchDate (by decide)
-- error record 650790a35fa62e263828d698beac: sb/2007/298#art:i
-- The same date or numbering is also at sb/2001/320#par:42, which this record does not cover.
-- error record 249d4d4b2c585fec0201029c74fc: sb/2001/320#par:42
theorem date_2005_6_31 : NoSuchDate 2005 6 31 30 := noSuchDate (by decide)
-- error record a97d1be00c30d60ac4853acf5668: ul/1949/362#par:1
theorem date_1948_11_31 : NoSuchDate 1948 11 31 30 := noSuchDate (by decide)
-- sb/1972/n193#text
-- error record r:8c3a8f26c98bf8efc6e76b71c12d9675: sb/1972/n193#text
theorem date_1963_2_29 : NoSuchDate 1963 2 29 28 := noSuchDate (by decide)
-- sb/1988/n130#text
-- error record r:d6e2ed46edf18f42d873b4b0af6f5a35: sb/1988/n130#text
theorem date_1988_11_31 : NoSuchDate 1988 11 31 30 := noSuchDate (by decide)
-- sb/1996/62#par:376 (and 1 more)
-- error record 325e742a40c4d88d2dcc13764a47: sb/2002/146#par:5
theorem par_repeat_b4dac0f0bc26 : RepeatDefect [(1, 4), (4, 5)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- sb/1998/54#text (and 2 more)
-- error record 72bfde11ff94b1f468f5a38530a0: sb/2024/288#par:18
theorem par_repeat_0e6d451c09cd : RepeatDefect [(1, 11), (11, 15)]
    [(10, 11)] := repeatDefect _ _ (by decide +kernel)
-- sb/2011/260#par:10g (and 2 more)
-- error record c011425b015f751c8ff8bfb973b5: ul/1947/416#par:3
theorem par_repeat_b9ac7c01c56d : RepeatDefect [(1, 2), (2, 2), (4, 4)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)

/-! ## Printed twice, and not explained by the text (25)

The number stands twice in one list or in two articles in a row, and nothing in the held text explains it. All were
read in place. No error is
claimed, and the provisions are not named. -/
theorem par_repeat_e55a440b85b0 : RepeatDefect [(1, 2), (2, 5)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_d1d9856a2d34 : RepeatDefect [(1, 3), (3, 4)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_d3365dd661cf : RepeatDefect [(2, 2), (2, 2)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_fd459325c4bc : RepeatDefect [(2, 2), (2, 4)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_8c1ed83ba492 : RepeatDefect [(1, 5), (5, 5), (7, 7)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_f9f63735c252 : RepeatDefect [(1, 5), (5, 5)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_262e8db2315c : RepeatDefect [(1, 2), (2, 3)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_b36f375d01f8 : RepeatDefect [(1, 4), (6, 6), (6, 8)]
    [(4, 6)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_7c3ee88c15c7 : RepeatDefect [(1, 3), (3, 5)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_9ed4c8559a4f : RepeatDefect [(1, 187), (187, 187), (189, 198)]
    [(186, 187)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_2e057c323e70 : RepeatDefect [(1, 8), (8, 8)]
    [(7, 8)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_dde3b47378ee : RepeatDefect [(1, 2), (2, 4), (4, 5)]
    [(1, 2), (4, 4)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_879c1bab9996 : RepeatDefect [(1, 12), (14, 14), (16, 16), (16, 19), (27, 28)]
    [(13, 16)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_bfacabcb3ac5 : RepeatDefect [(1, 12), (12, 14)]
    [(11, 12)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_79dd4084a9f7 : RepeatDefect [(1, 5), (5, 5)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_bd125a3fb4af : RepeatDefect [(1, 2), (2, 3)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_ff55e343b3e0 : RepeatDefect [(1, 8), (8, 9)]
    [(7, 8)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_aa1c635ce7db : RepeatDefect [(1, 3), (3, 5)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_d02bcbc0918d : RepeatDefect [(1, 2), (2, 2), (4, 4), (6, 6)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_438633a3fea3 : RepeatDefect [(1, 4), (6, 6), (6, 11)]
    [(4, 6)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_963399ad0559 : RepeatDefect [(1, 5), (5, 6)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_79736a865290 : RepeatDefect [(87, 94), (94, 94)]
    [(7, 94)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_e0ca6cd26692 : RepeatDefect [(1, 19), (21, 34), (36, 38), (40, 51), (53, 116), (121, 144), (150, 165), (165, 165)]
    [(151, 165)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_dbd1c620cf46 : RepeatDefect [(41, 84), (86, 86), (86, 112)]
    [(44, 86)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_b79bece98bd2 : RepeatDefect [(1, 55), (55, 106)]
    [(54, 55)] := repeatDefect _ _ (by decide +kernel)

/-! ## Numbers left out, and not explained by the text (248)

The numbers are printed as stated and the held text does not say why some are missing. All were read in place. Mostly
the held text is the law as in force, or a translation, where a repealed item can vanish without a mark; the held
copy may also have lost a line. No error is claimed,
and the provisions are not named. -/
theorem par_jump_4fbb504dc79d : JumpDefect [(1, 1), (4, 4)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_8a8f3fd4d023 : JumpDefect [(1, 1), (3, 6)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_11a5c5ecd37f : JumpDefect [(1, 2), (4, 5)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_e231e0bcf29f : JumpDefect [(1, 3), (5, 5)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_9fbde5af7d1a : JumpDefect [(1, 1), (3, 4)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_7c819b16b9e2 : JumpDefect [(1, 3), (5, 9)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_210e1239fb8c : JumpDefect [(1, 1), (3, 7)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_791189e6fadc : JumpDefect [(301, 301), (314, 315), (318, 318)]
    [(0, 301, 314), (2, 315, 318)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_d40430729c70 : JumpDefect [(1, 1), (3, 3)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_594ce4a888d3 : JumpDefect [(1, 2), (4, 4)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_cbd578eb87ee : JumpDefect [(2, 2), (8, 8)]
    [(0, 2, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_3e8454915ed0 : JumpDefect [(1, 1), (5, 5)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_ad99c5c1ff9d : JumpDefect [(1, 6), (8, 9)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_5232f6b53466 : JumpDefect [(1, 22), (24, 91)]
    [(21, 22, 24)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_6cb51fda5cff : JumpDefect [(1, 1), (3, 16)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_ca8f138b14a4 : JumpDefect [(1, 6), (8, 16)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_3f4eafdcc92c : JumpDefect [(1, 3), (5, 6)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_938f4cab90fd : JumpDefect [(2, 4), (7, 7)]
    [(2, 4, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_fb952fcc7f95 : JumpDefect [(1, 4), (6, 9)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_db81ea31c607 : JumpDefect [(1, 2), (5, 9)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_43e98ca2e09b : JumpDefect [(1, 8), (29, 29)]
    [(7, 8, 29)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_ca3f13c4ccac : JumpDefect [(1, 6), (8, 8)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_b449d91843df : JumpDefect [(1, 5), (7, 11)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_5133c0bc7fcd : JumpDefect [(1, 4), (6, 7)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_04eefd836eaa : JumpDefect [(1, 2), (5, 9)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_fa87ec31fee9 : JumpDefect [(1, 4), (6, 6)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_3d4b27c8e887 : JumpDefect [(1, 1), (3, 3), (5, 5), (7, 7)]
    [(0, 1, 3), (1, 3, 5), (2, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_e550a2b876f4 : JumpDefect [(24, 49), (51, 64)]
    [(25, 49, 51)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_916e79305e58 : JumpDefect [(4, 4), (6, 7)]
    [(0, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_01afbb340ae8 : JumpDefect [(1, 1), (7, 7), (9, 9), (11, 14), (17, 18)]
    [(0, 1, 7), (1, 7, 9), (2, 9, 11), (6, 14, 17)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_1c026db22b0f : JumpDefect [(1, 20), (22, 22)]
    [(19, 20, 22)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_0bd9fc0b446a : JumpDefect [(1, 19), (24, 24)]
    [(18, 19, 24)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_6c5dd4593d55 : JumpDefect [(1, 9), (11, 21)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_b6abf577371a : JumpDefect [(1, 11), (13, 16)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_28f72ea92531 : JumpDefect [(1, 2), (6, 6)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_2d123a9fb62f : JumpDefect [(1, 20), (22, 24)]
    [(19, 20, 22)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_dcaf830ef0b5 : JumpDefect [(1, 2), (4, 6)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_a0cfa4ae874e : JumpDefect [(1, 2), (11, 11)]
    [(1, 2, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_7d43549ac4b1 : JumpDefect [(1, 13), (19, 19)]
    [(12, 13, 19)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_ebc9d871fc12 : JumpDefect [(1, 11), (13, 15)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_bfe000c5cbbb : JumpDefect [(1, 5), (7, 7)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_1f8e41b351ee : JumpDefect [(1, 5), (8, 8)]
    [(4, 5, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_db7b52315b88 : JumpDefect [(1, 7), (9, 13)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_021be689653f : JumpDefect [(1, 5), (11, 20)]
    [(4, 5, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_709d9f972ed6 : JumpDefect [(1, 3), (22, 33)]
    [(2, 3, 22)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_82b5dc25f31b : JumpDefect [(1, 3), (13, 13)]
    [(2, 3, 13)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_1ac07c54f6ed : JumpDefect [(18, 18), (20, 20)]
    [(0, 18, 20)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_b59b61f2f750 : JumpDefect [(63, 68), (71, 73)]
    [(5, 68, 71)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_7dd65d325af0 : JumpDefect [(1, 2), (90, 90)]
    [(1, 2, 90)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_15016a941c8b : JumpDefect [(67, 76), (81, 81)]
    [(9, 76, 81)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_11ca18252f0f : JumpDefect [(1, 2), (11, 13)]
    [(1, 2, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_68eb0e0e6206 : JumpDefect [(14, 14), (20, 20)]
    [(0, 14, 20)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_a0bffa7fe40d : JumpDefect [(1, 3), (5, 5)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_9925b50c2140 : JumpDefect [(1, 11), (13, 13)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_37c9d9b83e7a : JumpDefect [(1, 5), (9, 12)]
    [(4, 5, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_fff4aac3340d : JumpDefect [(1, 2), (5, 5)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_5cd6718361c8 : JumpDefect [(1, 7), (9, 9)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_b071fca4149a : JumpDefect [(1, 16), (18, 23)]
    [(15, 16, 18)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_dc5483d88f00 : JumpDefect [(1, 4), (8, 8)]
    [(3, 4, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_0971a22ebeab : JumpDefect [(1, 7), (9, 11), (17, 21), (23, 45), (48, 59), (61, 78), (80, 90), (92, 102)]
    [(6, 7, 9), (9, 11, 17), (14, 21, 23), (37, 45, 48), (49, 59, 61), (67, 78, 80), (78, 90, 92)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_7bbdfd700286 : JumpDefect [(1, 1), (5, 8)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_9b4c1d41028b : JumpDefect [(1, 9), (11, 12)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_f193e080568e : JumpDefect [(128, 168), (170, 170), (172, 179), (181, 185), (187, 189), (191, 210), (212, 245)]
    [(40, 168, 170), (41, 170, 172), (49, 179, 181), (54, 185, 187), (57, 189, 191), (77, 210, 212)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_d27c4c802622 : JumpDefect [(1, 29), (31, 44), (46, 47), (50, 50), (53, 53), (55, 57), (59, 61), (64, 66), (68, 72), (74, 76)]
    [(28, 29, 31), (42, 44, 46), (44, 47, 50), (45, 50, 53), (46, 53, 55), (49, 57, 59), (52, 61, 64), (55, 66, 68), (60, 72, 74)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_431586845c4a : JumpDefect [(1, 3), (5, 5), (7, 9), (11, 11), (13, 13), (17, 40), (47, 50), (53, 55), (58, 59), (61, 67), (69, 69)]
    [(2, 3, 5), (3, 5, 7), (6, 9, 11), (7, 11, 13), (8, 13, 17), (32, 40, 47), (36, 50, 53), (39, 55, 58), (41, 59, 61), (48, 67, 69)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_96ec61819475 : JumpDefect [(1, 14), (16, 28), (31, 72)]
    [(13, 14, 16), (26, 28, 31)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_9d58334da97c : JumpDefect [(1, 1), (3, 6), (9, 69), (76, 76), (78, 78)]
    [(0, 1, 3), (4, 6, 9), (65, 69, 76), (66, 76, 78)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_2faed720f396 : JumpDefect [(1, 10), (12, 14)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_32ea55eb041c : JumpDefect [(1, 15), (17, 20)]
    [(14, 15, 17)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_ce51a7ef1ef1 : JumpDefect [(1, 8), (10, 13)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_12f8aa2ccfde : JumpDefect [(2, 3), (5, 8), (13, 13), (17, 19), (21, 24), (27, 27), (29, 29), (35, 41), (43, 44), (46, 46), (54, 54), (56, 58), (63, 65), (67, 68), (70, 73), (75, 81), (84, 94), (98, 101), (103, 111), (113, 113), (116, 116), (118, 120), (123, 123), (125, 127), (130, 130), (133, 141), (145, 146), (149, 152), (154, 155)]
    [(1, 3, 5), (5, 8, 13), (6, 13, 17), (9, 19, 21), (13, 24, 27), (14, 27, 29), (15, 29, 35), (22, 41, 43), (24, 44, 46), (25, 46, 54), (26, 54, 56), (29, 58, 63), (32, 65, 67), (34, 68, 70), (38, 73, 75), (45, 81, 84), (56, 94, 98), (60, 101, 103), (69, 111, 113), (70, 113, 116), (71, 116, 118), (74, 120, 123), (75, 123, 125), (78, 127, 130), (79, 130, 133), (88, 141, 145), (90, 146, 149), (94, 152, 154)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_37b1ff018f75 : JumpDefect [(1, 1), (3, 4), (6, 6), (10, 28), (32, 36), (38, 55)]
    [(0, 1, 3), (2, 4, 6), (3, 6, 10), (22, 28, 32), (27, 36, 38)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_a351b02c1198 : JumpDefect [(31, 31), (50, 51)]
    [(0, 31, 50)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_bea95b6e2aad : JumpDefect [(1, 5), (7, 9), (11, 13), (15, 18)]
    [(4, 5, 7), (7, 9, 11), (10, 13, 15)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_4b5a0515c7af : JumpDefect [(1, 9), (11, 11)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_33482793c694 : JumpDefect [(36, 40), (43, 44), (46, 94)]
    [(4, 40, 43), (6, 44, 46)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_b3efe10eca44 : JumpDefect [(1, 1), (3, 9)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_b19147b26ab1 : JumpDefect [(1, 8), (10, 53)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_17d965720d73 : JumpDefect [(18, 24), (26, 34), (41, 44), (47, 48), (50, 50)]
    [(6, 24, 26), (15, 34, 41), (19, 44, 47), (21, 48, 50)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_ead5122c09e6 : JumpDefect [(1, 5), (7, 12)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_f2bd6e5ed054 : JumpDefect [(1, 21), (23, 23), (25, 55)]
    [(20, 21, 23), (21, 23, 25)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_5c8640b1af25 : JumpDefect [(1, 237), (244, 269)]
    [(236, 237, 244)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_06762490e9d9 : JumpDefect [(1, 30), (32, 51), (53, 53), (57, 90)]
    [(29, 30, 32), (49, 51, 53), (50, 53, 57)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_e1156ab05901 : JumpDefect [(1, 9), (11, 17)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_9ec1b194367e : JumpDefect [(1, 1), (3, 9), (14, 14), (16, 26), (28, 37)]
    [(0, 1, 3), (7, 9, 14), (8, 14, 16), (19, 26, 28)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_05bcd1b4a642 : JumpDefect [(1, 8), (10, 84), (87, 94)]
    [(7, 8, 10), (82, 84, 87)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_28945f5d3111 : JumpDefect [(31, 35), (37, 38), (40, 40), (42, 43), (45, 46), (48, 48), (54, 55), (57, 58), (60, 60), (65, 66), (68, 68)]
    [(4, 35, 37), (6, 38, 40), (7, 40, 42), (9, 43, 45), (11, 46, 48), (12, 48, 54), (14, 55, 57), (16, 58, 60), (17, 60, 65), (19, 66, 68)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_e774bf041c5a : JumpDefect [(1, 5), (10, 26), (29, 40), (42, 42), (53, 56), (66, 66), (80, 80), (88, 88)]
    [(4, 5, 10), (21, 26, 29), (33, 40, 42), (34, 42, 53), (38, 56, 66), (39, 66, 80), (40, 80, 88)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_ecb819ac4f3b : JumpDefect [(1, 4), (9, 9), (11, 11), (13, 14), (19, 19), (21, 21), (24, 28)]
    [(3, 4, 9), (4, 9, 11), (5, 11, 13), (7, 14, 19), (8, 19, 21), (9, 21, 24)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_5434138cc9ed : JumpDefect [(3, 20), (24, 29), (39, 43), (52, 52), (54, 54), (59, 59), (62, 62), (96, 98)]
    [(17, 20, 24), (23, 29, 39), (28, 43, 52), (29, 52, 54), (30, 54, 59), (31, 59, 62), (32, 62, 96)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_03ab2e399166 : JumpDefect [(3, 10), (12, 16)]
    [(7, 10, 12)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_27bffc3b134e : JumpDefect [(1, 5), (7, 19), (22, 25), (27, 27), (29, 33), (35, 41), (43, 43), (45, 49), (51, 52)]
    [(4, 5, 7), (17, 19, 22), (21, 25, 27), (22, 27, 29), (27, 33, 35), (34, 41, 43), (35, 43, 45), (40, 49, 51)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_2321ae0c2099 : JumpDefect [(126, 162), (164, 165)]
    [(36, 162, 164)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_fa4000d3142c : JumpDefect [(30, 34), (36, 49), (51, 54), (56, 72)]
    [(4, 34, 36), (18, 49, 51), (22, 54, 56)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_14cba0ffa281 : JumpDefect [(27, 31), (33, 37)]
    [(4, 31, 33)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_77b4ad23fc2e : JumpDefect [(1, 34), (36, 43), (45, 49)]
    [(33, 34, 36), (41, 43, 45)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_93a5dc0426aa : JumpDefect [(3, 3), (6, 6), (8, 8), (10, 11), (13, 15), (19, 20), (22, 22), (26, 69), (71, 76), (78, 81), (83, 85)]
    [(0, 3, 6), (1, 6, 8), (2, 8, 10), (4, 11, 13), (7, 15, 19), (9, 20, 22), (10, 22, 26), (54, 69, 71), (60, 76, 78), (64, 81, 83)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_fc32ae064f1e : JumpDefect [(1, 2), (5, 6)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_5423e0969380 : JumpDefect [(5, 11), (13, 15)]
    [(6, 11, 13)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_81b6d0bba022 : JumpDefect [(1, 8), (10, 10), (12, 14), (16, 16), (18, 30)]
    [(7, 8, 10), (8, 10, 12), (11, 14, 16), (12, 16, 18)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_348422237d99 : JumpDefect [(1, 2), (4, 24)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_24b71c6df607 : JumpDefect [(1, 5), (7, 8), (11, 21), (24, 33), (35, 35)]
    [(4, 5, 7), (6, 8, 11), (17, 21, 24), (27, 33, 35)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_eec53f8c3651 : JumpDefect [(1, 8), (10, 11), (16, 25)]
    [(7, 8, 10), (9, 11, 16)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_9758abf83e6d : JumpDefect [(1, 3), (5, 11), (14, 30), (33, 34), (36, 36), (39, 40), (42, 47), (50, 53), (57, 57)]
    [(2, 3, 5), (9, 11, 14), (26, 30, 33), (28, 34, 36), (29, 36, 39), (31, 40, 42), (37, 47, 50), (41, 53, 57)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_139020c319cb : JumpDefect [(1, 8), (10, 18), (20, 33), (35, 41), (43, 57), (59, 81), (84, 86)]
    [(7, 8, 10), (16, 18, 20), (30, 33, 35), (37, 41, 43), (52, 57, 59), (75, 81, 84)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_cbb18d3dfc4b : JumpDefect [(1, 5), (37, 39), (41, 148)]
    [(4, 5, 37), (7, 39, 41)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_fd29b1a43c29 : JumpDefect [(1, 67), (101, 102)]
    [(66, 67, 101)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_bed637eb3f19 : JumpDefect [(42, 47), (49, 52), (55, 56), (58, 95)]
    [(5, 47, 49), (9, 52, 55), (11, 56, 58)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_e54cc59561e2 : JumpDefect [(1, 9), (11, 27), (29, 42)]
    [(8, 9, 11), (25, 27, 29)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_14efb0458412 : JumpDefect [(3, 3), (5, 6), (8, 9)]
    [(0, 3, 5), (2, 6, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_4e6555ce135b : JumpDefect [(1, 21), (23, 29), (31, 31), (33, 33)]
    [(20, 21, 23), (27, 29, 31), (28, 31, 33)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_8aef95465454 : JumpDefect [(143, 212), (214, 224), (226, 230), (232, 241), (243, 311)]
    [(69, 212, 214), (80, 224, 226), (85, 230, 232), (95, 241, 243)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_be3699011b5a : JumpDefect [(35, 50), (56, 60), (63, 63), (67, 70), (82, 88)]
    [(15, 50, 56), (20, 60, 63), (21, 63, 67), (25, 70, 82)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_1ecfea05ad65 : JumpDefect [(1, 8), (10, 21)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_ba3b30c8b482 : JumpDefect [(31, 34), (36, 37), (39, 43)]
    [(3, 34, 36), (5, 37, 39)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_b82e036147b4 : JumpDefect [(45, 45), (47, 49), (52, 53), (58, 58), (60, 60), (64, 64), (74, 74), (79, 79), (83, 85)]
    [(0, 45, 47), (3, 49, 52), (5, 53, 58), (6, 58, 60), (7, 60, 64), (8, 64, 74), (9, 74, 79), (10, 79, 83)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_6ccb8a594603 : JumpDefect [(2, 2), (8, 8), (10, 16), (20, 24), (26, 39)]
    [(0, 2, 8), (1, 8, 10), (8, 16, 20), (13, 24, 26)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_869ffc8eaeb8 : JumpDefect [(13, 15), (17, 17), (19, 27)]
    [(2, 15, 17), (3, 17, 19)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_94efac04978f : JumpDefect [(3, 3), (8, 10), (12, 15), (17, 18), (20, 24), (26, 38), (41, 44)]
    [(0, 3, 8), (3, 10, 12), (7, 15, 17), (9, 18, 20), (14, 24, 26), (27, 38, 41)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_66f46818b702 : JumpDefect [(5, 5), (7, 9)]
    [(0, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_bfcc55c47c78 : JumpDefect [(1, 6), (8, 18)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_69225e1755d3 : JumpDefect [(69, 100), (102, 147)]
    [(31, 100, 102)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_aa26e5c04228 : JumpDefect [(149, 149), (151, 154), (156, 156), (158, 177)]
    [(0, 149, 151), (4, 154, 156), (5, 156, 158)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_dc06a5275097 : JumpDefect [(178, 192), (195, 195)]
    [(14, 192, 195)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_cd890f8ebfa9 : JumpDefect [(120, 123), (125, 126), (128, 131), (133, 193), (195, 222), (224, 225), (227, 254), (256, 257), (259, 280), (283, 284), (286, 294)]
    [(3, 123, 125), (5, 126, 128), (9, 131, 133), (70, 193, 195), (98, 222, 224), (100, 225, 227), (128, 254, 256), (130, 257, 259), (152, 280, 283), (154, 284, 286)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_d9d638346ce2 : JumpDefect [(388, 416), (418, 422), (424, 437), (439, 465), (467, 507), (509, 539)]
    [(28, 416, 418), (33, 422, 424), (47, 437, 439), (74, 465, 467), (115, 507, 509)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_a240a13cbe42 : JumpDefect [(106, 136), (140, 145)]
    [(30, 136, 140)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_f88d6e3ac36b : JumpDefect [(17, 31), (33, 53)]
    [(14, 31, 33)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_69a4a5b26e23 : JumpDefect [(1, 3), (5, 5), (7, 7)]
    [(2, 3, 5), (3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_74d87665768c : JumpDefect [(10, 25), (27, 35), (37, 37), (40, 57)]
    [(15, 25, 27), (24, 35, 37), (25, 37, 40)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_e65090e584b9 : JumpDefect [(58, 60), (64, 65), (70, 71), (74, 74), (76, 92)]
    [(2, 60, 64), (4, 65, 70), (6, 71, 74), (7, 74, 76)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_b2c3109d4eff : JumpDefect [(93, 96), (98, 98), (100, 102), (104, 105)]
    [(3, 96, 98), (4, 98, 100), (7, 102, 104)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_d307c86cd9d0 : JumpDefect [(4, 5), (7, 8), (13, 13)]
    [(1, 5, 7), (3, 8, 13)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_3a88d48ec7e5 : JumpDefect [(1, 4), (7, 10)]
    [(3, 4, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_92768b000b38 : JumpDefect [(1, 4), (6, 9), (11, 11)]
    [(3, 4, 6), (7, 9, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_a77496c2249d : JumpDefect [(1, 4), (6, 8)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_31f35663ca9d : JumpDefect [(14, 60), (62, 78)]
    [(46, 60, 62)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_68548ef13939 : JumpDefect [(1, 51), (53, 77)]
    [(50, 51, 53)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_02b83b69b6c6 : JumpDefect [(1, 170), (172, 219), (221, 235), (237, 257), (259, 267), (269, 351)]
    [(169, 170, 172), (217, 219, 221), (232, 235, 237), (253, 257, 259), (262, 267, 269)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_056303d93836 : JumpDefect [(1, 23), (25, 39)]
    [(22, 23, 25)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_e0c1c1cfdb29 : JumpDefect [(1, 13), (15, 24), (26, 58), (60, 65), (67, 73)]
    [(12, 13, 15), (22, 24, 26), (55, 58, 60), (61, 65, 67)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_aec3add571cc : JumpDefect [(14, 20), (22, 23)]
    [(6, 20, 22)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_d8908b39938b : JumpDefect [(1, 10), (12, 13)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_adca7261e254 : JumpDefect [(1, 1), (4, 24), (26, 42)]
    [(0, 1, 4), (21, 24, 26)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_0fdf1656340c : JumpDefect [(2, 8), (10, 12)]
    [(6, 8, 10)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_459a581c4050 : JumpDefect [(1, 1), (3, 6), (8, 17), (19, 20)]
    [(0, 1, 3), (4, 6, 8), (14, 17, 19)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_28203730eb06 : JumpDefect [(1, 5), (7, 21)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_5e84c13b0e85 : JumpDefect [(1, 7), (9, 14)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_8fd43a9a4510 : JumpDefect [(1, 33), (35, 50), (52, 55), (57, 59), (61, 69)]
    [(32, 33, 35), (48, 50, 52), (52, 55, 57), (55, 59, 61)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_74ff42ad1f15 : JumpDefect [(1, 7), (9, 17)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_fdeb50366bbb : JumpDefect [(1, 3), (5, 8), (10, 41)]
    [(2, 3, 5), (6, 8, 10)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_5b035ba66781 : JumpDefect [(1, 1), (3, 9), (11, 17)]
    [(0, 1, 3), (7, 9, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_42d33b89864e : JumpDefect [(1, 6), (8, 13)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_035e3b48b27a : JumpDefect [(2, 5), (7, 10)]
    [(3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_fd16d542cfa3 : JumpDefect [(1, 13), (15, 16)]
    [(12, 13, 15)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_9c8d3a151aa5 : JumpDefect [(1, 19), (21, 26)]
    [(18, 19, 21)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_598679b7362f : JumpDefect [(1, 15), (17, 63)]
    [(14, 15, 17)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_1039c2933a15 : JumpDefect [(1, 1), (3, 8)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_9e809757b8a9 : JumpDefect [(1, 5), (7, 15), (17, 45), (47, 52), (54, 58), (61, 74)]
    [(4, 5, 7), (13, 15, 17), (42, 45, 47), (48, 52, 54), (53, 58, 61)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_e4253efa7ffe : JumpDefect [(1, 5), (7, 16)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_4248dc03b040 : JumpDefect [(1, 2), (4, 29)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_70710357e60b : JumpDefect [(1, 10), (12, 19)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_9d055f62be2e : JumpDefect [(2, 2), (4, 11)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_64c5b50ff12f : JumpDefect [(1, 21), (23, 32)]
    [(20, 21, 23)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_2c41c6743f86 : JumpDefect [(1, 26), (28, 52), (54, 62), (64, 70)]
    [(25, 26, 28), (50, 52, 54), (59, 62, 64)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_3d7585eafc8f : JumpDefect [(1, 6), (8, 11)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_3ce785bf72f9 : JumpDefect [(1, 1), (3, 4), (6, 14)]
    [(0, 1, 3), (2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_d1f677df639b : JumpDefect [(1, 13), (15, 23)]
    [(12, 13, 15)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_6ab2695fe9af : JumpDefect [(1, 16), (18, 67)]
    [(15, 16, 18)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_8f9cd0839d10 : JumpDefect [(1, 1), (7, 8)]
    [(0, 1, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_959d3310efb5 : JumpDefect [(1, 6), (9, 13)]
    [(5, 6, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_00875f34357a : JumpDefect [(1, 7), (9, 33)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_91f05947ac9b : JumpDefect [(1, 37), (41, 72)]
    [(36, 37, 41)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_bb8ad6d3a723 : JumpDefect [(3, 4), (10, 11), (13, 20)]
    [(1, 4, 10), (3, 11, 13)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_90caf7a964d2 : JumpDefect [(1, 44), (46, 123)]
    [(43, 44, 46)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_e0b3644cd1fd : JumpDefect [(1, 108), (110, 174)]
    [(107, 108, 110)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_707e36ba3c47 : JumpDefect [(1, 1), (4, 5)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_2b356c531264 : JumpDefect [(196, 197), (199, 215)]
    [(1, 197, 199)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_dd21635a67fe : JumpDefect [(1, 37), (39, 40)]
    [(36, 37, 39)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_06479cd64d0b : JumpDefect [(1, 5), (7, 8)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_dcfb63ede76b : JumpDefect [(1, 38), (40, 52)]
    [(37, 38, 40)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_b0717aa69d7b : JumpDefect [(1, 24), (26, 26)]
    [(23, 24, 26)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_2a7969ba5a60 : JumpDefect [(1, 1), (8, 14)]
    [(0, 1, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_5340b6d8be19 : JumpDefect [(1, 2), (6, 18)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_c8185fd46dfd : JumpDefect [(1, 8), (10, 14), (16, 29), (31, 38), (57, 60)]
    [(7, 8, 10), (12, 14, 16), (26, 29, 31), (34, 38, 57)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_fe1124b5ee0f : JumpDefect [(2, 2), (4, 4), (6, 6)]
    [(0, 2, 4), (1, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_71c2e845876d : JumpDefect [(1, 5), (8, 11)]
    [(4, 5, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_f39db8198a4b : JumpDefect [(1, 54), (57, 76)]
    [(53, 54, 57)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_d42762dbcaa5 : JumpDefect [(1, 16), (18, 25)]
    [(15, 16, 18)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_cbc48825d722 : JumpDefect [(1, 12), (15, 16)]
    [(11, 12, 15)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_5ac6c79ab080 : JumpDefect [(1, 11), (13, 76), (78, 84)]
    [(10, 11, 13), (74, 76, 78)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_96ab7feea6f3 : JumpDefect [(1, 3), (7, 7), (12, 17), (20, 58)]
    [(2, 3, 7), (3, 7, 12), (9, 17, 20)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_3af285dfeab8 : JumpDefect [(1, 13), (15, 28)]
    [(12, 13, 15)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_28ffb72a2d56 : JumpDefect [(10, 11), (15, 28)]
    [(1, 11, 15)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_4f31ad8161ae : JumpDefect [(1, 2), (5, 8)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_0a3b4ed603df : JumpDefect [(1, 1), (53, 54)]
    [(0, 1, 53)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_7633950595e1 : JumpDefect [(1, 1), (3, 3), (6, 6), (9, 10)]
    [(0, 1, 3), (1, 3, 6), (2, 6, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_ca16aa050b4a : JumpDefect [(1, 19), (22, 25)]
    [(18, 19, 22)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_91debe5cde04 : JumpDefect [(8, 8), (11, 12)]
    [(0, 8, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_ca0f0cde0bda : JumpDefect [(19, 20), (27, 28)]
    [(1, 20, 27)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_923caac27476 : JumpDefect [(1, 1), (4, 6)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_bf42eb28f64b : JumpDefect [(180, 229), (231, 262), (264, 279)]
    [(49, 229, 231), (81, 262, 264)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_afee1de60c9b : JumpDefect [(13, 17), (20, 23)]
    [(4, 17, 20)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_6cb9e43d0078 : JumpDefect [(2, 2), (4, 5), (7, 20), (22, 25), (27, 56)]
    [(0, 2, 4), (2, 5, 7), (16, 20, 22), (20, 25, 27)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_efcc13274833 : JumpDefect [(1, 3), (6, 9), (11, 12)]
    [(2, 3, 6), (6, 9, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_971606a0b5a9 : JumpDefect [(1, 14), (18, 18)]
    [(13, 14, 18)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_8def79306e71 : JumpDefect [(1, 8), (10, 14)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_3ac50732dcc1 : JumpDefect [(4, 4), (7, 8)]
    [(0, 4, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_ce4b0171eab7 : JumpDefect [(1, 4), (6, 12)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_b19a65abc84c : JumpDefect [(1, 2), (4, 12), (14, 16), (21, 23), (25, 25), (27, 28), (31, 32), (35, 38), (41, 41)]
    [(1, 2, 4), (10, 12, 14), (13, 16, 21), (16, 23, 25), (17, 25, 27), (19, 28, 31), (21, 32, 35), (25, 38, 41)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_1013ffbaebd3 : JumpDefect [(2, 3), (6, 6), (8, 8)]
    [(1, 3, 6), (2, 6, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_9a89db36b6d2 : JumpDefect [(8, 10), (13, 13), (16, 17), (22, 23)]
    [(2, 10, 13), (3, 13, 16), (5, 17, 22)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_522c414703de : JumpDefect [(1, 1), (4, 5)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_c4619e537496 : JumpDefect [(1, 12), (14, 17)]
    [(11, 12, 14)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_a99483aac29f : JumpDefect [(1, 2), (7, 7), (26, 30), (32, 32), (34, 34), (36, 37)]
    [(1, 2, 7), (2, 7, 26), (7, 30, 32), (8, 32, 34), (9, 34, 36)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_924eeb700a7c : JumpDefect [(1, 2), (4, 7), (9, 9), (15, 15), (17, 19)]
    [(1, 2, 4), (5, 7, 9), (6, 9, 15), (7, 15, 17)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_12283938970f : JumpDefect [(1, 13), (16, 18)]
    [(12, 13, 16)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_c6cd803b40fd : JumpDefect [(1, 1), (3, 7), (9, 9)]
    [(0, 1, 3), (5, 7, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_65e3f08ceb7b : JumpDefect [(114, 115), (117, 139), (141, 144), (146, 156)]
    [(1, 115, 117), (24, 139, 141), (28, 144, 146)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_26753340ed69 : JumpDefect [(53, 77), (79, 82), (84, 86)]
    [(24, 77, 79), (28, 82, 84)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_59df9f8928db : JumpDefect [(1, 63), (65, 67)]
    [(62, 63, 65)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_625ef638f0d9 : JumpDefect [(1, 1), (3, 4)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_317e7203e868 : JumpDefect [(1, 19), (22, 24)]
    [(18, 19, 22)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_4b296fefef6e : JumpDefect [(1, 20), (23, 29), (33, 34)]
    [(19, 20, 23), (26, 29, 33)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_35fce4782d8e : JumpDefect [(1, 13), (15, 31), (33, 91), (95, 99)]
    [(12, 13, 15), (29, 31, 33), (88, 91, 95)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_952c4b12d1f4 : JumpDefect [(1, 61), (79, 79), (82, 85)]
    [(60, 61, 79), (61, 79, 82)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_5a79f3ae262b : JumpDefect [(1, 7), (10, 10), (18, 22), (27, 48), (52, 54)]
    [(6, 7, 10), (7, 10, 18), (12, 22, 27), (34, 48, 52)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_679cabf3f2c4 : JumpDefect [(78, 108), (110, 132), (134, 161)]
    [(30, 108, 110), (53, 132, 134)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_d000035cec3c : JumpDefect [(1, 3), (5, 11), (13, 13), (15, 19), (24, 58)]
    [(2, 3, 5), (9, 11, 13), (10, 13, 15), (15, 19, 24)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_6b54e2ad0c88 : JumpDefect [(3, 3), (8, 8)]
    [(0, 3, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_aa6566f052ea : JumpDefect [(1, 2), (7, 19), (27, 28)]
    [(1, 2, 7), (14, 19, 27)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_03957d3f024c : JumpDefect [(4, 4), (20, 20)]
    [(0, 4, 20)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_f553e2737a82 : JumpDefect [(2, 3), (5, 9)]
    [(1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_4838a0cbc00b : JumpDefect [(3, 3), (5, 5), (7, 11)]
    [(0, 3, 5), (1, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_75596d73e755 : JumpDefect [(1, 12), (14, 20)]
    [(11, 12, 14)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_40a4144d4d9c : JumpDefect [(1, 3), (5, 20)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_3b8c2238b38f : JumpDefect [(1, 1), (55, 55)]
    [(0, 1, 55)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_e96f7b2f231f : JumpDefect [(1, 2), (5, 8), (10, 10)]
    [(1, 2, 5), (5, 8, 10)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_92b475d48ec8 : JumpDefect [(99, 102), (104, 119)]
    [(3, 102, 104)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_ccafb077c3cf : JumpDefect [(1, 54), (56, 65)]
    [(53, 54, 56)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_8bdd304919b0 : JumpDefect [(1, 14), (16, 16)]
    [(13, 14, 16)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_6bd0f9f35db4 : JumpDefect [(1, 2), (4, 7)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_6a1eda00f669 : JumpDefect [(1, 1), (20, 20)]
    [(0, 1, 20)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_0c47b3b43919 : JumpDefect [(1, 1), (6, 7), (9, 12), (16, 29), (38, 39)]
    [(0, 1, 6), (2, 7, 9), (6, 12, 16), (20, 29, 38)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_782a0ebfba28 : JumpDefect [(1, 8), (10, 10)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_52c370ca62fd : JumpDefect [(1, 34), (38, 40)]
    [(33, 34, 38)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_748904ad4c5c : JumpDefect [(7, 7), (10, 10)]
    [(0, 7, 10)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_8cbc906d1f40 : JumpDefect [(1, 6), (8, 10)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)

/-! ## Printed as stated, and explained by the law (83)

True statements about the printed numbering, not faults. Repealed or reserved item: the text says so in place of the
item. Amending text: only the changed items are printed, or the new text is quoted beside the old. Suffix or variant:
5bis, 5a or 5/1 follows 5, or two alternatives share a number. Annex and second text: each has its own numbering.
Versions: the wordings for two regions, dates or languages follow each other. Budget headings: only the headings that
receive money are listed. -/
-- ul/1946/1617#text: versions (+ 3 read wrongly)
theorem par_repeat_3b23f278c704 : RepeatDefect [(3, 3), (3, 3)]
    [(0, 3)] := repeatDefect _ _ (by decide +kernel)
-- sb/1946/112#art:i: amending text
theorem par_repeat_1a409a12ec9e : RepeatDefect [(1, 3), (3, 7)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- sb/2004/90#par:15: versions
theorem par_repeat_27f0d7db0da6 : RepeatDefect [(1, 3), (3, 14)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- sb/2005/80#par:19: versions
theorem par_repeat_e0c5af647047 : RepeatDefect [(1, 4), (4, 4), (4, 7)]
    [(3, 4), (4, 4)] := repeatDefect _ _ (by decide +kernel)
-- sbms/2008/68#art:11b: amending text
theorem par_repeat_320be59c07d3 : RepeatDefect [(1, 6), (6, 18)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- sbms/2013/83#art:3: suffix or variant
theorem par_repeat_3ff8b9099752 : RepeatDefect [(1, 5), (5, 5), (5, 8)]
    [(4, 5), (5, 5)] := repeatDefect _ _ (by decide +kernel)
-- sb/2025/84#art:iii: versions (+ 5 read wrongly)
theorem par_jump_85edfe27704c : JumpDefect [(1, 1), (3, 5)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- sb/1929/3#par:17: amending text (+ 1 more, 1 read wrongly)
theorem par_jump_45d7891cbf08 : JumpDefect [(2, 2), (4, 4)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- sbms/2015/27#text: amending text (+ 1 read wrongly)
theorem par_jump_cc1752014729 : JumpDefect [(3, 3), (7, 7)]
    [(0, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- sb/1946/220#art:i: amending text; list corrected: cut where another list begins
theorem par_jump_0ffb20301766 : JumpDefect [(4, 4), (6, 6)]
    [(0, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/7#art:64: suffix or variant (+ 1 read wrongly)
theorem par_jump_7b294471e553 : JumpDefect [(1, 3), (5, 8)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- sb/1976/51#par:100: repealed or reserved item (+ 2 more, 4 read wrongly)
theorem par_jump_e111e03417b5 : JumpDefect [(1, 3), (6, 6)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- sb/1976/51#par:121: repealed or reserved item (+ 1 more, 3 read wrongly)
theorem par_jump_1da29c67f0fe : JumpDefect [(1, 2), (10, 10)]
    [(1, 2, 10)] := jumpDefect _ _ (by decide +kernel)
-- sb/1994/75#par:42: amending text (+ 2 more, 10 read wrongly)
theorem par_jump_bc24ba6ee66e : JumpDefect [(1, 2), (8, 8)]
    [(1, 2, 8)] := jumpDefect _ _ (by decide +kernel)
-- sb/1996/87#par:6: repealed or reserved item (+ 1 more)
theorem par_jump_6875e7cd932e : JumpDefect [(1, 3), (5, 12), (17, 20)]
    [(2, 3, 5), (10, 12, 17)] := jumpDefect _ _ (by decide +kernel)
-- sb/2006/585#art:vi: versions
theorem par_jump_620cef914917 : JumpDefect [(2, 4), (6, 6), (8, 9), (11, 13)]
    [(2, 4, 6), (3, 6, 8), (5, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- sb/2007/124#par:2: suffix or variant
theorem par_jump_09cc1eb2d494 : JumpDefect [(1, 3), (6, 7)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- sb/2008/479#art:i: versions
theorem par_jump_c6db408e78fe : JumpDefect [(1, 10), (12, 14), (16, 42)]
    [(9, 10, 12), (12, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- sb/2011/458#art:xxv: versions
theorem par_jump_2a9c10d07a6c : JumpDefect [(1, 1), (4, 4), (55, 55)]
    [(0, 1, 4), (1, 4, 55)] := jumpDefect _ _ (by decide +kernel)
-- sb/2011/458#art:xxix: versions
theorem par_jump_4f7fe796dfb6 : JumpDefect [(1, 1), (8, 9)]
    [(0, 1, 8)] := jumpDefect _ _ (by decide +kernel)
-- sb/2016/185#art:iv: versions
theorem par_jump_51313fd14175 : JumpDefect [(8, 8), (11, 13), (16, 17), (19, 19), (22, 23)]
    [(0, 8, 11), (3, 13, 16), (5, 17, 19), (6, 19, 22)] := jumpDefect _ _ (by decide +kernel)
-- sb/2017/259#art:i: versions
theorem par_jump_a862a9ce60a4 : JumpDefect [(1, 43), (45, 51)]
    [(42, 43, 45)] := jumpDefect _ _ (by decide +kernel)
-- sb/2020/362#art:i: versions
theorem par_jump_37fb4ccf5bd5 : JumpDefect [(1, 3), (5, 19)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- sb/2020/363#art:i: versions
theorem par_jump_361dfeb035da : JumpDefect [(1, 1), (3, 14)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- sb/2021/363#par:50u: versions
theorem par_jump_1d2d32fe6f91 : JumpDefect [(1, 7), (9, 9), (11, 20)]
    [(6, 7, 9), (7, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- sb/2026/92#art:i: versions (+ 1 read wrongly)
theorem par_jump_fa7d4348fcf9 : JumpDefect [(1, 1), (3, 3), (5, 5)]
    [(0, 1, 3), (1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- sb/2022/93#art:i: versions
theorem par_jump_5e58c30ba11f : JumpDefect [(1, 22), (24, 32)]
    [(21, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- sb/2023/321#art:i: versions
theorem par_jump_da9c9ab2aaa5 : JumpDefect [(1, 40), (42, 52)]
    [(39, 40, 42)] := jumpDefect _ _ (by decide +kernel)
-- sb/2023/349#par:38bc: versions
theorem par_jump_80e55d1d453b : JumpDefect [(1, 2), (4, 8), (11, 17), (19, 19)]
    [(1, 2, 4), (6, 8, 11), (13, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- sb/2023/349#par:130x: versions
theorem par_jump_c5b8670277db : JumpDefect [(50, 51), (53, 54), (56, 81)]
    [(1, 51, 53), (3, 54, 56)] := jumpDefect _ _ (by decide +kernel)
-- sb/2023/349#par:135zh: versions; list corrected: cut where another list begins
theorem par_jump_1f2a7d4bf387 : JumpDefect [(1, 11), (13, 17), (19, 28), (30, 33)]
    [(10, 11, 13), (15, 17, 19), (25, 28, 30)] := jumpDefect _ _ (by decide +kernel)
-- sb/2024/123#art:iv: versions
theorem par_jump_de6a7543fae4 : JumpDefect [(3, 3), (5, 21), (23, 27), (29, 31)]
    [(0, 3, 5), (17, 21, 23), (22, 27, 29)] := jumpDefect _ _ (by decide +kernel)
-- sb/2024/242#par:26: versions
theorem par_jump_0b12bd6f69a2 : JumpDefect [(37, 42), (44, 62), (64, 72)]
    [(5, 42, 44), (24, 62, 64)] := jumpDefect _ _ (by decide +kernel)
-- sb/2024/242#par:47b: versions
theorem par_jump_b56cdbc01012 : JumpDefect [(77, 87), (89, 89), (91, 104)]
    [(10, 87, 89), (11, 89, 91)] := jumpDefect _ _ (by decide +kernel)
-- sb/2024/395#art:v: versions
theorem par_jump_4b13f34df649 : JumpDefect [(1, 13), (17, 19)]
    [(12, 13, 17)] := jumpDefect _ _ (by decide +kernel)
-- sb/2024/480#par:27b: versions
theorem par_jump_1d19fe9ae781 : JumpDefect [(143, 147), (153, 197)]
    [(4, 147, 153)] := jumpDefect _ _ (by decide +kernel)
-- sb/2025/130#art:iv: versions; list corrected: cut where another list begins
theorem par_jump_a49bd28bee4c : JumpDefect [(1, 5), (9, 11), (19, 52)]
    [(4, 5, 9), (7, 11, 19)] := jumpDefect _ _ (by decide +kernel)
-- sb/2025/130#art:viii: versions
theorem par_jump_e1193eed6158 : JumpDefect [(1, 8), (10, 154)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- sb/2025/130#art:x: versions; list corrected: cut where another list begins
theorem par_jump_d3934ffd32e0 : JumpDefect [(20, 36), (39, 65)]
    [(16, 36, 39)] := jumpDefect _ _ (by decide +kernel)
-- sb/2025/152#art:xlvi: versions
theorem par_jump_66c1921a7e3b : JumpDefect [(1, 2), (7, 15)]
    [(1, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- sb/2025/220#art:xxxii: versions
theorem par_jump_4167de825d77 : JumpDefect [(1, 17), (19, 19), (21, 23), (26, 27), (30, 30)]
    [(16, 17, 19), (17, 19, 21), (20, 23, 26), (22, 27, 30)] := jumpDefect _ _ (by decide +kernel)
-- sb/2025/250#par:46a: versions
theorem par_jump_2f2e1d5887f1 : JumpDefect [(164, 168), (170, 196), (198, 206)]
    [(4, 168, 170), (31, 196, 198)] := jumpDefect _ _ (by decide +kernel)
-- sb/2025/270#art:xi: versions; list corrected: cut where another list begins
theorem par_jump_41f1b4fc387c : JumpDefect [(3, 4), (10, 10), (13, 13)]
    [(1, 4, 10), (2, 10, 13)] := jumpDefect _ _ (by decide +kernel)
-- sb/2025/289#par:14f: versions
theorem par_jump_7ff24cd3a788 : JumpDefect [(35, 61), (63, 222)]
    [(26, 61, 63)] := jumpDefect _ _ (by decide +kernel)
-- sb/2025/360#art:viii: versions
theorem par_jump_3d0315ded53b : JumpDefect [(1, 8), (12, 22)]
    [(7, 8, 12)] := jumpDefect _ _ (by decide +kernel)
-- sb/2025/398#art:i: versions
theorem par_jump_6bde7e7a9d8f : JumpDefect [(1, 23), (26, 54)]
    [(22, 23, 26)] := jumpDefect _ _ (by decide +kernel)
-- sb/2025/42#par:4b: versions
theorem par_jump_4aeba1c36c79 : JumpDefect [(27, 33), (35, 41)]
    [(6, 33, 35)] := jumpDefect _ _ (by decide +kernel)
-- sb/2025/87#par:47eb: versions
theorem par_jump_e9f9e54d00e2 : JumpDefect [(1, 16), (20, 21)]
    [(15, 16, 20)] := jumpDefect _ _ (by decide +kernel)
-- sb/2026/129#art:i: versions
theorem par_jump_242bfecf86f3 : JumpDefect [(1, 71), (73, 79)]
    [(70, 71, 73)] := jumpDefect _ _ (by decide +kernel)
-- sb/2026/130#par:413h: versions
theorem par_jump_803903336abd : JumpDefect [(102, 106), (109, 109), (111, 111), (116, 156)]
    [(4, 106, 109), (5, 109, 111), (6, 111, 116)] := jumpDefect _ _ (by decide +kernel)
-- sb/2026/130#par:556a: versions
theorem par_jump_46abc370fbaf : JumpDefect [(158, 159), (163, 164)]
    [(1, 159, 163)] := jumpDefect _ _ (by decide +kernel)
-- sb/2026/131#art:i: versions
theorem par_jump_de1141a1873b : JumpDefect [(1, 3), (5, 9), (11, 11), (13, 13)]
    [(2, 3, 5), (7, 9, 11), (8, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- sb/2026/147#art:ii: versions
theorem par_jump_26e0b77b0987 : JumpDefect [(1, 2), (4, 35), (38, 39)]
    [(1, 2, 4), (33, 35, 38)] := jumpDefect _ _ (by decide +kernel)
-- sb/2026/48#art:i: versions
theorem par_jump_0b14e3dab87f : JumpDefect [(1, 3), (5, 6), (8, 9)]
    [(2, 3, 5), (4, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- sb/2026/98#art:i: versions
theorem par_jump_800d0064e40f : JumpDefect [(1, 1), (4, 13)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
-- sbms/2013/69#art:4~6: amending text
theorem par_jump_a983f3b2a0b0 : JumpDefect [(7, 7), (13, 13), (15, 15)]
    [(0, 7, 13), (1, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- sbms/2013/69#art:4~7: amending text
theorem par_jump_e4338de29085 : JumpDefect [(7, 7), (14, 14)]
    [(0, 7, 14)] := jumpDefect _ _ (by decide +kernel)
-- sb/1919/215#par:18~2: suffix or variant
theorem art_repeat_ec6b3f4ab3d9 : RepeatDefect [(1, 18), (18, 18), (18, 18), (18, 18), (18, 20)]
    [(17, 18), (18, 18), (19, 18), (20, 18)] := repeatDefect _ _ (by decide +kernel)
-- sb/1920/151#art:14~2: suffix or variant
theorem art_repeat_9d216779a509 : RepeatDefect [(1, 14), (14, 23)]
    [(13, 14)] := repeatDefect _ _ (by decide +kernel)
-- sb/1920/329#par:18~2: suffix or variant
theorem art_repeat_34d35c2102a8 : RepeatDefect [(1, 18), (18, 61), (64, 84)]
    [(17, 18)] := repeatDefect _ _ (by decide +kernel)
-- sb/1921/108#par:18~2: suffix or variant
theorem art_repeat_495d84d1ec7a : RepeatDefect [(18, 18), (18, 18), (18, 18), (18, 18)]
    [(0, 18), (1, 18), (2, 18)] := repeatDefect _ _ (by decide +kernel)
-- sb/1933/22#art:4~2: suffix or variant
theorem art_repeat_f80f99e5ca27 : RepeatDefect [(1, 4), (4, 5), (5, 5), (5, 6), (6, 6), (6, 7), (7, 16), (16, 17), (17, 19)]
    [(3, 4), (5, 5), (6, 5), (8, 6), (9, 6), (11, 7), (21, 16), (23, 17)] := repeatDefect _ _ (by decide +kernel)
-- sb/1933/24#art:4~2: suffix or variant
theorem art_repeat_9f789006b0cf : RepeatDefect [(1, 4), (4, 5), (5, 5), (5, 8), (8, 9), (9, 9), (9, 12)]
    [(3, 4), (5, 5), (6, 5), (10, 8), (12, 9), (13, 9)] := repeatDefect _ _ (by decide +kernel)
-- sb/1955/56#par:16~2: suffix or variant
theorem art_repeat_bdd191d98149 : RepeatDefect [(1, 16), (16, 43)]
    [(15, 16)] := repeatDefect _ _ (by decide +kernel)
-- sb/1962/90#art:6~2: suffix or variant
theorem art_repeat_a274786f26b1 : RepeatDefect [(1, 6), (6, 19)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- sb/1975/64#art:6~2: suffix or variant
theorem art_repeat_8e65d070104c : RepeatDefect [(1, 6), (6, 30)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- sb/1976/133#art:16~2: suffix or variant
theorem art_repeat_0e159fe76ac3 : RepeatDefect [(4, 4), (16, 16), (16, 16), (22, 22), (27, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 30), (49, 49), (60, 60), (60, 61)]
    [(1, 16), (4, 27), (5, 27), (6, 27), (7, 27), (8, 27), (14, 60)] := repeatDefect _ _ (by decide +kernel)
-- sb/1992/481#par:16~2: suffix or variant
theorem art_repeat_be5e284a777e : RepeatDefect [(1, 16), (16, 32)]
    [(15, 16)] := repeatDefect _ _ (by decide +kernel)
-- sb/2000/212#par:6~2: amending text
theorem art_repeat_4965a91ebc54 : RepeatDefect [(1, 6), (6, 6)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- sb/2016/322#par:63~2: amending text
theorem art_repeat_4b6fee7a7f51 : RepeatDefect [(58, 58), (63, 63), (63, 63)]
    [(1, 63)] := repeatDefect _ _ (by decide +kernel)
-- sbms/2013/83#art:41~2: versions
theorem art_repeat_408c13441f59 : RepeatDefect [(1, 41), (41, 56)]
    [(40, 41)] := repeatDefect _ _ (by decide +kernel)
-- sbms/2017/67#art:1~2: suffix or variant
theorem art_repeat_07b0062ab39d : RepeatDefect [(1, 1), (1, 1)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- ul/1951/358#par:16~2: suffix or variant
theorem art_repeat_65d34672db7f : RepeatDefect [(1, 16), (16, 18)]
    [(15, 16)] := repeatDefect _ _ (by decide +kernel)
-- sb/2025/230#art:vi: versions (+ 4 read wrongly)
theorem par_jump_6f4f615b8abe : JumpDefect [(1, 3), (5, 10)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- sb/2022/424#art:i: versions
theorem par_jump_a0cf3a8f9d6a : JumpDefect [(1, 3), (5, 11)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- sb/2023/303#art:i: versions
theorem par_jump_895710aa8135 : JumpDefect [(1, 4), (6, 45)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- sb/2009/291#art:ix: versions
theorem par_jump_05a44f7e998b : JumpDefect [(1, 33), (39, 43)]
    [(32, 33, 39)] := jumpDefect _ _ (by decide +kernel)
-- sb/2022/459#art:i: versions
theorem par_jump_f645da65d03e : JumpDefect [(1, 26), (28, 41)]
    [(25, 26, 28)] := jumpDefect _ _ (by decide +kernel)
-- sb/2025/179#art:i: versions
theorem par_jump_24ad5a5d2afb : JumpDefect [(1, 14), (16, 20)]
    [(13, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- sb/2025/225#art:i: versions
theorem par_jump_58af297bcbfd : JumpDefect [(1, 94), (96, 129)]
    [(93, 94, 96)] := jumpDefect _ _ (by decide +kernel)
-- sb/2025/250#par:23d: versions
theorem par_jump_a2e3aa3c1f44 : JumpDefect [(67, 69), (74, 77)]
    [(2, 69, 74)] := jumpDefect _ _ (by decide +kernel)
-- sb/2025/310#art:i: versions
theorem par_jump_87a0b3a97000 : JumpDefect [(1, 5), (7, 10)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- sb/2026/13#art:i: versions
theorem par_jump_3e0d3400f9de : JumpDefect [(1, 120), (128, 305)]
    [(119, 120, 128)] := jumpDefect _ _ (by decide +kernel)

/-! ## Dates that do not exist, without a linked error record (2)

The date is printed as stated and is not in the calendar. No error is claimed here: the slip may be in the held copy,
or the text quotes the date to correct it. The provisions are not named. -/
theorem date_1966_2_29 : NoSuchDate 1966 2 29 28 := noSuchDate (by decide)
theorem date_2000_6_31 : NoSuchDate 2000 6 31 30 := noSuchDate (by decide)

/-! ## Withdrawn: the list was read wrongly (575)

The theorem is true of its own numbers, but the law does not print them as one list, so it says nothing about the
law. Two lists; outer and inner list: numbers of different lists were joined. New heading: another list begins there.
Two columns: a table or two languages side by side. Number in the line: the number said to be missing is printed
inside a line or in another form. Not an item number: part of a longer label, an amount, a reference. Items between:
items with those numbers stand between the two and were missed, or belong to another list. Another series; broken
line; printed range: the next number is not the next item. -/
-- regulator/cnb/vestnik/2007/27#text: number in the line (+ 24 more, also read wrongly)
theorem par_jump_1eab19c69b1d : JumpDefect [(1, 1), (7, 7)]
    [(0, 1, 7)] := jumpDefect _ _ (by decide +kernel)
-- regulator/cnb/vestnik/2002/3#text: number in the line (+ 22 more, also read wrongly)
theorem par_jump_f1af194dc4d8 : JumpDefect [(1, 1), (8, 8)]
    [(0, 1, 8)] := jumpDefect _ _ (by decide +kernel)
-- regulator/cnb/vestnik/2011/10#text: number in the line (+ 23 more, also read wrongly)
theorem par_jump_03f84991956e : JumpDefect [(1, 1), (6, 6)]
    [(0, 1, 6)] := jumpDefect _ _ (by decide +kernel)
-- regulator/cu/2008/cr-8-t#text: not an item number (+ 14 more, also read wrongly)
theorem par_jump_69d9dbfab61e : JumpDefect [(1, 1), (9, 9)]
    [(0, 1, 9)] := jumpDefect _ _ (by decide +kernel)
-- regulator/cu/2009/cr-11-t#text: not an item number
theorem par_jump_0bb4bc2df453 : JumpDefect [(1, 1), (24, 24)]
    [(0, 1, 24)] := jumpDefect _ _ (by decide +kernel)
-- regulator/cu/2009/cr-8-t#text: not an item number
theorem par_jump_ea29666fddf5 : JumpDefect [(1, 1), (21, 21)]
    [(0, 1, 21)] := jumpDefect _ _ (by decide +kernel)
-- sb/1976/6#par:67d: outer and inner list
theorem par_jump_845d8956bc28 : JumpDefect [(1, 6), (10, 20)]
    [(5, 6, 10)] := jumpDefect _ _ (by decide +kernel)
-- sb/1998/29#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_0860bddb723c : JumpDefect [(1, 2), (14, 16)]
    [(1, 2, 14)] := jumpDefect _ _ (by decide +kernel)
-- sb/1998/29#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_8ef098e66618 : JumpDefect [(1, 3), (18, 22)]
    [(2, 3, 18)] := jumpDefect _ _ (by decide +kernel)
-- sb/2000/55#text: outer and inner list (+ 2 more, also read wrongly)
theorem par_jump_2d1c18a39ad4 : JumpDefect [(1, 3), (11, 13)]
    [(2, 3, 11)] := jumpDefect _ _ (by decide +kernel)
-- sb/2004/77#par:17f: outer and inner list
theorem par_jump_a9a665c7339a : JumpDefect [(1, 4), (76, 77)]
    [(3, 4, 76)] := jumpDefect _ _ (by decide +kernel)
-- sb/2008/182#par:59a: outer and inner list
theorem par_jump_d1b0c6ce0cbe : JumpDefect [(1, 2), (173, 191)]
    [(1, 2, 173)] := jumpDefect _ _ (by decide +kernel)
-- sb/2008/230#par:12f: outer and inner list
theorem par_jump_6145bee7cc91 : JumpDefect [(1, 5), (67, 74)]
    [(4, 5, 67)] := jumpDefect _ _ (by decide +kernel)
-- sb/2011/211#par:30d: outer and inner list
theorem par_jump_f0329e475bb8 : JumpDefect [(1, 2), (80, 105)]
    [(1, 2, 80)] := jumpDefect _ _ (by decide +kernel)
-- sb/2011/458#art:i: outer and inner list
theorem par_jump_41dc0b839529 : JumpDefect [(1, 3), (156, 156)]
    [(2, 3, 156)] := jumpDefect _ _ (by decide +kernel)
-- sb/2012/502#par:79c: outer and inner list
theorem par_jump_72040c9fe1a3 : JumpDefect [(1, 3), (115, 165)]
    [(2, 3, 115)] := jumpDefect _ _ (by decide +kernel)
-- sb/2013/357#par:101: outer and inner list
theorem par_jump_e16ff899d64a : JumpDefect [(1, 2), (13, 14)]
    [(1, 2, 13)] := jumpDefect _ _ (by decide +kernel)
-- sb/2014/135#par:38l: outer and inner list
theorem par_jump_ae44c6020982 : JumpDefect [(1, 3), (252, 259)]
    [(2, 3, 252)] := jumpDefect _ _ (by decide +kernel)
-- sb/2014/135#par:28k: outer and inner list
theorem par_jump_deb6e97758b6 : JumpDefect [(1, 3), (191, 191)]
    [(2, 3, 191)] := jumpDefect _ _ (by decide +kernel)
-- sb/2014/187#par:44: outer and inner list
theorem par_jump_0e0257b967b8 : JumpDefect [(1, 2), (79, 86)]
    [(1, 2, 79)] := jumpDefect _ _ (by decide +kernel)
-- sb/2014/360#par:6l: outer and inner list
theorem par_jump_5947f8d479cc : JumpDefect [(1, 3), (9, 34)]
    [(2, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- sb/2016/299#par:45: outer and inner list
theorem par_jump_82d2aab06190 : JumpDefect [(1, 3), (191, 214)]
    [(2, 3, 191)] := jumpDefect _ _ (by decide +kernel)
-- sb/2017/145#par:21f: outer and inner list
theorem par_jump_8cc812857223 : JumpDefect [(1, 2), (8, 18)]
    [(1, 2, 8)] := jumpDefect _ _ (by decide +kernel)
-- sb/2017/204#par:81: outer and inner list
theorem par_jump_4cd68a542906 : JumpDefect [(1, 3), (259, 290)]
    [(2, 3, 259)] := jumpDefect _ _ (by decide +kernel)
-- sb/2019/278#par:3h: outer and inner list
theorem par_jump_da76e4d6a963 : JumpDefect [(1, 3), (13, 52)]
    [(2, 3, 13)] := jumpDefect _ _ (by decide +kernel)
-- sb/2021/426#par:43b: outer and inner list
theorem par_jump_950c6b8ab4dc : JumpDefect [(1, 2), (50, 53)]
    [(1, 2, 50)] := jumpDefect _ _ (by decide +kernel)
-- sb/2022/158#par:66c: outer and inner list
theorem par_jump_67c71cf43436 : JumpDefect [(1, 8), (95, 95)]
    [(7, 8, 95)] := jumpDefect _ _ (by decide +kernel)
-- sb/2023/130#par:49: outer and inner list
theorem par_jump_29e4bd3cfe62 : JumpDefect [(1, 3), (78, 87)]
    [(2, 3, 78)] := jumpDefect _ _ (by decide +kernel)
-- sb/2023/130#par:63d: outer and inner list
theorem par_jump_938bf2db16c0 : JumpDefect [(1, 3), (88, 116)]
    [(2, 3, 88)] := jumpDefect _ _ (by decide +kernel)
-- sb/2023/349#par:17p: outer and inner list
theorem par_jump_a83c405f6701 : JumpDefect [(1, 2), (48, 58)]
    [(1, 2, 48)] := jumpDefect _ _ (by decide +kernel)
-- sb/2024/280#par:19: outer and inner list
theorem par_jump_c67f26ea2b62 : JumpDefect [(1, 5), (25, 26)]
    [(4, 5, 25)] := jumpDefect _ _ (by decide +kernel)
-- sb/2025/52#par:95b: outer and inner list
theorem par_jump_88eb0018239d : JumpDefect [(1, 4), (297, 299)]
    [(3, 4, 297)] := jumpDefect _ _ (by decide +kernel)
-- sbms/2010/9#art:1~2: not an item number
theorem art_repeat_58c2e5f6e125 : RepeatDefect [(1, 1), (1, 1), (5, 5), (12, 12), (18, 18)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- regulator/cnb/vestnik/2007/19#text: two lists
theorem par_repeat_499e81da9ee1 : RepeatDefect [(5, 5), (5, 5)]
    [(0, 5)] := repeatDefect _ _ (by decide +kernel)
-- regulator/cnb/vestnik/2010/19#text: two lists
theorem par_repeat_aa5f15a46f54 : RepeatDefect [(4, 4), (4, 4), (4, 4)]
    [(0, 4), (1, 4)] := repeatDefect _ _ (by decide +kernel)
-- regulator/cnb/vestnik/2017/4#text: two lists
theorem par_repeat_a24d7b7fe233 : RepeatDefect [(1, 2), (2, 4), (6, 6), (8, 8)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- regulator/ctu/vestnik/2018/12#text: two lists
theorem par_repeat_cbac1c9ed2fc : RepeatDefect [(2, 2), (2, 2), (11, 11)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- regulator/ctu/vestnik/2019/6#text: not an item number
theorem par_repeat_4e0ccf549a43 : RepeatDefect [(3, 5), (5, 6)]
    [(2, 5)] := repeatDefect _ _ (by decide +kernel)
-- sb/1931/101#text: two lists, two columns
theorem par_repeat_1574792dbee3 : RepeatDefect [(1, 2), (2, 2), (2, 2), (2, 2)]
    [(1, 2), (2, 2), (3, 2)] := repeatDefect _ _ (by decide +kernel)
-- sb/1948/160#text: two lists
theorem par_repeat_1539bd3244a7 : RepeatDefect [(1, 1), (3, 3), (3, 3)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
-- sb/1973/142#art:15: outer and inner list
theorem par_repeat_b69af6fba0de : RepeatDefect [(1, 4), (4, 10)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- sb/1982/116#art:4: two lists
theorem par_repeat_a1208f0bc529 : RepeatDefect [(1, 2), (2, 7)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- sb/1991/n4#text: two lists (+ 1 more, also read wrongly)
theorem par_repeat_2c837dcdbf5c : RepeatDefect [(1, 7), (7, 7)]
    [(6, 7)] := repeatDefect _ _ (by decide +kernel)
-- sb/1991/n4#text: two lists
theorem par_repeat_05c16ac2ef3e : RepeatDefect [(1, 20), (20, 20)]
    [(19, 20)] := repeatDefect _ _ (by decide +kernel)
-- sb/1991/n4#text: two lists
theorem par_repeat_65cec2690a80 : RepeatDefect [(1, 23), (23, 23)]
    [(22, 23)] := repeatDefect _ _ (by decide +kernel)
-- sb/1991/n4#text: outer and inner list
theorem par_repeat_ed0b6c774790 : RepeatDefect [(1, 26), (26, 26)]
    [(25, 26)] := repeatDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 22 more, also read wrongly)
theorem par_repeat_b9d0a5bdd890 : RepeatDefect [(1, 6), (6, 6)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- sb/1997/159#text: two columns, two lists
theorem par_repeat_b542a7d8d040 : RepeatDefect [(1, 2), (2, 2), (2, 2)]
    [(1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- sb/1997/159#text: two lists (+ 3 more, also read wrongly)
theorem par_repeat_04f7a13d95dd : RepeatDefect [(1, 2), (2, 4)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- sb/1998/29#text: outer and inner list
theorem par_repeat_228473e9d801 : RepeatDefect [(1, 2), (2, 12)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- sb/1999/60#text: two lists
theorem par_repeat_8684dc813244 : RepeatDefect [(1, 2), (2, 2), (2, 3), (3, 4)]
    [(1, 2), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- sb/2001/31#par:1: two lists
theorem par_repeat_1b27c4fcca54 : RepeatDefect [(1, 3), (5, 7), (9, 9), (9, 14)]
    [(6, 9)] := repeatDefect _ _ (by decide +kernel)
-- sb/2001/o45#text: two lists
theorem par_repeat_1ef3bc568e0a : RepeatDefect [(1, 10), (10, 11)]
    [(9, 10)] := repeatDefect _ _ (by decide +kernel)
-- sb/2004/90#par:38l: two lists (+ 1 more, also read wrongly)
theorem par_repeat_bd5cb1c41728 : RepeatDefect [(1, 2), (2, 6)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- sb/2005/104#par:4: not an item number
theorem par_repeat_87160efa30a7 : RepeatDefect [(1, 9), (9, 9)]
    [(8, 9)] := repeatDefect _ _ (by decide +kernel)
-- sb/2008/156#par:15: new heading
theorem par_repeat_ab767ad66f3c : RepeatDefect [(1, 3), (5, 7), (9, 9), (9, 11)]
    [(6, 9)] := repeatDefect _ _ (by decide +kernel)
-- sb/2014/331#par:135ia: outer and inner list
theorem par_repeat_c0e6588a5714 : RepeatDefect [(1, 2), (2, 11)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- sbms/2002/9#text: two lists
theorem par_repeat_e16b2dc0a3dd : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 3)]
    [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2)] := repeatDefect _ _ (by decide +kernel)
-- sbms/2003/66#text: two lists
theorem par_repeat_4be675660581 : RepeatDefect [(2, 2), (2, 2), (2, 3)]
    [(0, 2), (1, 2)] := repeatDefect _ _ (by decide +kernel)
-- sbms/2011/4#pre: two columns, outer and inner list
theorem par_repeat_9ff17dc986f5 : RepeatDefect [(1, 2), (2, 2), (2, 2), (6, 6)]
    [(1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- regulator/cnb/vestnik/2002/18#text: number in the line (+ 2 more, also read wrongly)
theorem par_jump_002b8cb4749d : JumpDefect [(1, 2), (4, 8)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- regulator/cnb/vestnik/2008/16#text: number in the line
theorem par_jump_6e93fa83932d : JumpDefect [(1, 1), (7, 7), (11, 11), (16, 16), (19, 19), (24, 24), (28, 29), (33, 33)]
    [(0, 1, 7), (1, 7, 11), (2, 11, 16), (3, 16, 19), (4, 19, 24), (5, 24, 28), (7, 29, 33)] := jumpDefect _ _ (by decide +kernel)
-- regulator/cnb/vestnik/2008/6#text: number in the line
theorem par_jump_9c9073854f2c : JumpDefect [(1, 1), (4, 6), (8, 8)]
    [(0, 1, 4), (3, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- regulator/cnb/vestnik/2009/9#text: number in the line
theorem par_jump_dec4ae5b72ec : JumpDefect [(1, 4), (9, 9), (12, 12)]
    [(3, 4, 9), (4, 9, 12)] := jumpDefect _ _ (by decide +kernel)
-- regulator/cnb/vestnik/2010/11#text: number in the line, outer and inner list
theorem par_jump_c2ab1071a51d : JumpDefect [(1, 1), (5, 6), (9, 9), (14, 14)]
    [(0, 1, 5), (2, 6, 9), (3, 9, 14)] := jumpDefect _ _ (by decide +kernel)
-- regulator/cnb/vestnik/2010/18#text: number in the line
theorem par_jump_4153105efb66 : JumpDefect [(1, 1), (4, 4), (8, 8)]
    [(0, 1, 4), (1, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- regulator/cnb/vestnik/2010/19#text: number in the line
theorem par_jump_4cf936a89bd0 : JumpDefect [(1, 1), (4, 4), (7, 7), (15, 16)]
    [(0, 1, 4), (1, 4, 7), (2, 7, 15)] := jumpDefect _ _ (by decide +kernel)
-- regulator/cnb/vestnik/2010/20#text: outer and inner list
theorem par_jump_398610f9d8e7 : JumpDefect [(1, 1), (6, 15)]
    [(0, 1, 6)] := jumpDefect _ _ (by decide +kernel)
-- regulator/cnb/vestnik/2013/13#text: number in the line
theorem par_jump_75185e8b2605 : JumpDefect [(1, 1), (5, 6), (9, 9), (12, 12)]
    [(0, 1, 5), (2, 6, 9), (3, 9, 12)] := jumpDefect _ _ (by decide +kernel)
-- regulator/cnb/vestnik/2013/14#text: number in the line
theorem par_jump_fdb977361adf : JumpDefect [(1, 7), (9, 28)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- regulator/cnb/vestnik/2015/4#text: number in the line
theorem par_jump_5c198eb59c30 : JumpDefect [(1, 1), (3, 3), (7, 7), (10, 11)]
    [(0, 1, 3), (1, 3, 7), (2, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- regulator/cnb/vestnik/2016/8#text: number in the line
theorem par_jump_7ce9664417a2 : JumpDefect [(1, 3), (6, 6), (9, 11), (13, 13)]
    [(2, 3, 6), (3, 6, 9), (6, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- regulator/cnb/vestnik/2017/13#art:1: number in the line
theorem par_jump_339c7220ffac : JumpDefect [(1, 1), (3, 5), (7, 12), (16, 16)]
    [(0, 1, 3), (3, 5, 7), (9, 12, 16)] := jumpDefect _ _ (by decide +kernel)
-- regulator/cnb/vestnik/2017/8#text: number in the line (+ 6 more, also read wrongly)
theorem par_jump_c7155816d938 : JumpDefect [(1, 3), (8, 8)]
    [(2, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- regulator/cnb/vestnik/2018/11#text: outer and inner list
theorem par_jump_f5550bd77467 : JumpDefect [(1, 2), (8, 9)]
    [(1, 2, 8)] := jumpDefect _ _ (by decide +kernel)
-- regulator/cnb/vestnik/2020/16#text: number in the line
theorem par_jump_923c69e5379c : JumpDefect [(1, 1), (3, 4), (9, 11)]
    [(0, 1, 3), (2, 4, 9)] := jumpDefect _ _ (by decide +kernel)
-- regulator/cnb/vestnik/2020/16#text: number in the line
theorem par_jump_d5ab259cc489 : JumpDefect [(1, 4), (6, 6), (8, 8)]
    [(3, 4, 6), (4, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- regulator/cnb/vestnik/2023/16#text: number in the line
theorem par_jump_30f5332b168b : JumpDefect [(1, 1), (3, 8), (10, 13)]
    [(0, 1, 3), (6, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- regulator/cnb/vestnik/2025/2#text: number in the line
theorem par_jump_44b3d63f20aa : JumpDefect [(1, 1), (3, 3), (7, 8)]
    [(0, 1, 3), (1, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- regulator/ctu/2015/oop-pv-p-1-09.2015-6#text: number in the line (+ 1 more, also read wrongly)
theorem par_jump_493ede03002c : JumpDefect [(3, 3), (5, 5)]
    [(0, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- regulator/ctu/2015/oop-pv-p-11-07.2015-5#text: number in the line
theorem par_jump_caece2c99672 : JumpDefect [(2, 3), (9, 9)]
    [(1, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- regulator/ctu/vestnik/2016/20#text: outer and inner list (+ 2 more, also read wrongly)
theorem par_jump_773dcb4f4b2c : JumpDefect [(1, 3), (11, 11)]
    [(2, 3, 11)] := jumpDefect _ _ (by decide +kernel)
-- regulator/ctu/vestnik/2016/9#art:2: number in the line
theorem par_jump_0a169ab7c630 : JumpDefect [(3, 3), (6, 7)]
    [(0, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- regulator/ctu/vestnik/2017/15#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_36b0e8cdbded : JumpDefect [(1, 4), (7, 11)]
    [(3, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- regulator/ctu/vestnik/2017/6#text: outer and inner list
theorem par_jump_3e2089587cf7 : JumpDefect [(1, 3), (7, 10)]
    [(2, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- regulator/ctu/vestnik/2018/14#art:5: number in the line
theorem par_jump_3ba33cee6a65 : JumpDefect [(10, 10), (12, 17), (19, 22)]
    [(0, 10, 12), (6, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- regulator/ctu/vestnik/2018/7#text: number in the line
theorem par_jump_cb1f51af5a5f : JumpDefect [(1, 1), (3, 3), (6, 6)]
    [(0, 1, 3), (1, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- regulator/ctu/vestnik/2020/12#art:5: number in the line
theorem par_jump_02873b2abc72 : JumpDefect [(6, 6), (10, 13), (15, 18)]
    [(0, 6, 10), (4, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- regulator/ctu/vestnik/2020/12#art:6: number in the line
theorem par_jump_e576e6c6d100 : JumpDefect [(20, 24), (26, 26)]
    [(4, 24, 26)] := jumpDefect _ _ (by decide +kernel)
-- regulator/ctu/vestnik/2021/1#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_c8e14ddea573 : JumpDefect [(1, 3), (12, 12)]
    [(2, 3, 12)] := jumpDefect _ _ (by decide +kernel)
-- regulator/ctu/vestnik/2024/6#text: number in the line
theorem par_jump_52033d9053a8 : JumpDefect [(1, 3), (7, 7), (9, 11), (13, 13), (15, 16), (20, 20)]
    [(2, 3, 7), (3, 7, 9), (6, 11, 13), (7, 13, 15), (9, 16, 20)] := jumpDefect _ _ (by decide +kernel)
-- regulator/cu/2020/cr-1-t#text: new heading (+ 1 more, also read wrongly)
theorem par_jump_777f4e5b664e : JumpDefect [(1, 1), (25, 25)]
    [(0, 1, 25)] := jumpDefect _ _ (by decide +kernel)
-- regulator/eru/2005/cr-12#text: number in the line
theorem par_jump_e14cb77d534a : JumpDefect [(4, 4), (7, 7)]
    [(0, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- regulator/eru/2006/cr-6#text: number in the line (+ 1 more, also read wrongly)
theorem par_jump_0eb45ed665af : JumpDefect [(2, 2), (5, 5)]
    [(0, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- regulator/eru/2013/cr-2#text: number in the line
theorem par_jump_4f6706e0e7fe : JumpDefect [(1, 1), (5, 6), (10, 10), (16, 16), (19, 19)]
    [(0, 1, 5), (2, 6, 10), (3, 10, 16), (4, 16, 19)] := jumpDefect _ _ (by decide +kernel)
-- sb/1996/297#art:viii: number in the line (+ 1 more, also read wrongly)
theorem par_jump_4c0b1a2c3109 : JumpDefect [(1, 1), (3, 10)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- regulator/eru/2025/cv-6#pre: number in the line
theorem par_jump_4af0c3739a8d : JumpDefect [(1, 1), (3, 4), (7, 8), (10, 14), (17, 18)]
    [(0, 1, 3), (2, 4, 7), (4, 8, 10), (9, 14, 17)] := jumpDefect _ _ (by decide +kernel)
-- regulator/mf/vestnik/2006/2#text: number in the line
theorem par_jump_7bdde9a86b0d : JumpDefect [(1, 1), (3, 15)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- sb/1921/20#text: number in the line
theorem par_jump_ab2f5708ca05 : JumpDefect [(1, 8), (10, 43)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- sb/1933/105#text: number in the line
theorem par_jump_cef8d9913aa5 : JumpDefect [(1, 3), (47, 47)]
    [(2, 3, 47)] := jumpDefect _ _ (by decide +kernel)
-- sb/1949/292#text: number in the line
theorem par_jump_03738b3acce0 : JumpDefect [(2, 4), (6, 7), (11, 13)]
    [(2, 4, 6), (4, 7, 11)] := jumpDefect _ _ (by decide +kernel)
-- sb/1951/51#text: number in the line
theorem par_jump_624b2a5176cf : JumpDefect [(2, 2), (4, 4), (8, 8), (11, 12)]
    [(0, 2, 4), (1, 4, 8), (2, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- sb/1958/94#art:21~2: number in the line
theorem par_jump_f00634ae2f33 : JumpDefect [(1, 6), (8, 9), (12, 12), (14, 14)]
    [(5, 6, 8), (7, 9, 12), (8, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- sb/1962/90#art:13: number in the line
theorem par_jump_6669d7a08767 : JumpDefect [(1, 1), (3, 11)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- sb/1972/45#art:i: new heading
theorem par_jump_7f8c008ff702 : JumpDefect [(2, 2), (6, 6), (11, 11)]
    [(0, 2, 6), (1, 6, 11)] := jumpDefect _ _ (by decide +kernel)
-- sb/1972/n211#text: number in the line
theorem par_jump_d55948b3376c : JumpDefect [(1, 6), (8, 16), (18, 29)]
    [(5, 6, 8), (14, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- sb/1975/64#art:13: number in the line
theorem par_jump_57b7bee899bb : JumpDefect [(2, 6), (8, 8)]
    [(4, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- sb/1975/69#art:6: number in the line
theorem par_jump_6a52e09d312d : JumpDefect [(2, 2), (5, 6)]
    [(0, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- sb/1975/69#art:8: number in the line
theorem par_jump_b920a923ffd8 : JumpDefect [(2, 3), (7, 8)]
    [(1, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- sb/1975/69#art:11: number in the line
theorem par_jump_1b44c8274f1b : JumpDefect [(1, 1), (4, 7), (10, 10)]
    [(0, 1, 4), (4, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- sb/1975/81#art:7: number in the line (+ 1 more, also read wrongly)
theorem par_jump_442a34734bc3 : JumpDefect [(1, 2), (5, 7)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- sb/1976/n53#text: number in the line
theorem par_jump_02b223c67b4a : JumpDefect [(1, 22), (24, 38)]
    [(21, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- sb/1978/133#art:23: number in the line
theorem par_jump_234c5b2566d7 : JumpDefect [(1, 5), (9, 13)]
    [(4, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- sb/1978/n35#text: number in the line
theorem par_jump_6f9a86522143 : JumpDefect [(2, 3), (5, 15)]
    [(1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- sb/1981/n68#text: number in the line
theorem par_jump_138b8d0a6ae0 : JumpDefect [(1, 23), (25, 27)]
    [(22, 23, 25)] := jumpDefect _ _ (by decide +kernel)
-- sb/1991/519#par:36d: number in the line
theorem par_jump_33634a78792b : JumpDefect [(27, 56), (82, 88)]
    [(29, 56, 82)] := jumpDefect _ _ (by decide +kernel)
-- sb/1991/519#par:250s: number in the line
theorem par_jump_58d8b816e685 : JumpDefect [(118, 127), (129, 144)]
    [(9, 127, 129)] := jumpDefect _ _ (by decide +kernel)
-- sb/1991/519#par:338b: number in the line (+ 2 more, also read wrongly)
theorem par_jump_354007da07b6 : JumpDefect [(1, 1), (3, 13)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- sb/1991/72#art:i: number in the line
theorem par_jump_431c465441d9 : JumpDefect [(1, 19), (21, 35)]
    [(18, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- sb/1991/n25#text: number in the line
theorem par_jump_28bd4eeea0e4 : JumpDefect [(1, 2), (4, 74)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- sb/1991/n25#text: another series (+ 1 more, also read wrongly)
theorem par_jump_e85c02eda6cc : JumpDefect [(1, 7), (21, 21)]
    [(6, 7, 21)] := jumpDefect _ _ (by decide +kernel)
-- sb/1991/n4#text: outer and inner list
theorem par_jump_83fbf542c3b8 : JumpDefect [(1, 2), (12, 12)]
    [(1, 2, 12)] := jumpDefect _ _ (by decide +kernel)
-- sb/1991/n4#text: number in the line
theorem par_jump_2e2fce24bc72 : JumpDefect [(1, 9), (15, 15), (25, 25)]
    [(8, 9, 15), (9, 15, 25)] := jumpDefect _ _ (by decide +kernel)
-- sb/1991/n4#text: another series
theorem par_jump_74169e48c521 : JumpDefect [(1, 10), (27, 27)]
    [(9, 10, 27)] := jumpDefect _ _ (by decide +kernel)
-- sb/1991/n4#text: another series
theorem par_jump_e07aba5028d3 : JumpDefect [(1, 16), (32, 32)]
    [(15, 16, 32)] := jumpDefect _ _ (by decide +kernel)
-- sb/1991/n4#text: another series
theorem par_jump_8e782abca079 : JumpDefect [(1, 9), (33, 33)]
    [(8, 9, 33)] := jumpDefect _ _ (by decide +kernel)
-- sb/1991/n4#text: outer and inner list
theorem par_jump_f2a6f068a9df : JumpDefect [(1, 27), (37, 37)]
    [(26, 27, 37)] := jumpDefect _ _ (by decide +kernel)
-- sb/1991/n4#text: outer and inner list
theorem par_jump_1e7a1dce52c8 : JumpDefect [(1, 20), (38, 38)]
    [(19, 20, 38)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/154#art:ii: outer and inner list
theorem par_jump_85fa8e091b81 : JumpDefect [(1, 2), (6, 7)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/228#art:i: number in the line
theorem par_jump_a72c2cb749a1 : JumpDefect [(1, 20), (22, 49)]
    [(19, 20, 22)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/536#text: not an item number
theorem par_jump_5ee6de4b8056 : JumpDefect [(1, 7), (29, 29)]
    [(6, 7, 29)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/648#art:19: outer and inner list
theorem par_jump_eeaaf7ba3321 : JumpDefect [(1, 2), (7, 22)]
    [(1, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/648#art:19: outer and inner list
theorem par_jump_a3eedc7c4e7d : JumpDefect [(1, 2), (7, 10)]
    [(1, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/648#art:19: outer and inner list
theorem par_jump_0a936ea20e17 : JumpDefect [(1, 2), (12, 13)]
    [(1, 2, 12)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/648#art:19: outer and inner list
theorem par_jump_989842b80e61 : JumpDefect [(1, 3), (14, 18)]
    [(2, 3, 14)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/648#art:19: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_280bed1dfc2c : JumpDefect [(1, 3), (19, 20)]
    [(2, 3, 19)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/70#par:376: number in the line
theorem par_jump_78d1a160a36e : JumpDefect [(1, 1), (3, 12)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 17 more, also read wrongly)
theorem par_jump_a1c7a1b439de : JumpDefect [(1, 6), (9, 9)]
    [(5, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 12 more, also read wrongly)
theorem par_jump_f4f5e727bb83 : JumpDefect [(1, 6), (10, 10)]
    [(5, 6, 10)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 15 more, also read wrongly)
theorem par_jump_032411250725 : JumpDefect [(1, 6), (11, 11)]
    [(5, 6, 11)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 12 more, also read wrongly)
theorem par_jump_bcdba1a14b78 : JumpDefect [(1, 6), (12, 12)]
    [(5, 6, 12)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 12 more, also read wrongly)
theorem par_jump_b9c058057bbf : JumpDefect [(1, 6), (13, 13)]
    [(5, 6, 13)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list
theorem par_jump_7d711f2ca84d : JumpDefect [(1, 1), (5, 6), (14, 14)]
    [(0, 1, 5), (2, 6, 14)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 11 more, also read wrongly)
theorem par_jump_8d9535fb03ee : JumpDefect [(1, 6), (15, 15)]
    [(5, 6, 15)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 9 more, also read wrongly)
theorem par_jump_bee393ca6d25 : JumpDefect [(1, 6), (16, 16)]
    [(5, 6, 16)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list
theorem par_jump_754be35b6fd3 : JumpDefect [(1, 1), (5, 6), (17, 17)]
    [(0, 1, 5), (2, 6, 17)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 8 more, also read wrongly)
theorem par_jump_9a4364b79faf : JumpDefect [(1, 6), (18, 18)]
    [(5, 6, 18)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 8 more, also read wrongly)
theorem par_jump_1039cf6c3690 : JumpDefect [(1, 6), (19, 19)]
    [(5, 6, 19)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 9 more, also read wrongly)
theorem par_jump_d4a3a80f284a : JumpDefect [(1, 6), (20, 20)]
    [(5, 6, 20)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 10 more, also read wrongly)
theorem par_jump_bf288c839b50 : JumpDefect [(1, 6), (21, 21)]
    [(5, 6, 21)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 10 more, also read wrongly)
theorem par_jump_e63b0b2071a0 : JumpDefect [(1, 6), (22, 22)]
    [(5, 6, 22)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 9 more, also read wrongly)
theorem par_jump_a0df8925473a : JumpDefect [(1, 6), (23, 23)]
    [(5, 6, 23)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 8 more, also read wrongly)
theorem par_jump_3e5b82354847 : JumpDefect [(1, 6), (24, 24)]
    [(5, 6, 24)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 7 more, also read wrongly)
theorem par_jump_e30bb5e06fab : JumpDefect [(1, 6), (25, 25)]
    [(5, 6, 25)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 6 more, also read wrongly)
theorem par_jump_d0f16ba220e5 : JumpDefect [(1, 6), (26, 26)]
    [(5, 6, 26)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_116ab892fb7a : JumpDefect [(1, 6), (27, 27)]
    [(5, 6, 27)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_37aa30ae0afd : JumpDefect [(1, 6), (28, 28)]
    [(5, 6, 28)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_7ded435dd993 : JumpDefect [(1, 6), (29, 29)]
    [(5, 6, 29)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_b36f3815c6dd : JumpDefect [(1, 6), (30, 30)]
    [(5, 6, 30)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_d3b9da441d9e : JumpDefect [(1, 6), (31, 31)]
    [(5, 6, 31)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_e8e51e89906b : JumpDefect [(1, 6), (32, 32)]
    [(5, 6, 32)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_12babd82c77d : JumpDefect [(1, 6), (33, 33)]
    [(5, 6, 33)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_d653f8cc8285 : JumpDefect [(1, 6), (34, 34)]
    [(5, 6, 34)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 4 more, also read wrongly)
theorem par_jump_05ddf990de6b : JumpDefect [(1, 6), (35, 35)]
    [(5, 6, 35)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 3 more, also read wrongly)
theorem par_jump_42d35e66de1a : JumpDefect [(1, 6), (36, 36)]
    [(5, 6, 36)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 3 more, also read wrongly)
theorem par_jump_7f49c82cc43d : JumpDefect [(1, 6), (37, 37)]
    [(5, 6, 37)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 3 more, also read wrongly)
theorem par_jump_077c5c387de3 : JumpDefect [(1, 6), (38, 38)]
    [(5, 6, 38)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 4 more, also read wrongly)
theorem par_jump_c090c2471778 : JumpDefect [(1, 6), (39, 39)]
    [(5, 6, 39)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 4 more, also read wrongly)
theorem par_jump_8b3e096a81ce : JumpDefect [(1, 6), (40, 40)]
    [(5, 6, 40)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 4 more, also read wrongly)
theorem par_jump_e7fd6ff34e9d : JumpDefect [(1, 6), (41, 41)]
    [(5, 6, 41)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 4 more, also read wrongly)
theorem par_jump_cf68207e2006 : JumpDefect [(1, 6), (42, 42)]
    [(5, 6, 42)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 4 more, also read wrongly)
theorem par_jump_59f72144a3ca : JumpDefect [(1, 6), (43, 43)]
    [(5, 6, 43)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 4 more, also read wrongly)
theorem par_jump_172eec2480c9 : JumpDefect [(1, 6), (44, 44)]
    [(5, 6, 44)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 4 more, also read wrongly)
theorem par_jump_c36fb00d3d26 : JumpDefect [(1, 6), (45, 45)]
    [(5, 6, 45)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 3 more, also read wrongly)
theorem par_jump_0c18eb53253d : JumpDefect [(1, 6), (46, 46)]
    [(5, 6, 46)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 3 more, also read wrongly)
theorem par_jump_9b8d70d6ebfb : JumpDefect [(1, 6), (47, 47)]
    [(5, 6, 47)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 3 more, also read wrongly)
theorem par_jump_63c565ac35c4 : JumpDefect [(1, 6), (48, 48)]
    [(5, 6, 48)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 3 more, also read wrongly)
theorem par_jump_e4d06ce5c26f : JumpDefect [(1, 6), (49, 49)]
    [(5, 6, 49)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 3 more, also read wrongly)
theorem par_jump_4b39616fcbcf : JumpDefect [(1, 6), (50, 50)]
    [(5, 6, 50)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 3 more, also read wrongly)
theorem par_jump_c6b953b479f4 : JumpDefect [(1, 6), (51, 51)]
    [(5, 6, 51)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 3 more, also read wrongly)
theorem par_jump_4607b403b739 : JumpDefect [(1, 6), (52, 52)]
    [(5, 6, 52)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 3 more, also read wrongly)
theorem par_jump_db5b07a9e41e : JumpDefect [(1, 6), (53, 53)]
    [(5, 6, 53)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 3 more, also read wrongly)
theorem par_jump_6e6210bcee37 : JumpDefect [(1, 6), (54, 54)]
    [(5, 6, 54)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 3 more, also read wrongly)
theorem par_jump_0dd743de6a86 : JumpDefect [(1, 6), (55, 55)]
    [(5, 6, 55)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 3 more, also read wrongly)
theorem par_jump_dfb5d4caf0eb : JumpDefect [(1, 6), (56, 56)]
    [(5, 6, 56)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 2 more, also read wrongly)
theorem par_jump_05382e4846f3 : JumpDefect [(1, 6), (57, 57)]
    [(5, 6, 57)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 3 more, also read wrongly)
theorem par_jump_8c26c1c23769 : JumpDefect [(1, 6), (58, 58)]
    [(5, 6, 58)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 3 more, also read wrongly)
theorem par_jump_a29bbc9a3697 : JumpDefect [(1, 6), (59, 59)]
    [(5, 6, 59)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n126#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_2672dcafb023 : JumpDefect [(1, 1), (5, 6)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
-- sb/1992/n6#text: another series
theorem par_jump_f7b5639b19c1 : JumpDefect [(1, 5), (23, 24)]
    [(4, 5, 23)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n29#text: outer and inner list (+ 11 more, also read wrongly)
theorem par_jump_e22001f1011f : JumpDefect [(1, 6), (14, 14)]
    [(5, 6, 14)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n29#text: outer and inner list
theorem par_jump_73ac037e5eba : JumpDefect [(1, 6), (16, 17)]
    [(5, 6, 16)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n29#text: outer and inner list (+ 7 more, also read wrongly)
theorem par_jump_45c7d8003f31 : JumpDefect [(1, 6), (17, 17)]
    [(5, 6, 17)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_1b35c7de425c : JumpDefect [(1, 6), (70, 70)]
    [(5, 6, 70)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_2508fcd64fbc : JumpDefect [(1, 6), (71, 71)]
    [(5, 6, 71)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_bfbc9ec21235 : JumpDefect [(1, 6), (72, 72)]
    [(5, 6, 72)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_cc82faf7b42e : JumpDefect [(1, 6), (73, 73)]
    [(5, 6, 73)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_fa63608f4bed : JumpDefect [(1, 6), (74, 74)]
    [(5, 6, 74)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_d23e0781f1d5 : JumpDefect [(1, 6), (75, 75)]
    [(5, 6, 75)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_b79e971c8e43 : JumpDefect [(1, 6), (76, 76)]
    [(5, 6, 76)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_64478d1b9648 : JumpDefect [(1, 6), (77, 77)]
    [(5, 6, 77)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_a19a55077e98 : JumpDefect [(1, 6), (78, 78)]
    [(5, 6, 78)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_aea43b6b62c0 : JumpDefect [(1, 6), (79, 79)]
    [(5, 6, 79)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_9e7336306c2c : JumpDefect [(1, 6), (80, 80)]
    [(5, 6, 80)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_7412a28bff3b : JumpDefect [(1, 6), (81, 81)]
    [(5, 6, 81)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_4fa174004b65 : JumpDefect [(1, 6), (82, 82)]
    [(5, 6, 82)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_c22b75b70fd2 : JumpDefect [(1, 6), (83, 83)]
    [(5, 6, 83)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_e97d628bc1c2 : JumpDefect [(1, 6), (84, 84)]
    [(5, 6, 84)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_6afb199690a2 : JumpDefect [(1, 6), (85, 85)]
    [(5, 6, 85)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_ea90b5a80343 : JumpDefect [(1, 6), (86, 86)]
    [(5, 6, 86)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_de53997761ae : JumpDefect [(1, 6), (87, 87)]
    [(5, 6, 87)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_232c4a7de9aa : JumpDefect [(1, 6), (88, 88)]
    [(5, 6, 88)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_eb8f47923cd3 : JumpDefect [(1, 6), (89, 89)]
    [(5, 6, 89)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_e72a1039c4a8 : JumpDefect [(1, 6), (90, 90)]
    [(5, 6, 90)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_6f224a6c1666 : JumpDefect [(1, 6), (91, 91)]
    [(5, 6, 91)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_09c0546bfbe2 : JumpDefect [(1, 6), (92, 92)]
    [(5, 6, 92)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_c9f8bb6e1fbc : JumpDefect [(1, 6), (93, 93)]
    [(5, 6, 93)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_46b1de103fff : JumpDefect [(1, 6), (94, 94)]
    [(5, 6, 94)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_6e4fb23ebd58 : JumpDefect [(1, 6), (95, 95)]
    [(5, 6, 95)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_cd20cec7dc55 : JumpDefect [(1, 6), (96, 96)]
    [(5, 6, 96)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_4f5c565d5cf6 : JumpDefect [(1, 6), (97, 97)]
    [(5, 6, 97)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_378ec35cde19 : JumpDefect [(1, 6), (98, 98)]
    [(5, 6, 98)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_b8d9afde7bfd : JumpDefect [(1, 6), (99, 99)]
    [(5, 6, 99)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_906c420b5df5 : JumpDefect [(1, 6), (100, 100)]
    [(5, 6, 100)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_f963a316dc66 : JumpDefect [(1, 6), (101, 101)]
    [(5, 6, 101)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_dae35329b812 : JumpDefect [(1, 6), (102, 102)]
    [(5, 6, 102)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_9803b6dfa839 : JumpDefect [(1, 6), (103, 103)]
    [(5, 6, 103)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_51339cd8bc5d : JumpDefect [(1, 6), (104, 104)]
    [(5, 6, 104)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_f860f18b5117 : JumpDefect [(1, 6), (105, 105)]
    [(5, 6, 105)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list
theorem par_jump_591710291172 : JumpDefect [(1, 6), (106, 106)]
    [(5, 6, 106)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_cc93a95d633b : JumpDefect [(1, 6), (107, 107)]
    [(5, 6, 107)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_5c8ae171a7f7 : JumpDefect [(1, 6), (108, 108)]
    [(5, 6, 108)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list
theorem par_jump_147ba32f606c : JumpDefect [(1, 6), (109, 109)]
    [(5, 6, 109)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_9efec121155c : JumpDefect [(1, 6), (110, 110)]
    [(5, 6, 110)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_6c31997391cd : JumpDefect [(1, 6), (111, 111)]
    [(5, 6, 111)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_5c114d3fcaa7 : JumpDefect [(1, 6), (112, 112)]
    [(5, 6, 112)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list
theorem par_jump_ae8f009c1fbd : JumpDefect [(1, 1), (5, 6), (113, 113)]
    [(0, 1, 5), (2, 6, 113)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_e1b795122595 : JumpDefect [(1, 6), (114, 114)]
    [(5, 6, 114)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_0b9b41582368 : JumpDefect [(1, 6), (115, 115)]
    [(5, 6, 115)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list
theorem par_jump_f65958dd5d88 : JumpDefect [(1, 1), (5, 6), (116, 116)]
    [(0, 1, 5), (2, 6, 116)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_980feb97ed15 : JumpDefect [(1, 6), (117, 117)]
    [(5, 6, 117)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_4ffdd011157e : JumpDefect [(1, 6), (118, 118)]
    [(5, 6, 118)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_a785d559f378 : JumpDefect [(1, 6), (119, 119)]
    [(5, 6, 119)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_c144c9f4d418 : JumpDefect [(1, 6), (120, 120)]
    [(5, 6, 120)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_dcdb1e67f177 : JumpDefect [(1, 6), (121, 121)]
    [(5, 6, 121)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_1a772cd4fcb1 : JumpDefect [(1, 6), (122, 122)]
    [(5, 6, 122)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_6b0d48ebd10d : JumpDefect [(1, 6), (123, 123)]
    [(5, 6, 123)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_4825908aaa95 : JumpDefect [(1, 6), (124, 124)]
    [(5, 6, 124)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_66d87a067685 : JumpDefect [(1, 6), (125, 125)]
    [(5, 6, 125)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_d4ea0b483671 : JumpDefect [(1, 6), (126, 126)]
    [(5, 6, 126)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_1d7487ec0bf6 : JumpDefect [(1, 6), (127, 127)]
    [(5, 6, 127)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_a9a5803f7b3c : JumpDefect [(1, 6), (128, 128)]
    [(5, 6, 128)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_7e6a4531317c : JumpDefect [(1, 6), (129, 129)]
    [(5, 6, 129)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_004d7598dc90 : JumpDefect [(1, 6), (130, 130)]
    [(5, 6, 130)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_02d02de04866 : JumpDefect [(1, 6), (131, 131)]
    [(5, 6, 131)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_498a63277078 : JumpDefect [(1, 6), (132, 132)]
    [(5, 6, 132)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list
theorem par_jump_34d5263ce8b0 : JumpDefect [(1, 6), (133, 133)]
    [(5, 6, 133)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_75ab2079714b : JumpDefect [(1, 6), (134, 134)]
    [(5, 6, 134)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_79aef7fad96b : JumpDefect [(1, 6), (135, 135)]
    [(5, 6, 135)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_ab4dd644bfb9 : JumpDefect [(1, 6), (136, 136)]
    [(5, 6, 136)] := jumpDefect _ _ (by decide +kernel)
-- sb/1993/n63#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_2d0a8ce39f47 : JumpDefect [(1, 1), (5, 6), (10, 10)]
    [(0, 1, 5), (2, 6, 10)] := jumpDefect _ _ (by decide +kernel)
-- sb/1994/209#text: number in the line
theorem par_jump_c24a41a606ab : JumpDefect [(1, 1), (3, 4), (6, 11)]
    [(0, 1, 3), (2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- sb/1994/n70#text: outer and inner list
theorem par_jump_1131f65acf12 : JumpDefect [(1, 1), (5, 6), (106, 106)]
    [(0, 1, 5), (2, 6, 106)] := jumpDefect _ _ (by decide +kernel)
-- sb/1994/n70#text: outer and inner list
theorem par_jump_4529cf6f768a : JumpDefect [(1, 1), (5, 6), (109, 109)]
    [(0, 1, 5), (2, 6, 109)] := jumpDefect _ _ (by decide +kernel)
-- sb/1994/n70#text: outer and inner list
theorem par_jump_7512baa0c616 : JumpDefect [(1, 6), (113, 113)]
    [(5, 6, 113)] := jumpDefect _ _ (by decide +kernel)
-- sb/1994/n70#text: outer and inner list
theorem par_jump_77664e1f251d : JumpDefect [(1, 6), (116, 116)]
    [(5, 6, 116)] := jumpDefect _ _ (by decide +kernel)
-- sb/1994/n70#text: outer and inner list
theorem par_jump_01a1a6d7e3e8 : JumpDefect [(1, 6), (137, 137)]
    [(5, 6, 137)] := jumpDefect _ _ (by decide +kernel)
-- sb/1994/n70#text: outer and inner list
theorem par_jump_d04877e974e5 : JumpDefect [(1, 6), (138, 138)]
    [(5, 6, 138)] := jumpDefect _ _ (by decide +kernel)
-- sb/1994/n70#text: outer and inner list
theorem par_jump_441587029b4b : JumpDefect [(1, 6), (139, 139)]
    [(5, 6, 139)] := jumpDefect _ _ (by decide +kernel)
-- sb/1994/n70#text: outer and inner list
theorem par_jump_1cb8659286c6 : JumpDefect [(1, 6), (140, 140)]
    [(5, 6, 140)] := jumpDefect _ _ (by decide +kernel)
-- sb/1994/n70#text: outer and inner list
theorem par_jump_92aef3000d8f : JumpDefect [(1, 6), (141, 141)]
    [(5, 6, 141)] := jumpDefect _ _ (by decide +kernel)
-- sb/1994/n70#text: outer and inner list
theorem par_jump_2e27dae9b488 : JumpDefect [(1, 6), (142, 142)]
    [(5, 6, 142)] := jumpDefect _ _ (by decide +kernel)
-- sb/1994/n70#text: outer and inner list
theorem par_jump_bd2b74d23aa9 : JumpDefect [(1, 6), (143, 143)]
    [(5, 6, 143)] := jumpDefect _ _ (by decide +kernel)
-- sb/1994/n70#text: outer and inner list
theorem par_jump_bedadbb9b496 : JumpDefect [(1, 6), (145, 145)]
    [(5, 6, 145)] := jumpDefect _ _ (by decide +kernel)
-- sb/1994/n70#text: outer and inner list
theorem par_jump_5212455ea9fa : JumpDefect [(1, 6), (146, 146)]
    [(5, 6, 146)] := jumpDefect _ _ (by decide +kernel)
-- sb/1994/n70#text: outer and inner list
theorem par_jump_e1a7cd166bff : JumpDefect [(1, 6), (147, 147)]
    [(5, 6, 147)] := jumpDefect _ _ (by decide +kernel)
-- sb/1994/n70#text: outer and inner list
theorem par_jump_99dc339aa188 : JumpDefect [(1, 6), (148, 148)]
    [(5, 6, 148)] := jumpDefect _ _ (by decide +kernel)
-- sb/1994/n70#text: outer and inner list
theorem par_jump_343327050d04 : JumpDefect [(1, 6), (149, 149)]
    [(5, 6, 149)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/112#art:ii: number in the line
theorem par_jump_3158e16323b6 : JumpDefect [(1, 4), (33, 41)]
    [(3, 4, 33)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: not an item number, outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_71459ff9cf2c : JumpDefect [(1, 1), (5, 5), (8, 8)]
    [(0, 1, 5), (1, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 46 more, also read wrongly)
theorem par_jump_5eac3a5be78c : JumpDefect [(1, 5), (9, 9)]
    [(4, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: not an item number, outer and inner list
theorem par_jump_ccdd778ecce4 : JumpDefect [(1, 1), (5, 5), (10, 10)]
    [(0, 1, 5), (1, 5, 10)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 40 more, also read wrongly)
theorem par_jump_81cdc7eaec93 : JumpDefect [(1, 5), (11, 11)]
    [(4, 5, 11)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 36 more, also read wrongly)
theorem par_jump_dc181d74d9cb : JumpDefect [(1, 5), (12, 12)]
    [(4, 5, 12)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 33 more, also read wrongly)
theorem par_jump_d74ec2ddff26 : JumpDefect [(1, 5), (13, 13)]
    [(4, 5, 13)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 31 more, also read wrongly)
theorem par_jump_8f912745fb09 : JumpDefect [(1, 5), (14, 14)]
    [(4, 5, 14)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: not an item number, outer and inner list
theorem par_jump_45b14b6cc42f : JumpDefect [(1, 1), (5, 5), (15, 15)]
    [(0, 1, 5), (1, 5, 15)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 27 more, also read wrongly)
theorem par_jump_8feb8bdf9468 : JumpDefect [(1, 5), (16, 16)]
    [(4, 5, 16)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 26 more, also read wrongly)
theorem par_jump_8d31eb205371 : JumpDefect [(1, 5), (18, 18)]
    [(4, 5, 18)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 22 more, also read wrongly)
theorem par_jump_c09e45bba5f7 : JumpDefect [(1, 5), (21, 21)]
    [(4, 5, 21)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 22 more, also read wrongly)
theorem par_jump_89069cfe9f7d : JumpDefect [(1, 5), (22, 22)]
    [(4, 5, 22)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 21 more, also read wrongly)
theorem par_jump_b9db70d1e338 : JumpDefect [(1, 5), (23, 23)]
    [(4, 5, 23)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 18 more, also read wrongly)
theorem par_jump_6a75985b1afb : JumpDefect [(1, 5), (24, 24)]
    [(4, 5, 24)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 15 more, also read wrongly)
theorem par_jump_ac3871f959be : JumpDefect [(1, 5), (25, 25)]
    [(4, 5, 25)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 14 more, also read wrongly)
theorem par_jump_2123c4a090aa : JumpDefect [(1, 5), (26, 26)]
    [(4, 5, 26)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 13 more, also read wrongly)
theorem par_jump_9f7aa6037ede : JumpDefect [(1, 5), (27, 27)]
    [(4, 5, 27)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 11 more, also read wrongly)
theorem par_jump_b7d7e66f58c6 : JumpDefect [(1, 5), (28, 28)]
    [(4, 5, 28)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 11 more, also read wrongly)
theorem par_jump_9fb2ba4df3f7 : JumpDefect [(1, 5), (29, 29)]
    [(4, 5, 29)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 10 more, also read wrongly)
theorem par_jump_7283c1f51cd5 : JumpDefect [(1, 5), (30, 30)]
    [(4, 5, 30)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 10 more, also read wrongly)
theorem par_jump_87451688b465 : JumpDefect [(1, 5), (31, 31)]
    [(4, 5, 31)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 10 more, also read wrongly)
theorem par_jump_46050b8bad18 : JumpDefect [(1, 5), (32, 32)]
    [(4, 5, 32)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 10 more, also read wrongly)
theorem par_jump_741b2a6413c5 : JumpDefect [(1, 5), (33, 33)]
    [(4, 5, 33)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 10 more, also read wrongly)
theorem par_jump_c45e18757327 : JumpDefect [(1, 5), (34, 34)]
    [(4, 5, 34)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 10 more, also read wrongly)
theorem par_jump_3af770883fdc : JumpDefect [(1, 5), (35, 35)]
    [(4, 5, 35)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 9 more, also read wrongly)
theorem par_jump_5d4bcbc5f4ee : JumpDefect [(1, 5), (36, 36)]
    [(4, 5, 36)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 8 more, also read wrongly)
theorem par_jump_496ee060e83a : JumpDefect [(1, 5), (37, 37)]
    [(4, 5, 37)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 6 more, also read wrongly)
theorem par_jump_1d107328da8c : JumpDefect [(1, 5), (38, 38)]
    [(4, 5, 38)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_cbb0a9887f8c : JumpDefect [(1, 5), (39, 39)]
    [(4, 5, 39)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_eaab8c84a01a : JumpDefect [(1, 5), (40, 40)]
    [(4, 5, 40)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_fb76ab9917f9 : JumpDefect [(1, 5), (41, 41)]
    [(4, 5, 41)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_a23bb3d52a54 : JumpDefect [(1, 5), (42, 42)]
    [(4, 5, 42)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_32b8cba48603 : JumpDefect [(1, 5), (43, 43)]
    [(4, 5, 43)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_3ecef16cb498 : JumpDefect [(1, 5), (44, 44)]
    [(4, 5, 44)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_27199ada1143 : JumpDefect [(1, 5), (45, 45)]
    [(4, 5, 45)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_e919a58f5361 : JumpDefect [(1, 5), (46, 46)]
    [(4, 5, 46)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_3d20c87e8a8b : JumpDefect [(1, 5), (47, 47)]
    [(4, 5, 47)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_bb6d5302443d : JumpDefect [(1, 5), (48, 48)]
    [(4, 5, 48)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_b175157e00bd : JumpDefect [(1, 5), (49, 49)]
    [(4, 5, 49)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_721ac6247b61 : JumpDefect [(1, 5), (60, 60)]
    [(4, 5, 60)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_14c3616dba3f : JumpDefect [(1, 5), (61, 61)]
    [(4, 5, 61)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 3 more, also read wrongly)
theorem par_jump_244a533f87a3 : JumpDefect [(1, 5), (62, 62)]
    [(4, 5, 62)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_80ccb00889e4 : JumpDefect [(1, 5), (63, 63)]
    [(4, 5, 63)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 3 more, also read wrongly)
theorem par_jump_461ebfe5b44e : JumpDefect [(1, 5), (64, 64)]
    [(4, 5, 64)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 3 more, also read wrongly)
theorem par_jump_d080887cbb0d : JumpDefect [(1, 5), (65, 65)]
    [(4, 5, 65)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_96d464a12d21 : JumpDefect [(1, 5), (66, 66)]
    [(4, 5, 66)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 3 more, also read wrongly)
theorem par_jump_f94f63cf6c08 : JumpDefect [(1, 5), (67, 67)]
    [(4, 5, 67)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 4 more, also read wrongly)
theorem par_jump_169117b07ff9 : JumpDefect [(1, 5), (68, 68)]
    [(4, 5, 68)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_ca83bbf5a6ea : JumpDefect [(1, 5), (69, 69)]
    [(4, 5, 69)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_c6276262dcaf : JumpDefect [(1, 5), (70, 70)]
    [(4, 5, 70)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 4 more, also read wrongly)
theorem par_jump_0e7de0ea28a5 : JumpDefect [(1, 5), (71, 71)]
    [(4, 5, 71)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_fde088c3bdd6 : JumpDefect [(1, 5), (72, 72)]
    [(4, 5, 72)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_867e45f74f9b : JumpDefect [(1, 5), (73, 73)]
    [(4, 5, 73)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_1601169c9c5b : JumpDefect [(1, 5), (74, 74)]
    [(4, 5, 74)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_89c15aa5f6a3 : JumpDefect [(1, 5), (75, 75)]
    [(4, 5, 75)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_1300a85a53dc : JumpDefect [(1, 5), (76, 76)]
    [(4, 5, 76)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_535f57eb5676 : JumpDefect [(1, 5), (77, 77)]
    [(4, 5, 77)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_a5019e47fe81 : JumpDefect [(1, 5), (78, 78)]
    [(4, 5, 78)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_ee73d4948b3d : JumpDefect [(1, 5), (79, 79)]
    [(4, 5, 79)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_5e3efef1f293 : JumpDefect [(1, 5), (80, 80)]
    [(4, 5, 80)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_2c1d1f36ed2c : JumpDefect [(1, 5), (81, 81)]
    [(4, 5, 81)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_7f4c7e8bcef6 : JumpDefect [(1, 5), (82, 82)]
    [(4, 5, 82)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_2c8ae473694b : JumpDefect [(1, 5), (83, 83)]
    [(4, 5, 83)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_c3efa29f889d : JumpDefect [(1, 5), (84, 84)]
    [(4, 5, 84)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_275369ba35d5 : JumpDefect [(1, 5), (85, 85)]
    [(4, 5, 85)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_029a02c72557 : JumpDefect [(1, 5), (86, 86)]
    [(4, 5, 86)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_acecab78d7f3 : JumpDefect [(1, 5), (87, 87)]
    [(4, 5, 87)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_c2f2798e8824 : JumpDefect [(1, 5), (88, 88)]
    [(4, 5, 88)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_6e869fc09775 : JumpDefect [(1, 5), (89, 89)]
    [(4, 5, 89)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_0043138da126 : JumpDefect [(1, 5), (90, 90)]
    [(4, 5, 90)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_71e81b2fed7d : JumpDefect [(1, 5), (91, 91)]
    [(4, 5, 91)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_8baf84608131 : JumpDefect [(1, 5), (92, 92)]
    [(4, 5, 92)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_e9bf3b7ef340 : JumpDefect [(1, 5), (93, 93)]
    [(4, 5, 93)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_32887555c33b : JumpDefect [(1, 5), (94, 94)]
    [(4, 5, 94)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_c8cae8424ead : JumpDefect [(1, 5), (95, 95)]
    [(4, 5, 95)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_128b1bf21a47 : JumpDefect [(1, 5), (96, 96)]
    [(4, 5, 96)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_d595a622c55c : JumpDefect [(1, 5), (97, 97)]
    [(4, 5, 97)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_b333dc357603 : JumpDefect [(1, 5), (98, 98)]
    [(4, 5, 98)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_3cf7f3c7b3e1 : JumpDefect [(1, 5), (99, 99)]
    [(4, 5, 99)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_469f3dbd8980 : JumpDefect [(1, 5), (100, 100)]
    [(4, 5, 100)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_1261ad30a651 : JumpDefect [(1, 5), (101, 101)]
    [(4, 5, 101)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_bdd2ede1cafd : JumpDefect [(1, 5), (102, 102)]
    [(4, 5, 102)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_062325a5b2ad : JumpDefect [(1, 5), (103, 103)]
    [(4, 5, 103)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_9d006e994f2f : JumpDefect [(1, 5), (104, 104)]
    [(4, 5, 104)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_4bc9368d55d0 : JumpDefect [(1, 5), (105, 105)]
    [(4, 5, 105)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list
theorem par_jump_b66c1d5c23c1 : JumpDefect [(1, 1), (5, 5), (106, 106)]
    [(0, 1, 5), (1, 5, 106)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_0a23c931d92c : JumpDefect [(1, 5), (107, 107)]
    [(4, 5, 107)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_4f4d71a5c4c2 : JumpDefect [(1, 5), (108, 108)]
    [(4, 5, 108)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list
theorem par_jump_a11551d8b58a : JumpDefect [(1, 1), (5, 5), (109, 109)]
    [(0, 1, 5), (1, 5, 109)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_3d36cd52c380 : JumpDefect [(1, 5), (110, 110)]
    [(4, 5, 110)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_25079defddad : JumpDefect [(1, 5), (111, 111)]
    [(4, 5, 111)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 4 more, also read wrongly)
theorem par_jump_104cf24906fe : JumpDefect [(1, 5), (112, 112)]
    [(4, 5, 112)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_9c974b7afa1f : JumpDefect [(1, 5), (113, 113)]
    [(4, 5, 113)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_18a2831f4163 : JumpDefect [(1, 5), (114, 114)]
    [(4, 5, 114)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_ebd43d5d2f0a : JumpDefect [(1, 5), (115, 115)]
    [(4, 5, 115)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_71d0f6eae657 : JumpDefect [(1, 5), (116, 116)]
    [(4, 5, 116)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 2 more, also read wrongly)
theorem par_jump_32a9d4cedaff : JumpDefect [(1, 5), (117, 117)]
    [(4, 5, 117)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 2 more, also read wrongly)
theorem par_jump_2169662ba8d0 : JumpDefect [(1, 5), (118, 118)]
    [(4, 5, 118)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_65a0842ee252 : JumpDefect [(1, 5), (119, 119)]
    [(4, 5, 119)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 2 more, also read wrongly)
theorem par_jump_bf20dd4888b9 : JumpDefect [(1, 5), (120, 120)]
    [(4, 5, 120)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_5290df52c153 : JumpDefect [(1, 5), (121, 121)]
    [(4, 5, 121)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_864457fdd229 : JumpDefect [(1, 5), (122, 122)]
    [(4, 5, 122)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_24ee71ceffda : JumpDefect [(1, 5), (123, 123)]
    [(4, 5, 123)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_0318c76a85f9 : JumpDefect [(1, 5), (124, 124)]
    [(4, 5, 124)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list
theorem par_jump_101bed861a89 : JumpDefect [(1, 5), (125, 125)]
    [(4, 5, 125)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_96c81887998f : JumpDefect [(1, 5), (126, 126)]
    [(4, 5, 126)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_4a1d06111677 : JumpDefect [(1, 5), (127, 127)]
    [(4, 5, 127)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_fa2579fdf500 : JumpDefect [(1, 5), (128, 128)]
    [(4, 5, 128)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_a4b24db2e7f3 : JumpDefect [(1, 5), (129, 129)]
    [(4, 5, 129)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_118ce93f875b : JumpDefect [(1, 5), (130, 130)]
    [(4, 5, 130)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_848ccfce8ecd : JumpDefect [(1, 5), (131, 131)]
    [(4, 5, 131)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list
theorem par_jump_bbef21f6b81e : JumpDefect [(1, 5), (132, 132)]
    [(4, 5, 132)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list
theorem par_jump_10b93d4bd319 : JumpDefect [(1, 5), (133, 133)]
    [(4, 5, 133)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list
theorem par_jump_53a88cdefab1 : JumpDefect [(1, 5), (134, 134)]
    [(4, 5, 134)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list
theorem par_jump_55ab44a9b5d2 : JumpDefect [(1, 5), (135, 135)]
    [(4, 5, 135)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list
theorem par_jump_73759ee99700 : JumpDefect [(1, 5), (136, 136)]
    [(4, 5, 136)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list
theorem par_jump_266ecd2ef0d2 : JumpDefect [(1, 5), (137, 137)]
    [(4, 5, 137)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list
theorem par_jump_986f1b467c39 : JumpDefect [(1, 5), (138, 138)]
    [(4, 5, 138)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list
theorem par_jump_b5306c7ec39d : JumpDefect [(1, 5), (139, 139)]
    [(4, 5, 139)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list
theorem par_jump_3e0ad8ea9c5c : JumpDefect [(1, 5), (140, 140)]
    [(4, 5, 140)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list
theorem par_jump_8d77e8565155 : JumpDefect [(1, 5), (141, 141)]
    [(4, 5, 141)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list
theorem par_jump_30a0f1c22517 : JumpDefect [(1, 5), (142, 142)]
    [(4, 5, 142)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list
theorem par_jump_b6e1db4b7101 : JumpDefect [(1, 5), (143, 143)]
    [(4, 5, 143)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list
theorem par_jump_8d125427beba : JumpDefect [(1, 5), (144, 144)]
    [(4, 5, 144)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list
theorem par_jump_b0e6d8b7eecc : JumpDefect [(1, 5), (145, 145)]
    [(4, 5, 145)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list
theorem par_jump_a1843cc14ec6 : JumpDefect [(1, 5), (146, 146)]
    [(4, 5, 146)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list
theorem par_jump_a38b25d78583 : JumpDefect [(1, 5), (147, 147)]
    [(4, 5, 147)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list
theorem par_jump_eb7fba12188d : JumpDefect [(1, 5), (148, 148)]
    [(4, 5, 148)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list
theorem par_jump_d6a8d3a5c107 : JumpDefect [(1, 5), (149, 149)]
    [(4, 5, 149)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 44 more, also read wrongly)
theorem par_jump_822edcf644cc : JumpDefect [(1, 5), (10, 10)]
    [(4, 5, 10)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 22 more, also read wrongly)
theorem par_jump_1ef23eeea4ca : JumpDefect [(1, 5), (19, 19)]
    [(4, 5, 19)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 22 more, also read wrongly)
theorem par_jump_78b171d3a691 : JumpDefect [(1, 5), (20, 20)]
    [(4, 5, 20)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 28 more, also read wrongly)
theorem par_jump_b1e5dc9d5aaa : JumpDefect [(1, 5), (15, 15)]
    [(4, 5, 15)] := jumpDefect _ _ (by decide +kernel)
-- sb/1995/n56#text: outer and inner list (+ 26 more, also read wrongly)
theorem par_jump_9bd132af09d8 : JumpDefect [(1, 5), (17, 17)]
    [(4, 5, 17)] := jumpDefect _ _ (by decide +kernel)
-- sb/1996/28#par:34: number in the line
theorem par_jump_c2d5cd8bb5fe : JumpDefect [(1, 8), (10, 12)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- sb/1996/297#art:vii: number in the line (+ 1 more, also read wrongly)
theorem par_jump_0ee09906b843 : JumpDefect [(1, 1), (3, 4), (8, 9), (11, 11)]
    [(0, 1, 3), (2, 4, 8), (4, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- sb/1996/n54#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_24a774967a53 : JumpDefect [(1, 1), (5, 5), (64, 64)]
    [(0, 1, 5), (1, 5, 64)] := jumpDefect _ _ (by decide +kernel)
-- sb/1996/n54#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_efd65c7b3feb : JumpDefect [(1, 1), (5, 5), (67, 67)]
    [(0, 1, 5), (1, 5, 67)] := jumpDefect _ _ (by decide +kernel)
-- sb/1996/n54#text: outer and inner list (+ 4 more, also read wrongly)
theorem par_jump_b73ae98e340b : JumpDefect [(1, 5), (106, 106)]
    [(4, 5, 106)] := jumpDefect _ _ (by decide +kernel)
-- sb/1996/n54#text: outer and inner list (+ 4 more, also read wrongly)
theorem par_jump_ee57124df585 : JumpDefect [(1, 5), (109, 109)]
    [(4, 5, 109)] := jumpDefect _ _ (by decide +kernel)
-- sb/1997/124#art:2: number in the line
theorem par_jump_88403a2948e7 : JumpDefect [(2, 3), (5, 7)]
    [(1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- sb/1997/159#text: number in the line (+ 1 more, also read wrongly)
theorem par_jump_20775886daf9 : JumpDefect [(1, 3), (14, 14)]
    [(2, 3, 14)] := jumpDefect _ _ (by decide +kernel)
-- sb/1997/192#art:32: number in the line
theorem par_jump_34371ea6235c : JumpDefect [(1, 3), (5, 7)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- sb/1997/n59#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_8bf24c60b419 : JumpDefect [(1, 1), (5, 5), (62, 62)]
    [(0, 1, 5), (1, 5, 62)] := jumpDefect _ _ (by decide +kernel)
-- sb/1997/n59#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_10d77f4400ca : JumpDefect [(1, 1), (5, 5), (65, 65)]
    [(0, 1, 5), (1, 5, 65)] := jumpDefect _ _ (by decide +kernel)
-- sb/1998/134#par:3: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_530237f5c564 : JumpDefect [(1, 4), (8, 9)]
    [(3, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- sb/1998/134#par:3: outer and inner list (+ 2 more, also read wrongly)
theorem par_jump_2a731c7a3e8d : JumpDefect [(1, 4), (10, 10)]
    [(3, 4, 10)] := jumpDefect _ _ (by decide +kernel)
-- sb/1998/134#par:3: outer and inner list
theorem par_jump_245a32b5fbf4 : JumpDefect [(1, 7), (12, 16)]
    [(6, 7, 12)] := jumpDefect _ _ (by decide +kernel)
-- sb/1998/134#par:3: outer and inner list
theorem par_jump_e11db5d883f8 : JumpDefect [(1, 6), (9, 21)]
    [(5, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- sb/1998/134#par:3: outer and inner list
theorem par_jump_e17e8b182bb7 : JumpDefect [(1, 18), (34, 42)]
    [(17, 18, 34)] := jumpDefect _ _ (by decide +kernel)
-- sb/1998/134#par:3: outer and inner list
theorem par_jump_bbd3a3beeb8f : JumpDefect [(1, 3), (43, 47)]
    [(2, 3, 43)] := jumpDefect _ _ (by decide +kernel)
-- sb/1998/29#text: outer and inner list (+ 2 more, also read wrongly)
theorem par_jump_ffc0d506eff3 : JumpDefect [(1, 2), (17, 17)]
    [(1, 2, 17)] := jumpDefect _ _ (by decide +kernel)
-- sb/1998/29#text: outer and inner list
theorem par_jump_cf3a275ee2d8 : JumpDefect [(1, 4), (12, 13)]
    [(3, 4, 12)] := jumpDefect _ _ (by decide +kernel)
-- sb/1998/29#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_9dbae959dea6 : JumpDefect [(1, 2), (15, 16)]
    [(1, 2, 15)] := jumpDefect _ _ (by decide +kernel)
-- sb/1998/29#text: outer and inner list
theorem par_jump_c55884d97f67 : JumpDefect [(1, 2), (17, 18)]
    [(1, 2, 17)] := jumpDefect _ _ (by decide +kernel)
-- sb/1998/29#text: outer and inner list
theorem par_jump_98ec36117297 : JumpDefect [(1, 2), (19, 19)]
    [(1, 2, 19)] := jumpDefect _ _ (by decide +kernel)
-- sb/1998/29#text: outer and inner list
theorem par_jump_05483f7562a8 : JumpDefect [(1, 2), (12, 14)]
    [(1, 2, 12)] := jumpDefect _ _ (by decide +kernel)
-- sb/1998/29#text: outer and inner list
theorem par_jump_4a6cc3925002 : JumpDefect [(1, 2), (15, 15)]
    [(1, 2, 15)] := jumpDefect _ _ (by decide +kernel)
-- sb/1998/29#text: outer and inner list
theorem par_jump_ec17768ae3f9 : JumpDefect [(1, 4), (16, 16)]
    [(3, 4, 16)] := jumpDefect _ _ (by decide +kernel)
-- sb/1998/29#text: outer and inner list
theorem par_jump_d4976ef30d6a : JumpDefect [(1, 3), (23, 23)]
    [(2, 3, 23)] := jumpDefect _ _ (by decide +kernel)
-- sb/1998/29#text: outer and inner list
theorem par_jump_27ac26051b5f : JumpDefect [(1, 2), (42, 42)]
    [(1, 2, 42)] := jumpDefect _ _ (by decide +kernel)
-- sb/1998/29#text: outer and inner list
theorem par_jump_c80c1e0a5181 : JumpDefect [(1, 2), (43, 43)]
    [(1, 2, 43)] := jumpDefect _ _ (by decide +kernel)
-- sb/1998/29#text: outer and inner list
theorem par_jump_8b5cef44621a : JumpDefect [(1, 2), (44, 44), (51, 52)]
    [(1, 2, 44), (2, 44, 51)] := jumpDefect _ _ (by decide +kernel)
-- sb/1998/29#text: outer and inner list
theorem par_jump_3f46212fe941 : JumpDefect [(1, 3), (53, 53)]
    [(2, 3, 53)] := jumpDefect _ _ (by decide +kernel)
-- sb/1998/29#text: outer and inner list
theorem par_jump_18ecbd90c218 : JumpDefect [(1, 2), (59, 59)]
    [(1, 2, 59)] := jumpDefect _ _ (by decide +kernel)
-- sb/1998/29#text: outer and inner list
theorem par_jump_8499e02856c0 : JumpDefect [(1, 2), (60, 60)]
    [(1, 2, 60)] := jumpDefect _ _ (by decide +kernel)
-- sb/1998/29#text: outer and inner list
theorem par_jump_39974ea013c3 : JumpDefect [(1, 3), (61, 62)]
    [(2, 3, 61)] := jumpDefect _ _ (by decide +kernel)
-- sb/1998/29#text: another series
theorem par_jump_e06c9df2e3de : JumpDefect [(1, 2), (71, 73)]
    [(1, 2, 71)] := jumpDefect _ _ (by decide +kernel)
-- sb/1998/29#text: outer and inner list, another series
theorem par_jump_4ccebd002e67 : JumpDefect [(1, 2), (5, 17), (31, 31)]
    [(1, 2, 5), (14, 17, 31)] := jumpDefect _ _ (by decide +kernel)
-- sb/1998/29#text: outer and inner list
theorem par_jump_26e8f4c26130 : JumpDefect [(1, 2), (64, 66)]
    [(1, 2, 64)] := jumpDefect _ _ (by decide +kernel)
-- sb/1999/3#art:i: number in the line
theorem par_jump_f49908d65294 : JumpDefect [(1, 12), (57, 79)]
    [(11, 12, 57)] := jumpDefect _ _ (by decide +kernel)
-- sb/1999/n54#text: outer and inner list
theorem par_jump_238175db0876 : JumpDefect [(1, 1), (5, 5), (68, 68)]
    [(0, 1, 5), (1, 5, 68)] := jumpDefect _ _ (by decide +kernel)
-- sb/1999/n54#text: outer and inner list
theorem par_jump_e2737bb9cc83 : JumpDefect [(1, 1), (5, 5), (71, 71)]
    [(0, 1, 5), (1, 5, 71)] := jumpDefect _ _ (by decide +kernel)
-- sb/2000/150#par:23: new heading
theorem par_jump_a191265d5e54 : JumpDefect [(1, 4), (76, 80)]
    [(3, 4, 76)] := jumpDefect _ _ (by decide +kernel)
-- sb/2000/492#art:i: number in the line
theorem par_jump_47c3dfa5843d : JumpDefect [(1, 10), (33, 130)]
    [(9, 10, 33)] := jumpDefect _ _ (by decide +kernel)
-- sb/2000/55#text: outer and inner list (+ 3 more, also read wrongly)
theorem par_jump_cc7f4616b9eb : JumpDefect [(1, 3), (7, 7)]
    [(2, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- sb/2000/55#text: outer and inner list
theorem par_jump_fd21c4b3b61c : JumpDefect [(1, 2), (14, 14)]
    [(1, 2, 14)] := jumpDefect _ _ (by decide +kernel)
-- sb/2000/55#text: another series
theorem par_jump_1c5e19a9cbba : JumpDefect [(1, 3), (20, 24)]
    [(2, 3, 20)] := jumpDefect _ _ (by decide +kernel)
-- sb/2001/407#art:i: number in the line
theorem par_jump_2f406e1e04e2 : JumpDefect [(1, 19), (21, 28)]
    [(18, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- sb/2002/320#art:cxvii: outer and inner list
theorem par_jump_59289d039711 : JumpDefect [(1, 3), (21, 22)]
    [(2, 3, 21)] := jumpDefect _ _ (by decide +kernel)
-- sb/2003/127#art:i: number in the line
theorem par_jump_aa3c5fc56e50 : JumpDefect [(1, 9), (13, 53)]
    [(8, 9, 13)] := jumpDefect _ _ (by decide +kernel)
-- sb/2003/131#par:66c: new heading
theorem par_jump_431211630444 : JumpDefect [(1, 2), (162, 169), (171, 183)]
    [(1, 2, 162), (9, 169, 171)] := jumpDefect _ _ (by decide +kernel)
-- sbms/2008/10#art:5: number in the line
theorem par_jump_c243b5f55421 : JumpDefect [(1, 2), (4, 9)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- sb/2004/10#art:i: number in the line
theorem par_jump_f49d6e8ff544 : JumpDefect [(1, 10), (14, 14)]
    [(9, 10, 14)] := jumpDefect _ _ (by decide +kernel)
-- sb/2004/669#art:i: number in the line
theorem par_jump_6b4ef905ca01 : JumpDefect [(1, 87), (99, 163)]
    [(86, 87, 99)] := jumpDefect _ _ (by decide +kernel)
-- sb/2005/104#par:4: not an item number
theorem par_jump_ecd9ad1d5997 : JumpDefect [(1, 4), (11, 11)]
    [(3, 4, 11)] := jumpDefect _ _ (by decide +kernel)
-- sb/2005/104#par:4: not an item number (+ 2 more, also read wrongly)
theorem par_jump_db4a1b879937 : JumpDefect [(1, 4), (9, 9)]
    [(3, 4, 9)] := jumpDefect _ _ (by decide +kernel)
-- sb/2005/104#par:4: not an item number (+ 6 more, also read wrongly)
theorem par_jump_1b80917f5314 : JumpDefect [(1, 2), (7, 7)]
    [(1, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- sb/2005/104#par:4: not an item number (+ 4 more, also read wrongly)
theorem par_jump_346bdc447cfb : JumpDefect [(1, 3), (9, 9)]
    [(2, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- sb/2005/104#par:4: number in the line, not an item number
theorem par_jump_4323b96a8241 : JumpDefect [(1, 1), (3, 4), (8, 8)]
    [(0, 1, 3), (2, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- sb/2005/104#par:4: not an item number (+ 8 more, also read wrongly)
theorem par_jump_980d1c5d0829 : JumpDefect [(1, 2), (9, 9)]
    [(1, 2, 9)] := jumpDefect _ _ (by decide +kernel)
-- sb/2005/104#par:4: not an item number (+ 2 more, also read wrongly)
theorem par_jump_2e8a9e1d59e4 : JumpDefect [(1, 4), (7, 7)]
    [(3, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- sb/2005/104#par:4: not an item number (+ 1 more, also read wrongly)
theorem par_jump_3a54476868b1 : JumpDefect [(1, 3), (10, 10)]
    [(2, 3, 10)] := jumpDefect _ _ (by decide +kernel)
-- sb/2005/104#par:4: number in the line, not an item number
theorem par_jump_b90ab4e6d4b0 : JumpDefect [(1, 2), (4, 5), (8, 8)]
    [(1, 2, 4), (3, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- sb/2005/490#art:i: outer and inner list
theorem par_jump_6c6e45e6b04e : JumpDefect [(1, 4), (14, 14)]
    [(3, 4, 14)] := jumpDefect _ _ (by decide +kernel)
-- sb/2005/494#par:2: outer and inner list
theorem par_jump_dfc51db7fe7b : JumpDefect [(1, 2), (6, 6), (10, 10)]
    [(1, 2, 6), (2, 6, 10)] := jumpDefect _ _ (by decide +kernel)
-- sb/2005/494#par:2: outer and inner list
theorem par_jump_36163ef30ce5 : JumpDefect [(1, 8), (11, 11)]
    [(7, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- sb/2005/494#par:2: outer and inner list
theorem par_jump_f78c6dc6f1b8 : JumpDefect [(1, 8), (12, 12)]
    [(7, 8, 12)] := jumpDefect _ _ (by decide +kernel)
-- sb/2005/494#par:2: outer and inner list
theorem par_jump_c2a2c78fbdee : JumpDefect [(1, 8), (13, 13)]
    [(7, 8, 13)] := jumpDefect _ _ (by decide +kernel)
-- sb/2005/95#par:37c: new heading
theorem par_jump_8d97c07f466f : JumpDefect [(1, 2), (64, 68)]
    [(1, 2, 64)] := jumpDefect _ _ (by decide +kernel)
-- sb/2006/131#art:i: number in the line
theorem par_jump_6490f57b02a9 : JumpDefect [(1, 6), (107, 131)]
    [(5, 6, 107)] := jumpDefect _ _ (by decide +kernel)
-- sb/2006/134#par:27a: new heading
theorem par_jump_37df1e55fca2 : JumpDefect [(1, 2), (63, 79)]
    [(1, 2, 63)] := jumpDefect _ _ (by decide +kernel)
-- sb/2006/161#par:87: new heading
theorem par_jump_7c0ab9302218 : JumpDefect [(1, 4), (65, 65)]
    [(3, 4, 65)] := jumpDefect _ _ (by decide +kernel)
-- sb/2006/590#par:2: outer and inner list
theorem par_jump_a3347e14b5cc : JumpDefect [(1, 2), (9, 11)]
    [(1, 2, 9)] := jumpDefect _ _ (by decide +kernel)
-- sb/2007/43#par:142: outer and inner list
theorem par_jump_69c9674f329d : JumpDefect [(1, 2), (8, 12)]
    [(1, 2, 8)] := jumpDefect _ _ (by decide +kernel)
-- sb/2008/189#par:18: new heading
theorem par_jump_2f9184da7020 : JumpDefect [(1, 4), (28, 58)]
    [(3, 4, 28)] := jumpDefect _ _ (by decide +kernel)
-- sb/2008/42#par:190: outer and inner list
theorem par_jump_df8b1e6dfd64 : JumpDefect [(1, 3), (14, 17)]
    [(2, 3, 14)] := jumpDefect _ _ (by decide +kernel)
-- sb/2009/42#par:190: outer and inner list
theorem par_jump_2569e4a04190 : JumpDefect [(1, 3), (14, 22)]
    [(2, 3, 14)] := jumpDefect _ _ (by decide +kernel)
-- sb/2010/64#par:16h: new heading
theorem par_jump_c1f2d4738306 : JumpDefect [(1, 2), (12, 49)]
    [(1, 2, 12)] := jumpDefect _ _ (by decide +kernel)
-- sb/2011/211#par:58n: new heading
theorem par_jump_bb706f9872dd : JumpDefect [(1, 2), (106, 149)]
    [(1, 2, 106)] := jumpDefect _ _ (by decide +kernel)
-- sb/2011/224#par:190: outer and inner list
theorem par_jump_6d9f7032e286 : JumpDefect [(1, 3), (14, 33)]
    [(2, 3, 14)] := jumpDefect _ _ (by decide +kernel)
-- sb/2011/248#par:22j: new heading
theorem par_jump_41815b766e1b : JumpDefect [(1, 3), (43, 62)]
    [(2, 3, 43)] := jumpDefect _ _ (by decide +kernel)
-- sb/2011/390#par:9: new heading
theorem par_jump_c8ff24ee6033 : JumpDefect [(1, 4), (11, 21)]
    [(3, 4, 11)] := jumpDefect _ _ (by decide +kernel)
-- sb/2011/52#par:51b: new heading
theorem par_jump_5e0e2bf96d43 : JumpDefect [(1, 3), (20, 23)]
    [(2, 3, 20)] := jumpDefect _ _ (by decide +kernel)
-- sb/2012/119#par:35b: new heading
theorem par_jump_7e326c3e66ed : JumpDefect [(1, 4), (66, 66)]
    [(3, 4, 66)] := jumpDefect _ _ (by decide +kernel)
-- sb/2015/48#art:i: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_8c5198aaee7a : JumpDefect [(1, 2), (6, 12)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- sb/2012/359#par:15g: new heading
theorem par_jump_8b1d1ffff1fc : JumpDefect [(1, 6), (55, 56)]
    [(5, 6, 55)] := jumpDefect _ _ (by decide +kernel)
-- sb/2012/359#par:17h: new heading
theorem par_jump_96d46f103f55 : JumpDefect [(1, 2), (68, 68)]
    [(1, 2, 68)] := jumpDefect _ _ (by decide +kernel)
-- sb/2012/359#par:20b: new heading
theorem par_jump_7c9dacf73398 : JumpDefect [(1, 2), (73, 94)]
    [(1, 2, 73)] := jumpDefect _ _ (by decide +kernel)
-- sb/2013/234#par:6p: outer and inner list
theorem par_jump_50cab737c44b : JumpDefect [(1, 3), (5, 13)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- sb/2013/239#par:35: new heading
theorem par_jump_42de62974ae1 : JumpDefect [(1, 2), (32, 32)]
    [(1, 2, 32)] := jumpDefect _ _ (by decide +kernel)
-- sb/2013/239#par:72a: new heading
theorem par_jump_991c2faa7449 : JumpDefect [(1, 3), (111, 146)]
    [(2, 3, 111)] := jumpDefect _ _ (by decide +kernel)
-- sb/2013/281#par:15: new heading
theorem par_jump_5b85df64dced : JumpDefect [(1, 2), (46, 46)]
    [(1, 2, 46)] := jumpDefect _ _ (by decide +kernel)
-- sb/2013/357#par:101: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_b303d02a888f : JumpDefect [(1, 2), (18, 18)]
    [(1, 2, 18)] := jumpDefect _ _ (by decide +kernel)
-- sb/2013/368#art:i: number in the line (+ 6 more, also read wrongly)
theorem par_jump_313ed20e99cb : JumpDefect [(1, 11), (13, 14)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- sb/2014/127#par:92b: new heading
theorem par_jump_e43e625b87d4 : JumpDefect [(1, 3), (111, 113)]
    [(2, 3, 111)] := jumpDefect _ _ (by decide +kernel)
-- sb/2014/127#par:93c: new heading
theorem par_jump_690da290c427 : JumpDefect [(1, 3), (114, 123)]
    [(2, 3, 114)] := jumpDefect _ _ (by decide +kernel)
-- sb/2014/85#art:i: number in the line
theorem par_jump_2a61e7288f2b : JumpDefect [(1, 3), (11, 34)]
    [(2, 3, 11)] := jumpDefect _ _ (by decide +kernel)
-- sb/2014/85#art:i: outer and inner list
theorem par_jump_fc5dad7b173a : JumpDefect [(1, 2), (6, 9)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- sb/2014/85#art:i: number in the line
theorem par_jump_0f2c9ab865fb : JumpDefect [(1, 2), (4, 10)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- sb/2015/157#par:134zz: new heading
theorem par_jump_b63530727367 : JumpDefect [(1, 3), (20, 20)]
    [(2, 3, 20)] := jumpDefect _ _ (by decide +kernel)
-- sb/2015/24#art:i: number in the line
theorem par_jump_eaa9af86b7da : JumpDefect [(1, 1), (31, 44)]
    [(0, 1, 31)] := jumpDefect _ _ (by decide +kernel)
-- sb/2015/48#art:i: number in the line (+ 1 more, also read wrongly)
theorem par_jump_8427460ad19a : JumpDefect [(1, 2), (11, 39)]
    [(1, 2, 11)] := jumpDefect _ _ (by decide +kernel)
-- sb/2016/299#par:15b: new heading
theorem par_jump_b837a7dd2298 : JumpDefect [(1, 3), (58, 66)]
    [(2, 3, 58)] := jumpDefect _ _ (by decide +kernel)
-- sb/2016/304#par:129c: outer and inner list
theorem par_jump_b0cd57425060 : JumpDefect [(1, 2), (14, 27)]
    [(1, 2, 14)] := jumpDefect _ _ (by decide +kernel)
-- sb/2017/216#art:2: another series
theorem par_jump_5bdef98435a6 : JumpDefect [(1, 2), (32, 34)]
    [(1, 2, 32)] := jumpDefect _ _ (by decide +kernel)
-- sb/2017/222#par:169t: new heading
theorem par_jump_a6de2d39ebbf : JumpDefect [(1, 3), (218, 229)]
    [(2, 3, 218)] := jumpDefect _ _ (by decide +kernel)
-- sb/2017/26#art:i: outer and inner list
theorem par_jump_4f1815f4ce34 : JumpDefect [(1, 3), (80, 92)]
    [(2, 3, 80)] := jumpDefect _ _ (by decide +kernel)
-- sb/2017/304#par:15: new heading
theorem par_jump_77980a44fa60 : JumpDefect [(1, 3), (20, 21)]
    [(2, 3, 20)] := jumpDefect _ _ (by decide +kernel)
-- sb/2017/78#par:22: new heading
theorem par_jump_557a2d3f9cac : JumpDefect [(1, 2), (7, 17)]
    [(1, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- sb/2017/78#par:58a: new heading
theorem par_jump_354f59c4371e : JumpDefect [(1, 2), (18, 20)]
    [(1, 2, 18)] := jumpDefect _ _ (by decide +kernel)
-- sb/2017/89#par:18c: new heading
theorem par_jump_bb585b303e1c : JumpDefect [(1, 4), (28, 34)]
    [(3, 4, 28)] := jumpDefect _ _ (by decide +kernel)
-- sb/2019/72#art:i: outer and inner list
theorem par_jump_461c3d9d5923 : JumpDefect [(1, 9), (32, 35)]
    [(8, 9, 32)] := jumpDefect _ _ (by decide +kernel)
-- sb/2020/119#par:531: number in the line
theorem par_jump_45be9e44a54d : JumpDefect [(79, 83), (85, 89)]
    [(4, 83, 85)] := jumpDefect _ _ (by decide +kernel)
-- sb/2020/267#par:14: number in the line (+ 1 more, also read wrongly)
theorem par_jump_c0453efbd1cd : JumpDefect [(1, 3), (5, 14)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- sb/2021/329#par:5d: new heading
theorem par_jump_5098ce7cbde8 : JumpDefect [(1, 3), (13, 37)]
    [(2, 3, 13)] := jumpDefect _ _ (by decide +kernel)
-- sb/2021/366#par:24b: new heading
theorem par_jump_c4ed0daf3469 : JumpDefect [(1, 3), (46, 46)]
    [(2, 3, 46)] := jumpDefect _ _ (by decide +kernel)
-- sb/2021/374#art:i: number in the line
theorem par_jump_f000f0865f3d : JumpDefect [(1, 91), (309, 424)]
    [(90, 91, 309)] := jumpDefect _ _ (by decide +kernel)
-- sb/2021/382#par:6c: new heading
theorem par_jump_ee1baa2235bd : JumpDefect [(1, 2), (47, 61)]
    [(1, 2, 47)] := jumpDefect _ _ (by decide +kernel)
-- sb/2022/158#par:67b: another series
theorem par_jump_d4b33fb2d9db : JumpDefect [(1, 6), (96, 120)]
    [(5, 6, 96)] := jumpDefect _ _ (by decide +kernel)
-- sb/2022/96#par:28ab: new heading
theorem par_jump_1bdc27a11d7e : JumpDefect [(1, 3), (9, 41)]
    [(2, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- sb/2023/349#par:24d: new heading
theorem par_jump_88c37156eab8 : JumpDefect [(1, 6), (22, 25)]
    [(5, 6, 22)] := jumpDefect _ _ (by decide +kernel)
-- sb/2023/349#par:16bb: new heading
theorem par_jump_5e2e8e03b5d9 : JumpDefect [(1, 3), (42, 47)]
    [(2, 3, 42)] := jumpDefect _ _ (by decide +kernel)
-- sb/2023/349#par:68c: new heading
theorem par_jump_7acc489de118 : JumpDefect [(1, 3), (93, 99)]
    [(2, 3, 93)] := jumpDefect _ _ (by decide +kernel)
-- sb/2023/349#par:72d: new heading
theorem par_jump_3c57acacfe34 : JumpDefect [(1, 4), (100, 100)]
    [(3, 4, 100)] := jumpDefect _ _ (by decide +kernel)
-- sb/2024/163#art:i: number in the line
theorem par_jump_ee295c9aa55e : JumpDefect [(1, 7), (103, 110)]
    [(6, 7, 103)] := jumpDefect _ _ (by decide +kernel)
-- sb/2024/280#par:9d: new heading
theorem par_jump_cf098fbfbd70 : JumpDefect [(1, 3), (12, 21)]
    [(2, 3, 12)] := jumpDefect _ _ (by decide +kernel)
-- sb/2024/477#par:5f: another series
theorem par_jump_fa5d7317d9a1 : JumpDefect [(1, 2), (13, 25)]
    [(1, 2, 13)] := jumpDefect _ _ (by decide +kernel)
-- sb/2025/314#par:3ab: new heading
theorem par_jump_1af654701af1 : JumpDefect [(1, 4), (18, 27)]
    [(3, 4, 18)] := jumpDefect _ _ (by decide +kernel)
-- sb/2025/52#par:93if: new heading
theorem par_jump_2ddbdf587475 : JumpDefect [(1, 9), (279, 296)]
    [(8, 9, 279)] := jumpDefect _ _ (by decide +kernel)
-- sbms/2001/90#art:83: not an item number
theorem par_jump_e53c0d073afc : JumpDefect [(1, 4), (11, 15), (20, 40), (51, 52), (61, 64), (71, 73), (81, 84), (90, 90)]
    [(3, 4, 11), (8, 15, 20), (29, 40, 51), (31, 52, 61), (35, 64, 71), (38, 73, 81), (42, 84, 90)] := jumpDefect _ _ (by decide +kernel)
-- sbms/2002/26#art:2~3: number in the line
theorem par_jump_d4268e457598 : JumpDefect [(1, 1), (3, 3), (5, 5), (7, 10), (12, 15)]
    [(0, 1, 3), (1, 3, 5), (2, 5, 7), (6, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- sbms/2007/86#art:134: number in the line
theorem par_jump_e522cc358a10 : JumpDefect [(1, 1), (3, 8)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- sbms/2009/111#art:4~8: outer and inner list
theorem par_jump_51384d070df9 : JumpDefect [(1, 2), (13, 53)]
    [(1, 2, 13)] := jumpDefect _ _ (by decide +kernel)
-- sbms/2009/111#art:4~8: outer and inner list
theorem par_jump_e277c5749d1c : JumpDefect [(1, 4), (54, 65)]
    [(3, 4, 54)] := jumpDefect _ _ (by decide +kernel)
-- ul/1949/138#text: outer and inner list
theorem par_jump_7eb4084fc0dc : JumpDefect [(1, 3), (8, 9)]
    [(2, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- sbms/2011/9#text: not an item number
theorem par_jump_10361fc5f105 : JumpDefect [(1, 2), (9, 9), (18, 18)]
    [(1, 2, 9), (2, 9, 18)] := jumpDefect _ _ (by decide +kernel)
-- sbms/2015/46#text: number in the line
theorem par_jump_042ab083b53b : JumpDefect [(1, 3), (18, 18), (31, 31), (39, 39)]
    [(2, 3, 18), (3, 18, 31), (4, 31, 39)] := jumpDefect _ _ (by decide +kernel)
-- sbms/2016/64#art:13a: outer and inner list
theorem par_jump_0ac09950c5f0 : JumpDefect [(1, 2), (14, 15)]
    [(1, 2, 14)] := jumpDefect _ _ (by decide +kernel)
-- sbms/2017/70#text: number in the line
theorem par_jump_24013e3a3f15 : JumpDefect [(1, 17), (19, 22)]
    [(16, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- ul/1945/115#par:2: number in the line
theorem par_jump_172caf5e3605 : JumpDefect [(2, 2), (6, 6)]
    [(0, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- ul/1946/541#text: number in the line
theorem par_jump_52e909fed6ba : JumpDefect [(1, 42), (44, 47)]
    [(41, 42, 44)] := jumpDefect _ _ (by decide +kernel)
-- ul/1948/1254#text: number in the line
theorem par_jump_548fab87a968 : JumpDefect [(1, 14), (16, 55)]
    [(13, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- ul/1948/1476#text: number in the line
theorem par_jump_b04f41a7bb11 : JumpDefect [(1, 40), (42, 121)]
    [(39, 40, 42)] := jumpDefect _ _ (by decide +kernel)
-- ul/1948/1476#text: number in the line
theorem par_jump_5f32d9f4b61f : JumpDefect [(1, 53), (55, 64)]
    [(52, 53, 55)] := jumpDefect _ _ (by decide +kernel)
-- ul/1948/1491#text: number in the line
theorem par_jump_bec893167c28 : JumpDefect [(1, 125), (127, 128)]
    [(124, 125, 127)] := jumpDefect _ _ (by decide +kernel)
-- ul/1948/1768#text: number in the line
theorem par_jump_9141cdbf4e5f : JumpDefect [(1, 8), (10, 11)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- ul/1948/1768#text: number in the line
theorem par_jump_0441354fd300 : JumpDefect [(1, 5), (7, 23)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- ul/1948/1842#text: number in the line
theorem par_jump_bf2739a27854 : JumpDefect [(1, 8), (10, 62)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- ul/1950/184#text: number in the line
theorem par_jump_c714b66791c7 : JumpDefect [(1, 24), (37, 48)]
    [(23, 24, 37)] := jumpDefect _ _ (by decide +kernel)
-- ul/1951/39#par:5: number in the line
theorem par_jump_5437df01e92a : JumpDefect [(1, 3), (5, 15)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- ul/1951/5#par:6: number in the line
theorem par_jump_d382df5beb89 : JumpDefect [(2, 3), (14, 15)]
    [(1, 3, 14)] := jumpDefect _ _ (by decide +kernel)
-- ul/1956/170#text: outer and inner list
theorem par_jump_074e57c6c7e7 : JumpDefect [(1, 1), (23, 28)]
    [(0, 1, 23)] := jumpDefect _ _ (by decide +kernel)
-- ul/1957/5#par:54: number in the line
theorem par_jump_9853ed0b8a4f : JumpDefect [(1, 2), (4, 4), (6, 6)]
    [(1, 2, 4), (2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- ul/1958/104#text: outer and inner list
theorem par_jump_3788d415c90e : JumpDefect [(1, 1), (59, 74)]
    [(0, 1, 59)] := jumpDefect _ _ (by decide +kernel)
-- regulator/ctu/vestnik/2022/11#art:2~2: not an item number
theorem art_repeat_d14ea6330304 : RepeatDefect [(2, 2), (2, 2)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- sb/1938/28#par:4~2: not an item number
theorem art_repeat_f0ef4aab8a8f : RepeatDefect [(4, 4), (4, 4)]
    [(0, 4)] := repeatDefect _ _ (by decide +kernel)
-- sb/1968/n44#par:4~2: not an item number
theorem art_repeat_0a3c5063077b : RepeatDefect [(2, 4), (4, 4)]
    [(2, 4)] := repeatDefect _ _ (by decide +kernel)
-- sb/1972/111#par:15~2: not an item number
theorem art_repeat_a1eb8a1b2058 : RepeatDefect [(15, 15), (15, 15)]
    [(0, 15)] := repeatDefect _ _ (by decide +kernel)
-- sbms/2000/92#art:18~2: not an item number
theorem art_repeat_a058b326f65e : RepeatDefect [(5, 5), (10, 10), (18, 18), (18, 18)]
    [(2, 18)] := repeatDefect _ _ (by decide +kernel)
-- sbms/2007/22#art:5~2: not an item number (+ 1 more, also read wrongly)
theorem art_repeat_2e6cfab73dbd : RepeatDefect [(5, 5), (5, 5)]
    [(0, 5)] := repeatDefect _ _ (by decide +kernel)
-- sbms/2012/93#art:1~2: not an item number
theorem art_repeat_c98aa7b07acb : RepeatDefect [(1, 1), (1, 1), (1, 1), (8, 8), (8, 8), (10, 11), (11, 11), (11, 11), (11, 11), (11, 11)]
    [(0, 1), (1, 1), (3, 8), (6, 11), (7, 11), (8, 11), (9, 11)] := repeatDefect _ _ (by decide +kernel)
-- sbms/2019/25#art:5~2: not an item number
theorem art_repeat_0da39cf3c000 : RepeatDefect [(5, 5), (5, 5), (5, 5)]
    [(0, 5), (1, 5)] := repeatDefect _ _ (by decide +kernel)
-- ul/1945/193#par:6~2: not an item number
theorem art_repeat_61ba71dfdd91 : RepeatDefect [(6, 6), (6, 6)]
    [(0, 6)] := repeatDefect _ _ (by decide +kernel)
-- ul/1945/n1-I#par:3~2: not an item number
theorem art_repeat_9a435933ce4b : RepeatDefect [(3, 3), (3, 3)]
    [(0, 3)] := repeatDefect _ _ (by decide +kernel)
-- ul/1948/519#art:3~2: not an item number
theorem art_repeat_5957fa2ffab6 : RepeatDefect [(3, 3), (3, 4), (8, 8)]
    [(0, 3)] := repeatDefect _ _ (by decide +kernel)

/-! ## Controls: the same checkers refuse a planted fault -/
example : chkRepeat [(2, 2), (2, 2)] [(1, 2)] = false := by decide +kernel
example : chkRepeat [(2, 2), (2, 2)] [] = false := by decide +kernel
example : chkJump [(1, 1), (4, 4)] [(0, 1, 5)] = false := by decide +kernel
example : chkDate 1990 6 30 30 = false := by decide  -- the last day of that month exists

end National.DefCZ
