-- proof-id: pf-f4759f7dd271
import SeqFaults
import DateFaults
/-!
# Portugal: numbered lists and dates that depart from the plain order

14 of the 1151 theorems are the proof of a published error record. The other 1137 were each compared with the held
text of the provision named above them. In 672 the numbers are printed as stated and the law itself explains the
repeat or the gap: a true statement about the printed numbering, not a fault. In 126 they are printed as stated and
the held text does not explain it: every one was read with its surrounding text, and none is claimed
here as an error. 339 are withdrawn: the list had been read wrongly from the text, so the
statement says nothing about the law. The withdrawn and the explained ones were first sorted by rule. Then each was
read once, in the provision named above it, from an extract of the held text at the places concerned, and the full
text was opened where the extract did not settle the matter: 102 of 9,081 over all ten countries changed class. Where
a comment only counts further provisions, those were sorted by rule. In 17 the list was corrected against the text;
the comment says how. Where one theorem stands for several provisions, the comment names one of the strongest class
and counts the others.

A list is written by its runs of consecutive numbers: `[(1, 3), (3, 7)]` is 1, 2, 3, 3, 4, 5, 6, 7. `RepeatDefect`
and `JumpDefect` (lib/SeqFaults.lean) give every place, counted from 0, where a number repeats or numbers are left
out; `NoSuchDate y m d n` (lib/DateFaults.lean) says that month `m` has `n` days. Encoded: the numbers as printed, in
document order; a list may start after its first number when that stands in the heading line. The line above each
names the provision (act#place), except where the text explains nothing. -/
namespace National.DefPT
open SeqFaults DateFaults

/-! ## Carried by a published error record (14)

Each is the proof behind the error record named above it (`errors/`): two items of one list of the law bear the same
number, or a printed date does not exist. -/
-- error record d8aead2fa7b95820f8657cf1cc4c: legislacao/decreto-lei/1948/36xxx/36793#text
theorem date_1951_9_31 : NoSuchDate 1951 9 31 30 := noSuchDate (by decide)
-- error record r:4ec6fac1194327655c9b446ac9151894: legislacao/decreto-lei/1980/460#pre
theorem date_1926_6_31 : NoSuchDate 1926 6 31 30 := noSuchDate (by decide)
-- error record 19eefccad0f981537f4b8a1d809d: legislacao/decreto-lei/1982/39#text
theorem date_1982_6_31 : NoSuchDate 1982 6 31 30 := noSuchDate (by decide)
-- error record r:3ef17b3eaa9f3386aff47404e9af00b6: legislacao/decreto-lei/1985/424#pre
theorem date_1931_6_31 : NoSuchDate 1931 6 31 30 := noSuchDate (by decide)
-- error record f8d4cae63413aafd466cbd273f4b: legislacao/decreto-lei/1985/458#ann:ii
theorem date_1985_9_31 : NoSuchDate 1985 9 31 30 := noSuchDate (by decide)
-- error record 36efc8bcc169bff564ba3dd473f0: legislacao/decreto-lei/2003/72-h#art:14
theorem date_2004_6_31 : NoSuchDate 2004 6 31 30 := noSuchDate (by decide)
-- error record 7c8a5369e6bfa41fecd5d2d2ab8a: legislacao/decreto-lei/2007/206#art:4
theorem date_2007_6_31 : NoSuchDate 2007 6 31 30 := noSuchDate (by decide)
-- error record r:029016aebc20c12605aa87877de0d854: legislacao/despacho-normativo/1977/203#text
theorem date_1975_9_31 : NoSuchDate 1975 9 31 30 := noSuchDate (by decide)
-- error record 47ffafe8a564717a8c9128e42555: legislacao/parecer/pgr/1973/31-1973#parecer
theorem date_1945_6_31 : NoSuchDate 1945 6 31 30 := noSuchDate (by decide)
-- error record bbea0ee39288bc0e636fdc4df401: legislacao/parecer/pgr/2002/142-2001#parecer
theorem date_1995_11_31 : NoSuchDate 1995 11 31 30 := noSuchDate (by decide)
-- error record bbea0ee39288bc0e636fdc4df401: legislacao/parecer/pgr/2002/142-2001#parecer
theorem date_1994_11_31 : NoSuchDate 1994 11 31 30 := noSuchDate (by decide)
-- error record r:091a9a98a93a587505cffbf3b5ccc428: legislacao/resolucao/1982/170#text
theorem date_1982_9_31 : NoSuchDate 1982 9 31 30 := noSuchDate (by decide)
-- legislacao/decreto/1963/45xxx/45205#ann:6~2 (and 2 more)
-- error record r:09b7e1f8ee3ea5075f78203d3559f7d0: legislacao/decreto/1963/45xxx/45205#ann:6~2
theorem date_1961_4_31 : NoSuchDate 1961 4 31 30 := noSuchDate (by decide)
-- codigos/codigo-do-irc#art:15 (and 56 more)
-- error record 2f0d96c1cc159b2c08bc9f356980: legislacao/decreto/1972/171#art:11
theorem par_repeat_654c974c9054 : RepeatDefect [(1, 2), (2, 2)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)

/-! ## Printed twice, and not explained by the text (33)

The number stands twice in one list or in two articles in a row, and nothing in the held text explains it. All were
read in place. No error is
claimed, and the provisions are not named. -/
theorem par_repeat_d3365dd661cf : RepeatDefect [(2, 2), (2, 2)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_11be02242d9a : RepeatDefect [(1, 1), (3, 3), (3, 7)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_04f7a13d95dd : RepeatDefect [(1, 2), (2, 4)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_27f0d7db0da6 : RepeatDefect [(1, 3), (3, 14)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_c831fcd793b1 : RepeatDefect [(2, 2), (2, 2), (4, 7)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_4457264cf06f : RepeatDefect [(1, 2), (2, 2)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_c68104b0177f : RepeatDefect [(1, 1), (3, 3), (3, 3)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_ccb8c3e4e7c2 : RepeatDefect [(1, 3), (5, 9), (11, 12), (14, 16), (16, 16)]
    [(12, 16)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_142ead5b07f4 : RepeatDefect [(1, 8), (10, 10), (12, 13), (16, 19), (21, 24), (26, 26), (26, 26), (28, 28), (30, 31), (33, 45)]
    [(19, 26)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_4f595ff496ea : RepeatDefect [(2, 3), (3, 3)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_906795133153 : RepeatDefect [(1, 7), (9, 10), (13, 13), (15, 21), (21, 21)]
    [(16, 21)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_05fb37e6812e : RepeatDefect [(1, 4), (4, 4)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_5936fecd28fd : RepeatDefect [(1, 2), (4, 5), (5, 6)]
    [(3, 5)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_9b5a9a2f9315 : RepeatDefect [(1, 19), (21, 25), (25, 25)]
    [(23, 25)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_3973c888665a : RepeatDefect [(1, 2), (2, 5)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_b1b0ef0b30bd : RepeatDefect [(1, 24), (24, 24)]
    [(23, 24)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_11bf9cef87b4 : RepeatDefect [(1, 4), (4, 10)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_765074a5e14b : RepeatDefect [(1, 15), (15, 16)]
    [(14, 15)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_1955bfe4190b : RepeatDefect [(1, 64), (64, 64)]
    [(63, 64)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_0fbd0813c68f : RepeatDefect [(1, 3), (3, 9)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_c72eb1694808 : RepeatDefect [(1, 17), (19, 19), (19, 20)]
    [(17, 19)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_1cce4d596631 : RepeatDefect [(2, 2), (2, 5)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_5ba1174096b2 : RepeatDefect [(1, 2), (2, 2), (4, 5)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_b7b1d24733d0 : RepeatDefect [(1, 3), (5, 6), (6, 6)]
    [(4, 6)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_1f6cd872e5a3 : RepeatDefect [(1, 5), (5, 5), (7, 9)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_d279f6d25d6f : RepeatDefect [(1, 57), (59, 63), (63, 80)]
    [(61, 63)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_24f1bc55dee2 : RepeatDefect [(1, 60), (62, 62), (62, 80)]
    [(60, 62)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_b26b3f671a4e : RepeatDefect [(1, 2), (2, 2), (4, 6)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_c55ed1907efc : RepeatDefect [(1, 4), (4, 4)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_760aee6fc257 : RepeatDefect [(1, 8), (8, 10)]
    [(7, 8)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_bbdfd2dc4323 : RepeatDefect [(6, 7), (16, 16), (19, 19), (25, 25), (25, 25), (27, 27), (29, 30), (34, 34), (36, 36), (38, 38), (40, 40), (50, 54), (57, 58), (58, 61), (63, 63), (70, 70), (70, 70), (76, 76), (86, 86), (89, 91), (95, 95), (107, 107), (113, 113), (115, 115), (137, 137), (143, 143)]
    [(4, 25), (19, 58), (25, 70)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_09ce61371ad5 : RepeatDefect [(1, 1), (3, 3), (3, 5)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_6d9f51e820d7 : RepeatDefect [(1, 6), (6, 7)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)

/-! ## Numbers left out, and not explained by the text (69)

The numbers are printed as stated and the held text does not say why some are missing. All were read in place. Mostly
the held text is the law as in force, or a translation, where a repealed item can vanish without a mark; the held
copy may also have lost a line. No error is claimed,
and the provisions are not named. -/
theorem par_jump_594ce4a888d3 : JumpDefect [(1, 2), (4, 4)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_e111e03417b5 : JumpDefect [(1, 3), (6, 6)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_d40430729c70 : JumpDefect [(1, 1), (3, 3)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_3e8454915ed0 : JumpDefect [(1, 1), (5, 5)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_9fbde5af7d1a : JumpDefect [(1, 1), (3, 4)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_4fbb504dc79d : JumpDefect [(1, 1), (4, 4)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_f1af194dc4d8 : JumpDefect [(1, 1), (8, 8)]
    [(0, 1, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_0eb45ed665af : JumpDefect [(2, 2), (5, 5)]
    [(0, 2, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_49857c26de8b : JumpDefect [(5, 5), (9, 9)]
    [(0, 5, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_1eab19c69b1d : JumpDefect [(1, 1), (7, 7)]
    [(0, 1, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_fd0fbf686c8f : JumpDefect [(6, 6), (8, 8)]
    [(0, 6, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_403d447e5078 : JumpDefect [(42, 42), (44, 44), (48, 50), (54, 58)]
    [(0, 42, 44), (1, 44, 48), (4, 50, 54)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_8a8f3fd4d023 : JumpDefect [(1, 1), (3, 6)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_3f4eafdcc92c : JumpDefect [(1, 3), (5, 6)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_45d7891cbf08 : JumpDefect [(2, 2), (4, 4)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_ab0136b09fff : JumpDefect [(1, 4), (6, 8)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_0aeff286f091 : JumpDefect [(6, 6), (9, 9)]
    [(0, 6, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_fa87ec31fee9 : JumpDefect [(1, 4), (6, 6)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_fff4aac3340d : JumpDefect [(1, 2), (5, 5)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_9d763c95e3aa : JumpDefect [(1, 6), (8, 9), (11, 11)]
    [(5, 6, 8), (7, 9, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_652cb348dc37 : JumpDefect [(7, 7), (9, 9)]
    [(0, 7, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_210e1239fb8c : JumpDefect [(1, 1), (3, 7)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_dcaf830ef0b5 : JumpDefect [(1, 2), (4, 6)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_11a5c5ecd37f : JumpDefect [(1, 2), (4, 5)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_9cdd47bccdca : JumpDefect [(1, 1), (5, 5), (7, 7)]
    [(0, 1, 5), (1, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_782a0ebfba28 : JumpDefect [(1, 8), (10, 10)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_09de3157917a : JumpDefect [(1, 8), (10, 15)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_7b294471e553 : JumpDefect [(1, 3), (5, 8)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_9b4c1d41028b : JumpDefect [(1, 9), (11, 12)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_707e36ba3c47 : JumpDefect [(1, 1), (4, 5)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_88b37d05b7bc : JumpDefect [(2, 7), (9, 9)]
    [(5, 7, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_40a4eb434ea9 : JumpDefect [(1, 17), (19, 94)]
    [(16, 17, 19)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_ee42878fc9b5 : JumpDefect [(14, 14), (43, 43), (115, 115)]
    [(0, 14, 43), (1, 43, 115)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_f6074e13f7df : JumpDefect [(90, 90), (103, 103)]
    [(0, 90, 103)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_493ede03002c : JumpDefect [(3, 3), (5, 5)]
    [(0, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_e522cc358a10 : JumpDefect [(1, 1), (3, 8)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_a0987096e29d : JumpDefect [(1, 1), (6, 8)]
    [(0, 1, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_cc1752014729 : JumpDefect [(3, 3), (7, 7)]
    [(0, 3, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_7f808b8d247e : JumpDefect [(1, 4), (6, 11)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_172caf5e3605 : JumpDefect [(2, 2), (6, 6)]
    [(0, 2, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_ef4fa7b9c972 : JumpDefect [(2, 3), (5, 5)]
    [(1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_f5d665863c94 : JumpDefect [(1, 5), (12, 13)]
    [(4, 5, 12)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_446f955e7f61 : JumpDefect [(4, 4), (6, 6)]
    [(0, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_bfe000c5cbbb : JumpDefect [(1, 5), (7, 7)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_c462e80a8967 : JumpDefect [(4, 15), (17, 20)]
    [(11, 15, 17)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_2265311e72ac : JumpDefect [(1, 25), (28, 34)]
    [(24, 25, 28)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_efa88a40e3bf : JumpDefect [(1, 12), (14, 29)]
    [(11, 12, 14)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_857a3ceab22d : JumpDefect [(1, 5), (7, 48)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_34371ea6235c : JumpDefect [(1, 3), (5, 7)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_cd8b92fd1986 : JumpDefect [(1, 101), (103, 119)]
    [(100, 101, 103)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_d0205c55b240 : JumpDefect [(1, 66), (68, 95)]
    [(65, 66, 68)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_facfdeaec741 : JumpDefect [(1, 10), (12, 12)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_96e77e1fa735 : JumpDefect [(1, 32), (34, 109)]
    [(31, 32, 34)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_4a0e300b5695 : JumpDefect [(1, 9), (11, 16)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_1da29c67f0fe : JumpDefect [(1, 2), (10, 10)]
    [(1, 2, 10)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_38287b7a934a : JumpDefect [(1, 9), (11, 14)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_6c6e45e6b04e : JumpDefect [(1, 4), (14, 14)]
    [(3, 4, 14)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_dc89c565f8eb : JumpDefect [(14, 16), (25, 28), (32, 32)]
    [(2, 16, 25), (6, 28, 32)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_645395259a18 : JumpDefect [(1, 86), (88, 148)]
    [(85, 86, 88)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_cb789b9fba1c : JumpDefect [(4, 4), (22, 22), (73, 73)]
    [(0, 4, 22), (1, 22, 73)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_318ebb3378b6 : JumpDefect [(1, 63), (66, 124)]
    [(62, 63, 66)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_c6dec96d469d : JumpDefect [(1, 5), (7, 24)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_bca542f68ad5 : JumpDefect [(3, 3), (17, 17), (19, 19)]
    [(0, 3, 17), (1, 17, 19)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_635adc0cd1a8 : JumpDefect [(16, 16), (18, 20), (22, 23)]
    [(0, 16, 18), (3, 20, 22)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_24007c6faf8a : JumpDefect [(1, 76), (78, 87), (89, 222)]
    [(75, 76, 78), (85, 87, 89)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_06479cd64d0b : JumpDefect [(1, 5), (7, 8)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_a9a2130dfef4 : JumpDefect [(1, 38), (40, 45)]
    [(37, 38, 40)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_87b261b8b4f6 : JumpDefect [(1, 13), (20, 21), (23, 30)]
    [(12, 13, 20), (14, 21, 23)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_923caac27476 : JumpDefect [(1, 1), (4, 6)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)

/-! ## Printed as stated, and explained by the law (671)

True statements about the printed numbering, not faults. Repealed or reserved item: the text says so in place of the
item. Amending text: only the changed items are printed, or the new text is quoted beside the old. Suffix or variant:
5bis, 5a or 5/1 follows 5, or two alternatives share a number. Annex and second text: each has its own numbering.
Versions: the wordings for two regions, dates or languages follow each other. Budget headings: only the headings that
receive money are listed. -/
-- legislacao/decreto-lei/1970/331#art:1~2: second text, amending text (+ 9 more, 1 read wrongly)
theorem art_repeat_074b75db8e11 : RepeatDefect [(1, 1), (1, 2), (2, 2)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1976/894#art:1~2: second text, amending text
theorem art_repeat_15c80fd7698d : RepeatDefect [(1, 1), (1, 2), (2, 7)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1977/201#text: amending text (+ 16 read wrongly)
theorem par_repeat_262e8db2315c : RepeatDefect [(1, 2), (2, 3)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1968/234950#text: amending text (+ 1 more, 1 read wrongly)
theorem par_repeat_381bde5a6aee : RepeatDefect [(9, 9), (9, 9)]
    [(0, 9)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1973/683593#text: amending text (+ 2 more, 5 read wrongly)
theorem par_repeat_096dbc166121 : RepeatDefect [(4, 4), (4, 4)]
    [(0, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1966/490465#text: amending text
theorem par_repeat_b796642f1991 : RepeatDefect [(10, 10), (10, 10)]
    [(0, 10)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/rectificacao/1970/229148#art:661~2: amending text (+ 3 read wrongly)
theorem par_repeat_499e81da9ee1 : RepeatDefect [(5, 5), (5, 5)]
    [(0, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1970/275382#text: amending text (+ 2 more, 2 read wrongly)
theorem par_repeat_3b23f278c704 : RepeatDefect [(3, 3), (3, 3)]
    [(0, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1971/445503#text: amending text
theorem par_repeat_2995457af7e7 : RepeatDefect [(16, 16), (16, 16)]
    [(0, 16)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1971/445889#text: amending text
theorem par_repeat_f646d0cb1147 : RepeatDefect [(20, 20), (20, 20)]
    [(0, 20)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1971/445910#text: amending text (+ 1 more)
theorem par_repeat_fe76479c07a0 : RepeatDefect [(6, 6), (6, 6)]
    [(0, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/rectificacao/1968/272871#text: amending text (+ 2 read wrongly)
theorem par_repeat_10dd700a0e4a : RepeatDefect [(7, 7), (7, 7)]
    [(0, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1976/408155#text: amending text
theorem par_repeat_0786f9f85fde : RepeatDefect [(8, 8), (8, 8)]
    [(0, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1976/426969#text: amending text
theorem par_repeat_931608f9f589 : RepeatDefect [(69, 69), (69, 69)]
    [(0, 69)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1976/430204#text: amending text
theorem par_repeat_9e8b7866f5f0 : RepeatDefect [(15, 15), (15, 15)]
    [(0, 15)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1976/430240#text: amending text
theorem par_repeat_bb41ce3702d1 : RepeatDefect [(13, 13), (13, 13)]
    [(0, 13)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1977/250067#text: amending text
theorem par_repeat_5124a29be59a : RepeatDefect [(11, 11), (11, 11)]
    [(0, 11)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/rectificacao/1961/181600#text: amending text
theorem par_repeat_d70fd74c5cd9 : RepeatDefect [(30, 30), (30, 30)]
    [(0, 30)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/rectificacao/1962/519025#art:48~2: amending text
theorem par_repeat_357183fd797a : RepeatDefect [(13, 13), (15, 16), (16, 16)]
    [(2, 16)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/rectificacao/1965/292756#text: amending text
theorem par_repeat_bf750bb9bb4a : RepeatDefect [(17, 17), (17, 18)]
    [(0, 17)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/rectificacao/1965/511020#text: amending text
theorem par_repeat_e1cd84aadf12 : RepeatDefect [(87, 87), (87, 87)]
    [(0, 87)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1973/498#text: budget headings (+ 1 read wrongly)
theorem par_jump_cf6fbab61269 : JumpDefect [(8, 9), (11, 12)]
    [(1, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/aviso/1977/252826#text: amending text (+ 1 more, 3 read wrongly)
theorem par_jump_653c1059dd8d : JumpDefect [(1, 2), (7, 8)]
    [(1, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1964/20xxx/20936#art:6: budget headings (+ 19 read wrongly)
theorem par_jump_e231e0bcf29f : JumpDefect [(1, 3), (5, 5)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1972/229#text: budget headings (+ 1 read wrongly)
theorem par_jump_7e50a2b73796 : JumpDefect [(3, 3), (5, 5), (8, 8)]
    [(0, 3, 5), (1, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1960/515031#text: budget headings; list corrected: cut where another list begins
theorem par_jump_4ffa150fca09 : JumpDefect [(2, 2), (7, 7)]
    [(0, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1962/155830#text: budget headings
theorem par_jump_ace36eee6557 : JumpDefect [(9, 11), (13, 13), (18, 18)]
    [(2, 11, 13), (3, 13, 18)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1962/156378#text: budget headings
theorem par_jump_9acc98393a9c : JumpDefect [(1, 1), (3, 3), (7, 7)]
    [(0, 1, 3), (1, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1962/164616#art:2: budget headings (+ 6 read wrongly)
theorem par_jump_cbd578eb87ee : JumpDefect [(2, 2), (8, 8)]
    [(0, 2, 8)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1962/164616#art:11: budget headings
theorem par_jump_b58cf87314ed : JumpDefect [(1, 1), (6, 7), (9, 9)]
    [(0, 1, 6), (2, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1964/577536#art:24: amending text; list corrected: numbers printed inside a line put back (+
--   1 read wrongly)
theorem par_jump_20c6bc129b94 : JumpDefect [(1, 1), (3, 6)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1964/582473#text: budget headings
theorem par_jump_8c77a0aa31e9 : JumpDefect [(2, 2), (4, 4), (6, 6), (16, 16), (25, 25)]
    [(0, 2, 4), (1, 4, 6), (2, 6, 16), (3, 16, 25)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1969/24xxx/24487#text: budget headings (+ 2 read wrongly)
theorem par_jump_d57ca07f2a38 : JumpDefect [(8, 8), (10, 10)]
    [(0, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1971/322#text: budget headings (+ 1 more, 3 read wrongly)
theorem par_jump_5a9aa3b29472 : JumpDefect [(8, 8), (11, 11)]
    [(0, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1968/261959#text: budget headings; list corrected: cut where another list begins
theorem par_jump_60af2b2a68df : JumpDefect [(5, 5), (8, 8), (13, 13)]
    [(0, 5, 8), (1, 8, 13)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1968/261959#text: budget headings; list corrected: cut where another list begins
theorem par_jump_aac8cef3ceac : JumpDefect [(3, 3), (12, 12)]
    [(0, 3, 12)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1969/216135#art:41: budget headings (+ 19 read wrongly)
theorem par_jump_28f72ea92531 : JumpDefect [(1, 2), (6, 6)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1971/558#text: budget headings (+ 3 read wrongly)
theorem par_jump_fa7d4348fcf9 : JumpDefect [(1, 1), (3, 3), (5, 5)]
    [(0, 1, 3), (1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1973/411988#text: budget headings
theorem par_jump_7d0d0b8377f7 : JumpDefect [(1, 1), (38, 38)]
    [(0, 1, 38)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1991/188#text: amending text
theorem par_jump_944e0fde8450 : JumpDefect [(9, 9), (19, 19)]
    [(0, 9, 19)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1991/53#text: amending text
theorem par_jump_baf9c9968776 : JumpDefect [(1, 1), (44, 44)]
    [(0, 1, 44)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1967/22xxx/22938#text: budget headings (+ 4 read wrongly)
theorem par_jump_03f84991956e : JumpDefect [(1, 1), (6, 6)]
    [(0, 1, 6)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1961/18xxx/18566#art:1459: budget headings (+ 2 more, 8 read wrongly)
theorem par_jump_85edfe27704c : JumpDefect [(1, 1), (3, 5)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/lei-constitucional/1982/1#art:145~2: amending text (+ 8 read wrongly)
theorem par_jump_4cc0632a44cb : JumpDefect [(2, 2), (4, 5)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1969/24xxx/24269#text: budget headings (+ 1 read wrongly)
theorem par_jump_2f1f2ee9cd48 : JumpDefect [(1, 1), (4, 7)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1970/237#art:7: repealed or reserved item
theorem par_jump_9b961d3d9ea6 : JumpDefect [(30, 30), (36, 36)]
    [(0, 30, 36)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1970/653#art:14: repealed or reserved item
theorem par_jump_4e8b780012e1 : JumpDefect [(6, 6), (13, 13), (30, 30)]
    [(0, 6, 13), (1, 13, 30)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1970/653#art:15: budget headings
theorem par_jump_2a731c7a3e8d : JumpDefect [(1, 4), (10, 10)]
    [(3, 4, 10)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1972/331#art:66: repealed or reserved item (+ 1 more)
theorem par_jump_e14cb77d534a : JumpDefect [(4, 4), (7, 7)]
    [(0, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1975/300#art:2: repealed or reserved item
theorem par_jump_a3eedc7c4e7d : JumpDefect [(1, 2), (7, 10)]
    [(1, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1975/329-a#art:42: repealed or reserved item (+ 1 more)
theorem par_jump_4ac6ba1ed645 : JumpDefect [(10, 10), (12, 12)]
    [(0, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1976/480#art:2: repealed or reserved item
theorem par_jump_e24c0af00727 : JumpDefect [(15, 15), (19, 19), (22, 22), (30, 30)]
    [(0, 15, 19), (1, 19, 22), (2, 22, 30)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1976/480#art:3: amending text
theorem par_jump_4f34a66a8bce : JumpDefect [(2, 2), (7, 10)]
    [(0, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1976/480#art:4: repealed or reserved item
theorem par_jump_eb276dcd2ebf : JumpDefect [(7, 7), (19, 19), (24, 24)]
    [(0, 7, 19), (1, 19, 24)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1977/91#art:66: repealed or reserved item
theorem par_jump_b26bf1172afc : JumpDefect [(7, 7), (10, 10), (13, 13)]
    [(0, 7, 10), (1, 10, 13)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1968/23xxx/23764#text: budget headings (+ 2 read wrongly)
theorem par_jump_6f4f615b8abe : JumpDefect [(1, 3), (5, 10)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1981/76#art:97: repealed or reserved item
theorem par_jump_20194855af84 : JumpDefect [(5, 6), (8, 8)]
    [(1, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1995/194#art:3~3: amending text
theorem par_jump_2d43e5706c8e : JumpDefect [(3, 3), (5, 5), (11, 11)]
    [(0, 3, 5), (1, 5, 11)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto/1960/43xxx/43319#art:12: suffix or variant
theorem par_jump_13be4194fb50 : JumpDefect [(9, 9), (20, 21), (28, 28)]
    [(0, 9, 20), (2, 21, 28)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto/1967/47xxx/47519#art:1~2: repealed or reserved item
theorem par_jump_6ca80f060c6c : JumpDefect [(12, 12), (19, 19), (22, 22)]
    [(0, 12, 19), (1, 19, 22)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto/1968/48xxx/48803#art:18: amending text, repealed or reserved item
theorem par_jump_69c20242fa3a : JumpDefect [(1, 1), (3, 4), (9, 9)]
    [(0, 1, 3), (2, 4, 9)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto/1972/589#art:341: budget headings
theorem par_jump_0085132c591c : JumpDefect [(4, 4), (10, 11)]
    [(0, 4, 10)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto/1973/185#art:3: budget headings
theorem par_jump_de08d13d708d : JumpDefect [(52, 52), (54, 54)]
    [(0, 52, 54)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto/1973/419#art:14: repealed or reserved item
theorem par_jump_555a595ee0ed : JumpDefect [(1, 1), (3, 3), (8, 8)]
    [(0, 1, 3), (1, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto/1973/419#art:47: repealed or reserved item
theorem par_jump_5b5bd97f9feb : JumpDefect [(7, 7), (12, 12)]
    [(0, 7, 12)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto/1974/254#art:3: budget headings
theorem par_jump_8bb8f283476e : JumpDefect [(41, 41), (44, 44)]
    [(0, 41, 44)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto/1974/356#art:3: budget headings
theorem par_jump_2a37d0f2ac30 : JumpDefect [(40, 40), (43, 43)]
    [(0, 40, 43)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto/1976/834#art:38: repealed or reserved item
theorem par_jump_f9fa3acfe7af : JumpDefect [(5, 5), (17, 17)]
    [(0, 5, 17)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/despacho/1970/148829#art:4~2: budget headings (+ 1 more)
theorem par_jump_9f8b48fbcb11 : JumpDefect [(2, 2), (5, 5), (7, 7)]
    [(0, 2, 5), (1, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/lei-constitucional/1982/1#art:140~2: amending text (+ 1 read wrongly)
theorem par_jump_f636c599a572 : JumpDefect [(2, 2), (4, 6)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/lei-constitucional/1989/1#art:20: amending text; list corrected: numbers printed inside a line put back
theorem par_jump_9853ed0b8a4f : JumpDefect [(1, 4), (6, 6)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/lei-constitucional/1989/1#art:115: amending text; list corrected: cut where another list begins
theorem par_jump_b798ce7c60a7 : JumpDefect [(3, 3), (5, 8)]
    [(0, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/lei/1970/5#art:3: amending text (+ 1 read wrongly)
theorem par_jump_346bdc447cfb : JumpDefect [(1, 3), (9, 9)]
    [(2, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1965/21xxx/21482#text: budget headings (+ 2 read wrongly)
theorem par_jump_e0c9acad7a1b : JumpDefect [(2, 3), (5, 6)]
    [(1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1960/17xxx/17973#art:1418~3: budget headings (+ 1 more)
theorem par_jump_6a52e09d312d : JumpDefect [(2, 2), (5, 6)]
    [(0, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1962/18xxx/18999#text: repealed or reserved item
theorem par_jump_722a9d8702a1 : JumpDefect [(3, 4), (8, 8)]
    [(1, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1962/19xxx/19269#text: budget headings; list corrected: cut where another list begins
theorem par_jump_14008342da70 : JumpDefect [(1, 1), (4, 4)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1967/22xxx/22712#text: budget headings; list corrected: cut where another list begins (+ 1
--   read wrongly)
theorem par_jump_e7edd75ebbf1 : JumpDefect [(5, 6), (9, 9)]
    [(1, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1968/23xxx/23718#art:76: repealed or reserved item
theorem par_jump_98fd373e0309 : JumpDefect [(10, 11), (13, 13)]
    [(1, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1968/23xxx/23764#text: budget headings (+ 6 read wrongly)
theorem par_jump_c7155816d938 : JumpDefect [(1, 3), (8, 8)]
    [(2, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1969/23xxx/23919#text: budget headings (+ 1 more)
theorem par_jump_71047b30a4ff : JumpDefect [(1, 1), (4, 4), (6, 6), (8, 9)]
    [(0, 1, 4), (1, 4, 6), (2, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1969/24xxx/24369#text: budget headings
theorem par_jump_a51b41e27c4e : JumpDefect [(1, 1), (6, 6), (8, 10), (12, 12)]
    [(0, 1, 6), (1, 6, 8), (4, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1969/24xxx/24390#text: budget headings; list corrected: cut where another list begins
theorem par_jump_902a7fa45ec0 : JumpDefect [(3, 3), (5, 5), (7, 7)]
    [(0, 3, 5), (1, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1970/119#art:68: repealed or reserved item
theorem par_jump_d2207b174b9b : JumpDefect [(2, 3), (6, 7)]
    [(1, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1970/271#text: budget headings
theorem par_jump_87df79b89214 : JumpDefect [(1, 2), (4, 5), (8, 12)]
    [(1, 2, 4), (3, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1970/321#text: budget headings
theorem par_jump_2c5bc48f7cb6 : JumpDefect [(1, 1), (4, 8)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1970/577#text: budget headings
theorem par_jump_061aba38e597 : JumpDefect [(1, 2), (4, 11)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1970/579#text: budget headings
theorem par_jump_15e511a41074 : JumpDefect [(1, 1), (3, 3), (5, 6), (8, 10), (12, 12)]
    [(0, 1, 3), (1, 3, 5), (3, 6, 8), (6, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1971/288#text: budget headings
theorem par_jump_b397ac34024b : JumpDefect [(1, 2), (5, 5), (8, 12)]
    [(1, 2, 5), (2, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1971/289#text: budget headings
theorem par_jump_18f9a7072fe2 : JumpDefect [(5, 5), (10, 12)]
    [(0, 5, 10)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1971/311#text: budget headings
theorem par_jump_6f39837a5f57 : JumpDefect [(1, 1), (3, 3), (5, 5), (7, 9)]
    [(0, 1, 3), (1, 3, 5), (2, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1971/365#text: budget headings (+ 1 more)
theorem par_jump_684f2a20f2ef : JumpDefect [(1, 5), (7, 7), (9, 11)]
    [(4, 5, 7), (5, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1971/377#text: budget headings
theorem par_jump_5cce0db20734 : JumpDefect [(5, 5), (8, 8)]
    [(0, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1971/436#text: budget headings
theorem par_jump_ba7d2016cdfd : JumpDefect [(1, 1), (3, 3), (5, 5), (8, 10), (12, 12)]
    [(0, 1, 3), (1, 3, 5), (2, 5, 8), (5, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1971/502#text: budget headings (+ 1 more)
theorem par_jump_afb749fd1c91 : JumpDefect [(1, 1), (3, 3), (5, 12)]
    [(0, 1, 3), (1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1971/558#text: budget headings (+ 1 read wrongly)
theorem par_jump_d83686236d16 : JumpDefect [(1, 1), (8, 8), (10, 10)]
    [(0, 1, 8), (1, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1971/596#text: repealed or reserved item
theorem par_jump_92f4863c8f42 : JumpDefect [(6, 6), (8, 8), (10, 14), (17, 18)]
    [(0, 6, 8), (1, 8, 10), (6, 14, 17)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1971/700#art:4~2: budget headings
theorem par_jump_8ce190740dba : JumpDefect [(2, 2), (11, 11), (13, 13)]
    [(0, 2, 11), (1, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1971/700#art:8: budget headings
theorem par_jump_cbad1aee9167 : JumpDefect [(1, 1), (4, 4), (6, 8)]
    [(0, 1, 4), (1, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1971/700#art:14: budget headings
theorem par_jump_0ffb20301766 : JumpDefect [(1, 1), (4, 4), (6, 6)]
    [(0, 1, 4), (1, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1972/230#text: budget headings
theorem par_jump_b93cfa126851 : JumpDefect [(1, 1), (3, 4), (7, 7), (9, 11)]
    [(0, 1, 3), (2, 4, 7), (3, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1972/245#text: budget headings
theorem par_jump_6b1b2eb3dc5d : JumpDefect [(1, 1), (5, 6), (8, 8), (10, 12)]
    [(0, 1, 5), (2, 6, 8), (3, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1972/334#text: budget headings
theorem par_jump_e1fda1893860 : JumpDefect [(1, 1), (3, 3), (6, 8), (10, 10), (12, 12)]
    [(0, 1, 3), (1, 3, 6), (4, 8, 10), (5, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1972/354#text: budget headings
theorem par_jump_5880be2f7bc1 : JumpDefect [(1, 1), (3, 5), (7, 9)]
    [(0, 1, 3), (3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1972/37#text: budget headings
theorem par_jump_492b0f3961d9 : JumpDefect [(2, 2), (4, 4), (6, 6), (8, 10)]
    [(0, 2, 4), (1, 4, 6), (2, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1972/370#text: budget headings
theorem par_jump_07c8dde4af06 : JumpDefect [(4, 4), (7, 7), (9, 9)]
    [(0, 4, 7), (1, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1972/422#text: budget headings (+ 2 more)
theorem par_jump_511a61903f40 : JumpDefect [(5, 5), (7, 7)]
    [(0, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1972/465#text: budget headings
theorem par_jump_e07c01b06b40 : JumpDefect [(1, 1), (4, 5), (7, 9), (11, 11)]
    [(0, 1, 4), (2, 5, 7), (5, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1972/637#text: budget headings
theorem par_jump_1a8dd0067326 : JumpDefect [(1, 1), (5, 5), (8, 10)]
    [(0, 1, 5), (1, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1972/71#text: amending text
theorem par_jump_c33c2d5dfd6d : JumpDefect [(17, 17), (29, 29), (39, 39), (49, 49), (59, 59), (70, 70), (86, 86)]
    [(0, 17, 29), (1, 29, 39), (2, 39, 49), (3, 49, 59), (4, 59, 70), (5, 70, 86)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1972/803#art:1: repealed or reserved item
theorem par_jump_916e79305e58 : JumpDefect [(4, 4), (6, 7)]
    [(0, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1973/244#text: budget headings
theorem par_jump_8dfd23763586 : JumpDefect [(4, 4), (7, 7), (9, 10)]
    [(0, 4, 7), (1, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1973/300#text: budget headings
theorem par_jump_43858b6dfd9e : JumpDefect [(1, 1), (3, 5), (7, 7), (9, 11)]
    [(0, 1, 3), (3, 5, 7), (4, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1973/333#text: budget headings
theorem par_jump_1cd205594890 : JumpDefect [(8, 8), (12, 12)]
    [(0, 8, 12)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1973/333#text: budget headings
theorem par_jump_961cce8ad601 : JumpDefect [(1, 1), (5, 6), (8, 11)]
    [(0, 1, 5), (2, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1973/346#text: budget headings
theorem par_jump_8f7e027c882e : JumpDefect [(1, 1), (5, 6), (8, 12)]
    [(0, 1, 5), (2, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1973/354#text: budget headings
theorem par_jump_a8a4915c1165 : JumpDefect [(1, 4), (7, 7), (9, 11)]
    [(3, 4, 7), (4, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1973/375#text: budget headings (+ 1 more)
theorem par_jump_913eb843b09a : JumpDefect [(1, 1), (3, 4), (7, 9), (11, 11)]
    [(0, 1, 3), (2, 4, 7), (5, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1973/462#text: budget headings
theorem par_jump_b3efe10eca44 : JumpDefect [(1, 1), (3, 9)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1973/633#text: budget headings
theorem par_jump_4b5a0515c7af : JumpDefect [(1, 9), (11, 11)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1973/726#text: budget headings
theorem par_jump_6be7f5e6d30a : JumpDefect [(2, 2), (4, 5), (9, 10)]
    [(0, 2, 4), (2, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1973/913#text: budget headings
theorem par_jump_d47b544c588f : JumpDefect [(1, 1), (5, 5), (12, 12)]
    [(0, 1, 5), (1, 5, 12)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1973/913#text: budget headings; list corrected: cut where another list begins
theorem par_jump_3da94d17c802 : JumpDefect [(6, 7), (12, 12)]
    [(1, 7, 12)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1973/914#text: budget headings
theorem par_jump_011c4eea74d5 : JumpDefect [(1, 1), (4, 4), (7, 8), (11, 11)]
    [(0, 1, 4), (1, 4, 7), (3, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1974/219#text: amending text
theorem par_jump_8518e6e78c60 : JumpDefect [(154, 154), (171, 171)]
    [(0, 154, 171)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1974/52#text: budget headings
theorem par_jump_71f3a4300610 : JumpDefect [(1, 1), (3, 3), (9, 9), (11, 11)]
    [(0, 1, 3), (1, 3, 9), (2, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1974/718#text: repealed or reserved item
theorem par_jump_135f947de022 : JumpDefect [(4, 4), (8, 8)]
    [(0, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1975/385#art:3: repealed or reserved item
theorem par_jump_2487737be243 : JumpDefect [(7, 7), (22, 23)]
    [(0, 7, 22)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1975/493#art:66: repealed or reserved item
theorem par_jump_35e428b6354c : JumpDefect [(11, 11), (13, 13), (18, 19)]
    [(0, 11, 13), (1, 13, 18)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1975/524#text: repealed or reserved item
theorem par_jump_2023f916587a : JumpDefect [(3, 3), (13, 13), (15, 16)]
    [(0, 3, 13), (1, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1975/630#text: amending text
theorem par_jump_6e3d175d8e57 : JumpDefect [(75, 75), (84, 84)]
    [(0, 75, 84)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1983/864#text: repealed or reserved item
theorem par_jump_85fa8e091b81 : JumpDefect [(1, 2), (6, 7)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/rectificacao/1960/279269#text: amending text
theorem par_jump_8d3f72129ba2 : JumpDefect [(5, 5), (10, 10), (14, 14), (17, 17), (19, 19), (26, 26), (29, 30), (49, 50)]
    [(0, 5, 10), (1, 10, 14), (2, 14, 17), (3, 17, 19), (4, 19, 26), (5, 26, 29), (7, 30, 49)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/rectificacao/1970/147219#art:7: repealed or reserved item (+ 1 more)
theorem par_jump_6ce7ed027596 : JumpDefect [(2, 3), (9, 9), (11, 11)]
    [(1, 3, 9), (2, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/resolucao-assembleia-republica/1993/27#art:19: amending text
theorem par_jump_81522e57a5ef : JumpDefect [(15, 15), (22, 22), (26, 26)]
    [(0, 15, 22), (1, 22, 26)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/resolucao-assembleia-republica/1993/27#art:22: amending text; list corrected: cut where another list
--   begins
theorem par_jump_50b76e8d63f9 : JumpDefect [(22, 27), (29, 32), (39, 41), (44, 44)]
    [(5, 27, 29), (9, 32, 39), (12, 41, 44)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/resolucao-assembleia-republica/1993/27#art:22: amending text
theorem par_jump_888b45364496 : JumpDefect [(1, 1), (6, 6), (12, 12)]
    [(0, 1, 6), (1, 6, 12)] := jumpDefect _ _ (by decide +kernel)
-- codigos/codigo-do-registo-predial#art:1~2: annex (+ 1 more)
theorem art_repeat_04cefefc4ba1 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 24), (26, 29), (31, 31), (33, 39), (41, 61), (63, 64), (66, 113), (116, 127), (129, 133), (135, 142), (144, 149), (151, 151), (153, 156)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16), (32, 17), (34, 18), (36, 19)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/aviso/1980/692600#art:6~2: suffix or variant (+ 1 more)
theorem art_repeat_61ba71dfdd91 : RepeatDefect [(6, 6), (6, 6)]
    [(0, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/aviso/1981/574308#art:10~2: second text, versions
theorem art_repeat_10799b9a0f69 : RepeatDefect [(10, 10), (10, 10), (10, 10), (10, 10)]
    [(0, 10), (1, 10), (2, 10)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/aviso/1987/496091#art:26~2: amending text
theorem art_repeat_0408fe6cd604 : RepeatDefect [(26, 26), (26, 26)]
    [(0, 26)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/aviso/1988/378488#art:21~2: amending text
theorem art_repeat_c38eb9c7d6c2 : RepeatDefect [(21, 21), (21, 21)]
    [(0, 21)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/aviso/1997/58#art:8~2: versions
theorem art_repeat_dba4d566d142 : RepeatDefect [(8, 8), (8, 8)]
    [(0, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/aviso/2008/121#art:25~2: versions (+ 1 more)
theorem art_repeat_7126553ecd93 : RepeatDefect [(25, 25), (25, 25)]
    [(0, 25)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1990/546242#art:2~2: amending text (+ 2 more, 2 read wrongly)
theorem art_repeat_d14ea6330304 : RepeatDefect [(2, 2), (2, 2)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao-rectificacao/1992/55#art:53~2: amending text
theorem art_repeat_aeb977cbadeb : RepeatDefect [(53, 53), (53, 53)]
    [(0, 53)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao-rectificacao/1998/16-a#art:1~2: second text, amending text
theorem art_repeat_186898ed0932 : RepeatDefect [(1, 1), (1, 1), (7, 7), (7, 7)]
    [(0, 1), (2, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao-rectificacao/2009/41#art:40~2: amending text
theorem art_repeat_deb4498a9333 : RepeatDefect [(40, 40), (40, 40)]
    [(0, 40)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao-retificacao/2012/73#art:33~2: suffix or variant
theorem art_repeat_8f4fbbd921eb : RepeatDefect [(33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33)]
    [(0, 33), (1, 33), (2, 33), (3, 33), (4, 33), (5, 33), (6, 33), (7, 33), (8, 33), (9, 33), (10, 33), (11, 33), (12, 33), (13, 33), (14, 33), (15, 33), (16, 33)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao-retificacao/2012/75#art:9~2: suffix or variant
theorem art_repeat_398a2d13757e : RepeatDefect [(1, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 18), (18, 18), (18, 27)]
    [(8, 9), (9, 9), (10, 9), (11, 9), (12, 9), (22, 18), (23, 18)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao-retificacao/2022/13#art:59~2: suffix or variant
theorem art_repeat_040a0edf9189 : RepeatDefect [(1, 59), (59, 60), (60, 66), (66, 73), (73, 73), (73, 85), (85, 85), (85, 85), (85, 85), (85, 85), (85, 85), (85, 85), (85, 85), (85, 85), (85, 85), (85, 85), (85, 85), (85, 85), (85, 85), (85, 85), (85, 85), (85, 85), (85, 85), (85, 85), (85, 91)]
    [(58, 59), (60, 60), (67, 66), (75, 73), (76, 73), (89, 85), (90, 85), (91, 85), (92, 85), (93, 85), (94, 85), (95, 85), (96, 85), (97, 85), (98, 85), (99, 85), (100, 85), (101, 85), (102, 85), (103, 85), (104, 85), (105, 85), (106, 85), (107, 85)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao-retificacao/2023/12#art:3~2: suffix or variant
theorem art_repeat_2f2a76d9a422 : RepeatDefect [(1, 3), (3, 3), (3, 13)]
    [(2, 3), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1972/680805#art:31~2: amending text
theorem art_repeat_52731945db92 : RepeatDefect [(31, 31), (31, 31), (202, 202), (202, 202)]
    [(0, 31), (2, 202)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1977/256056#art:1~2: versions (+ 7 more)
theorem art_repeat_07b0062ab39d : RepeatDefect [(1, 1), (1, 1)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1979/369617#art:17~2: amending text (+ 1 more)
theorem art_repeat_6b08cb7b2517 : RepeatDefect [(17, 17), (17, 17)]
    [(0, 17)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1979/383237#art:17~2: amending text
theorem art_repeat_1abc647c71d5 : RepeatDefect [(17, 17), (17, 18)]
    [(0, 17)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1982/392981#art:3~2: amending text
theorem art_repeat_78e1d008a763 : RepeatDefect [(3, 3), (3, 4)]
    [(0, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1982/600689#art:19~2: amending text
theorem art_repeat_d8a4a296bdf0 : RepeatDefect [(19, 19), (19, 19)]
    [(0, 19)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1983/423426#art:9~2: amending text
theorem art_repeat_edf266bee4a3 : RepeatDefect [(8, 9), (9, 9), (12, 12), (12, 12)]
    [(1, 9), (3, 12)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1986/406958#art:2~2: amending text
theorem art_repeat_55d128fe3cba : RepeatDefect [(2, 2), (2, 3)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1989/321962#art:18~2: amending text
theorem art_repeat_1e7752ebdf38 : RepeatDefect [(18, 18), (18, 18)]
    [(0, 18)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1990/575529#art:36~2: amending text
theorem art_repeat_2da8699d2ba0 : RepeatDefect [(36, 36), (36, 36)]
    [(0, 36)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-governo/1984/64#art:1~2: second text (+ 35 more)
theorem art_repeat_335e448ba976 : RepeatDefect [(1, 1), (1, 2)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-legislativo-regional/2006/28-m#art:1~2: annex
theorem art_repeat_1be1f80168b4 : RepeatDefect [(1, 1), (1, 4), (29, 36), (48, 60)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-legislativo-regional/2006/39-a#art:1~2: annex (+ 1 more)
theorem art_repeat_829a2a7f6297 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 24)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-legislativo-regional/2007/23-a#art:1~2: annex
theorem art_repeat_0f0f8a9e232c : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 43)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-legislativo-regional/2008/22-m#art:1~2: annex
theorem art_repeat_d687eede2f43 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 6), (8, 11), (13, 14)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-legislativo-regional/2009/17-m#art:1~2: annex (+ 1 more)
theorem art_repeat_2262aa1a0b37 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 21)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-legislativo-regional/2012/16-a#art:1~2: annex
theorem art_repeat_bfe48b51a5a8 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 110)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-legislativo-regional/2012/22-a#art:1~2: annex
theorem art_repeat_81b8e3e0860c : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 17), (19, 26), (29, 29)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-legislativo-regional/2012/34-m#art:1~2: annex
theorem art_repeat_92e21bef3530 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 4), (6, 30)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-legislativo-regional/2013/12-a#art:1~2: annex
theorem art_repeat_38020c0b4b85 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 55)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-legislativo-regional/2013/5-m#art:1~2: annex (+ 2 more)
theorem art_repeat_00c822a33b3c : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 20)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-legislativo-regional/2015/9-m#art:1~2: annex
theorem art_repeat_6072df5fe613 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 91)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1933/22xxx/22674#art:1~2: second text
theorem art_repeat_c73c285d4766 : RepeatDefect [(1, 1), (1, 6), (8, 10)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1934/23xxx/23479#art:3~2: amending text
theorem art_repeat_ecf029447320 : RepeatDefect [(3, 3), (3, 3), (5, 6)]
    [(0, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1934/24xxx/24202#art:1~2: budget headings (+ 1 more)
theorem art_repeat_0ed42c357044 : RepeatDefect [(1, 1), (1, 1), (4, 4)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1934/24xxx/24784#art:25~2: amending text
theorem art_repeat_37d96babb081 : RepeatDefect [(1, 2), (4, 9), (11, 21), (25, 25), (25, 28)]
    [(19, 25)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1936/26xxx/26852#art:1~2: annex
theorem art_repeat_4deea2358668 : RepeatDefect [(1, 1), (1, 2), (2, 10), (12, 65), (67, 72), (74, 78)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1937/27xxx/27749#art:2~2: amending text (+ 1 more)
theorem art_repeat_c2a9853cc593 : RepeatDefect [(1, 2), (2, 3), (3, 4)]
    [(1, 2), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1940/31xxx/31095#art:1~2: annex
theorem art_repeat_c290252252f4 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 132)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16), (32, 17), (34, 18), (36, 19), (38, 20), (40, 21), (42, 22)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1949/37xxx/37701#art:3~2: amending text (+ 9 more)
theorem art_repeat_01a694e9b1f1 : RepeatDefect [(1, 3), (3, 4)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1951/38xxx/38382#art:1~2: annex
theorem art_repeat_cfd81eaca4a4 : RepeatDefect [(1, 1), (1, 2), (2, 44), (50, 50), (53, 69), (71, 122), (124, 126), (128, 164), (169, 169)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1960/42xxx/42991#art:1~2: second text
theorem art_repeat_5aaa76ecf13a : RepeatDefect [(1, 1), (1, 64)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1963/45xxx/45457#art:4~2: amending text (+ 1 more)
theorem art_repeat_46c48d533f6b : RepeatDefect [(1, 4), (4, 5)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1964/46xxx/46010#art:1~2: second text (+ 9 more)
theorem art_repeat_0f331c0be674 : RepeatDefect [(1, 1), (1, 3)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1965/46xxx/46204#art:1~2: second text (+ 2 more)
theorem art_repeat_f1ea56d53858 : RepeatDefect [(1, 1), (1, 7)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1965/46xxx/46516#art:2~2: amending text (+ 28 more)
theorem art_repeat_bd125a3fb4af : RepeatDefect [(1, 2), (2, 3)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1966/46xxx/46997#art:2~2: annex
theorem art_repeat_071dd672549b : RepeatDefect [(1, 2), (2, 126)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1966/47xxx/47038#art:2~2: second text
theorem art_repeat_77b5dfee2f48 : RepeatDefect [(2, 2), (2, 3), (15, 18)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1970/157#art:1~2: second text
theorem art_repeat_1f9d65b167c4 : RepeatDefect [(1, 1), (1, 1), (8, 8), (11, 11)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1970/565#art:2~2: annex
theorem art_repeat_d08b49e744e0 : RepeatDefect [(1, 2), (2, 9), (11, 18), (20, 23), (25, 53)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1972/81#art:1~2: second text (+ 7 more)
theorem art_repeat_8797a310c41a : RepeatDefect [(1, 1), (1, 4)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1973/58#art:1~2: second text
theorem art_repeat_008f3d1c0a2c : RepeatDefect [(1, 1), (1, 2), (72, 72)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1975/54#art:1~2: suffix or variant, annex
theorem art_repeat_c398e1a58103 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 12), (12, 13), (15, 24), (26, 30)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (21, 12)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1975/713#art:2~2: amending text (+ 7 more)
theorem art_repeat_7129c03439de : RepeatDefect [(1, 2), (2, 4)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1976/465#art:1~2: annex
theorem art_repeat_937bc96635ea : RepeatDefect [(1, 1), (1, 2), (2, 114)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1977/282#art:1~2: annex
theorem art_repeat_2b743a4af036 : RepeatDefect [(1, 1), (1, 2), (2, 67), (69, 70), (72, 105)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1977/64#art:1~2: second text (+ 2 more)
theorem art_repeat_4a7ebf3c973e : RepeatDefect [(1, 1), (1, 2), (2, 3)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1977/75-g#art:3~2: amending text (+ 5 more)
theorem art_repeat_aa1c635ce7db : RepeatDefect [(1, 3), (3, 5)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1979/286#art:1~2: second text
theorem art_repeat_e38a46867675 : RepeatDefect [(1, 1), (1, 5)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1979/391#art:4~2: annex
theorem art_repeat_7ec1185f93d0 : RepeatDefect [(1, 4), (4, 4), (7, 11), (13, 13), (15, 15), (18, 19), (21, 22), (24, 29), (32, 33), (35, 35), (37, 38), (40, 43), (47, 48), (50, 53), (55, 55), (57, 62), (66, 66), (68, 71), (73, 80), (82, 91), (93, 96), (98, 101), (105, 105), (107, 107), (109, 109), (111, 113), (115, 120)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1979/412#art:4~2: suffix or variant
theorem art_repeat_f0ef4aab8a8f : RepeatDefect [(4, 4), (4, 4)]
    [(0, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1979/542#art:1~2: annex
theorem art_repeat_6fb81e38041f : RepeatDefect [(1, 1), (1, 2), (2, 43), (45, 60)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1980/557-a#art:2~2: annex, amending text (+ 2 more)
theorem art_repeat_08d63acb44b4 : RepeatDefect [(1, 2), (2, 2), (2, 3)]
    [(1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1981/170#art:28~2: suffix or variant
theorem art_repeat_80da310f9049 : RepeatDefect [(18, 18), (21, 21), (26, 28), (28, 28), (28, 28), (28, 29), (32, 33), (36, 36)]
    [(4, 28), (5, 28), (6, 28)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1981/260-e#art:4~2: amending text
theorem art_repeat_f2e3b33770b8 : RepeatDefect [(1, 1), (3, 4), (4, 9)]
    [(2, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1982/324#art:1~2: second text
theorem art_repeat_54928b8f0819 : RepeatDefect [(1, 1), (1, 2), (5, 5)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1982/333#art:2~2: suffix or variant
theorem art_repeat_8cc968c002f5 : RepeatDefect [(1, 2), (2, 2), (17, 17)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1982/380#art:1~2: second text
theorem art_repeat_3e6208c070f3 : RepeatDefect [(1, 1), (1, 120)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1983/119#art:1~2: annex
theorem art_repeat_e0765d66e956 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 7), (9, 23), (25, 31), (34, 38), (40, 46), (48, 48), (52, 56), (58, 71), (76, 77), (88, 93), (98, 98)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1983/306-a#art:2~2: amending text
theorem art_repeat_e090f5720383 : RepeatDefect [(1, 2), (2, 2), (6, 6)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1983/336#art:1~2: second text
theorem art_repeat_f76ecf8f102e : RepeatDefect [(1, 1), (1, 41)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1984/336#art:1~2: annex
theorem art_repeat_95ce858c4eca : RepeatDefect [(1, 1), (1, 3), (3, 4), (4, 5), (5, 7), (9, 26)]
    [(0, 1), (3, 3), (5, 4), (7, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1985/168#art:1~2: annex
theorem art_repeat_8d5bccc68cab : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 8), (8, 9), (11, 14)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (12, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1985/220#art:1~2: second text, amending text (+ 1 more)
theorem art_repeat_acc07da4ac6b : RepeatDefect [(1, 1), (1, 2), (2, 2), (2, 2)]
    [(0, 1), (2, 2), (3, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1985/42-a#art:3~2: amending text (+ 14 more)
theorem art_repeat_23be5aca025b : RepeatDefect [(1, 3), (3, 3)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1985/63#art:1~2: annex
theorem art_repeat_a4e047a12e2d : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 48), (50, 178), (180, 190), (192, 229)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1985/92-a#art:15~2: suffix or variant
theorem art_repeat_cd9e07a8a26b : RepeatDefect [(1, 2), (11, 11), (15, 15), (15, 15), (55, 55), (87, 87), (100, 100), (104, 104)]
    [(3, 15)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1986/243#art:1~2: annex
theorem art_repeat_dc1d6a1d6518 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 53)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1986/262#art:1~2: annex
theorem art_repeat_db44d943c9a5 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 89), (91, 263), (265, 283), (285, 299), (301, 304), (316, 325), (328, 447), (449, 453), (455, 523), (526, 546)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1986/392#art:2~2: amending text
theorem art_repeat_976dc1cda760 : RepeatDefect [(1, 2), (2, 2), (36, 36)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1986/403#art:1~2: annex
theorem art_repeat_fd8d95a48845 : RepeatDefect [(1, 1), (1, 2), (2, 4), (4, 5), (5, 6), (6, 7), (7, 23), (27, 37), (40, 40), (42, 88), (90, 116)]
    [(0, 1), (2, 2), (5, 4), (7, 5), (9, 6), (11, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1988/160#art:6~2: amending text
theorem art_repeat_7404977f63b9 : RepeatDefect [(3, 6), (6, 7)]
    [(3, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1988/302#art:1~2: second text
theorem art_repeat_c76fc49bf340 : RepeatDefect [(1, 1), (1, 27)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1989/215#art:1~2: annex
theorem art_repeat_c17f3521afc3 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 6), (6, 7), (7, 8), (8, 11), (11, 12), (12, 13), (13, 18), (20, 33), (36, 40), (42, 55), (58, 74)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (9, 6), (11, 7), (13, 8), (17, 11), (19, 12), (21, 13)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1989/240-a#art:1~2: annex (+ 1 more)
theorem art_repeat_cae58dcc589c : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 37)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1989/342#art:3~2: annex
theorem art_repeat_5d572464afee : RepeatDefect [(1, 1), (3, 3), (3, 12), (14, 14)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1990/321-a#art:1~2: suffix or variant, annex
theorem art_repeat_b7a34b2dee59 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 22)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16), (32, 17)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1990/330#art:1~2: annex
theorem art_repeat_bfc6e7d79a97 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 17), (19, 24), (26, 30), (34, 43)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1990/62#art:1~2: second text
theorem art_repeat_5c41b049e4e8 : RepeatDefect [(1, 1), (1, 5), (7, 8)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1991/117#art:1~2: suffix or variant, annex
theorem art_repeat_e5929249adfb : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 20)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1991/230#art:1~2: suffix or variant, annex
theorem art_repeat_bce0ece429b8 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 8), (8, 9), (9, 10), (10, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 24)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (13, 8), (15, 9), (17, 10), (20, 12), (22, 13), (24, 14), (26, 15), (28, 16), (30, 17)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1991/24#art:1~2: annex
theorem art_repeat_20bd03ec11c0 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 20), (23, 28), (30, 37), (39, 39), (41, 41), (43, 56), (61, 63), (65, 65), (67, 72), (74, 82)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1991/368#art:1~2: annex
theorem art_repeat_a3917cbf3b62 : RepeatDefect [(1, 1), (1, 2), (2, 92)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1992/290#art:1~2: annex
theorem art_repeat_261172abf3ae : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 33)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1992/298#art:116~2: suffix or variant
theorem art_repeat_54b1d66d0276 : RepeatDefect [(1, 12), (14, 23), (29, 97), (99, 99), (101, 116), (116, 116), (116, 116), (116, 116), (116, 116), (116, 116), (116, 116), (116, 131), (133, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 152), (154, 173), (180, 180), (184, 196), (198, 232)]
    [(107, 116), (108, 116), (109, 116), (110, 116), (111, 116), (112, 116), (113, 116), (135, 138), (136, 138), (137, 138), (138, 138), (139, 138), (140, 138), (141, 138), (142, 138), (143, 138), (144, 138), (145, 138), (146, 138), (147, 138), (148, 138), (149, 138), (150, 138), (151, 138), (152, 138), (153, 138), (154, 138), (155, 138), (156, 138), (157, 138), (158, 138), (159, 138), (160, 138), (161, 138), (162, 138), (163, 138), (164, 138), (165, 138), (166, 138), (167, 138), (168, 138), (169, 138), (170, 138), (171, 138), (172, 138), (173, 138), (174, 138), (175, 138), (176, 138), (184, 145), (185, 145), (186, 145), (187, 145), (188, 145), (189, 145), (190, 145), (191, 145), (192, 145), (193, 145), (194, 145), (195, 145), (196, 145), (197, 145), (198, 145), (199, 145), (200, 145), (201, 145), (202, 145), (203, 145), (204, 145)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1992/58#art:2~2: amending text
theorem art_repeat_1d8e65f4b0e5 : RepeatDefect [(1, 2), (2, 2), (4, 4)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1993/287#art:1~2: suffix or variant, annex
theorem art_repeat_9cd95aaedb38 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 27)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1995/109#art:1~2: annex
theorem art_repeat_bd573953f0f0 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 5), (5, 9), (9, 10), (10, 26)]
    [(0, 1), (2, 2), (4, 3), (7, 5), (12, 9), (14, 10)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1995/131#art:1~2: annex
theorem art_repeat_5871954c731f : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 17), (35, 57), (59, 59), (61, 63), (68, 74), (77, 78), (81, 81), (83, 96), (98, 121), (123, 137), (139, 140), (142, 148), (150, 156), (159, 185), (187, 217), (221, 254), (258, 259), (266, 272), (274, 274), (278, 279), (282, 282), (286, 298), (302, 302), (304, 305)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1995/202#art:1~2: second text
theorem art_repeat_38a00b51fb08 : RepeatDefect [(1, 1), (1, 2), (7, 7)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1995/207#art:1~2: annex
theorem art_repeat_eb4c42cd0c4a : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 5), (5, 6), (6, 7), (7, 12), (14, 78), (80, 144), (150, 155), (157, 182), (184, 207)]
    [(0, 1), (2, 2), (4, 3), (7, 5), (9, 6), (11, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1995/248#art:1~2: annex
theorem art_repeat_66e2dd4a80aa : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 61)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1996/199#art:1~2: annex
theorem art_repeat_5ecd857985fc : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 20)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1996/66#art:1~2: annex (+ 2 more)
theorem art_repeat_b1111068dbb6 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 22)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1997/320#art:77~2: suffix or variant
theorem art_repeat_0a4b945ab5c7 : RepeatDefect [(15, 15), (17, 17), (19, 19), (36, 36), (43, 44), (47, 47), (77, 77), (77, 77)]
    [(7, 77)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1998/1#art:1~2: annex
theorem art_repeat_91ad98e060f8 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 33), (36, 38), (41, 74), (87, 135)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1998/104#art:1~2: annex
theorem art_repeat_6ada55efcc79 : RepeatDefect [(1, 1), (1, 5), (5, 6), (6, 7), (7, 39), (44, 119), (121, 124)]
    [(0, 1), (5, 5), (7, 6), (9, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1998/129#art:1~2: annex
theorem art_repeat_36d0c4f114a4 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 15), (21, 40), (42, 47), (49, 56), (58, 58), (60, 81), (83, 88), (91, 92)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1998/173#art:1~2: annex
theorem art_repeat_c2d729ea6aeb : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 27), (41, 81)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1998/174#art:1~2: annex
theorem art_repeat_65db03b1bf34 : RepeatDefect [(1, 1), (1, 5), (5, 115)]
    [(0, 1), (5, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1998/176#art:1~2: annex
theorem art_repeat_b3bd1239c9a0 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 48), (50, 95)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1998/183#art:1~2: annex
theorem art_repeat_639269cee10d : RepeatDefect [(1, 1), (1, 76)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1998/190#art:1~2: annex
theorem art_repeat_7116fef5c946 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 7), (13, 40), (43, 44), (46, 56)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1998/2#art:2~2: annex
theorem art_repeat_a744d7899523 : RepeatDefect [(1, 2), (2, 3), (3, 21), (21, 177)]
    [(1, 2), (3, 3), (22, 21)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1998/269#art:1~2: annex
theorem art_repeat_184c78efe45f : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 7), (7, 8), (8, 22)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (11, 7), (13, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1998/29#art:1~2: annex
theorem art_repeat_af264490cae5 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 24)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1998/335#art:1~2: suffix or variant, annex
theorem art_repeat_f233e994bbb2 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 25)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16), (32, 17), (34, 18), (36, 19), (38, 20), (40, 21)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1998/336#art:1~2: suffix or variant, annex
theorem art_repeat_8296e1192c20 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 25)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16), (32, 17), (34, 18)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1998/338#art:1~2: suffix or variant, annex
theorem art_repeat_795ef721224e : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 26)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16), (32, 17), (34, 18)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1998/398#art:1~2: annex
theorem art_repeat_e51cb4e1acbd : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 105)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1998/413#art:1~2: annex
theorem art_repeat_16b952be46ae : RepeatDefect [(1, 1), (1, 4), (4, 64)]
    [(0, 1), (4, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1998/43#art:1~2: annex
theorem art_repeat_6248d4a57829 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 26), (28, 29)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1999/162#art:1~2: annex (+ 1 more)
theorem art_repeat_060edcaf87c0 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 16)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1999/236#art:1~2: annex
theorem art_repeat_58e1809ec26a : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 25), (25, 26), (26, 27), (27, 28), (28, 29), (29, 30), (30, 31), (31, 313)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (9, 6), (11, 7), (13, 8), (15, 9), (17, 10), (19, 11), (21, 12), (23, 13), (25, 14), (27, 15), (29, 16), (31, 17), (33, 18), (35, 19), (37, 20), (39, 21), (41, 22), (43, 23), (45, 24), (47, 25), (49, 26), (51, 27), (53, 28), (55, 29), (57, 30), (59, 31)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1999/343#art:1~2: annex
theorem art_repeat_c4fb15a58e24 : RepeatDefect [(1, 1), (1, 2), (13, 19), (40, 40), (47, 47), (50, 64), (66, 75), (77, 79), (81, 81), (83, 85), (88, 118), (120, 123), (125, 125), (127, 127), (129, 134)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1999/349#art:1~2: annex
theorem art_repeat_7a28c48c0422 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 9), (11, 80)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1999/362#art:1~2: annex (+ 2 more)
theorem art_repeat_de35205962b6 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 13)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1999/433#art:1~2: annex
theorem art_repeat_5a15708cfc72 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 242), (244, 253), (255, 289), (292, 293)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1999/452#art:1~2: annex
theorem art_repeat_de654b72b9b7 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 37), (40, 42), (45, 98)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1999/460#art:11~2: amending text
theorem art_repeat_d8cbf5a662ce : RepeatDefect [(1, 11), (11, 13)]
    [(10, 11)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1999/480#art:1~2: annex
theorem art_repeat_8f588ed7ca80 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 40), (44, 88), (90, 90), (97, 142), (144, 172), (183, 201)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1999/486#art:1~2: annex
theorem art_repeat_9d9b5159f55e : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 10), (10, 11), (11, 14), (14, 15), (15, 26), (30, 36), (39, 52), (55, 100), (102, 115), (117, 119), (121, 122), (124, 133), (145, 155), (161, 171), (173, 183), (185, 227), (229, 229), (231, 235), (237, 242), (244, 252), (258, 260), (265, 301), (303, 330), (334, 341), (343, 343), (345, 348), (350, 356), (358, 389), (391, 422)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (17, 10), (19, 11), (23, 14), (25, 15)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1999/60#art:1~2: annex
theorem art_repeat_8b023b763b3d : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 31)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2000/273#art:1~2: annex
theorem art_repeat_3123e2d10195 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 53)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2000/289#art:1~2: annex
theorem art_repeat_f820e901208a : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 5), (8, 9), (13, 74), (76, 81)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2001/171#art:1~2: annex
theorem art_repeat_15dbf94b1253 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 25)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16), (32, 17)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2001/177#art:1~2: annex
theorem art_repeat_77c8a0fec5f5 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 130)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2001/268#art:1~2: annex
theorem art_repeat_332c8dee995f : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 21)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2001/288#art:1~2: annex
theorem art_repeat_56736830a13b : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 126), (128, 128)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2001/322-a#art:1~2: annex
theorem art_repeat_f177f3d05d47 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 7), (7, 9), (9, 25), (27, 28)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (11, 7), (14, 9)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2002/129#art:1~2: annex (+ 2 more)
theorem art_repeat_6a365ed7672b : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 15)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2002/132#art:1~2: annex
theorem art_repeat_751f8de6362c : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 449)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2002/139#art:1~2: annex
theorem art_repeat_639206369197 : RepeatDefect [(1, 1), (1, 4), (4, 5), (5, 6), (6, 50)]
    [(0, 1), (4, 4), (6, 5), (8, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2002/182#art:27~2: suffix or variant
theorem art_repeat_b2d382dd664c : RepeatDefect [(1, 2), (27, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 27)]
    [(2, 27), (3, 27), (4, 27), (5, 27), (6, 27), (7, 27), (8, 27)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2002/238#art:4~2: amending text
theorem art_repeat_cfadc5d4c0d0 : RepeatDefect [(1, 4), (4, 5), (5, 6)]
    [(3, 4), (5, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2002/298#art:1~2: annex
theorem art_repeat_44be91051ef3 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 26)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16), (32, 17), (34, 18), (36, 19), (38, 20), (40, 21)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2002/30#art:1~2: annex
theorem art_repeat_77896d2a7b11 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 25)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2002/316#art:1~2: annex
theorem art_repeat_b5fd68b80d9c : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 73)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2002/317#art:1~2: annex
theorem art_repeat_8178f34d75e0 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 27)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2002/57#art:1~2: annex
theorem art_repeat_d91ec4554742 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 57)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2002/70#art:1~2: annex (+ 3 more)
theorem art_repeat_6be09b07de26 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 19)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2002/82#art:1~2: annex
theorem art_repeat_6089f3860bb5 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 67)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2002/97#art:1~2: annex
theorem art_repeat_9b677440f21f : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 55), (57, 62)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2003/135#art:1~2: annex
theorem art_repeat_bc436e1f0301 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 16)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2003/147#art:1~2: annex
theorem art_repeat_9aaa31c72c49 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 7), (13, 17), (19, 19)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2003/273#art:28~2: suffix or variant
theorem art_repeat_761739193b65 : RepeatDefect [(1, 28), (28, 31)]
    [(27, 28)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2003/284#art:2~2: amending text
theorem art_repeat_e9c92989a22c : RepeatDefect [(1, 2), (2, 3), (6, 7), (9, 9), (12, 15), (18, 19), (24, 24), (26, 27)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2003/40#art:1~2: annex
theorem art_repeat_0b98f33c008e : RepeatDefect [(1, 1), (1, 3), (3, 4), (4, 5), (5, 6), (6, 25)]
    [(0, 1), (3, 3), (5, 4), (7, 5), (9, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2003/59#art:1~2: annex
theorem art_repeat_3d742031ea0d : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 29)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (11, 7), (13, 8), (15, 9), (17, 10), (19, 11), (21, 12), (23, 13), (25, 14), (27, 15), (29, 16), (31, 17), (33, 18), (35, 19), (37, 20), (39, 21), (41, 22), (43, 23)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2003/82#art:1~2: annex
theorem art_repeat_5be848c74308 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 15)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2004/164#art:26~2: suffix or variant
theorem art_repeat_73593ea99d06 : RepeatDefect [(26, 26), (26, 26), (38, 38)]
    [(0, 26)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2004/53#art:1~2: annex
theorem art_repeat_4061a1f7a060 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 189), (191, 203), (205, 270), (275, 304)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2005/197#art:2~2: amending text
theorem art_repeat_ed06bf4486c5 : RepeatDefect [(1, 2), (2, 3), (5, 7), (9, 20), (22, 26), (28, 28), (30, 31), (33, 37), (39, 39), (42, 42), (44, 45)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2005/2#art:1~2: annex (+ 1 more)
theorem art_repeat_62aed95ef606 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 24)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2005/38#art:1~2: annex
theorem art_repeat_b93d4dc22b5f : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 7), (7, 8), (8, 9), (9, 10), (10, 25), (27, 27), (29, 32)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (11, 7), (13, 8), (15, 9), (17, 10)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2005/54#art:1~2: annex
theorem art_repeat_26bed328377e : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 22)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2005/74#art:1~2: annex (+ 2 more)
theorem art_repeat_a9a7f099a1e3 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 19)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2006/147#art:1~2: annex
theorem art_repeat_91cc8be9091a : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 31)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2006/237-a#art:1~2: annex
theorem art_repeat_f8147d134ee3 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 21), (23, 48), (50, 50), (52, 53), (55, 70)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2006/74#art:40~2: suffix or variant
theorem art_repeat_d682c833bf4e : RepeatDefect [(1, 12), (14, 24), (26, 36), (38, 40), (40, 40), (40, 40), (40, 60), (75, 76), (78, 81), (83, 85)]
    [(36, 40), (37, 40), (38, 40)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2006/9#art:1~2: annex
theorem art_repeat_199e62237c4f : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 30)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2007/158#art:1~2: annex
theorem art_repeat_ac981e46da8f : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 21)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16), (32, 17)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2007/159#art:1~2: annex (+ 1 more)
theorem art_repeat_ceef63c9b891 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 21)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2007/160#art:1~2: annex
theorem art_repeat_955ffe1d09e0 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 22)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2007/177#art:2~2: amending text
theorem art_repeat_a92f6d784723 : RepeatDefect [(1, 2), (2, 2), (5, 6), (8, 8), (11, 11), (21, 21)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2007/178#art:2~2: amending text
theorem art_repeat_c87a379eabe0 : RepeatDefect [(1, 2), (2, 2), (5, 6), (8, 8), (11, 11), (13, 13), (17, 17), (21, 21)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2007/21#art:1~2: annex
theorem art_repeat_d24b481344be : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 13)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2007/281#art:1~2: annex
theorem art_repeat_0b00c12af9f5 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 61)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2007/340#art:1~2: annex
theorem art_repeat_7a6da1fbf9af : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 68)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2007/344#art:1~2: annex
theorem art_repeat_3b6f0a2b8d39 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 56)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2007/372#art:1~2: annex
theorem art_repeat_5399dc914551 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (10, 15)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2007/391#art:1~2: annex (+ 1 more)
theorem art_repeat_a766ec3105a3 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 16)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2007/9#art:1~2: annex
theorem art_repeat_26701bf8f07d : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 34)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2008/107#art:1~2: annex
theorem art_repeat_af51c04c12ed : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 81)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2008/109#art:1~2: annex
theorem art_repeat_761324f610e2 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 37)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2008/116#art:1~2: annex
theorem art_repeat_aff9a070c45d : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 25), (25, 26), (26, 27), (27, 28), (28, 29), (29, 30), (30, 31), (31, 32), (32, 33), (33, 34), (34, 35), (35, 36), (36, 153)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16), (32, 17), (34, 18), (36, 19), (38, 20), (40, 21), (42, 22), (44, 23), (46, 24), (48, 25), (50, 26), (52, 27), (54, 28), (56, 29), (58, 30), (60, 31), (62, 32), (64, 33), (66, 34), (68, 35), (70, 36)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2008/18#art:1~2: annex
theorem art_repeat_e3302d4c93ff : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 21), (23, 29), (31, 81), (85, 107), (109, 133), (135, 218), (237, 238), (240, 240), (245, 275), (278, 318), (320, 412), (414, 437), (439, 465), (467, 475)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (11, 7), (13, 8), (15, 9), (17, 10), (19, 11), (21, 12), (23, 13), (25, 14), (27, 15), (29, 16), (31, 17), (33, 18)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2008/235#art:1~2: annex
theorem art_repeat_52c38d70c6a2 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 45)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2008/245#art:1~2: annex
theorem art_repeat_3cc1ec2b99c7 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 62)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2008/72#art:1~2: annex
theorem art_repeat_d97a86852501 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 217)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2008/90#art:1~2: annex
theorem art_repeat_216c2bdc05b6 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 47)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2009/11#art:1~2: annex
theorem art_repeat_0957989114b2 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 11), (11, 12), (12, 20)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (19, 11), (21, 12)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2009/112#art:1~2: annex
theorem art_repeat_f9d1da4102ad : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 10), (10, 11), (11, 22)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (17, 10), (19, 11)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2009/186#art:1~2: annex
theorem art_repeat_f6b4a0431391 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 20)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2009/207#art:1~2: annex
theorem art_repeat_ffd06f07c68f : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 45)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16), (32, 17), (34, 18)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2009/258#art:1~2: annex
theorem art_repeat_3ce9931a2e02 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 110)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2009/270#art:1~2: annex
theorem art_repeat_89f86e1921e8 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 74), (87, 135)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2009/275#art:1~2: annex
theorem art_repeat_4284cc1fb3c7 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 5), (5, 6), (6, 27), (29, 41)]
    [(0, 1), (2, 2), (4, 3), (7, 5), (9, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2009/318#art:1~2: annex
theorem art_repeat_400d52eae68c : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (6, 13), (13, 15), (15, 25)]
    [(0, 1), (2, 2), (4, 3), (14, 13), (17, 15)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2010/19#art:1~2: annex
theorem art_repeat_aa2f17db4f57 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 12), (12, 20), (22, 22)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (21, 12)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2010/51#art:3~2: suffix or variant
theorem art_repeat_49fedd53a5fc : RepeatDefect [(1, 3), (3, 3), (3, 3)]
    [(2, 3), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2010/68#art:1~2: annex
theorem art_repeat_78fe1c4b001f : RepeatDefect [(1, 1), (1, 2), (2, 4), (4, 5), (5, 9), (9, 10), (10, 13), (13, 15), (15, 25)]
    [(0, 1), (2, 2), (5, 4), (7, 5), (12, 9), (14, 10), (18, 13), (21, 15)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2010/73#art:1~2: annex
theorem art_repeat_db980e30a246 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 116)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2010/86-a#art:1~2: annex
theorem art_repeat_808245b965f2 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 423)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2011/108#art:4~2: amending text
theorem art_repeat_0e16330c724f : RepeatDefect [(1, 4), (4, 5), (5, 9)]
    [(3, 4), (5, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2011/44#art:1~2: annex
theorem art_repeat_5cdf5b6017ca : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 17)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2011/51#art:1~2: annex
theorem art_repeat_d181f5023498 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 225), (229, 262)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2012/134#art:1~2: annex
theorem art_repeat_cda42d112751 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 24)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2012/138#art:1~2: annex
theorem art_repeat_11d61854ab2f : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 63)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2012/169#art:1~2: annex
theorem art_repeat_459d6565eb76 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 34), (36, 39), (43, 83)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2012/229#art:1~2: annex
theorem art_repeat_6ea95c623802 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 12), (15, 23)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2012/242#art:1~2: annex
theorem art_repeat_66df834af1d9 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 103)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2012/252#art:2~2: amending text
theorem art_repeat_e0de93d8b8fe : RepeatDefect [(1, 2), (2, 3), (16, 16)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2012/41#art:1~2: annex
theorem art_repeat_8e528c81d592 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 151)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2012/85#art:1~2: annex
theorem art_repeat_33f67ddb6f26 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 60)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2013/135#art:1~2: annex (+ 2 more)
theorem art_repeat_e8b181064ce8 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 19)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2013/152#art:1~2: annex
theorem art_repeat_df0c518eaa90 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 32), (34, 73)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2013/61#art:1~2: annex
theorem art_repeat_d0a2225324ac : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 37)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16), (32, 17), (34, 18), (36, 19), (38, 20), (40, 21), (42, 22), (44, 23)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2013/71#art:1~2: annex
theorem art_repeat_c4ed10f6f66f : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2014/125#art:1~2: annex
theorem art_repeat_4c5b8f353312 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 47)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2014/132#art:1~2: annex
theorem art_repeat_07e007c2f8ed : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 27)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2014/162#art:1~2: annex
theorem art_repeat_17b74094a3e7 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 26), (35, 43)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2014/172-a#art:1~2: annex
theorem art_repeat_3ec423634ed6 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 98)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2014/3#art:1~2: annex
theorem art_repeat_83f550793fa9 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 43), (45, 45), (47, 67)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2014/40#art:1~2: annex
theorem art_repeat_8b3a45637527 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 25)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2014/73#art:1~2: annex
theorem art_repeat_0b0877f9d597 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 52)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2014/78#art:1~2: annex
theorem art_repeat_72e89d8bb831 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 50)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2015/1#art:1~2: annex
theorem art_repeat_7d33c29b6847 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 54)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2015/10#art:1~2: annex
theorem art_repeat_6d3bd2463362 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 157)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16), (32, 17)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2015/119#art:1~2: annex
theorem art_repeat_61a9e516ca6b : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 107)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2015/125#art:1~2: annex
theorem art_repeat_85b53f63af20 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 18)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2015/194#art:1~2: annex
theorem art_repeat_914d2287371e : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 55)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2015/203#art:1~2: annex
theorem art_repeat_958ff414cf63 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 13), (15, 38)]
    [(0, 1), (2, 2), (4, 3), (7, 5), (9, 6), (11, 7), (13, 8), (15, 9), (17, 10)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2015/24#art:5~2: amending text
theorem art_repeat_bdded2f0f026 : RepeatDefect [(1, 5), (5, 17)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2015/246#art:1~2: annex
theorem art_repeat_43846ba58356 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 14)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2015/249#art:1~2: annex
theorem art_repeat_98ee0102efed : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 25), (25, 26), (26, 27), (27, 28), (28, 37)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (16, 10), (18, 11), (20, 12), (22, 13), (24, 14), (26, 15), (29, 17), (31, 18), (33, 19), (35, 20), (37, 21), (39, 22), (41, 23), (43, 24), (45, 25), (47, 26), (49, 27), (51, 28)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2015/26#art:1~2: annex
theorem art_repeat_97a23bc896da : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 10), (10, 11), (11, 12), (12, 24)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (17, 10), (19, 11), (21, 12)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2015/4#art:1~2: annex
theorem art_repeat_5af24cc19777 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 202)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2015/40#art:1~2: annex
theorem art_repeat_15ab147e9ff9 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (12, 50)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2015/5#art:1~2: annex
theorem art_repeat_780506ed093d : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 40)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2015/59#art:1~2: annex
theorem art_repeat_05594460808f : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 30)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2015/67#art:1~2: annex
theorem art_repeat_0703a45083bc : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 15), (17, 23)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2015/90#art:1~2: annex
theorem art_repeat_0bcef2a01807 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 274)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16), (32, 17), (34, 18), (36, 19), (38, 20), (40, 21), (42, 22), (44, 23), (46, 24)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2016/64#art:1~2: annex
theorem art_repeat_6dbdf8ebb908 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 37)]
    [(0, 1), (2, 2), (4, 3), (8, 6), (10, 7), (12, 8), (14, 9), (16, 10), (18, 11), (20, 12), (22, 13), (24, 14)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2017/107#art:1~2: annex
theorem art_repeat_0b5ecca6f30c : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 38)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2017/46#art:1~2: annex
theorem art_repeat_9b958e951ab7 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 38)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2017/81-c#art:1~2: annex
theorem art_repeat_6cbf01065c25 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 28), (30, 40), (42, 79)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2018/110#art:1~2: annex
theorem art_repeat_7b435b6166b3 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 300), (303, 375)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2018/15#art:1~2: annex
theorem art_repeat_ac8b5d5f86d7 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 17)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (12, 8), (14, 9), (16, 10), (18, 11), (20, 12), (22, 13)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2018/59#art:1~2: annex
theorem art_repeat_8954361a4bf8 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 25), (27, 145)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2018/91#art:1~2: annex
theorem art_repeat_ee50326c86b8 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 162)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2019/12#art:1~2: annex
theorem art_repeat_827400536937 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 5), (5, 6), (6, 7), (7, 23)]
    [(0, 1), (2, 2), (4, 3), (7, 5), (9, 6), (11, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2019/131#art:1~2: annex
theorem art_repeat_5632022541a5 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 38)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2019/157#art:1~2: annex
theorem art_repeat_1875e73e43dc : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 11), (11, 12), (12, 25)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (19, 11), (21, 12)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2020/63#art:1~2: annex
theorem art_repeat_9453e209a8b5 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 30)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2020/87-a#art:3~2: amending text (+ 1 more)
theorem art_repeat_2a5b9282afbd : RepeatDefect [(1, 3), (3, 6)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2021/105#art:1~2: annex
theorem art_repeat_39f5165e7153 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 85)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2021/109-e#art:1~2: annex
theorem art_repeat_a39cdbebb438 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 12), (12, 13), (13, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 25), (25, 26), (26, 27), (27, 28), (28, 29), (29, 35)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (19, 12), (21, 13), (29, 20), (31, 21), (33, 22), (35, 23), (37, 24), (39, 25), (41, 26), (43, 27), (45, 28), (47, 29)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2021/19#art:1~2: annex
theorem art_repeat_71f617c5d7e9 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 18)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2021/34#art:1~2: annex
theorem art_repeat_16d7cbc0f7b4 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 25)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2022/12#art:1~2: annex
theorem art_repeat_cdcae14b4a10 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 22)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2022/30-d#art:6~2: amending text
theorem art_repeat_b0613a00af94 : RepeatDefect [(1, 6), (6, 8)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2022/84-a#art:1~2: annex
theorem art_repeat_c487416a4d4a : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 18)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2022/90-a#art:1~2: annex
theorem art_repeat_c2b6b7b02968 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 23)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2023/122#art:1~2: annex
theorem art_repeat_ce458cd41e32 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 25)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2023/27#art:1~2: annex
theorem art_repeat_3401d2492358 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 266)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2023/36#art:1~2: annex
theorem art_repeat_24a14e15b4a7 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 37), (39, 40)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2023/38#art:1~2: annex
theorem art_repeat_3d496380d25e : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 25), (25, 31)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16), (32, 17), (34, 18), (36, 19), (38, 20), (40, 21), (42, 22), (44, 23), (46, 24), (48, 25)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2023/41#art:1~2: annex
theorem art_repeat_1518bb2d5836 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 50)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (13, 8), (15, 9), (17, 10), (19, 11), (21, 12), (23, 13), (25, 14)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2023/46#art:9~2: amending text
theorem art_repeat_ef1863aa010a : RepeatDefect [(1, 9), (9, 11)]
    [(8, 9)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2023/83#art:1~2: annex
theorem art_repeat_3240860baf7b : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 48)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2024/41-a#art:4~2: amending text (+ 1 more)
theorem art_repeat_2eeaddc295cd : RepeatDefect [(1, 4), (4, 6)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2024/76#art:1~2: annex
theorem art_repeat_c2e38b62b106 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 35)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2024/99#art:1~2: annex
theorem art_repeat_ecfd678c92fd : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 307)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2025/99#art:1~2: annex
theorem art_repeat_dd0b6e984a04 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 27)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2026/106#art:2~2: amending text
theorem art_repeat_ad7156d2a840 : RepeatDefect [(1, 2), (2, 6)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-regulamentar-regional/1997/13-e-m#art:1~2: annex
theorem art_repeat_e6ab0b61e950 : RepeatDefect [(1, 1), (1, 2), (2, 25)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-regulamentar-regional/1998/12-a#art:1~2: annex
theorem art_repeat_d6176c9af401 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 70), (72, 76)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-regulamentar-regional/2010/20-a#art:1~2: annex
theorem art_repeat_653f9443449f : RepeatDefect [(1, 1), (1, 2), (2, 39)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-regulamentar-regional/2011/15-a#art:1~2: annex
theorem art_repeat_e6ab0ed482a5 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 26), (53, 63)]
    [(0, 1), (2, 2), (4, 3), (8, 6), (10, 7), (12, 8), (14, 9), (16, 10), (18, 11)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-regulamentar-regional/2011/26-a#art:1~2: annex
theorem art_repeat_df34edcc8743 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 40)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-regulamentar-regional/2013/8-a#art:1~2: annex
theorem art_repeat_f4de5363903b : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 10), (13, 14), (36, 41), (69, 70)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-regulamentar-regional/2015/4-a#art:1~2: annex
theorem art_repeat_4e1517436f92 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 6), (15, 15), (39, 44)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-regulamentar/1984/44#art:14~2: suffix or variant
theorem art_repeat_fd2bbfc2bb99 : RepeatDefect [(14, 14), (14, 14), (16, 16), (16, 16)]
    [(0, 14), (2, 16)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-regulamentar/1984/47#art:3~2: amending text (+ 1 more)
theorem art_repeat_0636c7f5b01f : RepeatDefect [(1, 3), (3, 4), (4, 4)]
    [(2, 3), (4, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-regulamentar/1984/90#art:1~2: suffix or variant, annex
theorem art_repeat_769e4d9c1e8b : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 168)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-regulamentar/1987/16#art:1~2: second text, amending text
theorem art_repeat_4478f75657f5 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 3)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-regulamentar/1995/23#art:1~2: annex
theorem art_repeat_fd61f3b3c01b : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 311)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-regulamentar/1995/34#art:1~2: annex
theorem art_repeat_9e5bd581d670 : RepeatDefect [(1, 1), (1, 2), (2, 4), (6, 6), (13, 13), (15, 15), (24, 24), (53, 56), (58, 60), (64, 66), (84, 87), (89, 96), (98, 98), (100, 100), (102, 102), (105, 105), (107, 109), (111, 114), (118, 118), (154, 157), (173, 173), (180, 180), (257, 257), (259, 259), (261, 261), (264, 264)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-regulamentar/1998/22-a#art:1~2: annex
theorem art_repeat_5929376f3158 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 48), (50, 105)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-regulamentar/2010/6#art:1~2: annex
theorem art_repeat_2fa36c98e79f : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 55)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-regulamentar/2015/4#art:2~2: amending text
theorem art_repeat_071c0b297af8 : RepeatDefect [(1, 2), (2, 5), (9, 12), (15, 16), (18, 18)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-regulamentar/2025/4#art:4~2: amending text
theorem art_repeat_585a46e23e08 : RepeatDefect [(1, 4), (4, 5), (5, 7)]
    [(3, 4), (5, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto/1960/42xxx/42895#art:1~2: annex
theorem art_repeat_60acf2b50525 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 108)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto/1960/42xxx/42983#art:76~2: suffix or variant
theorem art_repeat_526137e5d537 : RepeatDefect [(75, 76), (76, 77), (77, 79), (79, 79), (79, 79), (79, 79), (79, 79), (88, 88), (170, 171), (173, 173), (176, 177), (179, 180), (182, 192), (192, 192), (293, 293)]
    [(1, 76), (3, 77), (6, 79), (7, 79), (8, 79), (9, 79), (29, 192)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto/1960/43xxx/43081#art:4~2: amending text
theorem art_repeat_403c704fc7e2 : RepeatDefect [(2, 2), (4, 4), (4, 21), (23, 23)]
    [(1, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto/1962/44xxx/44223#art:171~2: suffix or variant
theorem art_repeat_4927f2addd7b : RepeatDefect [(170, 171), (171, 171)]
    [(1, 171)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto/1962/44xxx/44458#art:276~2: suffix or variant
theorem art_repeat_ca2d92a15b7e : RepeatDefect [(1, 2), (276, 276), (276, 276)]
    [(2, 276)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto/1963/44xxx/44996#art:2~2: second text
theorem art_repeat_33510dc4dc18 : RepeatDefect [(1, 2), (2, 3), (5, 5), (9, 23), (26, 28)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto/1963/45xxx/45232#art:3~2: amending text, annex
theorem art_repeat_69a594a55183 : RepeatDefect [(1, 3), (3, 4), (4, 14)]
    [(2, 3), (4, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto/1964/45xxx/45731#art:14~2: amending text
theorem art_repeat_55044e315758 : RepeatDefect [(1, 1), (5, 14), (14, 15), (36, 36)]
    [(10, 14)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto/1964/45xxx/45953#art:4~2: suffix or variant
theorem art_repeat_c26e2b5201e6 : RepeatDefect [(1, 2), (4, 4), (4, 4), (28, 28), (30, 30), (30, 34), (47, 47), (47, 48), (48, 48), (68, 68)]
    [(2, 4), (5, 30), (11, 47), (13, 48)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto/1964/46xxx/46138#art:2~2: annex
theorem art_repeat_becf0d7619d7 : RepeatDefect [(1, 2), (2, 2), (4, 7), (9, 12), (14, 15), (17, 18)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto/1965/46xxx/46386#art:2~2: second text (+ 1 more)
theorem art_repeat_c3a7c725c87e : RepeatDefect [(1, 2), (2, 3), (5, 5), (7, 29), (31, 33)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto/1967/47xxx/47780#art:2~2: second text
theorem art_repeat_66dd30f0a336 : RepeatDefect [(1, 2), (2, 3), (7, 29), (31, 33)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto/1967/48xxx/48163#art:97~2: suffix or variant
theorem art_repeat_2008bac7da3c : RepeatDefect [(1, 4), (93, 93), (97, 97), (97, 97)]
    [(5, 97)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto/1970/341#art:71~2: suffix or variant
theorem art_repeat_e62caaf97222 : RepeatDefect [(63, 71), (71, 71)]
    [(8, 71)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto/1970/513#art:1~2: annex
theorem art_repeat_6ec7f73a8ba5 : RepeatDefect [(1, 1), (1, 113)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto/1972/246#art:1~2: second text
theorem art_repeat_16f172f05512 : RepeatDefect [(1, 1), (1, 4), (6, 16)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto/1972/343#art:1~2: second text
theorem art_repeat_2f7dba740cc9 : RepeatDefect [(1, 1), (1, 12)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto/1973/140#art:1~2: second text
theorem art_repeat_a87d25b983b8 : RepeatDefect [(1, 1), (1, 2), (2, 5)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto/1974/460#art:1~2: second text
theorem art_repeat_f679aa3f6565 : RepeatDefect [(1, 1), (1, 6)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto/1976/117#art:28~2: amending text
theorem art_repeat_7e38844b2ce6 : RepeatDefect [(1, 28), (28, 63)]
    [(27, 28)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/resolucao-assembleia-republica/2004/17#art:2~2: suffix or variant (+ 1 read wrongly)
theorem art_repeat_cb876ea27a67 : RepeatDefect [(1, 2), (2, 2), (2, 4)]
    [(1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto/1995/24#art:1~2: second text
theorem art_repeat_3faec0fab5b3 : RepeatDefect [(1, 1), (1, 16)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto/1997/17#art:6~2: versions
theorem art_repeat_661b5fe756b3 : RepeatDefect [(6, 6), (6, 6), (22, 22)]
    [(0, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto/2018/16#art:2~2: amending text
theorem art_repeat_28fbc287b6ec : RepeatDefect [(1, 2), (2, 4), (4, 4), (4, 4), (4, 7), (7, 7), (10, 10), (17, 17)]
    [(1, 2), (4, 4), (5, 4), (6, 4), (10, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/despacho-normativo/2006/26#art:7~2: suffix or variant
theorem art_repeat_f0b975483747 : RepeatDefect [(5, 5), (7, 7), (7, 7)]
    [(1, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/despacho/1971/635229#art:80~2: suffix or variant
theorem art_repeat_82699cfb438c : RepeatDefect [(1, 58), (60, 80), (80, 86), (88, 143)]
    [(78, 80)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei-organica/1999/2#art:1~2: suffix or variant
theorem art_repeat_bbd805015d7c : RepeatDefect [(1, 1), (1, 1), (1, 5)]
    [(0, 1), (1, 1)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei-organica/2001/1#art:1~2: annex
theorem art_repeat_8b984b6baeec : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 45), (47, 48), (50, 208), (210, 211), (213, 231), (233, 235)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei-organica/2009/2#art:1~2: annex
theorem art_repeat_b56d67f81baa : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 139)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei-organica/2014/2#art:1~2: annex
theorem art_repeat_3766e4daea99 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 15)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei-organica/2014/4#art:1~2: annex
theorem art_repeat_bd591278c67d : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 36)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/1924/1xxx/1549#art:2~2: annex
theorem art_repeat_df4900626e9b : RepeatDefect [(2, 2), (2, 3), (5, 7), (9, 14), (18, 21), (23, 25)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/1948/1xxx/1937#art:46~2: suffix or variant
theorem art_repeat_5abd25124b8d : RepeatDefect [(1, 1), (3, 12), (14, 14), (17, 17), (19, 21), (23, 35), (37, 46), (46, 48), (50, 50)]
    [(38, 46)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/1980/19#art:1~2: annex
theorem art_repeat_9f3680fd8730 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 108)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/1985/44#art:13~2: suffix or variant
theorem art_repeat_67e8f6effb30 : RepeatDefect [(2, 2), (5, 5), (7, 13), (13, 14), (17, 17), (17, 17), (17, 17)]
    [(8, 13), (11, 17), (12, 17)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/1985/45#art:1~2: annex
theorem art_repeat_4a032b9e3101 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 25), (25, 26), (26, 27), (27, 28), (28, 29), (29, 30), (30, 31), (31, 32), (32, 33), (33, 34), (34, 35), (35, 36), (36, 37), (37, 38), (38, 39), (39, 40), (40, 41), (41, 42), (42, 43), (43, 44), (44, 45), (45, 46), (46, 47), (47, 48), (48, 49), (49, 50), (50, 51), (51, 52), (52, 53), (53, 54), (54, 55), (55, 56), (56, 57), (57, 58), (58, 59), (59, 60), (60, 61), (61, 62), (62, 63), (63, 64), (64, 65), (65, 66), (66, 67), (67, 68), (68, 69), (69, 70), (70, 71), (71, 72), (72, 73), (73, 74), (74, 75), (75, 76), (76, 77), (77, 78), (78, 79), (79, 80), (80, 81), (81, 82), (82, 83), (83, 84), (84, 85), (85, 86), (86, 87), (87, 88), (88, 89), (89, 90), (90, 91), (91, 92), (92, 93), (93, 217)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16), (32, 17), (34, 18), (36, 19), (38, 20), (40, 21), (42, 22), (44, 23), (46, 24), (48, 25), (50, 26), (52, 27), (54, 28), (56, 29), (58, 30), (60, 31), (62, 32), (64, 33), (66, 34), (68, 35), (70, 36), (72, 37), (74, 38), (76, 39), (78, 40), (80, 41), (82, 42), (84, 43), (86, 44), (88, 45), (90, 46), (92, 47), (94, 48), (96, 49), (98, 50), (100, 51), (102, 52), (104, 53), (106, 54), (108, 55), (110, 56), (112, 57), (114, 58), (116, 59), (118, 60), (120, 61), (122, 62), (124, 63), (126, 64), (128, 65), (130, 66), (132, 67), (134, 68), (136, 69), (138, 70), (140, 71), (142, 72), (144, 73), (146, 74), (148, 75), (150, 76), (152, 77), (154, 78), (156, 79), (158, 80), (160, 81), (162, 82), (164, 83), (166, 84), (168, 85), (170, 86), (172, 87), (174, 88), (176, 89), (178, 90), (180, 91), (182, 92), (184, 93)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/1991/110#art:1~2: annex
theorem art_repeat_dee619e23927 : RepeatDefect [(1, 1), (1, 5), (5, 40), (42, 102)]
    [(0, 1), (5, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/1999/114#art:8~2: amending text
theorem art_repeat_ff55e343b3e0 : RepeatDefect [(1, 8), (8, 9)]
    [(7, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/1999/130#art:1~2: annex
theorem art_repeat_8a42f6dd7ac9 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 25), (25, 26), (26, 27), (27, 28), (28, 29), (29, 30), (30, 31), (31, 32), (32, 33), (33, 34), (34, 35), (35, 36), (36, 37), (37, 38), (38, 39), (39, 40), (40, 41), (41, 42), (42, 43), (43, 44), (44, 45), (45, 46), (46, 47), (47, 48), (48, 49), (49, 50), (50, 51), (51, 52), (52, 53), (53, 54), (54, 55), (55, 56), (56, 57), (57, 58), (58, 59), (59, 60), (60, 61), (61, 62), (62, 63), (63, 64), (64, 65), (65, 66), (66, 67), (67, 68), (68, 69), (69, 70), (70, 71), (71, 72), (72, 154)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16), (32, 17), (34, 18), (36, 19), (38, 20), (40, 21), (42, 22), (44, 23), (46, 24), (48, 25), (50, 26), (52, 27), (54, 28), (56, 29), (58, 30), (60, 31), (62, 32), (64, 33), (66, 34), (68, 35), (70, 36), (72, 37), (74, 38), (76, 39), (78, 40), (80, 41), (82, 42), (84, 43), (86, 44), (88, 45), (90, 46), (92, 47), (94, 48), (96, 49), (98, 50), (100, 51), (102, 52), (104, 53), (106, 54), (108, 55), (110, 56), (112, 57), (114, 58), (116, 59), (118, 60), (120, 61), (122, 62), (124, 63), (126, 64), (128, 65), (130, 66), (132, 67), (134, 68), (136, 69), (138, 70), (140, 71), (142, 72)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/1999/145#art:1~2: annex
theorem art_repeat_01820eeb6c2c : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 31), (33, 133)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/1999/147#art:1~2: annex
theorem art_repeat_47b3f58c5dbc : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 43), (45, 46), (49, 66), (68, 126)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/1999/160#art:2~2: amending text
theorem art_repeat_99dec952b649 : RepeatDefect [(1, 2), (2, 3), (5, 5)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/1999/166#art:1~2: annex
theorem art_repeat_4b3585e51f8b : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 147), (149, 225)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/1999/168#art:1~2: annex
theorem art_repeat_83f7247b87ad : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 98)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2001/15#art:1~2: annex
theorem art_repeat_2ae3a6732f77 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 293)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2002/13#art:1~2: annex
theorem art_repeat_fc6e5447aeca : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 47), (49, 59), (61, 72), (74, 93)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2002/15#art:1~2: annex
theorem art_repeat_07b761a2fc1d : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 6), (6, 7), (7, 189), (191, 192)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (9, 6), (11, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2003/100#art:1~2: annex
theorem art_repeat_98f3ba607c6f : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 137)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2003/28#art:1~2: annex
theorem art_repeat_d45fa56d55f1 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 35), (37, 44), (46, 46), (48, 65)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2003/31#art:3~2: annex
theorem art_repeat_d172e7da796a : RepeatDefect [(1, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 27), (162, 173), (1973, 2002)]
    [(2, 3), (4, 4), (6, 5), (8, 6), (10, 7), (12, 8), (14, 9), (16, 10), (18, 11), (20, 12), (22, 13)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2004/31#art:1~2: annex
theorem art_repeat_fd41c671674a : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 19)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2006/6#art:15~2: suffix or variant
theorem art_repeat_9b278a81a3f4 : RepeatDefect [(1, 15), (15, 15), (15, 65), (1022, 1113)]
    [(14, 15), (15, 15)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2007/59#art:1~2: annex
theorem art_repeat_e809ddab9380 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 386)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2007/64#art:1~2: annex (+ 1 more)
theorem art_repeat_edbfc5366219 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 22)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2007/67#art:1~2: annex (+ 1 more)
theorem art_repeat_55ce4aa262a0 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 16)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2008/11#art:1~2: annex
theorem art_repeat_2b441a55f387 : RepeatDefect [(1, 1), (1, 2), (2, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 13)]
    [(0, 1), (2, 2), (5, 4), (7, 5), (9, 6), (11, 7), (13, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2008/47#art:1~2: annex
theorem art_repeat_b30912115027 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 104)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2008/57#art:1~2: annex
theorem art_repeat_b327bed564ba : RepeatDefect [(1, 1), (1, 4), (4, 6), (6, 48), (51, 112), (114, 118)]
    [(0, 1), (4, 4), (7, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2009/110#art:1~2: annex
theorem art_repeat_8b959cab00dd : RepeatDefect [(1, 1), (1, 2), (2, 4), (4, 5), (5, 6), (6, 32), (34, 54), (56, 66), (68, 112), (116, 278), (281, 284)]
    [(0, 1), (2, 2), (5, 4), (7, 5), (9, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2009/115#art:1~2: annex
theorem art_repeat_d61ea5feaa03 : RepeatDefect [(1, 1), (1, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 124), (126, 161), (163, 181), (183, 246)]
    [(0, 1), (3, 3), (5, 4), (7, 5), (9, 6), (11, 7), (13, 8), (15, 9), (17, 10)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2010/51#art:1~2: annex
theorem art_repeat_219280e6ad35 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 5), (5, 6), (6, 90)]
    [(0, 1), (2, 2), (4, 3), (7, 5), (9, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2011/23#art:1~2: annex
theorem art_repeat_78d7c766a161 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 15), (18, 22), (27, 27), (29, 49), (51, 100)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2011/54#art:1~2: annex
theorem art_repeat_9baf0f7c6dc9 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 32)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2012/24#art:1~2: annex
theorem art_repeat_6add5296d876 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 61)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2012/32#art:1~2: annex
theorem art_repeat_e2c71e6d05cb : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 7), (7, 8), (8, 9), (9, 84)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (11, 7), (13, 8), (15, 9)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2013/23#art:1~2: annex
theorem art_repeat_ca2d4ab98989 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 57), (59, 84)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2013/41#art:1~2: annex
theorem art_repeat_d72856867736 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 56), (58, 160), (162, 207), (209, 215), (217, 904), (906, 1139)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2013/67#art:1~2: annex
theorem art_repeat_6a227045406a : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 49)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2013/72#art:1~2: annex
theorem art_repeat_b24829cfdacf : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 123), (125, 189)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (9, 6), (11, 7), (13, 8), (15, 9), (17, 10), (19, 11), (21, 12)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2013/74#art:1~2: annex
theorem art_repeat_736dea9ffda6 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 80)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2014/10#art:1~2: annex
theorem art_repeat_e877a2694a5e : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 52)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2014/2#art:1~2: annex
theorem art_repeat_3b7c1c4b063e : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 92), (94, 105), (107, 135), (137, 143)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2014/3#art:1~2: annex
theorem art_repeat_ea798d06fe04 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 121)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2014/35#art:1~2: annex
theorem art_repeat_be376f2f9a60 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 25), (25, 26), (26, 27), (27, 28), (28, 29), (29, 30), (30, 31), (31, 32), (32, 33), (33, 34), (34, 35), (35, 36), (36, 37), (37, 38), (38, 40), (40, 41), (41, 42), (42, 43), (43, 44), (44, 244), (276, 310), (314, 406)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (11, 7), (13, 8), (15, 9), (17, 10), (19, 11), (21, 12), (24, 14), (26, 15), (28, 16), (30, 17), (32, 18), (34, 19), (36, 20), (38, 21), (40, 22), (42, 23), (44, 24), (46, 25), (48, 26), (50, 27), (52, 28), (54, 29), (56, 30), (58, 31), (60, 32), (62, 33), (64, 34), (66, 35), (68, 36), (70, 37), (72, 38), (75, 40), (77, 41), (79, 42), (81, 43), (83, 44)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2014/36#art:1~2: annex
theorem art_repeat_a77f6d5a61c6 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 11)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2014/68#art:1~2: annex
theorem art_repeat_c3f6efe1c900 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 45)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2014/82-e#art:1~2: annex
theorem art_repeat_478540f3aceb : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 153)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16), (32, 17), (34, 18), (36, 19)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2015/117#art:1~2: annex
theorem art_repeat_4597a5913d7a : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 32)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2015/130#art:1~2: annex
theorem art_repeat_928c2d66178b : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 29)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2015/136#art:6~2: amending text
theorem art_repeat_281e7ea6f16a : RepeatDefect [(1, 6), (6, 7)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2015/140#art:1~2: annex
theorem art_repeat_fa2739a7e039 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 24), (26, 42), (45, 50), (52, 62), (64, 82), (84, 112), (115, 183), (185, 186), (188, 191)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2015/141#art:1~2: annex
theorem art_repeat_cb1563a6fb55 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 67)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2015/143#art:1~2: annex
theorem art_repeat_32aa4be3ec3c : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 14), (17, 90)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2015/145#art:1~2: annex
theorem art_repeat_66b85caa67e1 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 72), (74, 93), (95, 199), (201, 209), (211, 212), (223, 227)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2015/148#art:1~2: annex
theorem art_repeat_aa079d1e14ee : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 22), (25, 31), (36, 46), (48, 51)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2015/151#art:1~2: annex
theorem art_repeat_f9133c2b5752 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 76)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2015/154#art:1~2: annex
theorem art_repeat_1af44fa6bfce : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 94), (96, 127), (129, 211), (224, 227)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2015/34#art:1~2: annex
theorem art_repeat_08a238618582 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 79)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2015/4#art:1~2: annex
theorem art_repeat_b362e40a31f8 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 225)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2015/52#art:1~2: annex
theorem art_repeat_8b537796d272 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 53)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16), (32, 17)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2015/98#art:1~2: annex
theorem art_repeat_0341c5ddb067 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 16), (19, 20), (22, 22), (24, 32), (34, 36), (38, 47), (52, 54), (62, 69), (71, 76), (91, 97), (99, 103), (105, 111), (113, 114)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2017/51#art:1~2: annex
theorem art_repeat_b28ff6b19bcf : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 28)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2017/76#art:1~2: annex
theorem art_repeat_3d9ff3796638 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 46)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2017/89#art:1~2: annex (+ 1 more)
theorem art_repeat_7ead459157ad : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 25), (25, 39)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16), (32, 17), (34, 18), (36, 19), (38, 20), (40, 21), (42, 22), (44, 23), (46, 24), (48, 25)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2018/35#art:1~2: annex
theorem art_repeat_535a79ad732c : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 31)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2019/113#art:1~2: annex
theorem art_repeat_e66d81c7c692 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 53)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2019/116#art:1~2: annex
theorem art_repeat_918227b0f746 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 41)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2019/121#art:1~2: annex
theorem art_repeat_e322ee5fe307 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 9), (9, 36), (41, 113)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (15, 9)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2019/122#art:1~2: annex
theorem art_repeat_997eb0fc4f0e : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 36), (41, 113)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2019/73#art:1~2: annex
theorem art_repeat_8f3a09ca1b90 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 9), (14, 36)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2020/27#art:1~2: annex
theorem art_repeat_a23c490c7c14 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 231)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2020/42#art:7~2: suffix or variant
theorem art_repeat_2d5b202013f3 : RepeatDefect [(1, 2), (7, 7), (7, 7), (7, 7)]
    [(2, 7), (3, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2020/73#art:1~2: annex
theorem art_repeat_f4ced3d7a023 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 65)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2021/36#art:1~2: annex
theorem art_repeat_324bbe00af2a : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 36)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16), (32, 17), (34, 18), (36, 19), (38, 20)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2022/16#art:1~2: annex
theorem art_repeat_1a3b10dfb0aa : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 58), (66, 189)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2022/18#art:1~2: annex
theorem art_repeat_70141a042890 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 220)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2026/5-a#art:1~2: annex
theorem art_repeat_04faa9f81e22 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 18), (20, 21)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1962/19xxx/19175#art:86~2: suffix or variant
theorem art_repeat_71e0ec97e14a : RepeatDefect [(9, 9), (21, 21), (40, 40), (55, 55), (85, 86), (86, 86)]
    [(5, 86)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1962/19xxx/19181#art:86~2: suffix or variant
theorem art_repeat_715855a58e55 : RepeatDefect [(9, 9), (21, 21), (50, 50), (55, 55), (85, 86), (86, 86)]
    [(5, 86)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1962/19xxx/19344#art:1441~2: annex
theorem art_repeat_2afbd33e2de3 : RepeatDefect [(1441, 1441), (1441, 1441)]
    [(0, 1441)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1963/20xxx/20268#art:1~2: versions
theorem art_repeat_37bfe8eaba07 : RepeatDefect [(1, 1), (1, 1), (14, 14)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1964/20xxx/20694#art:31~2: suffix or variant
theorem art_repeat_7f743fb6c55a : RepeatDefect [(20, 20), (22, 26), (31, 31), (31, 31), (39, 39), (44, 44), (44, 44), (44, 44), (44, 44), (61, 62), (62, 62), (62, 63), (63, 63), (63, 63), (67, 69), (69, 69), (69, 69)]
    [(6, 31), (9, 44), (10, 44), (11, 44), (14, 62), (15, 62), (17, 63), (18, 63), (22, 69), (23, 69)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1965/21xxx/21659#art:60~2: suffix or variant
theorem art_repeat_f787e25a4ad4 : RepeatDefect [(60, 60), (60, 60), (60, 61), (63, 63), (63, 63), (68, 68), (68, 69), (80, 80), (80, 81), (86, 86), (86, 86), (86, 86), (86, 86), (86, 86), (86, 86), (86, 86), (86, 86), (86, 86)]
    [(0, 60), (1, 60), (4, 63), (6, 68), (9, 80), (12, 86), (13, 86), (14, 86), (15, 86), (16, 86), (17, 86), (18, 86), (19, 86)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1965/21xxx/21689#art:82~2: suffix or variant
theorem art_repeat_300efc978367 : RepeatDefect [(26, 27), (30, 30), (50, 50), (58, 58), (72, 73), (82, 82), (82, 82), (134, 134), (171, 171)]
    [(7, 82)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1966/22xxx/22414#art:184~2: suffix or variant
theorem art_repeat_3a9c7c76c37e : RepeatDefect [(184, 184), (184, 184)]
    [(0, 184)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1968/23xxx/23512#art:1~2: budget headings
theorem art_repeat_5efbc37e51a4 : RepeatDefect [(1, 1), (1, 3), (8, 8), (10, 10), (12, 13)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1968/23xxx/23576#art:73~2: annex
theorem art_repeat_75de7f6e4248 : RepeatDefect [(73, 73), (73, 73), (73, 73), (73, 73)]
    [(0, 73), (1, 73), (2, 73)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1969/24xxx/24243#art:30~2: suffix or variant
theorem art_repeat_09e6fee594e2 : RepeatDefect [(1, 1), (5, 5), (7, 8), (20, 21), (23, 24), (27, 27), (30, 30), (30, 32), (49, 49), (52, 53), (55, 56), (63, 64), (66, 66), (70, 71), (73, 74), (94, 94), (112, 112), (121, 121), (125, 128), (137, 137), (155, 155), (165, 165), (170, 170), (172, 172), (215, 215), (217, 217), (226, 227), (229, 229), (233, 233), (236, 236), (248, 249), (249, 250), (262, 262), (277, 277), (284, 284), (293, 293), (295, 295), (317, 317), (320, 323), (329, 332), (337, 337), (339, 340), (358, 358), (438, 441), (443, 443), (446, 450)]
    [(9, 30), (45, 249)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1969/24xxx/24293#art:60~2: suffix or variant
theorem art_repeat_6e6c6b8ecd89 : RepeatDefect [(60, 60), (60, 60), (120, 120)]
    [(0, 60)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1969/24xxx/24456#art:31~2: suffix or variant
theorem art_repeat_fb5ff1f33ee5 : RepeatDefect [(31, 31), (31, 31), (63, 63), (63, 63), (66, 66), (66, 66), (66, 66), (66, 66), (86, 86)]
    [(0, 31), (2, 63), (4, 66), (5, 66), (6, 66)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1969/24xxx/24493#art:2032~2: annex
theorem art_repeat_ae474497a59a : RepeatDefect [(2032, 2032), (2032, 2033)]
    [(0, 2032)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1970/471#art:20~2: suffix or variant
theorem art_repeat_b8a20af03c35 : RepeatDefect [(9, 9), (12, 13), (18, 18), (20, 20), (20, 21), (23, 23), (23, 23), (30, 32), (35, 35), (35, 35), (37, 37), (41, 42), (46, 46), (51, 51), (57, 58), (65, 67), (71, 72), (75, 75), (77, 78), (81, 81), (86, 86), (86, 86), (90, 91), (93, 93), (93, 93), (93, 94), (94, 94), (107, 107)]
    [(4, 20), (7, 23), (12, 35), (30, 86), (34, 93), (35, 93), (37, 94)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1971/113#art:166~2: suffix or variant
theorem art_repeat_5ef619041ca4 : RepeatDefect [(164, 166), (166, 166), (166, 166), (181, 181), (188, 188)]
    [(2, 166), (3, 166)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1971/441#art:97~2: suffix or variant
theorem art_repeat_2f6debc6ef80 : RepeatDefect [(66, 66), (69, 69), (97, 97), (97, 97)]
    [(2, 97)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1971/709#art:13~2: suffix or variant
theorem art_repeat_859f6ea36e70 : RepeatDefect [(13, 13), (13, 13)]
    [(0, 13)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1971/91#art:5~2: suffix or variant
theorem art_repeat_392fcdffc463 : RepeatDefect [(2, 2), (4, 5), (5, 7), (12, 13), (15, 16), (19, 19), (21, 21), (24, 31), (31, 31), (34, 37), (40, 40), (42, 42), (44, 44), (46, 47), (50, 50), (53, 53), (53, 53), (55, 56), (58, 59), (59, 62), (64, 64), (66, 66), (68, 68), (71, 73), (82, 82), (82, 85), (90, 90), (90, 92), (116, 117), (123, 125), (129, 131), (134, 134), (136, 138), (140, 142), (145, 145), (151, 152), (154, 154), (158, 158), (161, 166), (168, 177), (180, 182), (190, 191), (193, 198), (200, 200), (205, 205), (207, 207), (209, 209)]
    [(2, 5), (19, 31), (31, 53), (36, 59), (47, 82), (52, 90)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1972/219#art:40~2: suffix or variant
theorem art_repeat_284af58fa7c3 : RepeatDefect [(2, 4), (6, 7), (10, 10), (12, 16), (18, 18), (23, 23), (25, 25), (28, 28), (31, 31), (33, 34), (36, 40), (40, 40), (40, 40), (43, 43), (45, 50), (50, 50), (50, 50), (50, 50), (50, 50), (50, 50), (50, 50), (50, 53), (56, 56), (58, 58), (63, 64), (70, 71), (73, 73), (80, 80), (83, 83), (101, 102), (104, 105), (111, 112), (117, 117), (119, 119), (121, 123), (125, 127), (129, 130), (134, 134), (136, 136), (138, 140), (143, 146), (150, 153), (156, 157), (159, 159), (164, 166), (166, 166), (166, 166), (169, 171), (174, 176), (181, 181), (188, 188), (202, 210), (215, 215), (225, 225), (228, 230), (230, 230), (230, 230), (230, 230), (230, 230), (230, 230), (230, 230), (230, 230), (230, 230), (230, 230), (230, 230), (230, 230)]
    [(22, 40), (23, 40), (31, 50), (32, 50), (33, 50), (34, 50), (35, 50), (36, 50), (37, 50), (85, 166), (86, 166), (109, 230), (110, 230), (111, 230), (112, 230), (113, 230), (114, 230), (115, 230), (116, 230), (117, 230), (118, 230), (119, 230)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1972/266#art:62~2: suffix or variant
theorem art_repeat_030c06b836e3 : RepeatDefect [(60, 62), (62, 62), (62, 62), (62, 62), (70, 70)]
    [(2, 62), (3, 62), (4, 62)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1973/724#art:353~2: budget headings
theorem art_repeat_406353de0548 : RepeatDefect [(353, 353), (353, 353)]
    [(0, 353)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1974/214#art:93~2: suffix or variant
theorem art_repeat_dc96be0395f6 : RepeatDefect [(78, 78), (93, 93), (93, 93)]
    [(1, 93)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1974/221#art:53~2: suffix or variant, amending text
theorem art_repeat_4973d3ab25b0 : RepeatDefect [(53, 53), (53, 53), (91, 91), (91, 91), (130, 130)]
    [(0, 53), (2, 91)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1974/617#art:13~2: suffix or variant
theorem art_repeat_87ed53a6b24d : RepeatDefect [(10, 10), (13, 13), (13, 13)]
    [(1, 13)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1975/338-a#art:158~2: suffix or variant
theorem art_repeat_f7e3efece3d3 : RepeatDefect [(126, 127), (146, 146), (158, 158), (158, 158)]
    [(3, 158)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1975/380#art:133~2: suffix or variant
theorem art_repeat_8a58502e89c2 : RepeatDefect [(2, 2), (4, 4), (133, 133), (133, 133)]
    [(2, 133)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1976/4#art:158~2: suffix or variant
theorem art_repeat_3abd58deeafc : RepeatDefect [(16, 16), (38, 39), (41, 42), (70, 70), (98, 100), (104, 105), (155, 158), (158, 160)]
    [(14, 158)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1976/678#art:163~2: suffix or variant
theorem art_repeat_b4bb14355d85 : RepeatDefect [(163, 163), (163, 163), (163, 163), (163, 163), (163, 163), (163, 163)]
    [(0, 163), (1, 163), (2, 163), (3, 163), (4, 163)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1978/30#art:133~2: suffix or variant
theorem art_repeat_7d60ee128fb3 : RepeatDefect [(4, 4), (133, 133), (133, 133)]
    [(1, 133)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1979/467#art:79~2: suffix or variant
theorem art_repeat_b796ba9bb70e : RepeatDefect [(75, 79), (79, 79), (79, 79), (79, 79), (83, 84), (99, 99), (116, 116), (182, 182)]
    [(4, 79), (5, 79), (6, 79)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1980/600#art:82~2: suffix or variant
theorem art_repeat_87a726355bf9 : RepeatDefect [(8, 8), (82, 82), (82, 82)]
    [(1, 82)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1982/358#art:102~2: suffix or variant
theorem art_repeat_61f3008a0174 : RepeatDefect [(4, 4), (16, 16), (22, 22), (30, 30), (35, 35), (41, 41), (45, 47), (58, 60), (63, 64), (84, 84), (89, 89), (91, 91), (102, 102), (102, 102), (102, 102)]
    [(17, 102), (18, 102)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1985/881#art:34~2: suffix or variant
theorem art_repeat_1bd07b7853ab : RepeatDefect [(34, 34), (34, 34), (36, 38), (43, 46), (54, 54), (56, 57), (74, 74), (76, 78), (82, 83), (89, 91), (191, 191)]
    [(0, 34)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1986/286-a#art:34~2: suffix or variant
theorem art_repeat_e4dd9482f780 : RepeatDefect [(31, 32), (34, 34), (34, 34), (34, 35), (37, 38), (42, 42), (49, 49), (51, 51), (54, 55), (59, 59)]
    [(2, 34), (3, 34)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1986/30-a#art:13~2: suffix or variant
theorem art_repeat_513bb3625d68 : RepeatDefect [(11, 11), (13, 13), (13, 13)]
    [(1, 13)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1986/729#art:12~2: suffix or variant (+ 9 more)
theorem art_repeat_3010320d2e87 : RepeatDefect [(5, 5), (12, 12), (12, 12)]
    [(1, 12)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1986/736#art:15~2: suffix or variant (+ 2 more)
theorem art_repeat_821025bb9f86 : RepeatDefect [(5, 5), (15, 15), (15, 15)]
    [(1, 15)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1986/741#art:12~2: suffix or variant
theorem art_repeat_b2c6cdc55c57 : RepeatDefect [(5, 5), (12, 12), (12, 12), (12, 12)]
    [(1, 12), (2, 12)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1987/524#art:45~2: suffix or variant
theorem art_repeat_d94b72d36b42 : RepeatDefect [(24, 24), (35, 35), (38, 38), (40, 40), (43, 43), (45, 45), (45, 45), (50, 50), (54, 54), (66, 66)]
    [(5, 45)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1990/811#art:11~2: suffix or variant (+ 1 more)
theorem art_repeat_0af0c5371ca6 : RepeatDefect [(11, 11), (11, 11)]
    [(0, 11)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1992/1xxx/1108#art:10~2: second text
theorem art_repeat_f8bd0f9db628 : RepeatDefect [(10, 10), (10, 10), (15, 15)]
    [(0, 10)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1993/344#art:16~2: suffix or variant (+ 3 more)
theorem art_repeat_938b73aab9fb : RepeatDefect [(5, 5), (16, 16), (16, 16)]
    [(1, 16)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1993/4#art:19~2: suffix or variant
theorem art_repeat_4652be134761 : RepeatDefect [(13, 13), (19, 19), (19, 19)]
    [(1, 19)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1995/372#art:9~2: suffix or variant
theorem art_repeat_461994cf0f73 : RepeatDefect [(4, 4), (6, 9), (9, 9), (11, 11), (14, 15), (18, 18), (18, 18)]
    [(4, 9), (9, 18)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2001/454#art:8~2: suffix or variant
theorem art_repeat_59e662794984 : RepeatDefect [(1, 8), (8, 40)]
    [(7, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2003/191#art:19~2: suffix or variant
theorem art_repeat_f429fd232829 : RepeatDefect [(3, 3), (6, 6), (9, 9), (11, 14), (19, 19), (19, 19)]
    [(7, 19)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2005/230#art:6~2: suffix or variant
theorem art_repeat_0f009f1eb1e1 : RepeatDefect [(2, 3), (5, 6), (6, 9), (12, 13), (15, 15), (15, 16), (16, 18), (21, 22)]
    [(3, 6), (10, 15), (12, 16)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2006/1xxx/1228#art:1~2: annex (+ 1 more)
theorem art_repeat_382199ec858b : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 20)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2006/1xxx/1230#art:1~2: annex
theorem art_repeat_4076603a3837 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 49), (51, 52)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2006/1xxx/1358#art:6~2: suffix or variant
theorem art_repeat_a2288a17f881 : RepeatDefect [(5, 6), (6, 8), (10, 11), (15, 16), (20, 20), (22, 23)]
    [(1, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2007/139#art:1~2: annex
theorem art_repeat_186e6504b5eb : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 33)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2008/172#art:1~2: annex (+ 1 more)
theorem art_repeat_933ee232d3c2 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 14)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2008/229-b#art:1~2: annex
theorem art_repeat_ee13becac88b : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 9), (11, 29)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2008/232-a#art:1~2: annex
theorem art_repeat_76e0fd503497 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 94)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2008/392-a#art:1~2: annex
theorem art_repeat_cea208a13d21 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 26)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2008/596-d#art:1~2: annex (+ 1 more)
theorem art_repeat_ae83a2aafffa : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 21)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2008/68-b#art:1~2: annex (+ 1 more)
theorem art_repeat_28249ff850f7 : RepeatDefect [(1, 1), (1, 2), (2, 12)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2008/710#art:1~2: annex (+ 1 more)
theorem art_repeat_e8704b44fe77 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 11)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2009/1xxx/1194#art:1~2: annex
theorem art_repeat_db157d6a3524 : RepeatDefect [(1, 1), (1, 2), (2, 50)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2009/260#art:1~2: annex
theorem art_repeat_e52c65d93dd5 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 12)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2009/293#art:1~2: annex (+ 1 more)
theorem art_repeat_11ded6a88694 : RepeatDefect [(1, 1), (1, 2), (2, 15)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2009/353-c#art:2~2: amending text
theorem art_repeat_7926e40aafd3 : RepeatDefect [(1, 2), (2, 3), (5, 5), (7, 7), (9, 11), (13, 15), (17, 19), (23, 23), (26, 26)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2009/481#art:1~2: annex
theorem art_repeat_28427c288a8b : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 31)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2010/1xxx/1234#art:1~2: second text
theorem art_repeat_b5bedfe06edc : RepeatDefect [(1, 1), (1, 1), (3, 3), (5, 5), (7, 7), (9, 10), (13, 24), (26, 41), (43, 54), (56, 61), (63, 68), (70, 75), (77, 83), (86, 87), (90, 91), (93, 94)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2010/238#art:1~2: annex
theorem art_repeat_215ac71b1ba9 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 15)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2010/501#art:1~2: annex
theorem art_repeat_f827b6ee3384 : RepeatDefect [(1, 1), (1, 2), (2, 22)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2010/829#art:1~2: annex
theorem art_repeat_138ffbb0507d : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 24)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2010/94#art:1~2: annex (+ 1 more)
theorem art_repeat_7e60544d2882 : RepeatDefect [(1, 1), (1, 2), (2, 17)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2011/119#art:1~2: annex
theorem art_repeat_f6218936ed76 : RepeatDefect [(1, 1), (1, 2), (2, 2), (4, 11)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2011/142#art:1~2: annex
theorem art_repeat_100ebe2e2d01 : RepeatDefect [(1, 1), (1, 2), (2, 67)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2012/11#art:1~2: annex
theorem art_repeat_de67773e428a : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 23)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2012/194#art:1~2: annex
theorem art_repeat_74ea9d08c4ce : RepeatDefect [(1, 1), (1, 2), (2, 3), (5, 9)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2012/202#art:1~2: annex
theorem art_repeat_0ca82ee9b906 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 25)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2012/268-a#art:1~2: annex
theorem art_repeat_2622dc2d8506 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 9)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2012/386#art:1~2: annex (+ 1 more)
theorem art_repeat_56740930dd19 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 7)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2012/423#art:1~2: annex
theorem art_repeat_b40a35429b6f : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 11)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2013/115#art:1~2: annex
theorem art_repeat_5698c9604c11 : RepeatDefect [(1, 1), (1, 2), (2, 4), (4, 23)]
    [(0, 1), (2, 2), (5, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2013/207-a#art:1~2: annex
theorem art_repeat_8f3864602fb4 : RepeatDefect [(1, 1), (1, 2), (2, 4), (6, 6), (8, 9), (19, 19)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2013/242#art:1~2: annex
theorem art_repeat_75f8e27228a1 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 22)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2014/136-a#art:2~2: amending text, suffix or variant
theorem art_repeat_6b8e14397526 : RepeatDefect [(1, 2), (2, 3), (5, 8), (8, 9), (11, 11), (13, 14), (17, 17)]
    [(1, 2), (7, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2014/153#art:1~2: second text
theorem art_repeat_67916acab0f3 : RepeatDefect [(1, 1), (1, 24)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2014/194#art:1~2: annex
theorem art_repeat_ed0f7f612688 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 14)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2014/231#art:1~2: annex
theorem art_repeat_771c1862a2d7 : RepeatDefect [(1, 1), (1, 2), (2, 18)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2014/260#art:1~2: annex
theorem art_repeat_2147083bf0e3 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 31), (33, 43), (45, 45), (50, 53)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2014/263#art:1~2: annex
theorem art_repeat_454521adb999 : RepeatDefect [(1, 1), (1, 2), (2, 10)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2014/278-b#art:3~2: amending text
theorem art_repeat_68d695a62ea8 : RepeatDefect [(1, 3), (3, 4), (4, 6)]
    [(2, 3), (4, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2014/65#art:1~2: annex
theorem art_repeat_39c0594e1613 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 34)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2014/8#art:1~2: annex
theorem art_repeat_9dd8fa2771f1 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 23)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2015/150#art:1~2: annex
theorem art_repeat_bbc95fc99953 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 6)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2015/173#art:1~2: annex
theorem art_repeat_4cffae16cc24 : RepeatDefect [(1, 1), (1, 2), (2, 30)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2015/181-d#art:1~2: annex
theorem art_repeat_bcc213fdb84e : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 26)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2015/187#art:1~2: annex
theorem art_repeat_8889b4b0e4a5 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 24)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2015/311#art:1~2: annex
theorem art_repeat_c4756194d69f : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 25), (25, 26), (26, 36)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16), (32, 17), (34, 18), (36, 19), (38, 20), (40, 21), (42, 22), (44, 23), (47, 25), (49, 26)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2015/326#art:1~2: annex
theorem art_repeat_4c75301acea5 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 8)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2015/57#art:1~2: annex
theorem art_repeat_8fdec939b06f : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 35)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2015/60-a#art:1~2: annex
theorem art_repeat_749ebf45b770 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 5), (5, 6), (6, 7), (7, 24)]
    [(0, 1), (2, 2), (4, 3), (7, 5), (9, 6), (11, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2015/77#art:1~2: annex
theorem art_repeat_76322062cbea : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 40)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2017/282#art:2~2: amending text
theorem art_repeat_9022055f02e8 : RepeatDefect [(1, 2), (2, 2), (7, 7)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2018/111#art:4~2: amending text
theorem art_repeat_e9c7b8c02c86 : RepeatDefect [(1, 4), (4, 4), (4, 5)]
    [(3, 4), (4, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2018/316#art:30~2: suffix or variant
theorem art_repeat_3decae637e0d : RepeatDefect [(1, 2), (10, 10), (12, 12), (26, 26), (30, 30), (30, 30), (30, 32), (35, 35), (63, 63), (71, 71), (79, 79), (85, 85), (89, 89), (107, 107), (113, 113), (118, 118), (120, 120), (127, 127), (131, 132), (145, 145)]
    [(5, 30), (6, 30)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2019/227#art:20~2: suffix or variant
theorem art_repeat_d169ef577ec3 : RepeatDefect [(1, 2), (5, 6), (8, 9), (11, 13), (15, 16), (20, 20), (20, 24), (26, 27), (31, 31), (34, 35)]
    [(11, 20)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/2024/159-1#art:2~2: amending text (+ 1 more)
theorem art_repeat_0a2cee7b9a01 : RepeatDefect [(1, 2), (2, 3), (3, 3)]
    [(1, 2), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/rectificacao/1962/519025#art:48~2: amending text
theorem art_repeat_8f17958d367d : RepeatDefect [(48, 48), (48, 48)]
    [(0, 48)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/rectificacao/1965/510000#art:343~2: amending text
theorem art_repeat_70f20f5ad844 : RepeatDefect [(343, 343), (343, 343)]
    [(0, 343)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/rectificacao/1970/147219#art:7~2: amending text
theorem art_repeat_12cbef47ebf5 : RepeatDefect [(7, 7), (7, 7), (46, 46), (46, 47), (47, 47), (54, 54), (54, 54)]
    [(0, 7), (2, 46), (4, 47), (6, 54)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/rectificacao/1970/229148#art:469~2: amending text
theorem art_repeat_f1b93e82d983 : RepeatDefect [(469, 469), (469, 469), (661, 661), (661, 661)]
    [(0, 469), (2, 661)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/rectificacao/1973/683267#art:2~2: amending text
theorem art_repeat_4035c6f70459 : RepeatDefect [(2, 2), (2, 2), (15, 15), (15, 15), (17, 17), (17, 17), (35, 35), (35, 35), (42, 42), (42, 42), (58, 58), (58, 58), (79, 79), (79, 79)]
    [(0, 2), (2, 15), (4, 17), (6, 35), (8, 42), (10, 58), (12, 79)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/rectificacao/1975/159302#art:22~2: amending text
theorem art_repeat_0d5aa23f55c1 : RepeatDefect [(22, 22), (22, 22)]
    [(0, 22)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/rectificacao/1995/2#art:5~2: amending text
theorem art_repeat_2e6cfab73dbd : RepeatDefect [(5, 5), (5, 5)]
    [(0, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/resolucao-assembleia-republica/1994/38#art:1~2: second text
theorem art_repeat_e8b12ae79192 : RepeatDefect [(1, 1), (1, 17)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/resolucao-assembleia-republica/1998/37#art:1~2: second text
theorem art_repeat_2823e0e7a78d : RepeatDefect [(1, 1), (1, 19)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/resolucao-assembleia-republica/2012/147#art:4~2: suffix or variant
theorem art_repeat_a7e183f03b6c : RepeatDefect [(1, 4), (4, 29)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/resolucao-assembleia-republica/2013/81-a#art:20~2: suffix or variant
theorem art_repeat_315c03490952 : RepeatDefect [(1, 20), (20, 250)]
    [(19, 20)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/resolucao-assembleia-republica/2015/29#art:38~2: suffix or variant
theorem art_repeat_b960bcb088e4 : RepeatDefect [(1, 2), (38, 38), (38, 38)]
    [(2, 38)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/resolucao-assembleia-republica/2015/41-a#art:45~2: suffix or variant
theorem art_repeat_fed7b8b6e24f : RepeatDefect [(1, 45), (45, 50), (50, 486)]
    [(44, 45), (50, 50)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/resolucao-assembleia-republica/2016/235#art:3~2: suffix or variant
theorem art_repeat_a71ba9aa874a : RepeatDefect [(1, 3), (3, 30)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/resolucao-assembleia-republica/2017/28#art:54~2: suffix or variant
theorem art_repeat_e017b3ddc7d4 : RepeatDefect [(1, 54), (54, 287)]
    [(53, 54)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/resolucao-conselho-ministros/1997/195#art:13~2: suffix or variant
theorem art_repeat_196b2b5425a7 : RepeatDefect [(12, 13), (13, 17), (17, 18)]
    [(1, 13), (6, 17)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/resolucao-conselho-ministros/1997/96#art:6~2: suffix or variant
theorem art_repeat_f61607717de0 : RepeatDefect [(1, 6), (6, 6), (6, 35), (35, 88), (88, 99)]
    [(5, 6), (6, 6), (36, 35), (90, 88)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/resolucao-conselho-ministros/1999/100#art:25~2: suffix or variant
theorem art_repeat_143128b6893e : RepeatDefect [(25, 25), (25, 28), (28, 29), (29, 38), (38, 38), (38, 38), (48, 55)]
    [(0, 25), (4, 28), (6, 29), (16, 38), (17, 38)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/resolucao-conselho-ministros/2001/16#art:11~2: suffix or variant
theorem art_repeat_6510a7d1335d : RepeatDefect [(1, 3), (5, 5), (9, 9), (11, 11), (11, 12), (22, 23)]
    [(5, 11)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/resolucao-conselho-ministros/2001/50#art:22~2: suffix or variant
theorem art_repeat_81cadfdc831d : RepeatDefect [(10, 10), (15, 15), (18, 18), (21, 22), (22, 23), (44, 44), (52, 53), (69, 69)]
    [(4, 22)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/resolucao-conselho-ministros/2003/67#art:30~2: suffix or variant
theorem art_repeat_ffb74df3cfe1 : RepeatDefect [(1, 2), (30, 30), (30, 31), (34, 38), (48, 49)]
    [(2, 30)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto/2014/5#text: amending text; list corrected: cut where another list begins (+ 1 read wrongly)
theorem par_repeat_b90cf1115629 : RepeatDefect [(6, 7), (7, 7)]
    [(1, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei-constitucional/1982/1#art:33: amending text; list corrected: cut where another list begins
theorem par_jump_cb1f51af5a5f : JumpDefect [(3, 3), (6, 6)]
    [(0, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/aviso/1971/445542#art:20~2: versions
theorem art_repeat_b701a8fa42ae : RepeatDefect [(20, 20), (20, 20), (20, 20)]
    [(0, 20), (1, 20)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/aviso/1975/402878#art:23~2: versions
theorem art_repeat_fad84597d5b0 : RepeatDefect [(23, 23), (23, 23), (23, 23)]
    [(0, 23), (1, 23)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/2022/23-a#art:1~2: annex, suffix or variant
theorem art_repeat_88ff437b4b04 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 116), (116, 116), (116, 116), (116, 116), (116, 116), (116, 116), (116, 116), (116, 116), (116, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 138), (138, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 199), (199, 199), (199, 199), (199, 199), (199, 199), (199, 232)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16), (32, 17), (132, 116), (133, 116), (134, 116), (135, 116), (136, 116), (137, 116), (138, 116), (139, 116), (162, 138), (163, 138), (164, 138), (165, 138), (166, 138), (167, 138), (168, 138), (169, 138), (170, 138), (171, 138), (172, 138), (173, 138), (174, 138), (175, 138), (176, 138), (177, 138), (178, 138), (179, 138), (180, 138), (181, 138), (182, 138), (183, 138), (184, 138), (185, 138), (186, 138), (187, 138), (188, 138), (189, 138), (190, 138), (191, 138), (192, 138), (193, 138), (194, 138), (195, 138), (196, 138), (197, 138), (198, 138), (199, 138), (200, 138), (201, 138), (202, 138), (203, 138), (211, 145), (212, 145), (213, 145), (214, 145), (215, 145), (216, 145), (217, 145), (218, 145), (219, 145), (220, 145), (221, 145), (222, 145), (223, 145), (224, 145), (225, 145), (226, 145), (227, 145), (228, 145), (229, 145), (230, 145), (231, 145), (286, 199), (287, 199), (288, 199), (289, 199), (290, 199)] := repeatDefect _ _ (by decide +kernel)

/-! ## Dates that do not exist, without a linked error record (25)

The date is printed as stated and is not in the calendar. No error is claimed here: the slip may be in the held copy,
or the text quotes the date to correct it. The provisions are not named. -/
theorem date_1966_6_31 : NoSuchDate 1966 6 31 30 := noSuchDate (by decide)
theorem date_1991_2_31 : NoSuchDate 1991 2 31 28 := noSuchDate (by decide)
theorem date_2002_2_29 : NoSuchDate 2002 2 29 28 := noSuchDate (by decide)
theorem date_2007_2_29 : NoSuchDate 2007 2 29 28 := noSuchDate (by decide)
theorem date_1991_11_31 : NoSuchDate 1991 11 31 30 := noSuchDate (by decide)
theorem date_1979_2_29 : NoSuchDate 1979 2 29 28 := noSuchDate (by decide)
theorem date_1982_2_31 : NoSuchDate 1982 2 31 28 := noSuchDate (by decide)
theorem date_1956_6_31 : NoSuchDate 1956 6 31 30 := noSuchDate (by decide)
theorem date_1978_6_31 : NoSuchDate 1978 6 31 30 := noSuchDate (by decide)
theorem date_1992_6_31 : NoSuchDate 1992 6 31 30 := noSuchDate (by decide)
theorem date_1997_9_31 : NoSuchDate 1997 9 31 30 := noSuchDate (by decide)
theorem date_1961_2_29 : NoSuchDate 1961 2 29 28 := noSuchDate (by decide)
theorem date_1982_11_31 : NoSuchDate 1982 11 31 30 := noSuchDate (by decide)
theorem date_1995_6_31 : NoSuchDate 1995 6 31 30 := noSuchDate (by decide)
theorem date_1990_2_29 : NoSuchDate 1990 2 29 28 := noSuchDate (by decide)
theorem date_2011_6_31 : NoSuchDate 2011 6 31 30 := noSuchDate (by decide)
theorem date_2000_6_31 : NoSuchDate 2000 6 31 30 := noSuchDate (by decide)
theorem date_2001_4_31 : NoSuchDate 2001 4 31 30 := noSuchDate (by decide)
theorem date_2014_2_29 : NoSuchDate 2014 2 29 28 := noSuchDate (by decide)
theorem date_2005_2_29 : NoSuchDate 2005 2 29 28 := noSuchDate (by decide)
theorem date_1991_6_31 : NoSuchDate 1991 6 31 30 := noSuchDate (by decide)
theorem date_2004_2_31 : NoSuchDate 2004 2 31 29 := noSuchDate (by decide)
theorem date_2009_6_31 : NoSuchDate 2009 6 31 30 := noSuchDate (by decide)
theorem date_2008_6_31 : NoSuchDate 2008 6 31 30 := noSuchDate (by decide)
theorem date_1978_9_31 : NoSuchDate 1978 9 31 30 := noSuchDate (by decide)

/-! ## Withdrawn: the list was read wrongly (339)

The theorem is true of its own numbers, but the law does not print them as one list, so it says nothing about the
law. Two lists; outer and inner list: numbers of different lists were joined. New heading: another list begins there.
Two columns: a table or two languages side by side. Number in the line: the number said to be missing is printed
inside a line or in another form. Not an item number: part of a longer label, an amount, a reference. Items between:
items with those numbers stand between the two and were missed, or belong to another list. Another series; broken
line; printed range: the next number is not the next item. -/
-- legislacao/decreto-lei/1972/265#art:70: outer and inner list (+ 12 more, also read wrongly)
theorem par_repeat_229688a0c591 : RepeatDefect [(1, 3), (3, 3)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:iii: two lists, not an item number (+ 1 more, also read wrongly)
theorem par_repeat_ffc3d5381713 : RepeatDefect [(1, 3), (3, 3), (3, 3)]
    [(2, 3), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:vi: not an item number (+ 7 more, also read wrongly)
theorem par_repeat_ed29e5f6f0b2 : RepeatDefect [(1, 2), (6, 6), (6, 6)]
    [(2, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:viii: not an item number (+ 3 more, also read wrongly)
theorem par_repeat_e6857c96ea9a : RepeatDefect [(1, 3), (8, 8), (8, 8)]
    [(3, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1935/26xxx/26117#art:12: number in the line (+ 3 more, also read wrongly)
theorem par_jump_5133c0bc7fcd : JumpDefect [(1, 4), (6, 7)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/despacho/1960/512801#par:1~2: outer and inner list
theorem art_repeat_c2d1b172ca6e : RepeatDefect [(1, 1), (1, 3), (3, 3), (5, 5)]
    [(0, 1), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/aviso/1977/10#text: two lists (+ 117 more, also read wrongly)
theorem par_repeat_f0938464d9d0 : RepeatDefect [(2, 2), (2, 3)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1962/44xxx/44839#art:10: outer and inner list (+ 5 more, also read wrongly)
theorem par_repeat_d1d9856a2d34 : RepeatDefect [(1, 3), (3, 4)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1964/45xxx/45935#art:17~2: two lists (+ 19 more, also read wrongly)
theorem par_repeat_b542a7d8d040 : RepeatDefect [(1, 2), (2, 2), (2, 2)]
    [(1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto/1960/43xxx/43140#art:176: two lists
theorem par_repeat_d2cf5b9c6590 : RepeatDefect [(3, 3), (3, 4)]
    [(0, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto/1976/715#art:4: outer and inner list (+ 1 more, also read wrongly)
theorem par_repeat_b4dac0f0bc26 : RepeatDefect [(1, 4), (4, 5)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1961/18xxx/18564#text: two lists
theorem par_repeat_27e6ad459966 : RepeatDefect [(2, 2), (2, 2), (4, 7), (9, 11)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1961/18xxx/18566#art:1460~4: outer and inner list
theorem par_repeat_4468a709f9d2 : RepeatDefect [(2, 2), (5, 5), (5, 6)]
    [(1, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1965/21xxx/21669#text: two lists
theorem par_repeat_a33edcd9c2a6 : RepeatDefect [(1, 2), (6, 7), (7, 7)]
    [(3, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1933/22xxx/22793#text: not an item number (+ 1 more, also read wrongly)
theorem par_jump_0a855938117b : JumpDefect [(1, 2), (83, 83)]
    [(1, 2, 83)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto/1968/48xxx/48811#pre: outer and inner list
theorem par_jump_16048f40d4fd : JumpDefect [(1, 7), (41, 43)]
    [(6, 7, 41)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto/1969/49xxx/49489#pre: outer and inner list
theorem par_jump_364cb14c5d37 : JumpDefect [(1, 6), (39, 40)]
    [(5, 6, 39)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto/1975/252#art:10: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_88aa5addc2f5 : JumpDefect [(1, 2), (7, 14)]
    [(1, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1992/20-1992#parecer: two lists
theorem par_jump_871b106a4621 : JumpDefect [(2, 2), (112, 112)]
    [(0, 2, 112)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/2011/43#art:5: two lists
theorem par_jump_f8130288942d : JumpDefect [(3, 3), (6, 6)]
    [(0, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/resolucao-assembleia-republica/1992/40#art:73~8: outer and inner list
theorem par_jump_ec17768ae3f9 : JumpDefect [(1, 4), (16, 16)]
    [(3, 4, 16)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/resolucao-assembleia-republica/1993/27#art:22: outer and inner list, number in the line
theorem par_jump_03ea5e7b6046 : JumpDefect [(1, 1), (6, 6), (21, 26)]
    [(0, 1, 6), (1, 6, 21)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/resolucao-conselho-ministros/2021/71-a#text: outer and inner list
theorem par_jump_716b153f9116 : JumpDefect [(1, 5), (8, 9)]
    [(4, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2003/183#pre: the date 29 February 2000 was joined with the order number 1338 that follows
--   it
theorem date_1338_2_29 : NoSuchDate 1338 2 29 28 := noSuchDate (by decide)
-- legislacao/aviso/1966/486367#text: two lists, two columns (+ 1 more, also read wrongly)
theorem par_repeat_dcc85baa71e7 : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2)]
    [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1988/3-1988#parecer: two lists (+ 1 more, also read wrongly)
theorem par_repeat_e254d4da822b : RepeatDefect [(1, 2), (2, 2), (2, 3)]
    [(1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/aviso/1976/427581#pre: outer and inner list (+ 3 more, also read wrongly)
theorem par_repeat_e55a440b85b0 : RepeatDefect [(1, 2), (2, 5)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/aviso/1977/2#text: two lists (+ 57 more, also read wrongly)
theorem par_repeat_fd459325c4bc : RepeatDefect [(2, 2), (2, 4)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/aviso/1986/191869#text: outer and inner list (+ 16 more, also read wrongly)
theorem par_repeat_ead0aa0ca064 : RepeatDefect [(2, 2), (2, 6)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/aviso/1987/419593#text: two columns, two lists (+ 26 more, also read wrongly)
theorem par_repeat_a15cefa77369 : RepeatDefect [(2, 2), (2, 2), (2, 2)]
    [(0, 2), (1, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1964/469403#text: two lists
theorem par_repeat_565d15b1ac2d : RepeatDefect [(2, 2), (5, 5), (5, 5)]
    [(1, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1966/488081#art:226: two lists
theorem par_repeat_ebfbec04178c : RepeatDefect [(1, 1), (3, 4), (4, 4)]
    [(2, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1970/148387#text: two columns
theorem par_repeat_0b5745e4c467 : RepeatDefect [(3, 3), (3, 3), (3, 3), (3, 3)]
    [(0, 3), (1, 3), (2, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1973/683472#text: two lists
theorem par_repeat_4915a0564177 : RepeatDefect [(2, 2), (4, 4), (4, 4), (4, 4)]
    [(1, 4), (2, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1977/252817#text: two columns (+ 7 more, also read wrongly)
theorem par_repeat_1574792dbee3 : RepeatDefect [(1, 2), (2, 2), (2, 2), (2, 2)]
    [(1, 2), (2, 2), (3, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1990/575688#text: two lists
theorem par_repeat_2ecfaf0b8eb2 : RepeatDefect [(7, 7), (7, 7), (9, 9)]
    [(0, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1962/44xxx/44839#art:7: two lists
theorem par_repeat_36abc09790a2 : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2)]
    [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2), (5, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1964/45xxx/45935#art:17~2: two lists
theorem par_repeat_7ed5c239b936 : RepeatDefect [(1, 2), (2, 4), (6, 6)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1966/46xxx/46980#art:9: two lists (+ 12 more, also read wrongly)
theorem par_repeat_bd15908a86ae : RepeatDefect [(2, 2), (2, 5)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1968/48xxx/48503#art:9: two lists (+ 1 more, also read wrongly)
theorem par_repeat_82d69a5f6f2f : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 3)]
    [(0, 2), (1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1969/49xxx/49381#art:28: two lists
theorem par_repeat_40d804480930 : RepeatDefect [(2, 2), (2, 9)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1971/397#art:9: two lists (+ 3 more, also read wrongly)
theorem par_repeat_fef615667bf0 : RepeatDefect [(2, 2), (2, 2), (2, 4)]
    [(0, 2), (1, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1973/427#art:16: two lists (+ 2 more, also read wrongly)
theorem par_repeat_55fb2874f1a2 : RepeatDefect [(2, 2), (2, 7)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1975/501#art:xxxii: two lists
theorem par_repeat_cc6ba81c0a78 : RepeatDefect [(1, 2), (2, 3), (5, 6)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1975/674#art:5: two lists (+ 4 more, also read wrongly)
theorem par_repeat_4be675660581 : RepeatDefect [(2, 2), (2, 2), (2, 3)]
    [(0, 2), (1, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto/1967/47xxx/47987#art:5: outer and inner list (+ 1 more, also read wrongly)
theorem par_repeat_1a409a12ec9e : RepeatDefect [(1, 3), (3, 7)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2012/138#seccao-a: two lists
theorem par_repeat_ce457a319f3e : RepeatDefect [(1, 3), (5, 9), (9, 14)]
    [(7, 9)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto/1972/462#art:23: two lists (+ 1 more, also read wrongly)
theorem par_repeat_7af0140cc7d9 : RepeatDefect [(2, 2), (2, 8)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto/1977/22#art:16: two columns, two lists
theorem par_repeat_cf1ac48df11d : RepeatDefect [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 9)]
    [(1, 2), (3, 3), (5, 4), (7, 5), (9, 6), (11, 7), (13, 8), (15, 9)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/despacho/1969/217300#text: two lists
theorem par_repeat_7a3b3eb509d3 : RepeatDefect [(1, 1), (6, 6), (6, 7)]
    [(1, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/despacho/1975/150523#text: two lists (+ 2 more, also read wrongly)
theorem par_repeat_434b8a1486e6 : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2), (2, 2)]
    [(0, 2), (1, 2), (2, 2), (3, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/lei/1977/48#art:10: two lists
theorem par_repeat_14556609112f : RepeatDefect [(2, 2), (2, 10)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1989/52-1989#parecer: two lists
theorem par_repeat_061956cfa353 : RepeatDefect [(1, 2), (2, 2), (5, 6)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1991/20-1989#parecer: two lists
theorem par_repeat_59f0acc6f9ed : RepeatDefect [(1, 2), (2, 2), (2, 6)]
    [(1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1992/83-1991#parecer: two columns, two lists (+ 1 more, also read wrongly)
theorem par_repeat_fb0057b463c2 : RepeatDefect [(2, 2), (2, 3), (3, 4)]
    [(0, 2), (2, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1993/11-1992#parecer: two lists
theorem par_repeat_07fe63fc1b35 : RepeatDefect [(1, 2), (4, 4), (4, 4)]
    [(2, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1993/26-1993#parecer: two lists
theorem par_repeat_c2f92bb00b53 : RepeatDefect [(3, 4), (4, 4)]
    [(1, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1993/29-1993#parecer: outer and inner list (+ 1 more, also read wrongly)
theorem par_repeat_f9f63735c252 : RepeatDefect [(1, 5), (5, 5)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1993/72-1992#parecer: two lists
theorem par_repeat_2264547816f5 : RepeatDefect [(4, 5), (5, 5), (7, 7)]
    [(1, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1993/82-1991#parecer: two lists
theorem par_repeat_69e8a7c12d69 : RepeatDefect [(2, 2), (2, 2), (2, 2), (6, 6), (8, 8)]
    [(0, 2), (1, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1994/49-1994#parecer: two lists
theorem par_repeat_389406fc79f8 : RepeatDefect [(1, 3), (3, 9)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1995/8-1995#parecer: two lists
theorem par_repeat_c09ffc69e6b0 : RepeatDefect [(1, 2), (2, 3), (3, 5)]
    [(1, 2), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/2000/33-1999-9222#parecer: two lists
theorem par_repeat_c0e6588a5714 : RepeatDefect [(1, 2), (2, 11)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/2002/142-2001#parecer: outer and inner list (+ 1 more, also read wrongly)
theorem par_repeat_7c3ee88c15c7 : RepeatDefect [(1, 3), (3, 5)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/2002/43-2002#parecer: two lists
theorem par_repeat_d719165fc508 : RepeatDefect [(4, 4), (4, 7)]
    [(0, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/2011/42-2010-1875#parecer: two lists
theorem par_repeat_5e46f79ec133 : RepeatDefect [(1, 3), (3, 6)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1962/19xxx/19195#text: two columns, two lists
theorem par_repeat_c2606a709315 : RepeatDefect [(1, 1), (3, 3), (3, 3), (3, 4), (4, 4)]
    [(1, 3), (2, 3), (4, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1962/19xxx/19269#text: two lists, two columns
theorem par_repeat_8684dc813244 : RepeatDefect [(1, 2), (2, 2), (2, 3), (3, 4)]
    [(1, 2), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1962/19xxx/19396#text: outer and inner list
theorem par_repeat_ab4ff485aef8 : RepeatDefect [(1, 3), (5, 5), (5, 6)]
    [(3, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1963/19xxx/19962#text: not an item number
theorem par_repeat_6f161c4fca1a : RepeatDefect [(1, 1), (3, 3), (3, 6)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1965/21xxx/21333#text: two lists
theorem par_repeat_c7ef919ac9e5 : RepeatDefect [(1, 2), (2, 2), (2, 2), (2, 4)]
    [(1, 2), (2, 2), (3, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1965/21xxx/21450#art:1676: two lists
theorem par_repeat_f49ecab1af4c : RepeatDefect [(1, 3), (3, 3), (6, 9)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1966/22xxx/22107#text: two lists (+ 2 more, also read wrongly)
theorem par_repeat_1539bd3244a7 : RepeatDefect [(1, 1), (3, 3), (3, 3)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1968/23xxx/23217#text: two lists (+ 3 more, also read wrongly)
theorem par_repeat_d61a3c21d0c9 : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2)]
    [(0, 2), (1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1969/24xxx/24216#text: two lists
theorem par_repeat_ea30dc71acec : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2)]
    [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1971/53#text: two lists
theorem par_repeat_bd5cb1c41728 : RepeatDefect [(1, 2), (2, 6)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1971/687#text: two lists
theorem par_repeat_44658465f672 : RepeatDefect [(6, 6), (8, 8), (8, 8), (10, 10)]
    [(1, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1974/638#text: two lists
theorem par_repeat_68077bda0585 : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 3)]
    [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2), (5, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1977/419#text: two lists
theorem par_repeat_970c5eb5c8ce : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2)]
    [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2), (8, 2), (9, 2), (10, 2), (11, 2), (12, 2), (13, 2), (14, 2), (15, 2), (16, 2), (17, 2), (18, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:ii: not an item number, two lists, two columns
theorem par_repeat_f565534fc04f : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2)]
    [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2), (8, 2), (9, 2), (10, 2), (11, 2), (12, 2), (13, 2), (14, 2), (15, 2), (16, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:ii: two columns, two lists (+ 1 more, also read wrongly)
theorem par_repeat_06c489f47d42 : RepeatDefect [(1, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2)]
    [(1, 2), (2, 2), (3, 2), (4, 2), (5, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:ii: two columns, two lists (+ 3 more, also read wrongly)
theorem par_repeat_db8ae7335100 : RepeatDefect [(1, 2), (2, 2), (2, 2), (2, 2), (2, 2)]
    [(1, 2), (2, 2), (3, 2), (4, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:ii: two columns, not an item number, two lists (+ 1 more, also read wrongly)
theorem par_repeat_be380ee846e2 : RepeatDefect [(1, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2)]
    [(1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2), (8, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:iii: two columns, not an item number, two lists (+ 3 more, also read wrongly)
theorem par_repeat_cb8f20e3334c : RepeatDefect [(1, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3)]
    [(2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (7, 3), (8, 3), (9, 3), (10, 3), (11, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:iii: two columns, not an item number, two lists (+ 3 more, also read wrongly)
theorem par_repeat_e601c0357f28 : RepeatDefect [(1, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3)]
    [(2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (7, 3), (8, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:iii: two columns, not an item number, two lists (+ 1 more, also read wrongly)
theorem par_repeat_fb6f0032d0c6 : RepeatDefect [(1, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3)]
    [(2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (7, 3), (8, 3), (9, 3), (10, 3), (11, 3), (12, 3), (13, 3), (14, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:iii: two columns, not an item number (+ 3 more, also read wrongly)
theorem par_repeat_a2ebfaec9056 : RepeatDefect [(1, 3), (3, 3), (3, 3), (3, 3)]
    [(2, 3), (3, 3), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:iii: not an item number, two lists (+ 1 more, also read wrongly)
theorem par_repeat_19fb5a18c9f4 : RepeatDefect [(1, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3)]
    [(2, 3), (3, 3), (4, 3), (5, 3), (6, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:iii: two columns, not an item number, two lists (+ 1 more, also read wrongly)
theorem par_repeat_1946a836912c : RepeatDefect [(1, 3), (3, 3), (3, 3), (3, 3), (3, 3)]
    [(2, 3), (3, 3), (4, 3), (5, 3)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:iv: not an item number (+ 1 more, also read wrongly)
theorem par_repeat_77f03d3129c8 : RepeatDefect [(1, 2), (4, 4), (4, 4), (4, 4)]
    [(2, 4), (3, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:iv: not an item number, two columns (+ 1 more, also read wrongly)
theorem par_repeat_db2f3e95054c : RepeatDefect [(1, 2), (4, 4), (4, 4), (4, 4), (4, 4)]
    [(2, 4), (3, 4), (4, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:iv: not an item number, two columns (+ 1 more, also read wrongly)
theorem par_repeat_8cbb89b57276 : RepeatDefect [(1, 2), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4)]
    [(2, 4), (3, 4), (4, 4), (5, 4), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:v: two columns, not an item number
theorem par_repeat_bbf55a92c4bf : RepeatDefect [(5, 5), (5, 5), (5, 5)]
    [(0, 5), (1, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:v: two columns, not an item number (+ 1 more, also read wrongly)
theorem par_repeat_f6f5e7f258f7 : RepeatDefect [(1, 2), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5)]
    [(2, 5), (3, 5), (4, 5), (5, 5), (6, 5), (7, 5), (8, 5), (9, 5), (10, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:v: not an item number (+ 1 more, also read wrongly)
theorem par_repeat_496ba2491291 : RepeatDefect [(1, 3), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5)]
    [(3, 5), (4, 5), (5, 5), (6, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:v: two lists, not an item number (+ 1 more, also read wrongly)
theorem par_repeat_966af6c271a8 : RepeatDefect [(1, 5), (5, 5), (5, 5), (5, 5)]
    [(4, 5), (5, 5), (6, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:v: not an item number (+ 1 more, also read wrongly)
theorem par_repeat_f549b574939c : RepeatDefect [(1, 2), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5)]
    [(2, 5), (3, 5), (4, 5), (5, 5), (6, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:vi: not an item number, two lists, two columns
theorem par_repeat_cc50da6b80f0 : RepeatDefect [(6, 6), (6, 6), (6, 6), (6, 6), (6, 6)]
    [(0, 6), (1, 6), (2, 6), (3, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:vi: two lists (+ 1 more, also read wrongly)
theorem par_repeat_c018e9c83787 : RepeatDefect [(1, 2), (2, 2), (6, 6)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:vi: not an item number (+ 1 more, also read wrongly)
theorem par_repeat_711b8f2dd15f : RepeatDefect [(1, 3), (6, 6), (6, 6)]
    [(3, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:vi: two columns (+ 3 more, also read wrongly)
theorem par_repeat_47674ef2e3a8 : RepeatDefect [(1, 2), (6, 6), (6, 6), (6, 6)]
    [(2, 6), (3, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:vi: two columns, not an item number, two lists (+ 1 more, also read wrongly)
theorem par_repeat_fe7d207f9f6e : RepeatDefect [(1, 2), (6, 6), (6, 6), (6, 6), (6, 6), (6, 6), (6, 6)]
    [(2, 6), (3, 6), (4, 6), (5, 6), (6, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:vi: two lists, two columns (+ 3 more, also read wrongly)
theorem par_repeat_c07ceb9e6b1b : RepeatDefect [(1, 2), (6, 6), (6, 6), (6, 6), (6, 6)]
    [(2, 6), (3, 6), (4, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:vi: not an item number (+ 1 more, also read wrongly)
theorem par_repeat_bdad80f29956 : RepeatDefect [(1, 4), (6, 6), (6, 6)]
    [(4, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:vi: two lists, not an item number (+ 3 more, also read wrongly)
theorem par_repeat_bc93c268bde8 : RepeatDefect [(1, 3), (6, 6), (6, 6), (6, 6)]
    [(3, 6), (4, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:vi: not an item number (+ 1 more, also read wrongly)
theorem par_repeat_c37a5305182a : RepeatDefect [(1, 2), (6, 6), (6, 6), (6, 6), (6, 6), (6, 6), (6, 6), (6, 6), (6, 6), (6, 6), (6, 6)]
    [(2, 6), (3, 6), (4, 6), (5, 6), (6, 6), (7, 6), (8, 6), (9, 6), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:vi: not an item number, two lists (+ 1 more, also read wrongly)
theorem par_repeat_8838495d25e8 : RepeatDefect [(1, 3), (6, 6), (6, 6), (6, 6), (6, 6), (6, 6), (6, 6), (6, 6)]
    [(3, 6), (4, 6), (5, 6), (6, 6), (7, 6), (8, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:vii: not an item number
theorem par_repeat_7e8b5664054f : RepeatDefect [(7, 7), (7, 7), (7, 7)]
    [(0, 7), (1, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:vii: two columns, not an item number (+ 1 more, also read wrongly)
theorem par_repeat_05091bf030f2 : RepeatDefect [(1, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 7)]
    [(6, 7), (7, 7), (8, 7), (9, 7), (10, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:viii: not an item number
theorem par_repeat_b32887845e09 : RepeatDefect [(8, 8), (8, 8), (8, 8), (8, 8)]
    [(0, 8), (1, 8), (2, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:viii: not an item number (+ 1 more, also read wrongly)
theorem par_repeat_e7b6f9a460e4 : RepeatDefect [(1, 2), (8, 8), (8, 8), (8, 8), (8, 8)]
    [(2, 8), (3, 8), (4, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:viii: not an item number (+ 1 more, also read wrongly)
theorem par_repeat_9bf91ae4f77b : RepeatDefect [(1, 4), (8, 8), (8, 8)]
    [(4, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:viii: not an item number, two columns (+ 1 more, also read wrongly)
theorem par_repeat_334c93423aa4 : RepeatDefect [(1, 2), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8)]
    [(2, 8), (3, 8), (4, 8), (5, 8), (6, 8), (7, 8), (8, 8), (9, 8), (10, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:ix: not an item number, two lists (+ 1 more, also read wrongly)
theorem par_repeat_3c3bf4699c9b : RepeatDefect [(1, 3), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9)]
    [(3, 9), (4, 9), (5, 9), (6, 9), (7, 9), (8, 9), (9, 9), (10, 9), (11, 9), (12, 9), (13, 9), (14, 9), (15, 9), (16, 9), (17, 9), (18, 9), (19, 9), (20, 9), (21, 9), (22, 9), (23, 9), (24, 9)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:ix: two columns (+ 1 more, also read wrongly)
theorem par_repeat_91daaccbaca0 : RepeatDefect [(1, 2), (9, 9), (9, 9), (9, 9)]
    [(2, 9), (3, 9)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:ix: two lists (+ 1 more, also read wrongly)
theorem par_repeat_2c837dcdbf5c : RepeatDefect [(1, 7), (7, 7)]
    [(6, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:xi: two lists (+ 1 more, also read wrongly)
theorem par_repeat_681de86b9208 : RepeatDefect [(1, 7), (7, 8)]
    [(6, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#text: not an item number, two lists, two columns
theorem par_repeat_d1bfee561019 : RepeatDefect [(1, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2)]
    [(1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2), (8, 2), (9, 2), (10, 2), (11, 2), (12, 2), (13, 2), (14, 2), (15, 2), (16, 2), (17, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#text: two columns, not an item number
theorem par_repeat_b83f09eacd6c : RepeatDefect [(1, 3), (5, 5), (5, 5), (5, 5)]
    [(3, 5), (4, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#text: not an item number, two lists, two columns
theorem par_repeat_1c6e5dc8ba05 : RepeatDefect [(1, 2), (6, 6), (6, 6), (6, 6), (6, 6), (6, 6)]
    [(2, 6), (3, 6), (4, 6), (5, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#text: not an item number
theorem par_repeat_40797c8f6f7a : RepeatDefect [(1, 2), (7, 7), (7, 7), (7, 7)]
    [(2, 7), (3, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#text: not an item number
theorem par_repeat_b6488c75baf2 : RepeatDefect [(1, 3), (8, 8), (8, 8), (8, 8), (8, 8)]
    [(3, 8), (4, 8), (5, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/rectificacao/1965/292093#text: two columns
theorem par_repeat_d47e7dca0b9c : RepeatDefect [(3, 3), (3, 3), (5, 5), (5, 5)]
    [(0, 3), (2, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/rectificacao/1971/633729#text: not an item number
theorem par_repeat_2ffd20a033c4 : RepeatDefect [(7, 7), (7, 7), (11, 11), (11, 11)]
    [(0, 7), (2, 11)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/rectificacao/1974/474357#text: not an item number
theorem par_repeat_4e56d85e8262 : RepeatDefect [(3, 3), (3, 3), (6, 6), (6, 6)]
    [(0, 3), (2, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/rectificacao/1975/159302#art:22~2: two columns, two lists
theorem par_repeat_3321348600a7 : RepeatDefect [(2, 2), (2, 2), (11, 11), (11, 11)]
    [(0, 2), (2, 11)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/resolucao-conselho-ministros/1975/314446#text: not an item number
theorem par_repeat_bf2b9c649f4f : RepeatDefect [(1, 5), (5, 6), (6, 7)]
    [(4, 5), (6, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/resolucao/1990/6-tc-i-90#text: two columns, not an item number (+ 1 more, also read wrongly)
theorem par_repeat_15ba1b97c443 : RepeatDefect [(1, 7), (7, 9), (9, 9)]
    [(6, 7), (9, 9)] := repeatDefect _ _ (by decide +kernel)
-- codigos/codigo-civil#art:1433: number in the line (+ 1 more, also read wrongly)
theorem par_jump_2672dcafb023 : JumpDefect [(1, 1), (5, 6)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
-- codigos/codigo-do-iva#art:9: number in the line
theorem par_jump_71109ade2a16 : JumpDefect [(1, 24), (26, 39)]
    [(23, 24, 26)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/aviso/1968/234702#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_147e29662a3b : JumpDefect [(1, 3), (5, 12)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/aviso/1968/234702#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_8574c692ec0e : JumpDefect [(1, 2), (13, 13)]
    [(1, 2, 13)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/aviso/1968/234702#text: outer and inner list
theorem par_jump_50cab737c44b : JumpDefect [(1, 3), (5, 13)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/aviso/1968/234702#text: outer and inner list
theorem par_jump_fd21c4b3b61c : JumpDefect [(1, 2), (14, 14)]
    [(1, 2, 14)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/aviso/1970/142371#art:10~7: number in the line
theorem par_jump_60ee52cd13a1 : JumpDefect [(7, 8), (10, 15)]
    [(1, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/aviso/1973/422023#text: number in the line (+ 3 more, also read wrongly)
theorem par_jump_640d06cf99b3 : JumpDefect [(1, 8), (11, 13)]
    [(7, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/aviso/1976/430582#text: number in the line
theorem par_jump_9781b6f5fb55 : JumpDefect [(1, 10), (12, 29), (31, 40)]
    [(9, 10, 12), (27, 29, 31)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/aviso/1977/250402#text: number in the line (+ 4 more, also read wrongly)
theorem par_jump_fb952fcc7f95 : JumpDefect [(1, 4), (6, 9)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto/1968/48xxx/48200#text: number in the line
theorem par_jump_232a3a352f25 : JumpDefect [(1, 5), (7, 13)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/declaracao-rectificacao/2004/26-b#art:2: number in the line
theorem par_jump_f29324df8ecf : JumpDefect [(1, 5), (7, 7), (16, 18), (22, 22)]
    [(4, 5, 7), (5, 7, 16), (8, 18, 22)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1960/504362#text: new heading (+ 2 more, also read wrongly)
theorem par_jump_69d9dbfab61e : JumpDefect [(1, 1), (9, 9)]
    [(0, 1, 9)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1960/512871#text: new heading
theorem par_jump_d56beca4f15f : JumpDefect [(9, 9), (12, 12)]
    [(0, 9, 12)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1960/514441#text: new heading
theorem par_jump_948e5be99acc : JumpDefect [(3, 3), (9, 9)]
    [(0, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1964/582473#text: outer and inner list
theorem par_jump_b21e5810fbda : JumpDefect [(1, 1), (5, 5), (17, 17)]
    [(0, 1, 5), (1, 5, 17)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1990/332426#text: items between
theorem par_jump_01f0f4b6c998 : JumpDefect [(1, 1), (26, 26), (36, 36), (59, 59), (71, 71)]
    [(0, 1, 26), (1, 26, 36), (2, 36, 59), (3, 59, 71)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-governo/1984/73#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_a1c7a1b439de : JumpDefect [(1, 6), (9, 9)]
    [(5, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1933/22xxx/22530#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_ca3f13c4ccac : JumpDefect [(1, 6), (8, 8)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1969/49xxx/49438#art:1: outer and inner list
theorem par_jump_cf6151e42bce : JumpDefect [(1, 2), (12, 17)]
    [(1, 2, 12)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1947/36xxx/36507#pre: number in the line
theorem par_jump_e889cfdea25b : JumpDefect [(1, 3), (6, 13)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1948/36xxx/36934#art:19: number in the line
theorem par_jump_e62a69307504 : JumpDefect [(1, 1), (3, 5), (7, 7)]
    [(0, 1, 3), (3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1949/37xxx/37707#art:10: number in the line
theorem par_jump_efdd1f6a7576 : JumpDefect [(1, 1), (3, 9), (11, 11)]
    [(0, 1, 3), (7, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1950/37xxx/37910#art:7: not an item number
theorem par_jump_1cf7c47016a2 : JumpDefect [(4, 4), (11, 11)]
    [(0, 4, 11)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1951/38xxx/38344#art:7: not an item number
theorem par_jump_69d8287e3178 : JumpDefect [(1, 1), (23, 23)]
    [(0, 1, 23)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1951/38xxx/38377#art:6: number in the line
theorem par_jump_a1f7be003afd : JumpDefect [(1, 9), (11, 13)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1951/38xxx/38377#art:9: number in the line
theorem par_jump_4bfc65712d1d : JumpDefect [(1, 22), (24, 27)]
    [(21, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1951/38xxx/38377#art:123: number in the line
theorem par_jump_c0453efbd1cd : JumpDefect [(1, 3), (5, 14)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1951/38xxx/38377#art:123: number in the line (+ 4 more, also read wrongly)
theorem par_jump_6bd0f9f35db4 : JumpDefect [(1, 2), (4, 7)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1951/38xxx/38386#art:4: number in the line
theorem par_jump_3d9d2d7328ad : JumpDefect [(1, 6), (8, 12)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1952/38xxx/38800#art:11: number in the line
theorem par_jump_9e45a5cbe6b8 : JumpDefect [(2, 8), (10, 10)]
    [(6, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1952/38xxx/38800#art:13~2: number in the line
theorem par_jump_508899003c78 : JumpDefect [(1, 1), (3, 6), (8, 10), (12, 12), (14, 14)]
    [(0, 1, 3), (4, 6, 8), (7, 10, 12), (8, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1960/42xxx/42803#art:33: outer and inner list
theorem par_jump_04eefd836eaa : JumpDefect [(1, 2), (5, 9)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto/1977/79#art:iii: number in the line (+ 2 more, also read wrongly)
theorem par_jump_a77496c2249d : JumpDefect [(1, 4), (6, 8)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1968/48xxx/48450#art:15: number in the line (+ 3 more, also read wrongly)
theorem par_jump_87a0b3a97000 : JumpDefect [(1, 5), (7, 10)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1970/593#art:30: number in the line (+ 1 more, also read wrongly)
theorem par_jump_2ba7acaeea8b : JumpDefect [(1, 1), (3, 3), (5, 7), (9, 14)]
    [(0, 1, 3), (1, 3, 5), (4, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1976/282#art:10: number in the line
theorem par_jump_c6d8456e840c : JumpDefect [(2, 3), (6, 6)]
    [(1, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1976/282#art:14: number in the line
theorem par_jump_e980f2daccb8 : JumpDefect [(1, 1), (3, 3), (5, 6)]
    [(0, 1, 3), (1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1976/319-a#art:15: number in the line
theorem par_jump_8ba7a5f0dc63 : JumpDefect [(1, 3), (7, 8)]
    [(2, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1976/845#art:6: number in the line
theorem par_jump_938f4cab90fd : JumpDefect [(2, 4), (7, 7)]
    [(2, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1981/316#art:40: number in the line
theorem par_jump_34287b20f183 : JumpDefect [(1, 1), (3, 20)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1982/440#art:8: number in the line
theorem par_jump_f37ae95d338a : JumpDefect [(1, 6), (8, 36), (38, 53)]
    [(5, 6, 8), (34, 36, 38)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1983/119-a#pre: number in the line
theorem par_jump_f067134895f3 : JumpDefect [(1, 14), (16, 36)]
    [(13, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1989/228#art:7: number in the line
theorem par_jump_96f94b67cbe7 : JumpDefect [(2, 3), (6, 8)]
    [(1, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2000/244#art:2: outer and inner list
theorem par_jump_4eabb9165690 : JumpDefect [(1, 2), (35, 37)]
    [(1, 2, 35)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/2015/52#art:3: outer and inner list
theorem par_jump_8c5198aaee7a : JumpDefect [(1, 2), (6, 12)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto/1965/46xxx/46773#pre: outer and inner list
theorem par_jump_d34866cbed95 : JumpDefect [(1, 8), (44, 46)]
    [(7, 8, 44)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto/1966/47xxx/47447#pre: outer and inner list
theorem par_jump_0de96b4508b8 : JumpDefect [(1, 8), (60, 67)]
    [(7, 8, 60)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto/1967/47xxx/47987#art:5: outer and inner list
theorem par_jump_71c2e845876d : JumpDefect [(1, 5), (8, 11)]
    [(4, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto/1967/47xxx/47987#art:5: outer and inner list
theorem par_jump_0a936ea20e17 : JumpDefect [(1, 2), (12, 13)]
    [(1, 2, 12)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto/1967/48xxx/48164#pre: outer and inner list
theorem par_jump_0944308ec6ba : JumpDefect [(1, 8), (50, 56)]
    [(7, 8, 50)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto/1970/659#pre: outer and inner list
theorem par_jump_173945a803ba : JumpDefect [(1, 8), (40, 44)]
    [(7, 8, 40)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto/1971/612#pre: outer and inner list
theorem par_jump_e844b6658f2d : JumpDefect [(1, 7), (47, 47)]
    [(6, 7, 47)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto/1972/595#pre: number in the line
theorem par_jump_32cb9e627c68 : JumpDefect [(1, 9), (11, 41)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto/1972/595#pre: outer and inner list
theorem par_jump_28f25370611c : JumpDefect [(1, 8), (42, 44)]
    [(7, 8, 42)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto/1973/16#art:10~2: number in the line
theorem par_jump_ce51a7ef1ef1 : JumpDefect [(1, 8), (10, 13)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto/1973/634#art:2: number in the line (+ 1 more, also read wrongly)
theorem par_jump_002b8cb4749d : JumpDefect [(1, 2), (4, 8)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto/1975/22#art:6~3: number in the line
theorem par_jump_0f2c9ab865fb : JumpDefect [(1, 2), (4, 10)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto/1975/22#art:14: number in the line
theorem par_jump_8bc33dbd835b : JumpDefect [(1, 6), (9, 10)]
    [(5, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto/1981/79#art:19: number in the line
theorem par_jump_6cb0ee416a00 : JumpDefect [(1, 24), (26, 33)]
    [(23, 24, 26)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto/1981/79#art:19~2: number in the line (+ 1 more, also read wrongly)
theorem par_jump_ab6a7d103499 : JumpDefect [(1, 20), (22, 33)]
    [(19, 20, 22)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto/2007/16#reg:1: outer and inner list
theorem par_jump_8a4e5725ddf0 : JumpDefect [(1, 2), (13, 16)]
    [(1, 2, 13)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/decreto/2018/19#art:3: number in the line
theorem par_jump_ead5122c09e6 : JumpDefect [(1, 5), (7, 12)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/despacho-normativo/1977/113#text: number in the line
theorem par_jump_f86a2c70e5bc : JumpDefect [(4, 6), (9, 9)]
    [(2, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/lei-constitucional/1982/1#art:30: number in the line
theorem par_jump_bd59b0e96d85 : JumpDefect [(3, 3), (5, 6), (8, 8)]
    [(0, 3, 5), (2, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/lei/1627/1xxx/1924#art:8: not an item number
theorem par_jump_15b40b465a0e : JumpDefect [(0, 0), (9, 9)]
    [(0, 0, 9)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/lei/1922/1xxx/1340#art:3: not an item number
theorem par_jump_8217120bbda3 : JumpDefect [(0, 0), (6, 6)]
    [(0, 0, 6)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/lei/1989/14#art:2: outer and inner list
theorem par_jump_09cc1eb2d494 : JumpDefect [(1, 3), (6, 7)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1986/88-1985#parecer: number in the line
theorem par_jump_c0df93688591 : JumpDefect [(2, 5), (7, 7)]
    [(3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1988/15-1988#parecer: number in the line, two lists
theorem par_jump_beb430a60450 : JumpDefect [(1, 9), (11, 13), (15, 18)]
    [(8, 9, 11), (11, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1988/20-1988#parecer: number in the line, two lists
theorem par_jump_7f44ec368dad : JumpDefect [(2, 4), (7, 7), (9, 9), (20, 20), (28, 30), (33, 33)]
    [(2, 4, 7), (3, 7, 9), (4, 9, 20), (5, 20, 28), (8, 30, 33)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1988/20-1988#parecer: number in the line
theorem par_jump_a576892cf12c : JumpDefect [(31, 32), (34, 34)]
    [(1, 32, 34)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1988/26-1988#parecer: number in the line (+ 1 more, also read wrongly)
theorem par_jump_15ae2a157b2d : JumpDefect [(1, 2), (6, 8)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1988/27-1988#parecer: number in the line
theorem par_jump_0a9d1b606bca : JumpDefect [(13, 26), (34, 39), (45, 45)]
    [(13, 26, 34), (19, 39, 45)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1988/4-1988#parecer: number in the line
theorem par_jump_68bd38155d1f : JumpDefect [(1, 28), (30, 32)]
    [(27, 28, 30)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1988/7-1988#parecer: number in the line
theorem par_jump_7bbdfd700286 : JumpDefect [(1, 1), (5, 8)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1989/12-1989#parecer: number in the line
theorem par_jump_b7a579e19e59 : JumpDefect [(1, 2), (5, 5), (7, 7)]
    [(1, 2, 5), (2, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1989/153-1988#parecer: number in the line
theorem par_jump_b1c44c87a869 : JumpDefect [(2, 2), (18, 19), (21, 21), (23, 32)]
    [(0, 2, 18), (2, 19, 21), (3, 21, 23)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1989/22-1988#parecer: number in the line
theorem par_jump_49ffde4fef86 : JumpDefect [(1, 6), (9, 12)]
    [(5, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1989/22-1989-8205#parecer: number in the line
theorem par_jump_0d26c85ab291 : JumpDefect [(1, 47), (49, 54)]
    [(46, 47, 49)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1989/23-1988#parecer: number in the line
theorem par_jump_c8b272feda77 : JumpDefect [(1, 12), (14, 28)]
    [(11, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1989/8-1989#parecer: number in the line
theorem par_jump_2e46464001db : JumpDefect [(2, 11), (13, 27)]
    [(9, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1990/27-1990#parecer: number in the line
theorem par_jump_7d2adee61637 : JumpDefect [(1, 1), (3, 6), (8, 8)]
    [(0, 1, 3), (4, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1990/37-1990#parecer: number in the line
theorem par_jump_d42517331497 : JumpDefect [(1, 9), (11, 12), (16, 16)]
    [(8, 9, 11), (10, 12, 16)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1990/37-1990#parecer: number in the line
theorem par_jump_4d1992f39ee4 : JumpDefect [(1, 19), (21, 34)]
    [(18, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1990/38-1989#parecer: number in the line
theorem par_jump_04801e9b9d23 : JumpDefect [(3, 4), (7, 9), (12, 14), (17, 17)]
    [(1, 4, 7), (4, 9, 12), (7, 14, 17)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1990/59-1989#parecer: outer and inner list (+ 3 more, also read wrongly)
theorem par_jump_1b80917f5314 : JumpDefect [(1, 2), (7, 7)]
    [(1, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1990/90-1990#parecer: number in the line (+ 1 more, also read wrongly)
theorem par_jump_83fbf542c3b8 : JumpDefect [(1, 2), (12, 12)]
    [(1, 2, 12)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1990/90-1990#parecer: two lists
theorem par_jump_6ce296d52bef : JumpDefect [(1, 11), (13, 97)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1990/93-1988#parecer: number in the line
theorem par_jump_a0cf3a8f9d6a : JumpDefect [(1, 3), (5, 11)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1991/48-1991#parecer: number in the line
theorem par_jump_506d4d0a28ed : JumpDefect [(1, 2), (7, 7), (9, 9)]
    [(1, 2, 7), (2, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1991/55-1991#parecer: number in the line
theorem par_jump_dfd0843658ee : JumpDefect [(6, 7), (12, 12), (18, 19)]
    [(1, 7, 12), (2, 12, 18)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1992/17-1992#parecer: number in the line
theorem par_jump_b71762253981 : JumpDefect [(1, 4), (6, 29)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1992/27-1991#parecer: number in the line (+ 1 more, also read wrongly)
theorem par_jump_3510b3374dbb : JumpDefect [(1, 28), (30, 45)]
    [(27, 28, 30)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1992/48-1992#parecer: number in the line
theorem par_jump_fef84949ba28 : JumpDefect [(1, 6), (8, 13), (15, 38), (40, 44)]
    [(5, 6, 8), (11, 13, 15), (35, 38, 40)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1992/49-1991-8464#parecer: number in the line
theorem par_jump_83bcc80f2e13 : JumpDefect [(20, 43), (48, 59)]
    [(23, 43, 48)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1992/86-1991#parecer: number in the line
theorem par_jump_c066b2b3e25c : JumpDefect [(1, 10), (15, 42)]
    [(9, 10, 15)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1993/17-1993-8689#parecer: number in the line
theorem par_jump_957eba43c242 : JumpDefect [(1, 37), (39, 41), (43, 57), (59, 68), (105, 127), (135, 170)]
    [(36, 37, 39), (39, 41, 43), (54, 57, 59), (64, 68, 105), (87, 127, 135)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1993/19-1993#parecer: number in the line
theorem par_jump_6809cbce85ba : JumpDefect [(1, 8), (10, 22)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1993/41-1993#parecer: number in the line
theorem par_jump_8d06e6bda807 : JumpDefect [(1, 27), (29, 49)]
    [(26, 27, 29)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1993/72-1991#parecer: number in the line
theorem par_jump_ae6dbacdb013 : JumpDefect [(1, 37), (39, 61)]
    [(36, 37, 39)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1993/73-1992#parecer: number in the line
theorem par_jump_12744334bf69 : JumpDefect [(1, 1), (3, 3), (5, 7)]
    [(0, 1, 3), (1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1994/16-1994-8715#parecer: number in the line
theorem par_jump_4d386e0adada : JumpDefect [(1, 8), (10, 10), (12, 52)]
    [(7, 8, 10), (8, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1994/17-1994-8756#parecer: number in the line
theorem par_jump_e7f99d07ecc4 : JumpDefect [(1, 70), (72, 75)]
    [(69, 70, 72)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1995/13-1995#parecer: number in the line
theorem par_jump_715273152572 : JumpDefect [(1, 6), (8, 73), (75, 76)]
    [(5, 6, 8), (71, 73, 75)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1995/25-1994#parecer: two lists
theorem par_jump_d6ef31ec65c4 : JumpDefect [(1, 40), (48, 48)]
    [(39, 40, 48)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1995/74-1994#parecer: number in the line
theorem par_jump_c5c1709e2399 : JumpDefect [(1, 5), (7, 59)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1996/11-1995#parecer: number in the line
theorem par_jump_2db5328e6c15 : JumpDefect [(1, 18), (20, 40)]
    [(17, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1996/16-1994-8833#parecer: number in the line
theorem par_jump_c16f1818a246 : JumpDefect [(2, 6), (8, 12), (14, 29), (31, 35), (37, 37), (39, 45)]
    [(4, 6, 8), (9, 12, 14), (25, 29, 31), (30, 35, 37), (31, 37, 39)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1996/72-1995#parecer: number in the line
theorem par_jump_935a4e19394b : JumpDefect [(1, 17), (19, 78)]
    [(16, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1996/76-1995#parecer: number in the line
theorem par_jump_4c0b1a2c3109 : JumpDefect [(1, 1), (3, 10)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1996/77-1996#parecer: number in the line
theorem par_jump_46f859f81562 : JumpDefect [(1, 21), (23, 36)]
    [(20, 21, 23)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1996/98-1996-9005#parecer: number in the line
theorem par_jump_d37517b11490 : JumpDefect [(1, 25), (27, 34)]
    [(24, 25, 27)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1998/39-1996-9069#parecer: number in the line
theorem par_jump_3e2089587cf7 : JumpDefect [(1, 3), (7, 10)]
    [(2, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/1998/62-1996#parecer: number in the line
theorem par_jump_e880e309eff5 : JumpDefect [(1, 90), (92, 110)]
    [(89, 90, 92)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/2000/3-1996#parecer: number in the line
theorem par_jump_7bb703879389 : JumpDefect [(1, 2), (4, 11), (14, 27), (30, 33)]
    [(1, 2, 4), (9, 11, 14), (23, 27, 30)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/2000/71-1999#parecer: number in the line
theorem par_jump_cc7f4616b9eb : JumpDefect [(1, 3), (7, 7)]
    [(2, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/2010/49-2009#parecer: number in the line
theorem par_jump_4b048b03f6ec : JumpDefect [(1, 1), (8, 11)]
    [(0, 1, 8)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/2016/24-2015#parecer: number in the line
theorem par_jump_34586e89589e : JumpDefect [(1, 1), (3, 3), (5, 9)]
    [(0, 1, 3), (1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/2020/9-2020#parecer: items between
theorem par_jump_db4a1b879937 : JumpDefect [(1, 4), (9, 9)]
    [(3, 4, 9)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/2025/17-2025#parecer: number in the line
theorem par_jump_a410d76c799c : JumpDefect [(1, 10), (12, 16)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/2025/21-2025#parecer: number in the line
theorem par_jump_cd2961234736 : JumpDefect [(1, 13), (33, 33), (57, 61), (66, 70), (72, 95)]
    [(12, 13, 33), (13, 33, 57), (18, 61, 66), (23, 70, 72)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/2025/4-2025#parecer: number in the line
theorem par_jump_bc3298bdf261 : JumpDefect [(1, 19), (23, 26)]
    [(18, 19, 23)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/parecer/pgr/2025/8-2025#parecer: number in the line
theorem par_jump_8d3fc157201c : JumpDefect [(1, 2), (59, 86)]
    [(1, 2, 59)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1961/18xxx/18246#text: number in the line (+ 1 more, also read wrongly)
theorem par_jump_442a34734bc3 : JumpDefect [(1, 2), (5, 7)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1961/18xxx/18515#art:145: new heading
theorem par_jump_cff72462c218 : JumpDefect [(2, 8), (19, 22)]
    [(6, 8, 19)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1968/23xxx/23181#text: number in the line (+ 1 more, also read wrongly)
theorem par_jump_0b3965458d6a : JumpDefect [(1, 4), (6, 15)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1968/23xxx/23181#text: not an item number (+ 12 more, also read wrongly)
theorem par_jump_bc24ba6ee66e : JumpDefect [(1, 2), (8, 8)]
    [(1, 2, 8)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1971/142#text: another series
theorem par_jump_c8834996a3f3 : JumpDefect [(1, 7), (21, 22)]
    [(6, 7, 21)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1972/600#text: number in the line
theorem par_jump_713463c64b83 : JumpDefect [(1, 14), (16, 16), (18, 20)]
    [(13, 14, 16), (14, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1972/747#text: outer and inner list
theorem par_jump_4a6cc3925002 : JumpDefect [(1, 2), (15, 15)]
    [(1, 2, 15)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1973/908#text: number in the line
theorem par_jump_9979546e1594 : JumpDefect [(1, 2), (4, 4), (6, 12), (15, 38), (40, 43), (45, 47), (49, 58), (60, 61)]
    [(1, 2, 4), (2, 4, 6), (9, 12, 15), (33, 38, 40), (37, 43, 45), (40, 47, 49), (50, 58, 60)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1973/914#text: outer and inner list
theorem par_jump_65906234626d : JumpDefect [(1, 1), (5, 5), (9, 9)]
    [(0, 1, 5), (1, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1975/721#text: number in the line
theorem par_jump_502ebfca0a7a : JumpDefect [(1, 64), (66, 76)]
    [(63, 64, 66)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1976/362#text: number in the line
theorem par_jump_5f680ca8a5ab : JumpDefect [(1, 37), (39, 73)]
    [(36, 37, 39)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1983/560#text: not an item number
theorem par_jump_54d89392adce : JumpDefect [(1, 13), (174, 174)]
    [(12, 13, 174)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1986/484#art:9: number in the line
theorem par_jump_847c372957a3 : JumpDefect [(1, 76), (78, 83)]
    [(75, 76, 78)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1986/484#art:10: outer and inner list
theorem par_jump_20f49c784258 : JumpDefect [(1, 2), (8, 11)]
    [(1, 2, 8)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1986/484#art:10: outer and inner list
theorem par_jump_0860bddb723c : JumpDefect [(1, 2), (14, 16)]
    [(1, 2, 14)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1986/484#art:10: outer and inner list
theorem par_jump_d4eac81244bb : JumpDefect [(1, 2), (17, 20)]
    [(1, 2, 17)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1993/1xxx/1009#text: number in the line
theorem par_jump_3fc68423af40 : JumpDefect [(1, 2), (4, 12)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/1994/439#chap:ix: not an item number (+ 1 more, also read wrongly)
theorem par_jump_980d1c5d0829 : JumpDefect [(1, 2), (9, 9)]
    [(1, 2, 9)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/2005/121#text: number in the line
theorem par_jump_1a9f3101a1bb : JumpDefect [(8, 11), (13, 17), (19, 20), (24, 25)]
    [(3, 11, 13), (8, 17, 19), (10, 20, 24)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/portaria/2018/58#art:3: number in the line
theorem par_jump_b4e197b3d5e1 : JumpDefect [(1, 80), (82, 98)]
    [(79, 80, 82)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/resolucao-assembleia-republica/2020/49#text: number in the line
theorem par_jump_00ed4dcacea0 : JumpDefect [(1, 1), (6, 7)]
    [(0, 1, 6)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/resolucao-conselho-ministros/1995/54#art:7: number in the line
theorem par_jump_8cb7cbab970a : JumpDefect [(1, 23), (25, 25)]
    [(22, 23, 25)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/resolucao-conselho-ministros/1995/54#art:52: number in the line
theorem par_jump_1a059c3cf46e : JumpDefect [(1, 2), (7, 7), (9, 18)]
    [(1, 2, 7), (2, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/resolucao-conselho-ministros/2003/19#art:4: number in the line
theorem par_jump_237dede06a58 : JumpDefect [(1, 14), (16, 17), (19, 20)]
    [(13, 14, 16), (15, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/resolucao-conselho-ministros/2006/41#text: number in the line
theorem par_jump_a0df8925473a : JumpDefect [(1, 6), (23, 23)]
    [(5, 6, 23)] := jumpDefect _ _ (by decide +kernel)
-- reguladores/anacom/decisoes/2004/410080#decisao: number in the line
theorem par_jump_b99ac1ddfc60 : JumpDefect [(1, 10), (12, 15)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- reguladores/anacom/decisoes/2009/910259#decisao: outer and inner list
theorem par_jump_4fa5773787c0 : JumpDefect [(1, 3), (50, 126)]
    [(2, 3, 50)] := jumpDefect _ _ (by decide +kernel)
-- reguladores/anacom/decisoes/2010/1004720#decisao: outer and inner list
theorem par_jump_b64605d93296 : JumpDefect [(1, 1), (4, 9)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
-- reguladores/anacom/decisoes/2014/1193737#decisao: outer and inner list
theorem par_jump_e219cf89b945 : JumpDefect [(1, 3), (12, 15)]
    [(2, 3, 12)] := jumpDefect _ _ (by decide +kernel)
-- legislacao/aviso/2021/4#art:2~2: not an item number
theorem art_repeat_966b25c7d6d4 : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2)]
    [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/aviso/2022/17#art:2~2: not an item number
theorem art_repeat_90a4de3ea1f8 : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2)]
    [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2), (8, 2), (9, 2), (10, 2), (11, 2), (12, 2), (13, 2), (14, 2), (15, 2), (16, 2), (17, 2), (18, 2)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1961/181175#art:32~2: not an item number
theorem art_repeat_0d652086247e : RepeatDefect [(32, 32), (32, 32)]
    [(0, 32)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/declaracao/1970/141467#art:174~2: not an item number
theorem art_repeat_4f6ab806c4d0 : RepeatDefect [(173, 174), (174, 174), (179, 179)]
    [(1, 174)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1994/257#art:3~2: not an item number
theorem art_repeat_ef1e5d2686de : RepeatDefect [(3, 3), (3, 3), (11, 11), (11, 11), (11, 11), (11, 11)]
    [(0, 3), (2, 11), (3, 11), (4, 11)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-lei/1994/67#art:5~2: not an item number
theorem art_repeat_116e855025c4 : RepeatDefect [(2, 2), (4, 5), (5, 6), (6, 6), (12, 12), (15, 15), (15, 15), (15, 15), (19, 19), (19, 19), (22, 22), (22, 22), (24, 24), (24, 24), (24, 24), (24, 25), (25, 26), (29, 29), (35, 35), (38, 38), (40, 40), (42, 42), (42, 42), (44, 44), (48, 48), (48, 48), (48, 48), (50, 51), (51, 51), (51, 51)]
    [(2, 5), (4, 6), (7, 15), (8, 15), (10, 19), (12, 22), (14, 24), (15, 24), (16, 24), (18, 25), (25, 42), (28, 48), (29, 48), (32, 51), (33, 51)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto-presidente-republica/2001/51#art:7~2: not an item number
theorem art_repeat_64363a67ab34 : RepeatDefect [(4, 4), (7, 7), (7, 7)]
    [(1, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto/1961/44xxx/44135#art:29~2: not an item number
theorem art_repeat_f600e1df9ae8 : RepeatDefect [(1, 4), (29, 29), (29, 29)]
    [(4, 29)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/decreto/1992/13#art:15~2: not an item number
theorem art_repeat_2e9f8dc1dd2e : RepeatDefect [(2, 2), (15, 15), (15, 15), (22, 22)]
    [(1, 15)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1960/17xxx/17645#art:147~2: not an item number
theorem art_repeat_bd5bae73b4fe : RepeatDefect [(147, 147), (147, 148), (150, 150), (150, 150), (153, 153), (153, 154), (156, 156)]
    [(0, 147), (3, 150), (5, 153)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1960/17xxx/17870#art:147~2: not an item number
theorem art_repeat_c0e68c82bff8 : RepeatDefect [(147, 147), (147, 147), (150, 150), (150, 150), (153, 153), (153, 153), (156, 156), (156, 156)]
    [(0, 147), (2, 150), (4, 153), (6, 156)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1960/17xxx/17982#art:147~2: not an item number
theorem art_repeat_04f1d91d16ea : RepeatDefect [(147, 147), (147, 148), (150, 150), (150, 151), (151, 151), (151, 151), (153, 153), (153, 153), (156, 156)]
    [(0, 147), (3, 150), (5, 151), (6, 151), (8, 153)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1960/18xxx/18057#art:156~2: not an item number
theorem art_repeat_068a493356c1 : RepeatDefect [(147, 147), (151, 153), (155, 156), (156, 156)]
    [(5, 156)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1960/18xxx/18063#art:147~2: not an item number
theorem art_repeat_1de189f42a91 : RepeatDefect [(147, 147), (147, 147), (150, 150), (150, 150), (150, 151), (153, 153), (156, 156)]
    [(0, 147), (2, 150), (3, 150)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1960/18xxx/18144#art:147~2: not an item number
theorem art_repeat_23b95a970459 : RepeatDefect [(147, 147), (147, 147), (150, 153), (153, 153), (155, 155), (155, 156), (156, 156)]
    [(0, 147), (5, 153), (7, 155), (9, 156)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1960/18xxx/18176#art:147~2: not an item number
theorem art_repeat_d7ce8f04b2b5 : RepeatDefect [(147, 147), (147, 147), (150, 153), (155, 156), (156, 156)]
    [(0, 147), (7, 156)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1961/18xxx/18390#art:149~2: not an item number
theorem art_repeat_d6c0af065db3 : RepeatDefect [(149, 149), (149, 150), (152, 152), (152, 152), (155, 155), (158, 158), (158, 158)]
    [(0, 149), (3, 152), (6, 158)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1961/18xxx/18470#art:149~2: not an item number
theorem art_repeat_4ee5cbc8d8a7 : RepeatDefect [(149, 149), (149, 149), (152, 152), (152, 152), (154, 158)]
    [(0, 149), (2, 152)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1961/18xxx/18563#art:1694~2: not an item number
theorem art_repeat_a7a993918bf4 : RepeatDefect [(1694, 1694), (1694, 1694), (1694, 1694), (1694, 1694)]
    [(0, 1694), (1, 1694), (2, 1694)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1961/18xxx/18693#art:149~2: not an item number
theorem art_repeat_85885be23733 : RepeatDefect [(149, 149), (149, 152), (152, 152), (152, 152), (155, 156), (158, 158), (158, 158)]
    [(0, 149), (4, 152), (5, 152), (9, 158)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1961/18xxx/18858#art:149~2: not an item number
theorem art_repeat_097742fbdbdb : RepeatDefect [(149, 149), (149, 149), (152, 152), (152, 152), (152, 153), (155, 155), (158, 158), (158, 158)]
    [(0, 149), (2, 152), (3, 152), (7, 158)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1961/18xxx/18931#art:149~2: not an item number
theorem art_repeat_96aa080d0b15 : RepeatDefect [(149, 149), (149, 149), (152, 152), (152, 152), (152, 153), (153, 153), (156, 158), (158, 158), (158, 158)]
    [(0, 149), (2, 152), (3, 152), (5, 153), (9, 158), (10, 158)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1962/19xxx/19176#art:149~2: not an item number
theorem art_repeat_0efa68a82305 : RepeatDefect [(149, 149), (149, 149), (152, 156)]
    [(0, 149)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1962/19xxx/19201#art:149~2: not an item number
theorem art_repeat_902f36896133 : RepeatDefect [(149, 149), (149, 149), (152, 152), (152, 152), (155, 156), (158, 158), (158, 158), (158, 158)]
    [(0, 149), (2, 152), (6, 158), (7, 158)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1962/19xxx/19355#art:149~2: not an item number
theorem art_repeat_5d71f2258fa8 : RepeatDefect [(149, 149), (149, 149), (151, 151), (151, 151), (151, 152), (152, 152), (152, 153), (155, 155), (157, 158)]
    [(0, 149), (2, 151), (3, 151), (5, 152), (6, 152)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1962/19xxx/19419#art:149~2: not an item number
theorem art_repeat_1fd24b0db87d : RepeatDefect [(149, 149), (149, 149), (152, 152), (152, 152), (155, 155), (158, 158)]
    [(0, 149), (2, 152)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1962/19xxx/19476#art:304~2: not an item number
theorem art_repeat_8eb89a437094 : RepeatDefect [(300, 300), (302, 302), (304, 304), (304, 305)]
    [(2, 304)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1962/19xxx/19481#art:290~2: not an item number
theorem art_repeat_90d38517d31b : RepeatDefect [(255, 255), (257, 259), (285, 285), (288, 290), (290, 290), (290, 290)]
    [(7, 290), (8, 290)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1962/19xxx/19541#art:149~2: not an item number
theorem art_repeat_bc9eae222087 : RepeatDefect [(149, 149), (149, 149), (152, 152), (152, 153), (155, 155), (158, 158), (158, 158)]
    [(0, 149), (2, 152), (6, 158)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1962/19xxx/19565#art:6~2: not an item number
theorem art_repeat_7a66cadabe56 : RepeatDefect [(5, 6), (6, 6), (6, 7), (7, 9), (9, 9), (9, 9)]
    [(1, 6), (2, 6), (4, 7), (7, 9), (8, 9)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1962/19xxx/19590#art:149~2: not an item number
theorem art_repeat_eeb24c82b177 : RepeatDefect [(149, 149), (149, 149), (151, 153), (155, 155), (158, 158), (158, 158)]
    [(0, 149), (6, 158)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1963/19xxx/19680#art:5~2: not an item number
theorem art_repeat_f8af7498c9d3 : RepeatDefect [(5, 5), (5, 6), (6, 6), (6, 9), (9, 9), (9, 9)]
    [(0, 5), (2, 6), (3, 6), (7, 9), (8, 9)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1963/20xxx/20002#art:149~2: not an item number
theorem art_repeat_cc6ddef58a37 : RepeatDefect [(149, 149), (149, 149), (151, 152), (152, 152), (152, 156), (158, 158), (158, 158)]
    [(0, 149), (3, 152), (4, 152), (10, 158)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1963/20xxx/20256#art:7~2: not an item number
theorem art_repeat_717bbd4f27ed : RepeatDefect [(7, 7), (7, 7), (7, 7), (7, 7), (10, 10)]
    [(0, 7), (1, 7), (2, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1963/20xxx/20264#art:149~2: not an item number
theorem art_repeat_3df097997331 : RepeatDefect [(149, 149), (149, 149), (152, 152), (152, 152), (152, 152), (152, 152), (152, 152), (155, 155), (158, 158), (158, 158)]
    [(0, 149), (2, 152), (3, 152), (4, 152), (5, 152), (8, 158)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1964/20xxx/20529#art:160~2: not an item number
theorem art_repeat_3f3851831adc : RepeatDefect [(160, 160), (160, 160), (163, 164), (166, 166), (169, 169), (169, 169)]
    [(0, 160), (5, 169)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1964/20xxx/20895#art:8~2: not an item number
theorem art_repeat_5d9a13269c7b : RepeatDefect [(6, 6), (8, 8), (8, 8), (15, 15)]
    [(1, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1965/21xxx/21450#art:133~2: not an item number
theorem art_repeat_43c67732d356 : RepeatDefect [(131, 131), (133, 133), (133, 133), (1676, 1676)]
    [(1, 133)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1965/21xxx/21547#art:6~2: not an item number
theorem art_repeat_803ae7fe093a : RepeatDefect [(6, 6), (6, 7), (7, 7)]
    [(0, 6), (2, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1966/21xxx/21949#art:3~2: not an item number
theorem art_repeat_307f5160f1ad : RepeatDefect [(3, 3), (3, 4), (4, 5), (5, 5), (5, 6), (6, 7), (7, 7), (7, 8), (12, 12)]
    [(0, 3), (2, 4), (4, 5), (5, 5), (7, 6), (9, 7), (10, 7)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1966/21xxx/21952#art:2~2: not an item number
theorem art_repeat_9550654c4475 : RepeatDefect [(1, 2), (2, 2), (2, 2), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (12, 12), (14, 14)]
    [(1, 2), (2, 2), (4, 5), (5, 5), (6, 5), (7, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1966/22xxx/22331#art:1764~2: not an item number
theorem art_repeat_e8a7d1e16e03 : RepeatDefect [(131, 131), (1764, 1764), (1764, 1764), (1764, 1764)]
    [(1, 1764), (2, 1764)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1967/22xxx/22437#art:2~2: not an item number
theorem art_repeat_21580daf4d80 : RepeatDefect [(1, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 3), (5, 5), (5, 5), (5, 5), (5, 5), (5, 6), (6, 7), (7, 7), (7, 7), (7, 7), (7, 8), (8, 8), (8, 9), (9, 9), (12, 15)]
    [(1, 2), (2, 2), (4, 3), (5, 3), (6, 3), (8, 5), (9, 5), (10, 5), (11, 5), (13, 6), (15, 7), (16, 7), (17, 7), (18, 7), (20, 8), (21, 8), (23, 9)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1967/22xxx/22644#art:1~2: not an item number
theorem art_repeat_d02da6d56910 : RepeatDefect [(1, 1), (1, 1), (1, 1), (3, 3), (3, 3), (3, 3), (8, 8), (10, 10), (10, 10), (10, 10), (13, 13)]
    [(0, 1), (1, 1), (3, 3), (4, 3), (7, 10), (8, 10)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1968/23xxx/23534#art:313~2: not an item number
theorem art_repeat_b941144b9a32 : RepeatDefect [(313, 313), (313, 313)]
    [(0, 313)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1970/19#art:5~2: not an item number
theorem art_repeat_d78fe5ae6611 : RepeatDefect [(3, 5), (5, 6), (6, 7), (7, 10), (10, 10)]
    [(2, 5), (4, 6), (6, 7), (10, 10)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1971/466#art:5~2: not an item number
theorem art_repeat_c708dd3f0d28 : RepeatDefect [(2, 2), (5, 5), (5, 5), (7, 8), (10, 10), (16, 16)]
    [(1, 5)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1971/47#art:13~2: not an item number
theorem art_repeat_192060ff2b50 : RepeatDefect [(1, 1), (3, 3), (13, 13), (13, 13), (21, 21), (31, 31), (36, 37), (61, 61)]
    [(2, 13)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1971/726#art:3~2: not an item number
theorem art_repeat_ef8c52260a58 : RepeatDefect [(1, 1), (3, 3), (3, 6), (6, 6), (9, 11), (11, 11)]
    [(1, 3), (5, 6), (9, 11)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1971/98#art:3~2: not an item number
theorem art_repeat_7cdd8736391f : RepeatDefect [(1, 3), (3, 3), (3, 5), (5, 5), (5, 5), (5, 6), (6, 6), (6, 7), (9, 9), (12, 12)]
    [(2, 3), (3, 3), (6, 5), (7, 5), (8, 5), (10, 6), (11, 6)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1972/115#art:1528~2: not an item number
theorem art_repeat_4caae39564eb : RepeatDefect [(1528, 1528), (1528, 1528)]
    [(0, 1528)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1972/444#art:2~2: not an item number
theorem art_repeat_4cbbe22eee54 : RepeatDefect [(1, 2), (2, 2), (7, 8), (8, 8), (8, 8), (8, 9), (11, 11)]
    [(1, 2), (4, 8), (5, 8), (6, 8)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1972/679#art:66~2: not an item number
theorem art_repeat_b2bf40e62d15 : RepeatDefect [(66, 66), (66, 66), (66, 66), (508, 508), (1143, 1143), (1154, 1154), (1165, 1165), (1197, 1197), (1197, 1197)]
    [(0, 66), (1, 66), (7, 1197)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1972/86#art:332~2: not an item number
theorem art_repeat_9a4a5bff6c01 : RepeatDefect [(331, 332), (332, 333)]
    [(1, 332)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1973/71#art:2971~2: not an item number
theorem art_repeat_5b6b3987ddfe : RepeatDefect [(2971, 2971), (2971, 2971), (2971, 2972), (2972, 2972), (2972, 2972), (2980, 2980)]
    [(0, 2971), (1, 2971), (3, 2972), (4, 2972)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1975/282#art:158~2: not an item number
theorem art_repeat_342b23bf24e0 : RepeatDefect [(150, 150), (158, 158), (158, 158)]
    [(1, 158)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/portaria/1996/135#art:9~2: not an item number
theorem art_repeat_0480930ffb15 : RepeatDefect [(9, 9), (9, 9), (9, 9), (11, 11), (13, 13)]
    [(0, 9), (1, 9)] := repeatDefect _ _ (by decide +kernel)
-- legislacao/resolucao/1979/186#art:7~2: not an item number (+ 1 more, also read wrongly)
theorem art_repeat_06c910c9b57e : RepeatDefect [(7, 7), (7, 7), (7, 7)]
    [(0, 7), (1, 7)] := repeatDefect _ _ (by decide +kernel)

/-! ## Controls: the same checkers refuse a planted fault -/
example : chkRepeat [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 24), (26, 29), (31, 31), (33, 39), (41, 61), (63, 64), (66, 113), (116, 127), (129, 133), (135, 142), (144, 149), (151, 151), (153, 156)] [(1, 1)] = false := by decide +kernel
example : chkRepeat [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 24), (26, 29), (31, 31), (33, 39), (41, 61), (63, 64), (66, 113), (116, 127), (129, 133), (135, 142), (144, 149), (151, 151), (153, 156)] [] = false := by decide +kernel
example : chkJump [(1, 1), (5, 6)] [(0, 1, 6)] = false := by decide +kernel
example : chkDate 1966 6 30 30 = false := by decide  -- the last day of that month exists

end National.DefPT
