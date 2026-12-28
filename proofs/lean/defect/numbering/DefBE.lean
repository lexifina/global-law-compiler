-- proof-id: pf-1402003c310f
import SeqFaults
import DateFaults
/-!
# Belgium: numbered lists and dates that depart from the plain order

29 of the 1590 theorems are the proof of a published error record, and one of a record withdrawn since. The other 1560 were each compared with the held
text of the provision named above them. In 1089 the numbers are printed as stated and the law itself explains the
repeat or the gap: a true statement about the printed numbering, not a fault. In 127 they are printed as stated and
the held text does not explain it: every one was read with its surrounding text, and none is claimed
here as an error. 344 are withdrawn: the list had been read wrongly from the text, so the
statement says nothing about the law. The withdrawn and the explained ones were first sorted by rule. Then each was
read once, in the provision named above it, from an extract of the held text at the places concerned, and the full
text was opened where the extract did not settle the matter: 102 of 9,081 over all ten countries changed class. Where
a comment only counts further provisions, those were sorted by rule. In 15 the list was corrected against the text;
the comment says how. Where one theorem stands for several provisions, the comment names one of the strongest class
and counts the others.

A list is written by its runs of consecutive numbers: `[(1, 3), (3, 7)]` is 1, 2, 3, 3, 4, 5, 6, 7. `RepeatDefect`
and `JumpDefect` (lib/SeqFaults.lean) give every place, counted from 0, where a number repeats or numbers are left
out; `NoSuchDate y m d n` (lib/DateFaults.lean) says that month `m` has `n` days. Encoded: the numbers as printed, in
document order; a list may start after its first number when that stands in the heading line. The line above each
names the provision (act#place), except where the text explains nothing. -/
namespace National.DefBE
open SeqFaults DateFaults

/-! ## Carried by a published error record (29, and one withdrawn since)

Each is the proof behind the error record named above it (`errors/`): two items of one list of the law bear the same
number, or a printed date does not exist. -/
-- error record 1c8d622b38fc97705511addad931: arrete/agence-federale-medicaments-produits-sante/2021/2021031923#pre
theorem date_2021_4_31 : NoSuchDate 2021 4 31 30 := noSuchDate (by decide)
-- error record 2ed733d9ce4935acb526bf56bad7: arrete/autorite-flamande/2020/2020044669#art:24
theorem date_2021_6_31 : NoSuchDate 2021 6 31 30 := noSuchDate (by decide)
-- error record e1bd63c9cbfaae972050e06dff74: arrete/commission-communautaire-francaise-region-bruxel/2004/2004031370#art:63
-- The same date or numbering is also at arrete/brussels-capital/1997/1997031453#text and 3 more, which this record does not cover.
-- error record 3c22ad6b4d3d9b4ebdce031e8006: arrete/commission-communautaire-francaise-region-bruxel/2004/2004031370#art:62
-- error record 409fbaf7a3d126b507fd47895a9f: arrete/commission-communautaire-francaise-region-bruxel/2004/2004031370#art:63
-- error record 57ed34d80a5dbb0c76a46136f783: arrete/cocof/1998/1999031025#pre
-- error record 5b4147ea0a0e4a73042c1454eddf: arrete/brussels-capital/1997/1997031453#text
-- error record ac6672ee083400f483ceba337d7b: arrete/commission-communautaire-francaise-region-bruxel/1999/1999031356#pre
theorem date_1997_2_29 : NoSuchDate 1997 2 29 28 := noSuchDate (by decide)
-- error record 8ff0aa5792a481f008339a10c63e: arrete/brussels-capital/1997/1997031534#art:1
-- The same date or numbering is also at arrete/brussels-capital/1997/1997031534#pre, which this record does not cover.
-- error record 1296f7fd12194584cac70ce24d9f: arrete/brussels-capital/1997/1997031534#pre
-- error record ed1d0bb7558aef5ad67ab2a19f67: arrete/brussels-capital/1997/1997031534#pre
theorem date_1995_9_31 : NoSuchDate 1995 9 31 30 := noSuchDate (by decide)
-- error record f879859ec3d18fc55be026c342d5: arrete/communaute-flamande/2000/2000036001#art:4
-- The same date or numbering is also at arrete/classes-moyennes-agriculture/2000/2000016259#art:1, which this record does not cover.
-- error record f49ca04d5359fd4332a223527556: arrete/classes-moyennes-agriculture/2000/2000016259#art:1
theorem date_2000_11_31 : NoSuchDate 2000 11 31 30 := noSuchDate (by decide)
-- error record 044e1c0ee5e5eab2b3d10d1eb075: arrete/communaute-flamande/2004/2005035041#art:7
theorem date_2005_4_31 : NoSuchDate 2005 4 31 30 := noSuchDate (by decide)
-- record withdrawn since: loi/finances/1998/1998003158#art:38
-- The same date or numbering is also at arrete/emploi-travail-concertation-sociale/2004/2004201780#art:7, which this record does not cover.
-- error record cc10eaa2ca381f9d6fd8bfae133b: arrete/emploi-travail-concertation-sociale/2004/2004201780#art:7
theorem date_1998_2_29 : NoSuchDate 1998 2 29 28 := noSuchDate (by decide)
-- error record r:a53c09c5238ec321ddbbdf56338e82bf: autre/autorite-flamande/2016/2016A36660#art:1
-- The same date or numbering is also at arrete/emploi-travail/1982/1982000536#art:13, which this record does not cover.
-- error record f35b0f37ab760d97f92990459354: arrete/emploi-travail/1982/1982000536#art:13
-- error record r:6ba87470b9f4dcd628c348cce488aab9: autre/autorite-flamande/2016/2016A36660#art:1
theorem date_1990_6_31 : NoSuchDate 1990 6 31 30 := noSuchDate (by decide)
-- error record 74a790e638782e933e00d50e4473: arrete/emploi-travail/1999/1999012290#art:3
theorem date_1999_9_31 : NoSuchDate 1999 9 31 30 := noSuchDate (by decide)
-- error record 37f3e4e0d1b1c41421da8b1e1b6a: arrete/mobilite-transports/2020/2020042496#art:7
-- The same date or numbering is also at arrete/finances/2010/2010003407#art:4, which this record does not cover.
theorem date_2009_2_29 : NoSuchDate 2009 2 29 28 := noSuchDate (by decide)
-- error record 632c673c5b7c0856412cc9c1ca38: arrete/french-community/2001/2001029310#pre
theorem date_2001_2_29 : NoSuchDate 2001 2 29 28 := noSuchDate (by decide)
-- error record 5b2e2a98cb4d55d218a8cdb812af: arrete/french-community/2001/2001029571#pre
theorem date_2003_9_31 : NoSuchDate 2003 9 31 30 := noSuchDate (by decide)
-- error record 74edb0f7fdb68116369ade11ec26: arrete/french-community/2009/2009029278#pre
theorem date_2004_4_31 : NoSuchDate 2004 4 31 30 := noSuchDate (by decide)
-- error record 6c666040697ec6e0a6b1a24f1d38: arrete/justel/1980/1980111808#art:1
theorem date_1983_9_31 : NoSuchDate 1983 9 31 30 := noSuchDate (by decide)
-- error record 6d8ae735c60ab64ad42f8d9a6d5b: arrete/justice/1991/1991010334#art:2
theorem date_1992_6_31 : NoSuchDate 1992 6 31 30 := noSuchDate (by decide)
-- error record 4c504c65e7ab4721738219571338: arrete/mobilite-transports/2003/2003014274#art:7
-- The same date or numbering is also at arrete/mobilite-transports/2003/2003014274#art:4, which this record does not cover.
-- error record fc3657ec1168fc916d9d1012cf01: arrete/mobilite-transports/2003/2003014274#art:4
theorem date_2003_11_31 : NoSuchDate 2003 11 31 30 := noSuchDate (by decide)
-- error record e524603fe03d6425dac459af50ed: arrete/region-wallonne-region-wallonne/2006/2006201579#pre
theorem date_2002_11_31 : NoSuchDate 2002 11 31 30 := noSuchDate (by decide)
-- error record ea3305f9dca3bf87aeb564ae1679: arrete/region-wallonne/1999/1999027251#pre
theorem date_1997_9_31 : NoSuchDate 1997 9 31 30 := noSuchDate (by decide)
-- error record a794a2f9d135ed63e1104f0040f2: arrete/region-wallonne/2004/2004201351#art:3
theorem date_2004_9_31 : NoSuchDate 2004 9 31 30 := noSuchDate (by decide)
-- error record 3e00666381202e3d86d0f4bd9229: arrete/sante-publique-securite-chaine-alimentaire-envir/2006/2006022499#art:5
theorem date_2006_6_31 : NoSuchDate 2006 6 31 30 := noSuchDate (by decide)
-- error record 319faf8945341a66f8855c59e63d: arrete/wallonia-service/2009/2009200253#art:31bis
-- The same date or numbering is also at arrete/sante-publique-securite-chaine-alimentaire-envir/2014/2014024327#art:34, which this record does not cover.
-- error record b063cd379b11868375df69b837f2: arrete/sante-publique-securite-chaine-alimentaire-envir/2014/2014024327#art:34
theorem date_2009_4_31 : NoSuchDate 2009 4 31 30 := noSuchDate (by decide)
-- error record bf1382cef6e3261cbf5ea666b7cf: arrete/sante-publique-securite-chaine-alimentaire-envir/2019/2020010285#art:2
theorem date_2020_9_31 : NoSuchDate 2020 9 31 30 := noSuchDate (by decide)
-- error record 069dfc6a08b939066a4be0731926: arrete/securite-sociale/2007/2007023218#pre
theorem date_1982_2_29 : NoSuchDate 1982 2 29 28 := noSuchDate (by decide)
-- error record e053c17a11272b90a4e7b442576e: arrete/securite-sociale/2013/2013022550#pre
theorem date_2013_2_29 : NoSuchDate 2013 2 29 28 := noSuchDate (by decide)
-- error record 16cff5066d6013fad7538abb1524: arrete/securite-sociale/2022/2022033605#text
theorem date_2023_6_31 : NoSuchDate 2023 6 31 30 := noSuchDate (by decide)
-- error record dea50698153aef8f011c7d5a200a: decret/french-community/1998/1999029351#art:2
theorem date_1998_11_31 : NoSuchDate 1998 11 31 30 := noSuchDate (by decide)
-- error record aefd269044266efbe4375c459b30: decret/wallonia-service/2021/2021031757#art:65
-- The same date or numbering is also at decret/wallonia-service/2016/2016203973#art:6 and 1 more, which this record does not cover.
-- error record c23b92d0628518c501fb7a73c3c9: decret/wallonia-service/2016/2016203973#art:6
-- error record f1fabef6fd8e98b666cb7fe071ed: decret/wallonia-service/2021/2021031757#art:62
theorem date_2021_9_31 : NoSuchDate 2021 9 31 30 := noSuchDate (by decide)
-- accord/autorite-flamande/2013/2013204999#art:5 (and 7 more)
-- error record 3902a3dc88bb62508ac230d63c1f: accord/autorite-flamande/2013/2013204999#art:5
theorem par_repeat_c55ed1907efc : RepeatDefect [(1, 4), (4, 4)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/1991/1991035883#art:22 (and 19 more)
-- error record 2ea3104663b9f3c9181b3752bae1: decret/region-wallonne/2003/2004200061#art:67
-- error record eae64d4829b67acf8924bd8b9552: decret/region-wallonne/2003/2004200061#art:63
theorem par_repeat_262e8db2315c : RepeatDefect [(1, 2), (2, 3)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/1995/1995035883#art:4~2 (and 3 more)
-- error record 0f3601ad470a3b05f3e8e6fee318: reglement/communications/1991/1991091250#art:5.2.1
theorem par_repeat_b9d0a5bdd890 : RepeatDefect [(1, 6), (6, 6)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)

/-! ## Printed twice, and not explained by the text (70)

The number stands twice in one list or in two articles in a row, and nothing in the held text explains it. All were
read in place. No error is
claimed, and the provisions are not named. -/
theorem par_repeat_229688a0c591 : RepeatDefect [(1, 3), (3, 3)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_b542a7d8d040 : RepeatDefect [(2, 2), (2, 2)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_0786f9f85fde : RepeatDefect [(8, 8), (8, 8)]
    [(0, 8)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_351ee163e835 : RepeatDefect [(1, 3), (5, 5), (5, 5)]
    [(3, 5)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_5e46f79ec133 : RepeatDefect [(1, 3), (3, 6)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_7d93904bde79 : RepeatDefect [(1, 4), (4, 4), (6, 6)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_e017b3ddc7d4 : RepeatDefect [(1, 54), (54, 287)]
    [(53, 54)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_d181d1ff878b : RepeatDefect [(1, 20), (20, 22)]
    [(19, 20)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_23be5aca025b : RepeatDefect [(1, 3), (3, 3)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_aa1c635ce7db : RepeatDefect [(1, 3), (3, 5)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_bd125a3fb4af : RepeatDefect [(1, 2), (2, 3)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_141f97ccf473 : RepeatDefect [(1, 3), (3, 7)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_4457264cf06f : RepeatDefect [(1, 2), (2, 2)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_30807bc63734 : RepeatDefect [(1, 4), (4, 8)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_2eeaddc295cd : RepeatDefect [(1, 4), (4, 6)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_46c48d533f6b : RepeatDefect [(1, 4), (4, 5)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_6934b83540a6 : RepeatDefect [(1, 8), (8, 10)]
    [(7, 8)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_19e55a3c50a8 : RepeatDefect [(1, 15), (15, 17)]
    [(14, 15)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_9671034a9246 : RepeatDefect [(1, 10), (10, 13)]
    [(9, 10)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_bfacabcb3ac5 : RepeatDefect [(1, 12), (12, 14)]
    [(11, 12)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_281e7ea6f16a : RepeatDefect [(1, 6), (6, 7)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_e29ba6ea0224 : RepeatDefect [(1, 7), (7, 7)]
    [(6, 7)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_dce5093ae25b : RepeatDefect [(1, 15), (15, 15)]
    [(14, 15)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_fa11629ce927 : RepeatDefect [(1, 31), (31, 31)]
    [(30, 31)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_be9190ec7bba : RepeatDefect [(1, 3), (8, 11), (11, 12)]
    [(6, 11)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_58f1ac57a446 : RepeatDefect [(1, 3), (3, 3), (5, 5)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_79dd4084a9f7 : RepeatDefect [(1, 5), (5, 5)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_a1d7f018ea0a : RepeatDefect [(1, 2), (2, 12)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_730ec811efbb : RepeatDefect [(1, 2), (2, 5), (5, 5)]
    [(1, 2), (5, 5)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_1cce4d596631 : RepeatDefect [(2, 2), (2, 5)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_fe46314ab97a : RepeatDefect [(1, 19), (19, 30)]
    [(18, 19)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_455fb3f5973e : RepeatDefect [(1, 12), (12, 13)]
    [(11, 12)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_0d6c13a2c75d : RepeatDefect [(1, 10), (10, 10)]
    [(9, 10)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_33482432390a : RepeatDefect [(1, 68), (70, 77), (77, 85)]
    [(75, 77)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_75089f9d7cde : RepeatDefect [(1, 5), (5, 31)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_2526da35162d : RepeatDefect [(1, 15), (15, 26)]
    [(14, 15)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_7473811c067c : RepeatDefect [(1, 13), (15, 71), (71, 71), (73, 73)]
    [(69, 71)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_9e9cae5fad6d : RepeatDefect [(1, 8), (8, 8)]
    [(7, 8)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_d3365dd661cf : RepeatDefect [(2, 2), (2, 2)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_e55a440b85b0 : RepeatDefect [(1, 2), (2, 5)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_828ee9509dba : RepeatDefect [(1, 2), (4, 4), (4, 7)]
    [(2, 4)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_8797a310c41a : RepeatDefect [(1, 1), (1, 4)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_335e448ba976 : RepeatDefect [(1, 1), (1, 2)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_0f331c0be674 : RepeatDefect [(1, 1), (1, 3)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_4362431302e5 : RepeatDefect [(1, 1), (1, 15)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_f1ea56d53858 : RepeatDefect [(1, 1), (1, 7)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_f679aa3f6565 : RepeatDefect [(1, 1), (1, 6)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_42f831d20081 : RepeatDefect [(1, 1), (1, 39)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_37e369b88fea : RepeatDefect [(1, 1), (1, 10)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_2f7dba740cc9 : RepeatDefect [(1, 1), (1, 12)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_07b0062ab39d : RepeatDefect [(1, 1), (1, 1)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_343904b5691d : RepeatDefect [(1, 1), (1, 1), (3, 3)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_3ce3c64f2927 : RepeatDefect [(1, 1), (1, 1), (1, 7)]
    [(0, 1), (1, 1)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_ec670a4f0a9f : RepeatDefect [(1, 1), (1, 1), (1, 6)]
    [(0, 1), (1, 1)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_69dfc534e9fa : RepeatDefect [(1, 1), (1, 1), (1, 13)]
    [(0, 1), (1, 1)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_4965a91ebc54 : RepeatDefect [(1, 6), (6, 6)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_241172686296 : RepeatDefect [(1, 1), (1, 93)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_54a51790d40f : RepeatDefect [(1, 16), (16, 18), (18, 22), (22, 22), (22, 25)]
    [(15, 16), (18, 18), (23, 22), (24, 22)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_2543b72301ec : RepeatDefect [(1, 13), (13, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 26), (26, 26), (26, 26), (26, 93)]
    [(12, 13), (14, 14), (15, 14), (16, 14), (17, 14), (18, 14), (19, 14), (20, 14), (21, 14), (34, 26), (35, 26), (36, 26)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_8a45e5b757e3 : RepeatDefect [(1, 1), (1, 5), (5, 5), (5, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 19), (19, 19), (19, 21)]
    [(0, 1), (5, 5), (6, 5), (18, 16), (19, 16), (20, 16), (21, 16), (22, 16), (23, 16), (24, 16), (25, 16), (26, 16), (27, 16), (28, 16), (29, 16), (30, 16), (31, 16), (32, 16), (33, 16), (34, 16), (35, 16), (36, 16), (37, 16), (38, 16), (39, 16), (40, 16), (41, 16), (42, 16), (43, 16), (44, 16), (45, 16), (46, 16), (47, 16), (48, 16), (49, 16), (50, 16), (51, 16), (52, 16), (53, 16), (54, 16), (55, 16), (56, 16), (57, 16), (58, 16), (59, 16), (60, 16), (61, 16), (65, 19), (66, 19)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_05fb37e6812e : RepeatDefect [(1, 4), (4, 4)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_4d1bc7b2b068 : RepeatDefect [(1, 5), (7, 7), (7, 8)]
    [(5, 7)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_46ad99467442 : RepeatDefect [(2, 14), (14, 18)]
    [(12, 14)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_8e7e8afbe28c : RepeatDefect [(1, 20), (20, 37)]
    [(19, 20)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_59ec42e22163 : RepeatDefect [(1, 10), (10, 10), (10, 17)]
    [(9, 10), (10, 10)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_b6e359569665 : RepeatDefect [(1, 9), (9, 22), (22, 31), (31, 31)]
    [(8, 9), (22, 22), (32, 31)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_0a080d320896 : RepeatDefect [(1, 21), (21, 21), (21, 21), (21, 22), (22, 22), (22, 23), (23, 23), (23, 53), (53, 161), (161, 161), (161, 161), (161, 161), (161, 165)]
    [(20, 21), (21, 21), (22, 21), (24, 22), (25, 22), (27, 23), (28, 23), (59, 53), (168, 161), (169, 161), (170, 161), (171, 161)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_aba224ae6b34 : RepeatDefect [(1, 2), (2, 45), (45, 45), (45, 45), (45, 48), (48, 59), (61, 75), (75, 75), (75, 78), (78, 78), (78, 78), (78, 78), (78, 78), (78, 78), (78, 78), (78, 78), (78, 78), (78, 107)]
    [(1, 2), (45, 45), (46, 45), (47, 45), (51, 48), (78, 75), (79, 75), (83, 78), (84, 78), (85, 78), (86, 78), (87, 78), (88, 78), (89, 78), (90, 78), (91, 78)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_f0938464d9d0 : RepeatDefect [(2, 2), (2, 3)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
theorem art_repeat_a3c4d5a10afa : RepeatDefect [(1, 13), (13, 23)]
    [(12, 13)] := repeatDefect _ _ (by decide +kernel)

/-! ## Numbers left out, and not explained by the text (57)

The numbers are printed as stated and the held text does not say why some are missing. All were read in place. Mostly
the held text is the law as in force, or a translation, where a repealed item can vanish without a mark; the held
copy may also have lost a line. No error is claimed,
and the provisions are not named. -/
theorem par_jump_85edfe27704c : JumpDefect [(1, 1), (3, 5)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_bfe000c5cbbb : JumpDefect [(1, 5), (7, 7)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_5133c0bc7fcd : JumpDefect [(1, 4), (6, 7)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_8a8f3fd4d023 : JumpDefect [(1, 1), (3, 6)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_3e8454915ed0 : JumpDefect [(1, 1), (5, 5)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_9df53212b257 : JumpDefect [(1, 16), (18, 18)]
    [(15, 16, 18)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_d40430729c70 : JumpDefect [(1, 1), (3, 3)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_594ce4a888d3 : JumpDefect [(1, 2), (4, 4)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_7eb4084fc0dc : JumpDefect [(1, 3), (8, 9)]
    [(2, 3, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_652cb348dc37 : JumpDefect [(7, 7), (9, 9)]
    [(0, 7, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_2f78e82d0e2c : JumpDefect [(1, 3), (6, 9)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_e231e0bcf29f : JumpDefect [(1, 3), (5, 5)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_9fbde5af7d1a : JumpDefect [(1, 1), (3, 4)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_2ebf28a69567 : JumpDefect [(1, 24), (26, 28)]
    [(23, 24, 26)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_34371ea6235c : JumpDefect [(1, 3), (5, 7)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_dcaf830ef0b5 : JumpDefect [(1, 2), (4, 6)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_c243b5f55421 : JumpDefect [(1, 2), (4, 9)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_ba60656c8fbe : JumpDefect [(1, 3), (13, 14)]
    [(2, 3, 13)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_8c2d328418fd : JumpDefect [(38, 41), (46, 46), (48, 48), (57, 57), (59, 59), (63, 63)]
    [(3, 41, 46), (4, 46, 48), (5, 48, 57), (6, 57, 59), (7, 59, 63)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_0d25aca275a2 : JumpDefect [(2, 15), (17, 25)]
    [(13, 15, 17)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_0b3965458d6a : JumpDefect [(1, 4), (6, 15)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_fefc01e764bc : JumpDefect [(1, 1), (3, 3), (5, 8), (10, 13), (18, 22), (24, 25), (29, 35), (37, 38), (40, 43)]
    [(0, 1, 3), (1, 3, 5), (5, 8, 10), (9, 13, 18), (14, 22, 24), (16, 25, 29), (23, 35, 37), (25, 38, 40)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_2c5104a8b74a : JumpDefect [(1, 1), (3, 3), (5, 8), (10, 10), (12, 13), (18, 22), (24, 25), (29, 35), (37, 38), (40, 40), (42, 43)]
    [(0, 1, 3), (1, 3, 5), (5, 8, 10), (6, 10, 12), (8, 13, 18), (13, 22, 24), (15, 25, 29), (22, 35, 37), (24, 38, 40), (25, 40, 42)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_f11969ff9e9d : JumpDefect [(1, 1), (4, 4), (6, 10), (12, 12), (14, 18), (20, 24), (26, 28), (30, 30), (32, 38), (40, 41), (45, 45), (47, 63)]
    [(0, 1, 4), (1, 4, 6), (6, 10, 12), (7, 12, 14), (12, 18, 20), (17, 24, 26), (20, 28, 30), (21, 30, 32), (28, 38, 40), (30, 41, 45), (31, 45, 47)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_bc8138f08579 : JumpDefect [(1, 1), (4, 4), (6, 9), (12, 12), (14, 15), (20, 24), (26, 28), (30, 30), (32, 38), (40, 41), (43, 43), (45, 45), (47, 63)]
    [(0, 1, 4), (1, 4, 6), (5, 9, 12), (6, 12, 14), (8, 15, 20), (13, 24, 26), (16, 28, 30), (17, 30, 32), (24, 38, 40), (26, 41, 43), (27, 43, 45), (28, 45, 47)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_4423cad6bc34 : JumpDefect [(1, 1), (7, 10), (13, 16), (21, 24), (26, 31), (33, 33), (35, 40), (43, 44), (46, 46), (48, 67)]
    [(0, 1, 7), (4, 10, 13), (8, 16, 21), (12, 24, 26), (18, 31, 33), (19, 33, 35), (25, 40, 43), (27, 44, 46), (28, 46, 48)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_707e36ba3c47 : JumpDefect [(1, 2), (4, 5)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_7e1ab3360b16 : JumpDefect [(1, 40), (42, 45)]
    [(39, 40, 42)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_4fbb504dc79d : JumpDefect [(1, 1), (4, 4)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_b94cdd3fe459 : JumpDefect [(1, 95), (97, 138)]
    [(94, 95, 97)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_134d369dd3d0 : JumpDefect [(7, 7), (9, 9), (11, 11)]
    [(0, 7, 9), (1, 9, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_e9d58244bae2 : JumpDefect [(1, 7), (9, 34)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_598e75c6d013 : JumpDefect [(1, 12), (21, 28)]
    [(11, 12, 21)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_85fa8e091b81 : JumpDefect [(1, 2), (6, 7)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_db4a1b879937 : JumpDefect [(1, 4), (9, 9)]
    [(3, 4, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_980d1c5d0829 : JumpDefect [(1, 2), (9, 9)]
    [(1, 2, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_fb952fcc7f95 : JumpDefect [(1, 4), (6, 9)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_3b75061649db : JumpDefect [(1, 3), (6, 9)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_fc32ae064f1e : JumpDefect [(1, 2), (5, 6)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_87a0b3a97000 : JumpDefect [(1, 5), (7, 10)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_dcfd6456e04b : JumpDefect [(1, 10), (12, 50)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_a0cfa4ae874e : JumpDefect [(1, 2), (11, 11)]
    [(1, 2, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_0e6d224b5775 : JumpDefect [(14, 14), (16, 17)]
    [(0, 14, 16)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_af0f5b52f1f3 : JumpDefect [(1, 69), (72, 85), (87, 88)]
    [(68, 69, 72), (82, 85, 87)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_11de09b8495d : JumpDefect [(5, 5), (21, 21)]
    [(0, 5, 21)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_45811d82216f : JumpDefect [(13, 15), (18, 18)]
    [(2, 15, 18)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_bf8a77b0d085 : JumpDefect [(25, 25), (33, 33)]
    [(0, 25, 33)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_0f2c9ab865fb : JumpDefect [(1, 2), (4, 10)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_da79226e71c7 : JumpDefect [(1, 13), (15, 21)]
    [(12, 13, 15)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_ad99c5c1ff9d : JumpDefect [(1, 6), (8, 9)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_45d7891cbf08 : JumpDefect [(2, 2), (4, 4)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_1b6e115350e6 : JumpDefect [(1, 4), (7, 9)]
    [(3, 4, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_09cc1eb2d494 : JumpDefect [(1, 3), (6, 7)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_e14cb77d534a : JumpDefect [(4, 4), (7, 7)]
    [(0, 4, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_0c0a0f5fc736 : JumpDefect [(1, 2), (33, 33)]
    [(1, 2, 33)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_8cbc906d1f40 : JumpDefect [(1, 6), (8, 10)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_7f808b8d247e : JumpDefect [(1, 4), (6, 11)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)

/-! ## Printed as stated, and explained by the law (1089)

True statements about the printed numbering, not faults. Repealed or reserved item: the text says so in place of the
item. Amending text: only the changed items are printed, or the new text is quoted beside the old. Suffix or variant:
5bis, 5a or 5/1 follows 5, or two alternatives share a number. Annex and second text: each has its own numbering.
Versions: the wordings for two regions, dates or languages follow each other. Budget headings: only the headings that
receive money are listed. -/
-- arrete/finances/2026/2026007167#art:7: versions; list corrected: cut where another list begins (+ 8 read wrongly)
theorem par_repeat_3329ff0fe282 : RepeatDefect [(2, 3), (3, 3)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/politique-scientifique/2015/2015021047#art:4: versions (+ 1 read wrongly)
theorem par_repeat_963399ad0559 : RepeatDefect [(1, 5), (5, 6)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/economie-pme-classes-moyennes-energie-affaires-e/2014/2014011007#art:3: versions (+ 1 read wrongly)
theorem par_repeat_87160efa30a7 : RepeatDefect [(1, 9), (9, 9)]
    [(8, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/finances/2021/2021042537#art:30: versions
theorem par_repeat_b796642f1991 : RepeatDefect [(10, 10), (10, 10)]
    [(0, 10)] := repeatDefect _ _ (by decide +kernel)
-- arrete/securite-sociale/2012/2012022341#art:3: versions
theorem par_repeat_5238c077aa00 : RepeatDefect [(1, 13), (13, 19)]
    [(12, 13)] := repeatDefect _ _ (by decide +kernel)
-- arrete/securite-sociale/2014/2014022362#art:3: versions
theorem par_repeat_ea35ae6968a1 : RepeatDefect [(1, 12), (12, 12)]
    [(11, 12)] := repeatDefect _ _ (by decide +kernel)
-- arrete/securite-sociale/2017/2017040909#art:3: versions
theorem par_repeat_59d8bea6113b : RepeatDefect [(1, 3), (3, 8), (10, 23)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/affaires-economiques/1994/1994011381#art:27: amending text
theorem par_jump_cc124dd2f158 : JumpDefect [(25, 25), (28, 29)]
    [(0, 25, 28)] := jumpDefect _ _ (by decide +kernel)
-- arrete/mobilite-transports/2020/2020043086#art:8: repealed or reserved item (+ 1 read wrongly)
theorem par_jump_c21a8f06fec8 : JumpDefect [(1, 10), (12, 21)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- autre/cour-constitutionnelle/2026/2026005626#par:2~2: repealed or reserved item (+ 8 read wrongly)
theorem par_jump_fff4aac3340d : JumpDefect [(1, 2), (5, 5)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2025/2025002396#art:5: amending text; list corrected: cut where another list begins
theorem par_jump_b510e186c408 : JumpDefect [(8, 8), (12, 15)]
    [(0, 8, 12)] := jumpDefect _ _ (by decide +kernel)
-- arrete/justel/1957/1957010501#art:1: repealed or reserved item
theorem par_jump_1952a3f1dd86 : JumpDefect [(1, 32), (36, 36), (39, 46), (49, 51), (54, 66), (72, 75)]
    [(31, 32, 36), (32, 36, 39), (40, 46, 49), (43, 51, 54), (56, 66, 72)] := jumpDefect _ _ (by decide +kernel)
-- arrete/justel/1957/1957010501#art:2: repealed or reserved item
theorem par_jump_0c2f5ff0407a : JumpDefect [(1, 31), (35, 36), (39, 66), (71, 77)]
    [(30, 31, 35), (32, 36, 39), (60, 66, 71)] := jumpDefect _ _ (by decide +kernel)
-- arrete/justel/1957/1957010501#art:6: repealed or reserved item
theorem par_jump_9017b476f2f2 : JumpDefect [(1, 30), (33, 59), (64, 74)]
    [(29, 30, 33), (56, 59, 64)] := jumpDefect _ _ (by decide +kernel)
-- autre/cour-constitutionnelle/2026/2026001167#art:70: repealed or reserved item
theorem par_jump_035497685836 : JumpDefect [(103, 107), (110, 110)]
    [(4, 107, 110)] := jumpDefect _ _ (by decide +kernel)
-- decret/wallonia-service/2010/2011200519#art:20: repealed or reserved item
theorem par_jump_9f3ca8224855 : JumpDefect [(1, 14), (17, 21)]
    [(13, 14, 17)] := jumpDefect _ _ (by decide +kernel)
-- loi/affaires-etrangeres-commerce-exterieur-cooperati/2019/2019030973#art:6.03: repealed or reserved item
theorem par_jump_172caf5e3605 : JumpDefect [(2, 2), (6, 6)]
    [(0, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- loi/securite-sociale/2014/2014022247#art:3: amending text
theorem par_jump_f370f1de7eb1 : JumpDefect [(1, 15), (80, 96)]
    [(14, 15, 80)] := jumpDefect _ _ (by decide +kernel)
-- accord/autorite-flamande/2017/2017020442#art:18~2: suffix or variant (+ 1 more)
theorem art_repeat_f1ee06fb4a07 : RepeatDefect [(1, 18), (18, 19)]
    [(17, 18)] := repeatDefect _ _ (by decide +kernel)
-- arrete/communaute-germanophone/2012/2012201618#art:2~2: second text (+ 5 more, 30 read wrongly)
theorem art_repeat_d14ea6330304 : RepeatDefect [(2, 2), (2, 2)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/affaires-economiques/1988/1988011271#art:5~2: suffix or variant
theorem art_repeat_c2380c271af9 : RepeatDefect [(1, 5), (5, 6), (6, 6), (6, 6), (6, 6), (6, 8)]
    [(4, 5), (6, 6), (7, 6), (8, 6), (9, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/affaires-economiques/1999/1999011140#art:1~2: second text, amending text
theorem art_repeat_317194ec0413 : RepeatDefect [(1, 1), (1, 2), (2, 4), (4, 7)]
    [(0, 1), (2, 2), (5, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/affaires-economiques/2001/2001011321#art:2~2: amending text (+ 63 more, 1 read wrongly)
theorem art_repeat_7129c03439de : RepeatDefect [(1, 2), (2, 4)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/affaires-economiques/2002/2002002197#art:3~2: amending text (+ 21 more, 1 read wrongly)
theorem art_repeat_01a694e9b1f1 : RepeatDefect [(1, 3), (3, 4)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/affaires-economiques/2002/2002011390#art:3~2: amending text (+ 6 more)
theorem art_repeat_0fbd0813c68f : RepeatDefect [(1, 3), (3, 9)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/affaires-etrangeres-commerce-exterieur-cooperati/1996/1996015082#art:1~2: second text (+ 26 more, 2 read
--   wrongly)
theorem art_repeat_e38a46867675 : RepeatDefect [(1, 1), (1, 5)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- arrete/affaires-etrangeres-commerce-exterieur-cooperati/2002/2002015058#art:3~2: amending text (+ 1 more, 1 read
--   wrongly)
theorem art_repeat_2f75e0a4b08e : RepeatDefect [(1, 3), (3, 27)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/affaires-etrangeres-commerce-exterieur-cooperati/2004/2004015020#art:2~2: amending text (+ 7 more)
theorem art_repeat_c2a9853cc593 : RepeatDefect [(1, 2), (2, 3), (3, 4)]
    [(1, 2), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/affaires-sociales-sante-publique-environnement/1997/1997022462#art:2~2: second text (+ 7 more)
theorem art_repeat_d31d153c6479 : RepeatDefect [(1, 2), (2, 9)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/affaires-sociales-sante-publique-environnement/1997/1997022790#art:4~2: amending text (+ 6 more, 1 read
--   wrongly)
theorem art_repeat_d2b248451a34 : RepeatDefect [(1, 4), (4, 7)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/affaires-sociales-sante-publique-environnement/1999/1999022215#art:3~2: amending text (+ 3 more)
theorem art_repeat_76198bbe0bb3 : RepeatDefect [(1, 3), (3, 11)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/affaires-sociales-sante-publique-environnement/2000/2000022207#art:5~2: amending text (+ 7 more)
theorem art_repeat_b76a6d5a83f5 : RepeatDefect [(1, 5), (5, 6)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/affaires-sociales-sante-publique-environnement/2000/2000022255#art:6~2: amending text
theorem art_repeat_e0edad9963c9 : RepeatDefect [(1, 6), (6, 6), (8, 9)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/affaires-sociales-sante-publique-environnement/2000/2000022615#art:2~2: second text (+ 2 more)
theorem art_repeat_1d8e65f4b0e5 : RepeatDefect [(1, 2), (2, 2), (4, 4)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/affaires-sociales-sante-publique-environnement/2001/2001022599#art:3~2: amending text (+ 3 more)
theorem art_repeat_2dd0d4d85b1c : RepeatDefect [(1, 3), (3, 4), (4, 5)]
    [(2, 3), (4, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/affaires-sociales-sante-publique-environnement/2001/2001022871#art:1~2: second text, amending text (+ 3
--   more)
theorem art_repeat_a87d25b983b8 : RepeatDefect [(1, 1), (1, 2), (2, 5)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/affaires-sociales-sante-publique-environnement/2002/2002022436#art:1~2: second text, amending text
theorem art_repeat_d213a313cb4b : RepeatDefect [(1, 1), (1, 3), (3, 4), (4, 10)]
    [(0, 1), (3, 3), (5, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/affaires-sociales-sante-publique-environnement/2002/2002022603#art:1~2: second text (+ 1 more, 1 read
--   wrongly)
theorem art_repeat_2cc4c0952001 : RepeatDefect [(1, 1), (1, 23)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- arrete/affaires-sociales-sante-publique-environnement/2002/2002023053#art:2~2: amending text (+ 41 more)
theorem art_repeat_3973c888665a : RepeatDefect [(1, 2), (2, 5)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/agence-federale-controle-nucleaire/2020/2020200179#art:16~2: versions
theorem art_repeat_a2b5133f9d8c : RepeatDefect [(1, 16), (16, 35), (35, 65), (65, 66), (66, 67), (67, 71), (71, 80), (80, 85), (85, 86), (86, 96), (96, 131)]
    [(15, 16), (35, 35), (66, 65), (68, 66), (70, 67), (75, 71), (85, 80), (91, 85), (93, 86), (104, 96)] := repeatDefect _ _ (by decide +kernel)
-- arrete/agence-federale-controle-nucleaire/2023/2024000006#art:21~2: suffix or variant
theorem art_repeat_9fe3368640f6 : RepeatDefect [(21, 21), (21, 21), (21, 21), (21, 21), (21, 21), (21, 21), (21, 21), (21, 21)]
    [(0, 21), (1, 21), (2, 21), (3, 21), (4, 21), (5, 21), (6, 21)] := repeatDefect _ _ (by decide +kernel)
-- arrete/agence-federale-medicaments-produits-sante/2009/2009018036#art:22~2: amending text
theorem art_repeat_41ef8d321c79 : RepeatDefect [(1, 22), (22, 25)]
    [(21, 22)] := repeatDefect _ _ (by decide +kernel)
-- arrete/agence-federale-medicaments-produits-sante/2020/2020031582#art:21~2: versions
theorem art_repeat_410c45842d2f : RepeatDefect [(1, 21), (21, 23), (23, 28), (28, 30), (30, 44)]
    [(20, 21), (23, 23), (29, 28), (32, 30)] := repeatDefect _ _ (by decide +kernel)
-- arrete/agence-federale-pour-securite-chaine-alimentaire/2003/2003022830#art:2~2: amending text (+ 29 more)
theorem art_repeat_54e6c7d8b92c : RepeatDefect [(1, 2), (2, 7)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/agence-federale-pour-securite-chaine-alimentaire/2008/2008018408#art:1~2: second text, amending text
theorem art_repeat_2907eb880028 : RepeatDefect [(1, 1), (1, 2), (2, 4), (4, 10)]
    [(0, 1), (2, 2), (5, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/agence-federale-pour-securite-chaine-alimentaire/2009/2009018295#art:6~2: amending text (+ 4 more)
theorem art_repeat_4cc4b131cffd : RepeatDefect [(1, 6), (6, 9)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/agence-federale-pour-securite-chaine-alimentaire/2016/2016024050#art:3~2: amending text (+ 8 more)
theorem art_repeat_68d695a62ea8 : RepeatDefect [(1, 3), (3, 4), (4, 6)]
    [(2, 3), (4, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/agence-federale-pour-securite-chaine-alimentaire/2023/2023045489#art:2~2: amending text
theorem art_repeat_08d63acb44b4 : RepeatDefect [(1, 2), (2, 2), (2, 3)]
    [(1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/agriculture/1986/1986016063#art:2~2: versions
theorem art_repeat_bb50e056c55e : RepeatDefect [(1, 2), (2, 3), (3, 5), (5, 6), (6, 17)]
    [(1, 2), (3, 3), (6, 5), (8, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/agriculture/1989/1989016132#art:3~2: versions (+ 3 more, 1 read wrongly)
theorem art_repeat_e85a5a4331dd : RepeatDefect [(1, 3), (3, 10)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/agriculture/1991/1991016188#art:2~2: versions
theorem art_repeat_fd2ee5d8af9c : RepeatDefect [(1, 2), (2, 3), (3, 5), (5, 8)]
    [(1, 2), (3, 3), (6, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/agriculture/1992/1992016059#art:1~2: versions
theorem art_repeat_ca532dc261ef : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 7), (7, 9), (9, 11)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (10, 7), (13, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/agriculture/1992/1992016132#art:7~2: suffix or variant
theorem art_repeat_5bbefada9d80 : RepeatDefect [(1, 7), (7, 7), (7, 15)]
    [(6, 7), (7, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/agriculture/1992/1992016135#art:1~2: versions
theorem art_repeat_0821c99eda99 : RepeatDefect [(1, 1), (1, 2), (2, 27)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/agriculture/1992/1992016177#art:3~2: versions
theorem art_repeat_26acf74d0e6b : RepeatDefect [(1, 3), (3, 15), (15, 16), (16, 18)]
    [(2, 3), (15, 15), (17, 16)] := repeatDefect _ _ (by decide +kernel)
-- arrete/agriculture/1992/1992016204#art:8~2: versions
theorem art_repeat_98beaa1d4937 : RepeatDefect [(1, 8), (8, 9), (9, 13)]
    [(7, 8), (9, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/agriculture/1992/1993016211#art:4~2: suffix or variant
theorem art_repeat_694998f145f6 : RepeatDefect [(1, 4), (4, 4), (4, 41)]
    [(3, 4), (4, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/agriculture/1993/1993016098#art:1~2: versions (+ 4 more)
theorem art_repeat_05431fc3ef58 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 5)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/agriculture/1993/1993016148#art:2~2: versions
theorem art_repeat_4d64bbab1931 : RepeatDefect [(1, 2), (2, 7), (7, 9)]
    [(1, 2), (7, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/agriculture/1994/1994016039#art:3~2: versions (+ 12 more, 1 read wrongly)
theorem art_repeat_2a5b9282afbd : RepeatDefect [(1, 3), (3, 6)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/agriculture/1994/1994016040#art:4~2: versions
theorem art_repeat_2d4eeb275f9d : RepeatDefect [(1, 4), (4, 18)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/agriculture/1994/1994016060#art:5~2: versions
theorem art_repeat_d43b0cba04df : RepeatDefect [(1, 5), (5, 7), (7, 12)]
    [(4, 5), (7, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/agriculture/1994/1994016094#art:1~2: versions
theorem art_repeat_8b6f33edcf33 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 6), (6, 7), (7, 7), (7, 9)]
    [(0, 1), (2, 2), (4, 3), (8, 6), (10, 7), (11, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/1985/1985024448#art:1~2: suffix or variant (+ 4 more, 1 read wrongly)
theorem art_repeat_68b2053ec006 : RepeatDefect [(1, 1), (1, 13)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/1990/1990029728#art:4~2: suffix or variant
theorem art_repeat_cf8df71d7c63 : RepeatDefect [(1, 4), (4, 6), (6, 14), (14, 21)]
    [(3, 4), (6, 6), (15, 14)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/1991/1991035654#art:1~2: suffix or variant (+ 6 more, 1 read wrongly)
theorem art_repeat_1f4368aebe9a : RepeatDefect [(1, 1), (1, 8)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/1991/1991036305#art:10~2: suffix or variant (+ 3 more)
theorem art_repeat_cc10bc86021e : RepeatDefect [(1, 10), (10, 12)]
    [(9, 10)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/1991/1991036327#art:36~2: suffix or variant
theorem art_repeat_a1665e626d03 : RepeatDefect [(1, 36), (36, 59)]
    [(35, 36)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/1992/1992035686#art:52~2: suffix or variant
theorem art_repeat_4020da88ec0f : RepeatDefect [(1, 52), (52, 52), (52, 54)]
    [(51, 52), (52, 52)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/1992/1992035719#art:12~2: suffix or variant
theorem art_repeat_eb724b440daf : RepeatDefect [(1, 12), (12, 25)]
    [(11, 12)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/1992/1992035938#art:4~2: suffix or variant
theorem art_repeat_0170a9a53272 : RepeatDefect [(1, 4), (4, 45)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/1993/1993035910#art:5~2: suffix or variant (+ 4 more)
theorem art_repeat_4a91d1a834dd : RepeatDefect [(1, 5), (5, 9)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/1993/1993120800#art:20~2: suffix or variant
theorem art_repeat_cc23674323d0 : RepeatDefect [(1, 20), (20, 20), (20, 20), (20, 20), (20, 20), (20, 20), (20, 20), (20, 30)]
    [(19, 20), (20, 20), (21, 20), (22, 20), (23, 20), (24, 20), (25, 20)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/1994/1995036566#art:6~2: suffix or variant
theorem art_repeat_ff15e403004f : RepeatDefect [(1, 6), (6, 7), (7, 7), (7, 7), (7, 9)]
    [(5, 6), (7, 7), (8, 7), (9, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/1995/1995036058#art:7~2: suffix or variant (+ 1 more)
theorem art_repeat_0fa9f14d80f1 : RepeatDefect [(1, 7), (7, 9)]
    [(6, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/1995/1995036231#art:1~2: suffix or variant
theorem art_repeat_95bec03779e9 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 13)]
    [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/1996/1996036095#art:1~2: suffix or variant
theorem art_repeat_6753860ca259 : RepeatDefect [(1, 1), (1, 1), (1, 18)]
    [(0, 1), (1, 1)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/1997/1997035420#art:24~2: suffix or variant
theorem art_repeat_3fb6ce00f8fa : RepeatDefect [(1, 24), (24, 24), (24, 26)]
    [(23, 24), (24, 24)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/1997/1997035953#art:28~2: suffix or variant
theorem art_repeat_761739193b65 : RepeatDefect [(1, 28), (28, 31)]
    [(27, 28)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/1997/1997036164#art:7~2: suffix or variant
theorem art_repeat_33bc2b41f4cb : RepeatDefect [(1, 7), (7, 10), (10, 34), (34, 36)]
    [(6, 7), (10, 10), (35, 34)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/1998/1999035081#art:12~2: suffix or variant (+ 1 more)
theorem art_repeat_993c6f554c37 : RepeatDefect [(1, 12), (12, 16)]
    [(11, 12)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/1998/1999035099#art:9~2: suffix or variant (+ 2 more)
theorem art_repeat_179c623f2204 : RepeatDefect [(1, 9), (9, 12)]
    [(8, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/1998/1999035191#art:14~2: suffix or variant
theorem art_repeat_a618b6d41711 : RepeatDefect [(1, 14), (14, 14), (14, 15), (15, 18)]
    [(13, 14), (14, 14), (16, 15)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2000/2000035335#art:2~2: suffix or variant (+ 6 more)
theorem art_repeat_649d12b41b0a : RepeatDefect [(1, 2), (2, 10)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2000/2000035338#art:6~2: suffix or variant (+ 2 more)
theorem art_repeat_0c73e90eaf54 : RepeatDefect [(1, 6), (6, 13)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2000/2000035477#art:1~2: suffix or variant (+ 1 more)
theorem art_repeat_91b06675def6 : RepeatDefect [(1, 1), (1, 3), (3, 6)]
    [(0, 1), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2000/2000035506#art:6~2: suffix or variant (+ 1 more)
theorem art_repeat_38a4958d55e9 : RepeatDefect [(1, 6), (6, 14)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2000/2001035050#art:11~2: suffix or variant
theorem art_repeat_e4e79b3a0a06 : RepeatDefect [(1, 11), (11, 13), (13, 13), (13, 26)]
    [(10, 11), (13, 13), (14, 13)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2000/2001035223#art:3~2: suffix or variant (+ 1 more)
theorem art_repeat_ee2f77537115 : RepeatDefect [(1, 3), (3, 14)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2000/2001035453#art:12~2: suffix or variant
theorem art_repeat_a06e98c478b5 : RepeatDefect [(1, 12), (12, 14), (14, 20)]
    [(11, 12), (14, 14)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2001/2001035281#art:16~2: suffix or variant
theorem art_repeat_7054f3b7c860 : RepeatDefect [(1, 16), (16, 16), (16, 16), (16, 16), (16, 22)]
    [(15, 16), (16, 16), (17, 16), (18, 16)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2001/2001035974#art:8~2: suffix or variant
theorem art_repeat_7b43c06331f3 : RepeatDefect [(1, 8), (8, 26)]
    [(7, 8)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2001/2001036464#art:15~2: suffix or variant
theorem art_repeat_d6551ae2a9f9 : RepeatDefect [(1, 15), (15, 21)]
    [(14, 15)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2001/2001036476#art:2~2: suffix or variant (+ 21 more)
theorem art_repeat_ad7156d2a840 : RepeatDefect [(1, 2), (2, 6)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2001/2001036510#art:9~2: suffix or variant
theorem art_repeat_b75362e029bc : RepeatDefect [(1, 9), (9, 9), (9, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 33), (33, 35)]
    [(8, 9), (9, 9), (15, 14), (16, 14), (17, 14), (18, 14), (19, 14), (20, 14), (21, 14), (22, 14), (42, 33)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2001/2002035034#art:14~2: suffix or variant
theorem art_repeat_1a48ca4564b8 : RepeatDefect [(1, 14), (14, 14), (14, 15), (15, 15), (15, 15), (15, 15), (15, 18)]
    [(13, 14), (14, 14), (16, 15), (17, 15), (18, 15), (19, 15)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2002/2002035726#art:7~2: suffix or variant
theorem art_repeat_91311cfe805d : RepeatDefect [(1, 7), (7, 32), (32, 35)]
    [(6, 7), (32, 32)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2002/2002035925#art:26~2: suffix or variant
theorem art_repeat_cf43b418a016 : RepeatDefect [(1, 26), (26, 29)]
    [(25, 26)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2002/2002035989#art:5~2: suffix or variant
theorem art_repeat_547efeaacdaa : RepeatDefect [(1, 5), (5, 9), (9, 11)]
    [(4, 5), (9, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2002/2002036097#art:2~2: suffix or variant
theorem art_repeat_168d9d765bf4 : RepeatDefect [(1, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 45)]
    [(1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2002/2002036108#art:5~2: suffix or variant
theorem art_repeat_0538d7f92ff4 : RepeatDefect [(1, 5), (5, 7), (7, 8), (8, 14), (14, 28)]
    [(4, 5), (7, 7), (9, 8), (16, 14)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2002/2002036130#art:1~2: suffix or variant
theorem art_repeat_10ec453a4a94 : RepeatDefect [(1, 1), (1, 13), (13, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 16), (16, 16), (16, 16), (16, 23)]
    [(0, 1), (13, 13), (15, 14), (16, 14), (17, 14), (18, 14), (19, 14), (22, 16), (23, 16), (24, 16)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2002/2002036142#art:9~2: suffix or variant
theorem art_repeat_e6cc5945b6a2 : RepeatDefect [(1, 9), (9, 14)]
    [(8, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2002/2002036460#art:32~2: suffix or variant
theorem art_repeat_6ce70f301216 : RepeatDefect [(1, 32), (32, 35), (35, 35), (35, 35), (35, 35), (35, 36), (36, 83)]
    [(31, 32), (35, 35), (36, 35), (37, 35), (38, 35), (40, 36)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2002/2003035094#art:3~2: suffix or variant
theorem art_repeat_1aae35304874 : RepeatDefect [(1, 3), (3, 14), (14, 22)]
    [(2, 3), (14, 14)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2002/2003035122#art:13~2: suffix or variant
theorem art_repeat_8247f6cf4727 : RepeatDefect [(1, 13), (13, 13), (13, 28)]
    [(12, 13), (13, 13)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2003/2003035363#art:6~2: suffix or variant
theorem art_repeat_91bcc5e6d98f : RepeatDefect [(1, 6), (6, 16)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2003/2003035385#art:1~2: suffix or variant
theorem art_repeat_16d4da458e44 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 4), (4, 5), (5, 5), (5, 9)]
    [(0, 1), (1, 1), (2, 1), (6, 4), (8, 5), (9, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2003/2003035746#art:1~2: suffix or variant
theorem art_repeat_95738a2e9e19 : RepeatDefect [(1, 1), (1, 6), (6, 10)]
    [(0, 1), (6, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2003/2003036177#art:2~2: suffix or variant
theorem art_repeat_65b3d7f75399 : RepeatDefect [(1, 2), (2, 29)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2003/2004035031#art:13~2: suffix or variant
theorem art_repeat_3356d3ca05bb : RepeatDefect [(1, 13), (13, 15)]
    [(12, 13)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2003/2004035147#art:42~2: suffix or variant
theorem art_repeat_7f35e2bfb6fe : RepeatDefect [(1, 42), (42, 42), (42, 48), (48, 48), (48, 55), (55, 55), (55, 55), (55, 55), (55, 55), (55, 59)]
    [(41, 42), (42, 42), (49, 48), (50, 48), (58, 55), (59, 55), (60, 55), (61, 55), (62, 55)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2003/2004035215#art:11~2: suffix or variant
theorem art_repeat_55caf3e48ce9 : RepeatDefect [(1, 11), (11, 11), (11, 12)]
    [(10, 11), (11, 11)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2003/2004035327#art:1~2: suffix or variant
theorem art_repeat_b8fbef249f8c : RepeatDefect [(1, 1), (1, 5), (5, 31)]
    [(0, 1), (5, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2004/2004035207#art:4~2: suffix or variant
theorem art_repeat_7ab363c1b00d : RepeatDefect [(1, 4), (4, 24)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2004/2004035269#art:18~2: suffix or variant
theorem art_repeat_b3e1f2e45df2 : RepeatDefect [(1, 18), (18, 24), (24, 24), (24, 24), (24, 24), (24, 24), (24, 24), (24, 24), (24, 24), (24, 24), (24, 24), (24, 24), (24, 24), (24, 33)]
    [(17, 18), (24, 24), (25, 24), (26, 24), (27, 24), (28, 24), (29, 24), (30, 24), (31, 24), (32, 24), (33, 24), (34, 24), (35, 24)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2004/2004035465#art:48~2: suffix or variant
theorem art_repeat_35c1cd6dc023 : RepeatDefect [(1, 48), (48, 58), (58, 60), (60, 60), (60, 60), (60, 81), (81, 81), (81, 81), (81, 81), (81, 81), (81, 81), (81, 81), (81, 81), (81, 81), (81, 84), (84, 94), (94, 94), (94, 117), (117, 117), (117, 117), (117, 117), (117, 117), (117, 117), (117, 120)]
    [(47, 48), (58, 58), (61, 60), (62, 60), (63, 60), (85, 81), (86, 81), (87, 81), (88, 81), (89, 81), (90, 81), (91, 81), (92, 81), (93, 81), (97, 84), (108, 94), (109, 94), (133, 117), (134, 117), (135, 117), (136, 117), (137, 117), (138, 117)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2004/2004035477#art:8~2: suffix or variant
theorem art_repeat_005a1df5ee66 : RepeatDefect [(1, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 13), (13, 24), (24, 37), (37, 38), (38, 41), (41, 61), (61, 61), (61, 61), (61, 66)]
    [(7, 8), (8, 8), (9, 8), (10, 8), (11, 8), (17, 13), (29, 24), (43, 37), (45, 38), (49, 41), (70, 61), (71, 61), (72, 61)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2004/2004035599#art:1~2: suffix or variant (+ 4 more)
theorem art_repeat_873b5a2df1fc : RepeatDefect [(1, 1), (1, 11)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2004/2004035933#art:9~2: suffix or variant
theorem art_repeat_0dc8bff521e4 : RepeatDefect [(1, 9), (9, 9), (9, 14)]
    [(8, 9), (9, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2004/2004036071#art:15~2: suffix or variant (+ 1 more)
theorem art_repeat_765074a5e14b : RepeatDefect [(1, 15), (15, 16)]
    [(14, 15)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2004/2004036101#art:4~2: suffix or variant (+ 1 more)
theorem art_repeat_940b558360e7 : RepeatDefect [(1, 4), (4, 19)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2004/2004036217#art:83~2: suffix or variant
theorem art_repeat_6171b2ff1119 : RepeatDefect [(1, 83), (83, 83), (83, 93)]
    [(82, 83), (83, 83)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2004/2004036242#art:2~2: suffix or variant (+ 4 more)
theorem art_repeat_d7fb076ec425 : RepeatDefect [(1, 2), (2, 15)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2004/2004036464#art:1~2: suffix or variant (+ 4 more)
theorem art_repeat_2823e0e7a78d : RepeatDefect [(1, 1), (1, 19)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2004/2004036504#art:1~2: suffix or variant
theorem art_repeat_f8227b83a978 : RepeatDefect [(1, 1), (1, 46), (46, 51)]
    [(0, 1), (46, 46)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2004/2004036549#art:6~2: suffix or variant
theorem art_repeat_e1fb3753b48c : RepeatDefect [(1, 6), (6, 7), (7, 19), (19, 19), (19, 19), (19, 19), (19, 19), (19, 19), (19, 19), (19, 19), (19, 19), (19, 19), (19, 19), (19, 19), (19, 19), (19, 19), (19, 19), (19, 19), (19, 19), (19, 19), (19, 24)]
    [(5, 6), (7, 7), (20, 19), (21, 19), (22, 19), (23, 19), (24, 19), (25, 19), (26, 19), (27, 19), (28, 19), (29, 19), (30, 19), (31, 19), (32, 19), (33, 19), (34, 19), (35, 19), (36, 19), (37, 19)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2004/2004036584#art:3~2: suffix or variant
theorem art_repeat_05358af5b8a9 : RepeatDefect [(1, 3), (3, 12)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2004/2004036597#art:5~2: suffix or variant (+ 1 more)
theorem art_repeat_25823a48a6c4 : RepeatDefect [(1, 5), (5, 29)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2004/2004036878#art:12~2: suffix or variant (+ 1 more)
theorem art_repeat_f8b182fb3311 : RepeatDefect [(1, 12), (12, 12), (12, 17)]
    [(11, 12), (12, 12)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2004/2005035356#art:8~2: suffix or variant (+ 2 more)
theorem art_repeat_d6e2d190f33f : RepeatDefect [(1, 8), (8, 12)]
    [(7, 8)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2005/2005035248#art:7~2: suffix or variant
theorem art_repeat_cd9a9a0b6672 : RepeatDefect [(1, 7), (7, 43)]
    [(6, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2005/2005035495#art:1~2: suffix or variant
theorem art_repeat_edba03b1e5e9 : RepeatDefect [(1, 1), (1, 3), (3, 30)]
    [(0, 1), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2005/2005035613#art:1~2: suffix or variant
theorem art_repeat_d6a376b89ae7 : RepeatDefect [(1, 1), (1, 1), (1, 36)]
    [(0, 1), (1, 1)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2005/2005036144#art:13~2: suffix or variant
theorem art_repeat_dbe1093208d2 : RepeatDefect [(1, 13), (13, 29), (29, 41)]
    [(12, 13), (29, 29)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2005/2005036382#art:7~2: suffix or variant
theorem art_repeat_4d963667877c : RepeatDefect [(1, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 9)]
    [(6, 7), (7, 7), (8, 7), (9, 7), (10, 7), (11, 7), (12, 7), (13, 7), (14, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2005/2005036383#art:12~2: suffix or variant
theorem art_repeat_16621e51f576 : RepeatDefect [(1, 12), (12, 12), (12, 12), (12, 16)]
    [(11, 12), (12, 12), (13, 12)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2005/2005036459#art:14~2: suffix or variant
theorem art_repeat_2585665f5303 : RepeatDefect [(1, 14), (14, 14), (14, 23), (23, 25)]
    [(13, 14), (14, 14), (24, 23)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2005/2005036498#art:16~2: suffix or variant
theorem art_repeat_4471940c7ffb : RepeatDefect [(1, 16), (16, 16), (16, 16), (16, 19)]
    [(15, 16), (16, 16), (17, 16)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2005/2006035027#art:1~2: suffix or variant
theorem art_repeat_50ace330100b : RepeatDefect [(1, 1), (1, 8), (8, 8), (8, 8), (8, 8), (8, 18), (18, 23)]
    [(0, 1), (8, 8), (9, 8), (10, 8), (11, 8), (22, 18)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2005/2006035044#art:1~2: suffix or variant
theorem art_repeat_6ae1498c8281 : RepeatDefect [(1, 1), (1, 36)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2005/2006035060#art:1~2: suffix or variant
theorem art_repeat_cf4a4c6a6edd : RepeatDefect [(1, 1), (1, 35)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2005/2006035066#art:1~2: suffix or variant
theorem art_repeat_f8af110ec632 : RepeatDefect [(1, 1), (1, 1), (1, 37)]
    [(0, 1), (1, 1)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2006/2006035582#art:7~2: suffix or variant
theorem art_repeat_c672b5f4a725 : RepeatDefect [(1, 7), (7, 7), (7, 7), (7, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 14), (14, 14), (14, 14), (14, 18), (18, 18), (18, 18), (18, 18), (18, 18), (18, 18), (18, 18), (18, 18), (18, 20), (20, 20), (20, 20), (20, 25)]
    [(6, 7), (7, 7), (8, 7), (10, 8), (11, 8), (12, 8), (13, 8), (14, 8), (15, 8), (16, 8), (17, 8), (18, 8), (25, 14), (26, 14), (27, 14), (32, 18), (33, 18), (34, 18), (35, 18), (36, 18), (37, 18), (38, 18), (39, 18), (42, 20), (43, 20), (44, 20)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2006/2006035659#art:12~2: suffix or variant (+ 1 more)
theorem art_repeat_7a8452872ca7 : RepeatDefect [(1, 12), (12, 28)]
    [(11, 12)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2006/2006035728#art:12~2: suffix or variant
theorem art_repeat_2890f7535280 : RepeatDefect [(1, 12), (12, 21)]
    [(11, 12)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2006/2006035781#art:6~2: suffix or variant
theorem art_repeat_75665d8321e4 : RepeatDefect [(1, 6), (6, 81)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2006/2006035824#art:4~2: suffix or variant (+ 2 more)
theorem art_repeat_2f1931f69906 : RepeatDefect [(1, 4), (4, 13)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2006/2006035845#art:2~2: suffix or variant (+ 5 more)
theorem art_repeat_acaa9e0353b2 : RepeatDefect [(1, 2), (2, 14)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2006/2006035891#art:8~2: suffix or variant
theorem art_repeat_050158cd2c78 : RepeatDefect [(1, 8), (8, 8), (8, 8), (8, 18), (18, 18), (18, 20), (20, 20), (20, 20), (20, 22), (22, 24), (24, 47), (47, 47), (47, 47), (47, 47), (47, 47), (47, 47), (47, 61)]
    [(7, 8), (8, 8), (9, 8), (20, 18), (21, 18), (24, 20), (25, 20), (26, 20), (29, 22), (32, 24), (56, 47), (57, 47), (58, 47), (59, 47), (60, 47), (61, 47)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2006/2006036127#art:8~2: suffix or variant
theorem art_repeat_f17173e87878 : RepeatDefect [(1, 8), (8, 14)]
    [(7, 8)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2006/2006036217#art:10~2: suffix or variant
theorem art_repeat_3baec05e88c4 : RepeatDefect [(1, 10), (10, 10), (10, 10), (10, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 18)]
    [(9, 10), (10, 10), (11, 10), (16, 14), (17, 14), (18, 14), (19, 14), (20, 14), (21, 14), (22, 14), (23, 14), (24, 14), (25, 14)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2006/2006036477#art:54~2: suffix or variant
theorem art_repeat_a6cfd1bf6357 : RepeatDefect [(1, 54), (54, 55)]
    [(53, 54)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2006/2006036678#art:5~2: suffix or variant (+ 4 more)
theorem art_repeat_d95caabecb3d : RepeatDefect [(1, 5), (5, 12)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2006/2006036737#art:2~2: suffix or variant
theorem art_repeat_0452bcd47f49 : RepeatDefect [(1, 2), (2, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 10)]
    [(1, 2), (8, 8), (9, 8), (10, 8), (11, 8), (12, 8), (13, 8)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2006/2006036804#art:21~2: suffix or variant
theorem art_repeat_8e11a01dd4a6 : RepeatDefect [(1, 21), (21, 59)]
    [(20, 21)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2006/2006036840#art:9~2: suffix or variant (+ 2 more)
theorem art_repeat_bb806a6533de : RepeatDefect [(1, 9), (9, 17)]
    [(8, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2006/2006036842#art:2~2: suffix or variant
theorem art_repeat_d1992f35dd53 : RepeatDefect [(1, 2), (2, 2), (2, 3), (3, 7), (7, 7), (7, 10), (10, 16)]
    [(1, 2), (2, 2), (4, 3), (9, 7), (10, 7), (14, 10)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2006/2006036873#art:1~2: suffix or variant
theorem art_repeat_ee738c4f92df : RepeatDefect [(1, 1), (1, 30)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2006/2006036944#art:9~2: suffix or variant
theorem art_repeat_adf1bee4c13c : RepeatDefect [(1, 9), (9, 9), (9, 12)]
    [(8, 9), (9, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2006/2006037015#art:12~2: suffix or variant
theorem art_repeat_63f62f8ba505 : RepeatDefect [(1, 12), (12, 12), (12, 14), (14, 17)]
    [(11, 12), (12, 12), (15, 14)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2006/2007035013#art:15~2: suffix or variant
theorem art_repeat_0ea89c0d95f2 : RepeatDefect [(1, 15), (15, 19)]
    [(14, 15)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2006/2007035192#art:7~2: suffix or variant
theorem art_repeat_271ce75040d0 : RepeatDefect [(1, 7), (7, 21), (21, 21), (21, 24)]
    [(6, 7), (21, 21), (22, 21)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2006/2007035844#art:1~2: suffix or variant (+ 4 more)
theorem art_repeat_b48edfecbaee : RepeatDefect [(1, 1), (1, 9)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2006/2008202481#art:4~2: suffix or variant
theorem art_repeat_cf26493cf07a : RepeatDefect [(1, 4), (4, 8), (8, 10)]
    [(3, 4), (8, 8)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2007/2007035248#art:1~2: suffix or variant
theorem art_repeat_8ffbb0bc1ad8 : RepeatDefect [(1, 1), (1, 8), (8, 8), (8, 8), (8, 19)]
    [(0, 1), (8, 8), (9, 8), (10, 8)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2007/2007035249#art:1~2: suffix or variant
theorem art_repeat_0f1fa577742f : RepeatDefect [(1, 1), (1, 1), (1, 19), (19, 33)]
    [(0, 1), (1, 1), (20, 19)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2007/2007035309#art:7~2: suffix or variant
theorem art_repeat_99475ddf75de : RepeatDefect [(1, 7), (7, 8), (8, 20)]
    [(6, 7), (8, 8)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2007/2007035526#art:8~2: suffix or variant
theorem art_repeat_94826058954e : RepeatDefect [(1, 8), (8, 8), (8, 10), (10, 26)]
    [(7, 8), (8, 8), (11, 10)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2007/2007035563#art:10~2: suffix or variant (+ 2 more)
theorem art_repeat_6ec5ba1fe722 : RepeatDefect [(1, 10), (10, 19)]
    [(9, 10)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2007/2007035582#art:16~2: suffix or variant (+ 2 more)
theorem art_repeat_65d34672db7f : RepeatDefect [(1, 16), (16, 18)]
    [(15, 16)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2007/2007035742#art:11~2: suffix or variant (+ 4 more)
theorem art_repeat_d8cbf5a662ce : RepeatDefect [(1, 11), (11, 13)]
    [(10, 11)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2007/2007035840#art:2~2: suffix or variant
theorem art_repeat_150d937cfe1d : RepeatDefect [(1, 2), (2, 2), (2, 28), (28, 35)]
    [(1, 2), (2, 2), (29, 28)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2007/2007035918#art:3~2: suffix or variant
theorem art_repeat_5e82e4bea0e7 : RepeatDefect [(1, 3), (3, 3), (3, 3), (3, 4)]
    [(2, 3), (3, 3), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2007/2007036286#art:6~2: suffix or variant
theorem art_repeat_dcd9e03a20e6 : RepeatDefect [(1, 6), (6, 6), (6, 6), (6, 6), (6, 8)]
    [(5, 6), (6, 6), (7, 6), (8, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2007/2007036455#art:2~2: suffix or variant (+ 1 more)
theorem art_repeat_0a35bb87405b : RepeatDefect [(1, 2), (2, 2), (2, 5)]
    [(1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2007/2007036468#art:7~2: suffix or variant
theorem art_repeat_e428f072e01c : RepeatDefect [(1, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 18)]
    [(6, 7), (7, 7), (8, 7), (9, 7), (10, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2007/2007036481#art:3~2: suffix or variant
theorem art_repeat_d9e0361cc999 : RepeatDefect [(1, 3), (3, 3), (3, 3), (3, 5)]
    [(2, 3), (3, 3), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2007/2007036483#art:32~2: suffix or variant
theorem art_repeat_9eba642cef3a : RepeatDefect [(1, 32), (32, 33), (33, 37)]
    [(31, 32), (33, 33)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2007/2007036514#art:10~2: suffix or variant
theorem art_repeat_952d6c4f8067 : RepeatDefect [(1, 10), (10, 15)]
    [(9, 10)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2007/2007036620#art:1~2: suffix or variant
theorem art_repeat_938084002838 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 12)]
    [(0, 1), (1, 1), (2, 1), (10, 8), (11, 8), (12, 8), (13, 8), (14, 8)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2007/2007036654#art:4~2: suffix or variant
theorem art_repeat_6926f1b21e78 : RepeatDefect [(1, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 6)]
    [(3, 4), (4, 4), (5, 4), (6, 4), (7, 4), (8, 4), (9, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2007/2007036673#art:16~2: suffix or variant
theorem art_repeat_49e2cc6bef53 : RepeatDefect [(1, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 19)]
    [(15, 16), (16, 16), (17, 16), (18, 16), (19, 16), (20, 16), (21, 16), (22, 16), (23, 16)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2007/2007036740#art:2~2: suffix or variant
theorem art_repeat_691afab207d1 : RepeatDefect [(1, 2), (2, 2), (2, 2), (2, 2), (2, 19)]
    [(1, 2), (2, 2), (3, 2), (4, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2007/2007036752#art:3~2: suffix or variant
theorem art_repeat_b2a7ea0292e3 : RepeatDefect [(1, 3), (3, 4), (4, 6), (6, 6), (6, 6), (6, 6), (6, 7), (7, 7), (7, 7), (7, 7), (7, 15), (15, 25)]
    [(2, 3), (4, 4), (7, 6), (8, 6), (9, 6), (10, 6), (12, 7), (13, 7), (14, 7), (15, 7), (24, 15)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2007/2007036824#art:14~2: suffix or variant
theorem art_repeat_ced9b48e2342 : RepeatDefect [(1, 14), (14, 22), (22, 22), (22, 24)]
    [(13, 14), (22, 22), (23, 22)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2007/2007036909#art:1~2: suffix or variant
theorem art_repeat_04ea3992ad04 : RepeatDefect [(1, 1), (1, 3), (3, 10)]
    [(0, 1), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2007/2007036918#art:12~2: suffix or variant
theorem art_repeat_d3ae9dd5d90c : RepeatDefect [(1, 12), (12, 32)]
    [(11, 12)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2007/2007036934#art:10~2: suffix or variant (+ 4 more)
theorem art_repeat_5cc31ebc6f0d : RepeatDefect [(1, 10), (10, 14)]
    [(9, 10)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2007/2007036961#art:27~2: suffix or variant
theorem art_repeat_5c5b6c376604 : RepeatDefect [(1, 27), (27, 47)]
    [(26, 27)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2007/2007036962#art:8~2: suffix or variant
theorem art_repeat_181eca78e5fb : RepeatDefect [(1, 8), (8, 10), (10, 10), (10, 10), (10, 15), (15, 22)]
    [(7, 8), (10, 10), (11, 10), (12, 10), (18, 15)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2007/2007037135#art:4~2: suffix or variant (+ 1 read wrongly)
theorem art_repeat_f19c54156ac3 : RepeatDefect [(1, 4), (4, 9)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2007/2007037167#art:4~2: suffix or variant
theorem art_repeat_a5817c60a6ee : RepeatDefect [(1, 4), (4, 4), (4, 17), (17, 17), (17, 24)]
    [(3, 4), (4, 4), (18, 17), (19, 17)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2007/2007037220#art:183~2: suffix or variant
theorem art_repeat_cb4da067a680 : RepeatDefect [(1, 183), (183, 183), (183, 241)]
    [(182, 183), (183, 183)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2007/2007037301#art:7~2: suffix or variant
theorem art_repeat_1ae88e8d7280 : RepeatDefect [(1, 7), (7, 7), (7, 7), (7, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 31), (31, 31), (31, 32), (32, 32), (32, 32), (32, 35), (35, 54)]
    [(6, 7), (7, 7), (8, 7), (29, 27), (30, 27), (31, 27), (32, 27), (33, 27), (34, 27), (35, 27), (36, 27), (37, 27), (38, 27), (39, 27), (40, 27), (41, 27), (42, 27), (43, 27), (44, 27), (45, 27), (50, 31), (51, 31), (53, 32), (54, 32), (55, 32), (59, 35)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2007/2008035033#art:3~2: suffix or variant
theorem art_repeat_57f5149bcfda : RepeatDefect [(1, 3), (3, 7), (7, 8)]
    [(2, 3), (7, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2007/2008200841#art:1~2: suffix or variant
theorem art_repeat_49e51dbe48a7 : RepeatDefect [(1, 1), (1, 12), (12, 54), (54, 54), (54, 54), (54, 54), (54, 54), (54, 54), (54, 54), (54, 54), (54, 54), (54, 54), (54, 54), (54, 54), (54, 54), (54, 54), (54, 54), (54, 54), (54, 54), (54, 54), (54, 54), (54, 54), (54, 54), (54, 54), (54, 54), (54, 54), (54, 54), (54, 54), (54, 67), (67, 78), (78, 125), (125, 152), (152, 173), (173, 174), (174, 191), (191, 201), (201, 201), (201, 201), (201, 217), (217, 237)]
    [(0, 1), (12, 12), (55, 54), (56, 54), (57, 54), (58, 54), (59, 54), (60, 54), (61, 54), (62, 54), (63, 54), (64, 54), (65, 54), (66, 54), (67, 54), (68, 54), (69, 54), (70, 54), (71, 54), (72, 54), (73, 54), (74, 54), (75, 54), (76, 54), (77, 54), (78, 54), (79, 54), (80, 54), (94, 67), (106, 78), (154, 125), (182, 152), (204, 173), (206, 174), (224, 191), (235, 201), (236, 201), (237, 201), (254, 217)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2008/2008035627#art:11~2: suffix or variant
theorem art_repeat_f214443d31c2 : RepeatDefect [(1, 11), (11, 28)]
    [(10, 11)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2008/2008035641#art:61~2: suffix or variant
theorem art_repeat_5b51b1864909 : RepeatDefect [(1, 61), (61, 66)]
    [(60, 61)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2008/2008035975#art:33~2: suffix or variant
theorem art_repeat_5d0a9f7111e4 : RepeatDefect [(1, 33), (33, 33), (33, 57), (57, 71), (71, 96)]
    [(32, 33), (33, 33), (58, 57), (73, 71)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2008/2008036008#art:48~2: suffix or variant
theorem art_repeat_68e6770f15dd : RepeatDefect [(1, 48), (48, 50)]
    [(47, 48)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2008/2008036023#art:21~2: suffix or variant
theorem art_repeat_4e6efcbc2558 : RepeatDefect [(1, 21), (21, 23)]
    [(20, 21)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2008/2008036100#art:2~2: suffix or variant
theorem art_repeat_e36674379092 : RepeatDefect [(1, 2), (2, 2), (2, 2), (2, 2), (2, 4)]
    [(1, 2), (2, 2), (3, 2), (4, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2008/2008036104#art:5~2: suffix or variant (+ 6 more)
theorem art_repeat_12914c36deea : RepeatDefect [(1, 5), (5, 8)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2008/2008036199#art:8~2: suffix or variant
theorem art_repeat_2116637b2c2b : RepeatDefect [(1, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 27), (27, 30), (30, 67), (67, 67), (67, 67), (67, 69)]
    [(7, 8), (8, 8), (9, 8), (10, 8), (11, 8), (12, 8), (13, 8), (14, 8), (15, 8), (16, 8), (17, 8), (18, 8), (38, 27), (42, 30), (80, 67), (81, 67), (82, 67)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2008/2008036255#art:1~2: suffix or variant (+ 2 more)
theorem art_repeat_c76fc49bf340 : RepeatDefect [(1, 1), (1, 27)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2008/2008036281#art:2~2: suffix or variant
theorem art_repeat_a34ba4ae3238 : RepeatDefect [(1, 2), (2, 2), (2, 3), (3, 4), (4, 6)]
    [(1, 2), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2008/2008036282#art:22~2: suffix or variant
theorem art_repeat_c829c01389bb : RepeatDefect [(1, 22), (22, 44)]
    [(21, 22)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2008/2008036352#art:1~2: suffix or variant
theorem art_repeat_45ef65b437f1 : RepeatDefect [(1, 1), (1, 8), (8, 25), (25, 29)]
    [(0, 1), (8, 8), (26, 25)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2008/2008036408#art:5~2: suffix or variant
theorem art_repeat_be7c1eed7aa8 : RepeatDefect [(1, 5), (5, 13), (13, 14), (14, 15), (15, 22)]
    [(4, 5), (13, 13), (15, 14), (17, 15)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2008/2008200896#art:2~2: suffix or variant
theorem art_repeat_75c85eb024ef : RepeatDefect [(1, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 7), (7, 7), (7, 7), (7, 8), (8, 8), (8, 9)]
    [(1, 2), (2, 2), (4, 3), (5, 3), (6, 3), (7, 3), (8, 3), (9, 3), (10, 3), (11, 3), (12, 3), (17, 7), (18, 7), (19, 7), (21, 8), (22, 8)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2008/2008201042#art:12~2: suffix or variant
theorem art_repeat_78142631ff43 : RepeatDefect [(1, 12), (12, 12), (12, 25), (25, 27), (27, 28), (28, 28), (28, 28), (28, 28), (28, 28), (28, 28), (28, 28), (28, 28), (28, 28), (28, 28), (28, 28), (28, 28), (28, 28), (28, 28), (28, 45), (45, 45), (45, 45), (45, 47)]
    [(11, 12), (12, 12), (26, 25), (29, 27), (31, 28), (32, 28), (33, 28), (34, 28), (35, 28), (36, 28), (37, 28), (38, 28), (39, 28), (40, 28), (41, 28), (42, 28), (43, 28), (44, 28), (62, 45), (63, 45), (64, 45)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2008/2008202840#art:49~2: suffix or variant
theorem art_repeat_b68bd8a42e93 : RepeatDefect [(1, 49), (49, 58)]
    [(48, 49)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2008/2008203158#art:6~2: suffix or variant
theorem art_repeat_b869746bfaed : RepeatDefect [(1, 6), (6, 9), (9, 18)]
    [(5, 6), (9, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2008/2008203728#art:17~2: suffix or variant
theorem art_repeat_46cc2d5bbb4d : RepeatDefect [(1, 17), (17, 19)]
    [(16, 17)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2008/2008204204#art:17~2: suffix or variant
theorem art_repeat_42afcf8de94c : RepeatDefect [(1, 17), (17, 19), (19, 65)]
    [(16, 17), (19, 19)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2008/2009035077#art:11~2: suffix or variant
theorem art_repeat_0c2096718cf1 : RepeatDefect [(1, 11), (11, 11), (11, 11), (11, 11), (11, 11), (11, 11), (11, 20)]
    [(10, 11), (11, 11), (12, 11), (13, 11), (14, 11), (15, 11)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2008/2009035162#art:1~2: suffix or variant
theorem art_repeat_ffa9dc27ef45 : RepeatDefect [(1, 1), (1, 6), (6, 6), (6, 8), (8, 54)]
    [(0, 1), (6, 6), (7, 6), (10, 8)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2008/2009035199#art:1~2: suffix or variant
theorem art_repeat_b5a652e07dde : RepeatDefect [(1, 1), (1, 14), (14, 34), (34, 38)]
    [(0, 1), (14, 14), (35, 34)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2008/2009201391#art:32~2: suffix or variant
theorem art_repeat_8a64d38c1695 : RepeatDefect [(1, 32), (32, 34)]
    [(31, 32)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009035011#art:18~2: suffix or variant
theorem art_repeat_fc8088bacafd : RepeatDefect [(1, 18), (18, 23), (23, 25), (25, 25), (25, 28), (28, 37), (37, 37), (37, 37), (37, 43)]
    [(17, 18), (23, 23), (26, 25), (27, 25), (31, 28), (41, 37), (42, 37), (43, 37)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009035056#art:19~2: suffix or variant
theorem art_repeat_acae8c095e89 : RepeatDefect [(1, 19), (19, 19), (19, 19), (19, 19), (19, 24)]
    [(18, 19), (19, 19), (20, 19), (21, 19)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009035306#art:29~2: suffix or variant
theorem art_repeat_9ebb30595f3b : RepeatDefect [(1, 29), (29, 30), (30, 31), (31, 31), (31, 31), (31, 32), (32, 42), (42, 52)]
    [(28, 29), (30, 30), (32, 31), (33, 31), (34, 31), (36, 32), (47, 42)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009035353#art:3~2: suffix or variant
theorem art_repeat_bd430ca146ec : RepeatDefect [(1, 3), (3, 4), (4, 5), (5, 13)]
    [(2, 3), (4, 4), (6, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009035399#art:7~2: suffix or variant
theorem art_repeat_7308982b7992 : RepeatDefect [(1, 7), (7, 41)]
    [(6, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009035403#art:4~2: suffix or variant
theorem art_repeat_790be9e64b12 : RepeatDefect [(1, 4), (4, 6), (6, 13), (13, 13), (13, 21)]
    [(3, 4), (6, 6), (14, 13), (15, 13)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009035544#art:22~2: suffix or variant
theorem art_repeat_36f4e574f910 : RepeatDefect [(1, 22), (22, 22), (22, 22), (22, 24)]
    [(21, 22), (22, 22), (23, 22)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009035555#art:3~2: suffix or variant
theorem art_repeat_6a592316a152 : RepeatDefect [(1, 3), (3, 3), (3, 4), (4, 5), (5, 5), (5, 52)]
    [(2, 3), (3, 3), (5, 4), (7, 5), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009035683#art:8~2: suffix or variant
theorem art_repeat_42580886df7d : RepeatDefect [(1, 8), (8, 8), (8, 13), (13, 20), (20, 29)]
    [(7, 8), (8, 8), (14, 13), (22, 20)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009035717#art:2~2: amending text (+ 7 more)
theorem art_repeat_43c6b506a86e : RepeatDefect [(1, 2), (2, 11)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009035721#art:15~2: suffix or variant
theorem art_repeat_6c5c50353b4e : RepeatDefect [(1, 15), (15, 15), (15, 15), (15, 24), (24, 29)]
    [(14, 15), (15, 15), (16, 15), (26, 24)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009035724#art:31~2: suffix or variant
theorem art_repeat_a5c4bd0a1695 : RepeatDefect [(1, 31), (31, 31), (31, 31), (31, 31), (31, 31), (31, 31), (31, 31), (31, 31), (31, 31), (31, 31), (31, 31), (31, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 59)]
    [(30, 31), (31, 31), (32, 31), (33, 31), (34, 31), (35, 31), (36, 31), (37, 31), (38, 31), (39, 31), (40, 31), (50, 40), (51, 40), (52, 40), (53, 40), (54, 40), (55, 40), (56, 40), (57, 40), (58, 40)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009035737#art:29~2: suffix or variant
theorem art_repeat_af9077d121f1 : RepeatDefect [(1, 29), (29, 29), (29, 31), (31, 35), (35, 37), (37, 41)]
    [(28, 29), (29, 29), (32, 31), (37, 35), (40, 37)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009035776#art:9~2: suffix or variant
theorem art_repeat_58760919d28f : RepeatDefect [(1, 9), (9, 9), (9, 9), (9, 11)]
    [(8, 9), (9, 9), (10, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009035780#art:1~2: suffix or variant
theorem art_repeat_fae9a0642895 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 2), (2, 7)]
    [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (7, 1), (8, 1), (10, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009035784#art:1~2: suffix or variant (+ 3 more)
theorem art_repeat_dbd94ff2cbca : RepeatDefect [(1, 1), (1, 33)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009035824#art:3~2: suffix or variant
theorem art_repeat_c715c849905a : RepeatDefect [(1, 3), (3, 3), (3, 11)]
    [(2, 3), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009035886#art:5~2: suffix or variant
theorem art_repeat_abbe9668b332 : RepeatDefect [(1, 5), (5, 31), (31, 31), (31, 45), (45, 45), (45, 47), (47, 65), (65, 84), (84, 84), (84, 84), (84, 84), (84, 84), (84, 84), (84, 84), (84, 84), (84, 98), (98, 98), (98, 98), (98, 98), (98, 102), (102, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 114)]
    [(4, 5), (31, 31), (32, 31), (47, 45), (48, 45), (51, 47), (70, 65), (90, 84), (91, 84), (92, 84), (93, 84), (94, 84), (95, 84), (96, 84), (97, 84), (112, 98), (113, 98), (114, 98), (115, 98), (120, 102), (130, 111), (131, 111), (132, 111), (133, 111), (134, 111), (135, 111), (136, 111), (137, 111), (138, 111), (139, 111), (140, 111), (141, 111), (142, 111), (143, 111), (144, 111), (145, 111), (146, 111), (147, 111), (148, 111), (149, 111), (150, 111), (151, 111), (152, 111), (153, 111), (154, 111), (155, 111), (156, 111), (157, 111), (158, 111), (159, 111), (160, 111), (161, 111), (162, 111), (163, 111), (164, 111), (165, 111), (166, 111), (167, 111), (168, 111), (169, 111), (170, 111), (171, 111), (172, 111), (173, 111), (174, 111), (175, 111), (176, 111), (177, 111), (178, 111), (179, 111), (180, 111), (181, 111), (182, 111), (183, 111), (184, 111), (185, 111), (186, 111), (187, 111), (188, 111), (189, 111), (190, 111), (191, 111), (192, 111), (193, 111), (194, 111), (195, 111), (196, 111), (197, 111), (198, 111), (199, 111), (200, 111), (201, 111), (202, 111), (203, 111), (204, 111), (205, 111), (206, 111), (207, 111), (208, 111), (209, 111)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009035951#art:21~2: suffix or variant (+ 1 more)
theorem art_repeat_fb7ef9430576 : RepeatDefect [(1, 21), (21, 24)]
    [(20, 21)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009035955#art:1~2: suffix or variant
theorem art_repeat_3cabd456344f : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 20), (20, 20), (20, 20), (20, 33), (33, 34), (34, 44)]
    [(0, 1), (1, 1), (2, 1), (22, 20), (23, 20), (24, 20), (38, 33), (40, 34)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009035993#art:28~2: suffix or variant
theorem art_repeat_478763657ded : RepeatDefect [(1, 28), (28, 44)]
    [(27, 28)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009036100#art:7~2: suffix or variant
theorem art_repeat_4878fe71d22a : RepeatDefect [(1, 7), (7, 7), (7, 7), (7, 7), (7, 33)]
    [(6, 7), (7, 7), (8, 7), (9, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009036132#art:8~2: suffix or variant
theorem art_repeat_796e1a8dc4bb : RepeatDefect [(1, 8), (8, 11)]
    [(7, 8)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009036146#art:6~2: suffix or variant
theorem art_repeat_f1b00a018c6f : RepeatDefect [(1, 6), (6, 8), (8, 9)]
    [(5, 6), (8, 8)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009201520#art:7~2: suffix or variant
theorem art_repeat_9d6df04ea3df : RepeatDefect [(1, 7), (7, 30)]
    [(6, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009201720#art:9~2: suffix or variant
theorem art_repeat_4d4192493a2c : RepeatDefect [(1, 9), (9, 33)]
    [(8, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009202022#art:3~2: suffix or variant
theorem art_repeat_d3230552f1eb : RepeatDefect [(1, 3), (3, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 31), (31, 33)]
    [(2, 3), (27, 27), (28, 27), (29, 27), (30, 27), (31, 27), (32, 27), (33, 27), (34, 27), (35, 27), (36, 27), (37, 27), (38, 27), (39, 27), (40, 27), (45, 31)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009202279#art:4~2: suffix or variant
theorem art_repeat_977f9f5908f1 : RepeatDefect [(1, 4), (4, 32)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009202344#art:11~2: suffix or variant
theorem art_repeat_9c59ba991b85 : RepeatDefect [(1, 11), (11, 11), (11, 11), (11, 11), (11, 18), (18, 19), (19, 34)]
    [(10, 11), (11, 11), (12, 11), (13, 11), (21, 18), (23, 19)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009202912#art:1~2: suffix or variant
theorem art_repeat_47823b54a8f8 : RepeatDefect [(1, 1), (1, 63)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009203091#art:20~2: suffix or variant
theorem art_repeat_74768c17120d : RepeatDefect [(1, 20), (20, 20), (20, 28), (28, 31), (31, 34), (34, 35), (35, 48), (48, 57), (57, 57), (57, 57), (57, 57), (57, 57), (57, 57), (57, 57), (57, 57), (57, 57), (57, 57), (57, 57), (57, 57), (57, 57), (57, 57), (57, 57), (57, 57), (57, 57), (57, 57), (57, 57), (57, 57), (57, 57), (57, 57), (57, 61), (61, 61), (61, 61), (61, 61), (61, 64)]
    [(19, 20), (20, 20), (29, 28), (33, 31), (37, 34), (39, 35), (53, 48), (63, 57), (64, 57), (65, 57), (66, 57), (67, 57), (68, 57), (69, 57), (70, 57), (71, 57), (72, 57), (73, 57), (74, 57), (75, 57), (76, 57), (77, 57), (78, 57), (79, 57), (80, 57), (81, 57), (82, 57), (83, 57), (84, 57), (89, 61), (90, 61), (91, 61), (92, 61)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009203274#art:18~2: suffix or variant
theorem art_repeat_c10182d60ac6 : RepeatDefect [(1, 18), (18, 23), (23, 25), (25, 25), (25, 28), (28, 34), (34, 37), (37, 37), (37, 37), (37, 43)]
    [(17, 18), (23, 23), (26, 25), (27, 25), (31, 28), (38, 34), (42, 37), (43, 37), (44, 37)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009203639#art:3~2: suffix or variant
theorem art_repeat_4a6dcc875d87 : RepeatDefect [(1, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 4)]
    [(2, 3), (3, 3), (4, 3), (5, 3), (6, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009203683#art:17~2: suffix or variant
theorem art_repeat_d7e8589e595b : RepeatDefect [(1, 17), (17, 17), (17, 34), (34, 34), (34, 34), (34, 34), (34, 34), (34, 34), (34, 34), (34, 37), (37, 45), (45, 45), (45, 45), (45, 45), (45, 45), (45, 47)]
    [(16, 17), (17, 17), (35, 34), (36, 34), (37, 34), (38, 34), (39, 34), (40, 34), (41, 34), (45, 37), (54, 45), (55, 45), (56, 45), (57, 45), (58, 45)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009203684#art:30~2: suffix or variant
theorem art_repeat_ca5bea881d69 : RepeatDefect [(1, 30), (30, 32)]
    [(29, 30)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009203709#art:11~2: suffix or variant
theorem art_repeat_5b7dd34afc2b : RepeatDefect [(1, 11), (11, 14), (14, 14), (14, 14), (14, 16)]
    [(10, 11), (14, 14), (15, 14), (16, 14)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009204313#art:3~2: suffix or variant
theorem art_repeat_dd8dd6a84010 : RepeatDefect [(1, 3), (3, 3), (3, 3), (3, 3), (3, 8), (8, 19)]
    [(2, 3), (3, 3), (4, 3), (5, 3), (11, 8)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009204542#art:4~2: suffix or variant
theorem art_repeat_5ad97e987a75 : RepeatDefect [(1, 4), (4, 4), (4, 4), (4, 13), (13, 15)]
    [(3, 4), (4, 4), (5, 4), (15, 13)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009205464#art:4~2: suffix or variant
theorem art_repeat_1c7b5f75d58c : RepeatDefect [(1, 4), (4, 7), (7, 9)]
    [(3, 4), (7, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009205695#art:4~2: suffix or variant
theorem art_repeat_517c6fe3bb64 : RepeatDefect [(1, 4), (4, 5), (5, 5), (5, 7), (7, 7), (7, 8)]
    [(3, 4), (5, 5), (6, 5), (9, 7), (10, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2010/2010035181#art:2~2: suffix or variant (+ 2 more)
theorem art_repeat_95368c251378 : RepeatDefect [(1, 2), (2, 23)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2010/2010035212#art:9~2: suffix or variant
theorem art_repeat_2ab8db1ed124 : RepeatDefect [(1, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 12)]
    [(8, 9), (9, 9), (10, 9), (11, 9), (12, 9), (13, 9), (14, 9), (15, 9), (16, 9), (17, 9), (18, 9), (19, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2010/2010035246#art:86~2: suffix or variant
theorem art_repeat_fb8035debbd9 : RepeatDefect [(1, 86), (86, 86), (86, 86), (86, 86), (86, 86), (86, 86), (86, 86), (86, 86), (86, 86), (86, 86), (86, 86), (86, 86), (86, 89), (89, 90), (90, 93)]
    [(85, 86), (86, 86), (87, 86), (88, 86), (89, 86), (90, 86), (91, 86), (92, 86), (93, 86), (94, 86), (95, 86), (96, 86), (100, 89), (102, 90)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2010/2010035290#art:3~2: suffix or variant
theorem art_repeat_649a22803b7e : RepeatDefect [(1, 3), (3, 3), (3, 9)]
    [(2, 3), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2010/2010035294#art:18~2: suffix or variant
theorem art_repeat_69a1a6900de1 : RepeatDefect [(1, 18), (18, 18), (18, 21)]
    [(17, 18), (18, 18)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2010/2010035327#art:1~2: suffix or variant
theorem art_repeat_dbf0b8cf296a : RepeatDefect [(1, 1), (1, 2), (2, 63)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2010/2010035379#art:15~2: suffix or variant
theorem art_repeat_e247bf4970f6 : RepeatDefect [(1, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 17), (17, 17), (17, 19), (19, 19), (19, 20), (20, 20), (20, 20), (20, 20), (20, 20), (20, 22)]
    [(14, 15), (15, 15), (16, 15), (17, 15), (18, 15), (19, 15), (20, 15), (21, 15), (22, 15), (25, 17), (26, 17), (29, 19), (30, 19), (32, 20), (33, 20), (34, 20), (35, 20), (36, 20)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2010/2010035450#art:5~2: suffix or variant
theorem art_repeat_e3da3e81fa69 : RepeatDefect [(1, 5), (5, 5), (5, 8)]
    [(4, 5), (5, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2010/2010035469#art:23~2: suffix or variant
theorem art_repeat_b256dbe95499 : RepeatDefect [(1, 23), (23, 23), (23, 36)]
    [(22, 23), (23, 23)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2010/2010035517#art:2~2: suffix or variant
theorem art_repeat_23376bebeffc : RepeatDefect [(1, 2), (2, 2), (2, 2), (2, 5), (5, 5), (5, 5), (5, 19)]
    [(1, 2), (2, 2), (3, 2), (7, 5), (8, 5), (9, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2010/2010035576#art:5~2: suffix or variant
theorem art_repeat_cc8acea71c2c : RepeatDefect [(1, 5), (5, 5), (5, 10)]
    [(4, 5), (5, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2010/2010035645#art:12~2: suffix or variant
theorem art_repeat_6e5ab502620e : RepeatDefect [(9, 10), (12, 12), (12, 12), (12, 12), (12, 12), (12, 13)]
    [(2, 12), (3, 12), (4, 12), (5, 12)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2010/2010035682#art:104~2: suffix or variant
theorem art_repeat_8c584a7cb0e0 : RepeatDefect [(1, 104), (104, 194), (194, 208)]
    [(103, 104), (194, 194)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2010/2010035890#art:3~2: suffix or variant
theorem art_repeat_a41a1cfd5b91 : RepeatDefect [(3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 10), (10, 10), (10, 10), (10, 10), (10, 10), (10, 10), (10, 10), (10, 10), (10, 10)]
    [(0, 3), (1, 3), (2, 3), (3, 3), (4, 3), (6, 5), (7, 5), (8, 5), (9, 5), (10, 5), (11, 5), (12, 5), (13, 5), (14, 5), (15, 5), (16, 5), (17, 5), (18, 5), (19, 5), (20, 5), (21, 5), (22, 5), (23, 5), (24, 5), (25, 5), (27, 9), (28, 9), (29, 9), (30, 9), (31, 9), (32, 9), (33, 9), (35, 10), (36, 10), (37, 10), (38, 10), (39, 10), (40, 10), (41, 10), (42, 10)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2010/2010035927#art:23~2: suffix or variant
theorem art_repeat_940cdcc854b7 : RepeatDefect [(1, 23), (23, 27)]
    [(22, 23)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2010/2010036005#art:40~2: suffix or variant
theorem art_repeat_d0a10e22f64f : RepeatDefect [(1, 40), (40, 42), (42, 53)]
    [(39, 40), (42, 42)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2010/2010036022#art:10~2: suffix or variant
theorem art_repeat_4d60b3d8a56a : RepeatDefect [(1, 10), (10, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 19), (19, 19), (19, 19), (19, 31)]
    [(9, 10), (13, 13), (14, 13), (15, 13), (16, 13), (17, 13), (18, 13), (19, 13), (26, 19), (27, 19), (28, 19)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2010/2010201845#art:6~2: suffix or variant
theorem art_repeat_c70053899a29 : RepeatDefect [(1, 6), (6, 6), (6, 10)]
    [(5, 6), (6, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2010/2010204273#art:26~2: suffix or variant
theorem art_repeat_528a9a656170 : RepeatDefect [(1, 26), (26, 27)]
    [(25, 26)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2010/2010205424#art:4~2: suffix or variant (+ 2 more)
theorem art_repeat_255400fde46b : RepeatDefect [(1, 4), (4, 20)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2010/2010205935#art:2~2: suffix or variant
theorem art_repeat_eec2fa5acb76 : RepeatDefect [(1, 2), (2, 16), (16, 16), (16, 20)]
    [(1, 2), (16, 16), (17, 16)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2010/2010206301#art:1~2: suffix or variant (+ 1 more)
theorem art_repeat_3faec0fab5b3 : RepeatDefect [(1, 1), (1, 16)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2010/2011035041#art:5~2: suffix or variant
theorem art_repeat_82ee013c18dd : RepeatDefect [(1, 5), (5, 5), (5, 23), (23, 24), (24, 32)]
    [(4, 5), (5, 5), (24, 23), (26, 24)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2010/2011035078#art:13~2: suffix or variant
theorem art_repeat_229af94acf86 : RepeatDefect [(1, 13), (13, 13), (13, 13), (13, 17), (17, 17), (17, 17), (17, 17), (17, 17), (17, 24), (24, 24), (24, 24), (24, 24), (24, 24), (24, 24), (24, 24), (24, 25), (25, 25), (25, 25), (25, 25), (25, 25), (25, 25), (25, 39), (39, 39), (39, 39), (39, 40), (40, 40), (40, 40), (40, 43), (43, 43), (43, 43), (43, 43), (43, 43), (43, 43), (43, 43), (43, 43), (43, 43), (43, 43), (43, 53), (53, 53), (53, 53), (53, 53), (53, 53), (53, 53), (53, 53), (53, 53), (53, 53), (53, 54), (54, 54), (54, 56), (56, 58), (58, 58), (58, 58), (58, 58), (58, 58), (58, 58), (58, 92), (92, 100), (100, 100), (100, 103), (103, 103), (103, 103), (103, 103), (103, 103), (103, 107)]
    [(12, 13), (13, 13), (14, 13), (19, 17), (20, 17), (21, 17), (22, 17), (23, 17), (31, 24), (32, 24), (33, 24), (34, 24), (35, 24), (36, 24), (37, 24), (39, 25), (40, 25), (41, 25), (42, 25), (43, 25), (44, 25), (59, 39), (60, 39), (61, 39), (63, 40), (64, 40), (65, 40), (69, 43), (70, 43), (71, 43), (72, 43), (73, 43), (74, 43), (75, 43), (76, 43), (77, 43), (78, 43), (89, 53), (90, 53), (91, 53), (92, 53), (93, 53), (94, 53), (95, 53), (96, 53), (97, 53), (99, 54), (100, 54), (103, 56), (106, 58), (107, 58), (108, 58), (109, 58), (110, 58), (111, 58), (146, 92), (155, 100), (156, 100), (160, 103), (161, 103), (162, 103), (163, 103), (164, 103)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2010/2011035087#art:63~2: suffix or variant
theorem art_repeat_8db2831423fe : RepeatDefect [(1, 63), (63, 78)]
    [(62, 63)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2011/2011035119#art:1~2: suffix or variant
theorem art_repeat_96de3cc0e62b : RepeatDefect [(1, 1), (1, 15), (15, 20)]
    [(0, 1), (15, 15)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2011/2011035447#art:7~2: suffix or variant
theorem art_repeat_2269f8fda5e1 : RepeatDefect [(1, 7), (7, 11), (11, 12), (12, 12), (12, 12), (12, 12), (12, 14), (14, 14), (14, 14), (14, 14), (14, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 30)]
    [(6, 7), (11, 11), (13, 12), (14, 12), (15, 12), (16, 12), (19, 14), (20, 14), (21, 14), (22, 14), (36, 27), (37, 27), (38, 27), (39, 27), (40, 27), (41, 27), (42, 27)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2011/2011035717#art:14~2: suffix or variant
theorem art_repeat_f294ad4928ef : RepeatDefect [(1, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 35)]
    [(13, 14), (14, 14), (15, 14), (16, 14), (17, 14), (18, 14), (19, 14), (20, 14), (21, 14), (22, 14), (23, 14), (24, 14), (25, 14), (26, 14), (27, 14), (28, 14), (29, 14), (30, 14), (31, 14), (32, 14), (33, 14), (34, 14), (35, 14), (36, 14), (37, 14), (38, 14), (39, 14), (40, 14), (41, 14), (42, 14), (43, 14), (44, 14), (45, 14), (46, 14), (47, 14), (48, 14), (49, 14), (50, 14), (51, 14), (52, 14), (53, 14), (54, 14), (55, 14), (56, 14), (57, 14), (58, 14), (59, 14), (60, 14), (61, 14), (62, 14), (63, 14), (64, 14), (65, 14), (66, 14), (67, 14), (68, 14), (69, 14), (70, 14), (71, 14), (72, 14), (73, 14), (74, 14), (75, 14), (76, 14), (77, 14), (78, 14)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2011/2011035967#art:1~2: suffix or variant
theorem art_repeat_4f296b562ad5 : RepeatDefect [(1, 1), (1, 11), (11, 11), (11, 12), (12, 12), (12, 12), (12, 20), (20, 20), (20, 26), (26, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 29), (29, 41)]
    [(0, 1), (11, 11), (12, 11), (14, 12), (15, 12), (16, 12), (25, 20), (26, 20), (33, 26), (35, 27), (36, 27), (37, 27), (38, 27), (39, 27), (40, 27), (41, 27), (42, 27), (45, 29)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2011/2011036035#art:8~2: suffix or variant
theorem art_repeat_e0d9122996d7 : RepeatDefect [(1, 8), (8, 9), (9, 9), (9, 9), (9, 11)]
    [(7, 8), (9, 9), (10, 9), (11, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2011/2011036090#art:16~2: suffix or variant
theorem art_repeat_7f16047ddc03 : RepeatDefect [(1, 16), (16, 27)]
    [(15, 16)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2011/2011201032#art:19~2: suffix or variant
theorem art_repeat_bc737c6d71f5 : RepeatDefect [(1, 19), (19, 29)]
    [(18, 19)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2011/2011201540#art:9~2: suffix or variant
theorem art_repeat_ead1e8e6a77c : RepeatDefect [(1, 9), (9, 38), (38, 41), (41, 45), (45, 48), (48, 59), (59, 73)]
    [(8, 9), (38, 38), (42, 41), (47, 45), (51, 48), (63, 59)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2011/2011202871#art:24~2: suffix or variant
theorem art_repeat_2f4c4450170a : RepeatDefect [(1, 24), (24, 29), (29, 52), (52, 58), (58, 92), (92, 92), (92, 92), (92, 94)]
    [(23, 24), (29, 29), (53, 52), (60, 58), (95, 92), (96, 92), (97, 92)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2011/2011203950#art:8~2: suffix or variant
theorem art_repeat_755b1d80f99c : RepeatDefect [(1, 8), (8, 8), (8, 8), (8, 14)]
    [(7, 8), (8, 8), (9, 8)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2011/2011204836#art:1~2: suffix or variant
theorem art_repeat_a775a8911cdc : RepeatDefect [(1, 1), (1, 22), (22, 22), (22, 22), (22, 25)]
    [(0, 1), (22, 22), (23, 22), (24, 22)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2011/2011205588#art:3~2: suffix or variant
theorem art_repeat_89909a4982e6 : RepeatDefect [(1, 3), (3, 11), (11, 16)]
    [(2, 3), (11, 11)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2011/2011205980#art:1~2: suffix or variant
theorem art_repeat_7a6c85eeef3b : RepeatDefect [(1, 1), (1, 11), (11, 22), (22, 25), (25, 25), (25, 25), (25, 25), (25, 25), (25, 25), (25, 27), (27, 31), (31, 31), (31, 31), (31, 36), (36, 36), (36, 37), (37, 37), (37, 37), (37, 41)]
    [(0, 1), (11, 11), (23, 22), (27, 25), (28, 25), (29, 25), (30, 25), (31, 25), (32, 25), (35, 27), (40, 31), (41, 31), (42, 31), (48, 36), (49, 36), (51, 37), (52, 37), (53, 37)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2011/2011206269#art:1~2: suffix or variant
theorem art_repeat_75b21af4e1d7 : RepeatDefect [(1, 1), (1, 21), (21, 25), (25, 25), (25, 25), (25, 25), (25, 25), (25, 25), (25, 25), (25, 25), (25, 25), (25, 25), (25, 25), (25, 25), (25, 25), (25, 25), (25, 25), (25, 34)]
    [(0, 1), (21, 21), (26, 25), (27, 25), (28, 25), (29, 25), (30, 25), (31, 25), (32, 25), (33, 25), (34, 25), (35, 25), (36, 25), (37, 25), (38, 25), (39, 25), (40, 25)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2011/2011206453#art:1~2: suffix or variant (+ 1 more)
theorem art_repeat_5ddc3466f04a : RepeatDefect [(1, 1), (1, 8), (8, 10)]
    [(0, 1), (8, 8)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2011/2012035003#art:5~2: suffix or variant
theorem art_repeat_183004196dcd : RepeatDefect [(1, 5), (5, 11), (11, 26)]
    [(4, 5), (11, 11)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2011/2012035079#art:9~2: suffix or variant
theorem art_repeat_d6b31589b3cd : RepeatDefect [(1, 9), (9, 15), (15, 15), (15, 15), (15, 15), (15, 18)]
    [(8, 9), (15, 15), (16, 15), (17, 15), (18, 15)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2011/2012035190#art:2~2: suffix or variant
theorem art_repeat_b3fd329e4a76 : RepeatDefect [(1, 2), (2, 2), (2, 5), (5, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 10)]
    [(1, 2), (2, 2), (6, 5), (10, 8), (11, 8), (12, 8), (13, 8), (14, 8)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2011/2012035247#art:2~2: suffix or variant
theorem art_repeat_e7e17d0efe8b : RepeatDefect [(1, 2), (2, 17), (17, 17), (17, 19)]
    [(1, 2), (17, 17), (18, 17)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2012/2012035317#art:5~2: suffix or variant (+ 4 more)
theorem art_repeat_af78d3bd6aed : RepeatDefect [(1, 5), (5, 7)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2012/2012035373#art:6~2: suffix or variant
theorem art_repeat_985e4dad2b58 : RepeatDefect [(1, 2), (5, 6), (6, 8), (8, 16), (16, 19)]
    [(3, 6), (6, 8), (15, 16)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2012/2012035464#art:9~2: suffix or variant
theorem art_repeat_af44534a6930 : RepeatDefect [(9, 9), (9, 9), (9, 9), (9, 9)]
    [(0, 9), (1, 9), (2, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2012/2012035465#art:55~2: suffix or variant
theorem art_repeat_7c87ab912b8b : RepeatDefect [(1, 55), (55, 55), (55, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 62), (62, 62), (62, 62), (62, 63), (63, 63), (63, 73), (73, 73), (73, 104), (104, 106)]
    [(54, 55), (55, 55), (57, 56), (58, 56), (59, 56), (60, 56), (61, 56), (62, 56), (63, 56), (64, 56), (65, 56), (66, 56), (67, 56), (68, 56), (69, 56), (70, 56), (71, 56), (72, 56), (73, 56), (74, 56), (75, 56), (76, 56), (77, 56), (78, 56), (79, 56), (80, 56), (81, 56), (82, 56), (83, 56), (84, 56), (85, 56), (86, 56), (87, 56), (88, 56), (89, 56), (90, 56), (91, 56), (92, 56), (93, 56), (94, 56), (95, 56), (102, 62), (103, 62), (104, 62), (106, 63), (107, 63), (118, 73), (119, 73), (151, 104)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2012/2012035512#art:4~2: suffix or variant
theorem art_repeat_25cc6129758d : RepeatDefect [(1, 4), (4, 14)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2012/2012035739#art:9~2: suffix or variant
theorem art_repeat_fb3af2b511d1 : RepeatDefect [(1, 9), (9, 22)]
    [(8, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2012/2012035932#art:12~2: suffix or variant
theorem art_repeat_975327265c2d : RepeatDefect [(1, 12), (12, 12), (12, 12), (12, 12), (12, 14)]
    [(11, 12), (12, 12), (13, 12), (14, 12)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2012/2012036005#art:9~2: suffix or variant
theorem art_repeat_69a8a4e1d0fd : RepeatDefect [(1, 9), (9, 12), (12, 19)]
    [(8, 9), (12, 12)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2012/2012036070#art:4~2: suffix or variant (+ 1 more)
theorem art_repeat_a6a0ef9eddb5 : RepeatDefect [(1, 4), (4, 12)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2012/2012036107#art:2~2: suffix or variant (+ 2 more, 1 read wrongly)
theorem art_repeat_ca01fa588b79 : RepeatDefect [(1, 2), (2, 19)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2012/2012036231#art:1~2: suffix or variant
theorem art_repeat_7ce7a7d21b79 : RepeatDefect [(1, 1), (1, 26)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2012/2012036292#art:26~2: suffix or variant
theorem art_repeat_28086a5eaa41 : RepeatDefect [(1, 26), (26, 26), (26, 26), (26, 26), (26, 26), (26, 47), (47, 54), (54, 82)]
    [(25, 26), (26, 26), (27, 26), (28, 26), (29, 26), (51, 47), (59, 54)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2012/2012204384#art:7~2: suffix or variant
theorem art_repeat_d805a919158e : RepeatDefect [(1, 7), (7, 17)]
    [(6, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2012/2012204713#art:7~2: suffix or variant
theorem art_repeat_4e2af27dbe69 : RepeatDefect [(1, 7), (7, 16), (16, 26)]
    [(6, 7), (16, 16)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2012/2012205538#art:6~2: suffix or variant
theorem art_repeat_2e36c6a5fbfd : RepeatDefect [(1, 6), (6, 13), (13, 14), (14, 37), (37, 38), (38, 44), (44, 49), (49, 64)]
    [(5, 6), (13, 13), (15, 14), (39, 37), (41, 38), (48, 44), (54, 49)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2012/2012205998#art:6~2: suffix or variant (+ 2 more)
theorem art_repeat_efc58b606221 : RepeatDefect [(1, 6), (6, 10)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2012/2012206607#art:1~2: suffix or variant
theorem art_repeat_4c46821b6ba5 : RepeatDefect [(1, 1), (1, 2), (2, 6), (6, 12)]
    [(0, 1), (2, 2), (7, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2012/2012206816#art:44~2: suffix or variant
theorem art_repeat_22eed6985a78 : RepeatDefect [(1, 44), (44, 46)]
    [(43, 44)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2012/2012207281#art:6~2: suffix or variant
theorem art_repeat_a068b1a3e031 : RepeatDefect [(1, 6), (6, 37), (37, 44), (44, 46)]
    [(5, 6), (37, 37), (45, 44)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2012/2013035011#art:1~2: suffix or variant
theorem art_repeat_463c890fdbe1 : RepeatDefect [(1, 1), (1, 14), (14, 14), (14, 19), (19, 19), (19, 24)]
    [(0, 1), (14, 14), (15, 14), (21, 19), (22, 19)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2012/2013035013#art:2~2: suffix or variant
theorem art_repeat_33b07eb25e9a : RepeatDefect [(1, 2), (2, 11), (11, 12)]
    [(1, 2), (11, 11)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2012/2013035024#art:4~2: suffix or variant
theorem art_repeat_9e2c99e3fb4a : RepeatDefect [(1, 4), (4, 11), (11, 12), (12, 12), (12, 25), (25, 84), (84, 91)]
    [(3, 4), (11, 11), (13, 12), (14, 12), (28, 25), (88, 84)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2012/2013035244#art:40~2: suffix or variant
theorem art_repeat_731a42461e20 : RepeatDefect [(1, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 44), (44, 49), (49, 68), (68, 72)]
    [(39, 40), (40, 40), (41, 40), (42, 40), (43, 40), (44, 40), (45, 40), (50, 44), (56, 49), (76, 68)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2012/2013200236#art:24~2: suffix or variant
theorem art_repeat_26d3dc8ddf44 : RepeatDefect [(1, 24), (24, 24), (24, 24), (24, 24), (24, 24), (24, 24), (24, 24), (24, 24), (24, 24), (24, 37)]
    [(23, 24), (24, 24), (25, 24), (26, 24), (27, 24), (28, 24), (29, 24), (30, 24), (31, 24)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2013/2013035108#art:15~2: suffix or variant
theorem art_repeat_0f25fa7c15a3 : RepeatDefect [(1, 15), (15, 15), (15, 15), (15, 15), (15, 19)]
    [(14, 15), (15, 15), (16, 15), (17, 15)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2013/2013035203#art:48~2: suffix or variant
theorem art_repeat_12da359b1018 : RepeatDefect [(1, 48), (48, 48), (48, 48), (48, 48), (48, 48), (48, 48), (48, 57), (57, 60)]
    [(47, 48), (48, 48), (49, 48), (50, 48), (51, 48), (52, 48), (62, 57)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2013/2013035262#art:2~2: suffix or variant
theorem art_repeat_1741e54ae54e : RepeatDefect [(1, 2), (2, 2), (2, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 9), (9, 10), (10, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 22)]
    [(1, 2), (2, 2), (5, 4), (6, 4), (7, 4), (8, 4), (9, 4), (10, 4), (11, 4), (12, 4), (18, 9), (20, 10), (26, 15), (27, 15), (28, 15), (29, 15), (30, 15), (31, 15), (32, 15), (33, 15), (34, 15), (35, 15), (36, 15), (37, 15), (38, 15), (39, 15), (40, 15), (41, 15), (42, 15), (43, 15), (44, 15), (45, 15), (46, 15), (47, 15), (48, 15), (49, 15), (50, 15), (51, 15)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2013/2013035318#art:3~2: suffix or variant
theorem art_repeat_eb77c4261f5e : RepeatDefect [(1, 3), (3, 8), (8, 20)]
    [(2, 3), (8, 8)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2013/2013035398#art:14~2: suffix or variant
theorem art_repeat_2eddd5b6e9f5 : RepeatDefect [(1, 14), (14, 16), (16, 17), (17, 80)]
    [(13, 14), (16, 16), (18, 17)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2013/2013035468#art:12~2: suffix or variant
theorem art_repeat_9ab8f9ce14d6 : RepeatDefect [(1, 12), (12, 15)]
    [(11, 12)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2013/2013035517#art:2~2: suffix or variant
theorem art_repeat_b3e448a4bedc : RepeatDefect [(1, 2), (2, 6), (6, 6), (6, 6), (6, 6), (6, 6), (6, 6), (6, 9), (9, 26), (26, 39), (39, 42), (42, 43), (43, 50), (50, 60), (60, 63), (63, 66), (66, 73), (73, 79)]
    [(1, 2), (6, 6), (7, 6), (8, 6), (9, 6), (10, 6), (11, 6), (15, 9), (33, 26), (47, 39), (51, 42), (53, 43), (61, 50), (72, 60), (76, 63), (80, 66), (88, 73)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2013/2013035611#art:1~2: suffix or variant
theorem art_repeat_491bb384c006 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 1), (1, 2)]
    [(0, 1), (1, 1), (2, 1), (3, 1)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2013/2013035648#art:16~2: suffix or variant
theorem art_repeat_2c8fcef0e524 : RepeatDefect [(1, 16), (16, 16), (16, 16), (16, 16), (16, 47)]
    [(15, 16), (16, 16), (17, 16), (18, 16)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2013/2013035676#art:1~2: suffix or variant
theorem art_repeat_a04b9e56fbac : RepeatDefect [(1, 1), (1, 6), (6, 17), (17, 18)]
    [(0, 1), (6, 6), (18, 17)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2013/2013035726#art:4~2: suffix or variant
theorem art_repeat_501e0796558f : RepeatDefect [(1, 4), (4, 41), (41, 42), (42, 44), (44, 48)]
    [(3, 4), (41, 41), (43, 42), (46, 44)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2013/2013035986#art:1~2: suffix or variant
theorem art_repeat_73e87de0aace : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 11), (11, 12)]
    [(0, 1), (1, 1), (2, 1), (13, 11)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2013/2013036059#art:1~2: suffix or variant
theorem art_repeat_2b27744ff71f : RepeatDefect [(1, 1), (1, 2), (2, 29)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2013/2013036078#art:15~2: suffix or variant
theorem art_repeat_e621bfd3f776 : RepeatDefect [(1, 15), (15, 16), (16, 18)]
    [(14, 15), (16, 16)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2013/2013036099#art:1~2: suffix or variant
theorem art_repeat_f81b7961588b : RepeatDefect [(1, 1), (1, 21), (21, 36), (36, 43)]
    [(0, 1), (21, 21), (37, 36)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2013/2013036151#art:2~2: suffix or variant
theorem art_repeat_5844c1bac5c3 : RepeatDefect [(1, 2), (2, 16), (16, 17), (17, 17), (17, 21)]
    [(1, 2), (16, 16), (18, 17), (19, 17)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2013/2013036181#art:1~2: suffix or variant
theorem art_repeat_763e858c5761 : RepeatDefect [(1, 1), (1, 6), (6, 18), (18, 25), (25, 31)]
    [(0, 1), (6, 6), (19, 18), (27, 25)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2013/2013036186#art:1~2: suffix or variant
theorem art_repeat_b5a4fdfc5d6a : RepeatDefect [(1, 1), (1, 7), (7, 7), (7, 10), (10, 15), (15, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 29), (29, 32), (32, 34), (34, 36), (36, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 50), (50, 50), (50, 50), (50, 50), (50, 50), (50, 50), (50, 50), (50, 56), (56, 56), (56, 56), (56, 61), (61, 61), (61, 61), (61, 65), (65, 68)]
    [(0, 1), (7, 7), (8, 7), (12, 10), (18, 15), (31, 27), (32, 27), (33, 27), (34, 27), (35, 27), (36, 27), (39, 29), (43, 32), (46, 34), (49, 36), (54, 40), (55, 40), (56, 40), (57, 40), (58, 40), (59, 40), (60, 40), (61, 40), (62, 40), (63, 40), (64, 40), (65, 40), (66, 40), (67, 40), (68, 40), (69, 40), (70, 40), (71, 40), (72, 40), (73, 40), (74, 40), (85, 50), (86, 50), (87, 50), (88, 50), (89, 50), (90, 50), (91, 50), (98, 56), (99, 56), (100, 56), (106, 61), (107, 61), (108, 61), (113, 65)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2013/2013036187#art:1~2: suffix or variant
theorem art_repeat_e919f3692c5c : RepeatDefect [(1, 1), (1, 13), (13, 13), (13, 24), (24, 39), (39, 58), (58, 66), (66, 73), (73, 76)]
    [(0, 1), (13, 13), (14, 13), (26, 24), (42, 39), (62, 58), (71, 66), (79, 73)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2013/2013202175#art:2~2: suffix or variant
theorem art_repeat_e66ff526de49 : RepeatDefect [(1, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 4)]
    [(1, 2), (2, 2), (4, 3), (5, 3), (6, 3), (7, 3), (8, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2013/2013203945#art:7~2: suffix or variant (+ 2 more, 1 read wrongly)
theorem art_repeat_f78987206094 : RepeatDefect [(1, 7), (7, 10)]
    [(6, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2013/2013204353#art:16~2: suffix or variant
theorem art_repeat_66ca885d0787 : RepeatDefect [(1, 16), (16, 39), (39, 60)]
    [(15, 16), (39, 39)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2013/2013204387#art:23~2: suffix or variant
theorem art_repeat_20412b886e85 : RepeatDefect [(1, 23), (23, 23), (23, 23), (23, 23), (23, 88)]
    [(22, 23), (23, 23), (24, 23), (25, 23)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2013/2013206462#art:3~2: suffix or variant
theorem art_repeat_33783973d083 : RepeatDefect [(1, 3), (3, 34), (34, 37)]
    [(2, 3), (34, 34)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2013/2013207407#art:12~2: suffix or variant
theorem art_repeat_e434f997f6da : RepeatDefect [(1, 12), (12, 51), (51, 54), (54, 60), (60, 60), (60, 60), (60, 111), (111, 111), (111, 111), (111, 116)]
    [(11, 12), (51, 51), (55, 54), (62, 60), (63, 60), (64, 60), (116, 111), (117, 111), (118, 111)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2013/2014035036#art:23~2: suffix or variant
theorem art_repeat_35aa95b1e92f : RepeatDefect [(1, 23), (23, 23), (23, 23), (23, 23), (23, 23), (23, 25)]
    [(22, 23), (23, 23), (24, 23), (25, 23), (26, 23)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2013/2014035086#art:18~2: suffix or variant
theorem art_repeat_3984557379e9 : RepeatDefect [(1, 18), (18, 20)]
    [(17, 18)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2013/2014035088#art:35~2: suffix or variant
theorem art_repeat_ec8fcd6494ad : RepeatDefect [(1, 35), (35, 37)]
    [(34, 35)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2013/2014200384#art:6~2: suffix or variant
theorem art_repeat_52a8ebb6481a : RepeatDefect [(1, 6), (6, 15)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2014/2014035106#art:8~2: suffix or variant
theorem art_repeat_3ea4b427c91d : RepeatDefect [(1, 8), (8, 8), (8, 8), (8, 8), (8, 12)]
    [(7, 8), (8, 8), (9, 8), (10, 8)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2014/2014035219#art:51~2: suffix or variant
theorem art_repeat_a52296bf2792 : RepeatDefect [(1, 51), (51, 51), (51, 51), (51, 51), (51, 74), (74, 74), (74, 143), (143, 144)]
    [(50, 51), (51, 51), (52, 51), (53, 51), (77, 74), (78, 74), (148, 143)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2014/2014035231#art:1~2: suffix or variant
theorem art_repeat_90da24299624 : RepeatDefect [(1, 1), (1, 1), (1, 9), (9, 18), (18, 29)]
    [(0, 1), (1, 1), (10, 9), (20, 18)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2014/2014035433#art:3~2: suffix or variant
theorem art_repeat_588895531de8 : RepeatDefect [(1, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 5)]
    [(2, 3), (3, 3), (4, 3), (5, 3), (6, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2014/2014035571#art:59~2: suffix or variant
theorem art_repeat_b3a8d6aca2f7 : RepeatDefect [(1, 59), (59, 59), (59, 59), (59, 59), (59, 61), (61, 67)]
    [(58, 59), (59, 59), (60, 59), (61, 59), (64, 61)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2014/2014035606#art:10~2: suffix or variant
theorem art_repeat_758d004d8824 : RepeatDefect [(1, 10), (10, 71)]
    [(9, 10)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2014/2014035657#art:5~2: suffix or variant
theorem art_repeat_ea189604598a : RepeatDefect [(1, 5), (5, 5), (5, 5), (5, 6), (6, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 11)]
    [(4, 5), (5, 5), (6, 5), (8, 6), (12, 9), (13, 9), (14, 9), (15, 9), (16, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2014/2014035685#art:32~2: suffix or variant
theorem art_repeat_8e9eab79b478 : RepeatDefect [(1, 32), (32, 32), (32, 34)]
    [(31, 32), (32, 32)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2014/2014035703#art:6~2: suffix or variant
theorem art_repeat_d8e412872b87 : RepeatDefect [(1, 6), (6, 6), (6, 6), (6, 6), (6, 34), (34, 34), (34, 38)]
    [(5, 6), (6, 6), (7, 6), (8, 6), (37, 34), (38, 34)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2014/2014035771#art:89~2: suffix or variant
theorem art_repeat_778fa3f63e9e : RepeatDefect [(1, 89), (89, 89), (89, 89), (89, 89), (89, 89), (89, 100), (100, 100), (100, 100), (100, 102)]
    [(88, 89), (89, 89), (90, 89), (91, 89), (92, 89), (104, 100), (105, 100), (106, 100)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2014/2014035880#art:4~2: suffix or variant
theorem art_repeat_6f77c43c0181 : RepeatDefect [(1, 4), (4, 67)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2014/2014035893#art:2~2: suffix or variant
theorem art_repeat_c0fb40283bbf : RepeatDefect [(1, 2), (2, 13), (13, 13), (13, 13), (13, 52), (52, 52), (52, 52), (52, 52), (52, 58), (58, 62), (62, 71), (71, 94), (94, 94), (94, 94), (94, 94), (94, 94), (94, 105), (105, 107), (107, 107), (107, 107), (107, 107), (107, 107), (107, 107), (107, 107), (107, 112), (112, 112), (112, 112), (112, 112), (112, 112), (112, 112), (112, 112), (112, 112), (112, 112), (112, 112), (112, 122), (122, 126)]
    [(1, 2), (13, 13), (14, 13), (15, 13), (55, 52), (56, 52), (57, 52), (58, 52), (65, 58), (70, 62), (80, 71), (104, 94), (105, 94), (106, 94), (107, 94), (108, 94), (120, 105), (123, 107), (124, 107), (125, 107), (126, 107), (127, 107), (128, 107), (129, 107), (135, 112), (136, 112), (137, 112), (138, 112), (139, 112), (140, 112), (141, 112), (142, 112), (143, 112), (144, 112), (155, 122)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2014/2014035903#art:8~2: suffix or variant
theorem art_repeat_4a7efbd857d8 : RepeatDefect [(1, 8), (8, 13), (13, 17)]
    [(7, 8), (13, 13)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2014/2014035907#art:8~2: suffix or variant
theorem art_repeat_a461136642b1 : RepeatDefect [(1, 8), (8, 12), (12, 20), (20, 20), (20, 25), (25, 25), (25, 25), (25, 25), (25, 26), (26, 26), (26, 26), (26, 26), (26, 26), (26, 26), (26, 26), (26, 26), (26, 26), (26, 26), (26, 26), (26, 26), (26, 26), (26, 26), (26, 26), (26, 26), (26, 26), (26, 26), (26, 26), (26, 26), (26, 26), (26, 27), (27, 51), (51, 51), (51, 51), (51, 58), (58, 59), (59, 59), (59, 59), (59, 59), (59, 62), (62, 65), (65, 65), (65, 68), (68, 91), (91, 112), (112, 112), (112, 112), (112, 112), (112, 112), (112, 112), (112, 112), (112, 112), (112, 112), (112, 112), (112, 112), (112, 112), (112, 112), (112, 112), (112, 112), (112, 112), (112, 112), (112, 112), (112, 112), (112, 112), (112, 112), (112, 112), (112, 112), (112, 112), (112, 112), (112, 116)]
    [(7, 8), (12, 12), (21, 20), (22, 20), (28, 25), (29, 25), (30, 25), (31, 25), (33, 26), (34, 26), (35, 26), (36, 26), (37, 26), (38, 26), (39, 26), (40, 26), (41, 26), (42, 26), (43, 26), (44, 26), (45, 26), (46, 26), (47, 26), (48, 26), (49, 26), (50, 26), (51, 26), (52, 26), (53, 26), (55, 27), (80, 51), (81, 51), (82, 51), (90, 58), (92, 59), (93, 59), (94, 59), (95, 59), (99, 62), (103, 65), (104, 65), (108, 68), (132, 91), (154, 112), (155, 112), (156, 112), (157, 112), (158, 112), (159, 112), (160, 112), (161, 112), (162, 112), (163, 112), (164, 112), (165, 112), (166, 112), (167, 112), (168, 112), (169, 112), (170, 112), (171, 112), (172, 112), (173, 112), (174, 112), (175, 112), (176, 112), (177, 112), (178, 112)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2014/2014036478#art:13~2: suffix or variant
theorem art_repeat_89c31a9f1c93 : RepeatDefect [(1, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 16), (16, 19)]
    [(12, 13), (13, 13), (14, 13), (15, 13), (16, 13), (17, 13), (21, 16)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2014/2014036524#art:38~2: suffix or variant
theorem art_repeat_47b8d79cb2c6 : RepeatDefect [(1, 38), (38, 55), (55, 58)]
    [(37, 38), (55, 55)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2014/2014036664#art:1~2: suffix or variant (+ 1 more)
theorem art_repeat_09c9cb6cc227 : RepeatDefect [(1, 1), (1, 20)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2014/2014036736#art:1~2: suffix or variant
theorem art_repeat_eef3ecea1213 : RepeatDefect [(1, 1), (1, 23), (23, 32)]
    [(0, 1), (23, 23)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2014/2014036845#art:38~2: suffix or variant
theorem art_repeat_2f68ad1823c3 : RepeatDefect [(1, 38), (38, 49), (49, 76)]
    [(37, 38), (49, 49)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2014/2014036901#art:6~2: suffix or variant
theorem art_repeat_15fbd5edd2c6 : RepeatDefect [(1, 6), (6, 6), (6, 6), (6, 6), (6, 6), (6, 6), (6, 6), (6, 6), (6, 6), (6, 6), (6, 7), (7, 7), (7, 7), (7, 7)]
    [(5, 6), (6, 6), (7, 6), (8, 6), (9, 6), (10, 6), (11, 6), (12, 6), (13, 6), (14, 6), (16, 7), (17, 7), (18, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2014/2014202854#art:94~2: suffix or variant
theorem art_repeat_9a22f4ddd066 : RepeatDefect [(1, 94), (94, 94), (94, 94), (94, 94), (94, 99)]
    [(93, 94), (94, 94), (95, 94), (96, 94)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2014/2014203367#art:5~2: suffix or variant
theorem art_repeat_1ed3a5e522eb : RepeatDefect [(1, 5), (5, 13), (13, 22), (22, 42)]
    [(4, 5), (13, 13), (23, 22)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2014/2014204892#art:27~2: suffix or variant
theorem art_repeat_d34751f2bc49 : RepeatDefect [(1, 27), (27, 30)]
    [(26, 27)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2014/2015035057#art:92~2: suffix or variant
theorem art_repeat_a9b70639be7b : RepeatDefect [(1, 92), (92, 204)]
    [(91, 92)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2014/2015035084#art:14~2: suffix or variant
theorem art_repeat_c68f323e640a : RepeatDefect [(1, 14), (14, 14), (14, 61), (61, 101), (101, 127), (127, 127), (127, 127), (127, 139)]
    [(13, 14), (14, 14), (62, 61), (103, 101), (130, 127), (131, 127), (132, 127)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2014/2015035094#art:1~2: suffix or variant
theorem art_repeat_169c13fe8908 : RepeatDefect [(1, 1), (1, 8), (8, 8), (8, 20)]
    [(0, 1), (8, 8), (9, 8)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2014/2015035254#art:19~2: suffix or variant
theorem art_repeat_f8a1a4cf1c3e : RepeatDefect [(1, 19), (19, 50), (50, 55), (55, 61), (61, 68)]
    [(18, 19), (50, 50), (56, 55), (63, 61)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2015/2015035154#art:18~2: suffix or variant
theorem art_repeat_342805fa66e6 : RepeatDefect [(1, 18), (18, 18), (18, 22), (22, 22), (22, 26)]
    [(17, 18), (18, 18), (23, 22), (24, 22)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2015/2015035319#art:6~2: suffix or variant (+ 2 more)
theorem art_repeat_88222eff68f6 : RepeatDefect [(1, 6), (6, 12)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2015/2015035442#art:14~2: suffix or variant
theorem art_repeat_42d6c7834885 : RepeatDefect [(1, 14), (14, 14), (14, 16), (16, 22), (22, 22), (22, 27), (27, 28), (28, 39), (39, 91)]
    [(13, 14), (14, 14), (17, 16), (24, 22), (25, 22), (31, 27), (33, 28), (45, 39)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2015/2015035443#art:9~2: suffix or variant
theorem art_repeat_9ec93d8e68bc : RepeatDefect [(1, 9), (9, 9), (9, 18)]
    [(8, 9), (9, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2015/2015035480#art:23~2: suffix or variant
theorem art_repeat_62c4e4be8c12 : RepeatDefect [(1, 23), (23, 23), (23, 24), (24, 24), (24, 27)]
    [(22, 23), (23, 23), (25, 24), (26, 24)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2015/2015035502#art:15~2: suffix or variant
theorem art_repeat_00c607cb8fc8 : RepeatDefect [(1, 15), (15, 15), (15, 16), (16, 16), (16, 16), (16, 20), (20, 24)]
    [(14, 15), (15, 15), (17, 16), (18, 16), (19, 16), (24, 20)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2015/2015035507#art:5~2: suffix or variant
theorem art_repeat_5ededb3440c8 : RepeatDefect [(1, 5), (5, 5), (5, 5), (5, 7), (7, 7), (7, 7), (7, 22)]
    [(4, 5), (5, 5), (6, 5), (9, 7), (10, 7), (11, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2015/2015035509#art:6~2: suffix or variant
theorem art_repeat_fcca25f54dd5 : RepeatDefect [(1, 6), (6, 36)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2015/2015035523#art:8~2: suffix or variant
theorem art_repeat_e55f36e7cdcf : RepeatDefect [(1, 8), (8, 9), (9, 14)]
    [(7, 8), (9, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2015/2015035531#art:5~2: suffix or variant
theorem art_repeat_99b8eb354b3e : RepeatDefect [(1, 5), (5, 6), (6, 6), (6, 11)]
    [(4, 5), (6, 6), (7, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2015/2015035606#art:4~2: suffix or variant
theorem art_repeat_965bcb41bcb0 : RepeatDefect [(1, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 55), (55, 55), (55, 55), (55, 55), (55, 55), (55, 55), (55, 61), (61, 61), (61, 61), (61, 81), (81, 112), (112, 112), (112, 112), (112, 112), (112, 112), (112, 112), (112, 112), (112, 112), (112, 112), (112, 112), (112, 112), (112, 112), (112, 130), (130, 134)]
    [(3, 4), (4, 4), (5, 4), (6, 4), (7, 4), (59, 55), (60, 55), (61, 55), (62, 55), (63, 55), (64, 55), (71, 61), (72, 61), (73, 61), (94, 81), (126, 112), (127, 112), (128, 112), (129, 112), (130, 112), (131, 112), (132, 112), (133, 112), (134, 112), (135, 112), (136, 112), (137, 112), (156, 130)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2015/2015035648#art:1~2: suffix or variant
theorem art_repeat_9504cb5f518b : RepeatDefect [(1, 1), (1, 2), (2, 2), (2, 3)]
    [(0, 1), (2, 2), (3, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2015/2015035893#art:18~2: suffix or variant
theorem art_repeat_5b1f663d31f5 : RepeatDefect [(1, 18), (18, 18), (18, 40)]
    [(17, 18), (18, 18)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2015/2015036013#art:10~2: suffix or variant (+ 1 more)
theorem art_repeat_6506e7662e93 : RepeatDefect [(1, 10), (10, 11)]
    [(9, 10)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2015/2015036197#art:9~2: suffix or variant
theorem art_repeat_e5c3b5fdeb03 : RepeatDefect [(1, 9), (9, 9), (9, 13)]
    [(8, 9), (9, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2015/2015036338#art:15~2: suffix or variant
theorem art_repeat_7579be09e486 : RepeatDefect [(1, 15), (15, 15), (15, 15), (15, 15), (15, 30)]
    [(14, 15), (15, 15), (16, 15), (17, 15)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2015/2015036523#art:2~2: suffix or variant
theorem art_repeat_383cc41a4eca : RepeatDefect [(1, 2), (2, 36), (36, 69), (69, 86)]
    [(1, 2), (36, 36), (70, 69)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2015/2015036607#art:6~2: suffix or variant
theorem art_repeat_20c5a021aceb : RepeatDefect [(1, 6), (6, 7), (7, 11), (11, 18), (18, 25)]
    [(5, 6), (7, 7), (12, 11), (20, 18)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2015/2015036613#art:19~2: suffix or variant
theorem art_repeat_5b5bc0145f4b : RepeatDefect [(1, 19), (19, 46), (46, 57)]
    [(18, 19), (46, 46)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2015/2015200501#art:7~2: suffix or variant
theorem art_repeat_1dfdb5353f91 : RepeatDefect [(1, 7), (7, 15)]
    [(6, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2015/2016035015#art:8~2: suffix or variant
theorem art_repeat_25a494a48f06 : RepeatDefect [(1, 8), (8, 16), (16, 16), (16, 18), (18, 22)]
    [(7, 8), (16, 16), (17, 16), (20, 18)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2015/2016035018#art:6~2: suffix or variant
theorem art_repeat_c2b80979e8d5 : RepeatDefect [(1, 6), (6, 20)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2015/2016035143#art:28~2: suffix or variant
theorem art_repeat_9574d512dfe4 : RepeatDefect [(1, 28), (28, 38), (38, 38), (38, 38), (38, 38), (38, 53), (53, 140), (140, 142), (142, 142), (142, 153), (153, 162), (162, 162), (162, 162), (162, 162), (162, 162), (162, 796), (796, 799)]
    [(27, 28), (38, 38), (39, 38), (40, 38), (41, 38), (57, 53), (145, 140), (148, 142), (149, 142), (161, 153), (171, 162), (172, 162), (173, 162), (174, 162), (175, 162), (810, 796)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2016/2016035126#art:1~2: suffix or variant
theorem art_repeat_2c87305dcb98 : RepeatDefect [(1, 1), (1, 14), (14, 17), (17, 17), (17, 24)]
    [(0, 1), (14, 14), (18, 17), (19, 17)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2016/2016035149#art:1~2: suffix or variant
theorem art_repeat_5e70cefae2cc : RepeatDefect [(1, 1), (1, 12), (12, 19)]
    [(0, 1), (12, 12)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2016/2016035163#art:1~2: suffix or variant
theorem art_repeat_fa80811b3307 : RepeatDefect [(1, 1), (1, 14), (14, 21)]
    [(0, 1), (14, 14)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2016/2016035225#art:20~2: suffix or variant
theorem art_repeat_fd8fef6a9182 : RepeatDefect [(1, 20), (20, 20), (20, 20), (20, 20), (20, 20), (20, 20), (20, 20), (20, 20), (20, 20), (20, 20), (20, 20), (20, 27)]
    [(19, 20), (20, 20), (21, 20), (22, 20), (23, 20), (24, 20), (25, 20), (26, 20), (27, 20), (28, 20), (29, 20)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2016/2016035293#art:5~2: suffix or variant
theorem art_repeat_29a283f5e3f3 : RepeatDefect [(1, 5), (5, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 8), (8, 8), (8, 10)]
    [(4, 5), (7, 7), (8, 7), (9, 7), (10, 7), (11, 7), (13, 8), (14, 8)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2016/2016035294#art:23~2: suffix or variant (+ 1 more)
theorem art_repeat_dd0fab92c455 : RepeatDefect [(1, 23), (23, 25)]
    [(22, 23)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2016/2016035330#art:19~2: suffix or variant
theorem art_repeat_e5730abc81db : RepeatDefect [(1, 19), (19, 19), (19, 19), (19, 19), (19, 19), (19, 19), (19, 19), (19, 19), (19, 32), (32, 32), (32, 32), (32, 32), (32, 35)]
    [(18, 19), (19, 19), (20, 19), (21, 19), (22, 19), (23, 19), (24, 19), (25, 19), (39, 32), (40, 32), (41, 32), (42, 32)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2016/2016035404#art:24~2: suffix or variant
theorem art_repeat_78e47129ada0 : RepeatDefect [(1, 24), (24, 28)]
    [(23, 24)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2016/2016035410#art:6~2: suffix or variant
theorem art_repeat_20069524e64a : RepeatDefect [(1, 6), (6, 11), (11, 13), (13, 21), (21, 24), (24, 27), (27, 27), (27, 27), (27, 28), (28, 30), (30, 30), (30, 30), (30, 30), (30, 30), (30, 30), (30, 32), (32, 32), (32, 32), (32, 32), (32, 32), (32, 49), (49, 49), (49, 49), (49, 49), (49, 78), (78, 84)]
    [(5, 6), (11, 11), (14, 13), (23, 21), (27, 24), (31, 27), (32, 27), (33, 27), (35, 28), (38, 30), (39, 30), (40, 30), (41, 30), (42, 30), (43, 30), (46, 32), (47, 32), (48, 32), (49, 32), (50, 32), (68, 49), (69, 49), (70, 49), (71, 49), (101, 78)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2016/2016035422#art:12~2: suffix or variant
theorem art_repeat_870535885e31 : RepeatDefect [(1, 12), (12, 14), (14, 14), (14, 26), (26, 26), (26, 26), (26, 52)]
    [(11, 12), (14, 14), (15, 14), (28, 26), (29, 26), (30, 26)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2016/2016035423#art:5~2: suffix or variant
theorem art_repeat_cb59031ae04b : RepeatDefect [(1, 5), (5, 5), (5, 5), (5, 5), (5, 36), (36, 44)]
    [(4, 5), (5, 5), (6, 5), (7, 5), (39, 36)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2016/2016035677#art:15~2: suffix or variant
theorem art_repeat_59967a905365 : RepeatDefect [(1, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 52), (52, 52), (52, 54)]
    [(14, 15), (15, 15), (16, 15), (17, 15), (18, 15), (19, 15), (57, 52), (58, 52)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2016/2016035680#art:1~2: suffix or variant
theorem art_repeat_f1b2311fb90d : RepeatDefect [(1, 1), (1, 7), (7, 7), (7, 25)]
    [(0, 1), (7, 7), (8, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2016/2016035752#art:4~2: suffix or variant
theorem art_repeat_1703c827830c : RepeatDefect [(1, 4), (4, 4), (4, 4), (4, 7), (7, 7), (7, 7), (7, 7), (7, 8), (8, 45)]
    [(3, 4), (4, 4), (5, 4), (9, 7), (10, 7), (11, 7), (12, 7), (14, 8)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2016/2016035791#art:9~2: suffix or variant
theorem art_repeat_05543f69404b : RepeatDefect [(1, 9), (9, 20)]
    [(8, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2016/2016035929#art:9~2: suffix or variant
theorem art_repeat_f2dcb39a0fc9 : RepeatDefect [(1, 9), (9, 9), (9, 17)]
    [(8, 9), (9, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2016/2016036032#art:18~2: suffix or variant
theorem art_repeat_89ab92bc3257 : RepeatDefect [(1, 18), (18, 28), (28, 38)]
    [(17, 18), (28, 28)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2016/2016036128#art:27~2: suffix or variant (+ 1 more)
theorem art_repeat_37ca879f72a5 : RepeatDefect [(1, 27), (27, 29)]
    [(26, 27)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2016/2016036142#art:8~2: suffix or variant
theorem art_repeat_7fe3ae87e20e : RepeatDefect [(1, 8), (8, 8), (8, 25), (25, 25), (25, 29), (29, 29), (29, 29), (29, 29), (29, 29), (29, 29), (29, 34)]
    [(7, 8), (8, 8), (26, 25), (27, 25), (32, 29), (33, 29), (34, 29), (35, 29), (36, 29), (37, 29)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2016/2016036144#art:6~2: suffix or variant
theorem art_repeat_882fe7c47979 : RepeatDefect [(1, 6), (6, 6), (6, 6), (6, 8), (8, 10), (10, 11), (11, 17)]
    [(5, 6), (6, 6), (7, 6), (10, 8), (13, 10), (15, 11)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2016/2016036148#art:9~2: suffix or variant
theorem art_repeat_d13f485b8c42 : RepeatDefect [(1, 9), (9, 26), (26, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 29)]
    [(8, 9), (26, 26), (28, 27), (29, 27), (30, 27), (31, 27), (32, 27)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2016/2016036222#art:10~2: suffix or variant
theorem art_repeat_875ca7b062e5 : RepeatDefect [(1, 10), (10, 37), (37, 40)]
    [(9, 10), (37, 37)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2016/2016036279#art:3~2: suffix or variant
theorem art_repeat_f243795a0afd : RepeatDefect [(1, 3), (3, 4), (4, 7), (7, 12), (12, 20)]
    [(2, 3), (4, 4), (8, 7), (14, 12)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2016/2016036303#art:21~2: suffix or variant
theorem art_repeat_d19ebd7c8d48 : RepeatDefect [(1, 21), (21, 26)]
    [(20, 21)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2016/2016036420#art:6~2: suffix or variant
theorem art_repeat_d8cda2d50d81 : RepeatDefect [(1, 6), (6, 10), (10, 12)]
    [(5, 6), (10, 10)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2016/2016036445#art:29~2: suffix or variant
theorem art_repeat_640c7aeac732 : RepeatDefect [(1, 29), (29, 35)]
    [(28, 29)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2016/2016036465#art:10~2: suffix or variant
theorem art_repeat_d07f979f0f0a : RepeatDefect [(1, 10), (10, 10), (10, 10), (10, 10), (10, 24)]
    [(9, 10), (10, 10), (11, 10), (12, 10)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2016/2016036495#art:26~2: suffix or variant
theorem art_repeat_14cd8345e15b : RepeatDefect [(1, 26), (26, 30)]
    [(25, 26)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2016/2016036541#art:14~2: suffix or variant
theorem art_repeat_89fe45ba0249 : RepeatDefect [(1, 14), (14, 21)]
    [(13, 14)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2016/2016036550#art:13~2: suffix or variant
theorem art_repeat_3e14acb47d94 : RepeatDefect [(1, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 15), (15, 15), (15, 15), (15, 15), (15, 20)]
    [(12, 13), (13, 13), (14, 13), (15, 13), (16, 13), (17, 13), (18, 13), (19, 13), (20, 13), (21, 13), (24, 15), (25, 15), (26, 15), (27, 15)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2016/2016036553#art:5~2: suffix or variant
theorem art_repeat_414ebb80ca41 : RepeatDefect [(1, 5), (5, 7), (7, 18), (18, 18), (18, 18), (18, 18), (18, 18), (18, 18), (18, 18), (18, 18), (18, 25), (25, 37)]
    [(4, 5), (7, 7), (19, 18), (20, 18), (21, 18), (22, 18), (23, 18), (24, 18), (25, 18), (26, 18), (34, 25)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2016/2017010315#art:3~2: suffix or variant
theorem art_repeat_ddf75b9f1ba2 : RepeatDefect [(1, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 5), (5, 10)]
    [(2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (7, 3), (8, 3), (9, 3), (12, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2016/2017030070#art:20~2: suffix or variant
theorem art_repeat_2b9f92e8b280 : RepeatDefect [(1, 20), (20, 21)]
    [(19, 20)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2017010995#art:6~2: suffix or variant
theorem art_repeat_06ef41d02265 : RepeatDefect [(1, 6), (6, 26)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2017011334#art:7~2: suffix or variant
theorem art_repeat_4a540049e527 : RepeatDefect [(1, 7), (7, 27)]
    [(6, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2017011585#art:1~2: suffix or variant
theorem art_repeat_ede265ba1899 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 31), (31, 37), (37, 39), (39, 57), (57, 57), (57, 57), (57, 63), (63, 78), (78, 111)]
    [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (36, 31), (43, 37), (46, 39), (65, 57), (66, 57), (67, 57), (74, 63), (90, 78)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2017011811#art:18~2: suffix or variant
theorem art_repeat_20648aa3e103 : RepeatDefect [(1, 18), (18, 19), (19, 19), (19, 29), (29, 37), (37, 37), (37, 37), (37, 37), (37, 43), (43, 45), (45, 45), (45, 45), (45, 45), (45, 45), (45, 45), (45, 45), (45, 45), (45, 45), (45, 45), (45, 45), (45, 45), (45, 45), (45, 45), (45, 45), (45, 45), (45, 45), (45, 45), (45, 45), (45, 45), (45, 45), (45, 45), (45, 45), (45, 45), (45, 45), (45, 45), (45, 45), (45, 45), (45, 45), (45, 45), (45, 45), (45, 45), (45, 45), (45, 45), (45, 46), (46, 46), (46, 46), (46, 49), (49, 54), (54, 54), (54, 54), (54, 68), (68, 80), (80, 99), (99, 99), (99, 99), (99, 99), (99, 99), (99, 100)]
    [(17, 18), (19, 19), (20, 19), (31, 29), (40, 37), (41, 37), (42, 37), (43, 37), (50, 43), (53, 45), (54, 45), (55, 45), (56, 45), (57, 45), (58, 45), (59, 45), (60, 45), (61, 45), (62, 45), (63, 45), (64, 45), (65, 45), (66, 45), (67, 45), (68, 45), (69, 45), (70, 45), (71, 45), (72, 45), (73, 45), (74, 45), (75, 45), (76, 45), (77, 45), (78, 45), (79, 45), (80, 45), (81, 45), (82, 45), (83, 45), (84, 45), (85, 45), (86, 45), (88, 46), (89, 46), (90, 46), (94, 49), (100, 54), (101, 54), (102, 54), (117, 68), (130, 80), (150, 99), (151, 99), (152, 99), (153, 99), (154, 99)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2017012197#art:9~2: suffix or variant
theorem art_repeat_f32e312fc59f : RepeatDefect [(1, 9), (9, 12), (12, 12), (12, 12), (12, 16)]
    [(8, 9), (12, 12), (13, 12), (14, 12)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2017012267#art:1~2: suffix or variant (+ 1 more)
theorem art_repeat_06b839829005 : RepeatDefect [(1, 1), (1, 9), (9, 26)]
    [(0, 1), (9, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2017012269#art:1~2: suffix or variant (+ 3 more)
theorem art_repeat_7deb5f8b9410 : RepeatDefect [(1, 1), (1, 18)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2017012309#art:33~2: suffix or variant
theorem art_repeat_4e1ef68e8215 : RepeatDefect [(1, 33), (33, 33), (33, 43)]
    [(32, 33), (33, 33)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2017012762#art:12~2: suffix or variant
theorem art_repeat_9fb0b008342e : RepeatDefect [(1, 12), (12, 12), (12, 14), (14, 14), (14, 14), (14, 14), (14, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 19)]
    [(11, 12), (12, 12), (15, 14), (16, 14), (17, 14), (18, 14), (20, 15), (21, 15), (22, 15), (23, 15), (24, 15), (25, 15), (26, 15), (27, 15), (28, 15), (29, 15), (30, 15), (31, 15), (32, 15), (33, 15), (34, 15), (35, 15), (36, 15), (37, 15), (38, 15), (39, 15), (40, 15), (41, 15), (42, 15), (43, 15), (44, 15), (45, 15), (46, 15), (47, 15), (48, 15), (49, 15), (50, 15), (51, 15), (52, 15), (53, 15), (54, 15)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2017012847#art:19~2: suffix or variant
theorem art_repeat_49bdeca7adef : RepeatDefect [(1, 19), (19, 19), (19, 19), (19, 21), (21, 21), (21, 26), (26, 26), (26, 30), (30, 30), (30, 30), (30, 34)]
    [(18, 19), (19, 19), (20, 19), (23, 21), (24, 21), (30, 26), (31, 26), (36, 30), (37, 30), (38, 30)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2017020368#art:11~2: suffix or variant
theorem art_repeat_5ef9548b0f13 : RepeatDefect [(1, 11), (11, 11), (11, 16), (16, 22)]
    [(10, 11), (11, 11), (17, 16)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2017020393#art:6~2: suffix or variant
theorem art_repeat_0c29b2e6703c : RepeatDefect [(1, 6), (6, 42)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2017020476#art:19~2: suffix or variant
theorem art_repeat_2634ba58bf03 : RepeatDefect [(1, 19), (19, 23)]
    [(18, 19)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2017020590#art:4~2: suffix or variant
theorem art_repeat_ec71e88588c6 : RepeatDefect [(1, 4), (4, 37), (37, 40)]
    [(3, 4), (37, 37)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2017030262#art:2~2: suffix or variant
theorem art_repeat_84aaa4fba1ab : RepeatDefect [(1, 2), (2, 5), (5, 25), (25, 25), (25, 25), (25, 25), (25, 25), (25, 25), (25, 25), (25, 25), (25, 25), (25, 25), (25, 52)]
    [(1, 2), (5, 5), (26, 25), (27, 25), (28, 25), (29, 25), (30, 25), (31, 25), (32, 25), (33, 25), (34, 25), (35, 25)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2017030445#art:2~2: suffix or variant (+ 2 more)
theorem art_repeat_33af69c5b495 : RepeatDefect [(1, 2), (2, 28)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2017031043#art:3~2: suffix or variant
theorem art_repeat_313dd3ec2940 : RepeatDefect [(1, 3), (3, 6), (6, 6), (6, 9), (9, 17), (17, 21)]
    [(2, 3), (6, 6), (7, 6), (11, 9), (20, 17)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2017031373#art:11~2: suffix or variant
theorem art_repeat_369a05602375 : RepeatDefect [(1, 11), (11, 21), (21, 61)]
    [(10, 11), (21, 21)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2017031565#art:4~2: suffix or variant
theorem art_repeat_15afdbc09e0f : RepeatDefect [(1, 4), (4, 4), (4, 25)]
    [(3, 4), (4, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2017031838#art:16~2: suffix or variant
theorem art_repeat_18c82f7d9987 : RepeatDefect [(1, 16), (16, 26), (26, 26), (26, 26), (26, 26), (26, 47), (47, 56)]
    [(15, 16), (26, 26), (27, 26), (28, 26), (29, 26), (51, 47)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2017032083#art:7~2: suffix or variant
theorem art_repeat_c104316bc266 : RepeatDefect [(1, 7), (7, 16), (16, 22), (22, 22), (22, 24), (24, 26), (26, 27)]
    [(6, 7), (16, 16), (23, 22), (24, 22), (27, 24), (30, 26)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2017040188#art:8~2: suffix or variant
theorem art_repeat_fe7bb42230d2 : RepeatDefect [(1, 8), (8, 9), (9, 12), (12, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 19), (19, 20), (20, 24), (24, 24), (24, 24), (24, 27), (27, 31), (31, 32), (32, 32), (32, 32), (32, 34), (34, 42)]
    [(7, 8), (9, 9), (13, 12), (16, 14), (17, 14), (18, 14), (19, 14), (20, 14), (21, 14), (22, 14), (23, 14), (29, 19), (31, 20), (36, 24), (37, 24), (38, 24), (42, 27), (47, 31), (49, 32), (50, 32), (51, 32), (54, 34)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2017040191#art:6~2: suffix or variant
theorem art_repeat_8fc445540d4d : RepeatDefect [(1, 6), (6, 10), (10, 38)]
    [(5, 6), (10, 10)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2017040388#art:4~2: suffix or variant
theorem art_repeat_ff1eefdafd0c : RepeatDefect [(1, 4), (4, 16), (16, 30)]
    [(3, 4), (16, 16)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2017040466#art:6~2: suffix or variant
theorem art_repeat_fdbc0713d98b : RepeatDefect [(1, 6), (6, 13), (13, 13), (13, 20), (20, 20), (20, 20), (20, 20), (20, 20), (20, 20), (20, 20), (20, 22)]
    [(5, 6), (13, 13), (14, 13), (22, 20), (23, 20), (24, 20), (25, 20), (26, 20), (27, 20), (28, 20)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2017040672#art:28~2: suffix or variant
theorem art_repeat_ddeb2eee3106 : RepeatDefect [(1, 28), (28, 34)]
    [(27, 28)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2017040791#art:21~2: suffix or variant
theorem art_repeat_32640d2dd6be : RepeatDefect [(1, 21), (21, 28)]
    [(20, 21)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2017203188#art:28~2: suffix or variant
theorem art_repeat_546cba8c59ae : RepeatDefect [(1, 28), (28, 28), (28, 28), (28, 28), (28, 30), (30, 35)]
    [(27, 28), (28, 28), (29, 28), (30, 28), (33, 30)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2018010067#art:1~2: suffix or variant
theorem art_repeat_a064c49452d0 : RepeatDefect [(1, 1), (1, 57)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2018010262#art:6~2: suffix or variant
theorem art_repeat_c265f34c381c : RepeatDefect [(1, 6), (6, 45)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2018030038#art:57~2: suffix or variant
theorem art_repeat_6ef5966df0f6 : RepeatDefect [(1, 57), (57, 61)]
    [(56, 57)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2018030195#art:3~2: suffix or variant
theorem art_repeat_8dceca0875d2 : RepeatDefect [(1, 3), (3, 8), (8, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 17)]
    [(2, 3), (8, 8), (16, 15), (17, 15), (18, 15), (19, 15), (20, 15), (21, 15), (22, 15), (23, 15), (24, 15), (25, 15), (26, 15), (27, 15), (28, 15), (29, 15)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2018/2018011042#art:2~2: suffix or variant
theorem art_repeat_9046ab6c46f2 : RepeatDefect [(1, 2), (2, 52)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2018/2018011208#art:3~2: suffix or variant
theorem art_repeat_30186ff02340 : RepeatDefect [(1, 3), (3, 3), (3, 20)]
    [(2, 3), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2018/2018012072#art:115~2: suffix or variant
theorem art_repeat_9c9de0064529 : RepeatDefect [(1, 115), (115, 168)]
    [(114, 115)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2018/2018012404#art:2~2: suffix or variant
theorem art_repeat_cb876ea27a67 : RepeatDefect [(1, 2), (2, 2), (2, 4)]
    [(1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2018/2018013016#art:24~2: suffix or variant
theorem art_repeat_b05cb306c968 : RepeatDefect [(1, 24), (24, 28), (28, 32)]
    [(23, 24), (28, 28)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2018/2018013293#art:1~2: suffix or variant
theorem art_repeat_01b714303b5a : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 48)]
    [(0, 1), (1, 1), (2, 1)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2018/2018013430#art:9~2: suffix or variant (+ 1 more)
theorem art_repeat_7cdcbc8f70d9 : RepeatDefect [(1, 9), (9, 18)]
    [(8, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2018/2018013865#art:2~2: suffix or variant
theorem art_repeat_e3caf0242454 : RepeatDefect [(1, 2), (2, 3), (3, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 34)]
    [(1, 2), (3, 3), (5, 4), (6, 4), (7, 4), (8, 4), (9, 4), (10, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2018/2018014312#art:10~2: suffix or variant
theorem art_repeat_fcc3fb639411 : RepeatDefect [(1, 10), (10, 37)]
    [(9, 10)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2018/2018014824#art:19~2: suffix or variant
theorem art_repeat_ea7f2d7b3ecd : RepeatDefect [(1, 19), (19, 32), (32, 36), (36, 41), (41, 47), (47, 53), (53, 57)]
    [(18, 19), (32, 32), (37, 36), (43, 41), (50, 47), (57, 53)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2018/2018015432#art:21~2: suffix or variant
theorem art_repeat_9b31225015dd : RepeatDefect [(1, 21), (21, 24), (24, 79), (79, 79), (79, 79), (79, 81), (81, 86)]
    [(20, 21), (24, 24), (80, 79), (81, 79), (82, 79), (85, 81)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2018/2018015480#art:15~2: suffix or variant
theorem art_repeat_78ec61ab5590 : RepeatDefect [(1, 15), (15, 20), (20, 23), (23, 32), (32, 54)]
    [(14, 15), (20, 20), (24, 23), (34, 32)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2018/2018030624#art:49~2: suffix or variant
theorem art_repeat_e77b58dfbf1a : RepeatDefect [(1, 49), (49, 49), (49, 49), (49, 49), (49, 49), (49, 49), (49, 49), (49, 49), (49, 49), (49, 49), (49, 49), (49, 49), (49, 49), (49, 49), (49, 49), (49, 51), (51, 54)]
    [(48, 49), (49, 49), (50, 49), (51, 49), (52, 49), (53, 49), (54, 49), (55, 49), (56, 49), (57, 49), (58, 49), (59, 49), (60, 49), (61, 49), (62, 49), (65, 51)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2018/2018030821#art:17~2: suffix or variant
theorem art_repeat_1db3acc4e971 : RepeatDefect [(1, 17), (17, 34), (34, 44)]
    [(16, 17), (34, 34)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2018/2018030894#art:3~2: suffix or variant
theorem art_repeat_f415e0be6013 : RepeatDefect [(1, 3), (3, 3), (3, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 11)]
    [(2, 3), (3, 3), (10, 9), (11, 9), (12, 9), (13, 9), (14, 9), (15, 9), (16, 9), (17, 9), (18, 9), (19, 9), (20, 9), (21, 9), (22, 9), (23, 9), (24, 9), (25, 9), (26, 9), (27, 9), (28, 9), (29, 9), (30, 9), (31, 9), (32, 9), (33, 9), (34, 9), (35, 9), (36, 9), (37, 9), (38, 9), (39, 9), (40, 9), (41, 9), (42, 9), (43, 9), (44, 9), (45, 9), (46, 9), (47, 9), (48, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2018/2018030976#art:11~2: suffix or variant
theorem art_repeat_c9de5ba0a871 : RepeatDefect [(1, 11), (11, 11), (11, 11), (11, 11), (11, 19), (19, 19), (19, 19), (19, 19), (19, 21)]
    [(10, 11), (11, 11), (12, 11), (13, 11), (22, 19), (23, 19), (24, 19), (25, 19)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2018/2018031748#art:3~2: suffix or variant
theorem art_repeat_384a5a528074 : RepeatDefect [(1, 3), (3, 3), (3, 22)]
    [(2, 3), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2018/2018032180#art:15~2: suffix or variant
theorem art_repeat_aaf3c3381849 : RepeatDefect [(1, 15), (15, 55), (55, 55), (55, 55), (55, 55), (55, 55), (55, 55), (55, 55), (55, 55), (55, 55), (55, 55), (55, 55), (55, 55), (55, 55), (55, 58)]
    [(14, 15), (55, 55), (56, 55), (57, 55), (58, 55), (59, 55), (60, 55), (61, 55), (62, 55), (63, 55), (64, 55), (65, 55), (66, 55), (67, 55)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2018/2018032484#art:56~2: suffix or variant
theorem art_repeat_011af2215795 : RepeatDefect [(1, 56), (56, 56), (56, 102)]
    [(55, 56), (56, 56)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2018/2018032546#art:1~2: suffix or variant
theorem art_repeat_5e4532573978 : RepeatDefect [(1, 1), (1, 42), (42, 42), (42, 92), (92, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 111), (111, 113), (113, 133), (133, 134), (134, 134), (134, 137), (137, 137), (137, 144), (144, 146), (146, 193), (193, 193), (193, 193), (193, 193), (193, 212), (212, 212), (212, 212), (212, 212), (212, 225), (225, 231), (231, 231), (231, 231), (231, 231), (231, 349), (349, 349), (349, 353), (353, 358), (358, 358), (358, 358), (358, 358), (358, 358), (358, 358), (358, 358), (358, 358), (358, 358), (358, 358), (358, 358), (358, 358), (358, 358), (358, 358), (358, 358), (358, 358), (358, 358), (358, 381), (381, 415), (415, 437), (437, 451), (451, 454), (454, 455), (455, 456), (456, 456), (456, 457), (457, 473), (473, 504), (504, 504), (504, 504), (504, 504), (504, 504), (504, 505), (505, 506), (506, 509), (509, 509), (509, 510), (510, 526), (526, 527), (527, 530), (530, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 534), (534, 635), (635, 641), (641, 641), (641, 656), (656, 661), (661, 662), (662, 662), (662, 662), (662, 662), (662, 662), (662, 662), (662, 662), (662, 662), (662, 663), (663, 663), (663, 663), (663, 663), (663, 663), (663, 663), (663, 663), (663, 663), (663, 663), (663, 663), (663, 663), (663, 667), (667, 667), (667, 669)]
    [(0, 1), (42, 42), (43, 42), (94, 92), (114, 111), (115, 111), (116, 111), (117, 111), (118, 111), (119, 111), (120, 111), (121, 111), (122, 111), (123, 111), (124, 111), (125, 111), (126, 111), (127, 111), (128, 111), (129, 111), (130, 111), (131, 111), (132, 111), (133, 111), (134, 111), (135, 111), (136, 111), (137, 111), (138, 111), (139, 111), (140, 111), (141, 111), (142, 111), (143, 111), (144, 111), (145, 111), (146, 111), (147, 111), (148, 111), (149, 111), (150, 111), (151, 111), (152, 111), (153, 111), (154, 111), (155, 111), (156, 111), (157, 111), (158, 111), (159, 111), (160, 111), (161, 111), (162, 111), (163, 111), (164, 111), (165, 111), (166, 111), (167, 111), (168, 111), (171, 113), (192, 133), (194, 134), (195, 134), (199, 137), (200, 137), (208, 144), (211, 146), (259, 193), (260, 193), (261, 193), (262, 193), (282, 212), (283, 212), (284, 212), (285, 212), (299, 225), (306, 231), (307, 231), (308, 231), (309, 231), (428, 349), (429, 349), (434, 353), (440, 358), (441, 358), (442, 358), (443, 358), (444, 358), (445, 358), (446, 358), (447, 358), (448, 358), (449, 358), (450, 358), (451, 358), (452, 358), (453, 358), (454, 358), (455, 358), (456, 358), (480, 381), (515, 415), (538, 437), (553, 451), (557, 454), (559, 455), (561, 456), (562, 456), (564, 457), (581, 473), (613, 504), (614, 504), (615, 504), (616, 504), (617, 504), (619, 505), (621, 506), (625, 509), (626, 509), (628, 510), (645, 526), (647, 527), (651, 530), (656, 534), (657, 534), (658, 534), (659, 534), (660, 534), (661, 534), (662, 534), (663, 534), (664, 534), (665, 534), (666, 534), (667, 534), (668, 534), (669, 534), (670, 534), (671, 534), (672, 534), (673, 534), (674, 534), (675, 534), (676, 534), (677, 534), (678, 534), (679, 534), (680, 534), (681, 534), (682, 534), (683, 534), (684, 534), (685, 534), (686, 534), (687, 534), (688, 534), (689, 534), (690, 534), (691, 534), (692, 534), (693, 534), (694, 534), (695, 534), (696, 534), (697, 534), (698, 534), (699, 534), (700, 534), (701, 534), (702, 534), (703, 534), (704, 534), (705, 534), (706, 534), (707, 534), (708, 534), (709, 534), (710, 534), (711, 534), (712, 534), (713, 534), (714, 534), (715, 534), (716, 534), (717, 534), (718, 534), (719, 534), (720, 534), (721, 534), (722, 534), (723, 534), (724, 534), (725, 534), (726, 534), (727, 534), (728, 534), (729, 534), (730, 534), (731, 534), (732, 534), (733, 534), (734, 534), (735, 534), (736, 534), (737, 534), (738, 534), (739, 534), (740, 534), (741, 534), (742, 534), (743, 534), (744, 534), (745, 534), (746, 534), (747, 534), (748, 534), (749, 534), (750, 534), (751, 534), (752, 534), (753, 534), (754, 534), (755, 534), (756, 534), (757, 534), (758, 534), (759, 534), (760, 534), (761, 534), (762, 534), (763, 534), (764, 534), (765, 534), (766, 534), (767, 534), (768, 534), (769, 534), (770, 534), (771, 534), (772, 534), (773, 534), (774, 534), (775, 534), (776, 534), (777, 534), (778, 534), (779, 534), (780, 534), (781, 534), (782, 534), (783, 534), (784, 534), (785, 534), (786, 534), (787, 534), (788, 534), (789, 534), (790, 534), (791, 534), (792, 534), (793, 534), (794, 534), (795, 534), (796, 534), (797, 534), (798, 534), (799, 534), (800, 534), (801, 534), (802, 534), (803, 534), (804, 534), (805, 534), (806, 534), (807, 534), (808, 534), (809, 534), (810, 534), (811, 534), (812, 534), (813, 534), (814, 534), (815, 534), (816, 534), (817, 534), (818, 534), (819, 534), (820, 534), (821, 534), (822, 534), (823, 534), (824, 534), (825, 534), (826, 534), (827, 534), (828, 534), (829, 534), (830, 534), (831, 534), (832, 534), (833, 534), (834, 534), (835, 534), (836, 534), (837, 534), (838, 534), (839, 534), (840, 534), (841, 534), (842, 534), (843, 534), (844, 534), (845, 534), (846, 534), (847, 534), (848, 534), (849, 534), (850, 534), (851, 534), (852, 534), (853, 534), (854, 534), (855, 534), (856, 534), (857, 534), (858, 534), (859, 534), (860, 534), (861, 534), (862, 534), (863, 534), (864, 534), (865, 534), (866, 534), (867, 534), (868, 534), (869, 534), (870, 534), (871, 534), (872, 534), (873, 534), (874, 534), (875, 534), (876, 534), (877, 534), (878, 534), (879, 534), (880, 534), (881, 534), (882, 534), (883, 534), (884, 534), (885, 534), (886, 534), (887, 534), (888, 534), (889, 534), (890, 534), (891, 534), (892, 534), (893, 534), (894, 534), (895, 534), (896, 534), (897, 534), (898, 534), (899, 534), (900, 534), (901, 534), (902, 534), (903, 534), (904, 534), (905, 534), (906, 534), (907, 534), (908, 534), (909, 534), (910, 534), (911, 534), (912, 534), (913, 534), (914, 534), (915, 534), (916, 534), (917, 534), (918, 534), (919, 534), (920, 534), (921, 534), (922, 534), (923, 534), (924, 534), (925, 534), (926, 534), (927, 534), (928, 534), (929, 534), (930, 534), (931, 534), (932, 534), (933, 534), (934, 534), (935, 534), (1037, 635), (1044, 641), (1045, 641), (1061, 656), (1067, 661), (1069, 662), (1070, 662), (1071, 662), (1072, 662), (1073, 662), (1074, 662), (1075, 662), (1076, 662), (1078, 663), (1079, 663), (1080, 663), (1081, 663), (1082, 663), (1083, 663), (1084, 663), (1085, 663), (1086, 663), (1087, 663), (1088, 663), (1093, 667), (1094, 667)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2018/2018040434#art:35~2: suffix or variant
theorem art_repeat_7cc8aa53e91c : RepeatDefect [(1, 35), (35, 35), (35, 35), (35, 35), (35, 40), (40, 40), (40, 40), (40, 46), (46, 54), (54, 68)]
    [(34, 35), (35, 35), (36, 35), (37, 35), (43, 40), (44, 40), (45, 40), (52, 46), (61, 54)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2018/2018040616#art:7~2: suffix or variant
theorem art_repeat_67805da0e8e6 : RepeatDefect [(1, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 16)]
    [(6, 7), (7, 7), (8, 7), (9, 7), (10, 7), (11, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2018/2018040644#art:9~2: suffix or variant
theorem art_repeat_d8366947a7c9 : RepeatDefect [(1, 9), (9, 10), (10, 12)]
    [(8, 9), (10, 10)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2018/2018040745#art:9~2: suffix or variant
theorem art_repeat_8580061fd53a : RepeatDefect [(1, 9), (9, 18), (18, 20)]
    [(8, 9), (18, 18)] := repeatDefect _ _ (by decide +kernel)
-- arrete/brussels-capital/2015/2015031734#art:9~2: amending text (+ 1 more, 1 read wrongly)
theorem art_repeat_48274837b6fa : RepeatDefect [(1, 9), (9, 10)]
    [(8, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2018/2019010525#art:6~2: suffix or variant
theorem art_repeat_1768d4fd8b96 : RepeatDefect [(1, 6), (6, 17), (17, 19)]
    [(5, 6), (17, 17)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2018/2019010609#art:2~2: suffix or variant
theorem art_repeat_bb66bb3d9d92 : RepeatDefect [(1, 2), (2, 2), (2, 2), (2, 21), (21, 22), (22, 22), (22, 31), (31, 48)]
    [(1, 2), (2, 2), (3, 2), (23, 21), (25, 22), (26, 22), (36, 31)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2018/2019030025#art:2~2: suffix or variant
theorem art_repeat_d30a79cebcbd : RepeatDefect [(1, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 10)]
    [(1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2), (14, 8), (15, 8), (16, 8), (17, 8), (18, 8), (19, 8), (20, 8), (21, 8), (22, 8), (23, 8), (24, 8), (25, 8), (26, 8), (27, 8), (28, 8), (29, 8), (30, 8), (31, 8), (32, 8), (33, 8)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2018/2019030061#art:1~2: suffix or variant
theorem art_repeat_f2761ac2e502 : RepeatDefect [(1, 1), (1, 64), (64, 88), (88, 88), (88, 193), (193, 242), (242, 249), (249, 252), (252, 252), (252, 257), (257, 261), (261, 311), (311, 311), (311, 380)]
    [(0, 1), (64, 64), (89, 88), (90, 88), (196, 193), (246, 242), (254, 249), (258, 252), (259, 252), (265, 257), (270, 261), (321, 311), (322, 311)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2018/2019030090#art:50~2: suffix or variant
theorem art_repeat_d9b0dc118381 : RepeatDefect [(1, 50), (50, 68), (68, 68), (68, 68), (68, 68), (68, 68), (68, 68), (68, 68), (68, 68), (68, 68), (68, 68), (68, 74), (74, 74), (74, 74), (74, 74), (74, 88), (88, 93), (93, 102)]
    [(49, 50), (68, 68), (69, 68), (70, 68), (71, 68), (72, 68), (73, 68), (74, 68), (75, 68), (76, 68), (77, 68), (84, 74), (85, 74), (86, 74), (87, 74), (102, 88), (108, 93)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2019/2019011245#art:3~2: suffix or variant
theorem art_repeat_18e370e30528 : RepeatDefect [(1, 3), (3, 20)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2019/2019014856#art:60~2: amending text
theorem art_repeat_f7408b90f994 : RepeatDefect [(1, 60), (60, 61), (61, 71)]
    [(59, 60), (61, 61)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2019/2019030608#art:5~2: suffix or variant
theorem art_repeat_fcacb5223e6f : RepeatDefect [(1, 5), (5, 20)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2019/2019040498#art:39~2: suffix or variant
theorem art_repeat_c8345301b324 : RepeatDefect [(1, 39), (39, 43)]
    [(38, 39)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2019/2019041469#art:77~2: suffix or variant
theorem art_repeat_441b01a6885e : RepeatDefect [(1, 77), (77, 142)]
    [(76, 77)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2019/2019041563#art:3~2: versions
theorem art_repeat_d140018c3f0b : RepeatDefect [(1, 3), (3, 5), (5, 6), (6, 13)]
    [(2, 3), (5, 5), (7, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2020/2020015948#art:6~2: versions
theorem art_repeat_cc0e6ec81676 : RepeatDefect [(1, 6), (6, 8), (8, 9), (9, 18)]
    [(5, 6), (8, 8), (10, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2020/2020016219#art:9~2: suffix or variant (+ 1 more)
theorem art_repeat_ef1863aa010a : RepeatDefect [(1, 9), (9, 11)]
    [(8, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2020/2020016225#art:5~2: suffix or variant
theorem art_repeat_103ad0f1e712 : RepeatDefect [(1, 5), (5, 9), (9, 21), (21, 33), (33, 33), (33, 33), (33, 35)]
    [(4, 5), (9, 9), (22, 21), (35, 33), (36, 33), (37, 33)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2020/2020030389#art:2~2: suffix or variant
theorem art_repeat_548839dd5381 : RepeatDefect [(1, 2), (2, 2), (2, 7), (7, 7), (7, 8), (8, 8), (8, 8), (8, 10), (10, 10), (10, 10), (10, 10), (10, 11), (11, 11), (11, 13), (13, 13), (13, 14), (14, 14), (14, 14), (14, 36), (36, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 41)]
    [(1, 2), (2, 2), (8, 7), (9, 7), (11, 8), (12, 8), (13, 8), (16, 10), (17, 10), (18, 10), (19, 10), (21, 11), (22, 11), (25, 13), (26, 13), (28, 14), (29, 14), (30, 14), (53, 36), (58, 40), (59, 40), (60, 40), (61, 40), (62, 40), (63, 40), (64, 40)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2020/2020041013#art:18~2: suffix or variant
theorem art_repeat_323305a20c52 : RepeatDefect [(1, 18), (18, 28)]
    [(17, 18)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2020/2020041041#art:5~2: suffix or variant
theorem art_repeat_ce2f2ea91535 : RepeatDefect [(1, 5), (5, 8), (8, 11), (11, 26)]
    [(4, 5), (8, 8), (12, 11)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2020/2020041826#art:7~2: suffix or variant
theorem art_repeat_af0369f65bcc : RepeatDefect [(1, 7), (7, 7), (7, 8)]
    [(6, 7), (7, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2020/2020041828#art:7~2: suffix or variant (+ 1 more)
theorem art_repeat_139ad991b527 : RepeatDefect [(1, 7), (7, 8)]
    [(6, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2020/2020043577#art:19~2: suffix or variant, versions
theorem art_repeat_f82384a945eb : RepeatDefect [(1, 19), (19, 21), (21, 22), (22, 27)]
    [(18, 19), (21, 21), (23, 22)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2020/2020044570#art:8~2: suffix or variant (+ 2 more)
theorem art_repeat_943a4305660c : RepeatDefect [(1, 8), (8, 13)]
    [(7, 8)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2020/2021041515#art:19~2: suffix or variant
theorem art_repeat_7c925e8cf093 : RepeatDefect [(1, 19), (19, 28)]
    [(18, 19)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2021/2021020411#art:7~2: suffix or variant
theorem art_repeat_333948a74430 : RepeatDefect [(1, 7), (7, 8), (8, 14), (14, 29), (29, 39)]
    [(6, 7), (8, 8), (15, 14), (31, 29)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2021/2021021278#art:2~2: suffix or variant
theorem art_repeat_37cdb61612da : RepeatDefect [(1, 2), (2, 4), (4, 5), (5, 9)]
    [(1, 2), (4, 4), (6, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2021/2021030387#art:21~2: suffix or variant
theorem art_repeat_11e0bf2cf6f4 : RepeatDefect [(1, 21), (21, 23), (23, 29)]
    [(20, 21), (23, 23)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2021/2021032120#art:26~2: suffix or variant
theorem art_repeat_474664367fbe : RepeatDefect [(1, 26), (26, 28)]
    [(25, 26)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2021/2021032358#art:2~2: suffix or variant
theorem art_repeat_fdd116a97ca4 : RepeatDefect [(1, 2), (2, 2), (2, 10), (10, 10), (10, 10), (10, 10), (10, 10), (10, 10), (10, 10), (10, 10), (10, 16), (16, 16), (16, 19)]
    [(1, 2), (2, 2), (11, 10), (12, 10), (13, 10), (14, 10), (15, 10), (16, 10), (17, 10), (18, 10), (25, 16), (26, 16)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2021/2021033033#art:76~2: suffix or variant
theorem art_repeat_fde88cee4fe2 : RepeatDefect [(1, 76), (76, 85)]
    [(75, 76)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2021/2021034174#art:42~2: suffix or variant
theorem art_repeat_abb471211cf9 : RepeatDefect [(1, 42), (42, 42), (42, 42), (42, 42), (42, 86), (86, 87)]
    [(41, 42), (42, 42), (43, 42), (44, 42), (89, 86)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2021/2021040537#art:2~2: suffix or variant (+ 19 more)
theorem art_repeat_ef32ef3b7108 : RepeatDefect [(1, 2), (2, 8)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2021/2021041605#art:17~2: suffix or variant
theorem art_repeat_511adefbfbc7 : RepeatDefect [(1, 17), (17, 18)]
    [(16, 17)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2021/2021042058#art:4~2: suffix or variant (+ 3 more)
theorem art_repeat_11bf9cef87b4 : RepeatDefect [(1, 4), (4, 10)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2021/2021042346#art:26~2: suffix or variant
theorem art_repeat_55b60d3d68c0 : RepeatDefect [(1, 26), (26, 26), (26, 26), (26, 26), (26, 45)]
    [(25, 26), (26, 26), (27, 26), (28, 26)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2021/2021043003#art:38~2: suffix or variant
theorem art_repeat_454159f48d6c : RepeatDefect [(1, 38), (38, 53), (53, 62)]
    [(37, 38), (53, 53)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2021/2022020100#art:1~2: suffix or variant
theorem art_repeat_67916acab0f3 : RepeatDefect [(1, 1), (1, 24)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2021/2022030772#art:66~2: suffix or variant
theorem art_repeat_d1a70d757900 : RepeatDefect [(1, 66), (66, 72)]
    [(65, 66)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2021/2022040494#art:236~2: suffix or variant
theorem art_repeat_64bd9b03912c : RepeatDefect [(1, 236), (236, 236), (236, 236), (236, 242), (242, 254)]
    [(235, 236), (236, 236), (237, 236), (244, 242)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2022/2022015271#art:2~2: suffix or variant
theorem art_repeat_44619c1b443c : RepeatDefect [(1, 2), (2, 2), (2, 15)]
    [(1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2022/2022020665#art:5~2: suffix or variant
theorem art_repeat_49ab3d3a23fa : RepeatDefect [(1, 5), (5, 41), (41, 44), (44, 51)]
    [(4, 5), (41, 41), (45, 44)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2022/2022020740#art:1~2: suffix or variant
theorem art_repeat_0b1823023487 : RepeatDefect [(1, 1), (1, 4), (4, 4), (4, 4), (4, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 23)]
    [(0, 1), (4, 4), (5, 4), (6, 4), (10, 7), (11, 7), (12, 7), (13, 7), (14, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2022/2022020988#art:2~2: suffix or variant
theorem art_repeat_2d752be8468f : RepeatDefect [(1, 2), (2, 50)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2022/2022030522#art:16~2: suffix or variant
theorem art_repeat_39a60f966aca : RepeatDefect [(1, 16), (16, 16), (16, 18)]
    [(15, 16), (16, 16)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2022/2022030707#art:6~2: suffix or variant
theorem art_repeat_85bc4cfdd3e5 : RepeatDefect [(1, 6), (6, 6), (6, 6), (6, 6), (6, 9)]
    [(5, 6), (6, 6), (7, 6), (8, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2022/2022031547#art:11~2: suffix or variant
theorem art_repeat_ad894d4ed9f9 : RepeatDefect [(1, 11), (11, 15)]
    [(10, 11)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2022/2022032230#art:19~2: suffix or variant
theorem art_repeat_7ad8f3469dfb : RepeatDefect [(1, 19), (19, 27)]
    [(18, 19)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2022/2022032636#art:32~2: suffix or variant
theorem art_repeat_1d25599bcecd : RepeatDefect [(1, 32), (32, 60)]
    [(31, 32)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2022/2022033806#art:1~2: suffix or variant
theorem art_repeat_e366ac729889 : RepeatDefect [(1, 1), (1, 1), (1, 15)]
    [(0, 1), (1, 1)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2022/2022041595#art:5~2: suffix or variant
theorem art_repeat_0daf586a009c : RepeatDefect [(1, 5), (5, 5), (5, 12), (12, 13), (13, 14)]
    [(4, 5), (5, 5), (13, 12), (15, 13)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2022/2023015095#art:11~2: suffix or variant
theorem art_repeat_c6f42c62707f : RepeatDefect [(1, 11), (11, 25)]
    [(10, 11)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2023/2023020026#art:20~2: suffix or variant
theorem art_repeat_c2cca1c704e6 : RepeatDefect [(1, 20), (20, 20), (20, 37)]
    [(19, 20), (20, 20)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2023/2023020060#art:25~2: suffix or variant
theorem art_repeat_618cdbb7f241 : RepeatDefect [(1, 25), (25, 28), (28, 30), (30, 30), (30, 39)]
    [(24, 25), (28, 28), (31, 30), (32, 30)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2023/2023031315#art:8~2: suffix or variant
theorem art_repeat_e585c2b55111 : RepeatDefect [(1, 8), (8, 8), (8, 8), (8, 9), (9, 9), (9, 10), (10, 10), (10, 12)]
    [(7, 8), (8, 8), (9, 8), (11, 9), (12, 9), (14, 10), (15, 10)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2023/2023040838#art:4~2: suffix or variant
theorem art_repeat_9dacb1551a4d : RepeatDefect [(1, 4), (4, 24), (24, 24), (24, 24), (24, 24), (24, 24), (24, 24), (24, 24), (24, 24), (24, 52), (52, 63), (63, 65), (65, 66), (66, 68), (68, 68), (68, 82)]
    [(3, 4), (24, 24), (25, 24), (26, 24), (27, 24), (28, 24), (29, 24), (30, 24), (31, 24), (60, 52), (72, 63), (75, 65), (77, 66), (80, 68), (81, 68)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2023/2023041005#art:4~2: suffix or variant
theorem art_repeat_5a2c069da4f4 : RepeatDefect [(1, 4), (4, 25)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2023/2023041220#art:42~2: suffix or variant
theorem art_repeat_6122ace25157 : RepeatDefect [(1, 42), (42, 42), (42, 42), (42, 42), (42, 42), (42, 42), (42, 42), (42, 42), (42, 42), (42, 42), (42, 42), (42, 42), (42, 45)]
    [(41, 42), (42, 42), (43, 42), (44, 42), (45, 42), (46, 42), (47, 42), (48, 42), (49, 42), (50, 42), (51, 42), (52, 42)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2023/2023041956#art:21~2: suffix or variant
theorem art_repeat_535fafdd194a : RepeatDefect [(1, 21), (21, 21), (21, 22), (22, 23), (23, 23), (23, 25), (25, 28), (28, 34), (34, 39), (39, 43)]
    [(20, 21), (21, 21), (23, 22), (25, 23), (26, 23), (29, 25), (33, 28), (40, 34), (46, 39)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2023/2023041988#art:2~2: suffix or variant
theorem art_repeat_8effff8b8255 : RepeatDefect [(1, 2), (2, 21), (21, 21), (21, 29)]
    [(1, 2), (21, 21), (22, 21)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2023/2023042001#art:81~2: suffix or variant
theorem art_repeat_79cda9403934 : RepeatDefect [(1, 81), (81, 81), (81, 122), (122, 131)]
    [(80, 81), (81, 81), (123, 122)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2023/2023042281#art:8~2: suffix or variant
theorem art_repeat_5c853395385e : RepeatDefect [(1, 8), (8, 27), (27, 45)]
    [(7, 8), (27, 27)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2023/2023042287#art:24~2: suffix or variant
theorem art_repeat_f74b543359d8 : RepeatDefect [(1, 24), (24, 24), (24, 41)]
    [(23, 24), (24, 24)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2023/2023042393#art:49~2: suffix or variant
theorem art_repeat_612a2a04b55f : RepeatDefect [(1, 49), (49, 69), (69, 98), (98, 102)]
    [(48, 49), (69, 69), (99, 98)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2023/2023042419#art:30~2: suffix or variant
theorem art_repeat_57540eb063ac : RepeatDefect [(1, 30), (30, 30), (30, 48)]
    [(29, 30), (30, 30)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2023/2023042450#art:24~2: suffix or variant
theorem art_repeat_2209fb3b019a : RepeatDefect [(1, 24), (24, 43)]
    [(23, 24)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2023/2023043124#art:54~2: suffix or variant
theorem art_repeat_b89fef296bbc : RepeatDefect [(1, 54), (54, 70)]
    [(53, 54)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2023/2023043250#art:86~2: suffix or variant
theorem art_repeat_ffe1a0ac5322 : RepeatDefect [(1, 86), (86, 86), (86, 86), (86, 108), (108, 111)]
    [(85, 86), (86, 86), (87, 86), (110, 108)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2023/2023044785#art:24~2: suffix or variant (+ 1 more)
theorem art_repeat_fea6ea9f3460 : RepeatDefect [(1, 24), (24, 24), (24, 40)]
    [(23, 24), (24, 24)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2023/2023046812#art:14~2: suffix or variant
theorem art_repeat_cde3aa114167 : RepeatDefect [(1, 14), (14, 14), (14, 26)]
    [(13, 14), (14, 14)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2023/2023047629#art:1~2: suffix or variant
theorem art_repeat_fc21d285c29a : RepeatDefect [(1, 1), (1, 7), (7, 7), (7, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 9), (9, 9), (9, 11)]
    [(0, 1), (7, 7), (8, 7), (10, 8), (11, 8), (12, 8), (13, 8), (14, 8), (15, 8), (17, 9), (18, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2023/2023047750#art:27~2: suffix or variant
theorem art_repeat_8a342480eab9 : RepeatDefect [(1, 27), (27, 69), (69, 76), (76, 112), (112, 132)]
    [(26, 27), (69, 69), (77, 76), (114, 112)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2023/2024000426#art:6~2: suffix or variant
theorem art_repeat_1e1db8034f99 : RepeatDefect [(1, 6), (6, 6), (6, 6), (6, 6), (6, 11), (11, 11), (11, 11), (11, 11), (11, 16), (16, 16), (16, 16), (16, 16), (16, 21), (21, 21), (21, 21), (21, 21), (21, 25), (25, 29), (29, 29), (29, 29), (29, 29), (29, 29), (29, 34), (34, 34), (34, 34), (34, 34), (34, 34), (34, 38), (38, 38), (38, 38), (38, 38), (38, 38), (38, 42), (42, 42), (42, 42), (42, 42), (42, 42), (42, 45)]
    [(5, 6), (6, 6), (7, 6), (8, 6), (14, 11), (15, 11), (16, 11), (17, 11), (23, 16), (24, 16), (25, 16), (26, 16), (32, 21), (33, 21), (34, 21), (35, 21), (40, 25), (45, 29), (46, 29), (47, 29), (48, 29), (49, 29), (55, 34), (56, 34), (57, 34), (58, 34), (59, 34), (64, 38), (65, 38), (66, 38), (67, 38), (68, 38), (73, 42), (74, 42), (75, 42), (76, 42), (77, 42)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2024/2024000398#art:25~2: suffix or variant
theorem art_repeat_74f655fc7580 : RepeatDefect [(1, 25), (25, 41), (41, 41), (41, 73), (73, 73), (73, 87), (87, 88), (88, 88), (88, 122)]
    [(24, 25), (41, 41), (42, 41), (75, 73), (76, 73), (91, 87), (93, 88), (94, 88)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2024/2024000402#art:36~2: suffix or variant
theorem art_repeat_ba62b046151b : RepeatDefect [(1, 36), (36, 36), (36, 41)]
    [(35, 36), (36, 36)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2024/2024000412#art:18~2: suffix or variant
theorem art_repeat_d4e9404c2d87 : RepeatDefect [(1, 18), (18, 37), (37, 37), (37, 50), (50, 50), (50, 51), (51, 51), (51, 56), (56, 56), (56, 61)]
    [(17, 18), (37, 37), (38, 37), (52, 50), (53, 50), (55, 51), (56, 51), (62, 56), (63, 56)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2024/2024000587#art:1~2: suffix or variant
theorem art_repeat_d35106ecac37 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 1), (1, 12)]
    [(0, 1), (1, 1), (2, 1), (3, 1)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2024/2024005704#art:31~2: suffix or variant
theorem art_repeat_c8bd80fa1be5 : RepeatDefect [(1, 31), (31, 46)]
    [(30, 31)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2024/2024006963#art:6~2: suffix or variant
theorem art_repeat_41f00845d05b : RepeatDefect [(1, 6), (6, 10), (10, 66), (66, 80)]
    [(5, 6), (10, 10), (67, 66)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2024/2024009463#art:5~2: suffix or variant
theorem art_repeat_388f64ea15bc : RepeatDefect [(1, 5), (5, 7), (7, 9)]
    [(4, 5), (7, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2024/2024010617#art:7~2: suffix or variant
theorem art_repeat_fac94cb1a5b3 : RepeatDefect [(1, 7), (7, 29)]
    [(6, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2026/2026000836#art:8~2: suffix or variant
theorem art_repeat_217af3f722e5 : RepeatDefect [(1, 8), (8, 8), (8, 8), (8, 9), (9, 9), (9, 9), (9, 10), (10, 10), (10, 12)]
    [(7, 8), (8, 8), (9, 8), (11, 9), (12, 9), (13, 9), (15, 10), (16, 10)] := repeatDefect _ _ (by decide +kernel)
-- arrete/brussels-capital/1998/1998031210#art:2~2: amending text (+ 6 more)
theorem art_repeat_e5f3b00b7242 : RepeatDefect [(1, 2), (2, 3), (3, 5)]
    [(1, 2), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/brussels-capital/2001/2001031412#art:3~2: amending text
theorem art_repeat_f8017a1eda8f : RepeatDefect [(1, 3), (3, 16), (16, 31)]
    [(2, 3), (16, 16)] := repeatDefect _ _ (by decide +kernel)
-- arrete/brussels-capital/2016/2016031779#art:1~2: second text
theorem art_repeat_94eb98115cab : RepeatDefect [(1, 1), (1, 100)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- arrete/brussels-capital/2022/2022042864#art:5~2: amending text (+ 1 read wrongly)
theorem art_repeat_02c992971d2e : RepeatDefect [(1, 5), (5, 14)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/brussels-capital/2023/2023047951#art:7~2: amending text
theorem art_repeat_1739429c90eb : RepeatDefect [(1, 7), (7, 11), (11, 21)]
    [(6, 7), (11, 11)] := repeatDefect _ _ (by decide +kernel)
-- arrete/budget-controle-gestion/2016/2016003364#art:3~2: amending text (+ 7 more, 1 read wrongly)
theorem art_repeat_7ade96ef79e1 : RepeatDefect [(1, 3), (3, 8)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- loi/chancellerie-premier-ministre/2014/2014200154#par:2~2: amending text (+ 38 read wrongly)
theorem art_repeat_55d128fe3cba : RepeatDefect [(2, 2), (2, 3)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/budget-controle-gestion/2016/2016003289#art:2~2: amending text
theorem art_repeat_5c892caf59d9 : RepeatDefect [(1, 2), (2, 3), (3, 4), (4, 11)]
    [(1, 2), (3, 3), (5, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/classes-moyennes-agriculture/1995/1995016055#art:1~2: versions
theorem art_repeat_16a76b4e6eca : RepeatDefect [(1, 1), (1, 2), (2, 5), (5, 6), (6, 8)]
    [(0, 1), (2, 2), (6, 5), (8, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/classes-moyennes-agriculture/1996/1996016040#art:5~2: suffix or variant
theorem art_repeat_a94b373b3497 : RepeatDefect [(1, 3), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (7, 7), (7, 7), (7, 7), (7, 7)]
    [(3, 5), (4, 5), (5, 5), (6, 5), (7, 5), (8, 5), (9, 5), (10, 5), (11, 5), (13, 7), (14, 7), (15, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/classes-moyennes-agriculture/1998/1998016307#art:1~2: second text, amending text (+ 1 more)
theorem art_repeat_4225da4b7f40 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 10)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/classes-moyennes-agriculture/1999/1999016126#art:2~2: amending text
theorem art_repeat_2cc98b425af5 : RepeatDefect [(1, 2), (2, 4), (4, 7), (7, 10)]
    [(1, 2), (4, 4), (8, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/classes-moyennes-agriculture/2000/2000016219#art:2~2: amending text (+ 2 more)
theorem art_repeat_2ebbbd53e70f : RepeatDefect [(1, 2), (2, 18)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/classes-moyennes-agriculture/2000/2000016335#art:3~2: amending text
theorem art_repeat_98b9e88d0f37 : RepeatDefect [(2, 3), (3, 9)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/classes-moyennes/1978/1978112052#art:1~2: versions
theorem art_repeat_9c0630960c37 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 6), (6, 6), (6, 7)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (9, 6), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/cocof/1995/1995031314#art:16~2: suffix or variant
theorem art_repeat_7a9fb54b2790 : RepeatDefect [(1, 16), (16, 16), (16, 16), (16, 44), (46, 86), (86, 189), (189, 279), (279, 282)]
    [(15, 16), (16, 16), (17, 16), (87, 86), (191, 189), (282, 279)] := repeatDefect _ _ (by decide +kernel)
-- arrete/cocof/1997/1998031261#art:2~2: second text (+ 1 more)
theorem art_repeat_9226134b1d66 : RepeatDefect [(1, 2), (2, 13)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/cocof/2018/2018013806#art:7~2: amending text
theorem art_repeat_4d12763071d9 : RepeatDefect [(1, 7), (7, 9), (9, 10), (10, 37)]
    [(6, 7), (9, 9), (11, 10)] := repeatDefect _ _ (by decide +kernel)
-- arrete/cocom/2018/2019010398#art:1~2: second text, amending text (+ 10 more)
theorem art_repeat_dd097723152c : RepeatDefect [(1, 1), (1, 2), (2, 4)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/cocom/2022/2022031085#art:3~2: amending text (+ 1 more)
theorem art_repeat_052abb3c4b74 : RepeatDefect [(1, 3), (3, 5), (5, 6), (6, 10)]
    [(2, 3), (5, 5), (7, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/cocom/2023/2023041257#art:2~2: second text
theorem art_repeat_c25e59bc46bb : RepeatDefect [(1, 2), (2, 3), (5, 11)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/commission-communautaire-commune-region-bruxelle/1999/1999031631#art:2~2: amending text (+ 1 more)
theorem art_repeat_736124b2c70f : RepeatDefect [(1, 2), (2, 3), (3, 4), (4, 5)]
    [(1, 2), (3, 3), (5, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/commission-communautaire-commune-region-bruxelle/2004/2004031109#art:1~2: second text, amending text
theorem art_repeat_8e40b307140c : RepeatDefect [(1, 1), (1, 2), (2, 13)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/commission-communautaire-francaise-region-bruxel/2006/2006031515#art:2~2: amending text (+ 4 more)
theorem art_repeat_9a59fedbc445 : RepeatDefect [(1, 2), (2, 3), (3, 6)]
    [(1, 2), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/communaute-flamande/1997/1998035139#art:1~2: second text, amending text
theorem art_repeat_fcea04ab7119 : RepeatDefect [(1, 1), (1, 3), (3, 4), (4, 6), (6, 10), (10, 13), (13, 15), (19, 20)]
    [(0, 1), (3, 3), (5, 4), (8, 6), (13, 10), (17, 13)] := repeatDefect _ _ (by decide +kernel)
-- arrete/communaute-flamande/2001/2001036380#art:6~2: amending text (+ 1 more)
theorem art_repeat_b0613a00af94 : RepeatDefect [(1, 6), (6, 8)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/communaute-flamande/2002/2002035724#art:1~2: second text, amending text
theorem art_repeat_14f0b135b4cf : RepeatDefect [(1, 1), (1, 4), (4, 9)]
    [(0, 1), (4, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/communaute-flamande/2002/2002036009#art:4~2: amending text
theorem art_repeat_25d705bdb538 : RepeatDefect [(1, 4), (4, 5), (5, 11)]
    [(3, 4), (5, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/communaute-flamande/2002/2002036290#art:2~2: amending text
theorem art_repeat_2e0cf88028f9 : RepeatDefect [(1, 2), (2, 3), (3, 4), (4, 5), (5, 12)]
    [(1, 2), (3, 3), (5, 4), (7, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/communaute-flamande/2003/2003035294#art:1~2: second text, amending text
theorem art_repeat_e52c65d93dd5 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 12)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/communaute-flamande/2003/2003036224#art:6~2: amending text
theorem art_repeat_6b69397f5f53 : RepeatDefect [(1, 6), (6, 8), (8, 11), (11, 12), (12, 12)]
    [(5, 6), (8, 8), (12, 11), (14, 12)] := repeatDefect _ _ (by decide +kernel)
-- arrete/communaute-flamande/2003/2003036225#art:2~2: amending text (+ 3 more)
theorem art_repeat_80ff972ae95c : RepeatDefect [(1, 2), (2, 3), (3, 8)]
    [(1, 2), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/communaute-flamande/2003/2003036270#art:2~2: amending text
theorem art_repeat_3491481928d2 : RepeatDefect [(1, 2), (2, 7), (7, 9), (9, 10), (10, 11), (11, 15)]
    [(1, 2), (7, 7), (10, 9), (12, 10), (14, 11)] := repeatDefect _ _ (by decide +kernel)
-- arrete/communaute-flamande/2004/2004036704#art:2~2: amending text
theorem art_repeat_280eb18bb8d3 : RepeatDefect [(1, 2), (2, 4), (4, 6), (6, 7), (7, 8), (8, 11), (11, 19)]
    [(1, 2), (4, 4), (7, 6), (9, 7), (11, 8), (15, 11)] := repeatDefect _ _ (by decide +kernel)
-- arrete/communaute-flamande/2005/2005035981#art:4~2: amending text
theorem art_repeat_8fed595a2cc3 : RepeatDefect [(1, 4), (4, 7), (7, 13)]
    [(3, 4), (7, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/communaute-germanophone/2007/2007033038#art:3~2: amending text (+ 1 more)
theorem art_repeat_00a5af003e3a : RepeatDefect [(1, 3), (3, 4), (4, 12)]
    [(2, 3), (4, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/communications/1987/1987014160#art:4~2: versions
theorem art_repeat_77826580da6d : RepeatDefect [(1, 4), (4, 4), (4, 6)]
    [(3, 4), (4, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/communications/1991/1991014216#art:1~2: second text, versions
theorem art_repeat_f53c2a6bdbf5 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 6)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/communications/1994/1994014291#art:1~2: suffix or variant
theorem art_repeat_ef81407ced86 : RepeatDefect [(1, 1), (1, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 37)]
    [(0, 1), (33, 33), (34, 33), (35, 33), (36, 33), (37, 33), (38, 33), (39, 33), (40, 33), (41, 33), (42, 33), (43, 33), (44, 33), (45, 33), (46, 33), (47, 33)] := repeatDefect _ _ (by decide +kernel)
-- arrete/communications/1999/2000014022#art:3~2: amending text
theorem art_repeat_f9f40e0e4492 : RepeatDefect [(1, 3), (3, 16)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/communications/2002/2002014116#art:2~2: amending text (+ 1 more)
theorem art_repeat_b3b3a3adb588 : RepeatDefect [(1, 2), (2, 3), (3, 4), (4, 8)]
    [(1, 2), (3, 3), (5, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/defense-nationale/1994/1994007253#art:12~2: suffix or variant
theorem art_repeat_715046f85a57 : RepeatDefect [(1, 12), (12, 18)]
    [(11, 12)] := repeatDefect _ _ (by decide +kernel)
-- arrete/defense-nationale/2014/2014007033#art:2~2: amending text
theorem art_repeat_d7acbb84e207 : RepeatDefect [(1, 2), (2, 3), (3, 4), (4, 6)]
    [(1, 2), (3, 3), (5, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/defense-nationale/2015/2015007270#art:1~2: second text, amending text
theorem art_repeat_2668e878eaab : RepeatDefect [(1, 1), (1, 3), (3, 4), (4, 8), (8, 16)]
    [(0, 1), (3, 3), (5, 4), (10, 8)] := repeatDefect _ _ (by decide +kernel)
-- arrete/economie-pme-classes-moyennes-energie/2006/2006011450#art:2~2: second text (+ 2 more)
theorem art_repeat_76d6a7177353 : RepeatDefect [(1, 2), (2, 22)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/economie-pme-classes-moyennes-energie/2008/2008011559#art:2~2: amending text
theorem art_repeat_0e026c8640a5 : RepeatDefect [(1, 2), (2, 7), (7, 12), (12, 45)]
    [(1, 2), (7, 7), (13, 12)] := repeatDefect _ _ (by decide +kernel)
-- arrete/economie-pme-classes-moyennes-energie/2009/2009011561#art:11~2: amending text
theorem art_repeat_0be9a9891531 : RepeatDefect [(1, 11), (11, 17)]
    [(10, 11)] := repeatDefect _ _ (by decide +kernel)
-- arrete/economie-pme-classes-moyennes-energie/2009/2010011024#art:1~2: second text, amending text (+ 5 more)
theorem art_repeat_4a7ebf3c973e : RepeatDefect [(1, 1), (1, 2), (2, 3)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/economie-pme-classes-moyennes-energie/2012/2012011471#art:2~2: amending text
theorem art_repeat_9044414f799f : RepeatDefect [(1, 2), (2, 6), (6, 7), (7, 13)]
    [(1, 2), (6, 6), (8, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/economie-pme-classes-moyennes-energie/2018/2018010408#art:1~2: second text, amending text
theorem art_repeat_dfe4968cecfb : RepeatDefect [(1, 1), (1, 2), (2, 4), (4, 5), (5, 7), (7, 11)]
    [(0, 1), (2, 2), (5, 4), (7, 5), (10, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/education-nationale-onderwijs/1985/1985010342#art:3~2: versions
theorem art_repeat_20b806c6634d : RepeatDefect [(1, 3), (3, 7), (7, 9)]
    [(2, 3), (7, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/emploi-travail-concertation-sociale-securite-soc/2009/2009201734#art:6~2: amending text
theorem art_repeat_ecb06378e9cc : RepeatDefect [(1, 6), (6, 7), (7, 9), (9, 10), (10, 11), (11, 27)]
    [(5, 6), (7, 7), (10, 9), (12, 10), (14, 11)] := repeatDefect _ _ (by decide +kernel)
-- arrete/emploi-travail-concertation-sociale/2005/2005012195#art:2~2: amending text (+ 1 more)
theorem art_repeat_32a9a054cf85 : RepeatDefect [(1, 2), (2, 3), (3, 9)]
    [(1, 2), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/emploi-travail-concertation-sociale/2017/2017202477#art:7~2: amending text
theorem art_repeat_586a7af001d1 : RepeatDefect [(1, 7), (7, 8), (8, 16)]
    [(6, 7), (8, 8)] := repeatDefect _ _ (by decide +kernel)
-- arrete/emploi-travail/1982/1982000434#art:6~2: versions
theorem art_repeat_8b66ed3ed4fa : RepeatDefect [(1, 6), (6, 27), (27, 27)]
    [(5, 6), (27, 27)] := repeatDefect _ _ (by decide +kernel)
-- arrete/emploi-travail/1987/1987012348#art:4~2: versions
theorem art_repeat_8e7a79fce60e : RepeatDefect [(1, 4), (4, 5), (5, 6), (6, 7), (7, 9), (9, 11), (11, 13), (13, 13), (15, 15), (15, 17)]
    [(3, 4), (5, 5), (7, 6), (9, 7), (12, 9), (15, 11), (18, 13), (20, 15)] := repeatDefect _ _ (by decide +kernel)
-- arrete/emploi-travail/1991/1991013192#art:89~2: suffix or variant
theorem art_repeat_b3d562456601 : RepeatDefect [(1, 89), (89, 196)]
    [(88, 89)] := repeatDefect _ _ (by decide +kernel)
-- arrete/emploi-travail/1991/1992013272#art:20~2: suffix or variant
theorem art_repeat_537adda64590 : RepeatDefect [(1, 20), (20, 98)]
    [(19, 20)] := repeatDefect _ _ (by decide +kernel)
-- arrete/emploi-travail/1996/1997012298#art:2~2: second text (+ 2 more)
theorem art_repeat_aa8401f6596b : RepeatDefect [(1, 2), (2, 25)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/emploi-travail/1996/1997012591#art:4~2: amending text
theorem art_repeat_521e3bab809c : RepeatDefect [(1, 4), (4, 5), (5, 5)]
    [(3, 4), (5, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/emploi-travail/1999/1999012335#art:3~2: amending text
theorem art_repeat_53d5a80ffb06 : RepeatDefect [(1, 3), (3, 4), (4, 9)]
    [(2, 3), (4, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/emploi-travail/1999/1999012375#art:1~2: second text, amending text
theorem art_repeat_ba1d06b28d8c : RepeatDefect [(1, 1), (1, 3), (3, 15)]
    [(0, 1), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/emploi-travail/1999/1999012420#art:1~2: second text, amending text
theorem art_repeat_a5c71d2b97a3 : RepeatDefect [(1, 1), (1, 4), (4, 5), (5, 6), (6, 9), (9, 10), (10, 15)]
    [(0, 1), (4, 4), (6, 5), (8, 6), (12, 9), (14, 10)] := repeatDefect _ _ (by decide +kernel)
-- arrete/emploi-travail/2001/2001012763#art:1~2: second text, amending text
theorem art_repeat_7b02d77e3108 : RepeatDefect [(1, 1), (1, 3), (3, 4)]
    [(0, 1), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/emploi-travail/2002/2002012331#art:2~2: second text
theorem art_repeat_057bb59bea8b : RepeatDefect [(1, 2), (2, 40)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/finances-politique-scientifique/2015/2015021078#art:9~2: amending text
theorem art_repeat_9415b1030442 : RepeatDefect [(1, 9), (9, 15)]
    [(8, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/finances/1992/1992003830#art:8~2: versions
theorem art_repeat_cc2e2b1666d0 : RepeatDefect [(1, 8), (8, 22)]
    [(7, 8)] := repeatDefect _ _ (by decide +kernel)
-- arrete/finances/1994/1994003484#art:89~2: suffix or variant
theorem art_repeat_af6a768d11ad : RepeatDefect [(1, 89), (89, 89), (89, 89), (89, 95), (95, 104)]
    [(88, 89), (89, 89), (90, 89), (97, 95)] := repeatDefect _ _ (by decide +kernel)
-- arrete/finances/1994/1999003254#art:4~2: amending text
theorem art_repeat_cfadc5d4c0d0 : RepeatDefect [(1, 4), (4, 5), (5, 6)]
    [(3, 4), (5, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/finances/1997/1997003238#art:2~2: amending text
theorem art_repeat_18c94dd2b234 : RepeatDefect [(1, 2), (2, 2), (4, 7)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/finances/1998/1998003023#art:1~2: second text
theorem art_repeat_40332cdfdb1d : RepeatDefect [(1, 1), (1, 1), (4, 5)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- arrete/finances/1999/1999003101#art:3~2: annex
theorem art_repeat_8c0647c37c1d : RepeatDefect [(1, 3), (3, 6), (8, 9), (11, 12), (14, 14)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/finances/2000/2000003178#art:3~2: amending text
theorem art_repeat_eec6b125f588 : RepeatDefect [(1, 1), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 4)]
    [(1, 3), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (7, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/finances/2006/2006003119#art:1~2: second text, amending text
theorem art_repeat_2c8518e06b6a : RepeatDefect [(1, 1), (1, 3), (3, 11)]
    [(0, 1), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/finances/2007/2006003439#art:1~2: second text, amending text
theorem art_repeat_e79266a64988 : RepeatDefect [(1, 1), (1, 2), (2, 4), (4, 6), (6, 9)]
    [(0, 1), (2, 2), (5, 4), (8, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/finances/2010/2010003036#art:3~2: amending text
theorem art_repeat_fa49a7476c14 : RepeatDefect [(1, 3), (3, 4), (4, 5), (5, 10)]
    [(2, 3), (4, 4), (6, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/finances/2013/2013003222#art:3~2: amending text
theorem art_repeat_0c401e897181 : RepeatDefect [(1, 3), (3, 5), (5, 10)]
    [(2, 3), (5, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/finances/2018/2018031262#art:2~2: amending text
theorem art_repeat_26d666cdc0df : RepeatDefect [(1, 2), (2, 5), (5, 6)]
    [(1, 2), (5, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/finances/2019/2019010590#art:9~2: versions
theorem art_repeat_639cc3bdbdb2 : RepeatDefect [(1, 9), (9, 15), (15, 20), (20, 26), (26, 42)]
    [(8, 9), (15, 15), (21, 20), (28, 26)] := repeatDefect _ _ (by decide +kernel)
-- arrete/finances/2021/2021040693#art:9~2: amending text
theorem art_repeat_60a3a75baa74 : RepeatDefect [(1, 9), (9, 10), (10, 11)]
    [(8, 9), (10, 10)] := repeatDefect _ _ (by decide +kernel)
-- arrete/finances/2022/2022020647#art:1~2: second text, amending text
theorem art_repeat_5f15c1314630 : RepeatDefect [(1, 1), (1, 12), (12, 15)]
    [(0, 1), (12, 12)] := repeatDefect _ _ (by decide +kernel)
-- arrete/fonction-publique/1998/1998002015#art:2~2: amending text
theorem art_repeat_f90a59584c59 : RepeatDefect [(1, 2), (2, 3), (3, 16)]
    [(1, 2), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/fonction-publique/1999/1999002169#art:3~2: suffix or variant
theorem art_repeat_80e98c0f9851 : RepeatDefect [(1, 1), (3, 3), (3, 8)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/french-community/1982/1982001159#art:1~2: versions (+ 1 more)
theorem art_repeat_f0241de85d1c : RepeatDefect [(1, 1), (1, 3), (3, 7)]
    [(0, 1), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/french-community/1984/1985023133#art:16~2: versions
theorem art_repeat_65a4eb3e3ce1 : RepeatDefect [(1, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 30)]
    [(15, 16), (17, 17), (19, 18), (21, 19), (23, 20)] := repeatDefect _ _ (by decide +kernel)
-- arrete/french-community/1987/1987027488#art:1~2: versions
theorem art_repeat_6c25040767c8 : RepeatDefect [(1, 1), (1, 4), (4, 6)]
    [(0, 1), (4, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/french-community/1990/1991029226#art:16~2: versions
theorem art_repeat_1a7cecc0bde9 : RepeatDefect [(1, 16), (16, 17), (17, 18), (18, 21), (21, 32)]
    [(15, 16), (17, 17), (19, 18), (23, 21)] := repeatDefect _ _ (by decide +kernel)
-- arrete/french-community/1995/1995029511#art:4~2: versions
theorem art_repeat_5af861c83ddd : RepeatDefect [(1, 4), (4, 21)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/french-community/1997/1997029331#art:1~2: second text, amending text
theorem art_repeat_15c80fd7698d : RepeatDefect [(1, 1), (1, 2), (2, 7)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/french-community/2004/2004202902#art:5~2: amending text
theorem art_repeat_cc1a7892d42d : RepeatDefect [(1, 5), (5, 6), (6, 9), (9, 9)]
    [(4, 5), (6, 6), (10, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/french-community/2006/2006029105#art:11~2: amending text
theorem art_repeat_2d1ca240f96f : RepeatDefect [(1, 11), (11, 22)]
    [(10, 11)] := repeatDefect _ _ (by decide +kernel)
-- arrete/french-community/2009/2010029376#art:2~2: amending text
theorem art_repeat_b21889b89a23 : RepeatDefect [(1, 2), (2, 6), (6, 7), (7, 8), (8, 24)]
    [(1, 2), (6, 6), (8, 7), (10, 8)] := repeatDefect _ _ (by decide +kernel)
-- arrete/french-community/2011/2012029063#art:4~2: amending text (+ 2 more)
theorem art_repeat_585a46e23e08 : RepeatDefect [(1, 4), (4, 5), (5, 7)]
    [(3, 4), (5, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/french-community/2013/2013029577#art:2~2: amending text
theorem art_repeat_cb74d9f5993b : RepeatDefect [(1, 2), (2, 5), (5, 9)]
    [(1, 2), (5, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/french-community/2013/2013029578#art:4~2: amending text
theorem art_repeat_0774f95446ae : RepeatDefect [(1, 4), (4, 6), (6, 9)]
    [(3, 4), (6, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/french-community/2017/2017030946#art:7~2: amending text
theorem art_repeat_256a3f32ff22 : RepeatDefect [(1, 7), (7, 13)]
    [(6, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/french-community/2018/2018040729#art:5~2: amending text (+ 1 more)
theorem art_repeat_81a000608a21 : RepeatDefect [(1, 5), (5, 13)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/french-community/2018/2019010046#art:2~2: second text
theorem art_repeat_b892295d2fd3 : RepeatDefect [(1, 2), (2, 3), (5, 8)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/french-community/2019/2019041705#art:42~2: suffix or variant
theorem art_repeat_f04b2f6c6152 : RepeatDefect [(1, 42), (42, 43)]
    [(41, 42)] := repeatDefect _ _ (by decide +kernel)
-- arrete/french-community/2020/2020044528#art:6~2: suffix or variant
theorem art_repeat_2efca966009f : RepeatDefect [(1, 6), (6, 17)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/french-community/2021/2021042544#art:4~2: amending text
theorem art_repeat_587f2fdb9679 : RepeatDefect [(1, 4), (4, 17)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/interieur-fonction-publique/1990/1990000365#art:1~2: versions
theorem art_repeat_9b134ce6df9f : RepeatDefect [(1, 1), (1, 3), (3, 10), (10, 14), (14, 19), (19, 21), (21, 23), (23, 25), (25, 26), (26, 27), (27, 27), (27, 33), (33, 35), (35, 36), (36, 37), (37, 38), (38, 39), (39, 44), (44, 45), (45, 56), (56, 57), (57, 59), (59, 60), (60, 61), (61, 62), (62, 64), (64, 65), (65, 66), (66, 68), (68, 81), (81, 82), (82, 84), (84, 94)]
    [(0, 1), (3, 3), (11, 10), (16, 14), (22, 19), (25, 21), (28, 23), (31, 25), (33, 26), (35, 27), (36, 27), (43, 33), (46, 35), (48, 36), (50, 37), (52, 38), (54, 39), (60, 44), (62, 45), (74, 56), (76, 57), (79, 59), (81, 60), (83, 61), (85, 62), (88, 64), (90, 65), (92, 66), (95, 68), (109, 81), (111, 82), (114, 84)] := repeatDefect _ _ (by decide +kernel)
-- arrete/interieur/1997/1997000472#art:1~2: second text (+ 1 read wrongly)
theorem art_repeat_fb6c3ab78f00 : RepeatDefect [(1, 1), (1, 1), (1, 3)]
    [(0, 1), (1, 1)] := repeatDefect _ _ (by decide +kernel)
-- arrete/interieur/1997/1997000800#art:2~2: second text
theorem art_repeat_7c0b12e3bad2 : RepeatDefect [(1, 2), (2, 11), (13, 15)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/interieur/1998/1998000069#art:2~2: second text
theorem art_repeat_c510ad82c4da : RepeatDefect [(1, 2), (2, 2), (9, 9)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/interieur/1998/1998000074#art:2~2: amending text
theorem art_repeat_6a5370b6d1dc : RepeatDefect [(1, 2), (2, 30)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/interieur/1998/1998000075#art:2~2: annex
theorem art_repeat_167976a4b997 : RepeatDefect [(1, 2), (2, 20)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/interieur/1998/1998000122#art:2~2: amending text
theorem art_repeat_8a04d749b0e5 : RepeatDefect [(1, 2), (2, 4), (4, 5)]
    [(1, 2), (4, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/interieur/1998/1998000175#art:2~2: second text
theorem art_repeat_97fec42aeb39 : RepeatDefect [(1, 2), (2, 32)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/interieur/1998/1998000180#art:2~2: second text
theorem art_repeat_2c1e8f261880 : RepeatDefect [(1, 2), (2, 7), (9, 36)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/interieur/1998/1998000261#art:2~2: amending text
theorem art_repeat_974672738aa8 : RepeatDefect [(1, 2), (2, 35)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/interieur/1998/1998000467#art:2~2: second text (+ 1 more)
theorem art_repeat_547f875cb957 : RepeatDefect [(1, 2), (2, 16)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/interieur/1998/1998000468#art:2~2: annex
theorem art_repeat_c7a58848a97a : RepeatDefect [(1, 2), (2, 17)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/interieur/1999/1999000870#art:2~2: amending text
theorem art_repeat_e8dc193fcfe5 : RepeatDefect [(1, 2), (2, 2), (2, 2), (8, 8), (12, 12)]
    [(1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/interieur/1999/1999000918#art:2~2: second text, annex (+ 3 more)
theorem art_repeat_2de7576a5b68 : RepeatDefect [(1, 2), (2, 2), (2, 2)]
    [(1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/interieur/1999/1999000920#art:2~2: second text
theorem art_repeat_762650c37e7d : RepeatDefect [(1, 2), (2, 2), (7, 7), (13, 14), (18, 18), (23, 23), (30, 30)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/interieur/2000/2000000622#art:2~2: amending text
theorem art_repeat_e090f5720383 : RepeatDefect [(1, 2), (2, 2), (6, 6)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/interieur/2000/2000000743#art:2~2: second text
theorem art_repeat_ddb6b62519c8 : RepeatDefect [(1, 2), (2, 3), (25, 25), (29, 29), (50, 50)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/interieur/2000/2000001007#art:18~2: versions
theorem art_repeat_b29ac3b4852a : RepeatDefect [(1, 2), (14, 14), (18, 18), (18, 18)]
    [(3, 18)] := repeatDefect _ _ (by decide +kernel)
-- arrete/interieur/2002/2002000472#art:2~2: second text
theorem art_repeat_cd96cf3ca1fc : RepeatDefect [(1, 2), (2, 2), (15, 15)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/interieur/2002/2002000490#art:1~2: second text, amending text
theorem art_repeat_592352ffc4af : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 5), (5, 6)]
    [(0, 1), (2, 2), (4, 3), (7, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/interieur/2003/2003000032#art:2~2: second text
theorem art_repeat_876c78753c6f : RepeatDefect [(1, 2), (2, 2), (11, 11)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/interieur/2003/2003000308#art:1~2: second text
theorem art_repeat_260a449315b9 : RepeatDefect [(1, 1), (1, 21)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- arrete/interieur/2004/2004000026#art:2~2: second text
theorem art_repeat_17ad10183e8e : RepeatDefect [(1, 2), (2, 2), (13, 13)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/interieur/2004/2004000618#art:3~2: amending text
theorem art_repeat_49fedd53a5fc : RepeatDefect [(1, 3), (3, 3), (3, 3)]
    [(2, 3), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/interieur/2006/2006000064#art:4~2: amending text
theorem art_repeat_309230a11061 : RepeatDefect [(1, 2), (4, 4), (4, 4)]
    [(2, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/interieur/2006/2006000448#art:2~2: second text
theorem art_repeat_b5f764bfdee4 : RepeatDefect [(1, 2), (2, 2), (8, 8)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/interieur/2007/2007000459#art:7~2: amending text
theorem art_repeat_917397a804ed : RepeatDefect [(1, 2), (7, 7), (7, 7)]
    [(2, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/interieur/2023/2023045442#art:279~2: suffix or variant
theorem art_repeat_f6948d122b90 : RepeatDefect [(247, 279), (279, 279), (291, 296)]
    [(32, 279)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1831/1831031801#art:9~2: versions
theorem art_repeat_1039e7315228 : RepeatDefect [(1, 9), (9, 48)]
    [(8, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1854/1854122050#art:36~2: versions
theorem art_repeat_90f67b774650 : RepeatDefect [(1, 36), (36, 37), (37, 95)]
    [(35, 36), (37, 37)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1935/1935101550#art:79~2: versions
theorem art_repeat_dd1ce571ad0a : RepeatDefect [(1, 79), (79, 79), (79, 79), (79, 79), (79, 79), (79, 79), (79, 80), (80, 80), (80, 83), (83, 83), (83, 84), (84, 84), (84, 87), (87, 89), (89, 111)]
    [(78, 79), (79, 79), (80, 79), (81, 79), (82, 79), (83, 79), (85, 80), (86, 80), (90, 83), (91, 83), (93, 84), (94, 84), (98, 87), (101, 89)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1948/1948082309#art:65~2: suffix or variant
theorem art_repeat_1126c27d5bc5 : RepeatDefect [(1, 65), (65, 95)]
    [(64, 65)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1954/1954121306#art:10~2: amending text
theorem art_repeat_195f0d4427f2 : RepeatDefect [(1, 10), (10, 79)]
    [(9, 10)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1962/1962070501#art:1~2: versions
theorem art_repeat_ce6b2794ddca : RepeatDefect [(1, 1), (1, 2), (2, 2), (2, 3), (3, 6), (6, 7), (7, 7), (7, 8), (8, 9), (9, 9), (9, 10), (10, 10), (10, 12), (12, 13), (13, 14), (14, 14), (14, 15), (15, 17), (17, 18), (18, 19), (19, 19), (19, 20), (20, 20), (20, 24), (24, 25), (25, 25), (25, 26), (26, 26), (26, 27), (27, 27), (27, 28), (28, 28), (28, 30), (30, 32), (32, 41)]
    [(0, 1), (2, 2), (3, 2), (5, 3), (9, 6), (11, 7), (12, 7), (14, 8), (16, 9), (17, 9), (19, 10), (20, 10), (23, 12), (25, 13), (27, 14), (28, 14), (30, 15), (33, 17), (35, 18), (37, 19), (38, 19), (40, 20), (41, 20), (46, 24), (48, 25), (49, 25), (51, 26), (52, 26), (54, 27), (55, 27), (57, 28), (58, 28), (61, 30), (64, 32)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1963/1963070503#art:44~2: versions, repealed or reserved item
theorem art_repeat_5bee1cf3396b : RepeatDefect [(1, 44), (44, 44), (44, 44), (44, 44), (44, 44), (44, 44), (44, 45), (45, 45), (45, 45), (45, 46), (46, 46), (46, 46), (46, 50), (50, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 57), (57, 57), (57, 57), (57, 57), (57, 58), (58, 58), (58, 58), (58, 59), (59, 59), (59, 59), (59, 60), (60, 60), (60, 60), (60, 61), (61, 61), (61, 61), (61, 62), (62, 62), (62, 62), (62, 62), (62, 71), (71, 71), (71, 71), (71, 72), (72, 72), (72, 74), (74, 74), (74, 74), (74, 74), (74, 74), (74, 75), (75, 75), (75, 75), (75, 75), (75, 75), (75, 78), (78, 78), (78, 78), (78, 78), (78, 83), (83, 83), (83, 83), (83, 83), (83, 85), (85, 85), (85, 85), (85, 85), (85, 85), (85, 85), (85, 85), (85, 85), (85, 93), (93, 93), (93, 93), (93, 147)]
    [(43, 44), (44, 44), (45, 44), (46, 44), (47, 44), (48, 44), (50, 45), (51, 45), (52, 45), (54, 46), (55, 46), (56, 46), (61, 50), (68, 56), (69, 56), (70, 56), (71, 56), (72, 56), (73, 56), (74, 56), (75, 56), (77, 57), (78, 57), (79, 57), (80, 57), (82, 58), (83, 58), (84, 58), (86, 59), (87, 59), (88, 59), (90, 60), (91, 60), (92, 60), (94, 61), (95, 61), (96, 61), (98, 62), (99, 62), (100, 62), (101, 62), (111, 71), (112, 71), (113, 71), (115, 72), (116, 72), (119, 74), (120, 74), (121, 74), (122, 74), (123, 74), (125, 75), (126, 75), (127, 75), (128, 75), (129, 75), (133, 78), (134, 78), (135, 78), (136, 78), (142, 83), (143, 83), (144, 83), (145, 83), (148, 85), (149, 85), (150, 85), (151, 85), (152, 85), (153, 85), (154, 85), (155, 85), (164, 93), (165, 93), (166, 93)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1963/1963122002#art:55~2: versions, repealed or reserved item
theorem art_repeat_55eab652c3ff : RepeatDefect [(1, 55), (55, 59), (59, 60), (60, 61), (61, 62), (62, 63), (63, 64), (64, 65), (65, 66), (66, 67), (67, 79), (79, 314)]
    [(54, 55), (59, 59), (61, 60), (63, 61), (65, 62), (67, 63), (69, 64), (71, 65), (73, 66), (75, 67), (88, 79)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1964/1964040904#art:1~2: versions
theorem art_repeat_f69f3f712010 : RepeatDefect [(1, 1), (1, 4), (4, 4), (4, 4), (4, 5), (5, 12)]
    [(0, 1), (4, 4), (5, 4), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1965/1965051404#art:5~2: versions (+ 1 more)
theorem art_repeat_784c979259a0 : RepeatDefect [(1, 5), (5, 18)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1966/1966063008#art:5~2: versions
theorem art_repeat_03fca0529c38 : RepeatDefect [(1, 5), (5, 8), (8, 9), (9, 34), (34, 37)]
    [(4, 5), (8, 8), (10, 9), (36, 34)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1966/1966092202#art:5~2: versions
theorem art_repeat_a7956d7364ef : RepeatDefect [(1, 5), (5, 5), (5, 19), (19, 19), (19, 26)]
    [(4, 5), (5, 5), (20, 19), (21, 19)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1967/1967072702#art:15~2: suffix or variant
theorem art_repeat_262671f67282 : RepeatDefect [(1, 15), (15, 38)]
    [(14, 15)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1967/1967102703#art:5~2: versions
theorem art_repeat_4083c0b4b220 : RepeatDefect [(1, 5), (5, 5), (5, 18)]
    [(4, 5), (5, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1967/1967122203#art:92~2: versions
theorem art_repeat_a360f965de03 : RepeatDefect [(1, 92), (92, 258)]
    [(91, 92)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1969/1969052302#art:1~2: versions
theorem art_repeat_f205a8f592fd : RepeatDefect [(1, 1), (1, 4), (4, 4), (4, 4), (4, 5), (5, 10), (10, 15), (15, 19)]
    [(0, 1), (4, 4), (5, 4), (6, 4), (8, 5), (14, 10), (20, 15)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1969/1969091704#art:9~2: versions
theorem art_repeat_6b015add538f : RepeatDefect [(1, 9), (9, 14), (14, 15), (15, 15), (15, 16), (16, 17), (17, 18), (18, 23), (23, 23), (23, 24), (24, 25), (25, 26), (26, 27), (27, 27), (27, 28), (28, 28), (28, 33)]
    [(8, 9), (14, 14), (16, 15), (17, 15), (19, 16), (21, 17), (23, 18), (29, 23), (30, 23), (32, 24), (34, 25), (36, 26), (38, 27), (39, 27), (41, 28), (42, 28)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1969/1969112813#art:53~2: repealed or reserved item
theorem art_repeat_5b7bfc1febe9 : RepeatDefect [(1, 53), (53, 66)]
    [(52, 53)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1971/1971042703#art:3~2: versions
theorem art_repeat_16b40b19aec6 : RepeatDefect [(1, 3), (3, 3), (3, 8)]
    [(2, 3), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1973/1973042408#art:1~2: versions
theorem art_repeat_ef07983837d2 : RepeatDefect [(1, 1), (1, 2), (2, 2), (2, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 9), (9, 15)]
    [(0, 1), (2, 2), (3, 2), (4, 2), (6, 3), (8, 4), (10, 5), (12, 6), (16, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1973/1973122813#art:1~2: versions
theorem art_repeat_3689fbd84f94 : RepeatDefect [(1, 1), (1, 2), (2, 2), (2, 11)]
    [(0, 1), (2, 2), (3, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1974/1974091150#art:2~2: versions
theorem art_repeat_9bba2aea9404 : RepeatDefect [(1, 2), (2, 2), (2, 6)]
    [(1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1974/1974101007#art:22~2: suffix or variant
theorem art_repeat_5aa235b54952 : RepeatDefect [(1, 12), (15, 22), (22, 39)]
    [(19, 22)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1975/1975061808#art:1~2: versions
theorem art_repeat_132bebb1f174 : RepeatDefect [(1, 1), (1, 2), (2, 2), (2, 2), (2, 4), (4, 4), (4, 4), (4, 5), (5, 5), (5, 5), (5, 6), (6, 6), (6, 6), (6, 7), (7, 8), (8, 8), (8, 9), (9, 9), (9, 10), (10, 10), (10, 11), (11, 11), (11, 12), (12, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 21)]
    [(0, 1), (2, 2), (3, 2), (4, 2), (7, 4), (8, 4), (9, 4), (11, 5), (12, 5), (13, 5), (15, 6), (16, 6), (17, 6), (19, 7), (21, 8), (22, 8), (24, 9), (25, 9), (27, 10), (28, 10), (30, 11), (31, 11), (33, 12), (34, 12), (36, 13), (38, 14), (40, 15), (42, 16)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1975/1975120109#art:59~2: suffix or variant
theorem art_repeat_b6a65f2d378a : RepeatDefect [(1, 59), (59, 87)]
    [(58, 59)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1975/1975120114#art:10~2: amending text
theorem art_repeat_173fee36073d : RepeatDefect [(1, 10), (10, 10), (10, 10), (10, 12)]
    [(9, 10), (10, 10), (11, 10)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1976/1976061003#art:20~2: versions
theorem art_repeat_5972808966d2 : RepeatDefect [(1, 20), (20, 26)]
    [(19, 20)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1976/1976080312#art:3~2: versions
theorem art_repeat_100585965102 : RepeatDefect [(1, 3), (3, 31), (31, 31), (31, 39)]
    [(2, 3), (31, 31), (32, 31)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1976/1976091502#art:19~2: versions
theorem art_repeat_334d7cb27f35 : RepeatDefect [(1, 19), (19, 44)]
    [(18, 19)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1977/1977022803#art:1~2: versions
theorem art_repeat_2e96987818a3 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 8), (8, 10), (10, 11), (11, 14), (14, 21)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (12, 8), (15, 10), (17, 11), (21, 14)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1977/1977032301#art:1~2: versions
theorem art_repeat_79670e78f1f0 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 8)]
    [(0, 1), (1, 1), (3, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1977/1977121503#art:3~2: versions
theorem art_repeat_a1cdc4cdc6a7 : RepeatDefect [(1, 3), (3, 6), (6, 7), (7, 8), (8, 8), (8, 8), (8, 9), (9, 9), (9, 10), (10, 11), (11, 11), (11, 15)]
    [(2, 3), (6, 6), (8, 7), (10, 8), (11, 8), (12, 8), (14, 9), (15, 9), (17, 10), (19, 11), (20, 11)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1978/1978090508#art:5~2: versions
theorem art_repeat_3625a9feb0d0 : RepeatDefect [(1, 5), (5, 5), (5, 5), (5, 20)]
    [(4, 5), (5, 5), (6, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1978/1978102713#art:5~2: versions, amending text
theorem art_repeat_5473bfe7a273 : RepeatDefect [(1, 5), (5, 8), (8, 13), (13, 13), (13, 17), (17, 22), (22, 26), (26, 35)]
    [(4, 5), (8, 8), (14, 13), (15, 13), (20, 17), (26, 22), (31, 26)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justice/1981/1981001949#art:71~2: suffix or variant
theorem art_repeat_b20ad0bd943c : RepeatDefect [(1, 71), (71, 105), (105, 123)]
    [(70, 71), (105, 105)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justice/1988/1988009370#art:17~2: versions
theorem art_repeat_a645ba170d6e : RepeatDefect [(1, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 25), (25, 26)]
    [(16, 17), (18, 18), (20, 19), (22, 20), (24, 21), (26, 22), (28, 23), (30, 24), (32, 25)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justice/1994/1994009007#art:6~2: suffix or variant
theorem art_repeat_9a4d9669e894 : RepeatDefect [(1, 6), (6, 9), (9, 9), (9, 13)]
    [(5, 6), (9, 9), (10, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justice/1995/1995009348#art:3~2: amending text
theorem art_repeat_d2338e948ad3 : RepeatDefect [(1, 3), (3, 4), (4, 25)]
    [(2, 3), (4, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justice/1998/1998010010#art:1~2: second text, amending text
theorem art_repeat_871a88078d43 : RepeatDefect [(1, 1), (1, 4), (4, 13)]
    [(0, 1), (4, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justice/1999/1999009107#art:1~2: second text, amending text (+ 1 more)
theorem art_repeat_caa179183cde : RepeatDefect [(1, 1), (1, 3), (3, 5)]
    [(0, 1), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justice/1999/1999010208#art:1~2: second text, amending text
theorem art_repeat_bbc95fc99953 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 6)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justice/2009/2009009262#art:1~2: second text, amending text (+ 1 more)
theorem art_repeat_b0a5279986c2 : RepeatDefect [(1, 1), (1, 3), (3, 3)]
    [(0, 1), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justice/2010/2010010015#art:1~2: second text, amending text
theorem art_repeat_060515d91691 : RepeatDefect [(1, 1), (1, 3), (3, 3), (5, 5), (5, 5)]
    [(0, 1), (3, 3), (5, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justice/2014/2014009357#art:8~2: amending text
theorem art_repeat_d8c71607d043 : RepeatDefect [(1, 8), (8, 17)]
    [(7, 8)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justice/2016/2016009403#art:3~2: amending text
theorem art_repeat_c54d0373db69 : RepeatDefect [(1, 3), (3, 4), (4, 7)]
    [(2, 3), (4, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justice/2019/2019030797#art:37~2: versions
theorem art_repeat_3303af7ca032 : RepeatDefect [(1, 37), (37, 52)]
    [(36, 37)] := repeatDefect _ _ (by decide +kernel)
-- arrete/mobilite-transports/2003/2003014102#art:7~2: amending text
theorem art_repeat_f8c923d115de : RepeatDefect [(1, 7), (7, 39)]
    [(6, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/mobilite-transports/2007/2007014141#art:1~2: second text, amending text
theorem art_repeat_406b4b885a5f : RepeatDefect [(1, 1), (1, 2), (2, 4), (4, 8)]
    [(0, 1), (2, 2), (5, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/mobilite-transports/2010/2010014234#art:7~2: amending text
theorem art_repeat_49f508fcfec1 : RepeatDefect [(1, 7), (7, 16)]
    [(6, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/mobilite-transports/2010/2010014267#art:1~2: second text, amending text
theorem art_repeat_1b215b8b9998 : RepeatDefect [(1, 1), (1, 3), (3, 5), (5, 12)]
    [(0, 1), (3, 3), (6, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/mobilite-transports/2013/2013014268#art:5~2: amending text
theorem art_repeat_81c5f49acd53 : RepeatDefect [(1, 5), (5, 12), (12, 18), (20, 21)]
    [(4, 5), (12, 12)] := repeatDefect _ _ (by decide +kernel)
-- arrete/mobilite-transports/2018/2018031907#art:4~2: amending text
theorem art_repeat_0d35c37685c5 : RepeatDefect [(1, 4), (4, 5), (5, 15)]
    [(3, 4), (5, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/mobilite-transports/2020/2021020111#art:40~2: suffix or variant
theorem art_repeat_1184af827298 : RepeatDefect [(1, 3), (40, 40), (40, 40)]
    [(3, 40)] := repeatDefect _ _ (by decide +kernel)
-- arrete/personnel-organisation-emploi-travail-concertati/2012/2012204472#art:3~2: amending text
theorem art_repeat_b13731a7bea0 : RepeatDefect [(1, 3), (3, 3), (5, 15)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/personnel-organisation/2005/2005002078#art:1~2: second text
theorem art_repeat_aa2465ccd7ad : RepeatDefect [(1, 1), (1, 10), (12, 12)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- arrete/personnel-organisation/2007/2007002037#art:1~2: second text, amending text (+ 1 more)
theorem art_repeat_46a63e811522 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 8)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/prevoyance-sociale-sante-publique-environnement/1996/1996022344#art:4~2: suffix or variant
theorem art_repeat_12fe06acb9d5 : RepeatDefect [(1, 4), (4, 189), (189, 214), (214, 356)]
    [(3, 4), (189, 189), (215, 214)] := repeatDefect _ _ (by decide +kernel)
-- arrete/region-wallonne/1987/1988028227#art:6~2: repealed or reserved item
theorem art_repeat_418397e5e62e : RepeatDefect [(1, 6), (6, 18)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/region-wallonne/1995/1996027000#art:14~2: suffix or variant
theorem art_repeat_1c03577ba765 : RepeatDefect [(1, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 29)]
    [(13, 14), (14, 14), (15, 14), (16, 14), (17, 14), (18, 14), (19, 14), (20, 14), (21, 14), (22, 14), (23, 14), (24, 14), (25, 14), (26, 14), (27, 14), (28, 14), (29, 14), (30, 14), (31, 14), (32, 14), (33, 14)] := repeatDefect _ _ (by decide +kernel)
-- arrete/region-wallonne/1999/1999027310#art:2~2: amending text
theorem art_repeat_35cd35d9b89f : RepeatDefect [(1, 2), (2, 5), (5, 6), (6, 6)]
    [(1, 2), (5, 5), (7, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/region-wallonne/1999/1999027462#art:1~2: second text
theorem art_repeat_504b9d3f54c3 : RepeatDefect [(1, 1), (1, 1), (3, 7)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- arrete/region-wallonne/2000/2001027065#art:7~2: amending text
theorem art_repeat_bc5f29b1f2c9 : RepeatDefect [(1, 7), (7, 10), (10, 14)]
    [(6, 7), (10, 10)] := repeatDefect _ _ (by decide +kernel)
-- arrete/region-wallonne/2002/2003027125#art:5~2: amending text (+ 2 more, 1 read wrongly)
theorem art_repeat_0c32a54d5c3d : RepeatDefect [(1, 5), (5, 10)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/region-wallonne/2002/2003200251#art:2~2: amending text
theorem art_repeat_30e6d906eb2a : RepeatDefect [(1, 2), (2, 3), (3, 6), (6, 7), (7, 8)]
    [(1, 2), (3, 3), (7, 6), (9, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/region-wallonne/2004/2004200692#art:2~2: amending text
theorem art_repeat_3101070c2098 : RepeatDefect [(1, 2), (2, 9), (9, 17)]
    [(1, 2), (9, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/region-wallonne/2006/2006203101#art:4~2: amending text (+ 1 read wrongly)
theorem art_repeat_079ccd09e99b : RepeatDefect [(1, 4), (4, 16)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/region-wallonne/2007/2007203414#art:5~2: amending text
theorem art_repeat_44bd49e5f3bf : RepeatDefect [(1, 5), (5, 9), (9, 18)]
    [(4, 5), (9, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/region-wallonne/2008/2008201064#art:11~2: amending text
theorem art_repeat_35766dfdd497 : RepeatDefect [(1, 11), (11, 11)]
    [(10, 11)] := repeatDefect _ _ (by decide +kernel)
-- arrete/sante-publique-environnement/1993/1993025245#art:3~2: versions
theorem art_repeat_fda33e268286 : RepeatDefect [(1, 3), (3, 3), (3, 4), (4, 5), (5, 5), (5, 6), (6, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 20)]
    [(2, 3), (3, 3), (5, 4), (7, 5), (8, 5), (10, 6), (13, 8), (15, 9), (17, 10), (19, 11), (21, 12), (23, 13), (25, 14), (27, 15), (29, 16), (31, 17), (33, 18)] := repeatDefect _ _ (by decide +kernel)
-- arrete/sante-publique-securite-chaine-alimentaire-envir/2003/2003022018#art:1~2: second text, amending text
theorem art_repeat_0986d943582f : RepeatDefect [(1, 1), (1, 3), (3, 4), (4, 8)]
    [(0, 1), (3, 3), (5, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/sante-publique-securite-chaine-alimentaire-envir/2007/2008024012#art:2~2: amending text
theorem art_repeat_018786c8060e : RepeatDefect [(1, 2), (2, 3), (3, 9), (9, 9)]
    [(1, 2), (3, 3), (10, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/sante-publique-securite-chaine-alimentaire-envir/2011/2011024172#art:4~2: amending text
theorem art_repeat_1957cae41a88 : RepeatDefect [(1, 4), (4, 5), (5, 6), (6, 7), (7, 9)]
    [(3, 4), (5, 5), (7, 6), (9, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/sante-publique-securite-chaine-alimentaire-envir/2011/2011024195#art:2~2: amending text
theorem art_repeat_bb7a67063937 : RepeatDefect [(1, 2), (2, 4), (4, 6), (6, 9)]
    [(1, 2), (4, 4), (7, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/sante-publique-securite-chaine-alimentaire-envir/2013/2013024058#art:1~2: second text, amending text
theorem art_repeat_c1d860d2ff65 : RepeatDefect [(1, 1), (1, 3), (3, 5), (5, 5)]
    [(0, 1), (3, 3), (6, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/sante-publique-securite-chaine-alimentaire-envir/2013/2013203272#art:2~2: amending text
theorem art_repeat_e29e2619ff62 : RepeatDefect [(1, 2), (2, 3), (3, 4), (4, 5), (5, 8)]
    [(1, 2), (3, 3), (5, 4), (7, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/sante-publique-securite-chaine-alimentaire-envir/2015/2015024151#art:3~2: amending text
theorem art_repeat_de1b05cb0dcf : RepeatDefect [(1, 3), (3, 5), (5, 6), (6, 9), (9, 10)]
    [(2, 3), (5, 5), (7, 6), (11, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/sante-publique-securite-chaine-alimentaire-envir/2019/2019011845#art:15~2: suffix or variant, versions
theorem art_repeat_e75f3ff3dfd2 : RepeatDefect [(1, 15), (15, 28), (28, 29), (29, 45)]
    [(14, 15), (28, 28), (30, 29)] := repeatDefect _ _ (by decide +kernel)
-- arrete/securite-sociale-emploi-travail-concertation-soc/2013/2013200622#art:6~2: amending text
theorem art_repeat_a2f4c84f9e51 : RepeatDefect [(1, 6), (6, 11)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/securite-sociale/2003/2003022503#art:3~2: amending text
theorem art_repeat_31078c40de33 : RepeatDefect [(1, 3), (3, 5), (5, 6)]
    [(2, 3), (5, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/securite-sociale/2006/2006022510#art:2~2: versions
theorem art_repeat_37323d878dca : RepeatDefect [(1, 2), (2, 37)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/securite-sociale/2006/2006023198#art:2~2: second text
theorem art_repeat_83fb3e0d4321 : RepeatDefect [(1, 2), (2, 18), (20, 37)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/securite-sociale/2006/2007022052#art:2~2: versions (+ 1 more)
theorem art_repeat_89b181e87910 : RepeatDefect [(1, 2), (2, 38)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/securite-sociale/2006/2007022053#art:2~2: amending text
theorem art_repeat_f674709b4075 : RepeatDefect [(1, 2), (2, 39)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/securite-sociale/2007/2007022134#art:2~2: amending text
theorem art_repeat_62652b7c7794 : RepeatDefect [(1, 2), (2, 3), (3, 4), (4, 7)]
    [(1, 2), (3, 3), (5, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/securite-sociale/2007/2007022747#art:1~2: second text, amending text
theorem art_repeat_4c75301acea5 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 8)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/securite-sociale/2007/2007023303#art:1~2: second text, amending text
theorem art_repeat_2d5465678fa1 : RepeatDefect [(1, 1), (1, 4), (4, 5)]
    [(0, 1), (4, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/securite-sociale/2011/2011022043#art:1~2: second text, amending text
theorem art_repeat_3cdb16aea2cc : RepeatDefect [(1, 1), (1, 3), (3, 5), (5, 8)]
    [(0, 1), (3, 3), (6, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/securite-sociale/2013/2013202686#art:2~2: annex
theorem art_repeat_7aa5dcd1a0c3 : RepeatDefect [(1, 2), (2, 18), (20, 22), (24, 28)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/securite-sociale/2014/2014022088#art:1~2: second text, amending text (+ 2 more)
theorem art_repeat_9ab1ee70de5d : RepeatDefect [(1, 1), (1, 4), (4, 7)]
    [(0, 1), (4, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/securite-sociale/2015/2015022310#art:3~2: amending text
theorem art_repeat_e1aa23b0ede1 : RepeatDefect [(1, 3), (3, 6), (6, 7), (7, 8), (8, 10)]
    [(2, 3), (6, 6), (8, 7), (10, 8)] := repeatDefect _ _ (by decide +kernel)
-- arrete/securite-sociale/2020/2020041295#art:9~2: versions
theorem art_repeat_70e85653c728 : RepeatDefect [(1, 9), (9, 10), (10, 75)]
    [(8, 9), (10, 10)] := repeatDefect _ _ (by decide +kernel)
-- arrete/securite-sociale/2020/2020041340#art:20~2: versions
theorem art_repeat_d7778296853e : RepeatDefect [(1, 20), (20, 33)]
    [(19, 20)] := repeatDefect _ _ (by decide +kernel)
-- arrete/securite-sociale/2024/2024002838#art:4~2: amending text
theorem art_repeat_bbdb24182035 : RepeatDefect [(1, 4), (4, 5), (5, 8)]
    [(3, 4), (5, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/strategie-appui/2017/2017031612#art:3~2: amending text
theorem art_repeat_1bbcbbf23ead : RepeatDefect [(1, 3), (3, 4), (4, 11)]
    [(2, 3), (4, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/technologie-information-communication/2012/2012002029#art:1~2: second text, amending text
theorem art_repeat_fbd2ebd0faee : RepeatDefect [(1, 1), (1, 5), (5, 6)]
    [(0, 1), (5, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/wallonia-service/2008/2008203395#art:1~2: second text, amending text
theorem art_repeat_06133cd8ab5a : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 7)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/wallonia-service/2010/2010200129#art:2~2: amending text
theorem art_repeat_b4e8b850d206 : RepeatDefect [(1, 2), (2, 11), (11, 13)]
    [(1, 2), (11, 11)] := repeatDefect _ _ (by decide +kernel)
-- arrete/wallonia-service/2012/2012200695#art:1~2: second text, amending text
theorem art_repeat_bb094aec28ac : RepeatDefect [(1, 1), (1, 2), (2, 5), (7, 7)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/wallonia-service/2015/2015027210#art:1~2: second text, amending text
theorem art_repeat_0cea73b98499 : RepeatDefect [(1, 1), (1, 2), (2, 14)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/wallonia-service/2017/2017206853#art:21~2: amending text
theorem art_repeat_510173e84bc2 : RepeatDefect [(1, 19), (21, 21), (21, 22), (25, 27), (29, 35), (37, 40)]
    [(19, 21)] := repeatDefect _ _ (by decide +kernel)
-- arrete/wallonia-service/2019/2019041354#art:55~2: suffix or variant
theorem art_repeat_7d91dc7067e6 : RepeatDefect [(1, 55), (55, 175)]
    [(54, 55)] := repeatDefect _ _ (by decide +kernel)
-- arrete/wallonia-service/2019/2019202332#art:2~2: suffix or variant
theorem art_repeat_e87e98e53327 : RepeatDefect [(1, 2), (2, 26)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/wallonia-service/2019/2019203007#art:11~2: suffix or variant
theorem art_repeat_0062fe0e639b : RepeatDefect [(1, 11), (11, 21)]
    [(10, 11)] := repeatDefect _ _ (by decide +kernel)
-- arrete/wallonia-service/2020/2020015358#art:16~2: versions
theorem art_repeat_2ee81bc121ba : RepeatDefect [(1, 16), (16, 21), (21, 26), (26, 29)]
    [(15, 16), (21, 21), (27, 26)] := repeatDefect _ _ (by decide +kernel)
-- arrete/wallonia-service/2023/2023047551#art:22~2: amending text
theorem art_repeat_3e83e4dc8794 : RepeatDefect [(1, 22), (22, 23), (23, 28)]
    [(21, 22), (23, 23)] := repeatDefect _ _ (by decide +kernel)
-- arrete/wallonia-service/2024/2024203791#art:9~2: amending text
theorem art_repeat_a98a101d7d9e : RepeatDefect [(1, 9), (9, 13), (13, 15), (15, 19)]
    [(8, 9), (13, 13), (16, 15)] := repeatDefect _ _ (by decide +kernel)
-- autre/affaires-economiques/1971/1971072008#art:25~2: suffix or variant
theorem art_repeat_1abd4c94f347 : RepeatDefect [(1, 25), (25, 99)]
    [(24, 25)] := repeatDefect _ _ (by decide +kernel)
-- autre/affaires-etrangeres-commerce-exterieur-cooperati/2013/2014A15009#art:39~2: suffix or variant
theorem art_repeat_636b719dc40f : RepeatDefect [(1, 39), (39, 65), (65, 92)]
    [(38, 39), (65, 65)] := repeatDefect _ _ (by decide +kernel)
-- autre/communaute-flamande/1996/1996035911#art:5~2: suffix or variant
theorem art_repeat_211815989c66 : RepeatDefect [(1, 5), (5, 24)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- autre/communications/1994/1994121651#art:50~2: repealed or reserved item
theorem art_repeat_a835024d3435 : RepeatDefect [(1, 50), (50, 52)]
    [(49, 50)] := repeatDefect _ _ (by decide +kernel)
-- autre/cour-arbitrage/1998/1998021485#art:6~2: amending text
theorem art_repeat_61ba71dfdd91 : RepeatDefect [(6, 6), (6, 6)]
    [(0, 6)] := repeatDefect _ _ (by decide +kernel)
-- autre/cour-arbitrage/1999/1999021294#art:4~2: amending text
theorem art_repeat_0a3c5063077b : RepeatDefect [(2, 4), (4, 4)]
    [(2, 4)] := repeatDefect _ _ (by decide +kernel)
-- autre/cour-constitutionnelle/2025/2025006611#art:3~2: amending text
theorem art_repeat_9a435933ce4b : RepeatDefect [(3, 3), (3, 3)]
    [(0, 3)] := repeatDefect _ _ (by decide +kernel)
-- autre/cour-constitutionnelle/2025/2026000188#par:2~2: second text
theorem art_repeat_bb1028871675 : RepeatDefect [(2, 2), (2, 7)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- autre/defense-nationale/1994/1994007162#art:97~2: versions
theorem art_repeat_460e7cf4a047 : RepeatDefect [(1, 97), (97, 103)]
    [(96, 97)] := repeatDefect _ _ (by decide +kernel)
-- autre/economie-pme-classes-moyennes-energie/2006/2006011078#art:1~2: second text
theorem art_repeat_e8b12ae79192 : RepeatDefect [(1, 1), (1, 17)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- autre/emploi-travail/1988/1988050250#art:3~2: versions
theorem art_repeat_ae750e144aa1 : RepeatDefect [(1, 3), (3, 8), (8, 11)]
    [(2, 3), (8, 8)] := repeatDefect _ _ (by decide +kernel)
-- autre/finances/1996/1996122451#art:62~2: versions
theorem art_repeat_7775d48341c9 : RepeatDefect [(1, 18), (20, 62), (62, 65), (65, 91)]
    [(60, 62), (64, 65)] := repeatDefect _ _ (by decide +kernel)
-- autre/french-community/1995/1995029553#art:8~2: versions
theorem art_repeat_4817b93ecd38 : RepeatDefect [(1, 8), (8, 46)]
    [(7, 8)] := repeatDefect _ _ (by decide +kernel)
-- autre/justel/1851/1851121650#art:8~2: suffix or variant
theorem art_repeat_ce5eabe36ffe : RepeatDefect [(1, 8), (8, 146)]
    [(7, 8)] := repeatDefect _ _ (by decide +kernel)
-- autre/justel/1921/1921062701#art:58~2: suffix or variant
theorem art_repeat_a7a2a306d43c : RepeatDefect [(1, 58), (58, 58), (58, 58), (58, 58), (58, 58), (58, 58), (58, 58), (58, 58), (58, 58), (58, 58), (58, 58), (58, 58), (58, 61)]
    [(57, 58), (58, 58), (59, 58), (60, 58), (61, 58), (62, 58), (63, 58), (64, 58), (65, 58), (66, 58), (67, 58), (68, 58)] := repeatDefect _ _ (by decide +kernel)
-- autre/justel/1927/1927030201#art:112~2: suffix or variant, versions, repealed or reserved item
theorem art_repeat_817327c81f81 : RepeatDefect [(1, 112), (112, 112), (112, 112), (112, 125), (127, 129), (129, 129), (131, 162), (162, 171), (173, 173), (173, 175), (177, 178), (180, 201), (201, 201), (201, 201), (201, 201), (201, 201), (201, 201), (201, 201), (201, 201), (201, 202), (202, 202), (202, 202), (202, 202), (202, 202), (202, 202), (202, 202), (202, 202), (202, 203), (203, 204), (206, 212)]
    [(111, 112), (112, 112), (113, 112), (130, 129), (163, 162), (174, 173), (201, 201), (202, 201), (203, 201), (204, 201), (205, 201), (206, 201), (207, 201), (208, 201), (210, 202), (211, 202), (212, 202), (213, 202), (214, 202), (215, 202), (216, 202), (217, 202), (219, 203)] := repeatDefect _ _ (by decide +kernel)
-- autre/justel/1939/1939121901#art:1~2: suffix or variant
theorem art_repeat_338c4c9ce591 : RepeatDefect [(1, 1), (1, 185)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- autre/justel/1953/1953040380#art:9~2: versions
theorem art_repeat_de3c35cd7215 : RepeatDefect [(1, 9), (9, 9), (9, 9), (9, 11), (11, 14), (14, 14), (14, 14), (14, 16), (16, 20), (20, 23), (23, 24), (24, 25), (25, 26), (26, 26), (26, 26), (26, 27), (27, 27), (27, 27), (27, 29), (29, 32), (32, 33), (33, 34), (34, 35), (35, 36), (36, 37), (37, 38), (38, 39), (39, 40), (40, 41), (41, 42), (42, 43), (43, 44), (44, 45), (45, 46), (46, 47), (47, 49), (49, 54)]
    [(8, 9), (9, 9), (10, 9), (13, 11), (17, 14), (18, 14), (19, 14), (22, 16), (27, 20), (31, 23), (33, 24), (35, 25), (37, 26), (38, 26), (39, 26), (41, 27), (42, 27), (43, 27), (46, 29), (50, 32), (52, 33), (54, 34), (56, 35), (58, 36), (60, 37), (62, 38), (64, 39), (66, 40), (68, 41), (70, 42), (72, 43), (74, 44), (76, 45), (78, 46), (80, 47), (83, 49)] := repeatDefect _ _ (by decide +kernel)
-- autre/justel/1968/1968031501#art:75~2: versions
theorem art_repeat_351fff09f78a : RepeatDefect [(1, 75), (75, 82)]
    [(74, 75)] := repeatDefect _ _ (by decide +kernel)
-- autre/justel/1969/1969071104#art:2~2: versions
theorem art_repeat_c01f89de6ebb : RepeatDefect [(1, 2), (2, 6), (6, 7), (7, 10), (10, 16)]
    [(1, 2), (6, 6), (8, 7), (12, 10)] := repeatDefect _ _ (by decide +kernel)
-- autre/justel/1971/1971070607#art:3~2: versions
theorem art_repeat_5040959c61e5 : RepeatDefect [(1, 3), (3, 29)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- autre/justel/1977/1977011305#art:4~2: suffix or variant
theorem art_repeat_ec0e473053c0 : RepeatDefect [(1, 4), (4, 6), (6, 6), (6, 7)]
    [(3, 4), (6, 6), (7, 6)] := repeatDefect _ _ (by decide +kernel)
-- autre/justice/2012/2012009024#art:21~2: versions (+ 1 more)
theorem art_repeat_c38eb9c7d6c2 : RepeatDefect [(21, 21), (21, 21)]
    [(0, 21)] := repeatDefect _ _ (by decide +kernel)
-- autre/mobilite-transports-region-bruxelles-capitale-re/2013/2013A31976#art:20~2: suffix or variant
theorem art_repeat_84ec66e35f8c : RepeatDefect [(1, 20), (20, 25)]
    [(19, 20)] := repeatDefect _ _ (by decide +kernel)
-- autre/mobilite-transports/2014/2014A14282#art:40~2: suffix or variant
theorem art_repeat_c1be2f894ebc : RepeatDefect [(1, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 47)]
    [(39, 40), (40, 40), (41, 40), (42, 40), (43, 40), (44, 40), (45, 40), (46, 40)] := repeatDefect _ _ (by decide +kernel)
-- autre/mobilite-transports/2022/2022A43143#art:40~2: suffix or variant
theorem art_repeat_deb4498a9333 : RepeatDefect [(40, 40), (40, 40)]
    [(0, 40)] := repeatDefect _ _ (by decide +kernel)
-- autre/premier-ministre/1984/1985021279#art:14~2: versions
theorem art_repeat_1dcf621f3413 : RepeatDefect [(1, 14), (14, 20)]
    [(13, 14)] := repeatDefect _ _ (by decide +kernel)
-- circulaire/justice/2018/2018014074#art:8~2: versions (+ 2 more)
theorem art_repeat_dba4d566d142 : RepeatDefect [(8, 8), (8, 8)]
    [(0, 8)] := repeatDefect _ _ (by decide +kernel)
-- circulaire/region-wallonne/1994/1994801583#art:1~2: suffix or variant
theorem art_repeat_3daa76f8e522 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 1), (1, 1)]
    [(0, 1), (1, 1), (2, 1), (3, 1)] := repeatDefect _ _ (by decide +kernel)
-- code/electoral#art:210~2: suffix or variant
theorem art_repeat_56e4e87a9c6e : RepeatDefect [(1, 210), (210, 241)]
    [(209, 210)] := repeatDefect _ _ (by decide +kernel)
-- code/instruction-criminelle/livre-1#art:47~2: suffix or variant
theorem art_repeat_06febb6e9eb7 : RepeatDefect [(8, 47), (47, 47), (47, 47), (47, 47), (47, 47), (47, 90), (90, 90), (90, 90), (90, 90), (90, 90), (90, 90), (90, 112), (112, 112), (112, 136)]
    [(39, 47), (40, 47), (41, 47), (42, 47), (43, 47), (87, 90), (88, 90), (89, 90), (90, 90), (91, 90), (92, 90), (115, 112), (116, 112)] := repeatDefect _ _ (by decide +kernel)
-- code/judiciaire#art:500-999/art:991~2: suffix or variant
theorem art_repeat_f85a7df678a8 : RepeatDefect [(500, 991), (991, 999)]
    [(491, 991)] := repeatDefect _ _ (by decide +kernel)
-- code/judiciaire#art:1000-1499/art:1322~2: suffix or variant
theorem art_repeat_88bdb5aa1f6e : RepeatDefect [(1000, 1322), (1322, 1322), (1322, 1322), (1322, 1322), (1322, 1344), (1344, 1344), (1344, 1385), (1385, 1385), (1385, 1385), (1385, 1385), (1385, 1385), (1385, 1385), (1385, 1385), (1385, 1385), (1385, 1499)]
    [(322, 1322), (323, 1322), (324, 1322), (325, 1322), (348, 1344), (349, 1344), (391, 1385), (392, 1385), (393, 1385), (394, 1385), (395, 1385), (396, 1385), (397, 1385), (398, 1385)] := repeatDefect _ _ (by decide +kernel)
-- code/justel/1854/1854121950#art:1~2: versions, repealed or reserved item
theorem art_repeat_b96a6c6c42a6 : RepeatDefect [(1, 1), (1, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 6), (6, 7), (7, 7), (7, 8), (8, 8), (8, 9), (9, 9), (9, 10), (10, 10), (10, 11), (11, 12), (12, 12), (12, 13), (13, 14), (14, 14), (14, 15), (15, 16), (16, 16), (16, 17), (17, 17), (17, 18), (18, 18), (18, 19), (19, 20), (20, 20), (20, 21), (21, 21), (21, 23), (23, 23), (23, 36), (36, 37), (37, 38), (38, 38), (38, 44), (44, 45), (45, 48), (48, 53), (53, 56), (56, 57), (57, 58), (58, 60), (60, 61), (61, 63), (63, 76), (76, 79), (79, 79), (79, 80), (80, 81), (81, 90), (90, 92), (92, 101), (101, 103), (103, 106), (106, 107), (107, 111), (111, 112), (112, 115), (115, 116), (116, 120), (120, 120), (120, 121), (121, 121), (121, 122), (122, 122), (122, 122), (122, 123), (123, 123), (123, 124), (124, 124), (124, 125), (125, 125), (125, 126), (126, 126), (126, 127), (127, 127), (127, 128), (128, 129), (129, 129), (129, 130), (130, 130), (130, 131), (131, 131), (131, 132), (132, 133), (133, 133), (133, 134), (134, 134), (134, 135), (135, 135), (135, 136), (136, 136), (136, 137), (137, 137), (137, 138), (138, 138), (138, 139), (139, 139), (139, 140), (140, 140), (140, 141), (141, 141), (141, 142), (142, 142), (142, 143), (143, 143), (143, 144), (144, 144), (144, 145), (145, 145), (145, 146), (146, 146), (146, 147), (147, 148), (148, 149), (149, 150), (150, 151), (151, 154), (154, 154), (154, 155), (155, 155), (155, 156), (156, 156), (156, 157), (157, 157), (157, 158), (158, 158), (158, 159), (159, 160), (160, 161), (161, 161), (161, 162), (162, 162), (162, 163), (163, 163), (163, 164), (164, 164), (164, 165), (165, 165), (165, 165), (165, 166), (166, 166), (166, 166), (166, 167), (167, 167), (167, 168), (168, 169), (169, 169), (169, 169), (169, 170), (170, 170), (170, 172), (172, 173), (173, 174), (174, 175), (175, 176), (176, 177), (177, 178), (178, 179), (179, 181), (181, 183), (183, 208)]
    [(0, 1), (4, 4), (5, 4), (7, 5), (8, 5), (10, 6), (11, 6), (13, 7), (14, 7), (16, 8), (17, 8), (19, 9), (20, 9), (22, 10), (23, 10), (25, 11), (27, 12), (28, 12), (30, 13), (32, 14), (33, 14), (35, 15), (37, 16), (38, 16), (40, 17), (41, 17), (43, 18), (44, 18), (46, 19), (48, 20), (49, 20), (51, 21), (52, 21), (55, 23), (56, 23), (70, 36), (72, 37), (74, 38), (75, 38), (82, 44), (84, 45), (88, 48), (94, 53), (98, 56), (100, 57), (102, 58), (105, 60), (107, 61), (110, 63), (124, 76), (128, 79), (129, 79), (131, 80), (133, 81), (143, 90), (146, 92), (156, 101), (159, 103), (163, 106), (165, 107), (170, 111), (172, 112), (176, 115), (178, 116), (183, 120), (184, 120), (186, 121), (187, 121), (189, 122), (190, 122), (191, 122), (193, 123), (194, 123), (196, 124), (197, 124), (199, 125), (200, 125), (202, 126), (203, 126), (205, 127), (206, 127), (208, 128), (210, 129), (211, 129), (213, 130), (214, 130), (216, 131), (217, 131), (219, 132), (221, 133), (222, 133), (224, 134), (225, 134), (227, 135), (228, 135), (230, 136), (231, 136), (233, 137), (234, 137), (236, 138), (237, 138), (239, 139), (240, 139), (242, 140), (243, 140), (245, 141), (246, 141), (248, 142), (249, 142), (251, 143), (252, 143), (254, 144), (255, 144), (257, 145), (258, 145), (260, 146), (261, 146), (263, 147), (265, 148), (267, 149), (269, 150), (271, 151), (275, 154), (276, 154), (278, 155), (279, 155), (281, 156), (282, 156), (284, 157), (285, 157), (287, 158), (288, 158), (290, 159), (292, 160), (294, 161), (295, 161), (297, 162), (298, 162), (300, 163), (301, 163), (303, 164), (304, 164), (306, 165), (307, 165), (308, 165), (310, 166), (311, 166), (312, 166), (314, 167), (315, 167), (317, 168), (319, 169), (320, 169), (321, 169), (323, 170), (324, 170), (327, 172), (329, 173), (331, 174), (333, 175), (335, 176), (337, 177), (339, 178), (341, 179), (344, 181), (347, 183)] := repeatDefect _ _ (by decide +kernel)
-- code/justel/1967/1967101053#art:331~2: suffix or variant, versions
theorem art_repeat_cfe3e1dfcf5f : RepeatDefect [(58, 331), (331, 363), (363, 383), (383, 391), (391, 392), (392, 392), (392, 508), (508, 508), (508, 508), (508, 508), (508, 508), (508, 508), (508, 508), (508, 508), (508, 508), (508, 508), (508, 508), (508, 555), (555, 555)]
    [(273, 331), (306, 363), (327, 383), (336, 391), (338, 392), (339, 392), (456, 508), (457, 508), (458, 508), (459, 508), (460, 508), (461, 508), (462, 508), (463, 508), (464, 508), (465, 508), (466, 508), (514, 555)] := repeatDefect _ _ (by decide +kernel)
-- code/justel/1967/1967101055#art:764~2: versions, suffix or variant
theorem art_repeat_ecb1a48b05ad : RepeatDefect [(664, 764), (764, 780), (780, 1004), (1004, 1385), (1385, 1385)]
    [(100, 764), (117, 780), (342, 1004), (724, 1385)] := repeatDefect _ _ (by decide +kernel)
-- code/justel/1967/1967101056#art:1394~2: suffix or variant
theorem art_repeat_a987d4eb37aa : RepeatDefect [(1386, 1394), (1394, 1395), (1395, 1398), (1398, 1447), (1447, 1675)]
    [(8, 1394), (10, 1395), (14, 1398), (64, 1447)] := repeatDefect _ _ (by decide +kernel)
-- code/penal#art:37~2: suffix or variant
theorem art_repeat_cdff450ffc5d : RepeatDefect [(1, 37), (37, 433), (433, 433), (433, 433), (433, 433), (433, 433), (433, 566)]
    [(36, 37), (433, 433), (434, 433), (435, 433), (436, 433), (437, 433)] := repeatDefect _ _ (by decide +kernel)
-- convention/justel/1973/1973100550#art:101~2: versions
theorem art_repeat_b0c594a47d01 : RepeatDefect [(1, 101), (101, 178)]
    [(100, 101)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/1990/1990029980#art:100~2: suffix or variant
theorem art_repeat_138ec4efa28a : RepeatDefect [(1, 100), (100, 203)]
    [(99, 100)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/1991/1991035535#art:56~2: suffix or variant
theorem art_repeat_c3799df91949 : RepeatDefect [(1, 56), (56, 56), (56, 99), (99, 104)]
    [(55, 56), (56, 56), (100, 99)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/1991/1991036118#art:7~2: suffix or variant
theorem art_repeat_f48ed1127599 : RepeatDefect [(1, 7), (7, 23), (23, 25), (25, 32), (32, 32), (32, 32), (32, 32), (32, 32), (32, 49)]
    [(6, 7), (23, 23), (26, 25), (34, 32), (35, 32), (36, 32), (37, 32), (38, 32)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/1992/1992035567#art:29~2: suffix or variant
theorem art_repeat_1e20b5ba508d : RepeatDefect [(1, 29), (29, 29), (29, 29), (29, 29), (29, 29), (29, 29), (29, 29), (29, 71)]
    [(28, 29), (29, 29), (30, 29), (31, 29), (32, 29), (33, 29), (34, 29)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/1994/1994035460#art:8~2: suffix or variant (+ 1 more)
theorem art_repeat_2f250185fed1 : RepeatDefect [(1, 8), (8, 21)]
    [(7, 8)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/1994/1994036049#art:196~2: suffix or variant
theorem art_repeat_7b7177a57ec2 : RepeatDefect [(1, 196), (196, 369)]
    [(195, 196)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/1995/1995035716#art:4~2: suffix or variant
theorem art_repeat_b8a2464227ee : RepeatDefect [(4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4)]
    [(0, 4), (1, 4), (2, 4), (3, 4), (4, 4), (5, 4), (6, 4), (7, 4), (8, 4), (9, 4), (10, 4), (11, 4), (12, 4), (13, 4), (14, 4), (15, 4), (16, 4)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/1995/1995036290#art:35~2: suffix or variant
theorem art_repeat_fad76ad22939 : RepeatDefect [(1, 35), (35, 35), (35, 51)]
    [(34, 35), (35, 35)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/1997/1997035456#art:12~2: suffix or variant
theorem art_repeat_56af282f1d52 : RepeatDefect [(1, 12), (12, 13), (13, 13), (13, 14), (14, 14), (14, 20), (20, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 36), (36, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 37), (37, 67), (67, 111), (111, 111), (111, 111), (111, 195)]
    [(11, 12), (13, 13), (14, 13), (16, 14), (17, 14), (24, 20), (38, 33), (39, 33), (40, 33), (41, 33), (42, 33), (46, 36), (48, 37), (49, 37), (50, 37), (51, 37), (52, 37), (53, 37), (54, 37), (55, 37), (56, 37), (57, 37), (58, 37), (59, 37), (60, 37), (61, 37), (62, 37), (63, 37), (64, 37), (65, 37), (66, 37), (67, 37), (68, 37), (69, 37), (70, 37), (71, 37), (72, 37), (73, 37), (74, 37), (75, 37), (76, 37), (77, 37), (78, 37), (79, 37), (80, 37), (81, 37), (82, 37), (83, 37), (84, 37), (85, 37), (86, 37), (87, 37), (88, 37), (89, 37), (90, 37), (91, 37), (92, 37), (93, 37), (94, 37), (95, 37), (96, 37), (97, 37), (98, 37), (99, 37), (100, 37), (101, 37), (102, 37), (103, 37), (104, 37), (105, 37), (106, 37), (107, 37), (108, 37), (109, 37), (110, 37), (111, 37), (112, 37), (113, 37), (114, 37), (115, 37), (116, 37), (117, 37), (118, 37), (119, 37), (120, 37), (121, 37), (122, 37), (123, 37), (124, 37), (125, 37), (126, 37), (127, 37), (128, 37), (129, 37), (160, 67), (205, 111), (206, 111), (207, 111)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/1997/1998035223#art:3~2: suffix or variant
theorem art_repeat_57725e5327b9 : RepeatDefect [(1, 3), (3, 13)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/1998/1998035312#art:8~2: suffix or variant
theorem art_repeat_daba917cf125 : RepeatDefect [(1, 8), (8, 8), (8, 8), (8, 8), (8, 10)]
    [(7, 8), (8, 8), (9, 8), (10, 8)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/1998/1998035668#art:17~2: suffix or variant
theorem art_repeat_b087054b7dd4 : RepeatDefect [(1, 17), (17, 17), (17, 17), (17, 17), (17, 27), (27, 27), (27, 27), (27, 27), (27, 27), (27, 28), (28, 44), (44, 45), (45, 45), (45, 45), (45, 45), (45, 45), (45, 45), (45, 49)]
    [(16, 17), (17, 17), (18, 17), (19, 17), (30, 27), (31, 27), (32, 27), (33, 27), (34, 27), (36, 28), (53, 44), (55, 45), (56, 45), (57, 45), (58, 45), (59, 45), (60, 45)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/1998/1999035335#art:65~2: suffix or variant
theorem art_repeat_5195435622c8 : RepeatDefect [(1, 65), (65, 71), (71, 79), (79, 205)]
    [(64, 65), (71, 71), (80, 79)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/1999/1999035652#art:9~2: suffix or variant
theorem art_repeat_b3fd1199dc04 : RepeatDefect [(1, 9), (9, 39), (39, 75), (75, 91), (91, 91), (91, 91), (91, 91), (91, 91), (91, 91), (91, 91), (91, 91), (91, 91), (91, 91), (91, 91), (91, 91), (91, 91), (91, 91), (91, 91), (91, 91), (91, 91), (91, 91), (91, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 134), (134, 134), (134, 134), (134, 134), (134, 134), (134, 135), (135, 135), (135, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 145), (145, 147), (147, 148), (148, 148), (148, 148), (148, 148), (148, 148), (148, 148), (148, 148), (148, 148), (148, 148), (148, 148), (148, 148), (148, 148), (148, 148), (148, 148), (148, 148), (148, 148), (148, 148), (148, 148), (148, 148), (148, 148), (148, 148), (148, 148), (148, 148), (148, 148), (148, 148), (148, 148), (148, 148), (148, 148), (148, 148), (148, 148), (148, 148), (148, 148), (148, 148), (148, 148), (148, 148), (148, 151), (151, 158), (158, 158), (158, 158), (158, 204)]
    [(8, 9), (39, 39), (76, 75), (93, 91), (94, 91), (95, 91), (96, 91), (97, 91), (98, 91), (99, 91), (100, 91), (101, 91), (102, 91), (103, 91), (104, 91), (105, 91), (106, 91), (107, 91), (108, 91), (109, 91), (110, 91), (153, 133), (154, 133), (155, 133), (156, 133), (157, 133), (158, 133), (159, 133), (160, 133), (161, 133), (162, 133), (163, 133), (164, 133), (165, 133), (166, 133), (167, 133), (168, 133), (169, 133), (170, 133), (171, 133), (172, 133), (173, 133), (174, 133), (175, 133), (176, 133), (177, 133), (178, 133), (179, 133), (180, 133), (181, 133), (182, 133), (183, 133), (184, 133), (185, 133), (186, 133), (187, 133), (188, 133), (189, 133), (190, 133), (191, 133), (192, 133), (193, 133), (194, 133), (195, 133), (196, 133), (197, 133), (198, 133), (199, 133), (200, 133), (201, 133), (202, 133), (203, 133), (204, 133), (205, 133), (206, 133), (207, 133), (208, 133), (209, 133), (210, 133), (211, 133), (212, 133), (213, 133), (214, 133), (215, 133), (216, 133), (217, 133), (218, 133), (219, 133), (220, 133), (221, 133), (222, 133), (223, 133), (224, 133), (225, 133), (226, 133), (227, 133), (228, 133), (229, 133), (231, 134), (232, 134), (233, 134), (234, 134), (235, 134), (237, 135), (238, 135), (249, 145), (250, 145), (251, 145), (252, 145), (253, 145), (254, 145), (255, 145), (256, 145), (257, 145), (260, 147), (262, 148), (263, 148), (264, 148), (265, 148), (266, 148), (267, 148), (268, 148), (269, 148), (270, 148), (271, 148), (272, 148), (273, 148), (274, 148), (275, 148), (276, 148), (277, 148), (278, 148), (279, 148), (280, 148), (281, 148), (282, 148), (283, 148), (284, 148), (285, 148), (286, 148), (287, 148), (288, 148), (289, 148), (290, 148), (291, 148), (292, 148), (293, 148), (294, 148), (295, 148), (296, 148), (300, 151), (308, 158), (309, 158), (310, 158)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/1999/1999035843#art:33~2: suffix or variant
theorem art_repeat_aa335529c982 : RepeatDefect [(1, 33), (33, 33), (33, 35), (35, 38)]
    [(32, 33), (33, 33), (36, 35)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2000/2001035244#art:6~2: suffix or variant
theorem art_repeat_5759944bfb49 : RepeatDefect [(1, 6), (6, 9), (9, 12), (12, 12), (12, 22)]
    [(5, 6), (9, 9), (13, 12), (14, 12)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2002/2002035603#art:3~2: suffix or variant
theorem art_repeat_7423550d2a44 : RepeatDefect [(1, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 5), (5, 8), (8, 11), (11, 11), (11, 13), (13, 13), (13, 13), (13, 18)]
    [(2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (7, 3), (8, 3), (9, 3), (10, 3), (13, 5), (17, 8), (21, 11), (22, 11), (25, 13), (26, 13), (27, 13)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2002/2002035892#art:7~2: suffix or variant
theorem art_repeat_b474470379c7 : RepeatDefect [(1, 7), (7, 23)]
    [(6, 7)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2002/2003035124#art:1~2: suffix or variant
theorem art_repeat_ce77d035383f : RepeatDefect [(1, 1), (1, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 25)]
    [(0, 1), (13, 13), (14, 13), (15, 13), (16, 13), (17, 13)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2003/2003035259#art:1~2: suffix or variant
theorem art_repeat_997761293839 : RepeatDefect [(1, 1), (1, 7), (7, 7), (7, 14)]
    [(0, 1), (7, 7), (8, 7)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2003/2003035552#art:18~2: suffix or variant
theorem art_repeat_c93e484b339a : RepeatDefect [(1, 18), (18, 18), (18, 18), (18, 19)]
    [(17, 18), (18, 18), (19, 18)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2003/2003035868#art:9~2: suffix or variant
theorem art_repeat_acf60e20a81a : RepeatDefect [(1, 9), (9, 9), (9, 53), (53, 63), (63, 174)]
    [(8, 9), (9, 9), (54, 53), (65, 63)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2003/2003035939#art:5~2: suffix or variant
theorem art_repeat_9c5877cbc889 : RepeatDefect [(1, 5), (5, 43)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2003/2004035090#art:34~2: suffix or variant
theorem art_repeat_0adabb1eb2d1 : RepeatDefect [(1, 34), (34, 34), (34, 34), (34, 34), (34, 34), (34, 34), (34, 43), (43, 43), (43, 45), (45, 45), (45, 45), (45, 45), (45, 47), (47, 53), (53, 53), (53, 53), (53, 54), (54, 56), (56, 68), (68, 73), (73, 79), (79, 83)]
    [(33, 34), (34, 34), (35, 34), (36, 34), (37, 34), (38, 34), (48, 43), (49, 43), (52, 45), (53, 45), (54, 45), (55, 45), (58, 47), (65, 53), (66, 53), (67, 53), (69, 54), (72, 56), (85, 68), (91, 73), (98, 79)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2004/2004035282#art:22~2: suffix or variant
theorem art_repeat_6d982a7cd8ca : RepeatDefect [(1, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 25), (25, 30)]
    [(21, 22), (22, 22), (23, 22), (24, 22), (25, 22), (26, 22), (27, 22), (28, 22), (29, 22), (30, 22), (34, 25)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2004/2004035799#art:6~2: suffix or variant
theorem art_repeat_25a20cfff2db : RepeatDefect [(1, 6), (6, 7), (7, 7), (7, 7), (7, 8), (8, 10), (10, 10), (10, 30)]
    [(5, 6), (7, 7), (8, 7), (9, 7), (11, 8), (14, 10), (15, 10)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2004/2004035828#art:9~2: suffix or variant
theorem art_repeat_7f41a068055a : RepeatDefect [(1, 9), (9, 10), (10, 10), (10, 12), (12, 16)]
    [(8, 9), (10, 10), (11, 10), (14, 12)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2004/2004035838#art:11~2: suffix or variant
theorem art_repeat_4c0b960eb0a7 : RepeatDefect [(1, 11), (11, 19)]
    [(10, 11)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2004/2004035865#art:4~2: suffix or variant
theorem art_repeat_c1ad03a269ba : RepeatDefect [(1, 4), (4, 4), (4, 17), (17, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 23), (23, 26)]
    [(3, 4), (4, 4), (18, 17), (24, 22), (25, 22), (26, 22), (27, 22), (28, 22), (29, 22), (30, 22), (31, 22), (32, 22), (33, 22), (34, 22), (35, 22), (36, 22), (37, 22), (38, 22), (39, 22), (40, 22), (41, 22), (42, 22), (43, 22), (44, 22), (45, 22), (46, 22), (48, 23)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2004/2004035898#art:1~2: suffix or variant
theorem art_repeat_9b411aadd5d0 : RepeatDefect [(1, 1), (1, 51)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2004/2004035909#art:11~2: suffix or variant
theorem art_repeat_e6d8941bbe2b : RepeatDefect [(1, 11), (11, 11), (11, 14), (14, 18), (18, 18), (18, 19), (19, 19), (19, 19), (19, 19), (19, 21), (21, 31), (33, 36)]
    [(10, 11), (11, 11), (15, 14), (20, 18), (21, 18), (23, 19), (24, 19), (25, 19), (26, 19), (29, 21)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2004/2004036200#art:2~2: suffix or variant
theorem art_repeat_fdf0aa29aba2 : RepeatDefect [(1, 2), (2, 5), (5, 5), (5, 6), (6, 6), (6, 6), (6, 6), (6, 6), (6, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 8), (8, 8), (8, 8), (8, 8), (8, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 18), (18, 18), (18, 21), (21, 21), (21, 21), (21, 21), (21, 21), (21, 23), (23, 23), (23, 23), (23, 23), (23, 23), (23, 23), (23, 26), (26, 38)]
    [(1, 2), (5, 5), (6, 5), (8, 6), (9, 6), (10, 6), (11, 6), (12, 6), (14, 7), (15, 7), (16, 7), (17, 7), (18, 7), (19, 7), (21, 8), (22, 8), (23, 8), (24, 8), (30, 13), (31, 13), (32, 13), (33, 13), (34, 13), (35, 13), (36, 13), (37, 13), (38, 13), (39, 13), (45, 18), (46, 18), (50, 21), (51, 21), (52, 21), (53, 21), (54, 21), (57, 23), (58, 23), (59, 23), (60, 23), (61, 23), (62, 23), (66, 26)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2004/2004036336#art:13~2: suffix or variant
theorem art_repeat_4b28ec024c5b : RepeatDefect [(1, 13), (13, 18)]
    [(12, 13)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2004/2004036380#art:4~2: suffix or variant
theorem art_repeat_d653d4dfa876 : RepeatDefect [(1, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 25), (25, 33), (33, 33), (33, 50), (50, 52), (52, 57), (57, 71), (71, 113), (113, 149), (149, 185), (185, 221), (221, 222), (222, 264), (264, 265), (265, 275), (275, 277)]
    [(3, 4), (4, 4), (5, 4), (6, 4), (7, 4), (8, 4), (9, 4), (10, 4), (11, 4), (12, 4), (13, 4), (35, 25), (44, 33), (45, 33), (63, 50), (66, 52), (72, 57), (87, 71), (130, 113), (167, 149), (204, 185), (241, 221), (243, 222), (286, 264), (288, 265), (299, 275)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2004/2004036491#art:12~2: suffix or variant
theorem art_repeat_3d4cb79d140b : RepeatDefect [(1, 12), (12, 12), (12, 12), (12, 12), (12, 12), (12, 12), (12, 12), (12, 12), (12, 12), (12, 12), (12, 14), (14, 14), (14, 15), (15, 15), (15, 15), (15, 19), (19, 20), (20, 29), (29, 29), (29, 32), (32, 33)]
    [(11, 12), (12, 12), (13, 12), (14, 12), (15, 12), (16, 12), (17, 12), (18, 12), (19, 12), (20, 12), (23, 14), (24, 14), (26, 15), (27, 15), (28, 15), (33, 19), (35, 20), (45, 29), (46, 29), (50, 32)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2006/2006035945#art:3~2: suffix or variant
theorem art_repeat_c2c4b612fcfd : RepeatDefect [(1, 3), (3, 4), (4, 4), (4, 6), (6, 7), (7, 8), (8, 8), (8, 9), (9, 9), (9, 10)]
    [(2, 3), (4, 4), (5, 4), (8, 6), (10, 7), (12, 8), (13, 8), (15, 9), (16, 9)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2006/2006036323#art:13~2: suffix or variant
theorem art_repeat_7d946287e26c : RepeatDefect [(1, 13), (13, 18), (20, 22)]
    [(12, 13)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2006/2006036937#art:12~2: suffix or variant
theorem art_repeat_4ba9e1267405 : RepeatDefect [(1, 12), (12, 15), (15, 15), (15, 19), (19, 19), (19, 19), (19, 19), (19, 69)]
    [(11, 12), (15, 15), (16, 15), (21, 19), (22, 19), (23, 19), (24, 19)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2006/2007035045#art:3~2: suffix or variant
theorem art_repeat_56e86309effa : RepeatDefect [(1, 3), (3, 5), (5, 7)]
    [(2, 3), (5, 5)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2007/2007035750#art:12~2: suffix or variant
theorem art_repeat_205309140d68 : RepeatDefect [(1, 12), (12, 21), (21, 28)]
    [(11, 12), (21, 21)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2007/2007036006#art:2~2: suffix or variant
theorem art_repeat_1ebc58f30341 : RepeatDefect [(1, 2), (2, 7), (7, 21), (21, 23)]
    [(1, 2), (7, 7), (22, 21)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2007/2007036095#art:19~2: suffix or variant
theorem art_repeat_65099763ab7c : RepeatDefect [(1, 19), (19, 53), (53, 53), (53, 56), (56, 66), (66, 77)]
    [(18, 19), (53, 53), (54, 53), (58, 56), (69, 66)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2007/2007036155#art:7~2: suffix or variant
theorem art_repeat_8c16c6bf89b4 : RepeatDefect [(1, 7), (7, 11), (11, 16)]
    [(6, 7), (11, 11)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2007/2007036173#art:4~2: suffix or variant
theorem art_repeat_356341d59baa : RepeatDefect [(1, 4), (4, 11), (11, 14), (14, 14), (14, 16), (16, 43)]
    [(3, 4), (11, 11), (15, 14), (16, 14), (19, 16)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2007/2007036209#art:15~2: suffix or variant
theorem art_repeat_411358a564d8 : RepeatDefect [(1, 15), (15, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 17), (17, 17), (17, 18), (18, 18), (18, 18), (18, 18), (18, 22), (22, 22), (22, 25)]
    [(14, 15), (16, 16), (17, 16), (18, 16), (19, 16), (20, 16), (22, 17), (23, 17), (25, 18), (26, 18), (27, 18), (28, 18), (33, 22), (34, 22)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2007/2007036482#art:197~2: suffix or variant
theorem art_repeat_20cdbbd49456 : RepeatDefect [(1, 197), (197, 198)]
    [(196, 197)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2007/2008035118#art:6~2: suffix or variant
theorem art_repeat_a270a9af6143 : RepeatDefect [(1, 6), (6, 7), (7, 12), (12, 13)]
    [(5, 6), (7, 7), (13, 12)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2008/2008036002#art:5~2: suffix or variant
theorem art_repeat_efc66389bf62 : RepeatDefect [(1, 5), (5, 40)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2008/2008036196#art:20~2: suffix or variant
theorem art_repeat_786cb1fbbecf : RepeatDefect [(1, 20), (20, 24)]
    [(19, 20)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2008/2008036273#art:4~2: suffix or variant
theorem art_repeat_c4cd8e5bb362 : RepeatDefect [(1, 4), (4, 4), (4, 4), (4, 4), (4, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 10), (10, 10), (10, 10), (10, 10), (10, 10), (10, 10), (10, 10), (10, 12), (12, 12), (12, 12), (12, 12), (12, 12), (12, 33)]
    [(3, 4), (4, 4), (5, 4), (6, 4), (8, 5), (9, 5), (10, 5), (11, 5), (12, 5), (13, 5), (14, 5), (17, 7), (18, 7), (19, 7), (20, 7), (21, 7), (22, 7), (25, 9), (26, 9), (27, 9), (28, 9), (29, 9), (30, 9), (31, 9), (32, 9), (33, 9), (35, 10), (36, 10), (37, 10), (38, 10), (39, 10), (40, 10), (41, 10), (44, 12), (45, 12), (46, 12), (47, 12), (48, 12)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2008/2008036450#art:73~2: suffix or variant
theorem art_repeat_3a50fda57887 : RepeatDefect [(1, 73), (73, 103), (103, 115), (115, 179), (179, 199), (199, 199), (199, 199), (199, 247), (247, 247), (247, 247), (247, 285)]
    [(72, 73), (103, 103), (116, 115), (181, 179), (202, 199), (203, 199), (204, 199), (253, 247), (254, 247), (255, 247)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2008/2008201168#art:5~2: suffix or variant
theorem art_repeat_1e4f697b7bd2 : RepeatDefect [(1, 5), (5, 47), (47, 52), (52, 70), (70, 71)]
    [(4, 5), (47, 47), (53, 52), (72, 70)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2008/2008201457#art:1~2: suffix or variant
theorem art_repeat_6795e1919685 : RepeatDefect [(1, 1), (1, 17), (17, 21)]
    [(0, 1), (17, 17)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2008/2008201887#art:10~2: suffix or variant
theorem art_repeat_ca2918ca32d3 : RepeatDefect [(1, 10), (10, 10), (10, 10), (10, 15)]
    [(9, 10), (10, 10), (11, 10)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2008/2008202393#art:3~2: suffix or variant
theorem art_repeat_c5b179e28020 : RepeatDefect [(1, 3), (3, 11), (11, 13)]
    [(2, 3), (11, 11)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2008/2008202612#art:94~2: suffix or variant
theorem art_repeat_430757d26be7 : RepeatDefect [(1, 94), (94, 125)]
    [(93, 94)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2008/2008202885#art:30~2: suffix or variant
theorem art_repeat_1eecd40ed729 : RepeatDefect [(1, 30), (30, 30), (30, 32)]
    [(29, 30), (30, 30)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2008/2008203342#art:27~2: suffix or variant
theorem art_repeat_f357f2718313 : RepeatDefect [(1, 27), (27, 30), (30, 31), (31, 58), (58, 69), (69, 80), (80, 145)]
    [(26, 27), (30, 30), (32, 31), (60, 58), (72, 69), (84, 80)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2008/2008203684#art:2~2: suffix or variant
theorem art_repeat_36bd9d1bbea7 : RepeatDefect [(1, 2), (2, 66), (66, 66), (66, 66), (66, 66), (66, 66), (66, 66), (66, 66), (66, 66), (66, 66), (66, 66), (66, 66), (66, 66), (66, 66), (66, 66), (66, 66), (66, 66), (66, 66), (66, 66), (66, 66), (66, 66), (66, 66), (66, 66), (66, 66), (66, 66), (66, 66), (66, 66), (66, 66), (66, 66), (66, 66), (66, 66), (66, 66), (66, 66), (66, 66), (66, 71)]
    [(1, 2), (66, 66), (67, 66), (68, 66), (69, 66), (70, 66), (71, 66), (72, 66), (73, 66), (74, 66), (75, 66), (76, 66), (77, 66), (78, 66), (79, 66), (80, 66), (81, 66), (82, 66), (83, 66), (84, 66), (85, 66), (86, 66), (87, 66), (88, 66), (89, 66), (90, 66), (91, 66), (92, 66), (93, 66), (94, 66), (95, 66), (96, 66), (97, 66), (98, 66)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2008/2008204677#art:25~2: suffix or variant
theorem art_repeat_a1fb91220a06 : RepeatDefect [(1, 25), (25, 31)]
    [(24, 25)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2009/2009035356#art:17~2: suffix or variant
theorem art_repeat_13e4ee62ac50 : RepeatDefect [(1, 17), (17, 40), (40, 40), (40, 50), (50, 54), (54, 98), (98, 134), (134, 134), (134, 134), (134, 134), (134, 134), (134, 134), (134, 134), (134, 134), (134, 143), (143, 143), (143, 143), (143, 146), (146, 146), (146, 146), (146, 146), (146, 146), (146, 146), (146, 150), (150, 155), (155, 166), (166, 176), (176, 176), (176, 176), (176, 176), (176, 176), (176, 176), (176, 176), (176, 176), (176, 176), (176, 176), (176, 176), (176, 176), (176, 183), (183, 184), (184, 184), (184, 188), (188, 188), (188, 188), (188, 188), (188, 188), (188, 188), (188, 188), (188, 188), (188, 192), (192, 192), (192, 192), (192, 192), (192, 192), (192, 192), (192, 192), (192, 192), (192, 192), (192, 192), (192, 192), (192, 192), (192, 192), (192, 192), (192, 192), (192, 193), (193, 200), (200, 200), (200, 202), (202, 209), (209, 214), (214, 214), (214, 217), (217, 217), (217, 217), (217, 217), (217, 220), (220, 220), (220, 223), (223, 227), (227, 228), (228, 228), (228, 228), (228, 228), (228, 228), (228, 237), (237, 237), (237, 237), (237, 237), (237, 237), (237, 237), (237, 237), (237, 237), (237, 237), (237, 237), (237, 237), (237, 237), (237, 237), (237, 237), (237, 237), (237, 237), (237, 237), (237, 237), (237, 237), (237, 237), (237, 237), (237, 237), (237, 237), (237, 237), (237, 237), (237, 237), (237, 237), (237, 237), (237, 237), (237, 237), (237, 237), (237, 237), (237, 237), (237, 237), (237, 237), (237, 237), (237, 237), (237, 237), (237, 243), (243, 243), (243, 243), (243, 243), (243, 243), (243, 243), (243, 244)]
    [(16, 17), (40, 40), (41, 40), (52, 50), (57, 54), (102, 98), (139, 134), (140, 134), (141, 134), (142, 134), (143, 134), (144, 134), (145, 134), (146, 134), (156, 143), (157, 143), (158, 143), (162, 146), (163, 146), (164, 146), (165, 146), (166, 146), (167, 146), (172, 150), (178, 155), (190, 166), (201, 176), (202, 176), (203, 176), (204, 176), (205, 176), (206, 176), (207, 176), (208, 176), (209, 176), (210, 176), (211, 176), (212, 176), (220, 183), (222, 184), (223, 184), (228, 188), (229, 188), (230, 188), (231, 188), (232, 188), (233, 188), (234, 188), (235, 188), (240, 192), (241, 192), (242, 192), (243, 192), (244, 192), (245, 192), (246, 192), (247, 192), (248, 192), (249, 192), (250, 192), (251, 192), (252, 192), (253, 192), (254, 192), (256, 193), (264, 200), (265, 200), (268, 202), (276, 209), (282, 214), (283, 214), (287, 217), (288, 217), (289, 217), (290, 217), (294, 220), (295, 220), (299, 223), (304, 227), (306, 228), (307, 228), (308, 228), (309, 228), (310, 228), (320, 237), (321, 237), (322, 237), (323, 237), (324, 237), (325, 237), (326, 237), (327, 237), (328, 237), (329, 237), (330, 237), (331, 237), (332, 237), (333, 237), (334, 237), (335, 237), (336, 237), (337, 237), (338, 237), (339, 237), (340, 237), (341, 237), (342, 237), (343, 237), (344, 237), (345, 237), (346, 237), (347, 237), (348, 237), (349, 237), (350, 237), (351, 237), (352, 237), (353, 237), (354, 237), (355, 237), (356, 237), (357, 237), (364, 243), (365, 243), (366, 243), (367, 243), (368, 243), (369, 243)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2009/2009035368#art:16~2: suffix or variant
theorem art_repeat_af9ab785a86d : RepeatDefect [(1, 16), (16, 20)]
    [(15, 16)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2009/2009035580#art:4~2: suffix or variant
theorem art_repeat_534fcab257fa : RepeatDefect [(4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (11, 11), (14, 14), (14, 14)]
    [(0, 4), (1, 4), (2, 4), (3, 4), (4, 4), (5, 4), (6, 4), (7, 4), (8, 4), (9, 4), (10, 4), (11, 4), (12, 4), (13, 4), (14, 4), (15, 4), (16, 4), (17, 4), (18, 4), (19, 4), (20, 4), (21, 4), (24, 14)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2009/2009035587#art:2~2: suffix or variant
theorem art_repeat_76a697e73d56 : RepeatDefect [(1, 2), (2, 2), (2, 2), (2, 13), (13, 14), (14, 14), (14, 18), (18, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 52), (52, 52), (52, 52), (52, 52), (52, 52), (52, 52), (52, 52), (52, 52), (52, 52), (52, 52), (52, 52), (52, 53), (53, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 56), (56, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 69), (69, 69), (69, 69), (69, 69), (69, 69), (69, 69), (69, 70)]
    [(1, 2), (2, 2), (3, 2), (15, 13), (17, 14), (18, 14), (23, 18), (28, 22), (29, 22), (30, 22), (31, 22), (32, 22), (33, 22), (34, 22), (35, 22), (36, 22), (37, 22), (38, 22), (39, 22), (40, 22), (71, 52), (72, 52), (73, 52), (74, 52), (75, 52), (76, 52), (77, 52), (78, 52), (79, 52), (80, 52), (81, 52), (83, 53), (87, 56), (88, 56), (89, 56), (90, 56), (91, 56), (92, 56), (93, 56), (94, 56), (95, 56), (96, 56), (97, 56), (98, 56), (106, 63), (107, 63), (108, 63), (109, 63), (110, 63), (111, 63), (112, 63), (113, 63), (114, 63), (115, 63), (116, 63), (117, 63), (118, 63), (119, 63), (120, 63), (121, 63), (122, 63), (123, 63), (124, 63), (125, 63), (126, 63), (127, 63), (128, 63), (129, 63), (130, 63), (131, 63), (132, 63), (133, 63), (134, 63), (135, 63), (142, 69), (143, 69), (144, 69), (145, 69), (146, 69), (147, 69)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2009/2009035656#art:13~2: suffix or variant
theorem art_repeat_04c691caf6e1 : RepeatDefect [(1, 13), (13, 15), (15, 15), (15, 15), (15, 20), (20, 20), (22, 24), (26, 41), (44, 46), (48, 52)]
    [(12, 13), (15, 15), (16, 15), (17, 15), (23, 20)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2009/2009035790#art:6~2: suffix or variant
theorem art_repeat_f0a22ac787bd : RepeatDefect [(1, 6), (6, 12), (12, 12), (12, 19), (19, 19), (19, 21), (21, 22), (22, 27), (27, 27), (27, 27), (27, 27), (27, 31), (31, 60), (60, 60), (60, 60), (60, 60), (60, 60), (60, 60), (60, 65), (65, 105), (105, 110), (110, 152), (152, 226)]
    [(5, 6), (12, 12), (13, 12), (21, 19), (22, 19), (25, 21), (27, 22), (33, 27), (34, 27), (35, 27), (36, 27), (41, 31), (71, 60), (72, 60), (73, 60), (74, 60), (75, 60), (76, 60), (82, 65), (123, 105), (129, 110), (172, 152)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2009/2009035880#art:8~2: suffix or variant
theorem art_repeat_672fe3aed90e : RepeatDefect [(1, 8), (8, 14), (14, 17)]
    [(7, 8), (14, 14)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2009/2009201461#art:2~2: suffix or variant
theorem art_repeat_e539cff77438 : RepeatDefect [(1, 2), (2, 3), (3, 15)]
    [(1, 2), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2009/2009201673#art:26~2: suffix or variant
theorem art_repeat_93e0378b3b4c : RepeatDefect [(1, 26), (26, 26), (26, 26), (26, 26), (26, 26), (26, 26), (26, 26), (26, 26), (26, 26), (26, 26), (26, 26), (26, 26), (26, 28), (28, 28), (28, 29)]
    [(25, 26), (26, 26), (27, 26), (28, 26), (29, 26), (30, 26), (31, 26), (32, 26), (33, 26), (34, 26), (35, 26), (36, 26), (39, 28), (40, 28)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2009/2009202091#art:52~2: suffix or variant
theorem art_repeat_c353c5f586e0 : RepeatDefect [(1, 40), (42, 43), (46, 52), (52, 52), (52, 53), (53, 59), (59, 63), (63, 70), (72, 75), (75, 89)]
    [(48, 52), (49, 52), (51, 53), (58, 59), (63, 63), (75, 75)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2009/2009202546#art:63~2: suffix or variant
theorem art_repeat_d17578730190 : RepeatDefect [(1, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 63), (63, 77)]
    [(62, 63), (63, 63), (64, 63), (65, 63), (66, 63), (67, 63), (68, 63), (69, 63), (70, 63), (71, 63), (72, 63), (73, 63), (74, 63), (75, 63), (76, 63), (77, 63), (78, 63), (79, 63), (80, 63), (81, 63), (82, 63), (83, 63), (84, 63), (85, 63), (86, 63), (87, 63), (88, 63), (89, 63), (90, 63), (91, 63), (92, 63)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2010/2010035988#art:20~2: suffix or variant
theorem art_repeat_45355edf9b64 : RepeatDefect [(1, 20), (20, 20), (20, 20), (20, 20), (20, 20), (20, 20), (20, 20), (20, 20), (20, 20), (20, 20), (20, 20), (20, 20), (20, 24), (24, 28), (28, 28), (28, 28), (28, 28), (28, 38)]
    [(19, 20), (20, 20), (21, 20), (22, 20), (23, 20), (24, 20), (25, 20), (26, 20), (27, 20), (28, 20), (29, 20), (30, 20), (35, 24), (40, 28), (41, 28), (42, 28), (43, 28)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2010/2011035474#art:22~2: suffix or variant
theorem art_repeat_7be977ccc3be : RepeatDefect [(1, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 22), (22, 34), (34, 34), (34, 34), (34, 47), (47, 48), (48, 48), (48, 48), (48, 48), (48, 63), (63, 98), (98, 99), (99, 109), (109, 110), (110, 110), (110, 110), (110, 110), (110, 110), (110, 110), (110, 110), (110, 110), (110, 110), (110, 110), (110, 110), (110, 110), (110, 110), (110, 110), (110, 110), (110, 110), (110, 110), (110, 110), (110, 110), (110, 110), (110, 110), (110, 110), (110, 110), (110, 110), (110, 110), (110, 110), (110, 110), (110, 110), (110, 110), (110, 110), (110, 110), (110, 110), (110, 110), (110, 110), (110, 115), (115, 115), (115, 115), (115, 115), (115, 115), (115, 115), (115, 115), (115, 115), (115, 115), (115, 115), (115, 115), (115, 115), (115, 117), (117, 122), (122, 122), (122, 122), (122, 122), (122, 122), (122, 122), (122, 122), (122, 122), (122, 122), (122, 123), (123, 123), (123, 123), (123, 123), (123, 123), (123, 123), (123, 123), (123, 123), (123, 123), (123, 123), (123, 123), (123, 123), (123, 123), (123, 123), (123, 123), (123, 123), (123, 123), (123, 123), (123, 123), (123, 123), (123, 123), (123, 123), (123, 123), (123, 123), (123, 123), (123, 123), (123, 123), (123, 123), (123, 123), (123, 123), (123, 123), (123, 127), (127, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 133), (133, 134), (134, 134), (134, 134), (134, 136), (136, 136), (136, 136), (136, 136), (136, 136), (136, 136), (136, 147), (147, 147), (147, 147), (147, 147), (147, 147), (147, 157), (157, 157), (157, 157), (157, 157), (157, 157), (157, 157), (157, 157), (157, 157), (157, 157), (157, 157), (157, 168), (168, 168), (168, 168), (168, 168), (168, 168), (168, 168), (168, 176), (176, 178), (178, 179), (179, 179), (179, 179), (179, 179), (179, 197), (197, 209), (209, 210), (210, 211), (211, 231), (231, 241), (241, 251), (251, 252), (252, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 253), (253, 256), (256, 256), (256, 256), (256, 256), (256, 256), (256, 256), (256, 256), (256, 256), (256, 256), (256, 256), (256, 256), (256, 256), (256, 260), (260, 260), (260, 260), (260, 285), (285, 289), (289, 290), (290, 290), (290, 295), (295, 295), (295, 295), (295, 295), (295, 295), (295, 295), (295, 295), (295, 295), (295, 295), (295, 295), (295, 295), (295, 295), (295, 295), (295, 295), (295, 295), (295, 308), (308, 308), (308, 308), (308, 308), (308, 308), (308, 314), (314, 314), (314, 314), (314, 314), (314, 314), (314, 314), (314, 314), (314, 314), (314, 314), (314, 322), (322, 330), (330, 330), (330, 330), (330, 330), (330, 332), (332, 334), (334, 334), (334, 335), (335, 350), (350, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 357), (357, 359)]
    [(21, 22), (22, 22), (23, 22), (24, 22), (25, 22), (26, 22), (27, 22), (28, 22), (29, 22), (30, 22), (31, 22), (32, 22), (33, 22), (34, 22), (35, 22), (36, 22), (37, 22), (38, 22), (39, 22), (40, 22), (41, 22), (42, 22), (43, 22), (44, 22), (45, 22), (46, 22), (59, 34), (60, 34), (61, 34), (75, 47), (77, 48), (78, 48), (79, 48), (80, 48), (96, 63), (132, 98), (134, 99), (145, 109), (147, 110), (148, 110), (149, 110), (150, 110), (151, 110), (152, 110), (153, 110), (154, 110), (155, 110), (156, 110), (157, 110), (158, 110), (159, 110), (160, 110), (161, 110), (162, 110), (163, 110), (164, 110), (165, 110), (166, 110), (167, 110), (168, 110), (169, 110), (170, 110), (171, 110), (172, 110), (173, 110), (174, 110), (175, 110), (176, 110), (177, 110), (178, 110), (179, 110), (180, 110), (186, 115), (187, 115), (188, 115), (189, 115), (190, 115), (191, 115), (192, 115), (193, 115), (194, 115), (195, 115), (196, 115), (197, 115), (200, 117), (206, 122), (207, 122), (208, 122), (209, 122), (210, 122), (211, 122), (212, 122), (213, 122), (214, 122), (216, 123), (217, 123), (218, 123), (219, 123), (220, 123), (221, 123), (222, 123), (223, 123), (224, 123), (225, 123), (226, 123), (227, 123), (228, 123), (229, 123), (230, 123), (231, 123), (232, 123), (233, 123), (234, 123), (235, 123), (236, 123), (237, 123), (238, 123), (239, 123), (240, 123), (241, 123), (242, 123), (243, 123), (244, 123), (245, 123), (246, 123), (251, 127), (258, 133), (259, 133), (260, 133), (261, 133), (262, 133), (263, 133), (264, 133), (266, 134), (267, 134), (268, 134), (271, 136), (272, 136), (273, 136), (274, 136), (275, 136), (276, 136), (288, 147), (289, 147), (290, 147), (291, 147), (292, 147), (303, 157), (304, 157), (305, 157), (306, 157), (307, 157), (308, 157), (309, 157), (310, 157), (311, 157), (312, 157), (324, 168), (325, 168), (326, 168), (327, 168), (328, 168), (329, 168), (338, 176), (341, 178), (343, 179), (344, 179), (345, 179), (346, 179), (365, 197), (378, 209), (380, 210), (382, 211), (403, 231), (414, 241), (425, 251), (427, 252), (429, 253), (430, 253), (431, 253), (432, 253), (433, 253), (434, 253), (435, 253), (436, 253), (437, 253), (438, 253), (439, 253), (440, 253), (441, 253), (442, 253), (443, 253), (444, 253), (445, 253), (446, 253), (447, 253), (448, 253), (449, 253), (450, 253), (451, 253), (452, 253), (453, 253), (454, 253), (455, 253), (456, 253), (457, 253), (458, 253), (459, 253), (460, 253), (461, 253), (462, 253), (463, 253), (464, 253), (465, 253), (466, 253), (467, 253), (468, 253), (469, 253), (470, 253), (471, 253), (472, 253), (473, 253), (474, 253), (475, 253), (476, 253), (477, 253), (478, 253), (479, 253), (480, 253), (481, 253), (482, 253), (483, 253), (484, 253), (485, 253), (486, 253), (487, 253), (488, 253), (489, 253), (490, 253), (491, 253), (492, 253), (493, 253), (494, 253), (495, 253), (499, 256), (500, 256), (501, 256), (502, 256), (503, 256), (504, 256), (505, 256), (506, 256), (507, 256), (508, 256), (509, 256), (510, 256), (515, 260), (516, 260), (517, 260), (543, 285), (548, 289), (550, 290), (551, 290), (557, 295), (558, 295), (559, 295), (560, 295), (561, 295), (562, 295), (563, 295), (564, 295), (565, 295), (566, 295), (567, 295), (568, 295), (569, 295), (570, 295), (571, 295), (585, 308), (586, 308), (587, 308), (588, 308), (589, 308), (596, 314), (597, 314), (598, 314), (599, 314), (600, 314), (601, 314), (602, 314), (603, 314), (604, 314), (613, 322), (622, 330), (623, 330), (624, 330), (625, 330), (628, 332), (631, 334), (632, 334), (634, 335), (650, 350), (658, 357), (659, 357), (660, 357), (661, 357), (662, 357), (663, 357), (664, 357), (665, 357), (666, 357), (667, 357), (668, 357), (669, 357), (670, 357), (671, 357), (672, 357), (673, 357), (674, 357), (675, 357), (676, 357), (677, 357), (678, 357), (679, 357), (680, 357), (681, 357), (682, 357), (683, 357), (684, 357), (685, 357), (686, 357), (687, 357), (688, 357), (689, 357), (690, 357), (691, 357), (692, 357), (693, 357), (694, 357), (695, 357), (696, 357), (697, 357), (698, 357), (699, 357), (700, 357), (701, 357), (702, 357), (703, 357), (704, 357), (705, 357), (706, 357), (707, 357), (708, 357), (709, 357), (710, 357), (711, 357), (712, 357), (713, 357), (714, 357), (715, 357), (716, 357), (717, 357), (718, 357), (719, 357), (720, 357), (721, 357), (722, 357), (723, 357), (724, 357), (725, 357), (726, 357), (727, 357), (728, 357), (729, 357), (730, 357), (731, 357)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2011/2011035642#art:67~2: suffix or variant
theorem art_repeat_747d2473adfa : RepeatDefect [(1, 67), (67, 67), (67, 67), (67, 85), (85, 86)]
    [(66, 67), (67, 67), (68, 67), (87, 85)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2011/2011035664#art:178~2: suffix or variant
theorem art_repeat_df290b6d5e16 : RepeatDefect [(1, 178), (178, 195), (195, 195), (195, 198), (198, 198), (198, 199), (199, 201), (201, 201), (201, 269), (269, 286)]
    [(177, 178), (195, 195), (196, 195), (200, 198), (201, 198), (203, 199), (206, 201), (207, 201), (276, 269)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2011/2012035118#art:4~2: suffix or variant
theorem art_repeat_ad31bde81ba4 : RepeatDefect [(1, 4), (4, 4), (4, 13), (13, 21), (21, 22), (22, 32), (32, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 86)]
    [(3, 4), (4, 4), (14, 13), (23, 21), (25, 22), (36, 32), (38, 33), (39, 33), (40, 33), (41, 33), (42, 33), (43, 33), (44, 33), (45, 33), (46, 33), (47, 33), (48, 33), (49, 33), (50, 33), (51, 33), (52, 33), (53, 33), (54, 33)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2012/2012035191#art:15~2: suffix or variant
theorem art_repeat_e92ef1b9dc1a : RepeatDefect [(1, 15), (15, 15), (15, 20), (20, 27), (27, 27), (27, 30)]
    [(14, 15), (15, 15), (21, 20), (29, 27), (30, 27)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2012/2012035198#art:17~2: suffix or variant
theorem art_repeat_30ee0b6ab254 : RepeatDefect [(1, 17), (17, 17), (17, 19), (19, 19), (19, 19), (19, 19), (19, 19), (19, 19), (19, 19), (19, 22)]
    [(16, 17), (17, 17), (20, 19), (21, 19), (22, 19), (23, 19), (24, 19), (25, 19), (26, 19)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2012/2012035637#art:15~2: suffix or variant
theorem art_repeat_3acef89cf495 : RepeatDefect [(1, 15), (15, 23), (23, 24), (24, 37)]
    [(14, 15), (23, 23), (25, 24)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2012/2012035749#art:14~2: suffix or variant
theorem art_repeat_f72e7eedee9d : RepeatDefect [(1, 14), (14, 14), (14, 14), (14, 17), (17, 23), (23, 23), (23, 23), (23, 23), (23, 24), (24, 42), (42, 42), (42, 42), (42, 42), (42, 42), (42, 42), (42, 42), (42, 42), (42, 42), (42, 42), (42, 42), (42, 43), (43, 48), (48, 74)]
    [(13, 14), (14, 14), (15, 14), (19, 17), (26, 23), (27, 23), (28, 23), (29, 23), (31, 24), (50, 42), (51, 42), (52, 42), (53, 42), (54, 42), (55, 42), (56, 42), (57, 42), (58, 42), (59, 42), (60, 42), (62, 43), (68, 48)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2012/2012035751#art:19~2: suffix or variant
theorem art_repeat_0a692ae95456 : RepeatDefect [(1, 19), (19, 43), (43, 48), (48, 54)]
    [(18, 19), (43, 43), (49, 48)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2012/2012035894#art:6~2: suffix or variant
theorem art_repeat_f85095fb3603 : RepeatDefect [(1, 6), (6, 7), (7, 7), (7, 7), (7, 18), (18, 27)]
    [(5, 6), (7, 7), (8, 7), (9, 7), (21, 18)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2012/2012035934#art:13~2: suffix or variant
theorem art_repeat_e99284877b4b : RepeatDefect [(1, 13), (13, 49), (49, 52), (52, 53)]
    [(12, 13), (49, 49), (53, 52)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2012/2012035982#art:62~2: suffix or variant
theorem art_repeat_c1d30201eddc : RepeatDefect [(1, 62), (62, 69)]
    [(61, 62)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2012/2012036021#art:48~2: suffix or variant
theorem art_repeat_d73c8c571b5c : RepeatDefect [(1, 12), (15, 19), (23, 48), (48, 50)]
    [(42, 48)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2012/2012202237#art:26~2: suffix or variant
theorem art_repeat_6d0aeb03ffa2 : RepeatDefect [(1, 26), (26, 26), (26, 26), (26, 26), (26, 37), (37, 37), (37, 41)]
    [(25, 26), (26, 26), (27, 26), (28, 26), (40, 37), (41, 37)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2012/2012204477#art:11~2: suffix or variant
theorem art_repeat_a188d4a990e8 : RepeatDefect [(1, 11), (11, 38)]
    [(10, 11)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2013/2013035311#art:15~2: suffix or variant
theorem art_repeat_059cb163bf56 : RepeatDefect [(1, 15), (15, 16), (16, 17)]
    [(14, 15), (16, 16)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2013/2013035499#art:4~2: suffix or variant
theorem art_repeat_38dec95b7b59 : RepeatDefect [(1, 4), (4, 6), (6, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 24)]
    [(3, 4), (6, 6), (14, 13), (15, 13), (16, 13), (17, 13), (18, 13), (19, 13), (20, 13), (21, 13), (22, 13), (23, 13), (24, 13), (25, 13)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2013/2013035544#art:5~2: suffix or variant
theorem art_repeat_fa7db4556210 : RepeatDefect [(1, 5), (5, 10), (10, 11), (11, 11), (11, 11), (11, 11), (11, 11), (11, 11), (11, 11), (11, 11), (11, 11), (11, 11), (11, 11), (11, 16), (16, 28), (28, 29), (29, 30), (30, 30), (30, 30), (30, 30), (30, 30), (30, 30), (30, 37)]
    [(4, 5), (10, 10), (12, 11), (13, 11), (14, 11), (15, 11), (16, 11), (17, 11), (18, 11), (19, 11), (20, 11), (21, 11), (22, 11), (28, 16), (41, 28), (43, 29), (45, 30), (46, 30), (47, 30), (48, 30), (49, 30), (50, 30)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2013/2013035758#art:27~2: suffix or variant
theorem art_repeat_b66ebe924413 : RepeatDefect [(27, 27), (27, 27)]
    [(0, 27)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2013/2013035861#art:11~2: suffix or variant
theorem art_repeat_a72301bd59fd : RepeatDefect [(11, 11), (11, 11), (11, 11), (11, 11)]
    [(0, 11), (1, 11), (2, 11)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2013/2013204197#art:34~2: suffix or variant
theorem art_repeat_bef0cdd68379 : RepeatDefect [(1, 34), (34, 34), (34, 34), (34, 34), (34, 34), (34, 34), (34, 43), (43, 43), (43, 46), (46, 46), (46, 46), (46, 46), (46, 46), (46, 46), (46, 46), (46, 46), (46, 46), (46, 46), (46, 53), (55, 55), (55, 55)]
    [(33, 34), (34, 34), (35, 34), (36, 34), (37, 34), (38, 34), (48, 43), (49, 43), (53, 46), (54, 46), (55, 46), (56, 46), (57, 46), (58, 46), (59, 46), (60, 46), (61, 46), (62, 46), (71, 55)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2013/2013204787#art:49~2: suffix or variant
theorem art_repeat_5913f5ba41b0 : RepeatDefect [(1, 49), (49, 49), (49, 49), (49, 60)]
    [(48, 49), (49, 49), (50, 49)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2013/2013204905#art:7~2: suffix or variant
theorem art_repeat_87e11d8acdbb : RepeatDefect [(1, 7), (7, 7), (7, 8), (8, 44), (44, 45), (45, 49), (49, 55), (55, 58), (58, 74), (74, 77), (77, 77), (77, 83)]
    [(6, 7), (7, 7), (9, 8), (46, 44), (48, 45), (53, 49), (60, 55), (64, 58), (81, 74), (85, 77), (86, 77)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2013/2013206603#art:18~2: suffix or variant
theorem art_repeat_5d60a64049ba : RepeatDefect [(1, 18), (18, 21), (21, 21), (21, 31)]
    [(17, 18), (21, 21), (22, 21)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2013/2014035090#art:14~2: suffix or variant
theorem art_repeat_92c71441433a : RepeatDefect [(1, 14), (14, 19)]
    [(13, 14)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2014/2014035450#art:9~2: suffix or variant
theorem art_repeat_fb159707c156 : RepeatDefect [(1, 9), (9, 9), (9, 9), (9, 11), (11, 15), (15, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 17)]
    [(8, 9), (9, 9), (10, 9), (13, 11), (18, 15), (20, 16), (21, 16), (22, 16), (23, 16), (24, 16), (25, 16), (26, 16), (27, 16)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2014/2014035564#art:16~2: suffix or variant
theorem art_repeat_fae9a9ea3015 : RepeatDefect [(1, 16), (16, 17), (17, 21), (21, 31), (31, 31), (31, 31), (31, 31), (31, 39), (39, 44), (44, 44), (44, 48), (48, 49), (49, 96)]
    [(15, 16), (17, 17), (22, 21), (33, 31), (34, 31), (35, 31), (36, 31), (45, 39), (51, 44), (52, 44), (57, 48), (59, 49)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2014/2014035687#art:27~2: suffix or variant
theorem art_repeat_5347487371c4 : RepeatDefect [(1, 27), (27, 27), (27, 27), (27, 27), (27, 32)]
    [(26, 27), (27, 27), (28, 27), (29, 27)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2014/2014035706#art:6~2: suffix or variant
theorem art_repeat_b1caedde81df : RepeatDefect [(1, 6), (6, 15), (15, 67)]
    [(5, 6), (15, 15)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2014/2014036510#art:9~2: suffix or variant
theorem art_repeat_7c7348fe7560 : RepeatDefect [(1, 9), (9, 14), (14, 15), (15, 27), (27, 31), (31, 43), (43, 57), (57, 63), (63, 73), (73, 73), (73, 76), (76, 82), (82, 114), (114, 114), (114, 114), (114, 114), (114, 114), (114, 114), (114, 114), (114, 114), (114, 114), (114, 114), (114, 114), (114, 114), (114, 114), (114, 115), (115, 390), (390, 390), (390, 391), (391, 394), (394, 394), (394, 397)]
    [(8, 9), (14, 14), (16, 15), (29, 27), (34, 31), (47, 43), (62, 57), (69, 63), (80, 73), (81, 73), (85, 76), (92, 82), (125, 114), (126, 114), (127, 114), (128, 114), (129, 114), (130, 114), (131, 114), (132, 114), (133, 114), (134, 114), (135, 114), (136, 114), (137, 114), (139, 115), (415, 390), (416, 390), (418, 391), (422, 394), (423, 394)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2014/2014201210#art:3~2: suffix or variant
theorem art_repeat_0e280fa2cf84 : RepeatDefect [(1, 3), (3, 3), (3, 6), (6, 6), (6, 7), (7, 7), (7, 7), (7, 7), (7, 9), (9, 31)]
    [(2, 3), (3, 3), (7, 6), (8, 6), (10, 7), (11, 7), (12, 7), (13, 7), (16, 9)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2014/2015035015#art:13~2: suffix or variant
theorem art_repeat_266a32aa9175 : RepeatDefect [(1, 13), (13, 27)]
    [(12, 13)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2015/2015036551#art:7~2: suffix or variant
theorem art_repeat_99eb0ef47d39 : RepeatDefect [(1, 7), (7, 8), (8, 11), (11, 14)]
    [(6, 7), (8, 8), (12, 11)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2015/2015036643#art:170~2: suffix or variant
theorem art_repeat_603ede823dd1 : RepeatDefect [(1, 170), (170, 170), (170, 184)]
    [(169, 170), (170, 170)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2016/2016035230#art:9~2: suffix or variant
theorem art_repeat_72326c9abbb3 : RepeatDefect [(1, 9), (9, 14), (14, 15), (15, 20)]
    [(8, 9), (14, 14), (16, 15)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2016/2016035891#art:2~2: suffix or variant
theorem art_repeat_b7ffccd2a269 : RepeatDefect [(1, 2), (2, 2), (2, 2), (2, 2), (2, 13)]
    [(1, 2), (2, 2), (3, 2), (4, 2)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2016/2016036114#art:15~2: suffix or variant
theorem art_repeat_f31337aa6b70 : RepeatDefect [(1, 15), (15, 23), (23, 23), (23, 23), (23, 25), (25, 35), (35, 48), (48, 63), (63, 64), (64, 64), (64, 64), (64, 64), (64, 64), (64, 64), (64, 64), (64, 64), (64, 86)]
    [(14, 15), (23, 23), (24, 23), (25, 23), (28, 25), (39, 35), (53, 48), (69, 63), (71, 64), (72, 64), (73, 64), (74, 64), (75, 64), (76, 64), (77, 64), (78, 64)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2017/2017011836#art:40~2: suffix or variant
theorem art_repeat_d14ff71e04c4 : RepeatDefect [(1, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 40), (40, 46)]
    [(39, 40), (40, 40), (41, 40), (42, 40), (43, 40), (44, 40), (45, 40), (46, 40), (47, 40), (48, 40)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2017/2017012299#art:3~2: suffix or variant
theorem art_repeat_36eb6ecd0fe0 : RepeatDefect [(1, 3), (3, 21)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2017/2017013120#art:14~2: suffix or variant
theorem art_repeat_f717b0b500f4 : RepeatDefect [(1, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 17), (17, 75), (75, 88), (88, 88), (88, 105)]
    [(13, 14), (14, 14), (15, 14), (16, 14), (17, 14), (18, 14), (22, 17), (81, 75), (95, 88), (96, 88)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2017/2017020648#art:47~2: suffix or variant
theorem art_repeat_e55eab2866b5 : RepeatDefect [(1, 47), (47, 47), (47, 47), (47, 47), (47, 47), (47, 47), (47, 68)]
    [(46, 47), (47, 47), (48, 47), (49, 47), (50, 47), (51, 47)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2017/2017030163#art:53~2: suffix or variant
theorem art_repeat_d254ae37ca6c : RepeatDefect [(1, 53), (53, 53), (53, 53), (53, 53), (53, 96), (96, 96), (96, 100)]
    [(52, 53), (53, 53), (54, 53), (55, 53), (99, 96), (100, 96)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2017/2017040495#art:30~2: suffix or variant
theorem art_repeat_6645184a5849 : RepeatDefect [(1, 30), (30, 30), (30, 30), (30, 30), (30, 36)]
    [(29, 30), (30, 30), (31, 30), (32, 30)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2017/2018010227#art:6~2: suffix or variant
theorem art_repeat_e7f29f7ff2a8 : RepeatDefect [(1, 6), (6, 6), (6, 6), (6, 6), (6, 11), (14, 14)]
    [(5, 6), (6, 6), (7, 6), (8, 6)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2017/2018030427#art:7~2: suffix or variant
theorem art_repeat_c043f84f1ed0 : RepeatDefect [(1, 7), (7, 119), (119, 124), (124, 185), (185, 194), (194, 194), (194, 224), (224, 301), (301, 329), (329, 345), (345, 346), (346, 347), (347, 347), (347, 351), (351, 351), (351, 352), (352, 354), (354, 355), (355, 356), (356, 356), (356, 358), (358, 361), (361, 376), (376, 382), (382, 384), (384, 384), (384, 424), (424, 524), (524, 524), (524, 538), (538, 573), (575, 607), (607, 608), (608, 610)]
    [(6, 7), (119, 119), (125, 124), (187, 185), (197, 194), (198, 194), (229, 224), (307, 301), (336, 329), (353, 345), (355, 346), (357, 347), (358, 347), (363, 351), (364, 351), (366, 352), (369, 354), (371, 355), (373, 356), (374, 356), (377, 358), (381, 361), (397, 376), (404, 382), (407, 384), (408, 384), (449, 424), (550, 524), (551, 524), (566, 538), (635, 607), (637, 608)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2018/2018011401#art:6~2: suffix or variant
theorem art_repeat_484fb0e67fc4 : RepeatDefect [(1, 6), (6, 7), (7, 7), (7, 11), (11, 13)]
    [(5, 6), (7, 7), (8, 7), (13, 11)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2018/2018011963#art:57~2: suffix or variant
theorem art_repeat_08b4c0f6f26d : RepeatDefect [(1, 57), (57, 57), (57, 57), (57, 57), (57, 72), (72, 75), (75, 75), (75, 76), (76, 76), (76, 84), (84, 86), (86, 98), (98, 120), (120, 162)]
    [(56, 57), (57, 57), (58, 57), (59, 57), (75, 72), (79, 75), (80, 75), (82, 76), (83, 76), (92, 84), (95, 86), (108, 98), (131, 120)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2018/2018012790#art:10~2: suffix or variant
theorem art_repeat_574f7c1f6b18 : RepeatDefect [(1, 10), (10, 19), (19, 32), (32, 32), (32, 32), (32, 39), (39, 41), (41, 41), (41, 41), (41, 41), (41, 43), (43, 119)]
    [(9, 10), (19, 19), (33, 32), (34, 32), (35, 32), (43, 39), (46, 41), (47, 41), (48, 41), (49, 41), (52, 43)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2018/2018013215#art:28~2: suffix or variant
theorem art_repeat_b9dfe7e580aa : RepeatDefect [(1, 6), (8, 28), (28, 53), (53, 54), (57, 62), (70, 70), (70, 76), (76, 76), (76, 94), (102, 135), (137, 139), (139, 139), (139, 146), (146, 148), (148, 150), (150, 152), (152, 154), (154, 154), (154, 154), (154, 154), (154, 154), (154, 154), (154, 154), (154, 154), (154, 154), (154, 154), (154, 154), (154, 154), (154, 154), (154, 154), (154, 154), (154, 154), (154, 154), (154, 154), (154, 154), (154, 154), (154, 154), (154, 188)]
    [(26, 28), (52, 53), (61, 70), (68, 76), (69, 76), (125, 139), (126, 139), (134, 146), (137, 148), (140, 150), (143, 152), (146, 154), (147, 154), (148, 154), (149, 154), (150, 154), (151, 154), (152, 154), (153, 154), (154, 154), (155, 154), (156, 154), (157, 154), (158, 154), (159, 154), (160, 154), (161, 154), (162, 154), (163, 154), (164, 154), (165, 154), (166, 154)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2018/2018013584#art:53~2: suffix or variant
theorem art_repeat_c03b9db7ab7c : RepeatDefect [(1, 53), (53, 115)]
    [(52, 53)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2018/2018040369#art:1~2: suffix or variant
theorem art_repeat_c974e788ffb9 : RepeatDefect [(1, 1), (1, 1), (1, 18), (18, 22), (22, 56), (56, 61), (61, 222), (222, 228)]
    [(0, 1), (1, 1), (19, 18), (24, 22), (59, 56), (65, 61), (227, 222)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2019/2019011811#art:20~2: suffix or variant
theorem art_repeat_e883bd6e4afa : RepeatDefect [(1, 20), (20, 20), (20, 23)]
    [(19, 20), (20, 20)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2019/2019012533#art:11~2: versions, suffix or variant
theorem art_repeat_cafa33410fbd : RepeatDefect [(1, 11), (11, 44), (44, 62), (62, 187)]
    [(10, 11), (44, 44), (63, 62)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2019/2019012697#art:10~2: suffix or variant
theorem art_repeat_8af36d5ec6f3 : RepeatDefect [(1, 10), (10, 40), (40, 70)]
    [(9, 10), (40, 40)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2019/2019013072#art:11~2: versions
theorem art_repeat_ce9a0e36e633 : RepeatDefect [(1, 11), (11, 13), (13, 14), (14, 20)]
    [(10, 11), (13, 13), (15, 14)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2019/2019015896#art:23~2: suffix or variant
theorem art_repeat_eb53015bdfc0 : RepeatDefect [(1, 23), (23, 79)]
    [(22, 23)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2019/2019030252#art:2~2: versions, suffix or variant
theorem art_repeat_08fc022ddc55 : RepeatDefect [(1, 2), (2, 6), (6, 7), (7, 8), (8, 15), (15, 16), (16, 38), (38, 38), (38, 47), (47, 59), (59, 94), (94, 101)]
    [(1, 2), (6, 6), (8, 7), (10, 8), (18, 15), (20, 16), (43, 38), (44, 38), (54, 47), (67, 59), (103, 94)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2019/2019030471#art:23~2: suffix or variant
theorem art_repeat_1f5b7d377f2b : RepeatDefect [(1, 23), (23, 34)]
    [(22, 23)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2021/2021021712#art:209~2: suffix or variant
theorem art_repeat_a430b46eb0ba : RepeatDefect [(1, 209), (209, 211), (211, 223), (223, 225)]
    [(208, 209), (211, 211), (224, 223)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2022/2022031332#art:137~2: suffix or variant
theorem art_repeat_10ff87242b49 : RepeatDefect [(1, 41), (43, 88), (110, 137), (137, 165), (168, 198)]
    [(114, 137)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2022/2022032561#art:45~2: suffix or variant
theorem art_repeat_be81a375064d : RepeatDefect [(1, 45), (45, 46)]
    [(44, 45)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2022/2022034593#art:30~2: suffix or variant
theorem art_repeat_f219270c0e71 : RepeatDefect [(1, 30), (30, 39)]
    [(29, 30)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2023/2023044110#art:21~2: suffix or variant
theorem art_repeat_bc3aaca3154e : RepeatDefect [(1, 21), (21, 21), (21, 21), (21, 21), (21, 21), (21, 34), (34, 171), (171, 172)]
    [(20, 21), (21, 21), (22, 21), (23, 21), (24, 21), (38, 34), (176, 171)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2023/2023044829#art:102~2: suffix or variant
theorem art_repeat_f50c2588ef76 : RepeatDefect [(1, 102), (102, 102), (102, 108)]
    [(101, 102), (102, 102)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2024/2024005691#art:12~2: suffix or variant
theorem art_repeat_9230f091a4ec : RepeatDefect [(1, 12), (12, 195)]
    [(11, 12)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2024/2024006400#art:69~2: suffix or variant
theorem art_repeat_7b51b6b3b6f1 : RepeatDefect [(1, 10), (12, 21), (23, 39), (41, 69), (69, 77), (81, 87)]
    [(65, 69)] := repeatDefect _ _ (by decide +kernel)
-- decret/cocof/2024/2024005926#art:2~2: annex
theorem art_repeat_da7a0dbb2015 : RepeatDefect [(1, 2), (2, 31)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- decret/communaute-germanophone/1994/1994033051#art:11~2: versions
theorem art_repeat_839f47ae4d78 : RepeatDefect [(1, 11), (11, 14), (14, 30), (30, 41)]
    [(10, 11), (14, 14), (31, 30)] := repeatDefect _ _ (by decide +kernel)
-- decret/communaute-germanophone/1996/1996033084#art:11~2: versions
theorem art_repeat_7f4ab1629405 : RepeatDefect [(1, 11), (11, 14), (14, 15)]
    [(10, 11), (14, 14)] := repeatDefect _ _ (by decide +kernel)
-- decret/french-community/1989/1989027725#art:9~2: versions
theorem art_repeat_6fbb060ccb9c : RepeatDefect [(1, 9), (9, 10), (10, 11), (11, 12), (12, 12)]
    [(8, 9), (10, 10), (12, 11), (14, 12)] := repeatDefect _ _ (by decide +kernel)
-- decret/french-community/1993/1993029215#art:2~2: versions
theorem art_repeat_0a7c39af7a82 : RepeatDefect [(1, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 10), (10, 11), (11, 15)]
    [(1, 2), (3, 3), (4, 3), (6, 4), (7, 4), (9, 5), (10, 5), (12, 6), (13, 6), (15, 7), (17, 8), (19, 9), (21, 10), (22, 10), (24, 11)] := repeatDefect _ _ (by decide +kernel)
-- decret/french-community/1996/1996029270#art:6~2: versions
theorem art_repeat_1005f197f851 : RepeatDefect [(1, 6), (6, 35)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- decret/french-community/2013/2014029076#art:1~2: second text
theorem art_repeat_7a56d0e0a1cb : RepeatDefect [(1, 1), (1, 85)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- decret/french-community/2016/2016029338#art:40~2: suffix or variant
theorem art_repeat_9acb32389fec : RepeatDefect [(1, 40), (40, 40), (40, 60)]
    [(39, 40), (40, 40)] := repeatDefect _ _ (by decide +kernel)
-- decret/french-community/2017/2017030995#art:2~2: amending text
theorem art_repeat_2866fcf9ae5f : RepeatDefect [(1, 2), (2, 27)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- decret/french-community/2019/2019030780#art:63~2: suffix or variant
theorem art_repeat_7fd99dd09154 : RepeatDefect [(1, 63), (63, 71)]
    [(62, 63)] := repeatDefect _ _ (by decide +kernel)
-- decret/french-community/2019/2019040720#art:10~2: suffix or variant
theorem art_repeat_3ab8e98cc610 : RepeatDefect [(1, 10), (10, 16)]
    [(9, 10)] := repeatDefect _ _ (by decide +kernel)
-- decret/region-wallonne/1989/1990027228#art:31~2: suffix or variant
theorem art_repeat_14e6c759f68f : RepeatDefect [(1, 31), (31, 42)]
    [(30, 31)] := repeatDefect _ _ (by decide +kernel)
-- decret/region-wallonne/2002/2002027635#art:8~2: amending text
theorem art_repeat_ff55e343b3e0 : RepeatDefect [(1, 8), (8, 9)]
    [(7, 8)] := repeatDefect _ _ (by decide +kernel)
-- decret/wallonia-service/2015/2015202615#art:95~2: suffix or variant
theorem art_repeat_4f7939627c87 : RepeatDefect [(1, 95), (95, 96)]
    [(94, 95)] := repeatDefect _ _ (by decide +kernel)
-- decret/wallonia-service/2019/2019201064#art:7~2: suffix or variant
theorem art_repeat_c05be3b8dffb : RepeatDefect [(1, 7), (7, 19)]
    [(6, 7)] := repeatDefect _ _ (by decide +kernel)
-- loi/affaires-economiques-affaires-etrangeres-commerc/1991/1991011291#art:2~2: versions
theorem art_repeat_f33502c439d4 : RepeatDefect [(1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 6), (6, 7), (7, 7), (7, 8), (8, 8), (8, 9), (9, 9), (9, 10), (10, 10), (10, 11), (11, 11), (11, 12), (12, 12), (12, 13), (13, 13), (13, 17), (17, 17), (17, 17)]
    [(1, 2), (2, 2), (4, 3), (5, 3), (7, 4), (8, 4), (10, 5), (11, 5), (13, 6), (14, 6), (16, 7), (17, 7), (19, 8), (20, 8), (22, 9), (23, 9), (25, 10), (26, 10), (28, 11), (29, 11), (31, 12), (32, 12), (34, 13), (35, 13), (40, 17), (41, 17)] := repeatDefect _ _ (by decide +kernel)
-- loi/affaires-economiques-justice/1989/1989011371#art:23~2: versions
theorem art_repeat_ca9ac7a10e7d : RepeatDefect [(1, 23), (23, 35)]
    [(22, 23)] := repeatDefect _ _ (by decide +kernel)
-- loi/affaires-economiques/1992/1992011257#art:110~2: suffix or variant
theorem art_repeat_f9be5824db53 : RepeatDefect [(1, 110), (110, 149)]
    [(109, 110)] := repeatDefect _ _ (by decide +kernel)
-- loi/affaires-etrangeres-commerce-exterieur-cooperati/1994/2003015062#art:22~2: amending text
theorem art_repeat_665386210e94 : RepeatDefect [(1, 1), (5, 5), (8, 9), (13, 14), (16, 16), (19, 19), (22, 22), (22, 22)]
    [(8, 22)] := repeatDefect _ _ (by decide +kernel)
-- loi/affaires-etrangeres-commerce-exterieur-cooperati/1995/1995015117#art:1~2: suffix or variant
theorem art_repeat_bbd805015d7c : RepeatDefect [(1, 1), (1, 1), (1, 5)]
    [(0, 1), (1, 1)] := repeatDefect _ _ (by decide +kernel)
-- loi/affaires-etrangeres-commerce-exterieur-cooperati/2015/2019012284#art:2~2: annex
theorem art_repeat_a4916f0a34ee : RepeatDefect [(1, 2), (2, 44)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- loi/agriculture-justice/1986/1986016195#art:9~2: suffix or variant
theorem art_repeat_89cc83fe03b5 : RepeatDefect [(1, 9), (9, 30), (30, 43), (43, 43), (43, 43), (43, 46)]
    [(8, 9), (30, 30), (44, 43), (45, 43), (46, 43)] := repeatDefect _ _ (by decide +kernel)
-- loi/bien-etre-travailleurs#art:32~2: suffix or variant
theorem art_repeat_94695fac8960 : RepeatDefect [(1, 32), (32, 32), (32, 32), (32, 32), (32, 32), (32, 32), (32, 32), (32, 32), (32, 32), (32, 32), (32, 65), (65, 65), (65, 101)]
    [(31, 32), (32, 32), (33, 32), (34, 32), (35, 32), (36, 32), (37, 32), (38, 32), (39, 32), (40, 32), (74, 65), (75, 65)] := repeatDefect _ _ (by decide +kernel)
-- loi/chancellerie-premier-ministre/2020/2020044510#art:15~2: suffix or variant
theorem art_repeat_7729e608d0f4 : RepeatDefect [(1, 15), (15, 62)]
    [(14, 15)] := repeatDefect _ _ (by decide +kernel)
-- loi/communications/1987/1987014158#art:2~2: versions
theorem art_repeat_98d191657f05 : RepeatDefect [(1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 6), (6, 7), (9, 9), (9, 10), (10, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 24), (24, 25), (25, 26), (26, 27), (27, 28), (28, 31)]
    [(1, 2), (2, 2), (4, 3), (5, 3), (7, 4), (10, 6), (13, 9), (15, 10), (18, 12), (20, 13), (22, 14), (24, 15), (26, 16), (28, 17), (30, 18), (32, 19), (34, 20), (36, 21), (38, 22), (41, 24), (43, 25), (45, 26), (47, 27), (49, 28)] := repeatDefect _ _ (by decide +kernel)
-- loi/communications/1994/1994014292#art:2~2: versions
theorem art_repeat_33a02bb508d9 : RepeatDefect [(1, 2), (2, 5), (5, 6), (6, 8), (8, 9), (9, 12), (12, 13), (13, 14), (14, 16), (16, 18)]
    [(1, 2), (5, 5), (7, 6), (10, 8), (12, 9), (16, 12), (18, 13), (20, 14), (23, 16)] := repeatDefect _ _ (by decide +kernel)
-- loi/economie-pme-classes-moyennes-energie/2006/2006011161#art:13~2: amending text
theorem art_repeat_3fd5d21266e5 : RepeatDefect [(1, 13), (13, 42)]
    [(12, 13)] := repeatDefect _ _ (by decide +kernel)
-- loi/economie-pme-classes-moyennes-energie/2020/2020030349#art:5~2: suffix or variant
theorem art_repeat_0da39cf3c000 : RepeatDefect [(5, 5), (5, 5), (5, 5)]
    [(0, 5), (1, 5)] := repeatDefect _ _ (by decide +kernel)
-- loi/emploi-travail-concertation-sociale-securite-soc/2015/2015014139#art:2~2: amending text, suffix or variant
theorem art_repeat_ac258af39ecc : RepeatDefect [(1, 2), (2, 3), (3, 20)]
    [(1, 2), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- loi/emploi-travail-concertation-sociale-securite-soc/2018/2018204734#art:3~2: suffix or variant
theorem art_repeat_efb7d70ada0e : RepeatDefect [(1, 3), (3, 3), (3, 6)]
    [(2, 3), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- loi/emploi-travail-prevoyance-sociale/1987/1987012597#art:35~2: suffix or variant
theorem art_repeat_6cdc4863bfdc : RepeatDefect [(1, 35), (35, 49)]
    [(34, 35)] := repeatDefect _ _ (by decide +kernel)
-- loi/finances-prevoyance-sociale-classes-moyennes/1984/1984022160#art:5~2: suffix or variant, versions
theorem art_repeat_888f26b573ab : RepeatDefect [(1, 5), (5, 46), (46, 51), (51, 52), (52, 152), (152, 154)]
    [(4, 5), (46, 46), (52, 51), (54, 52), (155, 152)] := repeatDefect _ _ (by decide +kernel)
-- loi/finances/1993/1993003235#art:64~2: suffix or variant
theorem art_repeat_d4840d7227c5 : RepeatDefect [(1, 64), (64, 109), (109, 158)]
    [(63, 64), (109, 109)] := repeatDefect _ _ (by decide +kernel)
-- loi/interieur-fonction-publique-justice/1992/1992000606#art:25~2: suffix or variant
theorem art_repeat_b37d9350331f : RepeatDefect [(1, 25), (25, 25), (25, 44), (44, 44), (44, 44), (44, 44), (44, 44), (44, 44), (44, 44), (44, 46), (46, 61)]
    [(24, 25), (25, 25), (45, 44), (46, 44), (47, 44), (48, 44), (49, 44), (50, 44), (51, 44), (54, 46)] := repeatDefect _ _ (by decide +kernel)
-- loi/interieur-fonction-publique/1986/1987000020#art:20~2: versions
theorem art_repeat_276477dbace1 : RepeatDefect [(1, 20), (20, 28), (28, 28), (28, 31)]
    [(19, 20), (28, 28), (29, 28)] := repeatDefect _ _ (by decide +kernel)
-- loi/interieur/1998/1998000203#art:5~2: amending text
theorem art_repeat_40f6a6a26f7e : RepeatDefect [(1, 5), (5, 11)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1803/1803031601#art:82~2: versions
theorem art_repeat_8d41b325ce4e : RepeatDefect [(1, 82), (82, 121)]
    [(81, 82)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1836/1836043001#art:140~2: suffix or variant
theorem art_repeat_378abce59df1 : RepeatDefect [(1, 140), (140, 140), (140, 140), (140, 140), (140, 140), (140, 140), (140, 140), (140, 140), (140, 140), (140, 140), (140, 140), (140, 140), (140, 140), (140, 140), (140, 140), (140, 140), (140, 140), (140, 140), (140, 140), (140, 140), (140, 140), (140, 140), (140, 140), (140, 140), (140, 145)]
    [(139, 140), (140, 140), (141, 140), (142, 140), (143, 140), (144, 140), (145, 140), (146, 140), (147, 140), (148, 140), (149, 140), (150, 140), (151, 140), (152, 140), (153, 140), (154, 140), (155, 140), (156, 140), (157, 140), (158, 140), (159, 140), (160, 140), (161, 140), (162, 140)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1870/1870030450#art:1~2: versions
theorem art_repeat_d2cfeb1e7444 : RepeatDefect [(1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 6), (6, 7), (7, 7), (7, 8), (8, 8), (8, 9), (9, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 15), (15, 16), (16, 17), (17, 17), (17, 18), (18, 19), (19, 20)]
    [(0, 1), (2, 2), (3, 2), (5, 3), (6, 3), (8, 4), (9, 4), (11, 5), (13, 6), (15, 7), (16, 7), (18, 8), (19, 8), (21, 9), (22, 9), (24, 10), (26, 11), (28, 12), (30, 13), (32, 14), (34, 15), (35, 15), (37, 16), (39, 17), (40, 17), (42, 18), (44, 19)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1919/1919091501#art:3~2: versions
theorem art_repeat_99734c0942ad : RepeatDefect [(1, 3), (3, 4), (4, 84), (84, 105), (105, 106), (106, 107), (107, 108), (108, 109), (109, 110), (110, 111), (111, 112), (112, 141)]
    [(2, 3), (4, 4), (85, 84), (107, 105), (109, 106), (111, 107), (113, 108), (115, 109), (117, 110), (119, 111), (121, 112)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1925/1925031050#art:11~2: versions
theorem art_repeat_339e9a4b5812 : RepeatDefect [(1, 11), (11, 13), (13, 31)]
    [(10, 11), (13, 13)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1926/1926072350#art:23~2: versions, suffix or variant
theorem art_repeat_e6e34431044c : RepeatDefect [(1, 23), (23, 31), (31, 81), (81, 106), (106, 107), (107, 181)]
    [(22, 23), (31, 31), (82, 81), (108, 106), (110, 107)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1932/1932080450#art:23~2: versions
theorem art_repeat_73667d1307bb : RepeatDefect [(1, 23), (23, 74), (74, 75), (75, 117)]
    [(22, 23), (74, 74), (76, 75)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1933/1933081450#art:1~2: versions
theorem art_repeat_f15d75557ffc : RepeatDefect [(1, 1), (1, 2), (2, 4), (4, 5), (5, 6), (6, 7), (7, 7)]
    [(0, 1), (2, 2), (5, 4), (7, 5), (9, 6), (11, 7)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1935/1935113052#art:174~2: suffix or variant
theorem art_repeat_d4fd64b9ef15 : RepeatDefect [(165, 174), (174, 174), (174, 219)]
    [(9, 174), (10, 174)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1949/1949122210#art:4~2: versions
theorem art_repeat_52b15ab0452e : RepeatDefect [(1, 4), (4, 15)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1954/1954031601#art:23~2: versions
theorem art_repeat_3f7f65e0aa3c : RepeatDefect [(1, 23), (23, 24), (24, 26)]
    [(22, 23), (24, 24)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1956/1956050202#art:17~2: versions
theorem art_repeat_8e0e0fe27e89 : RepeatDefect [(1, 17), (17, 27), (27, 29)]
    [(16, 17), (27, 27)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1961/1961021401#art:72~2: versions
theorem art_repeat_81d5589dbb5b : RepeatDefect [(1, 72), (72, 115), (115, 116), (116, 117), (117, 134)]
    [(71, 72), (115, 115), (117, 116), (119, 117)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1964/1964032105#art:5~2: versions
theorem art_repeat_b38eea0ea390 : RepeatDefect [(1, 5), (5, 8), (8, 10), (10, 11), (11, 12), (12, 13), (13, 15), (15, 18)]
    [(4, 5), (8, 8), (11, 10), (13, 11), (15, 12), (17, 13), (20, 15)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1964/1964032508#art:2~2: versions
theorem art_repeat_9f1f0e8ad6b0 : RepeatDefect [(1, 2), (2, 3), (3, 6), (6, 13), (13, 15), (15, 21)]
    [(1, 2), (3, 3), (7, 6), (15, 13), (18, 15)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1965/1965021902#art:12~2: suffix or variant
theorem art_repeat_2073f92abe6c : RepeatDefect [(1, 12), (12, 13), (13, 13), (13, 13), (13, 16)]
    [(11, 12), (13, 13), (14, 13), (15, 13)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1965/1965041207#art:35~2: suffix or variant
theorem art_repeat_38f511fc1bb8 : RepeatDefect [(1, 35), (35, 35), (35, 35), (35, 35), (35, 35), (35, 56)]
    [(34, 35), (35, 35), (36, 35), (37, 35), (38, 35)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1965/1965041214#art:1~2: versions, suffix or variant
theorem art_repeat_9c572a24613f : RepeatDefect [(1, 1), (1, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 15), (15, 18), (18, 20), (20, 25)]
    [(0, 1), (15, 15), (16, 15), (17, 15), (18, 15), (19, 15), (20, 15), (21, 15), (22, 15), (23, 15), (24, 15), (25, 15), (26, 15), (27, 15), (28, 15), (29, 15), (30, 15), (31, 15), (32, 15), (33, 15), (34, 15), (35, 15), (36, 15), (40, 18), (43, 20)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1966/1966071850#art:53~2: versions
theorem art_repeat_359412e2b429 : RepeatDefect [(1, 53), (53, 70)]
    [(52, 53)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1968/1968031601#art:24~2: versions, suffix or variant
theorem art_repeat_7832ef5da4d3 : RepeatDefect [(1, 24), (24, 25), (25, 27), (27, 30), (30, 55), (55, 63), (63, 70)]
    [(23, 24), (25, 25), (28, 27), (32, 30), (58, 55), (67, 63)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1968/1968120503#art:50~2: suffix or variant
theorem art_repeat_acec3290a045 : RepeatDefect [(1, 50), (50, 50), (50, 51), (51, 73)]
    [(49, 50), (50, 50), (52, 51)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1970/1970123001#art:25~2: versions
theorem art_repeat_8110900f6fdb : RepeatDefect [(1, 25), (25, 25), (25, 36), (36, 36), (36, 48)]
    [(24, 25), (25, 25), (37, 36), (38, 36)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1971/1971063001#art:1~2: second text
theorem art_repeat_a8f31c23c00a : RepeatDefect [(1, 1), (1, 1), (1, 33)]
    [(0, 1), (1, 1)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1971/1971072005#art:1~2: versions, second text, repealed or reserved item
theorem art_repeat_988d55e7efd9 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 5), (5, 5), (5, 6), (6, 6), (6, 7), (7, 7), (7, 7), (7, 8), (8, 8), (8, 9), (9, 9), (9, 10), (10, 10), (10, 11), (11, 11), (11, 12), (12, 12), (12, 12), (12, 12), (12, 13), (13, 13), (13, 14), (14, 14), (14, 15), (15, 15), (15, 16), (16, 16), (16, 16), (16, 17), (17, 17), (17, 18), (18, 18), (18, 18), (18, 18), (18, 19), (19, 19), (19, 19), (19, 19), (19, 20), (20, 20), (20, 21), (21, 21), (21, 22), (22, 22), (22, 23), (23, 23), (23, 25), (25, 25), (25, 26), (26, 26), (26, 27), (27, 27), (27, 28), (28, 28), (28, 28), (28, 29), (29, 29), (29, 33)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (5, 2), (6, 2), (8, 3), (9, 3), (11, 4), (12, 4), (14, 5), (15, 5), (16, 5), (17, 5), (19, 6), (20, 6), (22, 7), (23, 7), (24, 7), (26, 8), (27, 8), (29, 9), (30, 9), (32, 10), (33, 10), (35, 11), (36, 11), (38, 12), (39, 12), (40, 12), (41, 12), (43, 13), (44, 13), (46, 14), (47, 14), (49, 15), (50, 15), (52, 16), (53, 16), (54, 16), (56, 17), (57, 17), (59, 18), (60, 18), (61, 18), (62, 18), (64, 19), (65, 19), (66, 19), (67, 19), (69, 20), (70, 20), (72, 21), (73, 21), (75, 22), (76, 22), (78, 23), (79, 23), (82, 25), (83, 25), (85, 26), (86, 26), (88, 27), (89, 27), (91, 28), (92, 28), (93, 28), (95, 29), (96, 29)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1973/1973A71207#art:5~2: versions
theorem art_repeat_6e9cf601247d : RepeatDefect [(1, 5), (5, 68)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1973/1973B71207#art:44~2: versions
theorem art_repeat_f73865b5b007 : RepeatDefect [(1, 44), (44, 57)]
    [(43, 44)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1973/1973C71207#art:5~2: versions
theorem art_repeat_19d0d8aa3273 : RepeatDefect [(1, 5), (5, 47), (47, 50)]
    [(4, 5), (47, 47)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1975/1975032805#art:1~2: versions
theorem art_repeat_29fe9e044690 : RepeatDefect [(1, 1), (1, 3), (3, 3), (3, 4), (4, 5), (5, 8), (8, 9), (9, 14)]
    [(0, 1), (3, 3), (4, 3), (6, 4), (8, 5), (12, 8), (14, 9)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1975/1975071802#art:16~2: versions
theorem art_repeat_c637ca994a73 : RepeatDefect [(1, 16), (16, 25)]
    [(15, 16)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1976/1976A70810#art:42~2: suffix or variant
theorem art_repeat_df88d2acd0a2 : RepeatDefect [(1, 42), (42, 42), (42, 128), (128, 128), (128, 128), (128, 193)]
    [(41, 42), (42, 42), (129, 128), (130, 128), (131, 128)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1976/1976B70810#art:6~2: versions
theorem art_repeat_763f04bad37f : RepeatDefect [(1, 6), (6, 41), (41, 42), (42, 43), (43, 46), (46, 48), (48, 60), (60, 79), (79, 89), (89, 90), (90, 101), (101, 104), (104, 113), (113, 141), (141, 152)]
    [(5, 6), (41, 41), (43, 42), (45, 43), (49, 46), (52, 48), (65, 60), (85, 79), (96, 89), (98, 90), (110, 101), (114, 104), (124, 113), (153, 141)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1976/1976D70810#art:21~2: versions, suffix or variant
theorem art_repeat_ac85acc7610d : RepeatDefect [(1, 21), (21, 22), (22, 25), (25, 38), (38, 135), (135, 135), (135, 151)]
    [(20, 21), (22, 22), (26, 25), (40, 38), (138, 135), (139, 135)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1978/1978011006#art:2~2: versions
theorem art_repeat_0072b41d3cc3 : RepeatDefect [(1, 2), (2, 63)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1978/1978080401#art:32~2: suffix or variant
theorem art_repeat_74085f6214d6 : RepeatDefect [(1, 32), (32, 155)]
    [(31, 32)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1978/1978080501#art:83~2: versions
theorem art_repeat_92e88be6dce2 : RepeatDefect [(1, 83), (83, 89)]
    [(82, 83)] := repeatDefect _ _ (by decide +kernel)
-- loi/justel/1980/1980080901#art:32~2: versions
theorem art_repeat_4372d27093ab : RepeatDefect [(1, 32), (32, 50)]
    [(31, 32)] := repeatDefect _ _ (by decide +kernel)
-- loi/justice/2019/2019011569#art:21~2: suffix or variant
theorem art_repeat_903cde9dbee2 : RepeatDefect [(1, 21), (21, 37)]
    [(20, 21)] := repeatDefect _ _ (by decide +kernel)
-- loi/justice/2019/2019012931#art:8~2: suffix or variant
theorem art_repeat_b8033c9595fc : RepeatDefect [(1, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 22)]
    [(7, 8), (8, 8), (9, 8), (10, 8), (11, 8), (12, 8), (13, 8), (14, 8), (15, 8), (16, 8)] := repeatDefect _ _ (by decide +kernel)
-- loi/premier-ministre/1987/1987021017#art:10~2: versions
theorem art_repeat_b6acfc6c5473 : RepeatDefect [(1, 10), (10, 10), (10, 17), (17, 17), (17, 17), (17, 18), (18, 18), (18, 18), (18, 26)]
    [(9, 10), (10, 10), (18, 17), (19, 17), (20, 17), (22, 18), (23, 18), (24, 18)] := repeatDefect _ _ (by decide +kernel)
-- loi/premier-ministre/1991/1991021064#art:54~2: suffix or variant
theorem art_repeat_ca26ff06d40d : RepeatDefect [(1, 54), (54, 59), (59, 245)]
    [(53, 54), (59, 59)] := repeatDefect _ _ (by decide +kernel)
-- loi/premier-ministre/1992/1992021199#art:118~2: versions
theorem art_repeat_50b3fe55ddbb : RepeatDefect [(1, 118), (118, 119), (119, 120), (120, 121), (121, 123), (123, 125), (125, 128), (128, 130), (130, 134), (134, 135), (135, 136), (136, 137), (137, 139), (139, 167)]
    [(117, 118), (119, 119), (121, 120), (123, 121), (126, 123), (129, 125), (133, 128), (136, 130), (141, 134), (143, 135), (145, 136), (147, 137), (150, 139)] := repeatDefect _ _ (by decide +kernel)
-- loi/premier-ministre/1993/1994021012#art:65~2: suffix or variant
theorem art_repeat_44062cb85235 : RepeatDefect [(1, 65), (65, 65), (65, 69)]
    [(64, 65), (65, 65)] := repeatDefect _ _ (by decide +kernel)
-- loi/premier-ministre/1994/1994021117#art:68~2: versions
theorem art_repeat_42c18bbc7de9 : RepeatDefect [(1, 68), (68, 136)]
    [(67, 68)] := repeatDefect _ _ (by decide +kernel)
-- loi/prevoyance-sociale/1985/1985023620#art:7~2: repealed or reserved item
theorem art_repeat_0a320e3b7dd2 : RepeatDefect [(1, 7), (7, 133)]
    [(6, 7)] := repeatDefect _ _ (by decide +kernel)
-- loi/prevoyance-sociale/1987/1987022077#art:6~2: versions
theorem art_repeat_8e65d070104c : RepeatDefect [(1, 6), (6, 30)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- loi/sante-publique-environnement-emploi-travail/1994/1994025189#art:27~2: suffix or variant
theorem art_repeat_1b7ff887d10a : RepeatDefect [(1, 27), (27, 69)]
    [(26, 27)] := repeatDefect _ _ (by decide +kernel)
-- loi/sante-publique-environnement/1994/1994025254#art:4~2: suffix or variant
theorem art_repeat_17f65b03e844 : RepeatDefect [(1, 4), (4, 20), (20, 24)]
    [(3, 4), (20, 20)] := repeatDefect _ _ (by decide +kernel)
-- loi/sante-publique-securite-chaine-alimentaire-envir/2009/2009024465#art:30~2: suffix or variant
theorem art_repeat_5e4c5fef9645 : RepeatDefect [(1, 30), (30, 60)]
    [(29, 30)] := repeatDefect _ _ (by decide +kernel)
-- loi/sante-publique-securite-chaine-alimentaire-envir/2019/2019041141#art:85~2: versions
theorem art_repeat_d2b551feb00f : RepeatDefect [(1, 85), (85, 86), (86, 87), (87, 88)]
    [(84, 85), (86, 86), (88, 87)] := repeatDefect _ _ (by decide +kernel)
-- ordonnance/brussels-capital/2023/2023045801#art:247~2: suffix or variant
theorem art_repeat_f6ae63b1b9d9 : RepeatDefect [(1, 2), (247, 247), (247, 247), (247, 247), (247, 247)]
    [(2, 247), (3, 247), (4, 247)] := repeatDefect _ _ (by decide +kernel)
-- ordonnance/cocom/2019/2019011779#art:9~2: suffix or variant
theorem art_repeat_2f86eb10d75f : RepeatDefect [(1, 6), (8, 9), (9, 18)]
    [(7, 9)] := repeatDefect _ _ (by decide +kernel)
-- ordonnance/cocom/2019/2019012118#art:24~2: versions
theorem art_repeat_ddba97bd1955 : RepeatDefect [(1, 24), (24, 40)]
    [(23, 24)] := repeatDefect _ _ (by decide +kernel)
-- protocole/affaires-etrangeres-commerce-exterieur-cooperati/2017/2018A15720#art:2~2: suffix or variant
theorem art_repeat_6d08edd6f454 : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2)]
    [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2), (8, 2)] := repeatDefect _ _ (by decide +kernel)
-- reglement/cocom/2020/2020A31632#art:13~2: suffix or variant
theorem art_repeat_9f2d8796bfca : RepeatDefect [(1, 7), (9, 13), (13, 17)]
    [(11, 13)] := repeatDefect _ _ (by decide +kernel)
-- reglement/cocom/2023/2023A47752#art:13~2: suffix or variant
theorem art_repeat_a953829ac712 : RepeatDefect [(1, 13), (13, 17)]
    [(12, 13)] := repeatDefect _ _ (by decide +kernel)
-- reglement/justel/1979/1979110650#art:9~2: suffix or variant
theorem art_repeat_92a6fca58e7d : RepeatDefect [(0, 9), (9, 9)]
    [(9, 9)] := repeatDefect _ _ (by decide +kernel)
-- wetboek/strafwetboek#art:37~2: suffix or variant
theorem art_repeat_de0ada40a9b1 : RepeatDefect [(2, 37), (37, 433), (433, 433), (433, 433), (433, 433), (433, 433), (433, 566)]
    [(35, 37), (432, 433), (433, 433), (434, 433), (435, 433), (436, 433)] := repeatDefect _ _ (by decide +kernel)
-- arrete/premier-ministre-affaires-economiques-finances/1994/1994021332#art:1: amending text
theorem par_jump_dab85d983be7 : JumpDefect [(1, 1), (28, 32)]
    [(0, 1, 28)] := jumpDefect _ _ (by decide +kernel)
-- arrete/sante-publique-securite-chaine-alimentaire-envir/2009/2009024029#text: amending text
theorem par_jump_8126fccc9a78 : JumpDefect [(3, 3), (21, 21)]
    [(0, 3, 21)] := jumpDefect _ _ (by decide +kernel)
-- decret/communaute-flamande/1999/1999035925#art:3: amending text
theorem par_jump_405dbac623af : JumpDefect [(9, 9), (22, 22)]
    [(0, 9, 22)] := jumpDefect _ _ (by decide +kernel)
-- decret/french-community/2000/2000029461#art:11: amending text
theorem par_jump_98cd9035705c : JumpDefect [(13, 15), (46, 50)]
    [(2, 15, 46)] := jumpDefect _ _ (by decide +kernel)
-- loi/finances/1994/1995003738#art:4.01.2: budget headings; list corrected: cut where another list begins
theorem par_jump_87b80da69a18 : JumpDefect [(13, 15), (18, 18)]
    [(2, 15, 18)] := jumpDefect _ _ (by decide +kernel)
-- arrete/classes-moyennes-agriculture/1995/1995016105#art:1~2: second text, versions
theorem art_repeat_672ba434ec78 : RepeatDefect [(1, 1), (1, 3), (3, 4), (4, 5), (5, 7), (7, 9), (9, 11), (11, 15), (15, 17), (17, 25)]
    [(0, 1), (3, 3), (5, 4), (7, 5), (10, 7), (13, 9), (16, 11), (21, 15), (24, 17)] := repeatDefect _ _ (by decide +kernel)
-- arrete/classes-moyennes/1979/1979032750#art:5~2: amending text, versions
theorem art_repeat_f32fd9b6c2d8 : RepeatDefect [(1, 5), (5, 5), (5, 5), (5, 6), (6, 7), (7, 13), (13, 14), (14, 14), (14, 15), (15, 18), (18, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 22), (22, 22), (22, 25)]
    [(4, 5), (5, 5), (6, 5), (8, 6), (10, 7), (17, 13), (19, 14), (20, 14), (22, 15), (26, 18), (27, 18), (29, 19), (31, 20), (33, 21), (35, 22), (36, 22), (37, 22)] := repeatDefect _ _ (by decide +kernel)
-- reglement/affaires-etrangeres-commerce-exterieur-cooperati/1989/1989053151#art:2~2: versions
theorem art_repeat_fb7695037619 : RepeatDefect [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 9), (9, 11), (11, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 20), (20, 21), (21, 22), (22, 23), (23, 25), (25, 26), (26, 27), (27, 30)]
    [(1, 2), (3, 3), (5, 4), (7, 5), (9, 6), (13, 9), (16, 11), (20, 14), (22, 15), (24, 16), (26, 17), (28, 18), (31, 20), (33, 21), (35, 22), (37, 23), (40, 25), (42, 26), (44, 27)] := repeatDefect _ _ (by decide +kernel)

/-! ## Withdrawn: the list was read wrongly (344)

The theorem is true of its own numbers, but the law does not print them as one list, so it says nothing about the
law. Two lists; outer and inner list: numbers of different lists were joined. New heading: another list begins there.
Two columns: a table or two languages side by side. Number in the line: the number said to be missing is printed
inside a line or in another form. Not an item number: part of a longer label, an amount, a reference. Items between:
items with those numbers stand between the two and were missed, or belong to another list. Another series; broken
line; printed range: the next number is not the next item. -/
-- arrete/justel/1969/1969112813#art:48: not an item number
theorem par_jump_0cd1f389920f : JumpDefect [(400, 400), (460, 463), (700, 700), (931, 932), (934, 934)]
    [(0, 400, 460), (4, 463, 700), (5, 700, 931), (7, 932, 934)] := jumpDefect _ _ (by decide +kernel)
-- accord/affaires-etrangeres-commerce-exterieur-cooperati/2023/2023A44046#text: two lists (+ 41 more, also read
--   wrongly)
theorem par_repeat_654c974c9054 : RepeatDefect [(1, 2), (2, 2)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- accord/chambres-federales/2020/2022A20788#sec:3: two lists (+ 6 more, also read wrongly)
theorem par_repeat_04f7a13d95dd : RepeatDefect [(1, 2), (2, 4)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/agence-federale-medicaments-produits-sante/2017/2017040832#art:2: two lists (+ 3 more, also read wrongly)
theorem par_repeat_d1d9856a2d34 : RepeatDefect [(1, 3), (3, 4)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- autre/prevoyance-sociale/1994/1994122451#text: two lists (+ 1 more, also read wrongly)
theorem par_repeat_bd5cb1c41728 : RepeatDefect [(1, 2), (2, 6)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/1995/1995035883#art:5.43.3.10: number in the line (+ 12 more, also read wrongly)
theorem par_jump_11a5c5ecd37f : JumpDefect [(1, 2), (4, 5)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- arrete/finances/2025/2025004947#text: number in the line
theorem par_jump_6ffb413c4cb7 : JumpDefect [(1, 18), (20, 71), (73, 117)]
    [(17, 18, 20), (69, 71, 73)] := jumpDefect _ _ (by decide +kernel)
-- loi/interieur/2022/2024004483#art:11: outer and inner list
theorem par_jump_c8e14ddea573 : JumpDefect [(1, 3), (12, 12)]
    [(2, 3, 12)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/1998/1998036228#art:26~2: two lists
theorem art_repeat_a21ac5183f15 : RepeatDefect [(1, 26), (26, 46)]
    [(25, 26)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2002/2002035718#art:14~2: two lists
theorem art_repeat_c656a3df8888 : RepeatDefect [(1, 14), (14, 15)]
    [(13, 14)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2009/2009035405#art:21~2: two lists
theorem art_repeat_959052de0851 : RepeatDefect [(1, 21), (21, 26), (26, 29), (29, 29), (29, 29), (29, 29), (29, 32), (32, 62)]
    [(20, 21), (26, 26), (30, 29), (31, 29), (32, 29), (33, 29), (37, 32)] := repeatDefect _ _ (by decide +kernel)
-- arrete/region-wallonne/2002/2002028224#art:17~2: two lists
theorem art_repeat_a01bdb4a07c7 : RepeatDefect [(1, 17), (17, 59)]
    [(16, 17)] := repeatDefect _ _ (by decide +kernel)
-- arrete/region-wallonne/2004/2004027005#art:10~2: two lists
theorem art_repeat_a44a5b9c498b : RepeatDefect [(1, 10), (10, 58)]
    [(9, 10)] := repeatDefect _ _ (by decide +kernel)
-- autre/justel/1947/1947092752#art:844~2: not an item number
theorem art_repeat_153ed4f900ba : RepeatDefect [(829, 844), (844, 845), (845, 845), (845, 845), (845, 845), (845, 845), (845, 845), (845, 849)]
    [(15, 844), (17, 845), (18, 845), (19, 845), (20, 845), (21, 845), (22, 845)] := repeatDefect _ _ (by decide +kernel)
-- circulaire/autorite-flamande/1997/1997801945#art:23~2: not an item number
theorem art_repeat_48f18211a8f4 : RepeatDefect [(22, 23), (23, 23)]
    [(1, 23)] := repeatDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2013/2014035384#art:185~2: two lists
theorem art_repeat_26c478b3c556 : RepeatDefect [(1, 185), (185, 185)]
    [(184, 185)] := repeatDefect _ _ (by decide +kernel)
-- decret/french-community/2022/2022040819#art:1~2: not an item number
theorem art_repeat_5216715027ea : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 2), (4, 14)]
    [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (7, 1), (8, 1), (9, 1)] := repeatDefect _ _ (by decide +kernel)
-- arrete/french-community/1999/2000029024#pre: a budget code, not a date
theorem date_1941_2_31 : NoSuchDate 1941 2 31 28 := noSuchDate (by decide)
-- arrete/autorite-flamande/2009/2009036144#art:8: new heading
theorem par_repeat_d70fd74c5cd9 : RepeatDefect [(30, 30), (30, 30)]
    [(0, 30)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2011/2011036026#art:4: two lists (+ 1 more, also read wrongly)
theorem par_repeat_854e64de4e03 : RepeatDefect [(1, 2), (2, 2), (2, 5)]
    [(1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2011/2011205395#art:2: two columns
theorem par_repeat_f8bc7ca5fdea : RepeatDefect [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 16)]
    [(1, 2), (3, 3), (5, 4), (7, 5), (9, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2013/2013035396#art:2: not an item number (+ 1 more, also read wrongly)
theorem par_repeat_11b18b0b5ccb : RepeatDefect [(1, 6), (6, 10), (10, 14)]
    [(5, 6), (10, 10)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2013/2013035649#art:239: outer and inner list
theorem par_repeat_62c1d3f92602 : RepeatDefect [(1, 2), (2, 8)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2017020241#text: not an item number
theorem par_repeat_e72a45e454c6 : RepeatDefect [(1, 6), (6, 10), (10, 12), (14, 17)]
    [(5, 6), (10, 10)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2023/2023041607#art:4: new heading (+ 1 more, also read wrongly)
theorem par_repeat_aec146f13a15 : RepeatDefect [(6, 6), (12, 12), (12, 12)]
    [(1, 12)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2024/2024006510#art:18: two lists (+ 2 more, also read wrongly)
theorem par_repeat_f9f63735c252 : RepeatDefect [(1, 5), (5, 5)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/brussels-capital/2010/2010031349#art:6: not an item number
theorem par_repeat_25c1a89515be : RepeatDefect [(1, 1), (88, 88), (88, 88)]
    [(1, 88)] := repeatDefect _ _ (by decide +kernel)
-- arrete/brussels-capital/2011/2011031557#art:1: two columns
theorem par_repeat_711816cabc89 : RepeatDefect [(9, 10), (10, 11), (11, 12), (12, 12)]
    [(1, 10), (3, 11), (5, 12)] := repeatDefect _ _ (by decide +kernel)
-- arrete/brussels-capital/2026/2026004888#text: two lists
theorem par_repeat_40d804480930 : RepeatDefect [(2, 2), (2, 9)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/communaute-germanophone/2016/2016201964#art:4: two lists
theorem par_repeat_80e1eed28545 : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2)]
    [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2), (8, 2), (9, 2), (10, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/communications/1994/1994014291#art:37: two lists, two columns
theorem par_repeat_eb97cce65de7 : RepeatDefect [(1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 4)]
    [(1, 2), (2, 2), (4, 3), (5, 3), (7, 4), (8, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/economie-pme-classes-moyennes-energie/2010/2010011083#art:1~2: two columns
theorem par_repeat_b8f0d269173e : RepeatDefect [(1, 1), (4, 4), (4, 4), (10, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 22), (22, 23), (23, 28), (28, 31), (31, 36), (36, 37), (37, 38), (38, 39), (39, 40), (40, 42), (44, 46), (55, 57), (57, 58), (61, 64), (69, 69), (71, 71)]
    [(1, 4), (5, 12), (7, 13), (9, 14), (11, 15), (13, 16), (20, 22), (22, 23), (28, 28), (32, 31), (38, 36), (40, 37), (42, 38), (44, 39), (46, 40), (55, 57)] := repeatDefect _ _ (by decide +kernel)
-- arrete/economie-pme-classes-moyennes-energie/2016/2016011040#art:1~2: two columns
theorem par_repeat_7015d7082877 : RepeatDefect [(1, 1), (4, 5), (10, 13), (13, 14), (14, 15), (15, 15), (18, 21), (29, 29), (31, 32), (39, 40), (40, 41), (44, 45), (47, 49), (58, 60), (60, 61), (64, 65), (69, 72), (78, 78), (81, 81), (81, 81), (86, 86), (90, 90)]
    [(6, 13), (8, 14), (10, 15), (20, 40), (30, 60), (40, 81)] := repeatDefect _ _ (by decide +kernel)
-- arrete/finances/2010/2010003489#art:30: two lists (+ 4 more, also read wrongly)
theorem par_repeat_9e8b7866f5f0 : RepeatDefect [(15, 15), (15, 15)]
    [(0, 15)] := repeatDefect _ _ (by decide +kernel)
-- arrete/finances/2012/2012003321#art:30: two lists (+ 1 more, also read wrongly)
theorem par_repeat_e80a46803143 : RepeatDefect [(17, 17), (17, 17)]
    [(0, 17)] := repeatDefect _ _ (by decide +kernel)
-- arrete/french-community/2016/2016029578#art:6: two lists
theorem par_repeat_d6ec4f3ae15a : RepeatDefect [(101, 101), (101, 101)]
    [(0, 101)] := repeatDefect _ _ (by decide +kernel)
-- arrete/french-community/2019/2019014241#art:8: outer and inner list
theorem par_repeat_b69af6fba0de : RepeatDefect [(1, 4), (4, 10)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/french-community/2025/2025009996#art:2: not an item number
theorem par_repeat_7e428dd8705f : RepeatDefect [(1, 1), (4, 4), (4, 4), (4, 4), (4, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 6), (6, 6)]
    [(1, 4), (2, 4), (3, 4), (5, 5), (6, 5), (7, 5), (8, 5), (9, 5), (10, 5), (11, 5), (12, 5), (14, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/french-community/2025/2025009996#art:20: not an item number (+ 6 more, also read wrongly)
theorem par_repeat_fe76479c07a0 : RepeatDefect [(6, 6), (6, 6)]
    [(0, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/interieur-fonction-publique/1994/1995000380#art:7: not an item number
theorem par_repeat_760aee6fc257 : RepeatDefect [(1, 8), (8, 10)]
    [(7, 8)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1967/1967122103#art:34: two lists (+ 1 more, also read wrongly)
theorem par_repeat_fd459325c4bc : RepeatDefect [(2, 2), (2, 4)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1973/1973113010#art:8: two lists (+ 1 more, also read wrongly)
theorem par_repeat_a15cefa77369 : RepeatDefect [(2, 2), (2, 2), (2, 2)]
    [(0, 2), (1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justel/1974/1974101007#art:2: two lists (+ 1 more, also read wrongly)
theorem par_repeat_d61a3c21d0c9 : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2)]
    [(0, 2), (1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justice/2019/2019011502#art:3: two lists (+ 2 more, also read wrongly)
theorem par_repeat_10dd700a0e4a : RepeatDefect [(7, 7), (7, 7)]
    [(0, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/region-wallonne/1993/1994027098#art:7: two lists (+ 1 more, also read wrongly)
theorem par_repeat_3b23f278c704 : RepeatDefect [(3, 3), (3, 3)]
    [(0, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/sante-publique-securite-chaine-alimentaire-envir/2019/2019013662#art:2: two lists
theorem par_repeat_f67cad0eb848 : RepeatDefect [(692, 692), (692, 692), (707, 707), (730, 735)]
    [(0, 692)] := repeatDefect _ _ (by decide +kernel)
-- arrete/securite-sociale/2026/2026003131#art:1: outer and inner list
theorem par_repeat_14f106aa6d3a : RepeatDefect [(1, 3), (3, 8)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- autre/affaires-etrangeres-commerce-exterieur-cooperati/1992/1992032454#art:19: outer and inner list
theorem par_repeat_0e450b47ae98 : RepeatDefect [(1, 4), (4, 14)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- autre/affaires-etrangeres-commerce-exterieur-cooperati/2011/2013B15090#art:55: outer and inner list
theorem par_repeat_b4dac0f0bc26 : RepeatDefect [(1, 4), (4, 5)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- autre/chambres-federales/2011/2011018124#text: not an item number
theorem par_repeat_e6c69aa8f6bf : RepeatDefect [(2, 6), (6, 11)]
    [(4, 6)] := repeatDefect _ _ (by decide +kernel)
-- autre/justel/1968/1968031501#art:28: two lists (+ 3 more, also read wrongly)
theorem par_repeat_124b3bd4c099 : RepeatDefect [(1, 2), (2, 11), (13, 14)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- autre/justice/2009/2009009861#art:13~2: two columns (+ 9 more, also read wrongly)
theorem par_repeat_109d79d57e47 : RepeatDefect [(1, 2), (2, 3), (3, 4), (4, 5), (5, 5)]
    [(1, 2), (3, 3), (5, 4), (7, 5)] := repeatDefect _ _ (by decide +kernel)
-- autre/justice/2009/2009009861#art:17~2: two columns (+ 4 more, also read wrongly)
theorem par_repeat_436ab247157a : RepeatDefect [(1, 2), (2, 3), (3, 4), (4, 4)]
    [(1, 2), (3, 3), (5, 4)] := repeatDefect _ _ (by decide +kernel)
-- autre/postes-telegraphes-telephones/2012/2012018478#text: two columns, two lists (+ 1 more, also read wrongly)
theorem par_repeat_9c495d5e4e54 : RepeatDefect [(1, 2), (2, 2), (2, 2), (2, 3), (3, 3)]
    [(1, 2), (2, 2), (3, 2), (5, 3)] := repeatDefect _ _ (by decide +kernel)
-- circulaire/autorite-flamande/1998/1998035530#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_repeat_7c3ee88c15c7 : RepeatDefect [(1, 3), (3, 5)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- circulaire/interieur-fonction-publique/1992/1992801267#text: two columns
theorem par_repeat_e601c0357f28 : RepeatDefect [(1, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3)]
    [(2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (7, 3), (8, 3)] := repeatDefect _ _ (by decide +kernel)
-- circulaire/interieur-fonction-publique/1994/1994801584#art:2m: two lists
theorem par_repeat_2db4b84965e0 : RepeatDefect [(2, 2), (2, 4), (6, 8)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- circulaire/wallonia-service/2022/2022B15574#art:m: outer and inner list
theorem par_repeat_e6bc3e6128ea : RepeatDefect [(1, 4), (4, 9)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- convention/justel/1973/1973102502#art:77: two lists
theorem par_repeat_82d69a5f6f2f : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 3)]
    [(0, 2), (1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- decret/communaute-flamande/1995/1996035225#art:52: two lists
theorem par_repeat_a1208f0bc529 : RepeatDefect [(1, 2), (2, 7)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- decret/communaute-flamande/1997/1997035971#art:3: two lists
theorem par_repeat_6829db54f336 : RepeatDefect [(1, 5), (7, 7), (7, 8)]
    [(5, 7)] := repeatDefect _ _ (by decide +kernel)
-- decret/region-wallonne/2003/2004200061#art:14: two lists, two columns
theorem par_repeat_1574792dbee3 : RepeatDefect [(1, 2), (2, 2), (2, 2), (2, 2)]
    [(1, 2), (2, 2), (3, 2)] := repeatDefect _ _ (by decide +kernel)
-- decret/region-wallonne/2003/2004200061#art:37: two columns, outer and inner list
theorem par_repeat_f2792a0fb682 : RepeatDefect [(1, 1), (3, 3), (3, 3), (3, 3)]
    [(1, 3), (2, 3)] := repeatDefect _ _ (by decide +kernel)
-- decret/region-wallonne/2003/2004200061#art:47: two columns
theorem par_repeat_6e771cb27eef : RepeatDefect [(1, 2), (2, 3), (3, 3), (3, 3)]
    [(1, 2), (3, 3), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- loi/affaires-etrangeres-commerce-exterieur-cooperati/2006/2006015141#art:2: two lists (+ 1 more, also read
--   wrongly)
theorem par_repeat_096dbc166121 : RepeatDefect [(4, 4), (4, 4)]
    [(0, 4)] := repeatDefect _ _ (by decide +kernel)
-- reglement/chambres-federales/2015/2015018266#text: two columns
theorem par_repeat_1af18918cb9e : RepeatDefect [(1, 3), (3, 4), (4, 4), (6, 7), (7, 8)]
    [(2, 3), (4, 4), (7, 7)] := repeatDefect _ _ (by decide +kernel)
-- reglement/securite-sociale/2011/2011022118#art:3: two columns
theorem par_repeat_e5e26cc09e05 : RepeatDefect [(1, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2)]
    [(1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2), (8, 2), (9, 2)] := repeatDefect _ _ (by decide +kernel)
-- accord/communaute-germanophone-service-public-wallonie/2019/2019206045#art:5: not an item number, number in the
--   line
theorem par_jump_4ce456752b58 : JumpDefect [(0, 0), (3, 3), (6, 7)]
    [(0, 0, 3), (1, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- accord/communaute-germanophone-service-public-wallonie/2019/2019206045#art:7: not an item number, number in the
--   line
theorem par_jump_0cd42ae67bca : JumpDefect [(0, 0), (3, 5), (7, 10), (12, 14)]
    [(0, 0, 3), (3, 5, 7), (7, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- accord/communaute-germanophone-service-public-wallonie/2019/2019206045#art:8: not an item number, number in the
--   line
theorem par_jump_a2827a5b301f : JumpDefect [(0, 0), (3, 9), (11, 16), (18, 24), (26, 30)]
    [(0, 0, 3), (7, 9, 11), (13, 16, 18), (20, 24, 26)] := jumpDefect _ _ (by decide +kernel)
-- accord/communaute-germanophone-service-public-wallonie/2019/2019206045#art:9: not an item number
theorem par_jump_b1b4c1cbe3d4 : JumpDefect [(0, 0), (4, 4)]
    [(0, 0, 4)] := jumpDefect _ _ (by decide +kernel)
-- accord/communaute-germanophone-service-public-wallonie/2019/2019206045#art:10: not an item number, number in the
--   line
theorem par_jump_70e8b6495904 : JumpDefect [(0, 0), (3, 3), (6, 6)]
    [(0, 0, 3), (1, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- accord/communaute-germanophone-service-public-wallonie/2019/2019206045#art:12: not an item number, number in the
--   line
theorem par_jump_f463e6f6b5b3 : JumpDefect [(0, 0), (6, 10), (13, 18), (20, 20), (22, 25)]
    [(0, 0, 6), (5, 10, 13), (11, 18, 20), (12, 20, 22)] := jumpDefect _ _ (by decide +kernel)
-- accord/communaute-germanophone-service-public-wallonie/2019/2019206045#art:83: not an item number, number in the
--   line
theorem par_jump_c11ac59bb357 : JumpDefect [(0, 0), (6, 12), (16, 21), (23, 23), (25, 28), (31, 33)]
    [(0, 0, 6), (7, 12, 16), (13, 21, 23), (14, 23, 25), (18, 28, 31)] := jumpDefect _ _ (by decide +kernel)
-- accord/prevoyance-sociale/1988/1988022215#pre: number in the line (+ 6 more, also read wrongly)
theorem par_jump_e111e03417b5 : JumpDefect [(1, 3), (6, 6)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- accord/prevoyance-sociale/1988/1988121450#pre: number in the line (+ 10 more, also read wrongly)
theorem par_jump_3f4eafdcc92c : JumpDefect [(1, 3), (5, 6)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- accord/prevoyance-sociale/1995/1995121153#text: items between
theorem par_jump_cbd578eb87ee : JumpDefect [(2, 2), (8, 8)]
    [(0, 2, 8)] := jumpDefect _ _ (by decide +kernel)
-- accord/securite-sociale/2014/2014022593#text: number in the line
theorem par_jump_511a61903f40 : JumpDefect [(5, 5), (7, 7)]
    [(0, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- arrete/affaires-economiques-finances/1981/1981001578#art:4n: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_5cd6718361c8 : JumpDefect [(1, 7), (9, 9)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- arrete/affaires-economiques/1991/1991011037#art:1: number in the line
theorem par_jump_b58cf87314ed : JumpDefect [(1, 1), (6, 7), (9, 9)]
    [(0, 1, 6), (2, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- arrete/affaires-economiques/1995/1995011225#text: number in the line (+ 1 more, also read wrongly)
theorem par_jump_57b7bee899bb : JumpDefect [(2, 6), (8, 8)]
    [(4, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/1989/1989029601#art:7: number in the line
theorem par_jump_29f9ef3a4abc : JumpDefect [(1, 10), (12, 51)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/1990/1991035103#art:5: number in the line
theorem par_jump_b2e547155435 : JumpDefect [(1, 38), (40, 71)]
    [(37, 38, 40)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/1993/1994035058#art:7: number in the line
theorem par_jump_9f6ba67c284b : JumpDefect [(1, 5), (7, 19)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/1995/1995035883#art:1~2: number in the line (+ 1 more, also read wrongly)
theorem par_jump_24befd2b2fe8 : JumpDefect [(1, 31), (33, 39)]
    [(30, 31, 33)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/1995/1995035883#art:4~2: number in the line
theorem par_jump_94cfc8af3408 : JumpDefect [(1, 4), (34, 34)]
    [(3, 4, 34)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/1998/1998036130#art:2: number in the line
theorem par_jump_e522cc358a10 : JumpDefect [(1, 1), (3, 8)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2000/2000036061#art:3: outer and inner list
theorem par_jump_2fc6aad74d64 : JumpDefect [(1, 6), (35, 37)]
    [(5, 6, 35)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2000/2000036061#art:3: another series
theorem par_jump_5cc7a6ec10e2 : JumpDefect [(1, 7), (33, 36)]
    [(6, 7, 33)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2002/2002035911#art:4: number in the line
theorem par_jump_fa83cd897f6b : JumpDefect [(1, 22), (24, 56)]
    [(21, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2005/2005035520#art:35: number in the line
theorem par_jump_b920a923ffd8 : JumpDefect [(2, 3), (7, 8)]
    [(1, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2005/2005036450#art:3: number in the line (+ 1 more, also read wrongly)
theorem par_jump_ddc7ce1b8441 : JumpDefect [(1, 37), (39, 39), (41, 41)]
    [(36, 37, 39), (37, 39, 41)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2006/2006035448#art:3: outer and inner list, number in the line, not an item number
theorem par_jump_b036ef86cb30 : JumpDefect [(1, 2), (40, 48), (50, 164), (166, 192)]
    [(1, 2, 40), (10, 48, 50), (125, 164, 166)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2006/2006035554#art:2: number in the line
theorem par_jump_bdf254a08970 : JumpDefect [(1, 17), (19, 31)]
    [(16, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2008/2009035060#art:3.0~2: number in the line (+ 6 more, also read wrongly)
theorem par_jump_7b294471e553 : JumpDefect [(1, 3), (5, 8)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2010/2010035003#art:2: number in the line
theorem par_jump_3a88d48ec7e5 : JumpDefect [(1, 4), (7, 10)]
    [(3, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2011/2011035090#art:18: outer and inner list
theorem par_jump_ecd9ad1d5997 : JumpDefect [(1, 4), (11, 11)]
    [(3, 4, 11)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2012/2012035864#pre: number in the line
theorem par_jump_7c819b16b9e2 : JumpDefect [(1, 3), (5, 9)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2012/2013035244#pre: number in the line
theorem par_jump_ed22dbdfd76e : JumpDefect [(1, 4), (6, 16)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2014/2014035934#art:3.6.7.1.4: number in the line
theorem par_jump_395c9d61b6e2 : JumpDefect [(2, 4), (6, 7)]
    [(2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2014/2014036419#pre: number in the line
theorem par_jump_2efd6d04409f : JumpDefect [(1, 3), (6, 6), (8, 37)]
    [(2, 3, 6), (3, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2014/2015035045#pre: number in the line
theorem par_jump_3c69ac5baf6e : JumpDefect [(1, 2), (4, 29), (32, 37)]
    [(1, 2, 4), (27, 29, 32)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2015/2015036320#pre: number in the line (+ 10 more, also read wrongly)
theorem par_jump_6bd0f9f35db4 : JumpDefect [(1, 2), (4, 7)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2015/2016035143#pre: new heading
theorem par_jump_d57b902d1a3b : JumpDefect [(1, 3), (413, 413)]
    [(2, 3, 413)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2015/2016035143#pre: number in the line
theorem par_jump_367058941e38 : JumpDefect [(1, 3), (5, 10), (12, 151)]
    [(2, 3, 5), (8, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2016/2016035729#pre: number in the line
theorem par_jump_c7186a92b118 : JumpDefect [(1, 1), (3, 17)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2016/2016036115#pre: number in the line
theorem par_jump_814af4ec2f8d : JumpDefect [(1, 2), (4, 18), (20, 40)]
    [(1, 2, 4), (16, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2017010859#pre: number in the line
theorem par_jump_f9964721e493 : JumpDefect [(1, 2), (4, 17)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2017011245#pre: number in the line
theorem par_jump_af36abd47e3e : JumpDefect [(1, 1), (3, 4), (8, 13)]
    [(0, 1, 3), (2, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2017011982#pre: number in the line (+ 1 more, also read wrongly)
theorem par_jump_002b8cb4749d : JumpDefect [(1, 2), (4, 8)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2017014210#pre: number in the line (+ 1 more, also read wrongly)
theorem par_jump_789887807885 : JumpDefect [(1, 2), (4, 16)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2017030262#pre: number in the line
theorem par_jump_6f5dcdc0f479 : JumpDefect [(1, 1), (3, 3), (5, 16)]
    [(0, 1, 3), (1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2017/2018010015#pre: number in the line
theorem par_jump_350cf64ec5ee : JumpDefect [(1, 1), (4, 29)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2018/2018012072#pre: number in the line
theorem par_jump_389a20cfada6 : JumpDefect [(1, 1), (4, 5), (8, 8), (11, 18)]
    [(0, 1, 4), (2, 5, 8), (3, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2018/2018014570#pre: number in the line
theorem par_jump_7a8cc5adfa74 : JumpDefect [(1, 3), (5, 8), (10, 12), (14, 15), (18, 21)]
    [(2, 3, 5), (6, 8, 10), (9, 12, 14), (11, 15, 18)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2018/2018030812#pre: number in the line
theorem par_jump_9a704b978a68 : JumpDefect [(1, 1), (4, 5), (7, 7), (13, 21)]
    [(0, 1, 4), (2, 5, 7), (3, 7, 13)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2018/2018040069#pre: number in the line
theorem par_jump_061aba38e597 : JumpDefect [(1, 2), (4, 11)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2020/2020015522#pre: number in the line
theorem par_jump_ffc786ab4614 : JumpDefect [(1, 2), (4, 18)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2021/2021032332#pre: number in the line
theorem par_jump_4f2a278e2af8 : JumpDefect [(1, 2), (4, 12), (14, 16)]
    [(1, 2, 4), (10, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2021/2021040213#pre: number in the line (+ 3 more, also read wrongly)
theorem par_jump_87ad84d9754e : JumpDefect [(1, 1), (3, 3), (5, 5), (7, 8)]
    [(0, 1, 3), (1, 3, 5), (2, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2021/2021042266#pre: number in the line
theorem par_jump_5aa4610719c4 : JumpDefect [(1, 2), (5, 5), (7, 9)]
    [(1, 2, 5), (2, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2021/2022030244#art:9: outer and inner list
theorem par_jump_2db5b2422aed : JumpDefect [(1, 5), (7, 9)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2022/2022033489#pre: number in the line
theorem par_jump_928cf45f51e6 : JumpDefect [(1, 3), (5, 5), (7, 7), (9, 14)]
    [(2, 3, 5), (3, 5, 7), (4, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2023/2023041234#pre: number in the line (+ 4 more, also read wrongly)
theorem par_jump_210e1239fb8c : JumpDefect [(1, 1), (3, 7)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2023/2023042945#pre: number in the line
theorem par_jump_294ff2ac8a65 : JumpDefect [(1, 21), (23, 23)]
    [(20, 21, 23)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2023/2023043121#pre: number in the line (+ 1 more, also read wrongly)
theorem par_jump_2c5bc48f7cb6 : JumpDefect [(1, 1), (4, 8)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2023/2023044423#art:15: number in the line
theorem par_jump_ff89e26c5445 : JumpDefect [(1, 2), (4, 4), (6, 6), (8, 11)]
    [(1, 2, 4), (2, 4, 6), (3, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2023/2023048106#art:2: number in the line
theorem par_jump_126f39d63876 : JumpDefect [(1, 9), (13, 13), (16, 68)]
    [(8, 9, 13), (9, 13, 16)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2023/2023048106#art:2: number in the line
theorem par_jump_20e3e5ace26e : JumpDefect [(1, 25), (27, 30)]
    [(24, 25, 27)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2023/2023048719#art:55: number in the line
theorem par_jump_36163ef30ce5 : JumpDefect [(1, 8), (11, 11)]
    [(7, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2023/2023048719#art:55: number in the line
theorem par_jump_776451171108 : JumpDefect [(1, 1), (3, 7), (9, 10)]
    [(0, 1, 3), (5, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2023/2024002639#pre: number in the line
theorem par_jump_512212a59689 : JumpDefect [(1, 2), (4, 5), (7, 41)]
    [(1, 2, 4), (3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2024/2024006510#art:18: number in the line
theorem par_jump_ab0136b09fff : JumpDefect [(1, 3), (6, 8)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2024/2024008551#pre: outer and inner list
theorem par_jump_9f222c9ad31a : JumpDefect [(1, 4), (10, 23)]
    [(3, 4, 10)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2024/2024008551#pre: number in the line
theorem par_jump_13b03729a4f8 : JumpDefect [(1, 15), (19, 21), (25, 25), (27, 30)]
    [(14, 15, 19), (17, 21, 25), (18, 25, 27)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2024/2024009175#pre: number in the line
theorem par_jump_08dddf1ab041 : JumpDefect [(1, 2), (6, 10), (12, 12), (16, 16), (19, 21)]
    [(1, 2, 6), (6, 10, 12), (7, 12, 16), (8, 16, 19)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2024/2024009909#pre: number in the line
theorem par_jump_40a4144d4d9c : JumpDefect [(1, 3), (5, 20)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2024/2024011752#pre: number in the line
theorem par_jump_74abe5ca9d8e : JumpDefect [(1, 11), (13, 17), (19, 20)]
    [(10, 11, 13), (15, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2025/2025003602#art:19: number in the line
theorem par_jump_96d6210faec8 : JumpDefect [(1, 4), (6, 7), (9, 11), (13, 14)]
    [(3, 4, 6), (5, 7, 9), (8, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2025/2025005704#pre: number in the line
theorem par_jump_a2e6ef09331e : JumpDefect [(1, 2), (5, 6), (8, 14)]
    [(1, 2, 5), (3, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2025/2025007241#art:2: number in the line
theorem par_jump_861f568844bf : JumpDefect [(1, 1), (3, 170)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2025/2025009313#art:2: number in the line
theorem par_jump_5437df01e92a : JumpDefect [(1, 3), (5, 15)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2026/2026001335#pre: number in the line
theorem par_jump_2672dcafb023 : JumpDefect [(1, 1), (5, 6)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2026/2026006300#art:2: outer and inner list (+ 2 more, also read wrongly)
theorem par_jump_28f72ea92531 : JumpDefect [(1, 2), (6, 6)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2026/2026008277#pre: number in the line (+ 1 more, also read wrongly)
theorem par_jump_923caac27476 : JumpDefect [(1, 1), (4, 6)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
-- arrete/brussels-capital/2015/2015031853#art:33: number in the line
theorem par_jump_3dd480c77400 : JumpDefect [(1, 1), (3, 3), (5, 5), (7, 7), (9, 9), (11, 11)]
    [(0, 1, 3), (1, 3, 5), (2, 5, 7), (3, 7, 9), (4, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- arrete/brussels-capital/2015/2015031853#art:56: number in the line (+ 2 more, also read wrongly)
theorem par_jump_fa7d4348fcf9 : JumpDefect [(1, 1), (3, 3), (5, 5)]
    [(0, 1, 3), (1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- arrete/brussels-capital/2018/2018014829#art:2: number in the line
theorem par_jump_2a868c17ccca : JumpDefect [(3, 3), (5, 5), (7, 7), (9, 10), (12, 12)]
    [(0, 3, 5), (1, 5, 7), (2, 7, 9), (4, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- arrete/brussels-capital/2026/2026007698#art:2: number in the line (+ 1 more, also read wrongly)
theorem par_jump_f636c599a572 : JumpDefect [(2, 2), (4, 6)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- arrete/classes-moyennes-agriculture/1995/1995016201#art:10: number in the line
theorem par_jump_78d1a160a36e : JumpDefect [(1, 1), (3, 12)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- arrete/classes-moyennes-agriculture/1996/1996016184#art:3: number in the line
theorem par_jump_eda1f64990bd : JumpDefect [(2, 5), (7, 8)]
    [(3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- arrete/cocom/1994/1994031428#art:2: number in the line (+ 1 more, also read wrongly)
theorem par_jump_782a0ebfba28 : JumpDefect [(1, 8), (10, 10)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- arrete/cocom/1995/1995931599#art:1: number in the line
theorem par_jump_83f7321cf3b7 : JumpDefect [(1, 12), (14, 16)]
    [(11, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- arrete/communaute-flamande/1996/1996035888#art:3: outer and inner list (+ 2 more, also read wrongly)
theorem par_jump_1b80917f5314 : JumpDefect [(1, 2), (7, 7)]
    [(1, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- arrete/communaute-flamande/1996/1996035888#art:3: outer and inner list
theorem par_jump_157bd5fe476c : JumpDefect [(1, 3), (8, 10)]
    [(2, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- arrete/communications/1981/1982000138#art:69: number in the line (+ 6 more, also read wrongly)
theorem par_jump_fa87ec31fee9 : JumpDefect [(1, 4), (6, 6)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- arrete/communications/1995/1995014049#art:2: number in the line
theorem par_jump_851ae2c117cb : JumpDefect [(2, 2), (4, 8)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- arrete/economie-pme-classes-moyennes-energie-affaires-e/2013/2013011102#art:3: number in the line
theorem par_jump_6d660a19bc19 : JumpDefect [(1, 1), (3, 4), (10, 10), (14, 14), (16, 16)]
    [(0, 1, 3), (2, 4, 10), (3, 10, 14), (4, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- arrete/economie-pme-classes-moyennes-energie/2014/2014011329#pre: number in the line (+ 3 more, also read wrongly)
theorem par_jump_3d4b27c8e887 : JumpDefect [(1, 1), (3, 3), (5, 5), (7, 7)]
    [(0, 1, 3), (1, 3, 5), (2, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- arrete/emploi-travail-affaires-economiques/1991/1991011450#text: number in the line (+ 2 more, also read wrongly)
theorem par_jump_a77496c2249d : JumpDefect [(1, 4), (6, 8)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- arrete/emploi-travail-concertation-sociale/2019/2019013509#art:3: number in the line
theorem par_jump_20ec8257aac5 : JumpDefect [(1, 1), (5, 9)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
-- arrete/emploi-travail-concertation-sociale/2026/2026003713#art:6: number in the line (+ 1 more, also read wrongly)
theorem par_jump_2e8a9e1d59e4 : JumpDefect [(1, 4), (7, 7)]
    [(3, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- arrete/emploi-travail/1993/1993082750#art:2: number in the line
theorem par_jump_23636f24d011 : JumpDefect [(1, 34), (36, 73)]
    [(33, 34, 36)] := jumpDefect _ _ (by decide +kernel)
-- arrete/finances/2025/2025006482#pre: number in the line
theorem par_jump_8a7dbc77c594 : JumpDefect [(1, 33), (35, 36)]
    [(32, 33, 35)] := jumpDefect _ _ (by decide +kernel)
-- arrete/finances/2026/2026003701#art:3: number in the line
theorem par_jump_724fe3824d66 : JumpDefect [(1, 72), (74, 122)]
    [(71, 72, 74)] := jumpDefect _ _ (by decide +kernel)
-- arrete/french-community/1992/1992029515#art:2: number in the line
theorem par_jump_c89b4800babe : JumpDefect [(2, 2), (4, 9)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- loi/interieur/2022/2024004483#art:16: outer and inner list
theorem par_jump_3a54476868b1 : JumpDefect [(1, 3), (10, 10)]
    [(2, 3, 10)] := jumpDefect _ _ (by decide +kernel)
-- arrete/french-community/2013/2013029461#art:36: number in the line (+ 5 more, also read wrongly)
theorem par_jump_4af401e8200c : JumpDefect [(1, 11), (13, 13), (15, 15), (17, 17)]
    [(10, 11, 13), (11, 13, 15), (12, 15, 17)] := jumpDefect _ _ (by decide +kernel)
-- arrete/french-community/2020/2020043477#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_76c3bf6108ba : JumpDefect [(1, 12), (14, 15)]
    [(11, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- arrete/interieur-justice/2014/2014000124#art:21: number in the line
theorem par_jump_0de534326e41 : JumpDefect [(2, 2), (4, 6), (9, 9), (11, 11), (13, 14)]
    [(0, 2, 4), (3, 6, 9), (4, 9, 11), (5, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- arrete/interieur/2010/2010000637#art:7: number in the line
theorem par_jump_bd59b0e96d85 : JumpDefect [(3, 3), (5, 6), (8, 8)]
    [(0, 3, 5), (2, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- arrete/justel/1947/1947031004#art:2: outer and inner list
theorem par_jump_81d5b445281b : JumpDefect [(1, 8), (12, 13)]
    [(7, 8, 12)] := jumpDefect _ _ (by decide +kernel)
-- arrete/justel/1967/1967111043#art:3: number in the line
theorem par_jump_8bdd304919b0 : JumpDefect [(1, 14), (16, 16)]
    [(13, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- arrete/justel/1967/1967122103#art:24bis: number in the line (+ 2 more, also read wrongly)
theorem par_jump_61f49b86fd71 : JumpDefect [(1, 3), (7, 9)]
    [(2, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- arrete/justel/1971/1971060802#art:2: number in the line (+ 1 more, also read wrongly)
theorem par_jump_1f8e41b351ee : JumpDefect [(1, 5), (8, 8)]
    [(4, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- arrete/justel/1971/1971060802#art:4: number in the line
theorem par_jump_9925b50c2140 : JumpDefect [(1, 11), (13, 13)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- arrete/justel/1972/1972031701#art:1: number in the line
theorem par_jump_be2136416b22 : JumpDefect [(1, 6), (12, 13)]
    [(5, 6, 12)] := jumpDefect _ _ (by decide +kernel)
-- arrete/justel/1973/1973042605#art:5: number in the line
theorem par_jump_cf8696747f70 : JumpDefect [(1, 7), (9, 10)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- arrete/justel/1974/1974101007#art:1: number in the line
theorem par_jump_8cb7cbab970a : JumpDefect [(1, 23), (25, 25)]
    [(22, 23, 25)] := jumpDefect _ _ (by decide +kernel)
-- arrete/justel/1975/1975062507#art:2: number in the line
theorem par_jump_b1d9c9d3c5e7 : JumpDefect [(1, 1), (3, 4), (6, 6), (8, 8), (12, 12), (14, 14)]
    [(0, 1, 3), (2, 4, 6), (3, 6, 8), (4, 8, 12), (5, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- arrete/justel/1976/1976111202#art:1: number in the line
theorem par_jump_0d2d42067d1f : JumpDefect [(2, 5), (7, 9)]
    [(3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- arrete/personnel-organisation/2009/2009002069#art:4: number in the line (+ 2 more, also read wrongly)
theorem par_jump_493ede03002c : JumpDefect [(3, 3), (5, 5)]
    [(0, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- arrete/premier-ministre-finances/1996/1996021160#art:1: number in the line
theorem par_jump_c60d4fdfeb33 : JumpDefect [(1, 2), (4, 23)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- arrete/premier-ministre/1990/1990021139#text: number in the line
theorem par_jump_2f1f2ee9cd48 : JumpDefect [(1, 1), (4, 7)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
-- arrete/premier-ministre/1990/1990021139#text: number in the line
theorem par_jump_07b01b4845ca : JumpDefect [(1, 1), (4, 4), (8, 18)]
    [(0, 1, 4), (1, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- arrete/premier-ministre/1990/1990021139#text: number in the line (+ 1 more, also read wrongly)
theorem par_jump_d885ef346a53 : JumpDefect [(1, 1), (4, 5), (7, 16)]
    [(0, 1, 4), (2, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- arrete/prevoyance-sociale-sante-publique-environnement/1996/1996022344#art:203: number in the line
theorem par_jump_a8e395e66686 : JumpDefect [(1, 2), (4, 5), (8, 8), (12, 12)]
    [(1, 2, 4), (3, 5, 8), (4, 8, 12)] := jumpDefect _ _ (by decide +kernel)
-- arrete/region-wallonne/1993/1994027595#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_0ccc73719f4c : JumpDefect [(1, 7), (9, 11)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- arrete/sante-publique-securite-chaine-alimentaire-envir/2013/2013024415#art:7: number in the line
theorem par_jump_681a0590ba24 : JumpDefect [(1, 1), (3, 3), (5, 5), (7, 7), (9, 9), (11, 11), (13, 13), (15, 15), (17, 17), (19, 19)]
    [(0, 1, 3), (1, 3, 5), (2, 5, 7), (3, 7, 9), (4, 9, 11), (5, 11, 13), (6, 13, 15), (7, 15, 17), (8, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- arrete/sante-publique-securite-chaine-alimentaire-envir/2019/2019013662#art:3: items between
theorem par_jump_d44c04553134 : JumpDefect [(453, 454), (651, 664)]
    [(1, 454, 651)] := jumpDefect _ _ (by decide +kernel)
-- arrete/securite-sociale/2019/2019015041#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_0f05f2bc3184 : JumpDefect [(1, 5), (10, 11)]
    [(4, 5, 10)] := jumpDefect _ _ (by decide +kernel)
-- arrete/securite-sociale/2019/2019042320#art:1: outer and inner list
theorem par_jump_a930b75d702b : JumpDefect [(1, 6), (10, 11)]
    [(5, 6, 10)] := jumpDefect _ _ (by decide +kernel)
-- arrete/securite-sociale/2026/2026000741#art:1: number in the line (+ 3 more, also read wrongly)
theorem par_jump_06479cd64d0b : JumpDefect [(1, 5), (7, 8)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- arrete/securite-sociale/2026/2026006057#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_4f31ad8161ae : JumpDefect [(1, 2), (5, 8)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- arrete/wallonia-service/2014/2014027122#art:6: number in the line (+ 3 more, also read wrongly)
theorem par_jump_4cc0632a44cb : JumpDefect [(2, 2), (4, 5)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- arrete/wallonia-service/2009/2009205360#art:48: number in the line
theorem par_jump_5b31d3b6bde4 : JumpDefect [(3, 4), (6, 6)]
    [(1, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- arrete/wallonia-service/2013/2013206686#art:4: number in the line
theorem par_jump_c39dcdf76c0e : JumpDefect [(1, 1), (3, 3), (5, 5), (7, 7), (9, 9), (11, 11), (13, 13), (16, 16), (18, 18)]
    [(0, 1, 3), (1, 3, 5), (2, 5, 7), (3, 7, 9), (4, 9, 11), (5, 11, 13), (6, 13, 16), (7, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- arrete/wallonia-service/2013/2014200110#art:2: number in the line
theorem par_jump_e7b5b7c77bfb : JumpDefect [(1, 1), (4, 4), (6, 6), (8, 8)]
    [(0, 1, 4), (1, 4, 6), (2, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- arrete/wallonia-service/2013/2014200110#art:4: number in the line (+ 1 more, also read wrongly)
theorem par_jump_0ffb20301766 : JumpDefect [(1, 1), (4, 4), (6, 6)]
    [(0, 1, 4), (1, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- arrete/wallonia-service/2014/2015027005#art:3: number in the line
theorem par_jump_88403a2948e7 : JumpDefect [(2, 3), (5, 7)]
    [(1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- arrete/wallonia-service/2016/2016027275#art:7: number in the line (+ 3 more, also read wrongly)
theorem par_jump_69a4a5b26e23 : JumpDefect [(1, 3), (5, 5), (7, 7)]
    [(2, 3, 5), (3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- arrete/wallonia-service/2016/2016205147#art:8: number in the line (+ 2 more, also read wrongly)
theorem par_jump_25854b1b3dad : JumpDefect [(1, 2), (4, 6), (8, 8), (10, 10), (12, 12), (14, 14), (16, 17), (19, 19), (21, 21)]
    [(1, 2, 4), (4, 6, 8), (5, 8, 10), (6, 10, 12), (7, 12, 14), (8, 14, 16), (10, 17, 19), (11, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- arrete/wallonia-service/2017/2017205458#art:2: number in the line
theorem par_jump_dda59170e1f9 : JumpDefect [(1, 3), (5, 6), (8, 8)]
    [(2, 3, 5), (4, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- arrete/wallonia-service/2017/2018200273#art:13: number in the line (+ 1 more, also read wrongly)
theorem par_jump_0eb45ed665af : JumpDefect [(2, 2), (5, 5)]
    [(0, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- arrete/wallonia-service/2021/2022030297#art:33: number in the line
theorem par_jump_f7cd8ae95507 : JumpDefect [(1, 4), (6, 8), (10, 10)]
    [(3, 4, 6), (6, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- arrete/wallonia-service/2024/2024008407#art:18: number in the line, items between
theorem par_jump_fa5eab088d70 : JumpDefect [(1, 1), (3, 3), (5, 5), (7, 7), (11, 12), (14, 14), (16, 16), (18, 18), (20, 20), (22, 22), (24, 24), (26, 28), (30, 30), (39, 39), (41, 41)]
    [(0, 1, 3), (1, 3, 5), (2, 5, 7), (3, 7, 11), (5, 12, 14), (6, 14, 16), (7, 16, 18), (8, 18, 20), (9, 20, 22), (10, 22, 24), (11, 24, 26), (14, 28, 30), (15, 30, 39), (16, 39, 41)] := jumpDefect _ _ (by decide +kernel)
-- arrete/wallonia-service/2024/2024011434#art:4: number in the line
theorem par_jump_cc1752014729 : JumpDefect [(3, 3), (7, 7)]
    [(0, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- autre/affaires-etrangeres-commerce-exterieur-cooperati/1992/1992032454#art:9b: outer and inner list (+ 2 more,
--   also read wrongly)
theorem par_jump_cc7f4616b9eb : JumpDefect [(1, 3), (7, 7)]
    [(2, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- autre/affaires-etrangeres-commerce-exterieur-cooperati/1992/1992032454#art:19: outer and inner list (+ 2 more,
--   also read wrongly)
theorem par_jump_bcc37ed2dfd8 : JumpDefect [(1, 3), (6, 10)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- autre/affaires-etrangeres-commerce-exterieur-cooperati/2011/2013B15090#art:121bis: outer and inner list
theorem par_jump_e4796608684b : JumpDefect [(1, 2), (9, 10)]
    [(1, 2, 9)] := jumpDefect _ _ (by decide +kernel)
-- autre/brussels-capital/2012/2012A31722#text: outer and inner list
theorem par_jump_2461f9c151ac : JumpDefect [(1, 6), (11, 25)]
    [(5, 6, 11)] := jumpDefect _ _ (by decide +kernel)
-- autre/chambres-federales/2015/2015018265#text: number in the line
theorem par_jump_260ce05524c6 : JumpDefect [(1, 1), (5, 8), (10, 11)]
    [(0, 1, 5), (4, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- autre/communications/1992/1992093050#art:80: number in the line
theorem par_jump_bc24ba6ee66e : JumpDefect [(1, 2), (8, 8)]
    [(1, 2, 8)] := jumpDefect _ _ (by decide +kernel)
-- autre/cour-constitutionnelle/2025/2025002691#text: number in the line, items between
theorem par_jump_0ca5a4453ad2 : JumpDefect [(8, 9), (11, 12), (33, 36)]
    [(1, 9, 11), (3, 12, 33)] := jumpDefect _ _ (by decide +kernel)
-- autre/finances/2013/2013A03416#sec:3~2: outer and inner list
theorem par_jump_1da29c67f0fe : JumpDefect [(1, 2), (10, 10)]
    [(1, 2, 10)] := jumpDefect _ _ (by decide +kernel)
-- autre/justel/1874/1874051350#art:2: number in the line
theorem par_jump_e2b0ddca351c : JumpDefect [(1, 17), (19, 37)]
    [(16, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- autre/justel/1901/1901102950#art:1: number in the line
theorem par_jump_b71762253981 : JumpDefect [(1, 4), (6, 29)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- autre/justel/1947/1947092750#art:270: outer and inner list, number in the line
theorem par_jump_a99a54fc5f13 : JumpDefect [(1, 2), (5, 21), (23, 26)]
    [(1, 2, 5), (18, 21, 23)] := jumpDefect _ _ (by decide +kernel)
-- autre/justel/1950/1950121605#art:17.1: number in the line
theorem par_jump_1e72c2752fd4 : JumpDefect [(2, 5), (7, 52)]
    [(3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- autre/justel/1950/1950121605#art:17.1: outer and inner list
theorem par_jump_f623fdae7195 : JumpDefect [(1, 2), (53, 82)]
    [(1, 2, 53)] := jumpDefect _ _ (by decide +kernel)
-- autre/justel/1957/1957032550#art:114: number in the line (+ 1 more, also read wrongly)
theorem par_jump_e8f7b796288c : JumpDefect [(2, 2), (4, 10)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- autre/justel/1957/1957032550#art:167: number in the line (+ 1 more, also read wrongly)
theorem par_jump_ef4fa7b9c972 : JumpDefect [(2, 3), (5, 5)]
    [(1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- autre/justel/1957/1957032550#art:294: number in the line
theorem par_jump_f0143785b1db : JumpDefect [(2, 7), (9, 15)]
    [(5, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- autre/justel/1965/1965033150#art:3: number in the line
theorem par_jump_c0df93688591 : JumpDefect [(2, 5), (7, 7)]
    [(3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- autre/justel/1968/1968031501#art:1: number in the line (+ 2 more, also read wrongly)
theorem par_jump_c148c3eaa465 : JumpDefect [(1, 58), (60, 75)]
    [(57, 58, 60)] := jumpDefect _ _ (by decide +kernel)
-- autre/justel/1968/1968031501#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_5d020e1c49b6 : JumpDefect [(1, 2), (76, 118)]
    [(1, 2, 76)] := jumpDefect _ _ (by decide +kernel)
-- autre/justel/1968/1968031501#art:1: outer and inner list, number in the line
theorem par_jump_33299d4d4674 : JumpDefect [(1, 2), (76, 118), (132, 132)]
    [(1, 2, 76), (44, 118, 132)] := jumpDefect _ _ (by decide +kernel)
-- autre/justel/1968/1968031501#art:1: outer and inner list, number in the line
theorem par_jump_15e9c3028c1b : JumpDefect [(1, 2), (76, 118), (131, 131)]
    [(1, 2, 76), (44, 118, 131)] := jumpDefect _ _ (by decide +kernel)
-- autre/justel/1968/1968031501#art:28: number in the line (+ 3 more, also read wrongly)
theorem par_jump_530237f5c564 : JumpDefect [(1, 4), (8, 9)]
    [(3, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- autre/justel/1968/1968031501#art:28: number in the line (+ 3 more, also read wrongly)
theorem par_jump_b0eb3539fc30 : JumpDefect [(1, 7), (9, 11), (13, 13)]
    [(6, 7, 9), (9, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- autre/justel/1985/1985020151#text: number in the line
theorem par_jump_fa0d6c335ff2 : JumpDefect [(2, 9), (11, 11)]
    [(7, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- autre/justel/1987/1987091650#art:2: number in the line
theorem par_jump_b6a096415b39 : JumpDefect [(1, 7), (10, 11)]
    [(6, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- autre/region-wallonne/1995/1995051850#text: outer and inner list
theorem par_jump_6f4f615b8abe : JumpDefect [(1, 3), (5, 10)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- circulaire/autorite-flamande/1996/1997801875#par:2: outer and inner list
theorem par_jump_ae09b5782222 : JumpDefect [(2, 2), (7, 7)]
    [(0, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- circulaire/autorite-flamande/1997/1997801887#text: outer and inner list
theorem par_jump_a614e768608d : JumpDefect [(1, 5), (9, 10)]
    [(4, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- circulaire/autorite-flamande/2002/2002035475#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_442a34734bc3 : JumpDefect [(1, 2), (5, 7)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- circulaire/autorite-flamande/2004/2004036296#pre: number in the line
theorem par_jump_4a0e300b5695 : JumpDefect [(1, 9), (11, 16)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- circulaire/autorite-flamande/2005/2005036026#text: number in the line
theorem par_jump_ead5122c09e6 : JumpDefect [(1, 5), (7, 12)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- circulaire/autorite-flamande/2006/2006035528#text: number in the line
theorem par_jump_6669d7a08767 : JumpDefect [(1, 1), (3, 11)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- circulaire/autorite-flamande/2006/2006036230#text: outer and inner list
theorem par_jump_9802f3f6b53e : JumpDefect [(1, 2), (7, 13)]
    [(1, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- circulaire/autorite-flamande/2006/2006036234#text: number in the line (+ 1 more, also read wrongly)
theorem par_jump_a0cf3a8f9d6a : JumpDefect [(1, 3), (5, 11)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- circulaire/autorite-flamande/2011/2011035621#par:3: number in the line
theorem par_jump_72f65ac0d884 : JumpDefect [(1, 78), (80, 98)]
    [(77, 78, 80)] := jumpDefect _ _ (by decide +kernel)
-- circulaire/autorite-flamande/2013/2013035301#text: outer and inner list
theorem par_jump_640d06cf99b3 : JumpDefect [(1, 8), (11, 13)]
    [(7, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- circulaire/autorite-flamande/2024/2024008022#art:92: outer and inner list
theorem par_jump_1a9045a214f7 : JumpDefect [(1, 5), (274, 276)]
    [(4, 5, 274)] := jumpDefect _ _ (by decide +kernel)
-- circulaire/defense-nationale/1990/1990800872#text: number in the line
theorem par_jump_ae45b3568992 : JumpDefect [(1, 2), (4, 4), (7, 7)]
    [(1, 2, 4), (2, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- circulaire/finances/2013/2013003357#text: number in the line
theorem par_jump_95219cd84268 : JumpDefect [(8, 8), (44, 44)]
    [(0, 8, 44)] := jumpDefect _ _ (by decide +kernel)
-- circulaire/interieur/1996/1996801811#text: outer and inner list
theorem par_jump_5ee6de4b8056 : JumpDefect [(1, 7), (29, 29)]
    [(6, 7, 29)] := jumpDefect _ _ (by decide +kernel)
-- circulaire/interieur/2018/2018014832#text: outer and inner list, number in the line
theorem par_jump_02840f61b8ad : JumpDefect [(3, 3), (13, 13), (16, 16)]
    [(0, 3, 13), (1, 13, 16)] := jumpDefect _ _ (by decide +kernel)
-- circulaire/wallonia-service/2011/2011027239#text: number in the line
theorem par_jump_31c597934868 : JumpDefect [(1, 1), (4, 4), (6, 6), (8, 8), (10, 10), (12, 12), (14, 14), (16, 16), (18, 19)]
    [(0, 1, 4), (1, 4, 6), (2, 6, 8), (3, 8, 10), (4, 10, 12), (5, 12, 14), (6, 14, 16), (7, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- circulaire/wallonia-service/2011/2011027239#text: number in the line
theorem par_jump_4390fc764e77 : JumpDefect [(1, 1), (3, 3), (5, 5), (7, 7), (9, 9), (11, 11), (13, 13), (15, 15), (17, 17), (19, 19), (21, 21), (23, 23)]
    [(0, 1, 3), (1, 3, 5), (2, 5, 7), (3, 7, 9), (4, 9, 11), (5, 11, 13), (6, 13, 15), (7, 15, 17), (8, 17, 19), (9, 19, 21), (10, 21, 23)] := jumpDefect _ _ (by decide +kernel)
-- convention/affaires-etrangeres-commerce-exterieur-cooperati/1971/1971121850#art:1: number in the line
theorem par_jump_9fcc26e2114d : JumpDefect [(3, 3), (6, 6), (8, 9)]
    [(0, 3, 6), (1, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- convention/affaires-etrangeres-commerce-exterieur-cooperati/1971/1971121850#art:4: number in the line
theorem par_jump_653c1059dd8d : JumpDefect [(1, 2), (7, 8)]
    [(1, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- convention/affaires-etrangeres-commerce-exterieur-cooperati/1971/1971121850#art:18: number in the line
theorem par_jump_8def79306e71 : JumpDefect [(1, 8), (10, 14)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- convention/affaires-etrangeres-commerce-exterieur-cooperati/2012/2017B11220#art:29: number in the line
theorem par_jump_42d33b89864e : JumpDefect [(1, 6), (8, 13)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- convention/affaires-etrangeres-commerce-exterieur-cooperati/2026/2023A43163#art:1: number in the line
theorem par_jump_1fce3080670c : JumpDefect [(1, 5), (8, 16)]
    [(4, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- convention/affaires-etrangeres/1973/1984A15135#art:20: number in the line
theorem par_jump_74bd40ff9a56 : JumpDefect [(1, 3), (6, 8), (10, 10), (12, 12)]
    [(2, 3, 6), (5, 8, 10), (6, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- convention/justel/1883/1883032050#art:13: number in the line (+ 1 more, also read wrongly)
theorem par_jump_fd0fbf686c8f : JumpDefect [(6, 6), (8, 8)]
    [(0, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- convention/justel/1883/1883032050#art:16: number in the line
theorem par_jump_1df5bbdd70b3 : JumpDefect [(2, 3), (5, 5), (8, 8)]
    [(1, 3, 5), (2, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- convention/justel/1969/1969112901#art:5: number in the line
theorem par_jump_79eb26e1c3c7 : JumpDefect [(2, 8), (10, 11)]
    [(6, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- convention/justel/1973/1973102502#art:77: outer and inner list
theorem par_jump_96ea0e1bdfcb : JumpDefect [(1, 4), (6, 10)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- convention/justel/1973/1973102502#art:77: outer and inner list
theorem par_jump_032411250725 : JumpDefect [(1, 6), (11, 11)]
    [(5, 6, 11)] := jumpDefect _ _ (by decide +kernel)
-- convention/justel/1973/1973102502#art:77: outer and inner list
theorem par_jump_05483f7562a8 : JumpDefect [(1, 2), (12, 14)]
    [(1, 2, 12)] := jumpDefect _ _ (by decide +kernel)
-- convention/justel/1973/1973102502#art:77: outer and inner list
theorem par_jump_9dbae959dea6 : JumpDefect [(1, 2), (15, 16)]
    [(1, 2, 15)] := jumpDefect _ _ (by decide +kernel)
-- convention/justel/1973/1973102502#art:77: outer and inner list
theorem par_jump_710e1c77342a : JumpDefect [(1, 3), (17, 17)]
    [(2, 3, 17)] := jumpDefect _ _ (by decide +kernel)
-- convention/justel/1973/1973102502#art:77: outer and inner list
theorem par_jump_b303d02a888f : JumpDefect [(1, 2), (18, 18)]
    [(1, 2, 18)] := jumpDefect _ _ (by decide +kernel)
-- convention/justel/1973/1973102502#art:77: outer and inner list
theorem par_jump_ed93efcb8f5a : JumpDefect [(1, 4), (19, 19)]
    [(3, 4, 19)] := jumpDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/1990/1990029924#art:4: not an item number
theorem par_jump_6aafd4ca7c77 : JumpDefect [(3, 7), (9, 22)]
    [(4, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2005/2006036189#art:9: number in the line
theorem par_jump_d84934819345 : JumpDefect [(1, 16), (18, 27)]
    [(15, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- decret/autorite-flamande/2010/2011035474#art:359: number in the line
theorem par_jump_7b1263753697 : JumpDefect [(1, 34), (53, 61)]
    [(33, 34, 53)] := jumpDefect _ _ (by decide +kernel)
-- decret/communaute-flamande/2006/2006036347#art:5: number in the line
theorem par_jump_3fc68423af40 : JumpDefect [(1, 2), (4, 12)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- loi/affaires-etrangeres-commerce-exterieur-cooperati/2019/2019030973#art:11.02: items between
theorem par_jump_2d7db508c2c4 : JumpDefect [(1, 7), (11, 11), (21, 23)]
    [(6, 7, 11), (7, 11, 21)] := jumpDefect _ _ (by decide +kernel)
-- loi/agence-federale-medicaments-produits-sante/2020/2021030071#art:3: number in the line
theorem par_jump_8f059d3e623d : JumpDefect [(1, 11), (13, 21)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- loi/agriculture-justice/1986/1986016195#art:3: number in the line (+ 1 more, also read wrongly)
theorem par_jump_c6c7ce82445d : JumpDefect [(1, 18), (20, 22)]
    [(17, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- loi/agriculture-justice/1986/1986016195#art:3: number in the line
theorem par_jump_acb761614325 : JumpDefect [(1, 18), (20, 22), (24, 25)]
    [(17, 18, 20), (20, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- loi/agriculture-justice/1986/1986016195#art:3: number in the line
theorem par_jump_0848f751b706 : JumpDefect [(1, 18), (20, 22), (24, 24), (26, 26)]
    [(17, 18, 20), (20, 22, 24), (21, 24, 26)] := jumpDefect _ _ (by decide +kernel)
-- loi/defense-nationale/2017/2017031283#art:11: number in the line
theorem par_jump_641505eb5c15 : JumpDefect [(3, 7), (11, 11)]
    [(4, 7, 11)] := jumpDefect _ _ (by decide +kernel)
-- loi/economie-pme-classes-moyennes-energie/2016/2016011178#art:45: number in the line
theorem par_jump_1e9ce53119ee : JumpDefect [(1, 5), (7, 15)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- loi/finances/1993/1994003019#art:4.01.2: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_bcdba1a14b78 : JumpDefect [(1, 6), (12, 12)]
    [(5, 6, 12)] := jumpDefect _ _ (by decide +kernel)
-- loi/interieur/2021/2024009871#art:2: items between
theorem par_jump_0bf8498105b9 : JumpDefect [(1, 5), (89, 92)]
    [(4, 5, 89)] := jumpDefect _ _ (by decide +kernel)
-- loi/interieur/2022/2024004483#art:11: outer and inner list
theorem par_jump_82b5dc25f31b : JumpDefect [(1, 3), (13, 13)]
    [(2, 3, 13)] := jumpDefect _ _ (by decide +kernel)
-- loi/interieur/2022/2024004483#art:11: outer and inner list
theorem par_jump_0edfada3c9d9 : JumpDefect [(1, 3), (14, 21)]
    [(2, 3, 14)] := jumpDefect _ _ (by decide +kernel)
-- loi/interieur/2022/2024004483#art:16: outer and inner list
theorem par_jump_34946337c97f : JumpDefect [(1, 3), (11, 17)]
    [(2, 3, 11)] := jumpDefect _ _ (by decide +kernel)
-- loi/interieur/2022/2024006751#art:44: items between
theorem par_jump_6c6e45e6b04e : JumpDefect [(1, 4), (14, 14)]
    [(3, 4, 14)] := jumpDefect _ _ (by decide +kernel)
-- loi/interieur/2022/2024009522#art:4: items between
theorem par_jump_48ca951877e4 : JumpDefect [(1, 3), (41, 47)]
    [(2, 3, 41)] := jumpDefect _ _ (by decide +kernel)
-- loi/interieur/2022/2025000580#art:5: outer and inner list
theorem par_jump_a3eedc7c4e7d : JumpDefect [(1, 2), (7, 10)]
    [(1, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- loi/interieur/2022/2025000580#art:25: outer and inner list (+ 2 more, also read wrongly)
theorem par_jump_fc5dad7b173a : JumpDefect [(1, 2), (6, 9)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- loi/interieur/2022/2025000580#art:39: outer and inner list
theorem par_jump_15ae2a157b2d : JumpDefect [(1, 2), (6, 8)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- loi/justel/1964/1964032508#art:1: number in the line
theorem par_jump_55966e69ea68 : JumpDefect [(1, 41), (43, 52)]
    [(40, 41, 43)] := jumpDefect _ _ (by decide +kernel)
-- loi/justel/1967/1967122850#art:1: number in the line
theorem par_jump_447983889946 : JumpDefect [(1, 2), (5, 13)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- loi/premier-ministre/1987/1987021017#art:1: number in the line
theorem par_jump_e889cfdea25b : JumpDefect [(1, 3), (6, 13)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- loi/premier-ministre/1995/1995021222#art:1: number in the line
theorem par_jump_449b377ca4d4 : JumpDefect [(2, 4), (6, 13)]
    [(2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- loi/sante-publique-securite-chaine-alimentaire-envir/2012/2012022492#art:3: number in the line
theorem par_jump_23327c7ace19 : JumpDefect [(16, 18), (20, 22)]
    [(2, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- reglement/economie-pme-classes-moyennes-energie/2000/2013A11513#art:42: number in the line
theorem par_jump_d6dac9304726 : JumpDefect [(1, 4), (9, 18)]
    [(3, 4, 9)] := jumpDefect _ _ (by decide +kernel)
-- reglement/french-community/2017/2017A10830#art:14: number in the line
theorem par_jump_f99807a71075 : JumpDefect [(1, 14), (16, 31), (34, 34)]
    [(13, 14, 16), (29, 31, 34)] := jumpDefect _ _ (by decide +kernel)
-- reglement/justel/1985/1985122051#art:4: number in the line
theorem par_jump_d8908b39938b : JumpDefect [(1, 10), (12, 13)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- accord/affaires-etrangeres-commerce-exterieur-cooperati/1991/1991020650#art:3~2: not an item number, two lists
theorem art_repeat_50ade7c1d8c0 : RepeatDefect [(1, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 5), (5, 5), (5, 5), (5, 6), (6, 6), (6, 7), (7, 7), (7, 14), (14, 14), (14, 15), (15, 15), (15, 17), (17, 17), (17, 17)]
    [(2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (9, 5), (10, 5), (11, 5), (13, 6), (14, 6), (16, 7), (17, 7), (25, 14), (26, 14), (28, 15), (29, 15), (32, 17), (33, 17)] := repeatDefect _ _ (by decide +kernel)
-- accord/interieur/2024/2024002652#par:2~2: two lists (+ 3 more, also read wrongly)
theorem art_repeat_c8cb5898fd7c : RepeatDefect [(2, 2), (2, 2), (2, 4)]
    [(0, 2), (1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/affaires-etrangeres-commerce-exterieur-cooperati/2024/2024004247#art:210~2: not an item number
theorem art_repeat_55e5ec2aee48 : RepeatDefect [(10, 10), (12, 13), (20, 20), (36, 36), (60, 63), (67, 67), (80, 80), (82, 82), (94, 94), (124, 124), (127, 127), (150, 150), (153, 154), (194, 194), (197, 198), (210, 210), (210, 210), (210, 210), (210, 211), (228, 228), (269, 269), (329, 329), (329, 329), (329, 329), (329, 329), (329, 329), (329, 329), (344, 344)]
    [(21, 210), (22, 210), (23, 210), (28, 329), (29, 329), (30, 329), (31, 329), (32, 329)] := repeatDefect _ _ (by decide +kernel)
-- arrete/autorite-flamande/2011/2011035823#par:3~2: not an item number
theorem art_repeat_e52b783479c2 : RepeatDefect [(3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3)]
    [(0, 3), (1, 3), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (7, 3), (8, 3), (9, 3), (10, 3), (11, 3), (12, 3), (13, 3), (14, 3), (15, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/brussels-capital/2016/2016031801#art:1~2: not an item number
theorem art_repeat_f80fa0ca485f : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 4), (4, 5), (5, 5), (5, 5)]
    [(0, 1), (1, 1), (2, 1), (3, 1), (5, 2), (6, 2), (7, 2), (8, 2), (9, 2), (10, 2), (11, 2), (12, 2), (13, 2), (14, 2), (15, 2), (16, 2), (17, 2), (18, 2), (19, 2), (20, 2), (21, 2), (22, 2), (23, 2), (24, 2), (25, 2), (26, 2), (27, 2), (29, 3), (30, 3), (31, 3), (32, 3), (33, 3), (34, 3), (35, 3), (36, 3), (37, 3), (38, 3), (39, 3), (40, 3), (41, 3), (42, 3), (43, 3), (44, 3), (45, 3), (46, 3), (47, 3), (48, 3), (49, 3), (50, 3), (51, 3), (52, 3), (53, 3), (54, 3), (55, 3), (56, 3), (57, 3), (58, 3), (59, 3), (60, 3), (61, 3), (62, 3), (63, 3), (64, 3), (65, 3), (66, 3), (67, 3), (68, 3), (69, 3), (71, 4), (73, 5), (74, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/brussels-capital/2018/2018011657#art:2~2: not an item number
theorem art_repeat_d3febdc3d634 : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 4), (4, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 9), (9, 9)]
    [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2), (8, 2), (10, 3), (11, 3), (12, 3), (13, 3), (14, 3), (15, 3), (16, 3), (17, 3), (18, 3), (19, 3), (20, 3), (21, 3), (22, 3), (23, 3), (25, 4), (26, 4), (27, 4), (32, 8), (33, 8), (34, 8), (35, 8), (36, 8), (37, 8), (38, 8), (39, 8), (40, 8), (41, 8), (43, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/brussels-capital/2018/2018012980#art:1~2: not an item number
theorem art_repeat_e65436bbc449 : RepeatDefect [(1, 1), (1, 2), (2, 2), (2, 2), (2, 2), (2, 3), (3, 3), (5, 5), (5, 5), (5, 5), (5, 6), (6, 7), (7, 7), (7, 7), (7, 7), (7, 7)]
    [(0, 1), (2, 2), (3, 2), (4, 2), (5, 2), (7, 3), (9, 5), (10, 5), (11, 5), (13, 6), (15, 7), (16, 7), (17, 7), (18, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/brussels-capital/2018/2018012981#art:1~2: not an item number
theorem art_repeat_041f02deb01a : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 1), (1, 2), (2, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 6), (6, 6)]
    [(0, 1), (1, 1), (2, 1), (3, 1), (5, 2), (7, 3), (8, 3), (9, 3), (10, 3), (11, 3), (12, 3), (13, 3), (14, 3), (15, 3), (16, 3), (17, 3), (18, 3), (20, 4), (21, 4), (22, 4), (23, 4), (24, 4), (25, 4), (26, 4), (27, 4), (28, 4), (29, 4), (31, 5), (32, 5), (34, 6), (35, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/chancellerie-premier-ministre/2021/2021204812#par:2~2: two lists (+ 5 more, also read wrongly)
theorem art_repeat_63481abfa461 : RepeatDefect [(2, 2), (2, 2), (2, 3)]
    [(0, 2), (1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/chancellerie-premier-ministre/2025/2025203415#par:2~2: two lists (+ 21 more, also read wrongly)
theorem art_repeat_8b101547d1eb : RepeatDefect [(2, 2), (2, 4)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/communaute-flamande/1997/1998035290#art:3~2: not an item number
theorem art_repeat_fdcb73dbe3cb : RepeatDefect [(3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 6), (6, 6), (6, 6), (6, 6), (6, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 9), (9, 9)]
    [(0, 3), (1, 3), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (7, 3), (8, 3), (9, 3), (10, 3), (11, 3), (12, 3), (13, 3), (14, 3), (15, 3), (16, 3), (17, 3), (19, 4), (20, 4), (21, 4), (22, 4), (23, 4), (24, 4), (25, 4), (26, 4), (27, 4), (28, 4), (29, 4), (30, 4), (32, 5), (33, 5), (34, 5), (35, 5), (36, 5), (37, 5), (38, 5), (39, 5), (40, 5), (41, 5), (42, 5), (43, 5), (44, 5), (45, 5), (46, 5), (47, 5), (48, 5), (49, 5), (50, 5), (51, 5), (52, 5), (53, 5), (54, 5), (55, 5), (56, 5), (57, 5), (58, 5), (59, 5), (60, 5), (62, 6), (63, 6), (64, 6), (65, 6), (67, 7), (68, 7), (69, 7), (70, 7), (71, 7), (72, 7), (73, 7), (76, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/communaute-flamande/2002/2002035758#art:5~2: not an item number
theorem art_repeat_ce8ea0f28892 : RepeatDefect [(1, 5), (5, 5), (5, 5)]
    [(4, 5), (5, 5)] := repeatDefect _ _ (by decide +kernel)
-- arrete/communaute-flamande/2002/2002035850#art:28~2: two lists
theorem art_repeat_366d68cf3988 : RepeatDefect [(1, 28), (28, 83)]
    [(27, 28)] := repeatDefect _ _ (by decide +kernel)
-- arrete/communaute-flamande/2003/2003035334#art:6~2: not an item number
theorem art_repeat_86f25ff59c4f : RepeatDefect [(1, 6), (6, 6), (6, 6), (6, 9)]
    [(5, 6), (6, 6), (7, 6)] := repeatDefect _ _ (by decide +kernel)
-- arrete/communaute-germanophone/2018/2018203266#art:18~2: not an item number
theorem art_repeat_eb43c14d22ed : RepeatDefect [(17, 18), (18, 18), (18, 18), (18, 18), (18, 18), (18, 18), (18, 18), (18, 18), (18, 18), (18, 18), (18, 18), (18, 18)]
    [(1, 18), (2, 18), (3, 18), (4, 18), (5, 18), (6, 18), (7, 18), (8, 18), (9, 18), (10, 18), (11, 18)] := repeatDefect _ _ (by decide +kernel)
-- arrete/communaute-germanophone/2021/2021201967#art:3~2: not an item number
theorem art_repeat_1e6e4f5be93f : RepeatDefect [(3, 3), (3, 3), (3, 3), (3, 3), (7, 8)]
    [(0, 3), (1, 3), (2, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/economie-pme-classes-moyennes-energie/2021/2021034461#par:2~2: two lists (+ 12 more, also read wrongly)
theorem art_repeat_172ce4ff0332 : RepeatDefect [(2, 2), (2, 2), (2, 2)]
    [(0, 2), (1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/economie-pme-classes-moyennes-energie/2022/2022032887#par:2~2: two lists
theorem art_repeat_3a023cca278e : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2)]
    [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/economie-pme-classes-moyennes-energie/2024/2024006342#par:3~2: two lists
theorem art_repeat_4f595ff496ea : RepeatDefect [(2, 3), (3, 3)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
-- arrete/finances/2023/2023042651#par:2~2: two lists (+ 2 more, also read wrongly)
theorem art_repeat_acdeb9b2254c : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2)]
    [(0, 2), (1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/french-community/2013/2013029486#art:65~2: not an item number
theorem art_repeat_bd2a91854785 : RepeatDefect [(1, 5), (65, 65), (65, 65)]
    [(5, 65)] := repeatDefect _ _ (by decide +kernel)
-- arrete/interieur/1998/1998000719#art:7~2: not an item number
theorem art_repeat_2e4dcf8a8025 : RepeatDefect [(1, 2), (7, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 7), (39, 39)]
    [(2, 7), (3, 7), (4, 7), (5, 7), (6, 7), (7, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/interieur/2005/2005000456#art:13~2: not an item number
theorem art_repeat_122a1b71867e : RepeatDefect [(1, 2), (13, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 13)]
    [(2, 13), (3, 13), (4, 13), (5, 13), (6, 13), (7, 13), (8, 13), (9, 13), (10, 13)] := repeatDefect _ _ (by decide +kernel)
-- arrete/interieur/2021/2021043100#par:2~2: two lists
theorem art_repeat_5083defe951b : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 3)]
    [(0, 2), (1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/interieur/2023/2023046032#par:2~2: two lists
theorem art_repeat_ebedd85fefcf : RepeatDefect [(2, 2), (2, 6)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justice-economie-pme-classes-moyennes-energie-fi/2019/2019011967#art:3~2: not an item number
theorem art_repeat_84aece9afc09 : RepeatDefect [(1, 1), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (5, 5), (5, 6), (6, 6), (6, 7), (7, 9), (9, 9), (9, 9)]
    [(1, 3), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (7, 3), (8, 3), (9, 3), (10, 3), (11, 3), (12, 3), (13, 3), (14, 3), (15, 3), (16, 3), (17, 3), (18, 3), (19, 3), (20, 3), (22, 5), (24, 6), (25, 6), (27, 7), (30, 9), (31, 9)] := repeatDefect _ _ (by decide +kernel)
-- arrete/justice/2005/2005009069#art:4~2: two lists
theorem art_repeat_089d3c3b8926 : RepeatDefect [(1, 1), (3, 4), (4, 10)]
    [(2, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/mobilite-transports/2020/2020042449#art:2~2: not an item number
theorem art_repeat_79827612b662 : RepeatDefect [(1, 2), (2, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 6), (6, 6), (6, 6), (6, 6), (6, 6), (6, 7), (7, 7), (7, 8)]
    [(1, 2), (2, 2), (3, 2), (4, 2), (6, 3), (7, 3), (8, 3), (9, 3), (10, 3), (11, 3), (13, 4), (14, 4), (15, 4), (16, 4), (17, 4), (18, 4), (19, 4), (20, 4), (21, 4), (22, 4), (23, 4), (24, 4), (25, 4), (26, 4), (27, 4), (28, 4), (29, 4), (30, 4), (33, 6), (34, 6), (35, 6), (36, 6), (37, 6), (39, 7), (40, 7)] := repeatDefect _ _ (by decide +kernel)
-- arrete/mobilite-transports/2021/2021033871#art:2~2: not an item number
theorem art_repeat_7c8d9eee4a80 : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4)]
    [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2), (6, 3), (7, 3), (8, 3), (9, 3), (10, 3), (12, 4), (13, 4), (14, 4), (15, 4), (16, 4), (17, 4)] := repeatDefect _ _ (by decide +kernel)
-- arrete/mobilite-transports/2021/2021043424#par:2~2: two lists
theorem art_repeat_966b25c7d6d4 : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2)]
    [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/mobilite-transports/2022/2022043145#par:2~2: two lists (+ 3 more, also read wrongly)
theorem art_repeat_6fd1f88b3a76 : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2)]
    [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2), (5, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/sante-publique-securite-chaine-alimentaire-envir/2021/2021043208#par:2~2: two lists
theorem art_repeat_6508d03d8aaf : RepeatDefect [(2, 2), (2, 2), (2, 5)]
    [(0, 2), (1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/sante-publique-securite-chaine-alimentaire-envir/2024/2024004527#par:2~2: two lists (+ 1 more, also read
--   wrongly)
theorem art_repeat_8e37701052f9 : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2), (2, 2)]
    [(0, 2), (1, 2), (2, 2), (3, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/sante-publique-securite-chaine-alimentaire-envir/2025/2026000764#par:2~2: two lists
theorem art_repeat_e4433f394649 : RepeatDefect [(2, 2), (2, 2), (2, 6)]
    [(0, 2), (1, 2)] := repeatDefect _ _ (by decide +kernel)
-- arrete/wallonia-service/2009/2009203018#art:3~2: not an item number
theorem art_repeat_19fe972e8bb3 : RepeatDefect [(1, 1), (3, 3), (3, 3), (3, 5), (60, 60)]
    [(1, 3), (2, 3)] := repeatDefect _ _ (by decide +kernel)
-- autre/cour-constitutionnelle/2017/2017205255#art:53~2: not an item number
theorem art_repeat_aeb977cbadeb : RepeatDefect [(53, 53), (53, 53)]
    [(0, 53)] := repeatDefect _ _ (by decide +kernel)
-- autre/justice/2009/2009009861#art:7~2: two lists (+ 9 more, also read wrongly)
theorem art_repeat_e107d2d36bf0 : RepeatDefect [(7, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 13), (15, 15), (15, 15), (17, 17), (17, 17)]
    [(0, 7), (2, 8), (4, 9), (6, 10), (8, 11), (10, 12), (12, 13), (14, 15), (16, 17)] := repeatDefect _ _ (by decide +kernel)
-- circulaire/region-wallonne/2005/2005202454#art:25: not an item number
theorem art_repeat_7126553ecd93 : RepeatDefect [(25, 25), (25, 25)]
    [(0, 25)] := repeatDefect _ _ (by decide +kernel)
-- decret/communaute-flamande/1995/1995035770#art:3~2: not an item number
theorem art_repeat_75f2de1db074 : RepeatDefect [(1, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3)]
    [(2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (7, 3), (8, 3), (9, 3), (10, 3), (11, 3), (12, 3), (13, 3), (14, 3), (15, 3), (16, 3), (17, 3), (18, 3), (19, 3), (20, 3), (21, 3), (22, 3)] := repeatDefect _ _ (by decide +kernel)
-- decret/french-community/2021/2021020568#art:1~2: not an item number
theorem art_repeat_b36b7c6f48dc : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 6), (6, 6), (6, 6), (6, 6), (6, 6), (6, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 10), (10, 10), (10, 10), (10, 10), (10, 10)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (5, 2), (6, 2), (8, 3), (9, 3), (10, 3), (11, 3), (12, 3), (13, 3), (14, 3), (15, 3), (16, 3), (17, 3), (18, 3), (19, 3), (20, 3), (21, 3), (22, 3), (23, 3), (24, 3), (26, 4), (27, 4), (29, 5), (30, 5), (31, 5), (32, 5), (33, 5), (34, 5), (35, 5), (36, 5), (37, 5), (38, 5), (39, 5), (40, 5), (42, 6), (43, 6), (44, 6), (45, 6), (46, 6), (48, 7), (49, 7), (50, 7), (51, 7), (52, 7), (54, 8), (55, 8), (56, 8), (57, 8), (58, 8), (59, 8), (60, 8), (61, 8), (62, 8), (63, 8), (64, 8), (65, 8), (66, 8), (67, 8), (68, 8), (69, 8), (70, 8), (71, 8), (72, 8), (73, 8), (74, 8), (75, 8), (76, 8), (77, 8), (78, 8), (79, 8), (80, 8), (81, 8), (82, 8), (83, 8), (84, 8), (86, 9), (87, 9), (88, 9), (89, 9), (90, 9), (91, 9), (92, 9), (93, 9), (94, 9), (95, 9), (96, 9), (97, 9), (98, 9), (99, 9), (100, 9), (101, 9), (102, 9), (103, 9), (105, 10), (106, 10), (107, 10), (108, 10)] := repeatDefect _ _ (by decide +kernel)
-- loi/budget-controle-gestion/2016/2016003483#art:2~2: not an item number
theorem art_repeat_4f228a9e7233 : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2)]
    [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2), (8, 2), (9, 2), (10, 2), (11, 2), (12, 2), (13, 2), (14, 2), (15, 2), (16, 2), (17, 2), (18, 2), (19, 2), (20, 2), (21, 2), (22, 2), (23, 2), (24, 2), (25, 2), (26, 2), (27, 2), (28, 2), (29, 2), (30, 2), (31, 2), (32, 2), (33, 2), (34, 2), (35, 2), (36, 2), (37, 2), (38, 2), (39, 2), (40, 2), (41, 2), (42, 2), (43, 2), (44, 2), (45, 2), (46, 2), (47, 2), (48, 2), (49, 2), (50, 2), (51, 2), (52, 2), (53, 2), (54, 2), (55, 2), (56, 2), (57, 2), (58, 2), (59, 2), (60, 2), (61, 2), (62, 2), (63, 2), (64, 2), (65, 2), (66, 2), (67, 2), (68, 2), (69, 2), (70, 2), (71, 2), (72, 2), (73, 2), (74, 2), (75, 2), (76, 2), (77, 2), (78, 2), (79, 2), (80, 2), (81, 2), (82, 2), (83, 2), (84, 2), (85, 2), (86, 2), (87, 2), (88, 2), (89, 2), (90, 2), (91, 2), (92, 2), (93, 2), (94, 2), (95, 2), (96, 2), (97, 2), (98, 2), (99, 2), (100, 2), (101, 2), (102, 2), (103, 2), (104, 2)] := repeatDefect _ _ (by decide +kernel)
-- loi/interieur/2000/2000001125#art:28~2: two lists
theorem art_repeat_ac30f68b5813 : RepeatDefect [(1, 28), (28, 29), (29, 31), (33, 56)]
    [(27, 28), (29, 29)] := repeatDefect _ _ (by decide +kernel)
-- loi/premier-ministre/1976/1976010507#art:31~2: two lists
theorem art_repeat_299915cf13e1 : RepeatDefect [(1, 31), (31, 106), (106, 128), (128, 128), (130, 164)]
    [(30, 31), (106, 106), (129, 128)] := repeatDefect _ _ (by decide +kernel)
-- loi/strategie-appui/2017/2017031994#art:2~2: not an item number
theorem art_repeat_f9a5857c2f3a : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2)]
    [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2), (8, 2), (9, 2), (10, 2), (11, 2), (12, 2), (13, 2), (14, 2), (15, 2), (16, 2), (17, 2), (18, 2), (19, 2), (20, 2), (21, 2), (22, 2), (23, 2), (24, 2), (25, 2), (26, 2), (27, 2), (28, 2), (29, 2), (30, 2), (31, 2), (32, 2), (33, 2), (34, 2), (35, 2), (36, 2), (37, 2), (38, 2), (39, 2), (40, 2), (41, 2), (42, 2), (43, 2), (44, 2), (45, 2), (46, 2), (47, 2), (48, 2), (49, 2), (50, 2), (51, 2), (52, 2), (53, 2), (54, 2), (55, 2), (56, 2), (57, 2), (58, 2), (59, 2), (60, 2), (61, 2), (62, 2), (63, 2), (64, 2), (65, 2), (66, 2), (67, 2), (68, 2), (69, 2), (70, 2), (71, 2), (72, 2), (73, 2), (74, 2), (75, 2), (76, 2), (77, 2), (78, 2), (79, 2), (80, 2), (81, 2), (82, 2), (83, 2), (84, 2), (85, 2), (86, 2), (87, 2), (88, 2), (89, 2), (90, 2), (91, 2), (92, 2), (93, 2), (94, 2), (95, 2), (96, 2), (97, 2), (98, 2), (99, 2), (100, 2), (101, 2), (102, 2), (103, 2), (104, 2), (105, 2), (106, 2), (107, 2), (108, 2), (109, 2), (110, 2), (111, 2), (112, 2), (113, 2), (114, 2), (115, 2), (116, 2), (117, 2), (118, 2), (119, 2), (120, 2), (121, 2), (122, 2), (123, 2), (124, 2), (125, 2), (126, 2), (127, 2), (128, 2), (129, 2), (130, 2), (131, 2), (132, 2)] := repeatDefect _ _ (by decide +kernel)
-- loi/strategie-appui/2021/2021034312#art:1~2: not an item number
theorem art_repeat_23efc5d9aad2 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (4, 6)]
    [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (6, 2), (7, 2), (8, 2), (9, 2), (10, 2), (11, 2), (12, 2), (13, 2), (14, 2), (15, 2), (16, 2), (17, 2), (18, 2), (19, 2), (20, 2), (21, 2), (22, 2), (23, 2), (24, 2), (25, 2), (26, 2), (27, 2), (28, 2), (29, 2), (30, 2), (31, 2), (32, 2), (33, 2), (34, 2), (35, 2), (36, 2), (37, 2), (38, 2), (39, 2), (40, 2), (41, 2), (42, 2), (43, 2), (44, 2), (45, 2), (46, 2), (47, 2), (48, 2), (49, 2), (50, 2), (51, 2), (52, 2), (53, 2), (54, 2), (55, 2), (56, 2), (57, 2), (58, 2), (59, 2), (60, 2), (61, 2), (62, 2), (63, 2), (64, 2), (65, 2), (66, 2), (67, 2), (68, 2), (69, 2), (70, 2), (71, 2), (72, 2), (73, 2), (74, 2), (75, 2), (76, 2), (77, 2), (78, 2), (79, 2), (80, 2), (81, 2), (82, 2), (83, 2), (84, 2), (85, 2), (86, 2), (87, 2), (88, 2), (89, 2), (90, 2), (91, 2), (92, 2), (93, 2), (94, 2), (95, 2), (96, 2), (97, 2), (98, 2), (99, 2), (100, 2), (101, 2)] := repeatDefect _ _ (by decide +kernel)
-- loi/strategie-appui/2022/2022043150#art:1~2: not an item number
theorem art_repeat_cc9a7a5a03b4 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (4, 6)]
    [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (6, 2), (7, 2), (8, 2), (9, 2), (10, 2), (11, 2), (12, 2), (13, 2), (14, 2), (15, 2), (16, 2), (17, 2), (18, 2), (19, 2), (20, 2), (21, 2), (22, 2), (23, 2), (24, 2), (25, 2), (26, 2), (27, 2), (28, 2), (29, 2), (30, 2), (31, 2), (32, 2), (33, 2), (34, 2), (35, 2), (36, 2), (37, 2), (38, 2), (39, 2), (40, 2), (41, 2), (42, 2), (43, 2), (44, 2), (45, 2), (46, 2), (47, 2), (48, 2), (49, 2), (50, 2), (51, 2), (52, 2), (53, 2), (54, 2), (55, 2), (56, 2), (57, 2), (58, 2), (59, 2), (60, 2), (61, 2), (62, 2), (63, 2), (64, 2), (65, 2), (66, 2), (67, 2), (68, 2), (69, 2), (70, 2), (71, 2), (72, 2), (73, 2), (74, 2), (75, 2), (76, 2), (77, 2), (78, 2), (79, 2), (80, 2), (81, 2), (82, 2), (83, 2), (84, 2), (85, 2), (86, 2), (87, 2), (88, 2), (89, 2), (90, 2), (91, 2), (92, 2), (93, 2), (94, 2), (95, 2), (96, 2), (97, 2), (98, 2), (99, 2), (100, 2), (101, 2), (102, 2), (103, 2), (104, 2), (105, 2), (106, 2), (107, 2), (108, 2), (109, 2), (110, 2)] := repeatDefect _ _ (by decide +kernel)
-- loi/strategie-appui/2023/2023048518#art:1~2: not an item number
theorem art_repeat_2f77f3343e3b : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (4, 6)]
    [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (7, 2), (8, 2), (9, 2), (10, 2), (11, 2), (12, 2), (13, 2), (14, 2), (15, 2), (16, 2), (17, 2), (18, 2), (19, 2), (20, 2), (21, 2), (22, 2), (23, 2), (24, 2), (25, 2), (26, 2), (27, 2), (28, 2), (29, 2), (30, 2), (31, 2), (32, 2), (33, 2), (34, 2), (35, 2), (36, 2), (37, 2), (38, 2), (39, 2), (40, 2), (41, 2), (42, 2), (43, 2), (44, 2), (45, 2), (46, 2), (47, 2), (48, 2), (49, 2), (50, 2), (51, 2), (52, 2), (53, 2), (54, 2), (55, 2), (56, 2), (57, 2), (58, 2), (59, 2), (60, 2), (61, 2), (62, 2), (63, 2), (64, 2), (65, 2), (66, 2), (67, 2), (68, 2), (69, 2), (70, 2), (71, 2), (72, 2), (73, 2), (74, 2), (75, 2), (76, 2), (77, 2), (78, 2), (79, 2), (80, 2), (81, 2), (82, 2), (83, 2), (84, 2), (85, 2), (86, 2), (87, 2), (88, 2), (89, 2), (90, 2), (91, 2), (92, 2), (93, 2), (94, 2), (95, 2), (96, 2), (97, 2), (98, 2), (99, 2), (100, 2), (101, 2), (102, 2), (103, 2), (104, 2), (105, 2), (106, 2), (107, 2), (108, 2), (109, 2), (110, 2), (111, 2), (112, 2), (113, 2), (114, 2), (115, 2), (116, 2), (117, 2), (118, 2)] := repeatDefect _ _ (by decide +kernel)
-- reglement/finances/2025/2025A08459#par:1~2: two lists
theorem art_repeat_074b75db8e11 : RepeatDefect [(1, 1), (1, 2), (2, 2)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- reglement/interieur/2018/2019030733#art:1~2: not an item number
theorem art_repeat_56536788de89 : RepeatDefect [(1, 1), (1, 26), (26, 26), (26, 26), (26, 49), (49, 49), (49, 61)]
    [(0, 1), (26, 26), (27, 26), (28, 26), (52, 49), (53, 49)] := repeatDefect _ _ (by decide +kernel)

/-! ## Controls: the same checkers refuse a planted fault -/
example : chkRepeat [(1, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 5), (5, 5), (5, 5), (5, 6), (6, 6), (6, 7), (7, 7), (7, 14), (14, 14), (14, 15), (15, 15), (15, 17), (17, 17), (17, 17)] [(3, 3)] = false := by decide +kernel
example : chkRepeat [(1, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 5), (5, 5), (5, 5), (5, 6), (6, 6), (6, 7), (7, 7), (7, 14), (14, 14), (14, 15), (15, 15), (15, 17), (17, 17), (17, 17)] [] = false := by decide +kernel
example : chkJump [(1, 1), (3, 5)] [(0, 1, 4)] = false := by decide +kernel
example : chkDate 2021 4 30 30 = false := by decide  -- the last day of that month exists

end National.DefBE
